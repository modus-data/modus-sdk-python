"""Tests for client.workflows.runs.list() and get()."""

import json

import httpx
import pytest
import respx
from modus import Modus, ValidationError
from modus._exceptions import (
    ConflictError,
    ModusError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
)
from modus.types.agent_runs import (
    ActiveConversationRun,
    AgentRun,
    AgentRunListItem,
    RunAdmission,
)
from modus.types.runs import AssistantContentResetEvent, BrowserDraftEvent, DoneEvent

BASE = "https://api.modus.com"
AGENT_BASE = "https://agent.modus.com"

SAMPLE_RUN = {
    "id": "wf_1:temporal-1",
    "workflowId": "wf_1",
    "temporalRunId": "temporal-1",
    "agentId": 7,
    "agentName": "Weekly Revenue Report",
    "agentType": "task",
    "status": "completed",
    "startedAt": "2026-01-01T00:00:00.000Z",
    "endedAt": "2026-01-01T01:00:00.000Z",
}


@respx.mock
def test_agents_runs_list(client):
    respx.get(f"{BASE}/api/v1/workflows/7/runs").mock(
        return_value=httpx.Response(
            200,
            json={
                "runs": [SAMPLE_RUN],
                "nextPageToken": "page-2",
                "counts": {"completed": 1},
            },
        )
    )
    page = client.workflows.runs.list(7, page_size=25)
    assert len(page) == 1
    item = page.items[0]
    assert isinstance(item, AgentRunListItem)
    assert item.id == "wf_1:temporal-1"
    assert item.status == "completed"
    assert page.next_page_token == "page-2"


@respx.mock
def test_agents_runs_list_passes_query_params(client):
    route = respx.get(f"{BASE}/api/v1/workflows/7/runs").mock(
        return_value=httpx.Response(
            200,
            json={"runs": [], "nextPageToken": None, "counts": {}},
        )
    )
    client.workflows.runs.list(7, page_size=10, status="completed", search="report")
    assert route.called
    params = dict(route.calls.last.request.url.params)
    assert params["pageSize"] == "10"
    assert params["status"] == "completed"
    assert params["search"] == "report"


@respx.mock
def test_agents_runs_list_empty_next_page_token(client):
    respx.get(f"{BASE}/api/v1/workflows/7/runs").mock(
        return_value=httpx.Response(
            200,
            json={"runs": [SAMPLE_RUN], "nextPageToken": "", "counts": {}},
        )
    )
    page = client.workflows.runs.list(7)
    assert page.has_next_page() is False


@respx.mock
def test_agents_runs_list_invalid_page_size(client):
    with pytest.raises(ValueError, match="page_size must be a positive int"):
        client.workflows.runs.list(7, page_size=0)


@respx.mock
def test_agents_runs_list_page_size_over_max(client):
    with pytest.raises(ValueError, match="page_size must be <= 100"):
        client.workflows.runs.list(7, page_size=101)


@respx.mock
def test_agents_runs_get(client):
    respx.get(f"{BASE}/api/v1/workflows/7/runs/wf_1%3Atemporal-1").mock(
        return_value=httpx.Response(200, json={**SAMPLE_RUN, "source": "history"})
    )
    run = client.workflows.runs.get(7, "wf_1:temporal-1")
    assert isinstance(run, AgentRun)
    assert run.agent_id == 7
    assert run.source == "history"


def test_agents_resource_has_runs(client):
    assert hasattr(client.workflows, "runs")
    assert hasattr(client.workflows.runs, "list")
    assert hasattr(client.workflows.runs, "active")
    assert hasattr(client.workflows.runs, "active_by_session")
    assert hasattr(client.workflows.runs, "get")
    assert hasattr(client.workflows.runs, "create")
    assert hasattr(client.workflows.runs, "cancel")


@respx.mock
def test_agents_runs_create_routes_to_agent_service():
    client = Modus(api_key="modus_test_key_abc123", base_url=BASE, agent_host=AGENT_BASE)
    route = respx.post(f"{AGENT_BASE}/agent/v1/workflows/7/runs").mock(
        return_value=httpx.Response(
            200,
            text='data: {"type":"done","runId":"run-1","threadId":"thread-1"}\n\n',
            headers={"content-type": "text/event-stream"},
        )
    )

    events = list(client.workflows.runs.create(7, {"message": "hello", "sessionId": "thread-1"}))

    assert route.called
    assert isinstance(events[0], DoneEvent)
    assert events[0].run_id == "run-1"


@respx.mock
def test_agents_runs_active_uses_agent_service():
    client = Modus(api_key="modus_test_key_abc123", base_url=BASE, agent_host=AGENT_BASE)
    route = respx.get(f"{AGENT_BASE}/agent/v1/runs/active").mock(
        return_value=httpx.Response(
            200,
            json={
                "runs": [
                    {
                        "runId": "run-active",
                        "sessionId": "thread-active",
                        "status": "running",
                        "message": "continue",
                        "createdAt": "2026-01-01T00:00:00.000Z",
                        "updatedAt": "2026-01-01T00:00:01.000Z",
                    }
                ],
                "nextPageToken": "page-2",
            },
        )
    )

    page = client.workflows.runs.active(page_size=10, page_token="tok_abc")

    assert route.called
    assert dict(route.calls.last.request.url.params) == {
        "pageSize": "10",
        "pageToken": "tok_abc",
    }
    assert isinstance(page.items[0], ActiveConversationRun)
    assert page.items[0].run_id == "run-active"
    assert page.next_page_token == "page-2"


@respx.mock
def test_agents_runs_active_by_session_uses_agent_service():
    client = Modus(api_key="modus_test_key_abc123", base_url=BASE, agent_host=AGENT_BASE)
    route = respx.post(f"{AGENT_BASE}/agent/v1/runs/active-by-session").mock(
        return_value=httpx.Response(200, json={"runs": []})
    )

    runs = client.workflows.runs.active_by_session(
        ["thread-active", " thread-active ", ""]
    )

    assert route.called
    assert json.loads(route.calls.last.request.content.decode()) == {
        "sessionIds": ["thread-active"]
    }
    assert runs == []


@respx.mock
def test_agents_runs_cancel_uses_agent_service():
    client = Modus(api_key="modus_test_key_abc123", base_url=BASE, agent_host=AGENT_BASE)
    route = respx.post(f"{AGENT_BASE}/agent/v1/runs/run-1/cancel").mock(
        return_value=httpx.Response(204)
    )

    client.workflows.runs.cancel("run-1")

    assert route.called


def _agent_client(max_retries: int = 0) -> Modus:
    return Modus(
        api_key="modus_test_key_abc123",
        base_url=BASE,
        agent_host=AGENT_BASE,
        max_retries=max_retries,
    )


@respx.mock
def test_runs_interrupt_sends_the_follow_up_turn_and_returns_the_new_run():
    route = respx.post(f"{AGENT_BASE}/agent/v1/runs/run-1/interrupt").mock(
        return_value=httpx.Response(202, json={"runId": "run-steer", "status": "pending"})
    )

    admitted = _agent_client().workflows.runs.interrupt(
        "run-1",
        {"message": "Only count EMEA.", "sessionId": "thread-1"},
        last_seen_event_id="1717000000000-0",
    )

    assert isinstance(admitted, RunAdmission)
    assert (admitted.run_id, admitted.status) == ("run-steer", "pending")
    sent = json.loads(route.calls.last.request.content)
    assert sent["lastSeenEventId"] == "1717000000000-0"
    assert sent["nextRun"]["message"] == "Only count EMEA."
    assert sent["nextRun"]["sessionId"] == "thread-1"
    assert sent["nextRun"]["runId"]


@respx.mock
def test_runs_interrupt_retry_reuses_the_pinned_run_id():
    route = respx.post(f"{AGENT_BASE}/agent/v1/runs/run-1/interrupt").mock(
        side_effect=[
            httpx.Response(500, json={"error": {"code": "INTERNAL_ERROR", "message": "boom"}}),
            httpx.Response(202, json={"runId": "run-steer", "status": "pending"}),
        ]
    )

    _agent_client(max_retries=1).workflows.runs.interrupt(
        "run-1", {"message": "m", "sessionId": "thread-1"}
    )

    assert route.call_count == 2
    first, second = (json.loads(call.request.content) for call in route.calls)
    assert second["nextRun"]["runId"] == first["nextRun"]["runId"]


@respx.mock
def test_runs_edit_queued_sends_the_replacement_turn_and_returns_the_run():
    route = respx.post(f"{AGENT_BASE}/agent/v1/runs/run-q/queue-edit").mock(
        return_value=httpx.Response(200, json={"runId": "run-q", "status": "queued"})
    )

    edited = _agent_client().workflows.runs.edit_queued(
        "run-q", {"message": "edited", "sessionId": "thread-1"}
    )

    assert (edited.run_id, edited.status) == ("run-q", "queued")
    assert json.loads(route.calls.last.request.content) == {
        "nextRun": {"message": "edited", "sessionId": "thread-1"}
    }


@respx.mock
async def test_async_runs_interrupt_pins_the_run_id_and_returns_the_new_run():
    from modus import AsyncModus

    route = respx.post(f"{AGENT_BASE}/agent/v1/runs/run-1/interrupt").mock(
        return_value=httpx.Response(202, json={"runId": "run-steer", "status": "pending"})
    )
    client = AsyncModus(api_key="modus_test_key_abc123", base_url=BASE, agent_host=AGENT_BASE)

    admitted = await client.workflows.runs.interrupt(
        "run-1", {"message": "m", "sessionId": "thread-1"}
    )

    assert admitted.run_id == "run-steer"
    assert json.loads(route.calls.last.request.content)["nextRun"]["runId"]
    with pytest.raises(ValueError, match="sessionId"):
        await client.workflows.runs.edit_queued("run-1", {"message": "m"})


@pytest.mark.parametrize(
    "call",
    [
        lambda runs: runs.interrupt("run-1", {"message": "m", "sessionId": " "}),
        lambda runs: runs.edit_queued("run-1", {"message": "m"}),
        lambda runs: list(runs.resume("run-1", {"decision": "approve"})),
    ],
    ids=["interrupt", "edit_queued", "resume"],
)
@respx.mock
def test_runs_continuations_refuse_a_missing_session_id_before_any_request(call):
    # No route is mocked, so a request would raise respx's error instead of ValidationError.
    with pytest.raises(ValidationError, match="sessionId"):
        call(_agent_client().workflows.runs)


@respx.mock
def test_runs_resume_sends_the_decision_without_a_message():
    route = respx.post(f"{AGENT_BASE}/agent/v1/runs/run-1/resume").mock(
        return_value=httpx.Response(
            200,
            text='data: {"type":"done","runId":"run-c","threadId":"thread-1"}\n\n',
            headers={"content-type": "text/event-stream"},
        )
    )

    list(
        _agent_client().workflows.runs.resume(
            "run-1", {"decision": "approve", "sessionId": "thread-1"}
        )
    )

    sent = json.loads(route.calls.last.request.content)
    assert sent["sessionId"] == "thread-1"
    assert "message" not in sent


@respx.mock
def test_agents_workflow_actions_execute_routes_to_agent_service():
    client = Modus(api_key="modus_test_key_abc123", base_url=BASE, agent_host=AGENT_BASE)
    route = respx.post(f"{AGENT_BASE}/agent/v1/workflow-actions").mock(
        return_value=httpx.Response(
            200,
            text='data: {"type":"done","runId":"wf-action-1","threadId":"thread-1"}\n\n',
            headers={"content-type": "text/event-stream"},
        )
    )

    events = list(
        client.workflows.workflow_actions.execute(
            {
                "organizationId": "org_123",
                "sessionId": "thread-1",
                "workflowAction": {"type": "noop"},
            }
        )
    )

    assert route.called
    assert isinstance(events[0], DoneEvent)
    assert events[0].run_id == "wf-action-1"


# agent-service admits a run before the first response byte, so a rejected
# stream POST is a plain HTTP error with the standard envelope (these are its bytes).
_ADMISSION_REJECTIONS = [
    (400, "BAD_REQUEST", "Message, images, or documents required", ModusError),
    (403, "FORBIDDEN", "Not a member of this organization", PermissionDeniedError),
    (404, "NOT_FOUND", "Scope 17 not found", NotFoundError),
    (409, "CONFLICT", "Idempotency key run-1 conflicts with an existing run", ConflictError),
    (429, "RATE_LIMITED", "Conversation has 20 non-terminal runs", RateLimitError),
]


def _admission_rejection(status: int, code: str, message: str) -> httpx.Response:
    return httpx.Response(
        status,
        json={"error": {"code": code, "status": "X", "message": message, "requestId": "req_1"}},
    )


@pytest.mark.parametrize(("status", "code", "message", "error_class"), _ADMISSION_REJECTIONS)
@respx.mock
def test_run_stream_refused_raises_typed_error(client, status, code, message, error_class):
    respx.post(f"{BASE}/agent/v1/modus/runs").mock(
        return_value=_admission_rejection(status, code, message)
    )
    with pytest.raises(error_class) as raised:
        list(client.workflows.runs.create_modus({"message": "hi", "sessionId": "s1"}))
    assert raised.value.status_code == status
    assert message in str(raised.value)


@pytest.mark.parametrize(("status", "code", "message", "error_class"), _ADMISSION_REJECTIONS)
@respx.mock
async def test_async_run_stream_refused_raises_typed_error(
    async_client, status, code, message, error_class
):
    respx.post(f"{BASE}/agent/v1/modus/runs").mock(
        return_value=_admission_rejection(status, code, message)
    )
    with pytest.raises(error_class) as raised:
        async for _ in async_client.workflows.runs.create_modus(
            {"message": "hi", "sessionId": "s1"}
        ):
            pass
    assert raised.value.status_code == status
    assert message in str(raised.value)


_SSE_HEADERS = {"content-type": "text/event-stream"}
_RESUMED_BODY = 'id: 7-1\ndata: {"type":"done","runId":"r1","threadId":"t1"}\n\n'


@respx.mock
def test_dashboard_assistant_and_copilot_stream_pinned_targets(client):
    base = f"{BASE}/agent/v1/context/dashboards/dashboard"
    paths = [
        f"{base}/assistant/runs",
        f"{base}/elements/tile/assistant/runs",
        f"{base}/copilot/runs",
        f"{base}/elements/tile/copilot/runs",
    ]
    routes = [
        respx.post(path).mock(return_value=httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY))
        for path in paths
    ]
    ask = {"message": "Explain revenue", "sessionId": "turn", "view": {"filters": {"region": "West"}}}
    edit = {"message": "Move the tile", "sessionId": "turn"}
    runs = client.workflows.runs
    for events in (
        runs.ask_dashboard("dashboard", ask),
        runs.ask_dashboard_element("dashboard", "tile", ask),
        runs.edit_dashboard("dashboard", edit),
        runs.edit_dashboard_element("dashboard", "tile", edit),
    ):
        assert list(events)[0].type == "done"
    assert [json.loads(route.calls.last.request.content) for route in routes] == [
        {**body, "streamProtocolVersion": 2} for body in (ask, ask, edit, edit)
    ]


@respx.mock
async def test_async_dashboard_requests_and_preserves_provider_retry_reset(async_client):
    reset = json.dumps({
        "type": "assistant_content_reset", "content": "replacement",
        "attempt": 2, "reason": "provider_stream_failed",
    })
    route = respx.post(f"{BASE}/agent/v1/context/dashboards/dashboard/assistant/runs").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=f"data: {reset}\n\n{_RESUMED_BODY}")
    )
    request = {"message": "Explain revenue", "sessionId": "turn", "view": {"filters": {}}}
    events = [event async for event in async_client.workflows.runs.ask_dashboard("dashboard", request)]
    assert events[0] == AssistantContentResetEvent(content="replacement", attempt=2)
    assert json.loads(route.calls.last.request.content) == {**request, "streamProtocolVersion": 2}


@respx.mock
def test_browser_draft_stream_returns_typed_replacement(client):
    proposal = {
        "kind": "browser_edit", "status": "awaiting_user_application",
        "targetId": "reply", "expectedValue": "Before", "text": "After",
    }
    tool = {"toolName": "propose_browser_edit", "success": True, "result": json.dumps(proposal)}
    frame = json.dumps({"type": "tool_end", "tool": tool})
    route = respx.post(f"{BASE}/agent/v1/browser/drafts/runs").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=f"id: 7-0\ndata: {frame}\n\n{_RESUMED_BODY}")
    )
    request = {
        "message": "Draft this", "sessionId": "session", "subordinateSkillIds": [42],
        "target": {"id": "reply", "value": "Before"},
    }
    events = list(client.workflows.runs.create_browser_draft(request))
    assert events[0] == BrowserDraftEvent(target_id="reply", expected_value="Before", text="After", id="7-0")
    assert json.loads(route.calls.last.request.content) == {**request, "streamProtocolVersion": 2}


@respx.mock
def test_context_suggestion_discuss_and_resume_share_the_session(client):
    base = f"{BASE}/agent/v1/context/suggestions/example-id/runs"
    response = httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY)
    start = respx.post(base).mock(return_value=response)
    resume = respx.post(f"{base}/r1/resume").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY)
    )
    session_id = "suggestion-discussion"
    events = list(client.workflows.runs.create_suggestion(
        "example-id", {"message": "Explain the change", "sessionId": session_id}
    ))
    continuation = list(client.workflows.runs.resume_suggestion(
        "example-id", events[0].run_id, {"decision": "deny", "sessionId": session_id}
    ))
    assert start.called
    assert isinstance(continuation[0], DoneEvent)
    body = json.loads(resume.calls.last.request.content)
    assert body["decision"] == "deny"
    assert body["sessionId"] == session_id
    assert body["streamProtocolVersion"] == 2
    assert json.loads(start.calls.last.request.content)["streamProtocolVersion"] == 2


@respx.mock
def test_run_stream_resumes_after_an_event_id(client):
    route = respx.get(f"{BASE}/agent/v1/runs/r1/stream").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY)
    )
    events = list(client.workflows.runs.stream("r1", last_event_id="7-0"))
    assert route.calls.last.request.headers["last-event-id"] == "7-0"
    assert [(e.type, e.id) for e in events] == [("done", "7-1")]


@respx.mock
def test_run_stream_without_an_event_id_sends_no_last_event_id(client):
    route = respx.get(f"{BASE}/agent/v1/runs/r1/stream").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY)
    )
    list(client.workflows.runs.stream("r1"))
    assert "last-event-id" not in route.calls.last.request.headers


@respx.mock
async def test_async_run_stream_resumes_after_an_event_id(async_client):
    route = respx.get(f"{BASE}/agent/v1/runs/r1/stream").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY)
    )
    events = [e async for e in async_client.workflows.runs.stream("r1", last_event_id="7-0")]
    assert route.calls.last.request.headers["last-event-id"] == "7-0"
    assert [(e.type, e.id) for e in events] == [("done", "7-1")]


@respx.mock
def test_stale_resume_is_refused_before_any_stream(client):
    respx.post(f"{BASE}/agent/v1/runs/r1/resume").mock(
        return_value=_admission_rejection(
            409, "CONFLICT", "No write approval is pending for this conversation."
        )
    )
    with pytest.raises(ConflictError) as raised:
        list(client.workflows.runs.resume("r1", {"sessionId": "s1", "decision": "approve"}))
    assert raised.value.code == "CONFLICT"
    assert raised.value.request_id == "req_1"


_POLL = {
    "events": [{"id": "1-0", "type": "token", "content": "hi"}],
    "cursor": "1-0",
    "status": "running",
    "done": False,
}


@respx.mock
def test_runs_events_returns_the_json_poll_response():
    route = respx.get(f"{AGENT_BASE}/agent/v1/runs/run-1/events").mock(
        return_value=httpx.Response(200, json=_POLL)
    )

    poll = _agent_client().workflows.runs.events("run-1")

    assert route.called
    assert (poll.cursor, poll.status, poll.done) == ("1-0", "running", False)
    assert [(e.id, e.type) for e in poll.events] == [("1-0", "token")]
    assert poll.events[0].model_extra == {"content": "hi"}


@respx.mock
async def test_async_runs_events_returns_the_json_poll_response():
    from modus import AsyncModus

    respx.get(f"{AGENT_BASE}/agent/v1/runs/run-1/events").mock(
        return_value=httpx.Response(200, json=_POLL)
    )
    client = AsyncModus(api_key="modus_test_key_abc123", base_url=BASE, agent_host=AGENT_BASE)

    poll = await client.workflows.runs.events("run-1")

    assert (poll.cursor, poll.done) == ("1-0", False)
    assert poll.events[0].type == "token"


@respx.mock
def test_run_create_accepts_the_request_model(client):
    from modus.types.agent_runs import ResumeRunRequest, SkillRunCreateRequest

    route = respx.post(f"{BASE}/agent/v1/scopes/7/runs").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY)
    )
    list(client.workflows.runs.create_scope(7, SkillRunCreateRequest(message="hi", session_id="s-1")))
    assert json.loads(route.calls.last.request.content) == {"message": "hi", "sessionId": "s-1"}

    resume = respx.post(f"{BASE}/agent/v1/runs/r1/resume").mock(
        return_value=httpx.Response(200, headers=_SSE_HEADERS, text=_RESUMED_BODY)
    )
    list(client.workflows.runs.resume("r1", ResumeRunRequest(session_id="s-1", decision="approve")))
    assert json.loads(resume.calls.last.request.content) == {
        "sessionId": "s-1",
        "decision": "approve",
    }
