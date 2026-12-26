"""Agent trigger types — Option B (Pydantic models + factories)."""
from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Literal, Optional, Union

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator
from pydantic.alias_generators import to_camel

from modus._generated.models import TriggerDto

from ..._exceptions import ValidationError

ScheduleFrequency = Literal["hourly", "daily", "weekly", "monthly", "custom", "once"]
TriggerType = Literal["schedule", "webhook", "api", "slack", "manual", "email"]
SenderPolicy = Literal["allowlist", "any"]
Weekday = Literal[
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
]


class TriggerSchedule(BaseModel):
    """Schedule cadence for a scheduled agent trigger."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    frequency: ScheduleFrequency
    timezone: str
    time_of_day: Optional[str] = Field(
        default=None,
        description="24-hour HH:MM. Required for hourly, daily, weekly, and monthly.",
    )
    run_at: Optional[AwareDatetime] = Field(
        default=None,
        description="For once, a future timestamp with a UTC offset. Success removes the workflow and keeps run history.",
    )
    weekdays: Optional[List[Weekday]] = Field(
        default=None,
        description="Required when frequency is weekly.",
    )
    day_of_month: Optional[int] = Field(
        default=None,
        ge=1,
        le=31,
        description="Required when frequency is monthly.",
    )
    cron_expressions: Optional[List[str]] = Field(
        default=None,
        description="Required when frequency is custom.",
    )
    cron_description: Optional[str] = Field(
        default=None,
        description="Human-readable description when frequency is custom.",
    )

    @model_validator(mode="after")
    def _validate_cadence(self) -> TriggerSchedule:
        freq = self.frequency
        if freq == "once":
            if self.run_at is None:
                raise ValueError("run_at is required when frequency is 'once'")
        elif self.run_at is not None:
            raise ValueError("Only frequency 'once' can specify run_at")
        if freq in ("hourly", "daily", "weekly", "monthly") and not self.time_of_day:
            raise ValueError(f"time_of_day is required when frequency is {freq!r}")
        if freq == "weekly" and not self.weekdays:
            raise ValueError("weekdays is required when frequency is 'weekly'")
        if freq == "monthly" and self.day_of_month is None:
            raise ValueError("day_of_month is required when frequency is 'monthly'")
        if freq == "custom":
            if not self.cron_expressions:
                raise ValueError("cron_expressions is required when frequency is 'custom'")
            if not self.cron_description:
                raise ValueError("cron_description is required when frequency is 'custom'")
        return self


class ScheduleTrigger(BaseModel):
    """Agent runs on a schedule."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    trigger_type: Literal["schedule"] = "schedule"
    schedule: TriggerSchedule


class ManualTrigger(BaseModel):
    """Agent is started manually (no automatic schedule)."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    trigger_type: Literal["manual"] = "manual"


class WebhookTrigger(BaseModel):
    """Agent is invoked via webhook."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    trigger_type: Literal["webhook"] = "webhook"


class ApiTrigger(BaseModel):
    """Agent is invoked via API."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    trigger_type: Literal["api"] = "api"


class SlackTrigger(BaseModel):
    """Agent is invoked from Slack."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    trigger_type: Literal["slack"] = "slack"


class TriggerEmail(BaseModel):
    """Who may start an email-triggered workflow."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    sender_policy: SenderPolicy = Field(
        description=(
            "allowlist starts runs only for email from allowed_senders (an empty list "
            "rejects every email); any accepts every authenticated sender."
        ),
    )
    allowed_senders: List[str] = Field(
        default_factory=list,
        description="Exact addresses or @domain entries (that domain only). At most 100.",
    )


class EmailTrigger(BaseModel):
    """Workflow runs when an email reaches its address."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    trigger_type: Literal["email"] = "email"
    email: TriggerEmail


class AppEventFilter(BaseModel):
    """One literal condition from the connected app's event catalog."""

    model_config = ConfigDict(extra="forbid")
    field: str
    operator: Literal["equals", "contains"]
    value: str
    name: Optional[str] = Field(
        default=None,
        max_length=512,
        description="Display name of the chosen option. It never affects matching.",
    )


class AppEventBinding(BaseModel):
    """A saved connection, event key and its required matches."""

    model_config = ConfigDict(extra="forbid")
    connection_id: str
    event_key: str
    filters: List[AppEventFilter]


class AppEventTrigger(BaseModel):
    """Run when a matching event arrives on a workspace connection."""

    model_config = ConfigDict(extra="forbid")
    trigger_type: Literal["app_event"] = "app_event"
    app_event: Optional[AppEventBinding]


AgentTriggerValue = Union[
    AppEventTrigger,
    ScheduleTrigger,
    ManualTrigger,
    WebhookTrigger,
    ApiTrigger,
    SlackTrigger,
    EmailTrigger,
]

TriggerInput = AgentTriggerValue


def dump_trigger(value: Optional[TriggerInput]) -> Optional[Dict[str, Any]]:
    """Serialize a trigger for the HTTP request body."""
    if value is None:
        return None
    if not isinstance(value, BaseModel):
        raise TypeError(
            "trigger= must be built with the AgentTrigger factories "
            "(for example AgentTrigger.manual() or AgentTrigger.schedule_daily(...)), "
            f"not {type(value).__name__}."
        )
    # The agents API validates the trigger blob with snake_case keys
    # (trigger_type, schedule.time_of_day, ...), unlike the camelCase top-level
    # body. Dump by field name so AgentTrigger.* matches TriggerDto.
    return value.model_dump(mode="json", by_alias=False, exclude_none=True)


def parse_trigger(raw: object) -> Optional[AgentTriggerValue]:
    """Parse trigger JSON from a variation or API response."""
    if raw is None:
        return None
    # GET types the trigger as WorkflowTriggerResponseDto, a sibling of the
    # request DTO. Field names stay snake_case (`trigger_type`); camelCase
    # aliases are rejected on the next write.
    if isinstance(raw, BaseModel) and not isinstance(raw, TriggerDto):
        raw = raw.model_dump(by_alias=False, exclude_none=True)
    dto = TriggerDto.model_validate(raw)
    raw_type = dto.trigger_type
    trigger_type = raw_type.value if hasattr(raw_type, "value") else raw_type
    if trigger_type == "schedule":
        if dto.schedule is None:
            raise ValidationError("schedule is required when trigger_type is 'schedule'")
        return ScheduleTrigger.model_construct(
            trigger_type="schedule",
            schedule=TriggerSchedule.model_construct(
                **dto.schedule.model_dump(by_alias=False)
            ),
        )
    if trigger_type == "app_event":
        binding = dto.app_event
        return AppEventTrigger(
            app_event=AppEventBinding.model_validate(binding.model_dump(mode="json", by_alias=False)) if binding else None
        )
    if trigger_type == "manual":
        return ManualTrigger()
    if trigger_type == "webhook":
        return WebhookTrigger()
    if trigger_type == "api":
        return ApiTrigger()
    if trigger_type == "slack":
        return SlackTrigger()
    if trigger_type == "email":
        if dto.email is None:
            raise ValidationError("email is required when trigger_type is 'email'")
        return EmailTrigger.model_construct(
            trigger_type="email",
            email=TriggerEmail.model_construct(**dto.email.model_dump(by_alias=False)),
        )
    raise ValidationError(f"unsupported trigger_type: {trigger_type!r}")


class AgentTrigger:
    """
    Factory helpers for agent triggers.

    Use ``trigger=AgentTrigger.schedule_daily(...)`` on ``mgmt.workflows.create`` /
    ``update``. For full control, construct ``ScheduleTrigger`` or ``ManualTrigger``
    directly.
    """

    @classmethod
    def manual(cls) -> ManualTrigger:
        """Run the workflow only when started manually."""
        return ManualTrigger()

    @classmethod
    def app_event(
        cls, connection_id: str, event_key: str, *,
        filters: Optional[List[AppEventFilter]] = None,
    ) -> AppEventTrigger:
        """Run on an event advertised by the connection. Every filtered field must match.

        Repeat a field without a picker, with the same operator, to accept any of several values.
        """
        return AppEventTrigger(app_event=AppEventBinding(
            connection_id=connection_id, event_key=event_key, filters=filters or [],
        ))

    @classmethod
    def webhook(cls) -> WebhookTrigger:
        """Run the workflow when an external webhook fires."""
        return WebhookTrigger()

    @classmethod
    def api(cls) -> ApiTrigger:
        """Run the workflow when invoked through the public API."""
        return ApiTrigger()

    @classmethod
    def slack(cls) -> SlackTrigger:
        """Run the workflow when triggered from Slack."""
        return SlackTrigger()

    @classmethod
    def email(
        cls,
        *,
        allowed_senders: Optional[List[str]] = None,
        any_sender: bool = False,
    ) -> EmailTrigger:
        """Run the workflow when an email reaches its address.

        Args:
            allowed_senders: Exact addresses or ``@domain`` entries allowed to start a run.
            any_sender:      Accept every authenticated sender instead of the list.
        """
        return EmailTrigger(
            email=TriggerEmail(
                sender_policy="any" if any_sender else "allowlist",
                allowed_senders=list(allowed_senders or []),
            )
        )

    @classmethod
    def schedule_once(cls, *, run_at: datetime, timezone: str) -> ScheduleTrigger:
        """Run the workflow once at a specific instant.

        A successful scheduled run removes the workflow and preserves run history.

        Args:
            run_at: Future timezone-aware datetime with an explicit UTC offset.
            timezone: IANA timezone name used to display the time.
        """
        return ScheduleTrigger(
            schedule=TriggerSchedule(frequency="once", run_at=run_at, timezone=timezone)
        )

    @classmethod
    def schedule_daily(cls, *, time: str, timezone: str) -> ScheduleTrigger:
        """Run the workflow once per day at a fixed local time.

        Args:
            time:     24-hour ``HH:MM`` in the given timezone.
            timezone: IANA timezone name, e.g. ``"America/New_York"``.
        """
        return ScheduleTrigger(
            schedule=TriggerSchedule(
                frequency="daily",
                time_of_day=time,
                timezone=timezone,
            )
        )

    @classmethod
    def schedule_weekly(
        cls,
        *,
        time: str,
        timezone: str,
        weekdays: List[Weekday],
    ) -> ScheduleTrigger:
        """Run the workflow on selected weekdays at a fixed local time.

        Args:
            time:     24-hour ``HH:MM`` in the given timezone.
            timezone: IANA timezone name, e.g. ``"America/New_York"``.
            weekdays: One or more weekdays when the run should fire.
        """
        return ScheduleTrigger(
            schedule=TriggerSchedule(
                frequency="weekly",
                time_of_day=time,
                timezone=timezone,
                weekdays=weekdays,
            )
        )

    @classmethod
    def schedule_monthly(
        cls,
        *,
        time: str,
        timezone: str,
        day_of_month: int,
    ) -> ScheduleTrigger:
        """Run the workflow once per month on a given day at a fixed local time.

        Args:
            time:         24-hour ``HH:MM`` in the given timezone.
            timezone:     IANA timezone name, e.g. ``"America/New_York"``.
            day_of_month: Day of the month (1–31) when the run should fire.
        """
        return ScheduleTrigger(
            schedule=TriggerSchedule(
                frequency="monthly",
                time_of_day=time,
                timezone=timezone,
                day_of_month=day_of_month,
            )
        )

    @classmethod
    def schedule_hourly(cls, *, time: str, timezone: str) -> ScheduleTrigger:
        """Run the workflow every hour at a fixed minute offset.

        Args:
            time:     ``HH:MM`` where the minute selects the offset within each hour.
            timezone: IANA timezone name, e.g. ``"America/New_York"``.
        """
        return ScheduleTrigger(
            schedule=TriggerSchedule(
                frequency="hourly",
                time_of_day=time,
                timezone=timezone,
            )
        )

    @classmethod
    def schedule_custom(
        cls,
        *,
        cron_expressions: List[str],
        timezone: str,
        cron_description: str,
    ) -> ScheduleTrigger:
        """Run the workflow on a custom cron schedule.

        Args:
            cron_expressions: One or more cron expressions.
            timezone:         IANA timezone name for the schedule.
            cron_description: Human-readable summary shown in the UI.
        """
        return ScheduleTrigger(
            schedule=TriggerSchedule(
                frequency="custom",
                timezone=timezone,
                cron_expressions=cron_expressions,
                cron_description=cron_description,
            )
        )
