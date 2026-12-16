"""Every ``"mode": "generated"`` exposure in ``sdk-surface.json`` is wired by a generated base.

The method must be inherited rather than hand-written on the public class, and the call must
reach the HTTP method, path and query parameters the OpenAPI spec declares for its operation.
"""

from __future__ import annotations

import importlib
import json
import keyword
import re
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator, Dict, List, Optional, Tuple

import httpx
import pytest
import respx
from modus import AsyncModus, Modus
from modus._generated.operations import OPERATIONS
from modus.management import AsyncModusManagement, ModusManagement
from modus.types.tables import ManagedTableQueryResult

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from emit_sdk_resources import (  # noqa: E402
    _QUERY_ARG_TYPES,
    DEFAULT_SPEC,
    _spec_docs,
)

_CLIENTS_DIR = Path(__file__).resolve().parents[4]
_SURFACE = json.loads((_CLIENTS_DIR / "sdk-surface.json").read_text())

BASE = "https://api.modus.com"
API_KEY = "modus_test_key_abc123"
BOUND_ID = "1"
PATH_ARG = "p-1"

# The value a query argument takes, per OpenAPI scalar; one per key of ``_QUERY_ARG_TYPES``.
_QUERY_SAMPLES: Dict[str, Any] = {"string": "q", "integer": 7, "number": 1.5, "boolean": True}


# Resolved parameter schemas per operation, from the same derivation the emitter uses.
_SPEC_DOCS = _spec_docs(json.loads(DEFAULT_SPEC.read_text()))


def test_managed_table_select_preserves_sql_null() -> None:
    result = ManagedTableQueryResult.model_validate({
        "revision": 4,
        "results": [{"columns": [{"name": "amount", "type": "INTEGER"}], "rows": [[None], [42]], "truncated": False}],
    })
    assert result.results[0].rows == [[None], [42]]


def _query_sample(operation_id: str, name: str) -> Any:
    """The argument a query parameter is called with, chosen by the scalar the spec gives it."""
    schema = _SPEC_DOCS.get(operation_id, {}).get("schemas", {}).get(name) or {}
    scalar = schema.get("items", {}) if schema.get("type") == "array" else schema
    sample = _QUERY_SAMPLES.get(scalar.get("type"))
    if sample is None:
        raise AssertionError(
            f'{operation_id}: no wire sample for query parameter "{name}" ({schema!r})'
        )
    return [sample, sample] if schema.get("type") == "array" else sample


def _wire_values(operation_id: str, name: str) -> list[str]:
    """The query string values a sampled argument must serialise to."""
    sample = _query_sample(operation_id, name)
    values = sample if isinstance(sample, list) else [sample]
    return [str(value).lower() if isinstance(value, bool) else str(value) for value in values]

# Minimal valid payloads for the body and return types a generated exposure names. A new
# generated type without an entry fails ``test_every_generated_type_has_a_sample``.
_SAMPLES: Dict[str, Dict[str, Any]] = {
    'CreateManagedTable': {'scopeId': 21, 'name': 'Inventory', 'sql': 'CREATE TABLE inventory (id INTEGER)'},
    'DownloadManagedTable': {'scopeId': 21, 'handle': '53f43a5b-3836-4e9b-aa71-64ea501b6523'},
    'ExecuteManagedTable': {'scopeId': 21, 'sql': 'INSERT INTO data VALUES (1)', 'expectedRevision': 1, 'operationId': 'stock-update'},
    'ExportManagedTable': {'scopeId': 21, 'tableId': '23f43a5b-3836-4e9b-aa71-64ea501b6523'},
    'ReadManagedTable': {'scopeId': 21, 'sql': 'SELECT * FROM data'},
    'ManagedTable': {'id': '23f43a5b-3836-4e9b-aa71-64ea501b6523', 'name': 'Inventory', 'sqlName': 'inventory',
                     'revision': 1, 'columns': [], 'rowCount': 0, 'contextItemUid': 'table-inventory', 'canManage': True},
    'ManagedTableDownload': {'csv': 'id\n1\n', 'revision': 2, 'expiresAt': '2030-01-01T00:00:00Z'},
    'ManagedTableExport': {'id': '23f43a5b-3836-4e9b-aa71-64ea501b6523', 'handle': '53f43a5b-3836-4e9b-aa71-64ea501b6523',
                           'revision': 2, 'expiresAt': '2030-01-01T00:00:00Z'},
    'ManagedTableQueryResult': {'results': [{'columns': [{'name': 'id', 'type': 'INTEGER'}], 'rows': [[None]], 'truncated': False}], 'revision': 2},
    'WorkflowWebhook': {'endpointPath': '/api/v1/workflows/42/webhook/receive?orgId=org_example', 'configured': True, 'active': True},
    'WorkflowWebhookSecret': {'endpointPath': '/api/v1/workflows/42/webhook/receive?orgId=org_example', 'configured': True, 'active': True, 'secret': 'modus_wh_example'},
    'ConnectionSetup': {'platform': 'snowflake', 'name': 'Snowflake', 'description': 'Warehouse', 'supportsScopedAccess': True, 'preferencesRequired': True, 'methods': []},
    'ConnectionAuthorizationRequest': {'method': 'app', 'mode': 'workspace'},
    'ConnectionAuthorization': {'url': 'https://connect.example.com/session', 'sessionId': 'session', 'expiresAt': '2030-01-01T00:00:00Z'},
    'ConnectionCredentialTest': {'method': 'key_pair', 'mode': 'workspace', 'inputs': {'privateKey': '-----BEGIN PRIVATE KEY-----\nexample\n-----END PRIVATE KEY-----'}},
    'ConnectionCredentialValidation': {'validation': {'status': 'success'}, 'validationFailed': False},
    'ConnectionSetupCompletion': {'method': 'password', 'mode': 'workspace', 'submission': {'inputs': {'password': 'example-secret'}}},
    'ConnectionSetupResult': {'success': True, 'connectionId': '11111111-2222-4333-8444-555555555555', 'isNew': True, 'connectionMode': 'workspace', 'method': 'password'},
    'ConnectionAdminConsent': {'state': 'session', 'tenant': 'tenant'},
    'ConnectionAdminConsentResult': {'recorded': True},
    'RemovedConnectionAuthentication': {'success': True, 'connectionId': '11111111-2222-4333-8444-555555555555', 'authId': '11111111-2222-4333-8444-555555555555', 'connectionDeleted': False},
    'SaveMcpServer': {'name': 'Tools', 'mcp_url': 'https://example.com/mcp', 'auth_method': 'token', 'identity': 'workspace', 'token': 'example-secret'},
    'SavedMcpServer': {'id': '11111111-2222-4333-8444-555555555555', 'name': 'Tools', 'mcp_url': 'https://example.com/mcp', 'auth_method': 'token', 'identity': 'workspace', 'tools': {}, 'viewerConnected': True, 'created_at': '2026-01-01T00:00:00Z', 'groupIds': []},
    'McpServerCredential': {'token': 'example-secret'},
    'McpServerConnected': {'connected': True},
    'McpServerAuthorization': {'authorizeUrl': 'https://example.com/authorize'},
    'CompleteMcpServerAuthorization': {'state': 'session', 'code': 'code'},
    'McpServerAuthorizationResult': {'ok': True},
    "ScopeContextItem": {'uid': 'item-uid', 'orgId': 'org_test', 'contextType': 'note', 'content': {'title': 'Title', 'content': 'Body'}, 'description': None, 'userFeedback': 'neutral', 'topics': [], 'connectionId': None, 'selectionId': None, 'dataPath': [], 'ancestry': [], 'createdAt': '2026-01-01T00:00:00Z', 'updatedAt': '2026-01-01T00:00:00Z', 'lastUpdateMetadata': None},
    "ScopeWriteApprovals": {"actions": [{"toolName": "write_tool"}]},
    "SetScopeWriteApproval": {"tool": {"toolName": "write_tool"}, "allowed": True},
    "ContextItemMutation": {"uid": "item-uid"},
    "ScopeContextItemMutation": {'contextItemId': 'item-uid', 'inScope': True},
    "CreateScopeUserContent": {'kind': 'note', 'note': {'title': 'Title', 'content': 'Body'}},
    "CreateScopeCustomContent": {'kind': 'source', 'sourceId': 'crm'},
    "UpdateScopeContextItem": {'content': {'title': 'Updated'}},
    "ContextItemDeletion": {'uid': 'item-uid', 'contextType': 'note'},

    'SharedConversations': {'conversations': [{'threadId': 'thread', 'title': 'Report', 'sharedAt': '2026-01-01T00:00:00Z'}], 'nextPageToken': None},
    'ConversationRecipients': {'recipients': ['user_1'], 'nextPageToken': None},
    'ShareConversationRequest': {'title': 'Report'},
    'ForkConversationRequest': {'messageId': 'selected', 'includeReply': True},
    'ForkConversationResult': {'threadId': 'agent_3_fork'},
    'TestEnvironmentLoad': {'status': 'loading', 'connections': 2},
    'PersonalAssistant': {'id': '00000000-0000-4000-a000-000000000001', 'name': 'Research', 'personal': True, 'owned': True, 'canManage': True, 'privateOnly': True, 'memberIds': [], 'access': None, 'scope': None, 'threadId': None},
    'CreatePersonalAssistant': {'id': '00000000-0000-4000-a000-000000000001', 'name': 'Research', 'access': {'visibility': 'private', 'groupPermissions': {}, 'sharedWith': []}},
    'UpdatePersonalAssistant': {'name': 'Research'},
    'TransferAssistantOwnership': {'newOwnerUserId': 'user_recipient'},
    'PersonalAssistantId': {'id': '00000000-0000-4000-a000-000000000001'},
    'ModelRouting': {'accountOrder': [], 'fallBackToModus': True},
    'UpdateModelRouting': {'fallBackToModus': True},
    'ResolveWorkspaceTreeDisplays': {'idPaths': ['folder']},
    'WorkspaceTreeDisplayLabels': {'labels': {}},
    'ConnectionProbe': {'outcome': 'success'},
    'ConnectionDiscovery': {'workflowId': 'workflow', 'runId': 'run'},
    'McpServers': {'servers': []},
    'McpServerProbeRequest': {'mcp_url': 'https://example.com/mcp'},
    'McpServerProbe': {'reachable': True, 'authRequired': False, 'oauthSupported': False, 'dynamicRegistration': False},
    'McpServerUnsavedTest': {'mcp_url': 'https://example.com/mcp', 'auth_method': 'token', 'token': 'test'},
    'McpServerToolCount': {'toolCount': 1},
    'McpServerTools': {'tools': {}},
    'UpdateConnectionSettings': {'settings': {}},
    'UpdatedConnectionSettings': {'settings': {}},
    'PlatformActions': {'actions': []},
    'InvokeConnectionAction': {'input': {}},
    'ConnectionActionResult': {'success': True, 'result': {}},
    'CompletionRequest': {'prompt': 'Hello'},
    'Completion': {'answer': 'Hello'},
    'WorkflowEvents': {
        'workflowEvents': [{'key': 'item.created', 'title': 'Item created', 'filters': [
            {'key': 'project', 'title': 'Project', 'type': 'id', 'required': True,
             'picker': 'project', 'operators': ['equals']},
        ]}],
    },
    'WorkspaceTreePage': {'items': [], 'nextCursor': None},
    'ConnectionDeletion': {'connectionId': '11111111-2222-4333-8444-555555555555'},
    'ConnectionGroupAccess': {'groupAccess': {}, 'profiles': []},
    'ConnectionViews': {'connections': []},
    'DirectorySyncSetup': {'clientId': 'client', 'serviceAccountEmail': 'directory@example.com', 'scopes': ['admin.directory.group.readonly']},
    'DirectorySyncActivation': {'status': 'active'},
    'DirectorySyncDisabled': {'disabled': True},
    'DirectorySyncRetry': {'started': True},
    'DirectorySyncGroups': {'groups': [], 'nextCursor': None},
    'DirectorySyncUsedGroup': {'memberGroupUid': 'group', 'created': True, 'syncStarted': True},
    'DirectorySyncMappedGroups': {'converted': []},
    'ActivateDirectorySync': {'provider': 'google_workspace', 'workspaceDomain': 'example.com', 'bootstrapSubject': 'admin@example.com'},
    'MapDirectorySyncGroup': {'externalGroupId': 'group'},
    'DirectorySyncMappedGroup': {'uid': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba', 'memberGroupUid': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba', 'externalGroupId': 'group', 'name': 'Engineers'},
    'MapDirectorySyncGroups': {'mappings': [{'memberGroupUid': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba', 'externalGroupId': 'group'}]},
    'DirectorySyncOverview': {'enabled': False},
    'ConnectionSuggestionRequest': {'method': 'dwd', 'mode': 'workspace'},
    'ConnectionSuggestionResponse': {'suggestion': None},
    'LlmProviderCatalog': {'providers': [], 'nextPageToken': None},
    'PausedConnectionsPage': {'paused': [], 'nextPageToken': None},
    'RenameConnection': {'name': 'Warehouse'},
    'RenamedConnection': {'connectionId': '11111111-2222-4333-8444-555555555555', 'name': 'Warehouse'},
    'SlackChannelRefresh': {'status': 'started', 'workflowId': 'workflow'},
    'SlackChannels': {'channels': [], 'totalCount': 0, 'inventoryTotalCount': 0, 'hasMore': False},
    'SlackConnectionRules': {},
    'UpdateConnectionCachePolicy': {'category': 'warehouse'},
    'UpdateConnectionGroupAccess': {'groupAccess': {}},
    'UpdateConnectionProfiles': {'profiles': []},
    'UpdateWorkspaceAccess': {'integrationId': 'warehouse', 'mode': 'all', 'include': [], 'exclude': []},
    'UpdatedConnectionCachePolicy': {'cache': {}},
    'UpdatedConnectionGroupAccess': {'success': True, 'groupAccess': {}},
    'UpdatedConnectionProfiles': {'success': True, 'profiles': []},
    'UpdatedWorkspaceAccess': {'success': True, 'workspaceAccessPreferences': {}, 'orchestratorTriggered': False},

    'ScopeGoalOptions': {'options': []},
    # Organization and workflow API examples
    'ApproveAutomationRunStep': {'optionId': 'approve'},
    'ApproveAutomationRunStepResponse': {'applied': True},
    'AuditEventCountResponse': {'count': 12345, 'exportLimit': 50000},
    'AuditFacetsResponse': {'actions': ['scopes.deploy'], 'actionSummaries': [], 'actors': []},
    'CreateMemberGroup': {'name': 'Weekly report'},
    'CreateSupportTicket': {'title': 'title', 'description': 'description'},
    'SupportTicket': {'uid': 'ITEM_ID', 'title': 'title', 'description': 'description', 'status': 'open', 'creator_user_id': 'creator_user_id', 'creator_email': 'creator_email', 'creator_name': 'creator_name', 'created_at': 'created_at', 'updated_at': 'updated_at'},
    'MemberGroup': {'uid': 'group_1', 'name': 'Engineering', 'description': None, 'member_ids': [], 'created_at': '2026-01-01T00:00:00Z', 'updated_at': '2026-01-01T00:00:00Z'},
    'GroupAccessResponse': {'entries': []},
    'ListAutomationRunsResponse': {'runs': [], 'counts': {'all_executions': 100, 'running': 1, 'awaiting_human': 0, 'error': 2, 'completed': 97}},
    'ListInboundEmailsResponse': {'emails': [], 'nextPageToken': None},
    'ListSupportTicketsResponse': {'tickets': []},
    'MutateMemberGroupResponse': {'success': True},
    'ModelAvailability': {'disabledModelIds': ['gpt-5-mini']},
    'MutateMembers': {'clerkUserIds': ['clerk-user-id']},
    'MyMemberGroupIdsResponse': {'group_ids': []},
    'OrganizationProfile': {'description': None},
    'ScopeTenant': {'tenantId': 'c18a0d46-47f3-49e9-b0ae-4d352d6c365d', 'tenantName': 'Aster', 'revision': 1, 'values': {'account': '001'}},
    'SaveScopeTenant': {'tenantName': 'Aster', 'values': {'account': '001'}},
    'ScopeTenantColumn': {'key': 'account', 'label': 'Account', 'position': 0},
    'ScopeTenantWriteResult': {'id': 'c18a0d46-47f3-49e9-b0ae-4d352d6c365d', 'revision': 1},
    'ScopeTenantPage': {'tenants': [], 'columns': []},
    'ScopeTenantOptions': {'required': True, 'tenants': [], 'columns': []},
    'OrganizationSettings': {'data_classification': {}, 'integration_tool_exclusions': [], 'internal_domains': [], 'memory_enabled': True, 'context_suggestions_enabled': True, 'tenant_guidance_enabled': False, 'directory_sync_map_step_dismissed': False},
    'ReplaceGroupAccess': {'entries': []},
    'ReplaceSensitivityOverrides': {'overrides': []},
    'ReportedIssueStreaksResponse': {'agentIds': [42]},
    'SecurityFindingCounts': {'sensitive': 1, 'flagged': 1},
    'SecuritySummary': {'levelCounts': {'sensitive': 1, 'flagged': 1}, 'locationSunburst': {'id': 'id', 'name': 'Weekly report'}, 'categorySunburst': {'id': 'id', 'name': 'Weekly report'}, 'infoTypeDetails': []},
    'SensitivityOverridesResponse': {'overrides': []},
    'ToolAccess': {'exclusions': [], 'connected': [{'platform': 'example', 'mode': 'personal'}], 'usage': [{'platform': 'example', 'mode': 'personal', 'operation': 'write', 'scopeCount': 2}]},
    'ToolExclusions': {'exclusions': [{'platform': 'example', 'mode': 'workspace', 'operation': 'write'}]},
    'SetOrgSetting': {'value': 'value'},
    'SettingValueResponse': {'value': 'value'},
    'UpdateMemberGroup': {},
    'UpdateOrganization': {'publicMetadata': {}},
    'UpdateOrganizationProfile': {},
    'UpdateOrganizationResponse': {'success': True},
    'UserPreferenceInput': {'visibility': 'shared', 'groupPermissions': {}, 'sharedWith': []},
    'UserPreferences': {},
    # End Organization and workflow API examples
    'ScopeVariationList': {'variations': [], 'nextPageToken': None},
    'SelectableCallTarget': {'id': 42, 'name': 'Example'},
    'ScopeMcpDiscoverRequest': {'url': 'https://api.example.com/mcp', 'auth': {'type': 'none'}},
    'ScopeMcpDiscoverResponse': {'tools': []},
    'ScopeMcpCreateRequest': {'name': 'MCP', 'url': 'https://api.example.com/mcp', 'auth': {'type': 'none'}},
    'ScopeMcpConnection': {'id': '00000000-0000-4000-a000-000000000001', 'skillId': 42, 'name': 'MCP', 'url': 'https://api.example.com/mcp', 'authType': 'none', 'toolCount': 0, 'discoveredTools': [], 'discoveryCompletedAt': '2026-05-01T10:00:00Z', 'createdAt': '2026-05-01T10:00:00Z', 'updatedAt': '2026-05-01T10:00:00Z'},
    'ScopeMcpConnectionDetail': {'id': '00000000-0000-4000-a000-000000000001', 'skillId': 42, 'name': 'MCP', 'url': 'https://api.example.com/mcp', 'authType': 'none', 'toolCount': 0, 'discoveredTools': [], 'discoveryCompletedAt': '2026-05-01T10:00:00Z', 'createdAt': '2026-05-01T10:00:00Z', 'updatedAt': '2026-05-01T10:00:00Z'},
    'ScopeMcpConnectionList': {'connections': [], 'nextPageToken': None},
    'ScopeCachedDescription': {'generatedDescription': None},
    'ScopeGenerateDescriptionRequest': {},
    'ScopeGeneratedDescription': {'generatedDescription': 'Example', 'variationId': '00000000-0000-4000-a000-000000000001', 'cached': False},
    'ScopeRouteRequest': {'message': 'Find revenue'},
    'ScopeRouteResponse': {'outcome': 'none'},
    'ConversationSearchResult': {'titleMatches': [], 'contentMatches': []},
    'ConversationRenameRequest': {'title': 'Example'},
    'ConversationRenameResponse': {'title': 'Example'},
    'ConversationFiles': {'files': [], 'nextPageToken': None},
    'ConversationFileDownload': {'fileName': 'report.txt', 'filePath': '/report.txt', 'contentBase64': 'YQ==', 'sizeBytes': 1, 'mimeType': 'text/plain'},
    'ThreadUploadRequest': {'fileName': 'report.txt', 'contentType': 'text/plain', 'fileSize': 1},
    'ThreadUploadSlot': {'uploadId': '00000000-0000-4000-a000-000000000001', 'uploadUrl': 'https://example.com/upload', 'fileName': 'report.txt', 'contentType': 'text/plain', 'expiresAt': '2026-11-30T12:00:00Z', 'headers': {}},
    'ThreadUploadFileName': {'fileName': 'report.txt'},
    'ThreadUploadResult': {'uploadId': '00000000-0000-4000-a000-000000000001', 'fileName': 'report.txt', 'fileSize': 1, 'contentType': 'text/plain', 'status': 'completed', 'createdAt': '2026-11-30T12:00:00Z', 'completedAt': '2026-11-30T12:00:00Z', 'parsed': False, 'parsedContentPreview': None, 'hasParsedContent': False, 'summary': None},
    'ThreadUploadContentUrl': {'url': 'https://example.com/file', 'expiresAt': '2026-11-30T12:00:00Z'},
    # Context public API examples
    'ArtifactCommentCountsResponse': {'open': 1, 'locations': {}},
    'ArtifactCommentThreadIdResponse': {'id': 'id'},
    'ArtifactCommentThreadResponse': {'id': 'id', 'anchor': None, 'assignee': None, 'resolvedBy': None, 'messages': []},
    'ArtifactDirectoryResponse': {'folders': [], 'visibleFolders': [], 'artifacts': [], 'recent': [], 'selected': None, 'page': 1, 'total': 1, 'pageSize': 1},
    'ArtifactDraftResponse': {'id': 'id', 'title': 'title', 'kind': 'report', 'folderId': None, 'status': 'draft', 'description': 'description', 'contextItemId': 'context-item-id', 'updatedAt': 'updated-at', 'canManage': True},
    'ArtifactEditionSavedResponse': {'id': 'id', 'revision': 'revision'},
    'ArtifactFolderResponse': {'id': 'id', 'parentId': None, 'name': 'Weekly report'},
    'ArtifactPublishedResponse': {'id': 'id', 'revision': 'revision'},
    'ArtifactReportDownloadResponse': {'downloadUrl': 'download-url', 'expiresAt': '2026-11-30T12:05:00Z', 'sourceFiles': []},
    'ArtifactRestoredResponse': {'title': 'title', 'revision': 'revision'},
    'ArtifactTitleResponse': {'title': 'title'},
    'ArtifactVersionDownloadResponse': {'downloadUrl': 'download-url', 'expiresAt': '2026-11-30T12:05:00Z', 'title': 'title', 'fileName': 'file-name', 'contentType': 'content-type', 'revision': 'revision'},
    'ArtifactVersionResponse': {'id': 'id', 'version': 1, 'kind': 'published', 'createdAt': None, 'createdBy': None, 'pinName': None},
    'BatchGetContextItemsRequest': {'uids': ['7a3f9d2c-1111-4000-a000-000000000abc', '8b4c1f3d-2222-4000-a000-000000000def']},
    'BatchGetContextItemsResponse': {'contextItems': []},
    'ClearContextItemErrors': {'contextType': 'salesforce_object_field'},
    'ClearConnectionErrors': {'contextType': 'salesforce_object_field'},
    'ClearItemErrorsResponse': {'clearedCount': 3},
    'ContextGraphNodeRelationsResponse': {'node': {}, 'subgraph': {}, 'meta': {}},
    'ContextGraphViewResponse': {'subgraph': {}, 'meta': {}},
    'ContextGraphScopeRequest': {'scopeId': 7, 'anchors': [{'uid': 'table', 'dataPath': ['connection', 'table']}]},
    'ContextGraphScopeResponse': {'id': 7, 'nodeIds': ['table']},
    'ContextGraphCypherRequest': {'cypher': 'MATCH (n:DataAsset) WHERE n.name = $name RETURN n', 'parameters': {'name': 'orders'}, 'maxRows': 20},
    'ContextGraphCypherResponse': {'rows': [{'count': 2}], 'rowCount': 1, 'subgraph': {'nodes': [], 'edges': []}, 'meta': {'truncated': False, 'rowsTruncated': False, 'graphTruncated': False, 'totalNodes': 0, 'nodeLimit': 1000, 'rowLimit': 20}},
    'CoverageNodeItemsResponse': {'success': True, 'items': [], 'totalCount': 1, 'hasMore': True, 'cursor': None},
    'CoverageRefreshResponse': {'success': True, 'workflowId': 'workflow-id', 'runId': 'run-id'},
    'CoverageReportsResponse': {'success': True, 'reports': []},
    'CreateArtifactFolder': {'name': 'Weekly report'},
    'CreateDashboardAlert': {'tileId': 'tile-id', 'name': 'Weekly report', 'operator': 'above', 'threshold': 1, 'schedule': {'frequency': 'hourly', 'time_of_day': '09:00', 'timezone': 'UTC'}, 'recipientUserIds': []},
    'CreateDocumentDraft': {'requestId': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba', 'kind': 'report'},
    'CreateOrgLearning': {'learningType': 'glossary', 'text': 'text'},
    'DashboardAlertRecipientOptionResponse': {'userId': 'user-id', 'name': 'Weekly report', 'email': None, 'imageUrl': None},
    'DashboardAlertResponse': {'id': 1, 'dashboardId': 'dashboard-id', 'tileId': 'tile-id', 'tileTitle': None, 'name': 'Weekly report', 'operator': 'above', 'threshold': 1, 'format': {}, 'schedule': None, 'recipients': [], 'owner': {}, 'isEnabled': True, 'lastCheckAt': None, 'nextCheckAt': None, 'workflowUrl': 'workflow-url', 'canEdit': True, 'canDelete': True, 'canViewRuns': True, 'createdAt': 'created-at'},
    'DashboardExecutionCancelledResponse': {'cancelled': True},
    'DashboardFilterOptionsResponse': {'rows': []},
    'DashboardHistoryEntryResponse': {'id': 'id', 'version': None, 'kind': 'published', 'createdAt': '2026-11-30T12:00:00Z', 'createdBy': 'created-by', 'pinName': None},
    'DashboardSummaryResponse': {'success': True},
    'DashboardTileExecutionResponse': {'executionId': 'execution-id', 'rows': [], 'metadata': {}, 'cacheStatus': None},
    'DataAssetsResponse': {'success': True, 'connections': [], 'dataAssets': [], 'totalCount': 1, 'limit': 1, 'offset': 1},
    'EditCountsResponse': {'success': True, 'users': []},
    'EmailDashboard': {'email': 'member@example.com', 'requestId': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba'},
    'ExecuteDashboardFilterOptions': {},
    'ExecuteDashboardTile': {'tileId': 'tile-id', 'filters': {}},
    'FilterCountsResponse': {'success': True, 'dataAssetCounts': {}},
    'ImagePreviewResponse': {'url': 'url', 'expiresAt': '2026-11-30T12:05:00Z'},
    'ListContextItemsResponse': {'contextItems': [], 'nextPageToken': 'eyJjcmVhdGVkQXQiOiIyMDI2LTA1LTAxIiwidWlkIjoiYWJjIn0'},
    'ListDashboardAlertsResponse': {'available': True, 'alerts': []},
    'ListOrgLearningsResponse': {'items': [], 'nextPageToken': None},
    'Message': {'requestId': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba', 'body': 'Please review this report.', 'mentions': []},
    'NewActivityResponse': {'windowStart': 'window-start', 'windowEnd': 'window-end', 'learnings': {'count': 1, 'needsReview': 1}, 'uploads': {'count': 1}, 'connections': {'count': 1, 'groups': []}},
    'NewThread': {'requestId': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba', 'body': 'Please review this report.', 'mentions': []},
    'OrgLearningUidResponse': {'uid': 'ITEM_ID'},
    'PlaceArtifact': {'folderId': '00000000-0000-4000-a000-000000000001'},
    'PublishArtifact': {'expectedRevision': 'expected-revision', 'expectedTitle': 'expected-title'},
    'PublishedArtifactDownload': {'name': 'Weekly report', 'fileName': 'file-name', 'mimeType': 'mime-type', 'contentBase64': 'content-base64', 'sizeBytes': 1},
    'PublishedArtifactListResponse': {'nextPageToken': None, 'items': []},
    'RawObjectResponse': {'content': 'content'},
    'RenameDocument': {'title': 'title', 'expectedTitle': 'expected-title'},
    'RequestRescanBody': {'contextItemUid': 'context-item-uid'},
    'RescanRequestedResponse': {'id': 'workflow-id'},
    'RescanStatusResponse': {'supported': True, 'rescan': {'state': 'running', 'processed': 1, 'errored': 1}, 'finished': {'processed': 1, 'errored': 1}},
    'SaveArtifactEdition': {'threadId': 'thread-id', 'filePath': 'reports/weekly.html', 'previewSha256': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'expectedRevision': 'expected-revision'},
    'SaveGeneratedReport': {'threadId': 'thread-id', 'filePath': 'reports/weekly.html'},
    'SavedArtifactResponse': {'id': 'id'},
    'SavedReportLookupResponse': {'id': None},
    'SearchContextEntitiesRequest': {'search': 'revenue', 'mode': 'mention', 'pageSize': 15},
    'SearchContextEntitiesResponse': {'entities': [], 'standaloneItems': [], 'nextPageToken': None},
    'SearchContextItemsRequest': {'searchQuery': 'revenue', 'pageSize': 15},
    'TimeQuantilesResponse': {'success': True, 'quantiles': None},
    'UpdateDashboardAlert': {},
    'UpdateOrgLearning': {},
    'UpdateThread': {},
    'UsageTopResponse': {'available': True, 'dataThrough': None, 'items': []},
    'VersionPin': {'versionId': '65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba', 'name': None},
    # End Context public API examples
    "ScopeAccessRequest": {'id': '00000000-0000-4000-a000-000000000001', 'scopeId': 42, 'requesterUserId': 'user_requester', 'requesterEmail': 'requester@example.com', 'requestedPermission': 'manage', 'message': 'Support review', 'status': 'pending', 'grantedPermission': None, 'responseMessage': '', 'createdAt': '2026-01-01T00:00:00Z', 'resolvedAt': None, 'ownerNotified': True, 'requesterNotified': False, 'durationMinutes': None, 'expiresAt': None},
    "ScopeAccessRequestState": {'canUse': False, 'canManage': False, 'canRequest': True, 'visibility': 'private', 'request': None},
    "CreateScopeAccessRequest": {'permission': 'manage', 'message': 'Support review'},
    "ResolveScopeAccessRequest": {'status': 'granted', 'permission': 'use'},
    "Conversation": {
        "threadId": "thread-1", "scopeId": 0, "messages": [],
        "createdAt": "2026-01-01T00:00:00Z", "updatedAt": "2026-01-01T00:00:00Z",
    },
    'Dashboard': {'id': 'dash-1',
     'contextItemId': 'ci-1',
     'title': 'Revenue',
     'description': '',
     'access': {'visibility': 'private',
                'groupPermissions': {},
                'sharedWith': [{'email': 'ana@example.com',
                                'userId': 'user_2',
                                'permission': 'use'}],
                'ownerUserId': 'user_1',
                'ownerEmail': 'owner@example.com'},
     'definition': {'tiles': [{'id': 'tile-1',
                               'title': 'Revenue',
                               'kind': 'kpi',
                               'connectionId': 'conn-1',
                               'sql': 'select sum(amount) from orders',
                               'config': {}}],
                    'filters': [{'id': 'region',
                                 'label': 'Region',
                                 'type': 'string_list',
                                 'required': True,
                                 'quotation': 'single',
                                 'defaultValue': ['EMEA']}],
                    'layout': {'elements': {'tile-1': {'x': 0, 'y': 0, 'w': 4, 'h': 2}}}},
     'view': 'draft',
     'selectedVersion': {'id': None,
                         'versionNumber': None,
                         'createdByUserId': 'user_1',
                         'createdAt': '2026-09-16T10:00:00.000Z',
                         'access': {'visibility': 'private',
                                    'groupPermissions': {},
                                    'sharedWith': [{'email': 'ana@example.com',
                                                    'userId': 'user_2',
                                                    'permission': 'use'}],
                                    'ownerUserId': 'user_1',
                                    'ownerEmail': 'owner@example.com'}},
     'draftRevision': 4,
     'activeVersionId': None,
     'updatedByUserId': 'user_1',
     'createdAt': '2026-09-16T10:00:00.000Z',
     'updatedAt': '2026-09-16T10:05:00.000Z',
     'pendingOwnershipTransfer': None,
     'canUse': True,
     'canManage': True},
    'DashboardElementsList': {'dashboardId': 'dash-1', 'draftRevision': 3, 'elements': []},
    'DashboardElementResult': {'dashboardId': 'dash-1',
     'draftRevision': 3,
     'element': {'id': 'tile-1',
                 'kind': 'kpi',
                 'title': 'Revenue',
                 'layout': {'x': 0, 'y': 0, 'w': 4, 'h': 2},
                 'connectionId': 'conn-1',
                 'sql': 'select sum(amount) from orders',
                 'format': None}},
    'DashboardVersion': {'uid': 'v-1',
     'dashboardUid': 'dash-1',
     'versionNumber': 1,
     'kind': 'published',
     'title': 'Revenue',
     'description': '',
     'access': {'visibility': 'private',
                'groupPermissions': {},
                'sharedWith': [{'email': 'ana@example.com',
                                'userId': 'user_2',
                                'permission': 'use'}],
                'ownerUserId': 'user_1',
                'ownerEmail': 'owner@example.com'},
     'definition': {},
     'createdByUserId': 'user_1',
     'createdAt': '2026-09-16T10:00:00.000Z'},
    'DashboardDraftSnapshot': {'uid': 'snap-1', 'createdByUserId': 'user_1', 'createdAt': '2026-09-16T10:00:00.000Z'},
    'FileUpload': {'id': 'up-1', 'uploadId': 'up-1', 'status': 'processing'},
    "Workflow": {
        "id": 5, "slug": "weekly-report", "name": "Weekly report",
        "status": "active", "type": "task", "description": None,
        "orgUuid": "org-xyz", "hasUnpublishedChanges": False, "isEnabled": True,
        "activeVariationId": "var-1", "draftVariationId": None,
        "accessConfig": {
            "visibility": "shared",
            "groupPermissions": {"__everyone__": {"use": True, "manage": True}},
            "guardrails": [], "sharedWith": [],
        },
        "createdAt": "2026-01-01T00:00:00Z", "updatedAt": "2026-01-01T00:00:00Z",
        "deletedAt": None, "canManage": True, "canUse": True, "manageDenial": None,
    },
    "AgentInterface": {
        "id": "int_1", "agentId": 42, "type": "mcp", "name": "Internal", "config": {},
        "createdAt": "2026-01-01T00:00:00Z", "updatedAt": "2026-01-01T00:00:00Z",
    },
    'ScopeInterface': {'id': 'if-1', 'scopeId': 1, 'type': 'slack', 'name': 'Slack', 'config': {'accessMode': 'all'}, 'createdAt': '2026-01-01T00:00:00Z', 'updatedAt': '2026-01-01T00:00:00Z'},
    'Supervision': {'supervisorAgentId': 1, 'subordinateAgentIds': [2]},
    'ApproveSuggestion': {'optionIndex': 0},
    'ContextSuggestion': {'id': 'suggestion_1', 'fingerprint': 's-1', 'status': 'open', 'title': 'Sales', 'problem': 'Missing description', 'priority': 1, 'recommendedResolution': 'Add a description', 'alternativeResolutions': []},
    'ContextSuggestionResolution': {'success': True},
    'WorkflowEmailAddress': {'address': 'intake@example.org', 'label': 'intake', 'status': 'active', 'createdAt': '2026-01-01T00:00:00Z', 'previous': None},
    'ContextSuggestionUndo': {'reopenedId': 'suggestion-2', 'needsReview': False},
    'SetSupervisionRequest': {'subordinateAgentIds': [2]},
    'McpExposureCatalogRequest': {
        'toolset': {'web_search': ['tavily_search']},
        'connectionSet': [{'connection_id': 'conn-1', 'path': ['public']}],
        'mcpToolExposure': {'version': 1, 'mode': 'subset', 'allowedIntegrationKeys': ['toolset:web_search']},
    },
    'McpExposureCatalog': {
        'entries': [{
            'family': 'tool',
            'parentKey': 'toolset:web_search',
            'toolsetKey': 'web_search',
            'label': 'Web Search',
            'children': [{
                'key': 'toolset_action:web_search::tavily_search',
                'actionKey': 'tavily_search',
                'label': 'Web Search',
            }],
        }],
        'selectedKeys': ['toolset:web_search'],
        'unknownKeys': [],
        'discoveryAllowed': True,
        'hiddenSelectedCount': 0,
    },
    'EvaluationConfig': {'enabled': False, 'notifications': {'recipients': [], 'channels': {'email': False}}},
    'UpdateEvaluationConfig': {'enabled': True},
    'TriggerEvaluationRunResponse': {'id': 'run-1', 'runId': 'run-1'},
    'EvaluationRunWithResults': {'id': 'run-1', 'skillId': 1, 'trigger': 'manual', 'status': 'completed', 'startedAt': '2026-01-01T00:00:00Z', 'totalCases': 0, 'passedCases': 0, 'failedCases': 0, 'isRegression': False, 'results': []},
    "Scope": {'id': 1,
     'slug': 'test-skill',
     'name': 'Test Skill',
     'status': 'draft',
     'description': None,
     'orgUuid': 'org-xyz',
     'hasUnpublishedChanges': True,
     'activeVariationId': None,
     'draftVariationId': 'var-new',
     'accessConfig': {'visibility': 'shared',
                      'groupPermissions': {'__everyone__': {'use': True, 'manage': True}},
                      'guardrails': [],
                      'sharedWith': []},
     'createdAt': '2026-01-01T00:00:00Z',
     'updatedAt': '2026-01-01T00:00:00Z',
     'deletedAt': None,
     'canManage': True,
     'canUse': True,
     'manageDenial': None},
    "Memory": {"id": "mem_01", "memory": "User prefers bullet points."},
    "MemorySearchRequest": {"query": "revenue preferences"},
    "ContextItemsQuery": {"sql": "SELECT count(*) AS n FROM context_items"},
    "ContextItemsQueryResult": {"rows": [{"n": "3"}], "rowCount": 1, "truncated": False},
    "MemorySearchResult": {"memories": []},
    "MemoryUpdate": {"memory": "Updated text."},
    "UsageServiceAccountsReport": {'service_accounts': []},
    "UserActivityReport": {'org_id': 'org_test', 'since': '2026-01-01', 'until': '2026-01-02', 'first_activity_at': None, 'kpis': {'dau': 0, 'wau': 0, 'mau': 0, 'dau_delta_pct': None, 'wau_delta_pct': None, 'mau_delta_pct': None}, 'series': [], 'users': [], 'service_accounts': []},
    "UsageUsersReport": {"users": []},
}


def _snake(name: str) -> str:
    snake = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name).lower()
    return f"{snake}_" if keyword.iskeyword(snake) else snake


class Case:
    """One generated exposure, with the operation metadata the registry carries for it."""

    def __init__(self, operation_id: str, exposure: dict, pagination: Optional[dict]) -> None:
        self.operation_id = operation_id
        self.exposure = exposure
        self.pagination = pagination
        self.bind: Dict[str, str] = exposure.get("bind", {})
        self.query: List[str] = [
            entry if isinstance(entry, str) else entry["name"]
            for entry in exposure.get("query", [])
        ]
        self.method = exposure.get("pyMethod") or _snake(exposure["method"])
        self.label = (
            f"{operation_id}->{exposure['surface']}."
            f"{'.'.join(exposure['resource'])}.{self.method}"
        )

    @property
    def spec(self) -> dict:
        return OPERATIONS[self.operation_id]

    @property
    def positional_path_params(self) -> List[str]:
        return [name for name in self.spec["path_params"] if name not in self.bind]

    @property
    def expected_path(self) -> str:
        path = self.spec["path"]
        for name in self.spec["path_params"]:
            path = path.replace(f"{{{name}}}", BOUND_ID if name in self.bind else PATH_ARG)
        return path

    def response_body(self) -> Any:
        if self.pagination:
            return {self.pagination["items"]: [], "nextPageToken": ""}
        returns = self.exposure.get("returns")
        value = _SAMPLES[returns] if returns else {}
        if self.exposure.get("unwrap"):
            return {self.exposure["unwrap"]: [value]}
        return [value] if _SPEC_DOCS.get(self.operation_id, {}).get("response_is_array") else value

    @property
    def filter_kwargs(self) -> Dict[str, Any]:
        return {_snake(name): _query_sample(self.operation_id, name) for name in self.query}

    def call_args(self) -> Tuple[List[Any], Dict[str, Any]]:
        if self.pagination:
            return [], self.filter_kwargs
        args: List[Any] = [PATH_ARG for _ in self.positional_path_params]
        body = self.exposure.get("body")
        if body:
            args.append(_model(body["type"]).model_validate(_SAMPLES[body["type"]]))
        return args, self.filter_kwargs


def _model(type_name: str) -> Any:
    module = importlib.import_module(_SURFACE["types"][type_name]["py"])
    return getattr(module, _SURFACE["types"][type_name].get("pyName", type_name))


def _cases() -> List[Case]:
    return [
        Case(operation_id, exposure, operation.get("pagination"))
        for operation_id, operation in _SURFACE["operations"].items()
        if operation["mode"] == "generated"
        for exposure in operation.get("exposures", [])
    ]


CASES = _cases()
PAGINATED = [case for case in CASES if case.pagination]


def _params(cases: List[Case]) -> List[Any]:
    return [
        pytest.param(case, is_async, id=f"{case.label}-{'async' if is_async else 'sync'}")
        for case in cases
        for is_async in (False, True)
    ]


@asynccontextmanager
async def _client(surface: str, is_async: bool) -> AsyncIterator[Any]:
    if is_async:
        cls = AsyncModus if surface == "consumption" else AsyncModusManagement
        async with cls(api_key=API_KEY, base_url=BASE) as client:  # type: ignore[operator]
            yield client
        return
    client = (Modus if surface == "consumption" else ModusManagement)(
        api_key=API_KEY, base_url=BASE
    )
    try:
        yield client
    finally:
        client.close()


def _resource(root: Any, case: Case) -> Any:
    target = root
    last = len(case.exposure["resource"]) - 1
    for index, name in enumerate(case.exposure["resource"]):
        target = getattr(target, _snake(name))
        if case.bind and index == last:
            target = target(BOUND_ID)
    return target


async def _await_if(value: Any, is_async: bool) -> Any:
    return await value if is_async else value


def test_covers_at_least_one_generated_exposure() -> None:
    assert CASES, 'sdk-surface.json has no "mode": "generated" exposure'


def test_every_query_scalar_the_emitter_accepts_has_a_wire_sample() -> None:
    missing = sorted(set(_QUERY_ARG_TYPES) - set(_QUERY_SAMPLES))
    assert not missing, f"Add a query sample for: {missing}"


def test_a_query_argument_is_sampled_from_the_spec_scalar() -> None:
    assert _query_sample("ConnectionsController_list", "type") == "q"
    assert _query_sample("ConnectionsController_list", "pageSize") == 7
    # A $ref parameter schema resolves before the scalar is read.
    assert _query_sample("DashboardsController_list", "view") == "q"


def test_every_generated_type_has_a_sample() -> None:
    needed = {
        name
        for case in CASES
        for name in ((case.exposure.get("body") or {}).get("type"), case.exposure.get("returns"))
        if name and not (case.pagination and name == case.exposure.get("returns"))
    }
    assert not needed - set(_SAMPLES), f"Add a sample payload for: {sorted(needed - set(_SAMPLES))}"


@pytest.mark.parametrize(("case", "is_async"), _params(CASES))
async def test_generated_method_is_inherited(case: Case, is_async: bool) -> None:
    async with _client(case.exposure["surface"], is_async) as client:
        resource = _resource(client, case)
        assert case.method not in type(resource).__dict__, (
            f"{case.label}: {type(resource).__name__} declares {case.method} itself; a generated "
            "exposure must be inherited from its generated base"
        )


@pytest.mark.parametrize(("case", "is_async"), _params(CASES))
async def test_generated_method_calls_the_spec_operation(case: Case, is_async: bool) -> None:
    async with _client(case.exposure["surface"], is_async) as client:
        with respx.mock(base_url=BASE, assert_all_called=False) as router:
            route = router.route().mock(
                return_value=httpx.Response(200, json=case.response_body())
            )
            args, kwargs = case.call_args()
            await _await_if(getattr(_resource(client, case), case.method)(*args, **kwargs), is_async)

    request = route.calls[0].request
    assert request.method == case.spec["method"]
    assert request.url.path == case.expected_path
    if case.pagination:
        assert not {"limit", "cursor"} & set(request.url.params)
        assert request.url.params["pageSize"] == str(case.exposure.get("pageSize", {}).get("default", 25))
    unexpected = sorted(set(request.url.params) - set(case.spec["query_params"]))
    assert not unexpected, f"{case.label}: query keys not in the spec: {unexpected}"
    for name in case.query:
        assert request.url.params.get_list(name) == _wire_values(case.operation_id, name), (
            f"{case.label}: {name} not forwarded"
        )
    if case.exposure.get("emptyBody"):
        assert json.loads(request.read()) == {}
    body = case.exposure.get("body")
    if body:
        sent = json.loads(request.read())
        assert sent == _SAMPLES[body["type"]], f"{case.label}: body not forwarded"


@pytest.mark.parametrize(("case", "is_async"), _params(PAGINATED))
async def test_paginated_method_keeps_every_filter_on_page_two(case: Case, is_async: bool) -> None:
    items = case.pagination["items"]  # type: ignore[index]
    async with _client(case.exposure["surface"], is_async) as client:
        with respx.mock(base_url=BASE, assert_all_called=False) as router:
            route = router.route().mock(
                side_effect=[
                    httpx.Response(200, json={items: [], "nextPageToken": "tok-2"}),
                    httpx.Response(200, json={items: [], "nextPageToken": ""}),
                ]
            )
            page = await _await_if(
                getattr(_resource(client, case), case.method)(**case.filter_kwargs),
                is_async,
            )
            await _await_if(page.get_next_page(), is_async)

    for index, where in ((0, "page 1"), (1, "page 2")):
        params = route.calls[index].request.url.params
        for name in case.query:
            assert params.get_list(name) == _wire_values(case.operation_id, name), (
                f"{case.label}: {name} missing on {where}"
            )
    assert route.calls[1].request.url.params["pageToken"] == "tok-2"


@pytest.mark.parametrize(("case", "is_async"), _params(PAGINATED))
async def test_paginated_method_omits_unset_filters(case: Case, is_async: bool) -> None:
    items = case.pagination["items"]  # type: ignore[index]
    async with _client(case.exposure["surface"], is_async) as client:
        with respx.mock(base_url=BASE, assert_all_called=False) as router:
            route = router.route().mock(
                return_value=httpx.Response(200, json={items: [], "nextPageToken": ""})
            )
            await _await_if(getattr(_resource(client, case), case.method)(), is_async)

    params = route.calls[0].request.url.params
    for name in case.query:
        assert name not in params, f"{case.label}: {name} sent while unset"
    assert params["pageSize"] == str(case.exposure.get("pageSize", {}).get("default", 25))
