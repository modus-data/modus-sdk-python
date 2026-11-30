# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional

from modus._config import ModusConfig
from modus._generated.models import UsageServiceAccountsResponseDto, UserActivityResponseDto
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus.management.types.usage import UsageUsersReport


class _UsageResourceBase:
    """Generated base for the management ``usage`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list_users(self, *, since: str, until: str) -> UsageUsersReport:
        """
        List usage users.

        Returns the distinct acting-user emails that appear in your organization's LLM usage over
        the ``[since, until)`` window. Feeds the usage page's user filter (includes non-Modus
        Slack/Teams users). Scoped to your organization.

        **Requires:** ``usage:read``

        Args:
            since: ISO8601 start of the query window (inclusive).
            until: ISO8601 end of the query window (exclusive).
        """
        query: dict = {"since": since, "until": until}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "UsageController_listUsers",
                query=query,
            ),
            self._config.max_retries,
        )
        return UsageUsersReport.model_validate(raw)

    def list_service_accounts(self, *, since: str, until: str) -> UsageServiceAccountsResponseDto:
        """
        List service accounts with usage in a time window.

        **Requires:** ``usage:read``

        Args:
            since: ISO8601 start of the query window (inclusive).
            until: ISO8601 end of the query window (exclusive).

        Example:
            management.usage.list_service_accounts(since="2026-05-01T00:00:00Z", until="2026-05-08T00:00:00Z")
        """
        query: dict = {"since": since, "until": until}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "UsageServiceAccountsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return UsageServiceAccountsResponseDto.model_validate(raw)

    def get_user_activity(
        self,
        *,
        since: str,
        until: str,
        window_since: Optional[str] = None,
        window_until: Optional[str] = None,
        sa_window_since: Optional[str] = None,
        sa_window_until: Optional[str] = None,
        include_modus_employees: Optional[bool] = None,
    ) -> UserActivityResponseDto:
        """
        Get user activity over a time window.

        **Requires:** ``usage:read``

        Args:
            since: Start of the chart window, inclusive.
            until: End of the chart window, exclusive.
            window_since: Start of the custom user ranking window. Supply both bounds.
            window_until: End of the custom user ranking window.
            sa_window_since: Start of the service-account ranking window. Supply both bounds.
            sa_window_until: End of the service-account ranking window.
            include_modus_employees: Include employee activity when the caller has permission.

        Example:
            management.usage.get_user_activity(since="2026-05-01T00:00:00Z", until="2026-05-08T00:00:00Z")
        """
        query: dict = {"since": since, "until": until}
        if window_since is not None:
            query["window_since"] = window_since
        if window_until is not None:
            query["window_until"] = window_until
        if sa_window_since is not None:
            query["sa_window_since"] = sa_window_since
        if sa_window_until is not None:
            query["sa_window_until"] = sa_window_until
        if include_modus_employees is not None:
            query["include_modus_employees"] = include_modus_employees
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "UserActivityController_get",
                query=query,
            ),
            self._config.max_retries,
        )
        return UserActivityResponseDto.model_validate(raw)


class _AsyncUsageResourceBase:
    """Generated base for the management ``usage`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list_users(self, *, since: str, until: str) -> UsageUsersReport:
        """
        List usage users.

        Returns the distinct acting-user emails that appear in your organization's LLM usage over
        the ``[since, until)`` window. Feeds the usage page's user filter (includes non-Modus
        Slack/Teams users). Scoped to your organization.

        **Requires:** ``usage:read``

        Args:
            since: ISO8601 start of the query window (inclusive).
            until: ISO8601 end of the query window (exclusive).
        """
        query: dict = {"since": since, "until": until}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "UsageController_listUsers",
                query=query,
            ),
            self._config.max_retries,
        )
        return UsageUsersReport.model_validate(raw)

    async def list_service_accounts(
        self,
        *,
        since: str,
        until: str,
    ) -> UsageServiceAccountsResponseDto:
        """
        List service accounts with usage in a time window.

        **Requires:** ``usage:read``

        Args:
            since: ISO8601 start of the query window (inclusive).
            until: ISO8601 end of the query window (exclusive).
        """
        query: dict = {"since": since, "until": until}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "UsageServiceAccountsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return UsageServiceAccountsResponseDto.model_validate(raw)

    async def get_user_activity(
        self,
        *,
        since: str,
        until: str,
        window_since: Optional[str] = None,
        window_until: Optional[str] = None,
        sa_window_since: Optional[str] = None,
        sa_window_until: Optional[str] = None,
        include_modus_employees: Optional[bool] = None,
    ) -> UserActivityResponseDto:
        """
        Get user activity over a time window.

        **Requires:** ``usage:read``

        Args:
            since: Start of the chart window, inclusive.
            until: End of the chart window, exclusive.
            window_since: Start of the custom user ranking window. Supply both bounds.
            window_until: End of the custom user ranking window.
            sa_window_since: Start of the service-account ranking window. Supply both bounds.
            sa_window_until: End of the service-account ranking window.
            include_modus_employees: Include employee activity when the caller has permission.
        """
        query: dict = {"since": since, "until": until}
        if window_since is not None:
            query["window_since"] = window_since
        if window_until is not None:
            query["window_until"] = window_until
        if sa_window_since is not None:
            query["sa_window_since"] = sa_window_since
        if sa_window_until is not None:
            query["sa_window_until"] = sa_window_until
        if include_modus_employees is not None:
            query["include_modus_employees"] = include_modus_employees
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "UserActivityController_get",
                query=query,
            ),
            self._config.max_retries,
        )
        return UserActivityResponseDto.model_validate(raw)
