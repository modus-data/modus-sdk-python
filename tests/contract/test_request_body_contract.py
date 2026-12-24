"""Write-direction alignment: the SDK must never send a body field the API rejects.

For every write endpoint, the set of fields the SDK *can* put in the request body
must be a subset of the fields the OpenAPI request schema allows. The backend uses
a strict allow-list (``forbidNonWhitelisted``), so an extra field is a hard 400 for
every caller.

This is the test that would have caught ``context.items.update`` sending ``title``
and ``verificationStatus`` (both rejected by the server).
"""

from __future__ import annotations

import json
from importlib import import_module
from pathlib import Path
from typing import Dict, Set, Type

import pytest
from modus._generated.models import (
    ActiveRunsBySessionDto,
    AgentRunDto,
    BatchCreateCustomContextItemRelationsDto,
    BatchCreateCustomContextItemsDto,
    BatchDeleteCustomContextItemsDto,
    BatchUpdateCustomItemsDto,
    BrowserDraftRunDto,
    CancelRunDto,
    ComposeSkillContextRequestDto,
    CopilotRunDto,
    CreateCustomContextItemDto,
    DashboardAssistantRunDto,
    DashboardCopilotRunDto,
    DeleteCustomRelationsDto,
    DeleteCustomUidsDto,
    EditQueuedRunDto,
    ExportAuditEventsDto,
    InterruptRunDto,
    McpExposureCatalogRequestDto,
    ModusContextRequestDto,
    ModusRunDto,
    MoveCustomItemDto,
    PruneCustomCollectionDto,
    ResumeRunDto,
    RunEnvelopeDto,
    SkillRunDto,
    TriggerEvaluationRunDto,
    UpdateCustomContextItemDto,
    UpdateEvaluationConfigDto,
    WorkflowActionDto,
)
from modus.management.resources.scopes._update_body import (
    _ScopeCreateBody,
    _ScopeUpdateBody,
)
from modus.management.resources.workflows._update_body import (
    _WorkflowCreateBody,
    _WorkflowUpdateBody,
)
from modus.management.types.context import ContextItemUpdate
from modus.management.types.memories import MemorySearchRequest, MemoryUpdate
from pydantic import BaseModel

_HTTP_METHODS = {"get", "post", "put", "patch", "delete"}


def _model_wire_fields(model: Type[BaseModel]) -> Set[str]:
    """Wire-level (aliased) field names the model serializes to."""
    return set(model.model_json_schema(by_alias=True).get("properties", {}).keys())


# operationId -> the field names the SDK may send in the request body.
# Model-backed bodies are derived from the model; inline-dict bodies are listed
# explicitly (these mirror exactly what the resource method can put on the wire).
SDK_REQUEST_BODY_FIELDS: Dict[str, Set[str]] = {
    "ToolAccessController_replace": {"exclusions"},
    "ScopeAccessRequestsController_create": {"permission", "message", "durationMinutes"},
    "ScopeAccessRequestsController_resolve": {"status", "permission", "message"},
    "IngestedDataController_upload": {"integration_type", "request", "response"},
    "ContextItemsController_update": _model_wire_fields(ContextItemUpdate),
    "ContextItemsController_move": {"destinationFolderUid", "destinationFolderPath"},
    "ContextItemAccessController_updateAccess": {"visibility", "groupPermissions", "sharedWith"},
    "ModusContextComposeController_compose": _model_wire_fields(ModusContextRequestDto),
    "ModusContextController_compose": _model_wire_fields(ModusContextRequestDto),
    "SuggestionsController_recordEvent": {
        "eventType",
        "source",
        "skillId",
        "threadId",
        "metadata",
    },
    "ModusRunsController_create": _model_wire_fields(ModusRunDto),
    "ResumeRunsController_create": _model_wire_fields(ResumeRunDto),
    "RunLifecycleController_activeBySession": _model_wire_fields(
        ActiveRunsBySessionDto
    ),
    "RunLifecycleController_cancel": _model_wire_fields(CancelRunDto),
    "RunLifecycleController_interrupt": _model_wire_fields(InterruptRunDto),
    "RunLifecycleController_editQueued": _model_wire_fields(EditQueuedRunDto),
    "WorkflowActionsController_execute": _model_wire_fields(WorkflowActionDto),
    "WorkflowActionsController_cancel": _model_wire_fields(CancelRunDto),
    "ContextItemsController_lookup": {"contextType", "dataPath", "contentProjection"},
    "ContextItemsQueryController_query": {"sql", "maxRows"},
    "ContextCreatorsController_createNote": {"title", "content"},
    "ContextCreatorsController_createSavedQuery": {
        "name",
        "connectionId",
        "query",
        "description",
        "path",
    },
    "ContextCreatorsController_createLink": {"url", "title", "isCrawl", "pageLimit"},
    "CustomContextItemsController_create": _model_wire_fields(
        CreateCustomContextItemDto
    ),
    "CustomContextItemsController_batchCreate": _model_wire_fields(
        BatchCreateCustomContextItemsDto
    ),
    "CustomManagementController_batchUpdate": _model_wire_fields(BatchUpdateCustomItemsDto),
    "CustomContextItemsController_prune": _model_wire_fields(PruneCustomCollectionDto),
    "CustomManagementController_deleteRelations": _model_wire_fields(DeleteCustomRelationsDto),
    "CustomManagementController_deleteByUids": _model_wire_fields(DeleteCustomUidsDto),
    "CustomManagementController_move": _model_wire_fields(MoveCustomItemDto),
    "CustomContextItemsController_batchDelete": _model_wire_fields(
        BatchDeleteCustomContextItemsDto
    ),
    "CustomContextItemsController_createRelations": _model_wire_fields(
        BatchCreateCustomContextItemRelationsDto
    ),
    "CustomContextItemsController_update": _model_wire_fields(
        UpdateCustomContextItemDto
    ),
    "ContextFilesController_finalize": {"fileName", "folderPath"},
    "ContextFilesController_finalizeMany": {"uploads"},
    "ContextFilesController_uploadUrl": {"fileName", "contentType", "fileSize"},
    "ContextFilesController_uploadUrls": {"files"},
    "ContextFilesController_uploadFromUrl": {"url", "fileName", "folderPath"},
    "ContextFilesController_uploadFromUrls": {"urls"},
    "DashboardsController_createElement": {"expectedRevision", "kind", "title", "layout"},
    "DashboardsController_updateElement": {"expectedRevision", "patch"},
    "DashboardsController_updateLayout": {"expectedRevision", "elements"},
    "DashboardsController_create": {"title", "description", "definition", "access"},
    "DashboardsController_updateDraft": {"expectedRevision", "title", "description", "definition"},
    "DashboardsController_publish": {"expectedRevision"},
    "DashboardsController_updateAccess": {"visibility", "groupPermissions", "sharedWith"},
    "DashboardsController_transferOwnership": {"newOwnerUserId"},
    # --- Scopes (/api/v1/scopes; request schemas share the generated *Skill* DTOs) ---
    "ScopesController_create": _model_wire_fields(_ScopeCreateBody),
    "ScopesController_update": _model_wire_fields(_ScopeUpdateBody),
    "ScopesController_addEvaluationCase": {"id", "task", "expectedOutput"},
    "ScopesController_updateEvaluationCase": {"task", "expectedOutput"},
    "ScopeContextComposeController_compose": _model_wire_fields(ComposeSkillContextRequestDto),
    "ScopeContextController_compose": _model_wire_fields(ComposeSkillContextRequestDto),
    "ScopeMemoriesController_search": _model_wire_fields(MemorySearchRequest),
    "ScopeMemoriesController_update": _model_wire_fields(MemoryUpdate),
    "EvaluationsController_triggerRun": _model_wire_fields(TriggerEvaluationRunDto),
    "EvaluationsController_updateConfig": _model_wire_fields(UpdateEvaluationConfigDto),
    "ScopeRunsController_create": _model_wire_fields(SkillRunDto),
    "ContextSuggestionsController_approve": {"optionIndex", "acceptChangedSources"},
    "ScopeSupervisionController_set": {"subordinateAgentIds"},
    "ScopeSupervisionController_setActive": {"subordinateAgentIds"},
    "ScopeInterfacesController_add": {"type", "name", "config"},
    "ScopeInterfacesController_update": {"name", "config"},
    "ScopesController_requestOwnershipTransfer": {"newOwnerUserId"},
    "ScopesController_patchMcpConfig": {"config"},
    "ScopesController_mcpExposureCatalog": _model_wire_fields(McpExposureCatalogRequestDto),
    # Deploy takes an optional body; the SDK sends none (empty body), which the
    # server accepts. Registered explicitly so the contract guard stays honest.
    "ScopesController_applySelectionOps": {"ops", "toolset", "validateOnly"},
    "ScopesController_deploy": set(),
    # --- Workflows (/api/v1/workflows; request schemas share the generated *Agent* DTOs) ---
    "WorkflowsController_create": _model_wire_fields(_WorkflowCreateBody),
    "WorkflowsController_update": _model_wire_fields(_WorkflowUpdateBody),
    "WorkflowRunsController_create": _model_wire_fields(AgentRunDto),
    "WorkflowsController_toggle": {"active"},
    "WorkflowInterfacesController_add": {"type", "name", "config"},
    "WorkflowInterfacesController_update": {"name", "config"},
    "WorkflowsController_requestOwnershipTransfer": {"newOwnerUserId"},
    "WorkflowsController_deploy": set(),
    "AuditEventsController_export": _model_wire_fields(ExportAuditEventsDto),
    "BrowserDraftController_create": _model_wire_fields(BrowserDraftRunDto),
    "ConnectionCapabilitiesController_preparePublicApprovalDelivery": {"approverEmail"},
    "ConnectionCapabilitiesController_readConnection": {"input"},
    "ContextSuggestionController_create": _model_wire_fields(RunEnvelopeDto),
    "ContextSuggestionController_resume": _model_wire_fields(ResumeRunDto),
    "DashboardAssistantController_create": _model_wire_fields(DashboardAssistantRunDto),
    "DashboardAssistantController_createDashboard": _model_wire_fields(DashboardAssistantRunDto),
    "DashboardCopilotController_create": _model_wire_fields(DashboardCopilotRunDto),
    "DashboardCopilotController_createDashboard": _model_wire_fields(DashboardCopilotRunDto),
    "PublicScopeBuilderController_create": {"message", "organizationId", "sessionId", "streamProtocolVersion"},
    "PublicScopeBuilderController_resume": {"approvalTarget", "decision", "sessionId", "streamProtocolVersion"},
    "PublicWorkflowCopilotController_create": _model_wire_fields(CopilotRunDto),
}


_SURFACE = json.loads((Path(__file__).resolve().parents[4] / "sdk-surface.json").read_text())


def _generated_request_body_fields() -> Dict[str, Set[str]]:
    fields: Dict[str, Set[str]] = {}
    for operation_id, operation in _SURFACE["operations"].items():
        if operation["mode"] != "generated":
            continue
        for exposure in operation["exposures"]:
            if exposure.get("emptyBody"):
                fields.setdefault(operation_id, set())
            body = exposure.get("body")
            if body:
                type_name = body["type"]
                hint = _SURFACE["types"][type_name]
                model = getattr(import_module(hint["py"]), hint.get("pyName", type_name))
                fields.setdefault(operation_id, set()).update(_model_wire_fields(model))
    return fields


for _operation_id, _fields in _generated_request_body_fields().items():
    SDK_REQUEST_BODY_FIELDS.setdefault(_operation_id, set()).update(_fields)


def _resolve(openapi: dict, node: dict) -> dict:
    if "$ref" in node:
        target: object = openapi
        for part in node["$ref"].lstrip("#/").split("/"):
            target = target[part]  # type: ignore[index]
        return target  # type: ignore[return-value]
    return node


def _schema_properties(openapi: dict, schema: dict) -> Set[str]:
    """Collect property names from a schema, recursing through composed refs."""
    schema = _resolve(openapi, schema)
    props: Set[str] = set(schema.get("properties", {}).keys())
    for combinator in ("allOf", "anyOf", "oneOf"):
        for sub in schema.get(combinator, []):
            props |= _schema_properties(openapi, sub)
    return props


def _request_body_properties(openapi: dict, operation_id: str) -> Set[str]:
    for path_item in openapi.get("paths", {}).values():
        for method, op in path_item.items():
            if method not in _HTTP_METHODS or not isinstance(op, dict):
                continue
            if op.get("operationId") != operation_id:
                continue
            rb = op.get("requestBody")
            if not rb:
                return set()
            rb = _resolve(openapi, rb)
            props: Set[str] = set()
            for media in rb.get("content", {}).values():
                props |= _schema_properties(openapi, media.get("schema", {}))
            return props
    raise AssertionError(f"operationId {operation_id!r} not found in spec")


@pytest.mark.parametrize("operation_id", sorted(SDK_REQUEST_BODY_FIELDS))
def test_sdk_request_body_is_subset_of_spec(openapi: dict, operation_id: str) -> None:
    sdk_fields = SDK_REQUEST_BODY_FIELDS[operation_id]
    spec_fields = _request_body_properties(openapi, operation_id)
    extra = sdk_fields - spec_fields
    assert not extra, (
        f"{operation_id}: the SDK can send fields the API does not accept "
        f"(the server rejects unknown fields with 400): {sorted(extra)}.\n"
        f"Allowed by spec: {sorted(spec_fields)}"
    )


def test_every_mapped_write_endpoint_has_a_body_contract(openapi: dict) -> None:
    # Keep this registry honest: if we map a new write endpoint, force a body check.
    operations = {
        oid
        for oid, row in _SURFACE["operations"].items()
        if row["mode"] != "excluded"
    }

    def _has_request_body(operation_id: str) -> bool:
        for path_item in openapi.get("paths", {}).values():
            for method, op in path_item.items():
                if (
                    method in _HTTP_METHODS
                    and isinstance(op, dict)
                    and op.get("operationId") == operation_id
                ):
                    return bool(op.get("requestBody"))
        return False

    missing = {
        oid
        for oid in operations
        if _has_request_body(oid)
        and oid not in SDK_REQUEST_BODY_FIELDS
    }
    assert not missing, (
        "Mapped write endpoints without a body contract in SDK_REQUEST_BODY_FIELDS: "
        f"{sorted(missing)}"
    )
