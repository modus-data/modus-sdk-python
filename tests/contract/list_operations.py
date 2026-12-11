"""
Registry of Python SDK AIP-158 list operations for contract tests.

Maps operationId → mock URL, response array key, and SDK invocation.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Literal, Optional, Union

from modus import Modus
from modus.management import ModusManagement
from tests.fixtures.api_shapes import (
    SAMPLE_AGENT,
    SAMPLE_CONTEXT_ITEM,
    SAMPLE_RUN,
    SAMPLE_SKILL,
)

ClientKind = Literal["modus", "management"]
Client = Union[Modus, ModusManagement]

OPENAPI_RELATIVE = "distribution/clients/typescript/modus-sdk/src/_generated/public-openapi.json"

REJECTED_LIST_RESPONSE_BODY: Dict[str, Any] = {
    "items": [],
    "nextCursor": None,
}

# Public GET operations with pageSize and a documented exception to SDK list coverage.
SDK_LIST_OPS_EXCLUDED: frozenset[str] = frozenset()

FORBIDDEN_RESPONSE_KEYS = frozenset({"items", "data", "results"})

SAMPLE_VALUE_ENTRY: Dict[str, Any] = {"index": 0, "value": 123}
SAMPLE_AUDIT_EVENT: Dict[str, Any] = {
    "id": "0192f3a4-7c1e-7a55-9d3e-2f1b6c8a9d10",
    "occurredAt": "2026-11-20T09:15:30.123Z",
    "action": "scopes.deploy",
    "resource": "/v1/scopes/sk_12/deploy",
    "actor": {"type": "user", "id": "user_1", "name": "ada@example.com"},
    "outcome": "success",
    "context": {"ip": "203.0.113.7"},
}

SAMPLE_MEMORY: Dict[str, Any] = {
    "id": "mem_01",
    "memory": "User prefers bullet points.",
}

SAMPLE_CONNECTION: Dict[str, Any] = {
    "id": "7a3f9d2c-1111-4000-a000-000000000abc",
    "name": "Production Warehouse",
    "type": "postgresql",
}

SAMPLE_SUGGESTION: Dict[str, Any] = {
    "id": "predefined:q1",
    "skill_id": 42,
    "label": "Revenue",
    "prompt": "Show me revenue",
}

SAMPLE_CONVERSATION_LIST_ITEM: Dict[str, Any] = {
    "threadId": "thread-0",
    "scopeId": 42,
    "firstMessage": "Hello",
    "title": None,
    "messageCount": 5,
    "createdAt": "2026-01-01T00:00:00.000Z",
    "updatedAt": "2026-01-01T00:00:00.000Z",
    "userIds": ["user-abc"],
}

SAMPLE_ACTIVE_RUN: Dict[str, Any] = {
    "runId": "run-active-1",
    "sessionId": "thread-0",
    "status": "running",
    "message": "Keep working",
    "createdAt": "2026-01-01T00:00:00.000Z",
    "updatedAt": "2026-01-01T00:00:01.000Z",
}


@dataclass(frozen=True)
class ListOperationSpec:
    """One SDK list surface covered by contract tests."""

    operation_id: str
    mock_url_suffix: str
    items_key: str
    wrong_items_key: str
    sample_item: Dict[str, Any]
    client_kind: ClientKind
    invoke: Callable[[Client], Any]
    expected_page_size: int = 25
    mock_base_url: Optional[str] = None
    # Workflow runs use a Pydantic wire model; non-AIP bodies raise ValidationError.
    bad_body_raises_pydantic: bool = False
    extra_success_fields: Optional[Dict[str, Any]] = None


def success_body(spec: ListOperationSpec) -> Dict[str, Any]:
    body: Dict[str, Any] = {
        spec.items_key: [spec.sample_item],
        "nextPageToken": None,
    }
    if spec.extra_success_fields:
        body.update(spec.extra_success_fields)
    return body


def wrong_key_body(spec: ListOperationSpec) -> Dict[str, Any]:
    body: Dict[str, Any] = {
        spec.wrong_items_key: [],
        "nextPageToken": None,
    }
    if spec.extra_success_fields:
        body.update(spec.extra_success_fields)
    return body


def _connections_invoke(client: Client) -> Any:
    return client.connections.list(page_size=25, page_token="tok_abc")


def _suggestions_invoke(client: Client) -> Any:
    return client.suggestions.list(page_size=5, page_token="tok_abc", scope_ids=[7, 42])


def _context_items_invoke(client: Client) -> Any:
    return client.context.items.list(page_size=25, page_token="tok_abc", context_type="note")


def _custom_context_items_invoke(client: Client) -> Any:
    return client.context.custom_items.list(page_size=25, page_token="tok_abc")


def _audit_events_invoke(client: Any) -> Any:
    return client.audit_events.list(page_size=25, page_token="tok_abc")


def _context_list_values_invoke(client: Client) -> Any:
    return client.context.items.list_values(
        "7a3f9d2c-1111-4000-a000-000000000abc",
        "metric",
        "amount",
        page_size=25,
        page_token="tok_abc",
    )


def _modus_conversations_invoke(client: Client) -> Any:
    return client.modus.conversations.list(
        page_size=25, page_token="tok_abc", kind="modus"
    )


def _scopes_invoke(client: Client) -> Any:
    return client.scopes.list(page_size=25, page_token="tok_abc")


def _workflows_invoke(client: Client) -> Any:
    return client.workflows.list(page_size=25, page_token="tok_abc")


def _tools_invoke(client: Client) -> Any:
    assert isinstance(client, ModusManagement)
    return client.tools.list(page_size=25, page_token="tok_abc")


def _workflow_runs_invoke(client: Client) -> Any:
    return client.workflows.runs.list(7, page_size=25, page_token="tok_abc")


def _active_workflow_runs_invoke(client: Client) -> Any:
    return client.workflows.runs.active(page_size=50, page_token="tok_abc")


def _scope_conversations_invoke(client: Client) -> Any:
    return client.scopes.conversations(42).list(page_size=25, page_token="tok_abc")


def _scope_memories_invoke(client: Client) -> Any:
    assert isinstance(client, ModusManagement)
    return client.scopes.memories(42).list(page_size=25, page_token="tok_abc")


def _scope_evaluations_invoke(client: Client) -> Any:
    assert isinstance(client, ModusManagement)
    return client.scopes.evaluations(42).list_runs(page_size=25, page_token="tok_abc")


SAMPLE_TOOL_CATALOG_ENTRY: Dict[str, Any] = {
    "id": "web_search",
    "displayName": "Web Search",
    "requiresConnection": False,
}

SAMPLE_FILE_UPLOAD: Dict[str, Any] = {
    "id": "7a3f9d2c-1111-4000-a000-000000000abc",
    "uploadId": "7a3f9d2c-1111-4000-a000-000000000abc",
    "status": "ready",
}


def _context_files_invoke(client: Client) -> Any:
    assert isinstance(client, ModusManagement)
    return client.context.files.list(page_size=25, page_token="tok_abc")


SAMPLE_EVAL_RUN: Dict[str, Any] = {
    "id": "run-1",
    "skillId": 42,
    "trigger": "manual",
    "status": "completed",
    "startedAt": "2026-07-09T12:00:00Z",
    "totalCases": 1,
    "passedCases": 1,
    "failedCases": 0,
    "isRegression": False,
}


SDK_AIP_LIST_OPERATIONS: List[ListOperationSpec] = [
    ListOperationSpec(
        operation_id="ScopeContextItemsController_list",
        mock_url_suffix="/api/v1/scopes/42/context-items",
        items_key="contextItems", wrong_items_key="scopes", sample_item=SAMPLE_CONTEXT_ITEM,
        client_kind="modus",
        invoke=lambda c: c.scopes.context_items(42).list(page_size=25, page_token="tok_abc"),
    ),
    ListOperationSpec(
        operation_id="ContextSuggestionsController_list",
        mock_url_suffix="/api/v1/context/suggestions",
        items_key="suggestions",
        wrong_items_key="skills",
        sample_item={'id': 'suggestion_1', 'fingerprint': 's-1', 'status': 'open', 'title': 'Sales', 'problem': 'Missing description', 'priority': 1, 'recommendedResolution': 'Add a description', 'alternativeResolutions': []},
        client_kind="management",
        invoke=lambda client: client.context.suggestions.list(page_size=25, page_token="tok_abc"),
    ),
    ListOperationSpec(
        operation_id="ScopeAccessRequestsController_list", mock_url_suffix="/api/v1/scopes/42/access-requests",
        items_key="requests", wrong_items_key="scopes", sample_item={'id': '00000000-0000-4000-a000-000000000001', 'scopeId': 42, 'requesterUserId': 'user_requester', 'requesterEmail': 'requester@example.com', 'requestedPermission': 'manage', 'message': 'Support review', 'status': 'pending', 'grantedPermission': None, 'responseMessage': '', 'createdAt': '2026-01-01T00:00:00Z', 'resolvedAt': None, 'ownerNotified': True, 'requesterNotified': False, 'durationMinutes': None, 'expiresAt': None}, client_kind="management",
        invoke=lambda c: c.scopes.access_requests(42).list(page_size=25, page_token="tok_abc"),
    ),
    ListOperationSpec(
        operation_id="ConnectionsController_list",
        mock_url_suffix="/api/v1/connections",
        items_key="connections",
        wrong_items_key="skills",
        sample_item=SAMPLE_CONNECTION,
        client_kind="modus",
        invoke=_connections_invoke,
    ),
    ListOperationSpec(
        operation_id="SuggestionsController_listApproved",
        mock_url_suffix="/api/v1/suggestions/questions",
        items_key="suggestions",
        wrong_items_key="skills",
        sample_item=SAMPLE_SUGGESTION,
        client_kind="modus",
        invoke=_suggestions_invoke,
        expected_page_size=5,
    ),
    ListOperationSpec(
        operation_id="ContextItemsController_list",
        mock_url_suffix="/api/v1/context/items",
        items_key="contextItems",
        wrong_items_key="skills",
        sample_item=SAMPLE_CONTEXT_ITEM,
        client_kind="modus",
        invoke=_context_items_invoke,
    ),
    ListOperationSpec(
        operation_id="CustomContextItemsController_list",
        mock_url_suffix="/api/v1/context/custom-items",
        items_key="contextItems",
        wrong_items_key="skills",
        sample_item=SAMPLE_CONTEXT_ITEM,
        client_kind="modus",
        invoke=_custom_context_items_invoke,
    ),
    ListOperationSpec(
        operation_id="CustomContextItemsController_list",
        mock_url_suffix="/api/v1/context/custom-items",
        items_key="contextItems",
        wrong_items_key="skills",
        sample_item=SAMPLE_CONTEXT_ITEM,
        client_kind="management",
        invoke=_custom_context_items_invoke,
    ),
    ListOperationSpec(
        operation_id="ContextItemsController_listValues",
        mock_url_suffix="/api/v1/context/items/7a3f9d2c-1111-4000-a000-000000000abc/values",
        items_key="values",
        wrong_items_key="skills",
        sample_item=SAMPLE_VALUE_ENTRY,
        client_kind="modus",
        invoke=_context_list_values_invoke,
    ),
    ListOperationSpec(
        operation_id="ModusConversationsController_list",
        mock_url_suffix="/api/v1/modus/conversations",
        items_key="conversations",
        wrong_items_key="skills",
        sample_item=SAMPLE_CONVERSATION_LIST_ITEM,
        client_kind="modus",
        invoke=_modus_conversations_invoke,
    ),
    # --- Scopes / Workflows (canonical public surface) ---
    ListOperationSpec(
        operation_id="AuditEventsController_list",
        mock_url_suffix="/api/v1/audit-events",
        items_key="auditEvents",
        wrong_items_key="skills",
        sample_item=SAMPLE_AUDIT_EVENT,
        client_kind="management",
        invoke=_audit_events_invoke,
    ),
    ListOperationSpec(
        operation_id="ScopesController_list",
        mock_url_suffix="/api/v1/scopes",
        items_key="scopes",
        wrong_items_key="workflows",
        sample_item=SAMPLE_SKILL,
        client_kind="modus",
        invoke=_scopes_invoke,
    ),
    ListOperationSpec(
        operation_id="ScopesController_list",
        mock_url_suffix="/api/v1/scopes",
        items_key="scopes",
        wrong_items_key="workflows",
        sample_item=SAMPLE_SKILL,
        client_kind="management",
        invoke=_scopes_invoke,
    ),
    ListOperationSpec(
        operation_id="ScopeConversationsController_list",
        mock_url_suffix="/api/v1/scopes/42/conversations",
        items_key="conversations",
        wrong_items_key="skills",
        sample_item=SAMPLE_CONVERSATION_LIST_ITEM,
        client_kind="modus",
        invoke=_scope_conversations_invoke,
    ),
    ListOperationSpec(
        operation_id="ScopeMemoriesController_list",
        mock_url_suffix="/api/v1/scopes/42/memories",
        items_key="memories",
        wrong_items_key="skills",
        sample_item=SAMPLE_MEMORY,
        client_kind="management",
        invoke=_scope_memories_invoke,
    ),
    ListOperationSpec(
        operation_id="EvaluationsController_listRuns",
        mock_url_suffix="/api/v1/scopes/42/evaluations/runs",
        items_key="runs",
        wrong_items_key="skills",
        sample_item=SAMPLE_EVAL_RUN,
        client_kind="management",
        invoke=_scope_evaluations_invoke,
    ),
    ListOperationSpec(
        operation_id="ContextFilesController_list",
        mock_url_suffix="/api/v1/context/files",
        items_key="files",
        wrong_items_key="skills",
        sample_item=SAMPLE_FILE_UPLOAD,
        client_kind="management",
        invoke=_context_files_invoke,
    ),
    # --- Workflows (/api/v1/workflows) ---
    ListOperationSpec(
        operation_id="WorkflowsController_list",
        mock_url_suffix="/api/v1/workflows",
        items_key="workflows",
        wrong_items_key="scopes",
        sample_item=SAMPLE_AGENT,
        client_kind="modus",
        invoke=_workflows_invoke,
    ),
    ListOperationSpec(
        operation_id="WorkflowsController_list",
        mock_url_suffix="/api/v1/workflows",
        items_key="workflows",
        wrong_items_key="scopes",
        sample_item=SAMPLE_AGENT,
        client_kind="management",
        invoke=_workflows_invoke,
    ),
    ListOperationSpec(
        operation_id="WorkflowRunsController_list",
        mock_url_suffix="/api/v1/workflows/7/runs",
        items_key="runs",
        wrong_items_key="skills",
        sample_item=SAMPLE_RUN,
        client_kind="modus",
        invoke=_workflow_runs_invoke,
        bad_body_raises_pydantic=True,
        extra_success_fields={"counts": {}},
    ),
    # --- Tools (/api/v1/tools) ---
    ListOperationSpec(
        operation_id="ToolsController_list",
        mock_url_suffix="/api/v1/tools",
        items_key="tools",
        wrong_items_key="scopes",
        sample_item=SAMPLE_TOOL_CATALOG_ENTRY,
        client_kind="management",
        invoke=_tools_invoke,
    ),
    ListOperationSpec(
        operation_id="RunLifecycleController_active",
        mock_url_suffix="/agent/v1/runs/active",
        items_key="runs",
        wrong_items_key="skills",
        sample_item=SAMPLE_ACTIVE_RUN,
        client_kind="modus",
        invoke=_active_workflow_runs_invoke,
        expected_page_size=50,
        mock_base_url="https://agent.getmodus.com",
        bad_body_raises_pydantic=True,
    ),
]

SDK_AIP_LIST_OPERATION_IDS: frozenset[str] = frozenset(
    {spec.operation_id for spec in SDK_AIP_LIST_OPERATIONS}
)
