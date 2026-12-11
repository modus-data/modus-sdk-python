"""List and retrieve run history for a workflow."""
from __future__ import annotations

from dataclasses import dataclass
from typing import (
    Any,
    AsyncIterator,
    Dict,
    Iterator,
    List,
    Literal,
    Mapping,
    Optional,
    Sequence,
    Union,
)
from uuid import uuid4

from pydantic import BaseModel

from ..._agent_run_request import request_dict, with_agent_run_session_id
from ..._config import ModusConfig
from ..._exceptions import ValidationError
from ..._generated.models import (
    ActiveRunsBySessionResponseDto,
    ActiveRunsResponseDto,
    GetAutomationRunResponseDto,
    ListAutomationRunsResponseDto,
    RunAdmissionResponseDto,
    RunEventsPollResponseDto,
)
from ..._http import AsyncHttpClient, HttpClient
from ..._openapi_invoke import (
    invoke_operation,
    invoke_operation_async,
    invoke_operation_stream,
    invoke_operation_stream_async,
)
from ..._pagination import aip_list_params, normalize_page_token
from ..._retry import async_with_retry, with_retry
from ..._streaming import parse_sse_stream, parse_sse_stream_async
from ..._validation import validate_id, validate_page_size
from ...types.agent_runs import (
    ActiveConversationRun,
    AgentRun,
    AgentRunCreateRequest,
    AgentRunListItem,
    BrowserDraftRunCreateRequest,
    CancelRunRequest,
    ContextSuggestionRunCreateRequest,
    DashboardAssistantRunCreateRequest,
    DashboardCopilotRunCreateRequest,
    FollowUpRunRequest,
    ModusRunCreateRequest,
    ResumeRunRequest,
    RunAdmission,
    RunEventsPoll,
    SkillRunCreateRequest,
    WorkflowCopilotRunCreateRequest,
)
from ...types.pagination import AsyncPage, Page
from ...types.runs import RunEvent

# Documented filter values. These are hints, not a closed set: the server may
# accept additional values, so any string is allowed.
RunStatus = Union[
    Literal["running", "awaiting_human", "completed", "error", "cancelled", "all_executions"],
    str,
]
RunTimeframe = Union[Literal["last_hour", "last_day", "last_week"], str]
ApprovalScope = Union[Literal["mine", "all"], str]


@dataclass(frozen=True)
class RunOperations:
    """Which run operationIds the workflow runs resource calls.

    ``list``/``get`` are the modus-api history endpoints; ``create`` runs the
    parent workflow and ``create_scope`` runs a (subordinate) scope — both are
    agent-service streaming operations resolved from the registry.
    """

    list: str
    get: str
    active: str
    active_by_session: str
    create: str
    create_scope: str


WORKFLOW_RUN_OPERATIONS = RunOperations(
    list="WorkflowRunsController_list",
    get="WorkflowRunsController_get",
    active="RunLifecycleController_active",
    active_by_session="RunLifecycleController_activeBySession",
    create="WorkflowRunsController_create",
    create_scope="ScopeRunsController_create",
)


def _parse_run(raw: dict) -> AgentRun:
    return GetAutomationRunResponseDto.model_validate(raw)


def _dedupe_session_ids(session_ids: Sequence[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for session_id in session_ids:
        trimmed = str(session_id).strip()
        if not trimmed or trimmed in seen:
            continue
        seen.add(trimmed)
        result.append(trimmed)
    if len(result) > 100:
        raise ValidationError("session_ids must contain at most 100 ids")
    return result


def _runs_list_params(
    page_size: int,
    page_token: Optional[str],
    status: Optional[RunStatus],
    timeframe: Optional[RunTimeframe],
    approval_scope: Optional[ApprovalScope],
    search: Optional[str],
) -> Dict[str, Any]:
    params: Dict[str, Any] = {"pageSize": page_size}
    if page_token:
        params["pageToken"] = page_token
    if status is not None:
        params["status"] = status
    if timeframe is not None:
        params["timeframe"] = timeframe
    if approval_scope is not None:
        params["approvalScope"] = approval_scope
    if search is not None:
        params["search"] = search
    return params


def _request_body(body: Union[BaseModel, Mapping[str, Any]]) -> Dict[str, Any]:
    """Copy body and mint sessionId when omitted (parity with chat)."""
    return with_agent_run_session_id(body)


def _stream_request_body(body: Union[BaseModel, Mapping[str, Any]]) -> Dict[str, Any]:
    """Request assistant reset frames when a provider retries after emitting partial text."""
    return {**_request_body(body), "streamProtocolVersion": 2}


def _optional_body(body: Union[CancelRunRequest, Mapping[str, Any], None]) -> Dict[str, Any]:
    return request_dict(body) if body is not None else {}


def _require_session_id(body: Mapping[str, Any]) -> None:
    """Interrupt, queue-edit and resume continue an existing conversation: never mint one."""
    session_id = body.get("sessionId")
    if not isinstance(session_id, str) or not session_id.strip():
        raise ValidationError("sessionId must be the run's conversation id (a non-empty string)")


def _interrupt_body(next_run: Union[FollowUpRunRequest, Mapping[str, Any]], last_seen_event_id: Optional[str]) -> Dict[str, Any]:
    """Pin ``nextRun.runId`` so a retried request returns the same run, not a second turn."""
    pinned = request_dict(next_run)
    _require_session_id(pinned)
    run_id = pinned.get("runId")
    pinned["runId"] = run_id.strip() if isinstance(run_id, str) and run_id.strip() else str(uuid4())
    body: Dict[str, Any] = {"nextRun": pinned}
    if last_seen_event_id:
        body["lastSeenEventId"] = last_seen_event_id
    return body


def _edit_queued_body(next_run: Union[FollowUpRunRequest, Mapping[str, Any]]) -> Dict[str, Any]:
    body = request_dict(next_run)
    _require_session_id(body)
    return {"nextRun": body}


def _resume_body(body: Union[ResumeRunRequest, Mapping[str, Any]]) -> Dict[str, Any]:
    out = request_dict(body)
    _require_session_id(out)
    return out


def _last_event_id_header(last_event_id: Optional[str]) -> Optional[Dict[str, str]]:
    return {"Last-Event-ID": last_event_id} if last_event_id else None


def _parse_events(lines: Iterator[str]) -> Iterator[RunEvent]:
    yield from parse_sse_stream(lines)


async def _parse_events_async(lines: AsyncIterator[str]) -> AsyncIterator[RunEvent]:
    async for event in parse_sse_stream_async(lines):
        yield event


class WorkflowRunsResource:
    """
    Start, inspect, and control workflow runs.

    Typical path: ``create`` (or ``create_scope`` / ``create_modus``) → stream
    events → ``list`` / ``get`` history → ``cancel`` or ``resume`` when needed.

    Example:
        >>> for event in client.workflows.runs.create(
        ...     workflow_id,
        ...     {"message": "Summarize yesterday's sales", "config": {"model": "claude-sonnet-5"}},
        ... ):
        ...     if event.type == "token":
        ...         print(event.content, end="", flush=True)
    """

    def __init__(
        self,
        http: HttpClient,
        config: ModusConfig,
        ops: RunOperations = WORKFLOW_RUN_OPERATIONS,
    ) -> None:
        self._http = http
        self._config = config
        self._ops = ops

    def list(
        self,
        workflow_id: Union[int, str],
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        status: Optional[RunStatus] = None,
        timeframe: Optional[RunTimeframe] = None,
        approval_scope: Optional[ApprovalScope] = None,
        search: Optional[str] = None,
    ) -> Page[AgentRunListItem]:
        """
        List runs for a workflow.

        Args:
            workflow_id:     Numeric workflow id.
            page_size:       Maximum number of items to return (default 25, max 100).
            page_token:      Token from a previous page's ``next_page_token``; omit for the first page.
            status:          Filter by run status (e.g. ``"running"``, ``"awaiting_human"``,
                             ``"completed"``, ``"error"``, ``"cancelled"``, ``"all_executions"``).
            timeframe:       Filter by time window (e.g. ``"last_hour"``, ``"last_day"``, ``"last_week"``).
            approval_scope:  When ``status="awaiting_human"``, scope to ``"mine"`` or ``"all"``.
            search:          Free-text search filter.

        Returns:
            ``Page`` of run summaries. Use ``.auto_paging_iter()`` for all pages.

        Example:
            >>> for run in client.workflows.runs.list(
            ...     workflow_id, status="completed"
            ... ).auto_paging_iter():
            ...     print(run.workflow_id, run.status, run.started_at)
        """
        validate_id(workflow_id, name="workflow_id")
        validate_page_size(page_size, max_page_size=100)
        return self._list_page(
            workflow_id,
            page_size=page_size,
            page_token=page_token,
            status=status,
            timeframe=timeframe,
            approval_scope=approval_scope,
            search=search,
        )


    def _list_page(
        self,
        workflow_id: Union[int, str],
        *,
        page_size: int,
        page_token: Optional[str],
        status: Optional[RunStatus],
        timeframe: Optional[RunTimeframe],
        approval_scope: Optional[ApprovalScope],
        search: Optional[str],
    ) -> Page[AgentRunListItem]:
        params = _runs_list_params(
            page_size, page_token, status, timeframe, approval_scope, search
        )
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.list,
                path_params={"id": workflow_id},
                query=params,
            ),
            self._config.max_retries,
        )
        wire = ListAutomationRunsResponseDto.model_validate(data)
        items = list(wire.runs)
        next_page_token = normalize_page_token(wire.next_page_token)
        return Page(
            items=items,
            next_page_token=next_page_token,
            _fetch_page=lambda tok: self._list_page(
                workflow_id,
                page_size=page_size,
                page_token=tok,
                status=status,
                timeframe=timeframe,
                approval_scope=approval_scope,
                search=search,
            ),
        )

    def active(
        self,
        *,
        page_size: int = 50,
        page_token: Optional[str] = None,
    ) -> Page[ActiveConversationRun]:
        """
        List active conversation runs for the current user.

        Args:
            page_size:  Maximum number of active runs to return (default 50, max 100).
            page_token: Token from a previous page's ``next_page_token``; omit for the first page.
        """
        validate_page_size(page_size, max_page_size=100)
        return self._active_page(page_size=page_size, page_token=page_token)

    def _active_page(
        self,
        *,
        page_size: int,
        page_token: Optional[str],
    ) -> Page[ActiveConversationRun]:
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.active,
                query=aip_list_params(page_size, page_token),
            ),
            self._config.max_retries,
        )
        wire = ActiveRunsResponseDto.model_validate(data)
        return Page(
            items=list(wire.runs),
            next_page_token=normalize_page_token(wire.next_page_token),
            _fetch_page=lambda tok: self._active_page(
                page_size=page_size,
                page_token=tok,
            ),
        )

    def active_by_session(self, session_ids: Sequence[str]) -> List[ActiveConversationRun]:
        """
        Return active runs for the supplied conversation thread ids.

        Args:
            session_ids: Conversation thread ids to check; blanks and duplicates are ignored.
        """
        ids = _dedupe_session_ids(session_ids)
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.active_by_session,
                json_body={"sessionIds": ids},
            ),
            self._config.max_retries,
        )
        return list(ActiveRunsBySessionResponseDto.model_validate(data).runs)

    def get(
        self,
        workflow_id: Union[int, str],
        run_id: str,
        *,
        temporal_run_id: Optional[str] = None,
    ) -> AgentRun:
        """
        Retrieve a Modus workflow run by ID.

        Args:
            workflow_id:      Numeric workflow id.
            run_id:           Run ID (the list row's ``workflow_id`` field, not
                              the composite ``id``).
            temporal_run_id:  Optional Temporal run ID when disambiguating retries.

        Returns:
            Full run details including status and output.

        Example:
            >>> run = client.workflows.runs.get(workflow_id, run_id)
            >>> print(run.status)
        """
        validate_id(workflow_id, name="workflow_id")
        if not run_id or not str(run_id).strip():
            raise ValidationError("run_id must be a non-empty string")
        query: Dict[str, Any] = {}
        if temporal_run_id is not None:
            query["temporalRunId"] = temporal_run_id
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.get,
                path_params={"id": workflow_id, "runId": run_id},
                query=query or None,
            ),
            self._config.max_retries,
        )
        return _parse_run(data)

    def create(
        self,
        workflow_id: Union[int, str],
        body: Union[AgentRunCreateRequest, Mapping[str, Any]],
    ) -> Iterator[RunEvent]:
        """
        Start a workflow run and stream its events.

        Args:
            workflow_id: Numeric workflow id.
            body:        Run request fields such as ``message``, optional
                         ``sessionId``, ``config`` (e.g. ``{"model": "..."}``),
                         and optional ``runId``.

        Returns:
            Iterator of ``RunEvent`` (``token``, ``done``, ``error``, …).

        Example:
            >>> for event in client.workflows.runs.create(
            ...     workflow_id,
            ...     {
            ...         "message": "Summarize yesterday's sales",
            ...         "config": {"model": "claude-sonnet-5"},
            ...     },
            ... ):
            ...     if event.type == "token":
            ...         print(event.content, end="", flush=True)
        """
        validate_id(workflow_id, name="workflow_id")
        return _parse_events(
            invoke_operation_stream(
                self._http,
                self._ops.create,
                path_params={"id": workflow_id},
                json_body=_request_body(body),
            )
        )

    def create_scope(
        self,
        scope_id: Union[int, str],
        body: Union[SkillRunCreateRequest, Mapping[str, Any]],
    ) -> Iterator[RunEvent]:
        """
        Start a scope run and stream its events.

        Same event stream shape as ``create``, but targets a published scope
        instead of a workflow.

        Args:
            scope_id: Numeric scope id.
            body:     Run request fields such as ``message``, ``sessionId``,
                      ``config``, and ``runId``.

        Example:
            >>> for event in client.workflows.runs.create_scope(
            ...     scope_id,
            ...     {
            ...         "message": "What is our ARR trend?",
            ...         "config": {"model": "claude-sonnet-5"},
            ...     },
            ... ):
            ...     if event.type == "token":
            ...         print(event.content, end="", flush=True)
        """
        validate_id(scope_id, name="scope_id")
        return _parse_events(
            invoke_operation_stream(
                self._http,
                self._ops.create_scope,
                path_params={"id": scope_id},
                json_body=_request_body(body),
            )
        )

    def create_modus(
        self, body: Union[ModusRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """
        Start a Modus org-assistant run and stream its events.

        Args:
            body: Run request fields such as ``message``, ``sessionId``,
                  ``config``, and optional ``subordinateSkillIds``.

        Example:
            >>> for event in client.workflows.runs.create_modus(
            ...     {
            ...         "message": "Summarize ARR in three bullets.",
            ...         "config": {"model": "claude-sonnet-5"},
            ...     },
            ... ):
            ...     if event.type == "token":
            ...         print(event.content, end="", flush=True)
        """
        return _parse_events(
            invoke_operation_stream(
                self._http,
                "ModusRunsController_create",
                json_body=_request_body(body),
            )
        )

    def ask_dashboard(
        self, dashboard_id: str, body: Union[DashboardAssistantRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Ask about an authorized dashboard."""
        validate_id(dashboard_id, name="dashboard_id")
        return _parse_events(
            invoke_operation_stream(
                self._http, "DashboardAssistantController_createDashboard",
                path_params={"dashboardId": dashboard_id}, json_body=_stream_request_body(body),
            )
        )

    def ask_dashboard_element(
        self, dashboard_id: str, element_id: str, body: Union[DashboardAssistantRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Ask about a selected dashboard element."""
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(element_id, name="element_id")
        return _parse_events(
            invoke_operation_stream(
                self._http, "DashboardAssistantController_create",
                path_params={"dashboardId": dashboard_id, "elementId": element_id}, json_body=_stream_request_body(body),
            )
        )

    def edit_dashboard(
        self, dashboard_id: str, body: Union[DashboardCopilotRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Edit with the copilot on an authorized dashboard."""
        validate_id(dashboard_id, name="dashboard_id")
        return _parse_events(
            invoke_operation_stream(
                self._http, "DashboardCopilotController_createDashboard",
                path_params={"dashboardId": dashboard_id}, json_body=_stream_request_body(body),
            )
        )

    def edit_dashboard_element(
        self, dashboard_id: str, element_id: str, body: Union[DashboardCopilotRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Edit with the copilot on a selected dashboard element."""
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(element_id, name="element_id")
        return _parse_events(
            invoke_operation_stream(
                self._http, "DashboardCopilotController_create",
                path_params={"dashboardId": dashboard_id, "elementId": element_id}, json_body=_stream_request_body(body),
            )
        )

    def create_copilot(
        self, workflow_id: Union[int, str], body: Union[WorkflowCopilotRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Edit the requested workflow draft with the workflow builder.

        Example:
            >>> events = client.workflows.runs.create_copilot(42, {"message": "Explain this draft."})
        """
        validate_id(workflow_id, name="workflow_id")
        return _parse_events(
            invoke_operation_stream(
                self._http, "PublicWorkflowCopilotController_create",
                path_params={"workflowId": workflow_id}, json_body=_stream_request_body(body),
            )
        )

    def create_browser_draft(
        self, body: Union[BrowserDraftRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Stream a replacement text proposal using the selected published scopes.

        Example:
            >>> events = client.workflows.runs.create_browser_draft({
            ...     "message": "Rewrite this as a short reply.",
            ...     "subordinateSkillIds": [42],
            ...     "target": {"id": "reply", "value": "Thanks for sharing these notes."},
            ... })
        """
        return _parse_events(
            invoke_operation_stream(
                self._http, "BrowserDraftController_create", json_body=_stream_request_body(body)
            )
        )

    def create_suggestion(
        self, suggestion_id: str, body: Union[ContextSuggestionRunCreateRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Start or continue an assistant discussion for a Context suggestion.

        Args:
            suggestion_id: ID of the suggestion to discuss.
            body: Message and optional ``sessionId`` to reuse for follow-up turns.

        Example:
            >>> events = client.workflows.runs.create_suggestion("SUGGESTION_ID", {
            ...     "message": "Explain the proposed change.",
            ...     "sessionId": "suggestion-discussion",
            ... })
        """
        validate_id(suggestion_id, name="suggestion_id")
        return _parse_events(
            invoke_operation_stream(
                self._http,
                "ContextSuggestionController_create",
                path_params={"suggestionId": suggestion_id},
                json_body=_stream_request_body(body),
            )
        )

    def resume_suggestion(
        self, suggestion_id: str, run_id: str, body: Union[ResumeRunRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """Answer a change that is awaiting approval in a Context suggestion discussion.

        Args:
            suggestion_id: The suggestion discussed on the interrupted run.
            run_id: ID of the interrupted run.
            body: Decision and discussion session ID. An approval requires the exact
                ``approvalTarget`` from the pending event.

        Example:
            >>> events = client.workflows.runs.resume_suggestion("SUGGESTION_ID", "RUN_ID", {
            ...     "decision": "deny", "sessionId": "suggestion-discussion",
            ... })
        """
        validate_id(suggestion_id, name="suggestion_id")
        validate_id(run_id, name="run_id")
        return _parse_events(
            invoke_operation_stream(
                self._http,
                "ContextSuggestionController_resume",
                path_params={"suggestionId": suggestion_id, "runId": run_id},
                json_body={**_resume_body(body), "streamProtocolVersion": 2},
            )
        )

    def resume(
        self, run_id: str, body: Union[ResumeRunRequest, Mapping[str, Any]]
    ) -> Iterator[RunEvent]:
        """
        Resume a run paused for approval, a connection, or credential renewal, and stream the continuation.

        The decision is the whole turn: send no ``message`` (a non-empty one is rejected).

        Args:
            run_id: ID of the interrupted run.
            body:   ``sessionId`` (the run's conversation id, required) and ``decision``
                    (``"approve"`` / ``"deny"`` / ``"connected"`` / ``"cancelled"`` / ``"reauthorize"``);
                    optional ``approvalTarget``. For ``reauthorize``, send ``interruptId`` from
                    ``authorization_required`` using a fresh credential for the same caller.

        Raises:
            ValueError: ``sessionId`` is missing or blank (raised before any request).

        Example:
            >>> for event in client.workflows.runs.resume(
            ...     run_id,
            ...     {"decision": "approve", "sessionId": session_id},
            ... ):
            ...     if event.type == "token":
            ...         print(event.content, end="", flush=True)
        """
        validate_id(run_id, name="run_id")
        json_body = _resume_body(body)
        return _parse_events(
            invoke_operation_stream(
                self._http,
                "ResumeRunsController_create",
                path_params={"runId": run_id},
                json_body=json_body,
            )
        )

    def cancel(
        self, run_id: str, body: Union[CancelRunRequest, Mapping[str, Any], None] = None
    ) -> None:
        """
        Cancel a run that is still in progress.

        Args:
            run_id: Run ID to cancel.
            body:   Optional cancellation details.

        Example:
            >>> client.workflows.runs.cancel(run_id)
        """
        validate_id(run_id, name="run_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "RunLifecycleController_cancel",
                path_params={"runId": run_id},
                json_body=_optional_body(body),
            ),
            self._config.max_retries,
        )

    def interrupt(
        self,
        run_id: str,
        next_run: Union[FollowUpRunRequest, Mapping[str, Any]],
        *,
        last_seen_event_id: Optional[str] = None,
    ) -> RunAdmission:
        """
        Supersede a run's current turn with a follow-up turn.

        The run is cancelled and ``next_run`` starts as a new run on the same
        conversation. On a run that has already finished nothing is cancelled, and
        ``next_run`` simply starts a follow-up turn. ``nextRun.runId`` is pinned (a new
        uuid when you do not set one), so a retried request returns the same run
        instead of starting another.

        Args:
            run_id:             Run ID to interrupt.
            next_run:           The follow-up turn: ``message`` and ``sessionId``
                                (the run's conversation id).
            last_seen_event_id: ID of the last event you rendered, so the cancelled
                                turn's saved output stops there.

        Returns:
            The new run (``run_id``, ``status``); follow it with :meth:`stream`.

        Raises:
            ValueError: ``sessionId`` is missing or blank (raised before any request).

        Example:
            >>> admitted = client.workflows.runs.interrupt(
            ...     run_id, {"message": "Only count EMEA.", "sessionId": session_id}
            ... )
            >>> for event in client.workflows.runs.stream(admitted.run_id):
            ...     if event.type == "token":
            ...         print(event.content, end="", flush=True)
        """
        validate_id(run_id, name="run_id")
        json_body = _interrupt_body(next_run, last_seen_event_id)
        return RunAdmissionResponseDto.model_validate(
            with_retry(
                lambda: invoke_operation(
                    self._http,
                    "RunLifecycleController_interrupt",
                    path_params={"runId": run_id},
                    json_body=json_body,
                ),
                self._config.max_retries,
            )
        )

    def edit_queued(self, run_id: str, next_run: Union[FollowUpRunRequest, Mapping[str, Any]]) -> RunAdmission:
        """
        Replace the turn of a run that is still queued (not yet started).

        Args:
            run_id:   Queued run ID.
            next_run: The replacement turn: ``message`` and ``sessionId``
                      (the run's conversation id).

        Returns:
            The edited run (``run_id``, ``status``).

        Raises:
            ValueError: ``sessionId`` is missing or blank (raised before any request).
            ConflictError: The run has already started.

        Example:
            >>> client.workflows.runs.edit_queued(
            ...     queued_run_id,
            ...     {"message": "Summarize last week instead.", "sessionId": session_id},
            ... )
        """
        validate_id(run_id, name="run_id")
        json_body = _edit_queued_body(next_run)
        return RunAdmissionResponseDto.model_validate(
            with_retry(
                lambda: invoke_operation(
                    self._http,
                    "RunLifecycleController_editQueued",
                    path_params={"runId": run_id},
                    json_body=json_body,
                ),
                self._config.max_retries,
            )
        )

    def events(self, run_id: str) -> RunEventsPoll:
        """
        Poll a run's buffered events once (the JSON transport, not SSE).

        Args:
            run_id: Run ID to read.

        Returns:
            The poll response: ``events`` (each with its stream ``id`` and ``type``; the
            other fields of an event are in its ``model_extra``), ``cursor``, ``status``
            and ``done``.

        Example:
            >>> poll = client.workflows.runs.events(run_id)
            >>> for event in poll.events:
            ...     print(event.id, event.type)
            >>> poll.done
        """
        validate_id(run_id, name="run_id")
        return RunEventsPollResponseDto.model_validate(
            with_retry(
                lambda: invoke_operation(
                    self._http,
                    "RunLifecycleController_events",
                    path_params={"runId": run_id},
                ),
                self._config.max_retries,
            )
        )

    def stream(self, run_id: str, *, last_event_id: Optional[str] = None) -> Iterator[RunEvent]:
        """
        Reconnect to a run and stream its output events.

        Args:
            run_id: Run ID to follow.
            last_event_id: The ``id`` of the last event you handled; the stream resumes
                after it. Omit to replay the run from its first event.

        Example:
            >>> last_id = None
            >>> for event in client.workflows.runs.stream(run_id, last_event_id=last_id):
            ...     if event.type == "token":
            ...         print(event.content, end="", flush=True)
            ...     last_id = event.id  # after handling it: reconnect with it if the connection drops
        """
        validate_id(run_id, name="run_id")
        return _parse_events(
            invoke_operation_stream(
                self._http,
                "RunLifecycleController_stream",
                path_params={"runId": run_id},
                headers=_last_event_id_header(last_event_id),
            )
        )


class AsyncWorkflowRunsResource:
    """
    Async start / inspect / control for workflow runs.

    Sync Examples on ``WorkflowRunsResource`` apply; use ``async for`` on
    streaming methods and ``await`` on list/get/cancel.
    """

    def __init__(
        self,
        http: AsyncHttpClient,
        config: ModusConfig,
        ops: RunOperations = WORKFLOW_RUN_OPERATIONS,
    ) -> None:
        self._http = http
        self._config = config
        self._ops = ops

    async def list(
        self,
        workflow_id: Union[int, str],
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        status: Optional[RunStatus] = None,
        timeframe: Optional[RunTimeframe] = None,
        approval_scope: Optional[ApprovalScope] = None,
        search: Optional[str] = None,
    ) -> AsyncPage[AgentRunListItem]:
        """
        List runs for a workflow.

        Args:
            workflow_id:     Numeric workflow id.
            page_size:       Maximum number of items to return (default 25, max 100).
            page_token:      Token from a previous page's ``next_page_token``; omit for the first page.
            status:          Filter by run status (e.g. ``"running"``, ``"awaiting_human"``,
                             ``"completed"``, ``"error"``, ``"cancelled"``, ``"all_executions"``).
            timeframe:       Filter by time window (e.g. ``"last_hour"``, ``"last_day"``, ``"last_week"``).
            approval_scope:  When ``status="awaiting_human"``, scope to ``"mine"`` or ``"all"``.
            search:          Free-text search filter.
        """
        validate_id(workflow_id, name="workflow_id")
        validate_page_size(page_size, max_page_size=100)
        return await self._list_page(
            workflow_id,
            page_size=page_size,
            page_token=page_token,
            status=status,
            timeframe=timeframe,
            approval_scope=approval_scope,
            search=search,
        )

    async def _list_page(
        self,
        workflow_id: Union[int, str],
        *,
        page_size: int,
        page_token: Optional[str],
        status: Optional[RunStatus],
        timeframe: Optional[RunTimeframe],
        approval_scope: Optional[ApprovalScope],
        search: Optional[str],
    ) -> AsyncPage[AgentRunListItem]:
        params = _runs_list_params(
            page_size, page_token, status, timeframe, approval_scope, search
        )
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.list,
                path_params={"id": workflow_id},
                query=params,
            ),
            self._config.max_retries,
        )
        wire = ListAutomationRunsResponseDto.model_validate(data)
        items = list(wire.runs)
        next_page_token = normalize_page_token(wire.next_page_token)
        return AsyncPage(
            items=items,
            next_page_token=next_page_token,
            _fetch_page=lambda tok: self._list_page(
                workflow_id,
                page_size=page_size,
                page_token=tok,
                status=status,
                timeframe=timeframe,
                approval_scope=approval_scope,
                search=search,
            ),
        )

    async def active(
        self,
        *,
        page_size: int = 50,
        page_token: Optional[str] = None,
    ) -> AsyncPage[ActiveConversationRun]:
        """
        List active conversation runs for the current user.

        Args:
            page_size:  Maximum number of active runs to return (default 50, max 100).
            page_token: Token from a previous page's ``next_page_token``; omit for the first page.
        """
        validate_page_size(page_size, max_page_size=100)
        return await self._active_page(page_size=page_size, page_token=page_token)

    async def _active_page(
        self,
        *,
        page_size: int,
        page_token: Optional[str],
    ) -> AsyncPage[ActiveConversationRun]:
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.active,
                query=aip_list_params(page_size, page_token),
            ),
            self._config.max_retries,
        )
        wire = ActiveRunsResponseDto.model_validate(data)
        return AsyncPage(
            items=list(wire.runs),
            next_page_token=normalize_page_token(wire.next_page_token),
            _fetch_page=lambda tok: self._active_page(
                page_size=page_size,
                page_token=tok,
            ),
        )

    async def active_by_session(
        self,
        session_ids: Sequence[str],
    ) -> List[ActiveConversationRun]:
        """
        Return active runs for the supplied conversation thread ids.

        Args:
            session_ids: Conversation thread ids to check; blanks and duplicates are ignored.
        """
        ids = _dedupe_session_ids(session_ids)
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.active_by_session,
                json_body={"sessionIds": ids},
            ),
            self._config.max_retries,
        )
        return list(ActiveRunsBySessionResponseDto.model_validate(data).runs)

    async def get(
        self,
        workflow_id: Union[int, str],
        run_id: str,
        *,
        temporal_run_id: Optional[str] = None,
    ) -> AgentRun:
        """
        Retrieve a Modus workflow run by ID.

        Args:
            workflow_id:      Numeric workflow id.
            run_id:           Run ID.
            temporal_run_id:  Optional Temporal run ID when disambiguating.
        """
        validate_id(workflow_id, name="workflow_id")
        if not run_id or not str(run_id).strip():
            raise ValidationError("run_id must be a non-empty string")
        query: Dict[str, Any] = {}
        if temporal_run_id is not None:
            query["temporalRunId"] = temporal_run_id
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.get,
                path_params={"id": workflow_id, "runId": run_id},
                query=query or None,
            ),
            self._config.max_retries,
        )
        return _parse_run(data)

    async def create(
        self,
        workflow_id: Union[int, str],
        body: Union[AgentRunCreateRequest, Mapping[str, Any]],
    ) -> AsyncIterator[RunEvent]:
        """
        Start a workflow run and stream its events.

        Args:
            workflow_id: Numeric workflow id.
            body:        Run request fields such as message, sessionId, config, and runId.
        """
        validate_id(workflow_id, name="workflow_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http,
                self._ops.create,
                path_params={"id": workflow_id},
                json_body=_request_body(body),
            )
        ):
            yield event

    async def create_scope(
        self,
        scope_id: Union[int, str],
        body: Union[SkillRunCreateRequest, Mapping[str, Any]],
    ) -> AsyncIterator[RunEvent]:
        """
        Start a scope run and stream its events.

        Args:
            scope_id: Numeric scope id.
            body:     Run request fields such as message, sessionId, config, and runId.
        """
        validate_id(scope_id, name="scope_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http,
                self._ops.create_scope,
                path_params={"id": scope_id},
                json_body=_request_body(body),
            )
        ):
            yield event

    async def create_modus(
        self, body: Union[ModusRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """
        Start a Modus run and stream its events.

        Args:
            body: Run request fields such as message, sessionId, config, and runId.
        """
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http,
                "ModusRunsController_create",
                json_body=_request_body(body),
            )
        ):
            yield event

    async def ask_dashboard(
        self, dashboard_id: str, body: Union[DashboardAssistantRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Ask about an authorized dashboard."""
        validate_id(dashboard_id, name="dashboard_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http, "DashboardAssistantController_createDashboard",
                path_params={"dashboardId": dashboard_id}, json_body=_stream_request_body(body),
            )
        ):
            yield event

    async def ask_dashboard_element(
        self, dashboard_id: str, element_id: str, body: Union[DashboardAssistantRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Ask about a selected dashboard element."""
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(element_id, name="element_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http, "DashboardAssistantController_create",
                path_params={"dashboardId": dashboard_id, "elementId": element_id}, json_body=_stream_request_body(body),
            )
        ):
            yield event

    async def edit_dashboard(
        self, dashboard_id: str, body: Union[DashboardCopilotRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Edit with the copilot on an authorized dashboard."""
        validate_id(dashboard_id, name="dashboard_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http, "DashboardCopilotController_createDashboard",
                path_params={"dashboardId": dashboard_id}, json_body=_stream_request_body(body),
            )
        ):
            yield event

    async def edit_dashboard_element(
        self, dashboard_id: str, element_id: str, body: Union[DashboardCopilotRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Edit with the copilot on a selected dashboard element."""
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(element_id, name="element_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http, "DashboardCopilotController_create",
                path_params={"dashboardId": dashboard_id, "elementId": element_id}, json_body=_stream_request_body(body),
            )
        ):
            yield event

    async def create_copilot(
        self, workflow_id: Union[int, str], body: Union[WorkflowCopilotRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Stream the requested workflow's builder turn."""
        validate_id(workflow_id, name="workflow_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http, "PublicWorkflowCopilotController_create",
                path_params={"workflowId": workflow_id}, json_body=_stream_request_body(body),
            )
        ):
            yield event

    async def create_browser_draft(
        self, body: Union[BrowserDraftRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Stream a replacement text proposal using the selected published scopes."""
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http, "BrowserDraftController_create", json_body=_stream_request_body(body)
            )
        ):
            yield event

    async def create_suggestion(
        self, suggestion_id: str, body: Union[ContextSuggestionRunCreateRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Start or continue an assistant discussion for a Context suggestion.

        Args:
            suggestion_id: ID of the suggestion to discuss.
            body: Message and optional ``sessionId`` to reuse for follow-up turns.

        Example:
            >>> events = client.workflows.runs.create_suggestion("SUGGESTION_ID", {
            ...     "message": "Explain the proposed change.",
            ...     "sessionId": "suggestion-discussion",
            ... })
        """
        validate_id(suggestion_id, name="suggestion_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http,
                "ContextSuggestionController_create",
                path_params={"suggestionId": suggestion_id},
                json_body=_stream_request_body(body),
            )
        ):
            yield event

    async def resume_suggestion(
        self, suggestion_id: str, run_id: str, body: Union[ResumeRunRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """Answer a change that is awaiting approval in a Context suggestion discussion.

        Args:
            suggestion_id: The suggestion discussed on the interrupted run.
            run_id: ID of the interrupted run.
            body: Decision and discussion session ID. An approval requires the exact
                ``approvalTarget`` from the pending event.

        Example:
            >>> events = client.workflows.runs.resume_suggestion("SUGGESTION_ID", "RUN_ID", {
            ...     "decision": "deny", "sessionId": "suggestion-discussion",
            ... })
        """
        validate_id(suggestion_id, name="suggestion_id")
        validate_id(run_id, name="run_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http,
                "ContextSuggestionController_resume",
                path_params={"suggestionId": suggestion_id, "runId": run_id},
                json_body={**_resume_body(body), "streamProtocolVersion": 2},
            )
        ):
            yield event

    async def resume(
        self, run_id: str, body: Union[ResumeRunRequest, Mapping[str, Any]]
    ) -> AsyncIterator[RunEvent]:
        """
        Resume a run paused for approval, a connection, or credential renewal, and stream the continuation.

        Args:
            run_id: ID of the interrupted run.
            body:   ``sessionId`` (required) and ``decision``; send no ``message``.
                    For ``reauthorize``, send ``interruptId`` from ``authorization_required``
                    using a fresh credential for the same caller.

        Raises:
            ValueError: ``sessionId`` is missing or blank (raised before any request).
        """
        validate_id(run_id, name="run_id")
        json_body = _resume_body(body)
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http,
                "ResumeRunsController_create",
                path_params={"runId": run_id},
                json_body=json_body,
            )
        ):
            yield event

    async def cancel(
        self, run_id: str, body: Union[CancelRunRequest, Mapping[str, Any], None] = None
    ) -> None:
        """
        Cancel a run.

        Args:
            run_id: Run ID to cancel.
            body:   Optional cancellation details.
        """
        validate_id(run_id, name="run_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "RunLifecycleController_cancel",
                path_params={"runId": run_id},
                json_body=_optional_body(body),
            ),
            self._config.max_retries,
        )

    async def interrupt(
        self,
        run_id: str,
        next_run: Union[FollowUpRunRequest, Mapping[str, Any]],
        *,
        last_seen_event_id: Optional[str] = None,
    ) -> RunAdmission:
        """
        Supersede a run's current turn with a follow-up turn (see the sync method).

        Args:
            run_id:             Run ID to interrupt.
            next_run:           The follow-up turn: ``message`` and ``sessionId``.
            last_seen_event_id: ID of the last event you rendered.

        Returns:
            The new run (``run_id``, ``status``).

        Raises:
            ValueError: ``sessionId`` is missing or blank (raised before any request).
        """
        validate_id(run_id, name="run_id")
        json_body = _interrupt_body(next_run, last_seen_event_id)
        return RunAdmissionResponseDto.model_validate(
            await async_with_retry(
                lambda: invoke_operation_async(
                    self._http,
                    "RunLifecycleController_interrupt",
                    path_params={"runId": run_id},
                    json_body=json_body,
                ),
                self._config.max_retries,
            )
        )

    async def edit_queued(self, run_id: str, next_run: Union[FollowUpRunRequest, Mapping[str, Any]]) -> RunAdmission:
        """
        Replace the turn of a run that is still queued (not yet started).

        Args:
            run_id:   Queued run ID.
            next_run: The replacement turn: ``message`` and ``sessionId``.

        Returns:
            The edited run (``run_id``, ``status``).

        Raises:
            ValueError: ``sessionId`` is missing or blank (raised before any request).
        """
        validate_id(run_id, name="run_id")
        json_body = _edit_queued_body(next_run)
        return RunAdmissionResponseDto.model_validate(
            await async_with_retry(
                lambda: invoke_operation_async(
                    self._http,
                    "RunLifecycleController_editQueued",
                    path_params={"runId": run_id},
                    json_body=json_body,
                ),
                self._config.max_retries,
            )
        )

    async def events(self, run_id: str) -> RunEventsPoll:
        """
        Poll a run's buffered events once (the JSON transport, not SSE).

        Args:
            run_id: Run ID to read.

        Returns:
            The poll response: ``events`` (each with its stream ``id`` and ``type``),
            ``cursor``, ``status`` and ``done``.
        """
        validate_id(run_id, name="run_id")
        return RunEventsPollResponseDto.model_validate(
            await async_with_retry(
                lambda: invoke_operation_async(
                    self._http,
                    "RunLifecycleController_events",
                    path_params={"runId": run_id},
                ),
                self._config.max_retries,
            )
        )

    async def stream(
        self, run_id: str, *, last_event_id: Optional[str] = None
    ) -> AsyncIterator[RunEvent]:
        """
        Reconnect to a run and stream its output events.

        Args:
            run_id: Run ID to follow.
            last_event_id: The ``id`` of the last event you handled; the stream resumes
                after it. Omit to replay the run from its first event.

        Example:
            >>> async for event in client.workflows.runs.stream(run_id, last_event_id=last_id):
            ...     handle(event)
            ...     last_id = event.id  # after handling it: reconnect with it if the connection drops
        """
        validate_id(run_id, name="run_id")
        async for event in _parse_events_async(
            invoke_operation_stream_async(
                self._http,
                "RunLifecycleController_stream",
                path_params={"runId": run_id},
                headers=_last_event_id_header(last_event_id),
            )
        ):
            yield event
