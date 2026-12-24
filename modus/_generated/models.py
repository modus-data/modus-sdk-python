# Auto-generated from the Modus API schema. Do not edit by hand.
from __future__ import annotations

from enum import Enum, IntEnum
from typing import Any, Literal
from uuid import UUID

from pydantic import AnyUrl, AwareDatetime, BaseModel, ConfigDict, EmailStr, Field, RootModel
from pydantic.alias_generators import to_camel


class Visibility(str, Enum):
    __str__ = str.__str__
    shared = 'shared'
    private = 'private'
    custom = 'custom'


class Scope(str, Enum):
    __str__ = str.__str__
    all = 'all'
    groups = 'groups'
    users = 'users'


class AccessPolicyDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope: Scope | None = Field(
        Scope.all, description='Visibility mode. Defaults to org-wide ("all") when omitted.'
    )
    group_ids: list[str] | None = Field(
        None,
        alias='groupIds',
        description='Member group uuids granted access. Required when scope is "groups".',
    )
    user_ids: list[str] | None = Field(
        None,
        alias='userIds',
        description='Clerk user ids granted access. Required when scope is "users".',
    )


class Provider(str, Enum):
    __str__ = str.__str__
    google_workspace = 'google_workspace'
    microsoft_entra_id = 'microsoft_entra_id'


class ActivateDirectorySyncDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    provider: Provider | None = Field(
        None, description='Identity provider to enable. Defaults to `google_workspace`.'
    )
    name: str | None = Field(None, examples=['Directory sync'])
    workspace_domain: str | None = Field(
        None,
        alias='workspaceDomain',
        description='Google Workspace primary domain. Required for `google_workspace`.',
        examples=['acme.com'],
    )
    bootstrap_subject: str | None = Field(
        None,
        alias='bootstrapSubject',
        description='Workspace super-admin the directory reads impersonate. Required for `google_workspace`.',
        examples=['admin@acme.com'],
    )


class ActivityKpisDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    dau: int = Field(..., description='Active users on the last day.')
    wau: int = Field(..., description='Active users over the last 7 days.')
    mau: int = Field(..., description='Active users over the last 30 days.')
    dau_delta_pct: float | None = Field(
        ..., description='Change of dau against the previous period, in percent.'
    )
    wau_delta_pct: float | None
    mau_delta_pct: float | None


class ActivitySeriesPointDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    date: str = Field(..., description='The UTC day, YYYY-MM-DD.')
    dau: int
    wau: int
    mau: int


class ActivityUserDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    key: str
    label: str
    email: str | None
    user_id: str | None
    actions_7d: int
    actions_30d: int
    actions_window: int | None = Field(
        None, description='Present only when the request carried a custom table window.'
    )
    last_active_at: str


class AdminConsentRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    state: str
    tenant: str


class Recorded(Enum):
    boolean_true = True


class AdminConsentResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    recorded: Recorded


class AgentDashboardAlertResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    dashboard_id: str = Field(
        ...,
        alias='dashboardId',
        description='Id of the dashboard whose KPI alert generated this workflow.',
        examples=['dash_01j9z3k2'],
    )
    tile_id: str = Field(
        ...,
        alias='tileId',
        description='Id of the dashboard tile the alert watches.',
        examples=['tile_revenue'],
    )


class AgentGroupPermissionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    use: bool = Field(
        ...,
        description='Whether members of this group may use (run / invoke) the workflow.',
        examples=[True],
    )
    manage: bool = Field(
        ...,
        description='Whether members of this group may manage (edit / deploy / delete) the workflow.',
        examples=[False],
    )


class AgentInterfaceType(str, Enum):
    __str__ = str.__str__
    slack = 'slack'
    mcp = 'mcp'
    teams = 'teams'


class AgentSelectionEntryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    agent_id: int = Field(
        ..., description='Numeric scope (workflow) id to invoke at this step.', examples=[17], ge=1
    )
    priority_order: int = Field(..., description='Execution order (1-indexed).', examples=[1], ge=1)
    role: str | None = Field(None, description='Optional role label.', examples=['researcher'])
    instructions: str | None = Field(
        None,
        description='Per-step instructions added to the prompt.',
        examples=['Focus on the last 30 days of data'],
    )
    tool_restrictions: list[str] | None = Field(
        None, description='Optional allowlist of tools the step may call.'
    )


class AgentType(str, Enum):
    __str__ = str.__str__
    task = 'task'
    workflow = 'workflow'


class AnchorDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    key: str
    label: str


class ApiErrorCode(str, Enum):
    __str__ = str.__str__
    validation = 'VALIDATION'
    bad_request = 'BAD_REQUEST'
    unauthorized = 'UNAUTHORIZED'
    forbidden = 'FORBIDDEN'
    not_found = 'NOT_FOUND'
    conflict = 'CONFLICT'
    payload_too_large = 'PAYLOAD_TOO_LARGE'
    rate_limited = 'RATE_LIMITED'
    internal_error = 'INTERNAL_ERROR'
    upstream_error = 'UPSTREAM_ERROR'
    upstream_timeout = 'UPSTREAM_TIMEOUT'


class ApiErrorStatus(str, Enum):
    __str__ = str.__str__
    invalid_argument = 'INVALID_ARGUMENT'
    unauthenticated = 'UNAUTHENTICATED'
    permission_denied = 'PERMISSION_DENIED'
    not_found = 'NOT_FOUND'
    already_exists = 'ALREADY_EXISTS'
    resource_exhausted = 'RESOURCE_EXHAUSTED'
    internal = 'INTERNAL'
    unavailable = 'UNAVAILABLE'
    deadline_exceeded = 'DEADLINE_EXCEEDED'


class Operator(str, Enum):
    __str__ = str.__str__
    equals = 'equals'
    contains = 'contains'


class AppEventFilterDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    field: str = Field(..., description='Filter key from the event definition.')
    operator: Operator
    value: str = Field(..., description='Stable option ID or literal text.')
    name: str | None = Field(
        None,
        description='Display name of the chosen option. It never affects matching.',
        examples=['acme/dashboard'],
        max_length=512,
    )


class AppEventTriggerDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: UUID = Field(..., description='The workspace connection receiving this event.')
    event_key: str = Field(..., description='Event key advertised by the connection.')
    filters: list[AppEventFilterDto] = Field(
        ...,
        description='A run starts when every filtered field matches. Repeat a field without a picker, with one operator, to accept any of several values.',
    )


class ApproveAutomationRunStepDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    option_id: str = Field(
        ...,
        alias='optionId',
        description='The selected option id from the pending approval options.',
        examples=['approve'],
        min_length=1,
    )
    temporal_run_id: str | None = Field(
        None,
        alias='temporalRunId',
        description='Optional run attempt ID when the workflow has been retried.',
    )
    comments: str | None = Field(
        None,
        description='Optional free-text comment captured against the approval action.',
        max_length=2000,
    )


class ApproveAutomationRunStepResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    applied: bool = Field(
        ..., description='Whether the approval was delivered to the workflow.', examples=[True]
    )


class ApproveSuggestionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    option_index: int = Field(
        ...,
        alias='optionIndex',
        description='Zero-based index of the resolution option to apply.',
        ge=0,
    )
    accept_changed_sources: bool | None = Field(
        None,
        alias='acceptChangedSources',
        description='Confirms applying an option of a suggestion whose sourceState is `changed`. Without it, such a request returns 409. A value the option replaces must still be unchanged.',
    )


class ArtifactCommentCountsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    open: int = Field(..., description='Open threads on the artifact.')
    locations: dict[str, int] = Field(..., description='Open threads by anchor key.')


class ArtifactCommentThreadIdResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='The id of the thread the comment belongs to.')


class ArtifactCommentThreadResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    anchor: dict[str, Any] | None = Field(
        ..., description='The artifact location the thread is anchored to, if any.'
    )
    assignee: dict[str, Any] | None
    resolved_by: dict[str, Any] | None = Field(
        ..., alias='resolvedBy', description='Who resolved the thread; null while it is open.'
    )
    messages: list[dict[str, Any]] = Field(
        ..., description='The thread starter first, then the replies.'
    )


class ArtifactDirectoryResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    folders: list[dict[str, Any]] = Field(..., description='Every folder of the organization.')
    visible_folders: list[dict[str, Any]] = Field(
        ..., alias='visibleFolders', description='The folders the caller can see.'
    )
    artifacts: list[dict[str, Any]] = Field(..., description='The requested page of artifacts.')
    recent: list[dict[str, Any]] = Field(..., description='The recently opened artifacts.')
    selected: dict[str, Any] | None = Field(
        ..., description='The artifact selected by the request, when visible.'
    )
    page: int
    total: int
    page_size: int = Field(..., alias='pageSize')


class ArtifactDraftStatus(str, Enum):
    __str__ = str.__str__
    draft = 'draft'
    stored = 'stored'


class ArtifactEditionSavedResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    revision: str
    scope_warning: str | None = Field(
        None,
        alias='scopeWarning',
        description='Set when the edition was saved but could not be added to the selected scope.',
    )


class ArtifactFolderResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    parent_id: str | None = Field(..., alias='parentId')
    name: str


class ArtifactKind(str, Enum):
    __str__ = str.__str__
    dashboard = 'dashboard'
    report = 'report'
    presentation = 'presentation'
    data_app = 'data_app'


class ArtifactPublishedResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    revision: str


class ArtifactRestoredResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str
    revision: str


class ArtifactSelectionKind(str, Enum):
    __str__ = str.__str__
    dashboard = 'dashboard'
    document = 'document'


class ArtifactSourceDownloadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    path: str = Field(..., description='Path of the file within the working edition.')
    file_name: str = Field(..., alias='fileName')
    download_url: str = Field(..., alias='downloadUrl')
    expires_at: str = Field(..., alias='expiresAt')


class ArtifactTitleResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str


class ArtifactVersionDownloadResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    download_url: str = Field(..., alias='downloadUrl')
    expires_at: str = Field(..., alias='expiresAt')
    title: str
    file_name: str = Field(..., alias='fileName')
    content_type: str = Field(..., alias='contentType')
    revision: str


class AssistantIdDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID


class AssistantScopeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: int
    name: str
    description: str | None


class AuditActionSummaryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    action: str = Field(..., description='An action of the window.', examples=['scopes.deploy'])
    summary: str = Field(
        ...,
        description='What the action does, as its latest event in the window recorded it.',
        examples=['Deploy a scope'],
    )


class AuditActorType(str, Enum):
    __str__ = str.__str__
    user = 'user'
    service_account = 'service_account'


class AuditCredential(str, Enum):
    __str__ = str.__str__
    browser = 'browser'
    pat = 'pat'
    sat = 'sat'
    oauth = 'oauth'


class AuditEventCountResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    count: int = Field(
        ...,
        description='How many events match, counted no further than `exportLimit + 1`: a count above `exportLimit` means more than `exportLimit` match.',
        examples=[12345],
    )
    export_limit: int = Field(
        ..., alias='exportLimit', description='The most events one export holds.', examples=[50000]
    )


class AuditExportFormat(str, Enum):
    __str__ = str.__str__
    csv = 'csv'
    json = 'json'


class AuditExportOrder(str, Enum):
    __str__ = str.__str__
    occurred_at_asc = 'occurredAt asc'
    occurred_at_desc = 'occurredAt desc'


class AuditFailureReason(str, Enum):
    __str__ = str.__str__
    permission_denied = 'permission_denied'
    credential_expired = 'credential_expired'
    credential_revoked = 'credential_revoked'


class AuditOutcome(str, Enum):
    __str__ = str.__str__
    success = 'success'
    failure = 'failure'


class StatusReason(str, Enum):
    __str__ = str.__str__
    approval_timeout = 'approval_timeout'
    agent_reported_issue = 'agent_reported_issue'


class AutomationRunListItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Composite run identifier (`workflowId:temporalRunId`).',
        examples=['wf_42_run_1:11111111-2222-3333-4444-555555555555'],
    )
    workflow_id: str = Field(
        ..., alias='workflowId', description='Workflow run identifier.', examples=['wf_42_run_1']
    )
    temporal_run_id: str | None = Field(
        None,
        alias='temporalRunId',
        description='Run identifier; a workflow may have multiple runs after a retry.',
    )
    agent_id: int = Field(..., alias='agentId', description='Parent workflow id.', examples=[42])
    agent_name: str = Field(
        ...,
        alias='agentName',
        description='Snapshot of the workflow name at the time the run was indexed.',
        examples=['Daily Sales Report'],
    )
    agent_type: AgentType = Field(
        ..., alias='agentType', description='Workflow type.', examples=['task']
    )
    status: str = Field(
        ...,
        description='Run status (running / awaiting_human / completed / error / cancelled).',
        examples=['completed'],
    )
    status_reason: StatusReason | None = Field(
        None,
        alias='statusReason',
        description='Display-only annotation of a completed run: `approval_timeout` when a human approval timed out, `agent_reported_issue` when a workflow step said it could not finish part of its task.',
    )
    trigger_type: str | None = Field(
        None,
        alias='triggerType',
        description="What started this run: `schedule`, `email`, `api`, `manual`, or the chat channel it came from. A run that did not record it shows the Workflow's current trigger type.",
    )
    started_at: str | None = Field(None, alias='startedAt', description='ISO-8601 start timestamp.')
    ended_at: str | None = Field(
        None, alias='endedAt', description='ISO-8601 end timestamp; absent for in-flight runs.'
    )
    duration_ms: int | None = Field(
        None,
        alias='durationMs',
        description='Duration in milliseconds (when end timestamp is known).',
    )
    summary: str | None = Field(
        None, description='Short human-readable summary of the run outcome.'
    )
    pending_approval: dict[str, Any] | None = Field(
        None,
        alias='pendingApproval',
        description='Pending approval payload (only present when status is awaiting_human).',
    )


class AutomationRunSource(str, Enum):
    __str__ = str.__str__
    live_query = 'live-query'
    history = 'history'


class BatchGetContextItemsRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uids: list[str] = Field(
        ...,
        description='Context item UIDs to return.',
        examples=[['7a3f9d2c-1111-4000-a000-000000000abc', '8b4c1f3d-2222-4000-a000-000000000def']],
    )


class BulkUploadUrlItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str | None = Field(
        None,
        alias='fileName',
        description='Original file name, used to build the S3 object key.',
        examples=['Q3-churn-report.pdf'],
    )
    content_type: str | None = Field(
        None,
        alias='contentType',
        description='MIME type of the file. `application/octet-stream` falls back to an extension-based guess. Allowed categories: PDF, images, text, Office/OpenDocument documents, audio, and video.',
        examples=['application/pdf'],
    )
    file_size: int | None = Field(
        None,
        alias='fileSize',
        description='File size in bytes. Rejected above 50MB.',
        examples=[1048576],
    )


class BulkUploadUrlsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    files: list[BulkUploadUrlItemDto] = Field(
        ..., description='Files to create presigned upload URLs for. Max 100 per request.'
    )


class CachedDescriptionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    generated_description: str | None = Field(
        ...,
        alias='generatedDescription',
        description='The cached generated description text, or null when no description has been generated yet.',
        examples=['A research assistant that searches the web for recent news and produces concise written summaries.'],
    )


class ChatInterfaceAccessMode(str, Enum):
    __str__ = str.__str__
    all = 'all'
    allow_list = 'allow-list'
    allow_org = 'allow-org'


class ChatInterfaceConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    access_mode: ChatInterfaceAccessMode | None = Field(
        None,
        alias='accessMode',
        description='Who may use the interface: `all` (anyone in the workspace), `allow-list` (only `allowedEmails`), `allow-org` (members of this organization).',
        examples=['allow-list'],
    )
    allowed_emails: list[str] | None = Field(
        None,
        alias='allowedEmails',
        description='Emails allowed to use the interface when `accessMode` is `allow-list`.',
        examples=[['ana@example.com']],
    )
    available_channel_ids: list[str] | None = Field(
        None,
        alias='availableChannelIds',
        description='Channels where the interface answers. Channel ids look like `C0ALH2JTRR9`. Empty or absent means every channel.',
        examples=[['C0ALH2JTRR9']],
    )


class ChatInterfaceType(str, Enum):
    __str__ = str.__str__
    slack = 'slack'
    teams = 'teams'


class ClassificationSensitivity(str, Enum):
    __str__ = str.__str__
    non_sensitive = 'non_sensitive'
    flagged = 'flagged'
    sensitive = 'sensitive'


class ClearConnectionErrorsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_type: str = Field(
        ...,
        alias='contextType',
        description='Context type partition to clear errors in.',
        examples=['salesforce_object_field'],
    )
    data_path: list[str] | None = Field(
        None,
        alias='dataPath',
        description='Hierarchical path of one row inside the partition. When present, only that row is cleared.',
        examples=[['salesforce', '00000000-0000-4000-a000-000000000111', 'Account', 'Name']],
    )


class ClearContextItemErrorsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_type: str = Field(
        ...,
        alias='contextType',
        description='Context type partition to clear errors in.',
        examples=['salesforce_object_field'],
    )


class ClearItemErrorsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    cleared_count: int = Field(
        ...,
        alias='clearedCount',
        description='Number of error rows cleared. Zero is a successful no-op.',
        examples=[3],
        ge=0,
    )


class CommentArtifactKind(str, Enum):
    __str__ = str.__str__
    dashboard = 'dashboard'
    report = 'report'
    presentation = 'presentation'
    data_app = 'data_app'


class CompleteMcpServerOAuthDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    state: str | None = None
    code: str | None = None
    error: str | None = None


class CompletionRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    prompt: str = Field(..., max_length=100000)
    system_prompt: str | None = Field(None, alias='systemPrompt')
    temperature: float | None = Field(None, ge=0.0, le=2.0)
    max_tokens: int | None = Field(None, alias='maxTokens', ge=1, le=4096)


class CompletionResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    answer: str = Field(..., description='The completion text.')


class ComposeSkillContextRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(
        ...,
        description='User message or intent used to compose relevant context (RAG query).',
        examples=['What tables describe customer churn?'],
        min_length=1,
    )
    limit: int | None = Field(
        None,
        description='Maximum context items to return. Omit to return all selected items.',
        examples=[25],
        ge=1,
        le=200,
    )


class ComposeSkillContextResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context: str = Field(
        ...,
        description='Composed context text for the scope and intent, as Markdown. Large bodies are bounded inline previews and REST does not expose full-content access.',
        examples=['## Retrieved Context\n\n### customers\n\n...'],
    )
    context_items: list[dict[str, Any]] = Field(
        ...,
        alias='contextItems',
        deprecated=True,
        description='Deprecated. Always an empty array. Use `context` for the composed Markdown.',
        examples=[[]],
    )
    original_count: int = Field(
        ...,
        alias='originalCount',
        description="Total context items in the scope's configured context selection (before composition strategies).",
        examples=[42],
    )
    selected_count: int = Field(
        ...,
        alias='selectedCount',
        description='Context items the composer kept for this intent.',
        examples=[12],
    )
    context_item_uids: list[str] = Field(
        ...,
        alias='contextItemUids',
        description='UIDs of the context items the composer kept, in selection order. Same length as `selectedCount`.',
        examples=[['ctx_01HZY4M8', 'ctx_01HZY4M9']],
    )
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Session id used for this composition (for correlation).',
        examples=['api-skill-42-550e8400-e29b-41d4-a716-446655440000'],
    )


class Mode(str, Enum):
    __str__ = str.__str__
    workspace = 'workspace'
    personal = 'personal'


class ConnectSessionRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    method: str = Field(..., description='The connection method to connect with.')
    mode: Mode
    connection_id: UUID | None = Field(
        None,
        alias='connectionId',
        description='The saved connection a reconnect replaces the credential of.',
    )


class ConnectSessionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: AnyUrl
    session_id: str = Field(..., alias='sessionId')
    expires_at: AwareDatetime = Field(..., alias='expiresAt')


class ConnectedToolPlatformDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    platform: str = Field(..., max_length=200, min_length=1)
    mode: Mode


class Submission(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    session_id: str = Field(..., alias='sessionId')


class Submission1(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    inputs: dict[str, Any]


class ConnectionCompletionRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    method: str = Field(..., description='The connection method to connect with.')
    mode: Mode
    connection_id: UUID | None = Field(
        None,
        alias='connectionId',
        description='The saved connection a reconnect replaces the credential of.',
    )
    submission: Submission | Submission1 = Field(
        ...,
        description='The connect session to finish, or the inputs including credentials to save.',
    )
    name: str | None = None
    defer_enablement: bool | None = Field(None, alias='deferEnablement')
    allow_failed_validation: bool | None = Field(
        None,
        alias='allowFailedValidation',
        description='Posted inputs only: save a connection whose inputs or check failed as a disabled draft.',
    )


class Success(Enum):
    boolean_true = True


class ConnectionMode(str, Enum):
    __str__ = str.__str__
    workspace = 'workspace'
    personal = 'personal'


class ConnectionGroupAccessResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    group_access: dict[str, Any] = Field(..., alias='groupAccess')
    profiles: list[dict[str, Any]]


class ConnectionIdResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: UUID = Field(..., alias='connectionId')


class ConnectionLifecycleState(str, Enum):
    __str__ = str.__str__
    active = 'active'
    pending_validation = 'pending_validation'
    suspect = 'suspect'
    confirmed = 'confirmed'
    warned = 'warned'
    deleted = 'deleted'


class ConnectionOperationResultDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    result: str | float | bool | list[Any] | dict[str, Any] | None = Field(
        ..., description="What the platform operation returned; its shape is the operation's."
    )


class ConnectionProbeOutcome(str, Enum):
    __str__ = str.__str__
    success = 'success'
    auth_failure = 'auth_failure'
    transient = 'transient'
    unknown_failure = 'unknown_failure'
    structural_failure = 'structural_failure'
    no_check_registered = 'no_check_registered'


class ConnectionProbeRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    method: str = Field(..., description='The connection method to connect with.')
    mode: Mode
    connection_id: UUID | None = Field(
        None,
        alias='connectionId',
        description='The saved connection a reconnect replaces the credential of.',
    )
    inputs: dict[str, Any] = Field(
        ...,
        description="The method's inputs, including credentials. Obtain field names from the platform setup requirements.",
    )


class ConnectionProbeResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    validation: dict[str, Any] = Field(..., description='The shared connection validation result.')
    validation_failed: bool = Field(..., alias='validationFailed')


class ConnectionReadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    input: dict[str, Any] | None = None


class ConnectionSetItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    connection_id: str = Field(
        ..., description='Id of the connection.', examples=['11111111-1111-4111-8111-111111111111']
    )
    preferences: dict[str, Any] = Field(
        ...,
        description='What the scope reads under this connection. `mode` `all` reads the whole connection; `manual` reads only the units its `include` rules select. `exclude` rules remove units in either mode. Each rule\'s `path` lists id steps `{type, by: "id", id}` from the connection down.',
        examples=[{'mode': 'manual', 'include': [{'path': [{'type': 'database', 'by': 'id', 'id': 'analytics'}]}], 'exclude': [{'path': [{'type': 'database', 'by': 'id', 'id': 'analytics'}, {'type': 'schema', 'by': 'id', 'id': 'staging'}]}]}],
    )


class ConnectionSetItemReadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    connection_id: str = Field(
        ..., description='Id of the connection.', examples=['11111111-1111-4111-8111-111111111111']
    )
    preferences: dict[str, Any] | None = Field(
        None,
        description='What the scope reads under this connection. `mode` `all` reads the whole connection; `manual` reads only the units its `include` rules select. `exclude` rules remove units in either mode. Each rule\'s `path` lists id steps `{type, by: "id", id}` from the connection down. Absent only on the entry of a deleted connection, whose `connection_id` is a placeholder (`00000000-0000-0000-0000-…`) and which grants nothing.',
        examples=[{'mode': 'manual', 'include': [{'path': [{'type': 'database', 'by': 'id', 'id': 'analytics'}]}], 'exclude': [{'path': [{'type': 'database', 'by': 'id', 'id': 'analytics'}, {'type': 'schema', 'by': 'id', 'id': 'staging'}]}]}],
    )


class ConnectionSetupFlow(str, Enum):
    __str__ = str.__str__
    credentials = 'credentials'
    authorization = 'authorization'


class AddedToConnectionMode(str, Enum):
    __str__ = str.__str__
    workspace = 'workspace'
    personal = 'personal'


class ConnectionSetupMethodDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ..., description='Method name to submit when starting, testing or completing setup.'
    )
    title: str
    description: str | None = None
    modes: list[Mode]
    flow: ConnectionSetupFlow = Field(
        ...,
        description='Submit inputs directly for credentials; start a session for authorization.',
    )
    inputs: dict[str, Any] = Field(
        ...,
        description='JSON Schema describing the input fields, including required fields and constraints.',
    )
    secret_fields: list[str] = Field(
        ...,
        alias='secretFields',
        description='Input field names whose values are credentials. No credential values are returned.',
    )
    added_to_connection_modes: list[AddedToConnectionMode] = Field(
        ...,
        alias='addedToConnectionModes',
        description='Modes in which this method must be added to an existing connection rather than creating one.',
    )


class ConnectionSetupResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    platform: str
    name: str
    description: str
    supports_scoped_access: bool = Field(
        ...,
        alias='supportsScopedAccess',
        description='Whether the organization chooses what a connection of this platform mines, as workspace access preferences.',
    )
    preferences_required: bool = Field(
        ...,
        alias='preferencesRequired',
        description='Whether workspace connections require saved access preferences for Context mining. Personal connections use tools only.',
    )
    methods: list[ConnectionSetupMethodDto]


class ConnectionSetupStepDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    operation: str = Field(..., description='Management operation to perform next.')
    description: str = Field(..., description='What the user needs to choose or correct.')


class ConnectionSuggestionRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    method: str
    mode: Mode


class ConnectionSuggestionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    suggestion: dict[str, Any] | None = Field(
        ...,
        description="The platform's suggestion for a new connection of the method; null when it suggests none.",
    )


class ConnectionViewsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connections: list[dict[str, Any]]


class ContentProjectionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    fields: list[str] | None = Field(
        None, description='Top-level scalar field names to project.', examples=[['isPartial']]
    )
    arrays: dict[str, list[str]] | None = Field(
        None,
        description='Per-array projection: object keys are array field names; the value lists the element fields to keep.',
        examples=[{'channels': ['channelId', 'channelName', 'isPrivate']}],
    )


class ContextEntityResultDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    display_name: str = Field(..., alias='displayName')
    data_path: list[str] = Field(..., alias='dataPath')
    connection_id: str = Field(..., alias='connectionId')
    platform: str
    entity_type: str = Field(..., alias='entityType')
    item_count: int = Field(..., alias='itemCount')
    child_count: int | None = Field(..., alias='childCount')


class ContextEntitySearchMode(str, Enum):
    __str__ = str.__str__
    mention = 'mention'
    picker = 'picker'


class ContextGraphCypherRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope_id: int | None = Field(
        None,
        alias='scopeId',
        description='Mark nodes belonging to this published scope. Keeps the surrounding graph; meta.scope returns the scope ID and member node IDs in this slice.',
        ge=1,
    )
    cypher: str = Field(
        ...,
        description='One read-only openCypher statement over your organization’s graph. Return nodes, relationships, or paths to visualize them; scalar and aggregation results are returned as rows. Use parameters separately. Writes are rejected.',
        examples=['MATCH p=(a:DataAsset)-[:READS]->(b:DataAsset) WHERE a.name = $name RETURN p LIMIT 100'],
        max_length=20000,
        min_length=1,
    )
    parameters: dict[str, Any] | None = Field(
        None,
        description='JSON query parameters. Parameter and nested map keys must be Cypher identifiers.',
        examples=[{'name': 'orders'}],
    )
    max_rows: int | None = Field(
        200,
        alias='maxRows',
        description='Maximum result rows. The graph is also bounded to 1,000 nodes and 3,000 relationships; truncation is reported.',
        ge=1,
        le=500,
    )


class ContextGraphCypherResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    rows: list[dict[str, Any]] = Field(
        ...,
        description='Result rows keyed by column name, including scalar results and returned graph values.',
    )
    row_count: int = Field(
        ..., alias='rowCount', description='Number of result rows returned.', examples=[12]
    )
    subgraph: dict[str, Any] = Field(
        ...,
        description='Visualization nodes and edges extracted from returned nodes, relationships, paths, lists, and maps. Relationship endpoints are included.',
    )
    meta: dict[str, Any] = Field(
        ...,
        description='Row and graph limits and truncation flags. These describe the query result, not the whole database.',
    )


class ContextGraphNodeRelationsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    node: dict[str, Any]
    subgraph: dict[str, Any] = Field(..., description='The graph `nodes` and `edges`.')
    meta: dict[str, Any] = Field(
        ...,
        description='The relation totals, how many are shown, whether they are truncated, and the relation groups.',
    )


class DataPathItem(RootModel[str]):
    root: str = Field(..., max_length=2048)


class ContextGraphScopeAnchorDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='The node ID in the current graph view.', max_length=2048)
    data_path: list[DataPathItem] = Field(
        ...,
        alias='dataPath',
        description='The node’s exact data path, or an empty array when absent.',
        max_length=100,
    )


class ContextGraphScopeRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope_id: int = Field(
        ..., alias='scopeId', description='A published scope the caller can use.', ge=1
    )
    anchors: list[ContextGraphScopeAnchorDto] = Field(
        ...,
        description='Context nodes already loaded in the graph. Entity nodes are not scope anchors.',
        max_length=10000,
    )


class ContextGraphScopeResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: int = Field(..., description='The selected published scope ID.')
    node_ids: list[str] = Field(
        ...,
        alias='nodeIds',
        description='Submitted node IDs matching authorized context in the published scope.',
    )


class ContextGraphViewResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    subgraph: dict[str, Any] = Field(..., description='The graph `nodes` and `edges`.')
    meta: dict[str, Any] = Field(
        ...,
        description='Whether the view is partial (`truncated`), its node limit, and, when asked for, the facets of the returned slice.',
    )


class ContextItemAncestorDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(
        ..., description='Stable identifier of the ancestor.', examples=['ancestor-123']
    )
    display_name: str | None = Field(
        ...,
        alias='display_name',
        description='Human-readable label. Generic path-token ancestry copies the same platform segment as uid. Null only when an explicit entry stored no name.',
        examples=['acme'],
    )
    type: str | None = Field(
        ...,
        description='Optional ancestor kind. Null when the source provides only platform path tokens.',
        examples=['container'],
    )


class UserFeedback(str, Enum):
    __str__ = str.__str__
    negative = 'negative'
    neutral = 'neutral'
    positive = 'positive'


class ContextItemGroupPermissionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    use: bool = Field(..., description='Group members can view the item.')
    manage: bool = Field(
        ..., description='Group members can edit, delete and change access to the item.'
    )


class ContextItemKind(str, Enum):
    __str__ = str.__str__
    note = 'note'
    saved_query = 'saved_query'
    link = 'link'


class ContextItemMutationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='UID of the created or updated context item.')


class ContextItemSharePermission(str, Enum):
    __str__ = str.__str__
    use = 'use'
    manage = 'manage'


class ContextItemSharedUserDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: str = Field(
        ...,
        description='Empty for a user whose email is unknown; such an entry is matched by userId.',
    )
    user_id: str | None = Field(None, alias='userId')
    permission: ContextItemSharePermission | None = None


class ContextItemVisibility(str, Enum):
    __str__ = str.__str__
    shared = 'shared'
    private = 'private'
    custom = 'custom'


class ContextSuggestionReason(str, Enum):
    __str__ = str.__str__
    conflict = 'conflict'
    duplicate = 'duplicate'
    outdated = 'outdated'
    inaccurate = 'inaccurate'
    ambiguous = 'ambiguous'
    missing_info = 'missing_info'


class ContextSuggestionSourceState(str, Enum):
    __str__ = str.__str__
    current = 'current'
    changed = 'changed'


class ContextSuggestionStatus(str, Enum):
    __str__ = str.__str__
    open = 'open'
    resolved = 'resolved'
    dismissed = 'dismissed'
    superseded = 'superseded'
    obsolete = 'obsolete'


class ContextTypeFacetCountDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_type: str
    count: int


class ConversationFileDownloadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str = Field(
        ...,
        alias='fileName',
        description='File basename (e.g. `report.csv`).',
        examples=['report.csv'],
    )
    file_path: str = Field(
        ...,
        alias='filePath',
        description="Full path inside the thread's virtual filesystem.",
        examples=['/output/report.csv'],
    )
    content_base64: str = Field(
        ...,
        alias='contentBase64',
        description='Base64-encoded file content.',
        examples=['aGVsbG8gd29ybGQK'],
    )
    size_bytes: int = Field(
        ...,
        alias='sizeBytes',
        description='File size in bytes (UTF-8 byte length of the decoded payload).',
        examples=[13],
    )
    mime_type: str = Field(
        ...,
        alias='mimeType',
        description='Best-guess MIME type based on the file extension.',
        examples=['text/csv'],
    )
    created_at: str | None = Field(
        None,
        alias='createdAt',
        description='ISO-8601 file creation timestamp, when known.',
        examples=['2026-05-01T10:30:00.000Z'],
    )
    modified_at: str | None = Field(
        None,
        alias='modifiedAt',
        description='ISO-8601 last-modified timestamp, when known.',
        examples=['2026-05-01T10:45:00.000Z'],
    )


class ConversationFileDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ..., description='File basename (e.g. `report.csv`).', examples=['report.csv']
    )
    path: str = Field(
        ...,
        description="Full path inside the thread's virtual filesystem.",
        examples=['/output/report.csv'],
    )
    size_bytes: int = Field(
        ..., alias='sizeBytes', description='File size in bytes.', examples=[4096]
    )
    mime_type: str = Field(
        ...,
        alias='mimeType',
        description='Best-guess MIME type based on the file extension.',
        examples=['text/csv'],
    )
    created_at: str | None = Field(
        None,
        alias='createdAt',
        description='ISO-8601 file creation timestamp, when known.',
        examples=['2026-05-01T10:30:00.000Z'],
    )
    modified_at: str | None = Field(
        None,
        alias='modifiedAt',
        description='ISO-8601 last-modified timestamp, when known.',
        examples=['2026-05-01T10:45:00.000Z'],
    )


class ConversationFilesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    next_page_token: str | None = Field(..., alias='nextPageToken')
    files: list[ConversationFileDto] = Field(
        ...,
        description='Files attached to the thread, each with a short-lived pre-signed download URL.',
    )


class ConversationListItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    thread_id: str = Field(
        ..., alias='threadId', description='Opaque thread id.', examples=['agent_42_abc-xyz']
    )
    scope_id: int = Field(
        ...,
        alias='scopeId',
        description='Numeric scope id returned by the list adapter. This is not conversation ownership.',
        examples=[42],
    )
    first_message: str = Field(
        ...,
        alias='firstMessage',
        description='Preview of the first user turn, used as a list-row caption. Falls back to a stable placeholder when the thread has no human turn yet. Empty when the caller did not take part in the conversation.',
        examples=['Run the churn analysis for last 30 days.'],
    )
    title: str | None = Field(
        ...,
        description='User-managed display title. Null until the user renames the conversation, and null when the caller did not take part in it.',
        examples=['Q3 Revenue Analysis'],
    )
    source: str | None = Field(
        None,
        description='UI surface the conversation was started from (e.g. `context_chat`, `home`). Not constrained to the `RunSource` enum: historical rows carry legacy values. Null when unknown or when the caller did not take part in the conversation, absent on responses that predate the field.',
        examples=['context_chat'],
    )
    message_count: int = Field(
        ...,
        alias='messageCount',
        description='Total number of message turns in the (post-collapse) conversation. 0 when the caller did not take part in it.',
        examples=[12],
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='ISO-8601 timestamp of the first checkpoint.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='ISO-8601 timestamp of the latest checkpoint.',
        examples=['2026-05-01T11:00:00.000Z'],
    )
    tools_used: list[str] | None = Field(
        None,
        alias='toolsUsed',
        description='Distinct tool names invoked across this conversation. Present only when `includeTools=true` is requested and the caller took part in the conversation.',
        examples=[['sql_runner']],
    )
    user_ids: list[str] = Field(
        ...,
        alias='userIds',
        description='Distinct user ids that participated in this thread.',
        examples=[['user_abc']],
    )
    owned_by_caller: bool | None = Field(
        None,
        alias='ownedByCaller',
        description='Whether the caller took part in this conversation. Only a participant can open, rename or download files from a conversation; for any other row the list carries only who took part and when.',
        examples=[True],
    )


class ConversationMessageType(str, Enum):
    __str__ = str.__str__
    human = 'human'
    ai = 'ai'
    system = 'system'
    tool = 'tool'
    unknown = 'unknown'


class ConversationMessageWindowDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    start_index: int = Field(
        ...,
        alias='startIndex',
        description='Zero-based source-message index of the first returned message. Source-message indexes include non-visible tool and system messages.',
        examples=[90],
    )
    end_index: int = Field(
        ...,
        alias='endIndex',
        description='Exclusive zero-based source-message index after the last returned message.',
        examples=[120],
    )
    total_messages: int = Field(
        ...,
        alias='totalMessages',
        description='Total source-message count used for paging. The returned visible message array can be shorter than endIndex - startIndex.',
        examples=[120],
    )
    has_more_before: bool = Field(
        ...,
        alias='hasMoreBefore',
        description='Whether an older message window exists before startIndex.',
        examples=[True],
    )
    has_more_after: bool = Field(
        ...,
        alias='hasMoreAfter',
        description='Whether a newer message window exists after endIndex.',
        examples=[False],
    )


class ConversationRecipientsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    recipients: list[str] = Field(..., description='User IDs with access to the conversation.')
    next_page_token: str | None = Field(
        ..., alias='nextPageToken', description='Token for the next page, or null when complete.'
    )


class MatchType(str, Enum):
    __str__ = str.__str__
    title_ = 'title'
    content = 'content'


class ConversationSearchMatchDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    match_type: MatchType = Field(
        ...,
        alias='matchType',
        description='Whether the row matched a user-managed title or deeper message content.',
    )
    item: ConversationListItemDto
    snippet: str | None = Field(
        None,
        description='Short excerpt around the content match. Omitted for title matches.',
        examples=['…query syntax for level-of-detail expressions…'],
    )


class CoverageNodeItemsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    items: list[dict[str, Any]]
    total_count: int = Field(..., alias='totalCount')
    has_more: bool = Field(..., alias='hasMore')
    cursor: str | None


class CoverageRefreshResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    workflow_id: str = Field(..., alias='workflowId')
    run_id: str = Field(..., alias='runId')
    already_started: bool | None = Field(
        None, alias='alreadyStarted', description='True when the connection was already refreshing.'
    )


class CoverageReportsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    reports: list[dict[str, Any]] = Field(
        ..., description='One coverage report per connection the caller can read.'
    )


class CreateArtifactFolderDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str
    parent_id: str | None = Field(None, alias='parentId')


class CreateCustomContextItemRelationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    from_uid: str = Field(
        ...,
        alias='fromUid',
        description='Uid of the source context item.',
        examples=['00000000-0000-4000-a000-000000000abc'],
    )
    to_uid: str = Field(
        ...,
        alias='toUid',
        description='Uid of the target context item.',
        examples=['00000000-0000-4000-a000-000000000def'],
    )
    relation_type: str = Field(
        ...,
        alias='relationType',
        description='Snake_case relation type describing how the source relates to the target. Reserved system types cannot be used: contains, reads, joins_with, has_context, has_feedback, filters_by, context_relation, mentions, defines, duplicates, overlaps, contradicts, refers_to. Dotted names are also reserved.',
        examples=['depends_on'],
    )
    edge_properties: dict[str, str | float | bool | list[str | float | bool]] | None = Field(
        None,
        alias='edgeProperties',
        description='Edge properties, replacing the previous map. Up to 100 keys matching ^[A-Za-z_][A-Za-z0-9_]{0,63}$ and 65536 UTF-8 JSON bytes; fromContextItemUid, toContextItemUid, relationType, createdAt and updatedAt are reserved. Values are strings, finite numbers, booleans, or arrays of those. Omission writes an empty map.',
        examples=[{'version': 'v1.1.8', 'source': 'go.mod'}],
        max_length=100,
    )


class CreateMemberGroupDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(..., min_length=1)
    description: str | None = None


class CreateSupportTicketDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str = Field(..., min_length=1)
    description: str = Field(..., min_length=1)
    creator_email: str | None = Field(None, alias='creatorEmail')
    creator_name: str | None = Field(None, alias='creatorName')


class CreatedContextItemResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    in_scope: bool | None = Field(
        None, alias='inScope', description='Whether the supplied scope selects the created item.'
    )
    uid: str = Field(
        ...,
        description='UUID of the newly-created context item. Use it on subsequent GET / PATCH / DELETE calls.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    context_item_id: str = Field(
        ...,
        alias='contextItemId',
        deprecated=True,
        description='Deprecated: use `uid`, which holds the same value.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    kind: ContextItemKind = Field(
        ..., description='Kind of context item created.', examples=['note']
    )
    s3_key: str | None = Field(
        None,
        alias='s3Key',
        description='Tenant S3 key for the raw content blob (notes, saved queries, links). Null for kinds without S3 backing.',
        examples=['context_notes/7a3f9d2c.../Q3_churn_analysis.md'],
    )
    title: str | None = Field(
        None,
        description='Resolved title for the created item. Null for kinds without a title field.',
        examples=['Q3 churn analysis'],
    )


class CreatedCustomContextItemResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    in_scope: bool | None = Field(
        None, alias='inScope', description='Whether the supplied scope selects the created item.'
    )
    uid: str = Field(
        ...,
        description='Stable uid of the created or updated custom context item.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    context_item_id: str = Field(
        ...,
        alias='contextItemId',
        deprecated=True,
        description='Deprecated: use `uid`, which holds the same value.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    context_type: str = Field(
        ...,
        alias='contextType',
        description='Stored custom context type.',
        examples=['custom_entity_metadata'],
    )
    data_path: list[str] = Field(
        ...,
        alias='dataPath',
        description='Canonical hierarchy path rooted at the virtual `custom` connection and the customer-defined source.',
        examples=[['custom', 'billing-db', 'contracts', 'contract-123']],
    )
    title: str | None = Field(
        ..., description='Display title resolved for the item.', examples=['Acme renewal contract']
    )


class CreatedIngestedDataResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description="The stored object's id, the same value as `checksum`.",
        examples=['84f90e54a330d84e157af078f35409b093299941ffc623af900cd05bfc061b3d'],
    )
    checksum: str = Field(
        ...,
        description='Lowercase SHA-256 checksum of the canonical JSON envelope.',
        examples=['84f90e54a330d84e157af078f35409b093299941ffc623af900cd05bfc061b3d'],
    )


class CustomAttributeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(..., description='Attribute name.', examples=['status'])
    data_type: str | None = Field(
        None, alias='dataType', description='Customer-defined attribute type.', examples=['string']
    )
    value: dict[str, Any] | None = Field(
        None, description='Representative value for this attribute.'
    )


class CustomContextItemKind(str, Enum):
    __str__ = str.__str__
    source = 'source'
    collection = 'collection'
    entity = 'entity'
    field = 'field'
    entity_samples = 'entity_samples'


class CustomContextItemRelationResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description="The relation's id: the URL-encoded `fromUid`, `relationType` and the URL-encoded `toUid`, joined by `:`. A relation is idempotent by that triple, and `:` cannot appear in any of the three parts.",
        examples=['00000000-0000-4000-a000-000000000abc:depends_on:00000000-0000-4000-a000-000000000def'],
    )
    from_uid: str = Field(..., alias='fromUid')
    to_uid: str = Field(..., alias='toUid')
    relation_type: str = Field(..., alias='relationType')


class CustomItemUidDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='Custom context item UID.')


class CustomRelationKeyDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    from_uid: str = Field(
        ...,
        alias='fromUid',
        description='Uid of the source context item.',
        examples=['00000000-0000-4000-a000-000000000abc'],
    )
    to_uid: str = Field(
        ...,
        alias='toUid',
        description='Uid of the target context item.',
        examples=['00000000-0000-4000-a000-000000000def'],
    )
    relation_type: str = Field(
        ...,
        alias='relationType',
        description='Snake_case relation type describing how the source relates to the target. Reserved system types cannot be used: contains, reads, joins_with, has_context, has_feedback, filters_by, context_relation, mentions, defines, duplicates, overlaps, contradicts, refers_to. Dotted names are also reserved.',
        examples=['depends_on'],
    )


class DashboardAlertFrequency(str, Enum):
    __str__ = str.__str__
    hourly = 'hourly'
    daily = 'daily'
    weekly = 'weekly'


class DashboardAlertOperator(str, Enum):
    __str__ = str.__str__
    above = 'above'
    below = 'below'


class DashboardAlertRecipientOptionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    user_id: str = Field(..., alias='userId')
    name: str
    email: str | None
    image_url: str | None = Field(..., alias='imageUrl')


class DashboardAlertResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: int
    dashboard_id: str = Field(..., alias='dashboardId')
    tile_id: str = Field(..., alias='tileId')
    tile_title: str | None = Field(
        ...,
        alias='tileTitle',
        description='Null when the published version no longer has the tile.',
    )
    name: str
    operator: DashboardAlertOperator
    threshold: float
    format: dict[str, Any] = Field(..., description='How the dashboard formats the tile value.')
    schedule: dict[str, Any] | None = Field(
        ..., description='Null when the workflow no longer has a schedule trigger.'
    )
    recipients: list[dict[str, Any]]
    owner: dict[str, Any]
    is_enabled: bool = Field(..., alias='isEnabled')
    last_check_at: str | None = Field(..., alias='lastCheckAt')
    next_check_at: str | None = Field(..., alias='nextCheckAt')
    workflow_url: str = Field(
        ..., alias='workflowUrl', description="App-relative path of the workflow's builder page."
    )
    can_edit: bool = Field(..., alias='canEdit')
    can_delete: bool = Field(..., alias='canDelete')
    can_view_runs: bool = Field(..., alias='canViewRuns')
    created_at: str = Field(..., alias='createdAt')


class DashboardAlertScheduleDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    frequency: DashboardAlertFrequency
    time_of_day: str
    timezone: str
    weekdays: list[str] | None = None


class DashboardChartDatasetDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="allow")
    label: str = Field(..., max_length=500, min_length=1)
    value_column: str = Field(..., alias='valueColumn', max_length=500, min_length=1)


class DashboardDraftSnapshotDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    created_by_user_id: str = Field(..., alias='createdByUserId')
    created_at: str = Field(..., alias='createdAt', examples=['2026-09-16T10:00:00.000Z'])


class DashboardElementKind(str, Enum):
    __str__ = str.__str__
    chart = 'chart'
    kpi = 'kpi'
    table = 'table'
    markdown = 'markdown'
    filter = 'filter'


class DashboardElementLayoutDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    x: int = Field(..., description='Left column, 0 through 11.', ge=0, le=11)
    y: int = Field(..., description='Top row, starting at 0.', ge=0)
    w: int = Field(..., description='Width in grid columns.', ge=1, le=12)
    h: int = Field(..., description='Height in grid rows.', ge=1)
    sticky: bool | None = Field(
        None,
        description='Set true on a filter to keep it in the top bar across tabs while scrolling. The grid coordinates apply when the filter returns to the grid. Defaults to false.',
    )


class Option(RootModel[str]):
    root: str = Field(..., max_length=500)


class DefaultValue(RootModel[list[str]]):
    root: list[str] = Field(
        ...,
        description='Use { start, end } for date/datetime ranges; null clears the default. The value must match the filterType and allowMultiple setting.',
        max_length=1000,
        min_length=1,
    )


class DefaultValue1(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    start: str | None = None
    end: str | None = None


class DashboardElementSummaryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    kind: DashboardElementKind
    title: str
    layout: dict[str, Any] | None = Field(
        ..., description='Grid position (x, y, w, h), or null when the element has none.'
    )
    sql_references: list[str] | None = Field(
        None,
        alias='sqlReferences',
        description='Filters only: the exact {{ ... }} templates tile SQL uses to reference this filter; empty when it cannot be referenced.',
    )


class DashboardExecutionCancelledResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    cancelled: bool = Field(
        ..., description="False when the execution was unknown, finished or not the caller's."
    )


class DashboardFilterOptionsQueryPatchDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: str | None = Field(
        None,
        alias='connectionId',
        description='Connection the options query runs on.',
        max_length=200,
    )
    sql: str | None = Field(
        None, description='SQL that returns the dropdown options.', max_length=100000
    )
    value_column: str | None = Field(
        None,
        alias='valueColumn',
        description='Result column holding each option value.',
        max_length=200,
    )
    label_column: str | None = Field(
        None,
        alias='labelColumn',
        description='Result column holding each option label.',
        max_length=200,
    )


class DashboardFilterOptionsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    rows: list[dict[str, Any]] = Field(..., description='The option rows of the filter query.')


class DashboardFilterType(str, Enum):
    __str__ = str.__str__
    text_pattern = 'text_pattern'
    dropdown = 'dropdown'
    query_dropdown = 'query_dropdown'
    date = 'date'
    datetime = 'datetime'
    datetime_sec = 'datetime_sec'
    date_range = 'date_range'
    datetime_range = 'datetime_range'
    datetime_sec_range = 'datetime_sec_range'
    text = 'text'
    number = 'number'
    boolean = 'boolean'


class DashboardFilterValueType(str, Enum):
    __str__ = str.__str__
    string = 'string'
    number = 'number'
    boolean = 'boolean'
    date = 'date'
    datetime = 'datetime'
    string_list = 'string_list'
    number_list = 'number_list'


class DashboardGroupPermissionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    use: bool = Field(..., description='Group members can view the dashboard.')
    manage: bool = Field(..., description='Group members can edit the dashboard.')


class DashboardLayoutElementDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    element_id: str = Field(
        ...,
        alias='elementId',
        description='Id of the dashboard element to place.',
        max_length=100,
        min_length=1,
    )
    layout: DashboardElementLayoutDto


class DashboardQuotationStyle(str, Enum):
    __str__ = str.__str__
    single = 'single'
    double = 'double'
    none = 'none'


class DashboardSharePermission(str, Enum):
    __str__ = str.__str__
    use = 'use'
    manage = 'manage'


class DashboardSharedUserDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: str
    user_id: str | None = Field(None, alias='userId')
    permission: DashboardSharePermission | None = None


class SunburstMode(str, Enum):
    __str__ = str.__str__
    asset_first = 'asset-first'
    context_first = 'context-first'


class DashboardTabDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., max_length=100, min_length=1)
    title: str = Field(..., max_length=80, min_length=1)
    element_ids: list[str] = Field(
        ...,
        alias='elementIds',
        description='Tile and filter ids belonging to this tab.',
        max_length=300,
    )


class DashboardTileExecutionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    execution_id: str = Field(
        ...,
        alias='executionId',
        description='Pass to the cancel-execution route to stop the query.',
    )
    rows: list[dict[str, Any]]
    metadata: dict[str, Any] = Field(
        ..., description='Query metadata, as the connection returned it.'
    )
    cache_status: str | None = Field(..., alias='cacheStatus')


class DashboardTileKind(str, Enum):
    __str__ = str.__str__
    chart = 'chart'
    kpi = 'kpi'
    table = 'table'
    markdown = 'markdown'


class DashboardValueFormat(str, Enum):
    __str__ = str.__str__
    number = 'number'
    currency = 'currency'
    percent = 'percent'


class DashboardVersionKind(str, Enum):
    __str__ = str.__str__
    published = 'published'
    draft_snapshot = 'draft_snapshot'


class DashboardView(str, Enum):
    __str__ = str.__str__
    active = 'active'
    draft = 'draft'


class DashboardVisibility(str, Enum):
    __str__ = str.__str__
    shared = 'shared'
    private = 'private'
    custom = 'custom'


class DataAssetFilterDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    connection_id: str | None = Field(
        None, description='The connection. Required on every entry.', max_length=200
    )
    path: list[str] | None = Field(
        None,
        description='Path below the connection; empty or absent for the whole connection.',
        max_length=20,
    )
    database: str | None = Field(
        None, description='Legacy form of the first path segment.', max_length=200
    )
    schema_: str | None = Field(
        None, alias='schema', description='Legacy form of the second path segment.', max_length=200
    )
    context_types: list[str] | None = Field(
        None,
        alias='contextTypes',
        description="Only this connection's items of these context types (1-200). Allowed on a whole-connection entry (no path) when no entry in the same list has a path.",
        max_length=200,
        min_length=1,
    )


class DataAssetsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    connections: list[dict[str, Any]] = Field(
        ...,
        description='One entry per connection. With `include=contextTypeCounts`, each entry also has `context_type_counts`: its item count per context type, under the same filters as its `filtered_count`: every filter except the data-asset selection (including context types picked for a connection).',
    )
    data_assets: list[dict[str, Any]] = Field(..., alias='dataAssets')
    total_count: int = Field(..., alias='totalCount')
    limit: int
    offset: int


class DataClassificationStatus(str, Enum):
    __str__ = str.__str__
    pending = 'pending'
    complete = 'complete'
    sampled = 'sampled'
    budget_exhausted = 'budget_exhausted'
    disabled = 'disabled'
    unavailable = 'unavailable'
    failed = 'failed'
    empty = 'empty'


class DataClassificationVersion(float, Enum):
    number_1 = 1


class DeleteContextItemResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(
        ...,
        description='UUID of the deleted context item.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    context_type: str = Field(
        ...,
        alias='contextType',
        description='Context type of the deleted item. Deleting a `managed_table` immediately revokes access. Background cleanup removes rows and revision history and releases the SQL name. Dashboards and saved artifacts remain. Affected tiles show “Data unavailable” on refresh.',
        examples=['note'],
    )


class DeleteCustomRelationsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    relations: list[CustomRelationKeyDto] = Field(
        ..., description='Directed relations to remove.', max_length=500, min_length=1
    )


class DeleteCustomUidsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uids: list[str] = Field(
        ..., description='Custom item UIDs to delete.', max_length=1000, min_length=1
    )
    validate_only: bool | None = Field(
        None,
        alias='validateOnly',
        description='Return matching UIDs without deleting anything. Defaults to false.',
    )
    cascade: bool | None = Field(
        None, description='Include visible descendants and entity samples. Defaults to false.'
    )


class DeletedCustomRelationsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    relations: list[CustomContextItemRelationResponseDto] = Field(
        ..., description='Relations removed by this request.'
    )
    deleted_count: int = Field(
        ..., alias='deletedCount', description='Number of relations removed.'
    )


class DirectoryGroupMembersSyncStatusValue(str, Enum):
    __str__ = str.__str__
    idle = 'idle'
    running = 'running'
    completed = 'completed'
    errored = 'errored'


class DirectoryMappingConvertedItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='The converted group, the same value as `memberGroupUid`.')
    member_group_uid: str = Field(..., alias='memberGroupUid')
    external_group_id: str = Field(..., alias='externalGroupId')
    name: str


class DirectoryMappingItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    member_group_uid: str = Field(
        ...,
        alias='memberGroupUid',
        description='uid of the existing native member group to convert.',
    )
    external_group_id: str = Field(
        ...,
        alias='externalGroupId',
        description='externalId of the synced catalog group to map onto.',
    )


class DirectoryMappingTargetDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    external_group_id: str = Field(
        ...,
        alias='externalGroupId',
        description='externalId of the synced catalog group to map the member group onto.',
    )


class DirectoryMappingsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    mappings: list[DirectoryMappingItemDto]


class DirectoryMappingsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    converted: list[DirectoryMappingConvertedItemDto]


class DirectorySyncSetupResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    client_id: str = Field(..., alias='clientId')
    service_account_email: str = Field(..., alias='serviceAccountEmail')
    scopes: list[str]


class DirectorySyncStatusValue(str, Enum):
    __str__ = str.__str__
    disabled = 'disabled'
    catalog_syncing = 'catalog_syncing'
    active = 'active'


class DisableDirectorySyncResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    disabled: bool


class DocumentArtifactKind(str, Enum):
    __str__ = str.__str__
    report = 'report'
    presentation = 'presentation'
    data_app = 'data_app'


class DownloadManagedTableDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope_id: int | None = Field(
        None,
        alias='scopeId',
        description='Numeric ID of the published scope whose tool settings apply.',
        ge=1,
        le=2147483647,
    )
    handle: str = Field(
        ...,
        description='Opaque handle returned by the export operation.',
        max_length=4096,
        min_length=1,
    )


class EditCommentMessageDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID = Field(..., description='Id of your message to edit, from the thread list.')
    expected_body: str = Field(
        ...,
        alias='expectedBody',
        description='The exact current message text. A concurrent edit returns 409.',
        max_length=4000,
        min_length=1,
    )
    body: str = Field(
        ...,
        description='Replacement text. Previous mention tags are cleared.',
        max_length=4000,
        min_length=1,
    )


class EditorCountDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    user_id: str
    name: str
    email: str
    image_url: str | None
    count: int


class EmailDashboardDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: EmailStr
    request_id: UUID = Field(..., alias='requestId')


class EmailDomainRelation(str, Enum):
    __str__ = str.__str__
    internal = 'internal'
    external = 'external'
    unresolved = 'unresolved'


class EnableDirectorySyncResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    status: DirectorySyncStatusValue


class ErrorEnvelopeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    code: ApiErrorCode = Field(..., description='Modus-specific machine code.')
    status: ApiErrorStatus = Field(..., description='Canonical status string for the error.')
    message: str = Field(..., examples=['Scope was not found or you lack permission.'])
    request_id: str = Field(..., alias='requestId', examples=['req_01HQ7K8ABCDEFGHIJKLMNOPQRS'])
    info: dict[str, Any] | None = Field(
        None,
        description="Optional domain-specific context. Shape varies per endpoint — see the operation's error response examples.",
        examples=[{'scopeId': 42}],
    )


class ErrorResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    error: ErrorEnvelopeDto


class EvaluationCadenceFrequency(str, Enum):
    __str__ = str.__str__
    daily = 'daily'
    weekly = 'weekly'
    monthly = 'monthly'
    custom = 'custom'


class EvaluationCaseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Stable id of the evaluation case.', min_length=1)
    task: str = Field(..., description='What the scope should do for this case.')
    expected_output: str = Field(
        ..., alias='expectedOutput', description='What a correct result looks like.'
    )


class EvaluationCaseInProgressDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    case_id: str = Field(..., alias='caseId', description='Evaluation case ID')
    task: str = Field(..., description='Task being evaluated')
    scope_run_id: str | None = Field(
        ..., alias='scopeRunId', description='ID of the scope run answering the task'
    )
    session_id: str | None = Field(
        ..., alias='sessionId', description='Conversation session of that scope run'
    )


class EvaluationCaseInputDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str | None = Field(
        None,
        description='Stable id of the case. Omit it on a new case and one is assigned.',
        min_length=1,
    )
    task: str = Field(
        ..., description='What the scope should do for this case. An empty string is allowed.'
    )
    expected_output: str = Field(
        ...,
        alias='expectedOutput',
        description='What a correct result looks like. An empty string is allowed.',
    )


class EvaluationRecipientDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    clerk_user_id: str = Field(..., alias='clerkUserId', description='Clerk user ID')
    email: str = Field(..., description='Email address')
    name: str | None = Field(None, description='Display name')


class EvaluationResultDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Result ID')
    case_id: str = Field(..., alias='caseId', description='Evaluation case ID')
    task: str = Field(..., description='Task that was evaluated')
    expected_output: str = Field(..., alias='expectedOutput', description='Expected output')
    actual_output: str | None = Field(
        None, alias='actualOutput', description='Actual output from the scope'
    )
    passed: bool | None = Field(None, description='Whether the case passed')
    score: float | None = Field(None, description='Score (0-100)')
    reasoning: str | None = Field(None, description='Judge reasoning')
    was_passing_before: bool | None = Field(
        None,
        alias='wasPassingBefore',
        description='Whether this case was passing in the previous run',
    )
    scope_run_id: str | None = Field(
        None, alias='scopeRunId', description='ID of the scope run that produced this result'
    )
    session_id: str | None = Field(
        None,
        alias='sessionId',
        description='Conversation session of the scope run that produced this result',
    )


class EvaluationRunStatus(str, Enum):
    __str__ = str.__str__
    running = 'running'
    completed = 'completed'
    completed_with_errors = 'completed_with_errors'
    failed = 'failed'


class EvaluationRunTrigger(str, Enum):
    __str__ = str.__str__
    scheduled = 'scheduled'
    manual = 'manual'


class EvaluationRunWithResultsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Run ID')
    skill_id: int = Field(..., alias='skillId', description='Scope ID')
    trigger: EvaluationRunTrigger = Field(..., description='How the run was triggered')
    status: EvaluationRunStatus = Field(..., description='Run status')
    started_at: AwareDatetime = Field(..., alias='startedAt', description='When the run started')
    finished_at: AwareDatetime | None = Field(
        None, alias='finishedAt', description='When the run finished'
    )
    total_cases: int = Field(
        ..., alias='totalCases', description='Total number of evaluation cases'
    )
    passed_cases: int = Field(..., alias='passedCases', description='Number of passed cases')
    failed_cases: int = Field(..., alias='failedCases', description='Number of failed cases')
    avg_score: float | None = Field(None, alias='avgScore', description='Average score (0-100)')
    is_regression: bool = Field(
        ..., alias='isRegression', description='Whether this run detected a regression'
    )
    judge_model: str | None = Field(None, alias='judgeModel', description='Judge model used')
    error_message: str | None = Field(
        None, alias='errorMessage', description='Error message if failed'
    )
    triggered_by_user_id: str | None = Field(
        None,
        alias='triggeredByUserId',
        description='The user, or service account (sat_…), that started a manual run, or the scope owner a scheduled run ran as. Null when the run recorded nobody.',
    )
    results: list[EvaluationResultDto] = Field(
        ..., description='Per-case results of the cases judged so far'
    )
    in_progress: list[EvaluationCaseInProgressDto] | None = Field(
        None,
        alias='inProgress',
        description='Cases that are running now and not yet judged; present only while the run is running',
    )


class EvaluationSlackChannelDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: UUID = Field(
        ..., alias='connectionId', description='Modus connection UUID for Slack'
    )
    slack_user_id_by_recipient: dict[str, Any] = Field(
        ..., alias='slackUserIdByRecipient', description='Mapping of Clerk user ID to Slack user ID'
    )


class ExecuteDashboardFilterOptionsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    filters: dict[str, Any] | None = None
    view: DashboardView | None = None
    version_id: str | None = Field(None, alias='versionId')
    refresh_cache: bool | None = Field(None, alias='refreshCache')


class ExecuteManagedTableDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope_id: int | None = Field(
        None,
        alias='scopeId',
        description='Numeric ID of the published scope whose tool settings apply.',
        ge=1,
        le=2147483647,
    )
    sql: str = Field(
        ...,
        description='An atomic SQL batch on one table. Use its SQL name from the table list.',
        examples=["INSERT INTO renewal_tracker VALUES ('acme', '2027-01-15'); SELECT * FROM renewal_tracker"],
        max_length=32768,
        min_length=1,
    )
    expected_revision: int | None = Field(
        None,
        alias='expectedRevision',
        description='Current table revision. Required when the batch edits rows or schema.',
        ge=1,
        le=9007199254740991,
    )
    operation_id: str | None = Field(
        None,
        alias='operationId',
        description='Client-generated retry identifier. Required when the batch edits rows or schema.',
        max_length=128,
        min_length=1,
    )


class ActorTypeEnum(str, Enum):
    __str__ = str.__str__
    user = 'user'
    service_account = 'service_account'


class CredentialEnum(str, Enum):
    __str__ = str.__str__
    browser = 'browser'
    pat = 'pat'
    sat = 'sat'
    oauth = 'oauth'


class ClientEnum(str, Enum):
    __str__ = str.__str__
    spa = 'spa'
    cli = 'cli'
    sdk_ts = 'sdk-ts'
    sdk_py = 'sdk-py'
    mcp = 'mcp'
    none = 'none'


class ExportAuditEventsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    from_: AwareDatetime = Field(
        ..., alias='from', description='Export events at or after this time (RFC 3339).'
    )
    to: AwareDatetime = Field(
        ...,
        description='Export events before this time (RFC 3339); exclusive. At most 92 days after `from`.',
    )
    format: AuditExportFormat = Field(
        ..., description='File format. CSV has one labelled column per field, such as `IP`.'
    )
    order_by: AuditExportOrder | None = Field(
        None,
        alias='orderBy',
        description='Order of the rows: `occurredAt asc` (default) or `occurredAt desc`.',
    )
    actor_id: list[str] | None = Field(
        None,
        alias='actorId',
        description='Only events by any of these actor ids. Repeat the parameter for several values.',
    )
    action: list[str] | None = Field(
        None,
        description='Only events with any of these exact actions, e.g. `scopes.deploy`. Repeat the parameter for several values.',
    )
    resource: str | None = Field(None, description='Only events on exactly this resource id.')
    actor_type: list[ActorTypeEnum] | None = Field(
        None,
        alias='actorType',
        description='Only events by an actor of any of these types. Repeat the parameter for several values.',
    )
    credential: list[CredentialEnum] | None = Field(
        None,
        description='Only events authenticated with any of these credentials. Repeat the parameter for several values.',
    )
    client: list[ClientEnum] | None = Field(
        None,
        description='Only events from any of these client kinds; `none` matches events that named no client. Repeat the parameter for several values.',
    )
    outcome: list[AuditOutcome] | None = Field(
        None,
        description='Only events with any of these outcomes: `success` or `failure`. Repeat the parameter for several values.',
    )


class ExportManagedTableDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope_id: int | None = Field(
        None,
        alias='scopeId',
        description='Numeric ID of the published scope whose tool settings apply.',
        ge=1,
        le=2147483647,
    )
    table_id: UUID = Field(
        ..., alias='tableId', description='The table ID returned by create or list.'
    )


class FailedFinalizeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    index: int = Field(
        ..., description='Index of the failing entry in the request `uploads` array.', examples=[2]
    )
    upload_id: str = Field(
        ...,
        alias='uploadId',
        description='Upload id from the failing request entry.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    error: str = Field(
        ...,
        description='Reason this entry could not be finalized.',
        examples=['The upload has not been received.'],
    )


class FailedUploadFromUrlDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    index: int = Field(
        ..., description='Index of the failing entry in the request `urls` array.', examples=[1]
    )
    url: str = Field(
        ...,
        description='URL from the failing request entry.',
        examples=['https://internal.example.com/secret'],
    )
    error: str = Field(
        ...,
        description='Human-readable failure reason (blocked URL, fetch error, oversize, bad MIME, etc).',
        examples=['HTTP 404: Not Found'],
    )


class FailedUploadUrlDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    index: int = Field(
        ..., description='Index of the failing entry in the request `files` array.', examples=[2]
    )
    file_name: str = Field(
        ...,
        alias='fileName',
        description='File name from the failing request entry.',
        examples=['malware.exe'],
    )
    error: str = Field(
        ...,
        description='Human-readable validation failure reason.',
        examples=['File type "application/x-msdownload" is not allowed. Allowed types: PDF, images, text, and common document formats.'],
    )


class FileUploadResourceStatus(str, Enum):
    __str__ = str.__str__
    processing = 'processing'
    ready = 'ready'
    failed = 'failed'


class ForkConversationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message_id: str = Field(
        ...,
        alias='messageId',
        description='Fork point. Assistant messages are included. User messages become an unsent draft unless includeReply is true.',
    )
    include_reply: bool | None = Field(
        None,
        alias='includeReply',
        description='Include the complete reply following the selected user message. Defaults to false.',
    )


class ForkConversationResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    thread_id: str = Field(
        ...,
        alias='threadId',
        description='ID of the new private conversation, which the caller can continue.',
    )
    draft_text: str | None = Field(
        None,
        alias='draftText',
        description='Selected user message to edit and send. It is excluded from the new conversation history.',
    )
    scope_ids: list[int] | None = Field(
        None,
        alias='scopeIds',
        description="IDs of the source conversation's most recent scopes that the caller can use, empty when that turn used none or the caller can use none of them. Absent when those scopes were not recorded or could not be read.",
        examples=[[42, 57]],
    )


class ForwardingConfirmationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    code: str | None = Field(..., description='Null when the code could not be read from the email.')
    received_at: AwareDatetime = Field(..., alias='receivedAt')


class GenerateDescriptionRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    variation_id: str | None = Field(
        None,
        alias='variationId',
        description="Variation UUID. When omitted, the scope's active variation is used.",
        examples=['00000000-0000-4000-a000-000000000100'],
    )
    force: bool | None = Field(
        None,
        description='When `true`, regenerate the description even if a cached one exists. Defaults to `false`.',
        examples=[False],
    )


class GeneratedDescriptionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    generated_description: str = Field(
        ...,
        alias='generatedDescription',
        description='The generated description text.',
        examples=['A research assistant that searches the web for recent news and produces concise written summaries.'],
    )
    variation_id: str = Field(
        ...,
        alias='variationId',
        description='The variation UUID that was described — either the supplied `variationId` or the resolved active variation.',
        examples=['00000000-0000-4000-a000-000000000100'],
    )
    cached: bool = Field(
        ...,
        description='`true` when a previously generated description was returned without invoking the LLM; `false` when this call generated a fresh description.',
        examples=[False],
    )


class GenericEntityTypeFacetCountDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_type: str
    entity_type: str
    count: int


class GroupPermissionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    use: bool = Field(
        ...,
        description='Whether members of this group may use (run / invoke) the scope.',
        examples=[True],
    )
    manage: bool = Field(
        ...,
        description='Whether members of this group may manage (edit / deploy / delete) the scope.',
        examples=[False],
    )


class HostedActionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    result: str | float | bool | list[Any] | dict[str, Any] | None = Field(
        ..., description="What the platform operation returned; its shape is the operation's."
    )


class HttpIngestedDataRequestType(str, Enum):
    __str__ = str.__str__
    http = 'http'


class ImagePreviewResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: str = Field(..., description='A short-lived URL of the image.')
    expires_at: str = Field(
        ..., alias='expiresAt', description='When the URL stops working, as an ISO 8601 timestamp.'
    )


class InboundEmailStatus(str, Enum):
    __str__ = str.__str__
    received = 'received'
    rejected = 'rejected'
    run_started = 'run_started'
    failed = 'failed'


class InboundEmailsSummaryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    rejected_last24h: int = Field(
        ...,
        alias='rejectedLast24h',
        description='Emails rejected in the last 24 hours, forwarding confirmations excluded.',
    )
    latest_forwarding_confirmation: ForwardingConfirmationDto | None = Field(
        ..., alias='latestForwardingConfirmation'
    )


class IngestedDataResponseFormat(str, Enum):
    __str__ = str.__str__
    csv = 'csv'
    json = 'json'
    xml = 'xml'
    text = 'text'


class InstructionRuleDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    text: str = Field(
        ...,
        description='Instruction text for the matching viewers.',
        examples=['Summarize business impact.'],
    )
    include: list[str] = Field(
        ...,
        description='Match any group ID or verified email. An empty list means all scope viewers.',
        examples=[['group:de366028-13d2-4cb7-83e2-404a0b1b6b33', 'email:alex@example.com']],
    )
    exclude: list[str] = Field(
        ...,
        description='Skip anyone matching these groups or emails, even if included. Requires a nonempty include list.',
        examples=[['email:lee@example.com']],
    )


class InvokeConnectionActionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    input: dict[str, Any]


class LevelCountsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    sensitive: int
    flagged: int


class ListAutomationRunsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    runs: list[AutomationRunListItemDto] = Field(
        ..., description='Page of run summaries, most recent first.'
    )
    next_page_token: str | None = Field(
        None,
        alias='nextPageToken',
        description='Opaque token for the next page; null when this was the last page. Pass as `pageToken` on the next request.',
    )
    counts: dict[str, int] = Field(
        ...,
        description='Per-status counts (all_executions / running / awaiting_human / error / completed).',
        examples=[{'all_executions': 100, 'running': 1, 'awaiting_human': 0, 'error': 2, 'completed': 97}],
    )


class ListContextItemValuesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    values: list[Any] = Field(
        ...,
        description='Page of elements from the array field at `contentKeyPath`, in array order. Each entry is `{ "index": <0-based position in the array>, "value": <the element, as JSON of any type> }`.',
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page, or `null` if no more pages. Pass back as `pageToken`.',
    )


class ListConversationsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    conversations: list[ConversationListItemDto] = Field(
        ..., description='Page of conversation summaries, newest-updated first.'
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page. `null` when there are no further pages.',
        examples=['eyJwYWdlIjoxLCJwYWdlU2l6ZSI6MTB9'],
    )
    total_count: int = Field(
        ...,
        alias='totalCount',
        description='Total threads visible in the scanned window after filters. Not a global count.',
        examples=[47],
    )
    page: int | None = Field(
        None,
        description='Legacy echo of the requested 0-indexed page. Retained for SPA backwards-compatibility; new callers should rely on `pageToken` / `nextPageToken`.',
        examples=[0],
    )
    page_size: int | None = Field(
        None,
        alias='pageSize',
        description='Legacy echo of the requested `pageSize`. Retained for SPA backwards-compatibility.',
        examples=[10],
    )


class ListDashboardAlertsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    available: bool = Field(..., description='False when the organization cannot run alerts.')
    alerts: list[DashboardAlertResponseDto]


class ListDashboardDraftSnapshotsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    snapshots: list[DashboardDraftSnapshotDto] = Field(
        ..., description='Up to 100 most recent draft snapshots; editors only.'
    )


class ListOrgLearningsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    items: list[dict[str, Any]]
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` on the last page.',
    )


class Rollup(str, Enum):
    __str__ = str.__str__
    hour = 'hour'
    day = 'day'


class GroupBy(str, Enum):
    __str__ = str.__str__
    all = 'all'
    skill = 'skill'
    agent = 'agent'
    interface = 'interface'
    model = 'model'
    attribution = 'attribution'
    activity = 'activity'
    composition_mode = 'composition_mode'
    tool_family = 'tool_family'
    tool_name = 'tool_name'
    tool_source = 'tool_source'


class LlmProviderCatalogItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID
    alias: str
    provider_type: str = Field(..., alias='providerType')
    health_state: str = Field(..., alias='healthState')


class LlmProviderCatalogResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    providers: list[LlmProviderCatalogItemDto]
    next_page_token: str | None = Field(..., alias='nextPageToken')


class LookupContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_type: str = Field(
        ...,
        alias='contextType',
        description='Context type of the row to fetch (e.g. `slack_channel_metadata`).',
        examples=['slack_channel_metadata'],
    )
    data_path: list[str] = Field(
        ...,
        alias='dataPath',
        description="Hierarchical data path identifying the row. Full equality match against the row's `data_path` column.",
        examples=[['00000000-0000-4000-a000-000000000111', 'T0123456']],
    )
    content_projection: ContentProjectionDto | None = Field(
        None,
        alias='contentProjection',
        description='Optional JSONB projection applied at SQL time to shrink the payload. When omitted the full `content` column is returned.',
    )


class LookupContextItemRowDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='Stable UUID of the context item.')
    context_type: str = Field(
        ..., alias='contextType', description='Context type (same as the request).'
    )
    data_path: list[str] = Field(
        ...,
        alias='dataPath',
        description='Hierarchical data path of the row (same as the request).',
    )
    ancestry: list[ContextItemAncestorDto] | None = Field(
        None,
        description='Ordered ancestors. Omitted on older responses that do not yet include the field. Null means stored ancestry is unknown. An empty array is stored empty ancestry.',
    )
    content: dict[str, Any] = Field(
        ...,
        description='Item content. When the request supplied a `contentProjection` the JSONB is shaped accordingly; otherwise the full content blob is returned.',
    )
    connection_id: str | None = Field(
        ...,
        alias='connectionId',
        description='Origin connection id if the row was emitted by an integration, otherwise null.',
    )


class ManagedTableColumnDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Stable ID of the column.')
    name: str = Field(..., description='Current column name.')
    type: str = Field(..., description='SQL column type.')
    nullable: bool = Field(..., description='Whether the column accepts NULL.')
    default_expression: str | None = Field(
        None, alias='defaultExpression', description='SQL default expression, if specified.'
    )
    primary_key: bool | None = Field(
        None, alias='primaryKey', description='Whether the column is a primary key.'
    )
    unique: bool | None = Field(None, description='Whether the column has a uniqueness constraint.')


class ManagedTableDownloadResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: AnyUrl | None = Field(None, description='Short-lived URL to download a file-backed CSV.')
    csv: str | None = Field(
        None, description='Complete CSV when the pinned revision is stored inline.'
    )
    revision: int = Field(..., description='The pinned table revision in the CSV.', ge=1)
    expires_at: AwareDatetime = Field(
        ..., alias='expiresAt', description='When the download authorization expires.'
    )


class ManagedTableDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID = Field(..., description='Stable table ID.')
    name: str = Field(..., description='Table display name.')
    sql_name: str = Field(
        ...,
        alias='sqlName',
        description='SQL identifier to use for this table in queries and edits.',
    )
    revision: int = Field(..., description='The current committed revision.', ge=1)
    columns: list[ManagedTableColumnDto] = Field(
        ..., description='Ordered columns in the committed schema.'
    )
    row_count: int = Field(..., alias='rowCount', description='Number of rows in the table.', ge=0)
    context_item_uid: str = Field(
        ..., alias='contextItemUid', description='UID of the associated Context item.'
    )
    can_manage: bool = Field(
        ..., alias='canManage', description='Whether the caller can manage this table.'
    )


class ManagedTableExportResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    handle: str = Field(
        ..., description='Opaque handle redeemable at the authenticated table download endpoint.'
    )
    revision: int = Field(..., description='The pinned table revision in the CSV.', ge=1)
    id: UUID = Field(..., description='Table ID to send with the handle.')
    expires_at: AwareDatetime = Field(
        ..., alias='expiresAt', description='When the export handle expires.'
    )


class ManagedTableJoinDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    table_id: UUID = Field(
        ..., alias='tableId', description='ID of another readable managed table.'
    )
    alias: str | None = Field(
        None,
        description='SQL name for this input. Defaults to the table SQL name.',
        max_length=128,
        pattern='^[A-Za-z_][A-Za-z0-9_]*$',
    )


class ManagedTableQueryColumnDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(..., description='Column name or SELECT alias.')
    type: str = Field(..., description='SQL type of the result column.')


class ManagedTableQueryInputRevisionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    table_id: UUID = Field(..., alias='tableId', description='ID of the queried table.')
    sql_name: str = Field(
        ..., alias='sqlName', description='SQL name or alias used to bind this table.'
    )
    revision: int = Field(..., description='Revision of this query input.', ge=1)


class ManagedTableQueryResultSetDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    columns: list[ManagedTableQueryColumnDto] = Field(..., description='Columns in result order.')
    rows: list[list[float | str | bool | None]] = Field(
        ...,
        description='Bounded SQL results. Each row is an array corresponding to columns in result order.',
    )
    truncated: bool = Field(..., description='Whether the result exceeded its row or byte limit.')


class McpAuthType(str, Enum):
    __str__ = str.__str__
    none = 'none'
    bearer = 'bearer'
    headers = 'headers'


class AuthType(str, Enum):
    __str__ = str.__str__
    none = 'none'
    bearer = 'bearer'
    headers = 'headers'


class McpCoreToolsConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    chat: bool = Field(..., description='Whether Get Answer is on.', examples=[False])
    get_context: bool = Field(
        ..., alias='getContext', description='Whether Get Context is on.', examples=[True]
    )
    teach_modus: bool = Field(
        ..., alias='teachModus', description='Whether Teach Modus is on.', examples=[False]
    )


class McpExposureCatalogChildDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    key: str = Field(
        ...,
        description='Exposure key for this tool.',
        examples=['toolset_action:web_search::tavily_search'],
    )
    action_key: str | None = Field(
        None,
        alias='actionKey',
        description='Action or tool name this key selects.',
        examples=['tavily_search'],
    )
    label: str = Field(..., description='Name shown for this tool.', examples=['Web Search'])


class McpExposureCatalogRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    toolset: dict[str, Any] | None = Field(
        None,
        description='Toolset to preview. Omit to keep the current draft. An object replaces it for this call only.',
    )
    connection_set: list[dict[str, Any]] | None = Field(
        None,
        alias='connectionSet',
        description='Connections to preview. Omit to keep the current draft. A list replaces it for this call only.',
    )
    mcp_tool_exposure: dict[str, Any] | None = Field(
        None,
        alias='mcpToolExposure',
        description='Tool exposure to resolve. Omit to keep the current draft. An object replaces it for this call only.',
    )


class McpExposureFamily(str, Enum):
    __str__ = str.__str__
    integration_actions = 'integration_actions'
    custom_mcp = 'custom_mcp'
    mcp_server = 'mcp_server'
    tool = 'tool'
    personal = 'personal'


class McpServerAuthMethod(str, Enum):
    __str__ = str.__str__
    token = 'token'
    headers = 'headers'
    oauth = 'oauth'


class McpServerAuthorizeResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    authorize_url: str = Field(..., alias='authorizeUrl')


class McpServerConnectedResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connected: bool


class McpServerCredentialAuthMethod(str, Enum):
    __str__ = str.__str__
    token = 'token'
    headers = 'headers'


class McpServerCredentialDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    token: str | None = Field(None, description='The bearer token, for the token method.')
    headers: dict[str, str] | None = Field(
        None, description='The request headers, for the headers method.'
    )


class McpServerIdentity(str, Enum):
    __str__ = str.__str__
    workspace = 'workspace'
    personal = 'personal'


class McpServerOAuthCompletionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    ok: bool
    reason: str | None = None


class McpServerProbeResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    reachable: bool
    auth_required: bool = Field(..., alias='authRequired')
    oauth_supported: bool = Field(..., alias='oauthSupported')
    dynamic_registration: bool = Field(..., alias='dynamicRegistration')
    error: str | None = None


class McpServerSummaryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID
    name: str
    mcp_url: str
    auth_method: McpServerAuthMethod
    identity: McpServerIdentity
    tools: dict[str, Any]
    viewer_connected: bool = Field(..., alias='viewerConnected')
    created_at: str
    group_ids: list[str] = Field(..., alias='groupIds')


class McpServerToolCountResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tool_count: int = Field(..., alias='toolCount')


class McpServerToolsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tools: dict[str, Any]


class McpServersResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    servers: list[McpServerSummaryDto]


class McpToolDefinitionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ..., description='Tool name as advertised by the MCP server.', examples=['sql_runner']
    )
    description: str | None = Field(
        None,
        description='Short human-friendly description of the tool.',
        examples=['Run a read-only SQL query against the dataset.'],
    )
    input_schema: dict[str, Any] | None = Field(
        None,
        alias='inputSchema',
        description='JSON Schema descriptor for the tool input arguments, when the MCP server advertises one.',
    )


class McpToolExposureMode(str, Enum):
    __str__ = str.__str__
    subset = 'subset'
    discovery = 'discovery'


class McpToolExposureVersion(IntEnum):
    integer_1 = 1


class McpToolInfoDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ..., description='Tool name as advertised by the MCP server.', examples=['sql_runner']
    )
    description: str | None = Field(
        None,
        description='Short human-friendly description of the tool.',
        examples=['Run a read-only SQL query against the dataset.'],
    )


class MemberGroupSource(str, Enum):
    __str__ = str.__str__
    native = 'native'
    directory = 'directory'


class MemoryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Opaque memory id.', examples=['mem_01HRQX...ABC'])
    memory: str = Field(
        ...,
        description='The memory text.',
        examples=['User prefers concise summaries with bullet points.'],
    )
    hash: str | None = Field(None, description='Content hash, useful for de-duplication.')
    metadata: dict[str, Any] | None = Field(
        None,
        description='Opaque metadata bag — caller-supplied tags stored with the memory.',
        examples=[{'source': 'agent_run_42', 'topic': 'preferences'}],
    )
    created_at: str | None = Field(
        None,
        alias='createdAt',
        description='ISO-8601 creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str | None = Field(
        None,
        alias='updatedAt',
        description='ISO-8601 last-update timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )


class MentionPositionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    offset: int


class MessageDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    mention_positions: list[MentionPositionDto] | None = Field(None, alias='mentionPositions')
    request_id: UUID = Field(..., alias='requestId')
    body: str
    mentions: list[str]


class ModelAvailabilityDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    disabled_model_ids: list[str] = Field(
        ...,
        alias='disabledModelIds',
        description='Canonical model IDs hidden from new model selections in this organization.',
        examples=[['gpt-5-mini']],
    )


class ModelRoutingDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    account_order: list[UUID] = Field(
        ...,
        alias='accountOrder',
        description="The ids of the organization's LLM provider accounts in the order they are tried, for every model. A save must list every registered account exactly once.",
        examples=[['5f2c1b3a-0000-4000-a000-000000000001']],
    )
    fall_back_to_modus: bool = Field(
        ...,
        alias='fallBackToModus',
        description="Whether a request that no listed account can run is served by Modus's own accounts. When false, a model none of the accounts can run is not available.",
        examples=[True],
    )


class ModusContextRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(
        ...,
        description='User message or intent used to compose relevant context.',
        examples=['What tables describe customer churn?'],
        min_length=1,
    )
    limit: int | None = Field(
        None,
        description='Maximum context items to return. Omit to return all selected items.',
        examples=[25],
        ge=1,
        le=200,
    )


class ModusContextResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context: str = Field(..., description='Composed context for the intent, as Markdown.')
    context_items: list[dict[str, Any]] = Field(
        ...,
        alias='contextItems',
        deprecated=True,
        description='Deprecated. Always an empty array. Use `context` for the composed Markdown.',
        examples=[[]],
    )
    original_count: int = Field(
        ...,
        alias='originalCount',
        description='Total context items in the configured scope (before composition strategies).',
    )
    selected_count: int = Field(
        ..., alias='selectedCount', description='Context items the composer kept for this intent.'
    )
    context_item_uids: list[str] = Field(
        ...,
        alias='contextItemUids',
        description='UIDs of the context items the composer kept, in selection order. Same length as `selectedCount`.',
    )
    session_id: str = Field(
        ..., alias='sessionId', description='Session id used for this composition.'
    )


class MoveContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    destination_folder_uid: str | None = Field(
        None,
        alias='destinationFolderUid',
        description='Stored context-item uid of an existing Files folder, or null to move to the Files root. Send this or destinationFolderPath, not both.',
        examples=[None],
    )
    destination_folder_path: str | None = Field(
        None,
        alias='destinationFolderPath',
        description='Root-relative destination folder path (for example `reports/2026`). Folders missing on the path are created; existing ones are reused. Send this or destinationFolderUid, not both.',
        examples=['reports/2026'],
    )


class MoveContextItemResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    moved_items: int = Field(
        ...,
        alias='movedItems',
        description='Number of context items whose parent changed. Zero is a successful same-parent no-op.',
        examples=[3],
        ge=0,
    )


class MoveCustomItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    source_id: str = Field(..., alias='sourceId', description='Destination source ID.')
    collection_id: str | None = Field(
        None,
        alias='collectionId',
        description='Destination collection ID, required below source level.',
    )
    external_id: str | None = Field(
        None,
        alias='externalId',
        description='Destination external ID, required for entities and fields.',
    )
    field_name: str | None = Field(
        None, alias='fieldName', description='Destination field name, required for fields.'
    )


class MovedCustomItemsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid_map: dict[str, str] = Field(
        ..., alias='uidMap', description='Destination UID for each original UID.'
    )


class MutateMembersDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    clerk_user_ids: list[str] = Field(..., alias='clerkUserIds', min_length=1)


class MyMemberGroupIdsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    group_ids: list[str] = Field(
        ...,
        description='Every group uid the calling user belongs to, including the synthetic "__everyone__" pseudo-group. Covers directory-sourced groups, whose membership the list endpoint deliberately does not expose.',
    )


class NewActivityLearningsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    count: int
    needs_review: int = Field(..., alias='needsReview')


class NewActivityTypeCountDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    label: str
    count: int
    context_types: list[str] = Field(..., alias='contextTypes')


class NewActivityUploadsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    count: int


class NewThreadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    mention_positions: list[MentionPositionDto] | None = Field(None, alias='mentionPositions')
    request_id: UUID = Field(..., alias='requestId')
    body: str
    mentions: list[str]
    anchor: AnchorDto | None = None
    assignee: str | None = None


class OrgLearningType(str, Enum):
    __str__ = str.__str__
    glossary = 'glossary'
    fact = 'fact'
    preference = 'preference'
    learning = 'learning'


class OrgLearningUidResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='The uid of the organization learning.')


class OrgMemberDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    user_id: str
    first_name: str
    last_name: str
    email: str
    image_url: str | None
    role: str


class OrganizationProfileDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    description: str | None = Field(
        ...,
        description='Short free-text description of what this company or team is.',
        max_length=300,
    )


class InfoTypes(str, Enum):
    __str__ = str.__str__
    all = 'all'


class InfoTypes1Item(RootModel[str]):
    root: str = Field(..., pattern='^[A-Z][A-Z0-9_/&]+$')


class InfoTypes1(RootModel[list[InfoTypes1Item]]):
    root: list[InfoTypes1Item] = Field(..., max_length=1000, min_length=1)


class MinLikelihood(str, Enum):
    __str__ = str.__str__
    possible = 'POSSIBLE'
    likely = 'LIKELY'
    very_likely = 'VERY_LIKELY'


class SampleStrategy(str, Enum):
    __str__ = str.__str__
    stratified = 'stratified'
    head_tail = 'head_tail'
    head = 'head'


class DataClassification(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    enabled: bool | None = None
    info_types: InfoTypes | InfoTypes1 | None = Field(None, alias='infoTypes')
    min_likelihood: MinLikelihood | None = Field(None, alias='minLikelihood')
    max_bytes: int | None = Field(None, alias='maxBytes', ge=256, le=400000)
    sample_strategy: SampleStrategy | None = Field(None, alias='sampleStrategy')
    overlap_chars: int | None = Field(None, alias='overlapChars', ge=0, le=5000)
    window_chars: int | None = Field(None, alias='windowChars', ge=128, le=50000)
    windows_per_value: int | None = Field(None, alias='windowsPerValue', ge=1, le=20)
    max_sources_per_item: int | None = Field(None, alias='maxSourcesPerItem', ge=1, le=1000)
    max_values: int | None = Field(None, alias='maxValues', ge=1, le=100)
    max_rows: int | None = Field(None, alias='maxRows', ge=1, le=1000)
    max_depth: int | None = Field(None, alias='maxDepth', ge=1, le=30)
    max_findings: int | None = Field(None, alias='maxFindings', ge=1, le=3000)
    timeout_ms: int | None = Field(None, alias='timeoutMs', ge=100, le=30000)
    retries: int | None = Field(None, ge=0, le=3)
    concurrency: int | None = Field(None, ge=1, le=100)
    requests_per_minute: int | None = Field(None, alias='requestsPerMinute', ge=1, le=10000)
    daily_bytes: int | None = Field(None, alias='dailyBytes', ge=0, le=9007199254740991)
    monthly_bytes: int | None = Field(None, alias='monthlyBytes', ge=0, le=9007199254740991)
    connection_daily_bytes: int | None = Field(
        None, alias='connectionDailyBytes', ge=0, le=9007199254740991
    )
    retry_after_ms: int | None = Field(None, alias='retryAfterMs', ge=60000, le=9007199254740991)
    retry_max_age_ms: int | None = Field(None, alias='retryMaxAgeMs', ge=60000, le=7776000000)
    retry_max_attempts: int | None = Field(None, alias='retryMaxAttempts', ge=1, le=100)
    retry_max_delay_ms: int | None = Field(None, alias='retryMaxDelayMs', ge=60000, le=86400000)
    retry_jitter_ms: int | None = Field(None, alias='retryJitterMs', ge=0, le=300000)
    source_read_chars: int | None = Field(None, alias='sourceReadChars', ge=1024, le=1000000)
    source_read_pages: int | None = Field(None, alias='sourceReadPages', ge=1, le=100)
    maintenance_interval_ms: int | None = Field(
        None, alias='maintenanceIntervalMs', ge=60000, le=9007199254740991
    )
    maintenance_batch_size: int | None = Field(None, alias='maintenanceBatchSize', ge=1, le=100)
    rescan_after_ms: int | None = Field(None, alias='rescanAfterMs', ge=60000, le=9007199254740991)
    sample_seed: str | None = Field(None, alias='sampleSeed', max_length=100)


class IntegrationToolExclusion(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    platform: str = Field(..., max_length=200, min_length=1)
    operation: str = Field(..., max_length=200, min_length=1)
    mode: Mode


class InternalDomain(RootModel[str]):
    root: str = Field(
        ...,
        max_length=253,
        pattern='^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\\.)+[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$',
    )


class OrganizationSettingsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tenant_guidance_enabled: bool
    data_classification: DataClassification
    integration_tool_exclusions: list[IntegrationToolExclusion] = Field(..., max_length=100000)
    internal_domains: list[InternalDomain]
    memory_enabled: bool
    context_suggestions_enabled: bool
    directory_sync_map_step_dismissed: bool


class PausedConnectionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: UUID = Field(..., alias='connectionId')
    lifecycle_state: ConnectionLifecycleState = Field(
        ..., alias='lifecycleState', description='The lifecycle state that paused it.'
    )


class PausedConnectionsPageDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    paused: list[PausedConnectionDto]
    next_page_token: str | None = Field(..., alias='nextPageToken')


class PendingOwnershipTransferDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    pending_owner_user_id: str = Field(
        ...,
        alias='pendingOwnerUserId',
        description='Clerk user id of the org member who will become owner once they accept.',
        examples=['user_2abc123def456'],
    )
    pending_owner_email: str | None = Field(
        None,
        alias='pendingOwnerEmail',
        description='Email of the pending recipient, resolved from org membership at request time.',
        examples=['newowner@example.com'],
    )
    requested_by_user_id: str = Field(
        ...,
        alias='requestedByUserId',
        description='Clerk user id of the member who requested the transfer (the current owner).',
        examples=['user_2xyz789ghi012'],
    )
    requested_at: str = Field(
        ...,
        alias='requestedAt',
        description='When the transfer was requested.',
        examples=['2026-06-05T12:00:00.000Z'],
    )


class PlaceArtifactDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    folder_id: str | None = Field(None, alias='folderId')


class PlatformToolActionsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    actions: list[dict[str, Any]] = Field(..., description="The platform's model-selectable tools.")


class PrepareApprovalDeliveryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    approver_email: str = Field(..., alias='approverEmail')


class PreviousEmailAddressDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    address: str = Field(
        ...,
        description='The address that was replaced by the last rotation.',
        examples=['invoice-intake.x3k9m2p7q4rt@in.notifications.getmodus.com'],
    )
    grace_until: AwareDatetime = Field(
        ...,
        alias='graceUntil',
        description='Mail to the previous address is dropped from this time on.',
    )


class ProbeConnectionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    outcome: ConnectionProbeOutcome
    skipped_as_fresh: bool | None = Field(None, alias='skippedAsFresh')


class ProbeMcpServerDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    mcp_url: str


class ExternalIdsToKeepItem(RootModel[str]):
    root: str = Field(..., max_length=500)


class PruneCustomCollectionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    external_ids_to_keep: list[ExternalIdsToKeepItem] = Field(
        ...,
        alias='externalIdsToKeep',
        description='Keep these external IDs and their fields and samples. The complete JSON request must fit in 58 MiB.',
        max_length=10000,
        min_length=1,
    )
    validate_only: bool | None = Field(
        None,
        alias='validateOnly',
        description='Preview matching items without deleting them. Defaults to false.',
    )
    cursor: str | None = Field(
        None, description='Pass nextCursor from the previous page to continue pruning.'
    )


class PublishArtifactDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expected_revision: str = Field(..., alias='expectedRevision')
    expected_title: str = Field(..., alias='expectedTitle')


class PublishDashboardDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expected_revision: int = Field(
        ...,
        alias='expectedRevision',
        description='Draft revision to publish; a stale value is rejected with 409.',
        ge=1,
    )


class PublishedArtifactDownloadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str
    file_name: str = Field(..., alias='fileName')
    mime_type: str = Field(..., alias='mimeType')
    content_base64: str = Field(
        ..., alias='contentBase64', description='File bytes encoded as base64'
    )
    size_bytes: int = Field(..., alias='sizeBytes')


class PublishedArtifactListItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str
    file_name: str = Field(..., alias='fileName')
    mime_type: str = Field(..., alias='mimeType')
    size_bytes: int = Field(..., alias='sizeBytes')
    url: str
    updated_at: str = Field(..., alias='updatedAt')


class PublishedArtifactListResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    next_page_token: str | None = Field(..., alias='nextPageToken')
    items: list[PublishedArtifactListItemDto]


class QueryContextItemsRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    sql: str = Field(
        ...,
        description='One read-only SQL statement (SELECT, WITH, UNION or VALUES) over the `context_items` table, whose columns are `uid`, `context_type`, `content`, `description`, `user_feedback`, `topics`, `connection_id`, `data_path`, `created_at` and `updated_at`. Only the items you can read are visible to it.',
        examples=['SELECT context_type, count(*) AS items FROM context_items GROUP BY context_type ORDER BY items DESC'],
        max_length=20000,
        min_length=1,
    )
    max_rows: int | None = Field(
        None,
        alias='maxRows',
        description='The most rows to return, 1,000 when omitted. A query with more returns this many and sets `truncated`.',
        ge=1,
        le=1000,
    )


class QueryContextItemsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    rows: list[dict[str, Any]] = Field(
        ...,
        description='Result rows, one object per row keyed by column name.',
        examples=[[{'context_type': 'table_metadata', 'items': '412'}]],
    )
    row_count: int = Field(
        ..., alias='rowCount', description='Number of rows returned.', examples=[1]
    )
    truncated: bool = Field(
        ...,
        description='True when rows were left out: the query had more than `maxRows`, or the rows passed 6 MB of JSON.',
        examples=[False],
    )


class RawObjectResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    content: str = Field(..., description='UTF-8 decoded content of the S3 object.')
    content_type: str | None = Field(
        None,
        alias='contentType',
        description='Best-effort MIME hint. Defaults to `text/markdown` for legacy parity.',
        examples=['text/markdown'],
    )
    metadata: dict[str, str] | None = Field(
        None, description='Object metadata, when set on the S3 object.'
    )


class ReadManagedTableDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope_id: int | None = Field(
        None,
        alias='scopeId',
        description='Numeric ID of the published scope whose tool settings apply.',
        ge=1,
        le=2147483647,
    )
    sql: str = Field(
        ...,
        description='One read-only SELECT statement. Use the table SQL names in the query.',
        examples=['SELECT * FROM renewal_tracker LIMIT 25'],
        max_length=32768,
        min_length=1,
    )
    join_tables: list[ManagedTableJoinDto] | None = Field(
        None,
        alias='joinTables',
        description='Additional managed tables available to this SELECT statement.',
        max_length=7,
    )


class ReasoningEffort(str, Enum):
    __str__ = str.__str__
    none = 'none'
    minimal = 'minimal'
    low = 'low'
    medium = 'medium'
    high = 'high'
    xhigh = 'xhigh'
    max = 'max'


class RemovedAuthResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    connection_id: UUID = Field(..., alias='connectionId')
    auth_id: UUID = Field(..., alias='authId')
    connection_deleted: bool = Field(
        ...,
        alias='connectionDeleted',
        description="The removed auth was the connection's required one, so the connection was deleted.",
    )


class RenameConnectionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(..., min_length=1)


class RenameConnectionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: UUID = Field(..., alias='connectionId')
    name: str


class RenameConversationRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str = Field(
        ...,
        description='New display title for the conversation.',
        examples=['Q3 Revenue Analysis'],
        max_length=200,
        min_length=1,
    )


class RenameConversationResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str | None = Field(
        ...,
        description='The saved title, or null when the update mask excludes title.',
        examples=['Q3 Revenue Analysis'],
    )


class RenameDocumentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str
    expected_title: str = Field(..., alias='expectedTitle')


class ReportedIssueStreaksResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    agent_ids: list[int] = Field(
        ...,
        alias='agentIds',
        description='Ids of the workflows whose last 3 finished runs all completed with an issue reported by one of their steps.',
        examples=[[42]],
    )


class RequestRescanBodyDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_item_uid: str = Field(
        ...,
        alias='contextItemUid',
        description='Context item to re-mine together with everything under it.',
    )


class RescanFinishedDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    processed: int
    errored: int


class RescanOperationResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str


class State(str, Enum):
    __str__ = str.__str__
    running = 'running'
    queued = 'queued'


class RescanProgressDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    state: State
    processed: int
    errored: int


class RescanStatusResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    supported: bool = Field(..., description='Whether a rescan can start from the item.')
    rescan: RescanProgressDto | None = Field(
        ..., description='The queued or running rescan that covers the item.'
    )
    finished: RescanFinishedDto | None = Field(
        ..., description='The latest finished rescan covering the item.'
    )


class ResolveWorkspaceTreeDisplaysDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id_paths: list[str] = Field(..., alias='idPaths')


class ResourceLifecycleStatus(str, Enum):
    __str__ = str.__str__
    draft = 'draft'
    active = 'active'
    deleted = 'deleted'


class RetryDirectorySyncResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    started: bool


class DepthBelowRoot(IntEnum):
    integer_0 = 0
    integer_1 = 1


class RootObjectTypeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    object_type: str = Field(
        ...,
        alias='objectType',
        description='Kind of unit, such as repository or schema.',
        examples=['repository'],
    )
    arity: int = Field(
        ..., description='Number of path segments in a unit of this kind.', examples=[1]
    )


class RouteScopeRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The chat message to find a scope for.', max_length=32000)


class Outcome(str, Enum):
    __str__ = str.__str__
    routed = 'routed'
    choose = 'choose'
    clarify = 'clarify'
    none = 'none'


class RouteScopeResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    outcome: Outcome = Field(
        ...,
        description='`routed`: one scope fits (`scopeId`). `choose`: several fit about equally (`scopeIds`, best first). `clarify`: none fits (`scopeIds` holds the closest, best first). `none`: Modus could not pick; ask the user.',
    )
    scope_id: int | None = Field(
        None, alias='scopeId', description='The scope that fits, when `outcome` is `routed`.'
    )
    scope_ids: list[int] | None = Field(
        None,
        alias='scopeIds',
        description='The scopes to offer, when `outcome` is `choose` or `clarify`.',
    )


class SaveArtifactEditionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    thread_id: str = Field(..., alias='threadId')
    file_path: str = Field(..., alias='filePath')
    preview_sha256: str = Field(..., alias='previewSha256')
    publish_with_title: str | None = Field(None, alias='publishWithTitle')
    expected_revision: str = Field(..., alias='expectedRevision')


class SaveCacheSettingsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    category: str
    cache: dict[str, Any] | None = None


class SaveCacheSettingsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    cache: dict[str, Any]


class SaveConnectionGroupAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    group_access: dict[str, Any] = Field(..., alias='groupAccess')


class SaveConnectionGroupAccessResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: bool
    group_access: dict[str, Any] = Field(..., alias='groupAccess')


class SaveConnectionProfilesDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    profiles: list[dict[str, Any]]


class SaveConnectionProfilesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: bool
    profiles: list[dict[str, Any]]


class SaveConnectionSettingsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    settings: dict[str, Any]


class SaveConnectionSettingsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    settings: dict[str, Any]


class SaveGeneratedReportDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    thread_id: str = Field(..., alias='threadId')
    file_path: str = Field(..., alias='filePath')


class SaveMcpServerDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    token: str | None = Field(None, description='The bearer token, for the token method.')
    headers: dict[str, str] | None = Field(
        None, description='The request headers, for the headers method.'
    )
    name: str
    mcp_url: str
    auth_method: McpServerAuthMethod
    identity: McpServerIdentity
    client_id: str | None = None
    client_secret: str | None = None


class SaveMcpServerResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    id: UUID
    name: str
    mcp_url: str
    auth_method: McpServerAuthMethod
    identity: McpServerIdentity
    tools: dict[str, Any]
    viewer_connected: bool = Field(..., alias='viewerConnected')
    created_at: str
    group_ids: list[str] = Field(..., alias='groupIds')
    authorize_url: str | None = Field(
        None, alias='authorizeUrl', description='Where to sign in, for an OAuth server.'
    )


class SaveScopeTenantDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tenant_id: UUID | None = Field(
        None,
        alias='tenantId',
        description='Omit to create. Supply together with expectedRevision to edit or archive.',
    )
    expected_revision: int | None = Field(None, alias='expectedRevision')
    tenant_name: str = Field(..., alias='tenantName')
    values: dict[str, str] = Field(
        ...,
        description='Text by column key. Empty text clears a cell. Omitted cells are unchanged.',
    )
    archived: bool | None = None


class SaveWorkspaceAccessPreferencesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    setup_complete: bool | None = Field(
        None,
        alias='setupComplete',
        description='Whether the connection passed validation and has all required settings and workspace access. Omitted when adding a separate authentication.',
    )
    mining_ready: bool | None = Field(
        None,
        alias='miningReady',
        description='Whether the connection is configured for Context mining. Personal connections are never eligible. Check discovery results separately.',
    )
    remaining_steps: list[ConnectionSetupStepDto] | None = Field(
        None,
        alias='remainingSteps',
        description='Required steps in order. Saving credentials alone may leave workspace setup incomplete.',
    )
    success: bool
    workspace_access_preferences: dict[str, Any] = Field(..., alias='workspaceAccessPreferences')
    orchestrator_triggered: bool = Field(..., alias='orchestratorTriggered')


class SavedArtifactResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    scope_warning: str | None = Field(
        None,
        alias='scopeWarning',
        description='Set when the artifact was saved but could not be added to the selected scope.',
    )


class SavedReportLookupResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str | None = Field(
        ..., description='The id of the saved report, or null when none is saved or visible.'
    )


class ScopeAccessPermission(str, Enum):
    __str__ = str.__str__
    use = 'use'
    manage = 'manage'


class ScopeAccessRequestResolution(str, Enum):
    __str__ = str.__str__
    granted = 'granted'
    dismissed = 'dismissed'
    withdrawn = 'withdrawn'


class ScopeAccessRequestStatus(str, Enum):
    __str__ = str.__str__
    pending = 'pending'
    granted = 'granted'
    dismissed = 'dismissed'
    withdrawn = 'withdrawn'


class ScopeAccessRequestVisibility(str, Enum):
    __str__ = str.__str__
    private = 'private'
    shared = 'shared'
    custom = 'custom'


class ScopeContextItemMutationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_item_id: str = Field(
        ..., alias='contextItemId', description='UID of the created or updated context item.'
    )
    in_scope: bool = Field(
        ...,
        alias='inScope',
        description='Whether the item is selected for composed context in this scope. Informational only: the caller can fetch, edit or delete it immediately according to their permissions, including when false. Creation does not change scope selection.',
    )


class ManageDenial(str, Enum):
    __str__ = str.__str__
    not_owner = 'not_owner'
    needs_group_manage = 'needs_group_manage'


class ScopeGoalOptionsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    options: list[str] = Field(
        ..., description='Example goals based on connections the caller may use.'
    )


class ScopeInterfaceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ..., description='Interface id (UUID).', examples=['00000000-0000-4000-a000-000000000500']
    )
    scope_id: int = Field(..., alias='scopeId', description='Scope id.', examples=[42])
    type: ChatInterfaceType = Field(..., examples=['slack'])
    name: str = Field(..., description='Display name.', examples=['Slack'])
    config: ChatInterfaceConfigDto
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='Creation timestamp.',
        examples=['2026-09-30T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='Most recent update timestamp.',
        examples=['2026-09-30T10:00:00.000Z'],
    )


class ScopeMcpInterfaceType(str, Enum):
    __str__ = str.__str__
    mcp = 'mcp'


class ScopeTenantColumnDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    key: str = Field(
        ..., description='Stable mention key, e.g. internal_org_id. tenant_name is reserved.'
    )
    label: str
    position: int
    archived: bool | None = Field(
        None, description='Archive this column if no scope references it.'
    )


class ScopeTenantDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tenant_id: UUID = Field(..., alias='tenantId')
    tenant_name: str = Field(..., alias='tenantName')
    revision: int
    values: dict[str, str] = Field(..., description='Text values by active column key.')


class ScopeTenantOptionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tenant_id: UUID = Field(..., alias='tenantId')
    tenant_name: str = Field(..., alias='tenantName')


class ScopeTenantOptionsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    required: bool
    bound_tenant: ScopeTenantOptionDto | None = Field(None, alias='boundTenant')
    tenants: list[ScopeTenantOptionDto]
    columns: list[ScopeTenantColumnDto]
    next_page_token: str | None = Field(None, alias='nextPageToken')


class ScopeTenantPageDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tenants: list[ScopeTenantDto]
    columns: list[ScopeTenantColumnDto]
    next_page_token: str | None = Field(None, alias='nextPageToken')


class ScopeTenantWriteResultDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID = Field(..., description='Stable identifier of the saved tenant or column.')
    revision: int | None = Field(None, description='Current revision after a tenant row write.')


class ScopeUserContentKind(str, Enum):
    __str__ = str.__str__
    note = 'note'
    link = 'link'
    saved_query = 'saved_query'
    file_upload = 'file_upload'


class ScopeWriteApprovalActionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tool_name: str = Field(
        ...,
        alias='toolName',
        description='Exact tool name from the approval request.',
        examples=['PLACEHOLDER_TOOL_NAME'],
        min_length=1,
    )
    operation: str | None = Field(
        None,
        description='Exact operation when the tool dispatches multiple actions; omit when no operation applies.',
        min_length=1,
    )


class ScopeWriteApprovalsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    actions: list[ScopeWriteApprovalActionDto] = Field(
        ..., description='Tools you approved for this scope, including workflows you own.'
    )


class DataPathItem1(RootModel[str]):
    root: str = Field(..., max_length=500, min_length=1)


class DataPath(RootModel[list[DataPathItem1]]):
    root: list[DataPathItem1] = Field(..., max_length=32, min_length=2)


class LeafId(RootModel[str]):
    root: str = Field(..., max_length=500, min_length=1)


class SearchContextEntitiesRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    search: str | None = Field(
        None, description='Case-insensitive substring search over entity names and paths.'
    )
    page_size: int | None = Field(
        25,
        alias='pageSize',
        description='Max results per bucket (entities and standalone). Must be between 1 and 200.',
        ge=1,
        le=200,
    )
    context_selections: list[dict[str, Any]] | None = Field(
        None,
        alias='contextSelections',
        description='Optional scope context selections used to scope mention results to the active scope context.',
    )
    skill_ids: list[int] | None = Field(
        None,
        alias='skillIds',
        description='Optional Scope IDs limit results to their published context. An empty array matches nothing. Cannot be combined with `contextSelections`.',
    )
    parent_data_path: list[str] | None = Field(
        None,
        alias='parentDataPath',
        description='Returns only direct children of this canonical data path. The first segment is the connection id.',
        examples=[['connection-id', 'ANALYTICS', 'PUBLIC']],
    )
    mode: ContextEntitySearchMode | None = Field(
        ContextEntitySearchMode.mention,
        description='`mention` (default) is the chat @-mention query. `picker` drives a lazy asset tree: exact leaf-name matching, an AND-ed connection filter, keyset paging for browse and offset paging for search, and a `childCount` per row. Picker requests must pass `parentDataPath` or `connectionIds`.',
    )
    connection_ids: list[str] | None = Field(
        None,
        alias='connectionIds',
        description='Picker mode only: restrict results to these connection ids (AND-ed with every other predicate).',
    )
    max_depth: int | None = Field(
        None,
        alias='maxDepth',
        description='Picker mode only: the deepest `data_path` prefix to return. Depth 2 is a database, 3 a schema, 4 a table. Rows below the cap are never generated.',
        ge=1,
    )
    page_token: str | None = Field(
        None,
        alias='pageToken',
        description='Picker mode only: the `nextPageToken` from the previous page. Opaque.',
    )
    data_paths: list[DataPath] | None = Field(
        None,
        alias='dataPaths',
        description='Picker mode only: look up these canonical data paths (the first segment of each is the connection id). Returns one entity per path that exists and is visible to the caller, in no particular order; unknown paths are omitted. Duplicates collapse and there is no paging. Cannot be combined with `search`, `parentDataPath` or `pageToken`.',
        examples=[[['connection-id', 'ANALYTICS', 'PUBLIC', 'ORDERS']]],
        max_length=200,
        min_length=1,
    )
    leaf_ids: list[LeafId] | None = Field(
        None,
        alias='leafIds',
        description='Picker mode only, with `connectionIds` and `maxDepth`: returns every visible entity in those connections whose data path has exactly `maxDepth` segments and ends in one of these ids, such as channel ids beneath a workspace. An id under several parents returns each path; unknown ids are omitted. Duplicates collapse and there is no paging. Cannot be combined with `search`, `parentDataPath`, `pageToken` or `dataPaths`.',
        examples=[['C0123ABCD']],
        max_length=200,
        min_length=1,
    )


class SourceKind(str, Enum):
    __str__ = str.__str__
    uploads = 'uploads'
    learnings = 'learnings'


class SensitivityLevel(str, Enum):
    __str__ = str.__str__
    sensitive = 'sensitive'
    flagged = 'flagged'
    non_sensitive = 'non_sensitive'


class SearchConversationsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title_matches: list[ConversationSearchMatchDto] = Field(
        ..., alias='titleMatches', description='Fast title-only matches from conversation_titles.'
    )
    content_matches: list[ConversationSearchMatchDto] = Field(
        ...,
        alias='contentMatches',
        description='Deeper matches from recent checkpoint message bodies. Excludes threads already present in titleMatches.',
    )


class SearchMemoriesRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    query: str = Field(
        ...,
        description="Search query string (semantic search over the scope's memories).",
        examples=['user preferences for response style'],
    )
    user_id: str | None = Field(
        None,
        alias='userId',
        description='Narrow results to memories tagged with this end-user id.',
        examples=['user_clerk_X'],
    )
    limit: int | None = Field(
        None,
        description='Override the default page size for search results (legacy default is 10).',
        examples=[10],
        ge=1,
        le=1000,
    )


class SelectableCallTargetDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: int = Field(..., description='The id of the scope the source scope may call.')
    name: str


class ContextType(str, Enum):
    __str__ = str.__str__
    files = 'files'
    links = 'links'
    notes = 'notes'
    saved_queries = 'saved_queries'
    dashboards = 'dashboards'


class SelectedContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='Stable id of the pinned context item.')
    label: str = Field(..., description='Label shown for the pinned context item.')
    context_type: ContextType = Field(
        ..., alias='contextType', description='Kind of user content this item is.'
    )
    connection_id: str | None = Field(
        None, alias='connectionId', description='Connection the item belongs to, when it has one.'
    )


class Op(str, Enum):
    __str__ = str.__str__
    set_connection_preferences = 'setConnectionPreferences'
    remove_connection = 'removeConnection'
    enable_tool_action = 'enableToolAction'
    pin_item = 'pinItem'
    unpin_item = 'unpinItem'
    clear_pinned_items = 'clearPinnedItems'
    set_additional_context_rules = 'setAdditionalContextRules'


class SelectionOpDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    op: Op = Field(
        ...,
        description="Which selection edit this op makes. setConnectionPreferences sets a connection's whole data selection; removeConnection removes the connection from the scope with every tool granted on it; when the same request sends a toolset, that toolset is stored instead.",
    )
    tool: str | None = Field(
        None,
        description='For enableToolAction, the built-in scope tool ID from the tools catalog, such as visualization_creator.',
    )
    action: str | None = Field(
        None,
        description='For enableToolAction, one action key from that tool, such as report_generation. Adds it to the draft and preserves the other actions and settings.',
    )
    connection_id: str | None = Field(
        None,
        alias='connectionId',
        description='Connection whose preferences are set, or which is removed. `custom` names the context your organization pushes through the API: set its preferences to select it, or remove it.',
    )
    preferences: dict[str, Any] | None = Field(
        None, description='The connection’s whole data selection, as workspace access preferences.'
    )
    item: SelectedContextItemDto | None = Field(None, description='The pinned context item.')
    uid: str | None = Field(None, description='Uid of the pinned item to remove.')
    value: dict[str, Any] | None = Field(
        None, description='Additional context rules; null clears them.'
    )


class SensitivityDataAssetDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: str
    path: list[str]


class SensitivityOverrideDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    info_type: str
    level: SensitivityLevel
    updated_at: str


class SensitivityOverrideItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    info_type: str = Field(..., min_length=1)
    level: SensitivityLevel


class SensitivityOverridesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    overrides: list[SensitivityOverrideDto]


class SensitivityTreeNodeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    name: str
    children: list[SensitivityTreeNodeDto] | None = None
    item_count: int | None = Field(
        None,
        alias='itemCount',
        description='Distinct Context items matching this segment. Items may appear in more than one classification.',
    )
    loc: int | None = None
    value: int | None = None
    integration: str | None = None
    connection_id: str | None = Field(None, alias='connectionId')
    logo: str | None = None
    color: str | None = None
    data_assets: list[SensitivityDataAssetDto] | None = Field(None, alias='dataAssets')
    context_types: list[str] | None = Field(None, alias='contextTypes')


class SetOrgSettingDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    value: str | float | bool | list[Any] | dict[str, Any] | None = Field(
        ..., description="The setting's new value; its shape depends on the key."
    )


class SetScopeWriteApprovalDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tool: ScopeWriteApprovalActionDto = Field(
        ..., description='The single tool permission to change.'
    )
    allowed: bool = Field(
        ...,
        description='True allows this tool with any inputs for you and workflows you own that use this scope. False asks again.',
        examples=[True],
    )


class SetSupervisionRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    subordinate_agent_ids: list[int] = Field(
        ...,
        alias='subordinateAgentIds',
        description='Replacement list of subordinate scope ids. The previous list is fully replaced; pass `[]` to clear.',
        examples=[[17, 23, 91]],
    )


class SettingValueResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    value: str | float | bool | list[Any] | dict[str, Any] | None = Field(
        ..., description='The value as stored. Its shape depends on the key.'
    )


class ShareConversationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str = Field(..., description='Title displayed in recipient history.', max_length=200)


class SharedConversationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    shared_at: AwareDatetime = Field(
        ..., alias='sharedAt', description='Time the conversation was shared.'
    )
    thread_id: str = Field(..., alias='threadId', description='Conversation thread ID.')
    title: str = Field(..., description='Conversation title.')


class SharedConversationsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    conversations: list[SharedConversationDto] = Field(
        ..., description='Conversations shared with the caller.'
    )
    next_page_token: str | None = Field(
        ..., alias='nextPageToken', description='Token for the next page, or null when complete.'
    )


class SharedUserPermission(str, Enum):
    __str__ = str.__str__
    use = 'use'
    manage = 'manage'


class SkillMcpInterfaceConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    core_tools: dict[str, Any] | None = Field(
        None,
        alias='coreTools',
        description='Get Answer, Get Context, and Teach Modus. A changed value uses true or false for each key. Omitted keys default to Get Answer off, Get Context on, and Teach Modus off.',
    )
    mcp_tool_exposure: dict[str, Any] | None = Field(
        None,
        alias='mcpToolExposure',
        description='Tools MCP clients can call. A changed value is version 1, mode subset or discovery, and a list of keys. A new key must be one this scope can expose.',
    )


class SkillVariationVersionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ..., description='Variation UUID; pass it to `GET /skills/{id}/variations/{variationUid}`.'
    )
    version_number: float = Field(..., alias='versionNumber', examples=[3])
    created_at: AwareDatetime = Field(..., alias='createdAt')


class SlackChannelRefreshStatus(str, Enum):
    __str__ = str.__str__
    started = 'started'
    already_refreshing = 'already_refreshing'


class SlackChannelsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    channels: list[dict[str, Any]]
    total_count: int = Field(..., alias='totalCount')
    inventory_total_count: int = Field(..., alias='inventoryTotalCount')
    has_more: bool = Field(..., alias='hasMore')


class SlackConnectionRulesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    workspace_id: str | None = Field(None, alias='workspaceId')
    workspace_name: str | None = Field(None, alias='workspaceName')


class SourceKindContextTypesDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uploads: list[str] | None = Field(None, max_length=200, min_length=1)
    learnings: list[str] | None = Field(None, max_length=200, min_length=1)


class SourceKindCountsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uploads: int = Field(..., description='Items people added.')
    learnings: int = Field(..., description='Items Modus learned.')


class SqlIngestedDataRequestType(str, Enum):
    __str__ = str.__str__
    sql = 'sql'


class StandaloneContextItemResultDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    display_name: str = Field(..., alias='displayName')
    context_type: str = Field(..., alias='contextType')
    description: str


class SuggestionAmendLearningKind(str, Enum):
    __str__ = str.__str__
    amend_learning = 'amend_learning'


class SuggestionEditableField(str, Enum):
    __str__ = str.__str__
    description = 'description'
    topics = 'topics'
    user_feedback = 'userFeedback'


class SuggestionEventSource(str, Enum):
    __str__ = str.__str__
    home = 'home'


class SuggestionEventType(str, Enum):
    __str__ = str.__str__
    shown = 'shown'
    clicked = 'clicked'
    dismissed = 'dismissed'
    submitted = 'submitted'


class SuggestionEvidenceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    excerpt: str
    changed: bool | None = Field(
        None, description='True when the item no longer contains this excerpt.'
    )


class SuggestionLearningAmendmentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    before: str
    after: str | None


class SuggestionLearningKind(str, Enum):
    __str__ = str.__str__
    learning = 'learning'


class SuggestionLearningType(str, Enum):
    __str__ = str.__str__
    glossary = 'glossary'
    fact = 'fact'
    preference = 'preference'
    learning = 'learning'


class SuggestionPromoteLearningKind(str, Enum):
    __str__ = str.__str__
    promote_learning = 'promote_learning'


class SuggestionProposedChangeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    field: SuggestionEditableField
    before: str | list[str]
    after: str | list[str]


class SuggestionQuestionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Stable suggestion id.')
    skill_id: int | None = Field(
        None, alias='skillId', description='Numeric scope id this suggestion is scoped to.'
    )
    label: str = Field(..., description='Short Home button label.')
    prompt: str = Field(..., description='Prompt sent when the suggestion is selected.')
    rationale: str | None = Field(None, description='Reason this suggestion was generated.')
    metadata: dict[str, Any] | None = Field(
        None, description='Suggestion metadata for diagnostics and ranking.'
    )


class SuggestionResolvedResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success


class SuggestionSourceFixKind(str, Enum):
    __str__ = str.__str__
    fix_in_source = 'fix_in_source'


class SuggestionUndoResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    reopened_id: str = Field(
        ..., alias='reopenedId', description='The id of the suggestion the undo reopened.'
    )
    needs_review: bool = Field(..., alias='needsReview')


class SuggestionUpdateKind(str, Enum):
    __str__ = str.__str__
    update = 'update'


class SuggestionUserFeedback(str, Enum):
    __str__ = str.__str__
    positive = 'positive'
    neutral = 'neutral'
    negative = 'negative'


class SupervisionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    supervisor_agent_id: int = Field(
        ...,
        alias='supervisorAgentId',
        description='Numeric id of the scope that supervises the listed subordinates. Echoes the `:id` from the URL path.',
        examples=[42],
    )
    subordinate_agent_ids: list[int] = Field(
        ...,
        alias='subordinateAgentIds',
        description='Numeric ids of the scopes supervised by `supervisorAgentId`. The order is preserved across writes and reads.',
        examples=[[17, 23, 91]],
    )


class SupportTicketStatus(str, Enum):
    __str__ = str.__str__
    open = 'open'
    in_progress = 'in_progress'
    resolved = 'resolved'
    closed = 'closed'


class TestEnvironmentLoadStatus(str, Enum):
    __str__ = str.__str__
    loading = 'loading'


class TestUnsavedMcpServerDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore")
    token: str | None = Field(None, description='The bearer token, for the token method.')
    headers: dict[str, str] | None = Field(
        None, description='The request headers, for the headers method.'
    )
    mcp_url: str
    auth_method: McpServerCredentialAuthMethod


class ThreadUploadContentUrlDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: str = Field(..., description='Download URL for the parsed content.')
    expires_at: str = Field(
        ..., alias='expiresAt', description='ISO timestamp when the URL expires.'
    )


class ThreadUploadFileNameDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str = Field(
        ...,
        alias='fileName',
        description='File name returned by `uploadUrl`.',
        examples=['Q3-churn-report.pdf'],
    )


class ThreadUploadStatus(str, Enum):
    __str__ = str.__str__
    completed = 'completed'
    processing = 'processing'


class ThreadUploadUrlDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str = Field(
        ..., alias='fileName', description='Original file name.', examples=['Q3-churn-report.pdf']
    )
    content_type: str = Field(
        ...,
        alias='contentType',
        description='MIME type of the file. `application/octet-stream` falls back to an extension-based guess.',
        examples=['application/pdf'],
    )
    file_size: int = Field(
        ...,
        alias='fileSize',
        description='File size in bytes. Rejected above 50MB.',
        examples=[1048576],
    )


class ThreadUploadUrlResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    upload_id: str = Field(
        ...,
        alias='uploadId',
        description='Server-generated upload id.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    upload_url: str = Field(
        ...,
        alias='uploadUrl',
        description='Upload URL. PUT the raw file bytes here before `expiresAt`.',
    )
    file_name: str = Field(
        ...,
        alias='fileName',
        description='Sanitized file name; send it back on finalize.',
        examples=['Q3-churn-report.pdf'],
    )
    content_type: str = Field(
        ...,
        alias='contentType',
        description='Resolved content type the upload must be sent with.',
        examples=['application/pdf'],
    )
    expires_at: str = Field(
        ...,
        alias='expiresAt',
        description='ISO timestamp when the upload URL expires.',
        examples=['2026-09-28T12:15:00.000Z'],
    )
    headers: dict[str, str] = Field(
        ...,
        description='Headers to send unchanged with the upload PUT request.',
        examples=[{'Content-Type': 'application/pdf'}],
    )


class TimeBucketDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    pass


class TimeQuantilesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    quantiles: list[float] | None = Field(
        ...,
        description='The 25th, 50th and 75th percentile of item age in seconds; null when there is no usable data.',
    )
    message: str | None = Field(None, description='Why `quantiles` is null.')


class ToggleAgentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    active: bool = Field(
        ...,
        description='Target enabled state. `true` enables the workflow schedule; `false` disables it.',
        examples=[True],
    )


class ToolCatalogActionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ...,
        description='Stable action name. A connected integration lists it in `toolset.<id>.byConnection.<connectionId>.actions` under the UUID of the connection the scope author selected; SQL platforms grant `query`. A general tool lists it in its own configuration, e.g. `toolset.web_search: ["search"]`.',
        examples=['list-dags'],
    )
    display_name: str = Field(
        ...,
        alias='displayName',
        description='Human-readable label for display.',
        examples=['List DAGs'],
    )
    description: str = Field(
        ...,
        description='What this action does.',
        examples=['List the selected DAGs with their schedule, owners, tags, and paused state.'],
    )


class ToolCatalogEntryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Stable toolset key. Integrations use `{ [id]: { byConnection: { [connectionId]: { actions: ["query"] } } } }`; general tools keep their own configuration.',
        examples=['postgresql'],
    )
    display_name: str = Field(
        ...,
        alias='displayName',
        description='Human-readable name for display.',
        examples=['PostgreSQL'],
    )
    category: str | None = Field(
        None,
        description='Grouping category, e.g. "data", "messaging", "general".',
        examples=['data'],
    )
    requires_connection: bool = Field(
        ...,
        alias='requiresConnection',
        description='True if this tool requires a connected integration/account before it can be used.',
        examples=[False],
    )
    actions: list[ToolCatalogActionDto] | None = Field(
        None,
        description='Fixed set of actions this tool exposes. Present only when the action list does not depend on a live connection (built-in tools). Connected integrations expose connection-specific actions not listed here.',
    )


class ToolExclusionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    platform: str = Field(..., max_length=200, min_length=1)
    mode: Mode
    operation: str = Field(..., max_length=200, min_length=1)


class ToolExclusionsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    exclusions: list[ToolExclusionDto] = Field(..., max_length=100000)


class ToolScopeUsageDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    platform: str = Field(..., max_length=200, min_length=1)
    mode: Mode
    operation: str = Field(..., max_length=200, min_length=1)
    scope_count: int = Field(
        ...,
        alias='scopeCount',
        description='Number of live published scopes selecting this tool in this connection mode. Each scope is counted once, regardless of how many connections select it.',
        ge=1,
    )


class TopicCountDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    topic: str
    count: int


class TransferDashboardOwnershipDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    new_owner_user_id: str = Field(
        ...,
        alias='newOwnerUserId',
        description='User id of the new owner; must be a member of the organization.',
        max_length=200,
        min_length=1,
    )


class TransferOwnershipDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    new_owner_user_id: str = Field(
        ...,
        alias='newOwnerUserId',
        description='Clerk user id of the org member who will become the new owner.',
        examples=['user_2abc123def456'],
    )


class TriggerType(str, Enum):
    __str__ = str.__str__
    schedule = 'schedule'
    webhook = 'webhook'
    api = 'api'
    slack = 'slack'
    manual = 'manual'
    email = 'email'
    app_event = 'app_event'


class SenderPolicy(str, Enum):
    __str__ = str.__str__
    allowlist = 'allowlist'
    any = 'any'


class TriggerEmailDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    sender_policy: SenderPolicy = Field(
        ...,
        description='`allowlist` starts runs only for email from `allowed_senders` (an empty list rejects every email); `any` accepts every authenticated sender.',
        examples=['allowlist'],
    )
    allowed_senders: list[str] = Field(
        ...,
        description='Exact addresses or `@domain` entries (that domain only). Stored lowercase; at most 100. Kept when `sender_policy` is `any`.',
        examples=[['@acme.com', 'billing@supplier.com']],
    )


class TriggerEvaluationRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    case_ids: list[str] | None = Field(
        None,
        alias='caseIds',
        description='Run only these evaluation case IDs. Omit to run every case.',
        examples=[['case-1']],
    )


class TriggerEvaluationRunResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='The created run ID')
    run_id: str = Field(
        ...,
        alias='runId',
        deprecated=True,
        description='Deprecated: use `id`, which holds the same value.',
    )
    workflow_id: str | None = Field(
        None, alias='workflowId', description='Workflow identifier for the run'
    )


class TriggerOrchestratorResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    setup_complete: bool | None = Field(
        None,
        alias='setupComplete',
        description='Whether the connection passed validation and has all required settings and workspace access. Omitted when adding a separate authentication.',
    )
    mining_ready: bool | None = Field(
        None,
        alias='miningReady',
        description='Whether the connection is configured for Context mining. Personal connections are never eligible. Check discovery results separately.',
    )
    remaining_steps: list[ConnectionSetupStepDto] | None = Field(
        None,
        alias='remainingSteps',
        description='Required steps in order. Saving credentials alone may leave workspace setup incomplete.',
    )
    workflow_id: str = Field(..., alias='workflowId')
    run_id: str = Field(..., alias='runId')
    already_started: bool | None = Field(None, alias='alreadyStarted')


class Frequency(str, Enum):
    __str__ = str.__str__
    hourly = 'hourly'
    daily = 'daily'
    weekly = 'weekly'
    monthly = 'monthly'
    custom = 'custom'
    once = 'once'


class Weekday(str, Enum):
    __str__ = str.__str__
    monday = 'monday'
    tuesday = 'tuesday'
    wednesday = 'wednesday'
    thursday = 'thursday'
    friday = 'friday'
    saturday = 'saturday'
    sunday = 'sunday'


class TriggerScheduleDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    frequency: Frequency = Field(
        ...,
        description='How often the Workflow runs. For "once", a successful scheduled run removes the Workflow and preserves run history.',
        examples=['daily'],
    )
    time_of_day: str | None = Field(
        None,
        description='Time of day in 24-hour HH:MM format. Required for hourly/daily/weekly/monthly; ignored for custom and once.',
        examples=['09:00'],
        pattern='^([01]\\d|2[0-3]):[0-5]\\d$',
    )
    run_at: AwareDatetime | None = Field(
        None,
        description='Required for once. A future instant with a UTC offset, for example 2028-04-13T15:30:00Z.',
    )
    timezone: str = Field(..., description='IANA timezone identifier.', examples=['UTC'])
    weekdays: list[Weekday] | None = Field(
        None,
        description='Required for weekly schedules. Lowercase day names.',
        examples=[['monday', 'wednesday', 'friday']],
    )
    day_of_month: int | None = Field(
        None,
        description='Required for monthly schedules. Calendar day 1-31.',
        examples=[15],
        ge=1,
        le=31,
    )
    cron_expressions: list[str] | None = Field(
        None,
        description='Required for custom schedules. Each entry is a 5-field POSIX cron expression.',
        examples=[['0 9 * * 1-5']],
    )
    cron_description: str | None = Field(
        None,
        description='Human-readable description of the custom schedule. Required when frequency=custom.',
        examples=['Weekdays at 9am'],
    )


class UpdateAgentInterfaceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str | None = Field(
        None,
        description='New display name.',
        examples=['Internal MCP v2'],
        max_length=200,
        min_length=1,
    )
    config: dict[str, Any] | None = Field(
        None,
        description='Replacement chat interface settings (`accessMode`, `allowedEmails`, `availableChannelIds`). An MCP interface accepts no config keys. Replaces the stored config.',
        examples=[{}],
    )


class UpdateContextItemAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: ContextItemVisibility = Field(
        ...,
        description='custom: owner, groups and individuals together; shared: owner and groups; private: owner and individuals.',
    )
    group_permissions: dict[str, ContextItemGroupPermissionDto] = Field(
        ...,
        alias='groupPermissions',
        description='Group id to permissions. Applies in custom and shared modes.',
    )
    shared_with: list[ContextItemSharedUserDto] = Field(
        ...,
        alias='sharedWith',
        description='Individual grants. Applies in custom and private modes.',
    )


class UpdateCustomContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str | None = Field(
        None, description='Replacement display name.', examples=['Acme renewal contract']
    )
    entity_type: str | None = Field(
        None,
        alias='entityType',
        description='Replacement customer-defined entity or field type.',
        examples=['contract'],
    )
    description: str | None = Field(
        None,
        description='Replacement description.',
        examples=['Updated internal billing metadata.'],
    )
    content: dict[str, Any] | None = Field(
        None,
        description='Replacement main textual or structured content. Long text or structured bodies are also split into searchable excerpts asynchronously.',
    )
    url: str | None = Field(
        None,
        description='Replacement customer-facing URL.',
        examples=['https://internal.example.com/contracts/contract-123'],
    )
    attributes: list[CustomAttributeDto] | None = Field(
        None, description='Replacement structured attributes.'
    )
    data_type: str | None = Field(
        None, alias='dataType', description='Replacement field data type.', examples=['timestamp']
    )
    value: dict[str, Any] | None = Field(
        None, description='Replacement representative field value.'
    )
    samples: list[dict[str, Any]] | None = Field(
        None, description='Replacement representative samples.'
    )
    raw: dict[str, Any] | None = Field(
        None, description='Replacement customer-specific raw fields.'
    )
    topics: list[str] | None = Field(
        None,
        description='Replacement topic tags. Pass `[]` to clear all tags.',
        examples=[['billing', 'verified']],
    )


class UpdateDashboardAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: DashboardVisibility = Field(
        ...,
        description='custom: owner, groups and individuals together; shared: owner and groups; private: owner and individuals.',
    )
    group_permissions: dict[str, DashboardGroupPermissionDto] = Field(
        ...,
        alias='groupPermissions',
        description='Group id to permissions. Applies in custom and shared modes.',
    )
    shared_with: list[DashboardSharedUserDto] = Field(
        ...,
        alias='sharedWith',
        description='Individual grants. Applies in custom and private modes.',
    )


class UpdateDashboardAlertDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str | None = None
    operator: DashboardAlertOperator | None = None
    threshold: float | None = None
    schedule: DashboardAlertScheduleDto | None = None
    recipient_user_ids: list[str] | None = Field(None, alias='recipientUserIds')


class UpdateDashboardLayoutDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expected_revision: int = Field(
        ...,
        alias='expectedRevision',
        description='Draft revision the change is based on; a stale value is rejected with 409.',
        ge=1,
    )
    elements: list[DashboardLayoutElementDto] = Field(
        ...,
        description='Every affected item with its final x, y, width, and height. May be empty when updating tabs.',
        max_length=300,
        min_length=0,
    )
    tabs: list[DashboardTabDto] | None = Field(
        None,
        description='Complete ordered tab list. Add, rename, reorder, remove tabs or move elements between them. Items from removed tabs move to the first remaining tab.',
        max_length=100,
        min_length=1,
    )


class UpdateEvaluationCaseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    task: str | None = Field(
        None, description='Replacement for what the scope should do. An empty string is allowed.'
    )
    expected_output: str | None = Field(
        None,
        alias='expectedOutput',
        description='Replacement for what a correct result looks like. An empty string is allowed.',
    )


class UpdateMemberGroupDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str | None = Field(None, min_length=1)
    description: str | None = None


class UpdateMemoryRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    memory: str | None = Field(
        None,
        description='Replacement memory text. Optional — supply when revising the text.',
        examples=['User prefers concise bullet-point summaries.'],
    )
    metadata: dict[str, Any] | None = Field(
        None,
        description='Replacement metadata bag. Optional; `null` clears it to `{}`.',
        examples=[{'topic': 'preferences', 'confidence': 'high'}],
    )


class UpdateModelRoutingDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    account_order: list[UUID] | None = Field(
        None,
        alias='accountOrder',
        description="The ids of the organization's LLM provider accounts in the order they are tried, for every model. When given, it must list every registered account exactly once. Omit it to keep the saved order.",
        examples=[['5f2c1b3a-0000-4000-a000-000000000001']],
    )
    fall_back_to_modus: bool | None = Field(
        None,
        alias='fallBackToModus',
        description="Whether a request that no listed account can run is served by Modus's own accounts. It cannot be turned off while the organization has no accounts. Omit it to keep the saved value.",
        examples=[True],
    )


class UpdateOrgLearningDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    text: str | None = None
    term: str | None = None


class UpdateOrganizationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    public_metadata: dict[str, Any] = Field(
        ...,
        alias='publicMetadata',
        description='Clerk public_metadata payload to merge onto the organization.',
    )


class UpdateOrganizationProfileDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    description: str | None = Field(
        None,
        description='Short free-text description of what this company or team is.',
        max_length=300,
    )


class UpdateOrganizationResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: bool


class UpdateScopeContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    description: str | None = Field(
        None,
        description='Replacement description text. `null` clears it.',
        examples=['Updated description after review'],
    )
    user_feedback: UserFeedback | None = Field(
        None,
        alias='userFeedback',
        description='User-supplied verification verdict. `null` resets it to `neutral`.',
        examples=['positive'],
    )
    topics: list[str] | None = Field(
        None,
        description='Replacement topic tags. Pass `[]` or `null` to clear all tags.',
        examples=[['analytics', 'verified']],
    )
    custom: UpdateCustomContextItemDto | None = Field(
        None, description='Safe mode only. Typed custom edits must be supplied alone.'
    )
    content: dict[str, Any] | None = Field(
        None,
        description='Changed user-content fields only: note title/content, saved-query name/query/path, link title, or upload fileName. Other stored fields are preserved. For custom items use custom.',
    )


class UpdateScopeInterfaceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str | None = Field(
        None, description='New display name.', examples=['Support'], max_length=200, min_length=1
    )
    config: ChatInterfaceConfigDto | None = Field(None, description='Replaces the whole config.')


class UpdateThreadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: EditCommentMessageDto | None = Field(
        None,
        description='Edit your own message. Send separately from assignment or resolution changes.',
    )
    assignee: str | None = None
    resolved: bool | None = None


class UploadFromUrlDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: str = Field(
        ...,
        description='Source URL to fetch. SSRF-guarded; every redirect hop is re-validated.',
        examples=['https://example.com/reports/Q3-churn-report.pdf'],
    )
    file_name: str | None = Field(
        None,
        alias='fileName',
        description='Override file name. Inferred from the URL path when omitted.',
        examples=['Q3-churn-report.pdf'],
    )
    folder_path: str | None = Field(
        None,
        alias='folderPath',
        description='Root-relative folder path for this upload (for example `reports/2026`). Omit to store at the Files root. To reuse a folder created by an upload, pass its `folderPath`.',
        examples=['reports/2026/Q3'],
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage this file. Applies only when the file is first created; omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the file has no owner.',
    )


class UploadUrlDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str = Field(
        ...,
        alias='fileName',
        description='Original file name, used to build the S3 object key.',
        examples=['Q3-churn-report.pdf'],
    )
    content_type: str = Field(
        ...,
        alias='contentType',
        description='MIME type of the file. `application/octet-stream` falls back to an extension-based guess. Allowed categories: PDF, images, text, Office/OpenDocument documents, audio, and video.',
        examples=['application/pdf'],
    )
    file_size: int = Field(
        ...,
        alias='fileSize',
        description='File size in bytes. Rejected above 50MB.',
        examples=[1048576],
    )


class UploadUrlResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description="The upload's id, the same value as `uploadId`; the audit log names the upload by it.",
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    upload_id: str = Field(
        ...,
        alias='uploadId',
        description='Server-generated id for this upload. Use it on `GET /context/files/{uploadId}`.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    upload_url: str = Field(
        ...,
        alias='uploadUrl',
        description='Presigned S3 URL. PUT the raw file bytes here within 15 minutes.',
        examples=['https://tenant-bucket.s3.amazonaws.com/context_uploads/...'],
    )
    s3_key: str = Field(
        ...,
        alias='s3Key',
        description='Tenant S3 key the file will land at once uploaded.',
        examples=['context_uploads/7a3f9d2c.../Q3-churn-report.pdf'],
    )
    file_name: str = Field(
        ...,
        alias='fileName',
        description='Sanitized file name (non-alphanumeric characters replaced with `_`).',
        examples=['Q3-churn-report.pdf'],
    )
    content_type: str = Field(
        ...,
        alias='contentType',
        description='Resolved content type (extension-inferred when the request sent `application/octet-stream`).',
        examples=['application/pdf'],
    )
    expires_at: str = Field(
        ...,
        alias='expiresAt',
        description='ISO timestamp when the presigned URL expires (15 minutes from creation).',
        examples=['2026-08-12T14:15:00.000Z'],
    )
    headers: dict[str, str] = Field(
        ...,
        description='Headers to send unchanged with the upload PUT request.',
        examples=[{'Content-Type': 'application/pdf'}],
    )


class UsageBucketDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    bucket: str = Field(..., description='ISO8601 timestamp at the start of the bucket.')
    model: str | None = Field(
        None,
        description='Canonicalised LLM model name. Present only when grouping by model (where it equals `group_value`); omitted on scope/workflow/interface breakdowns, where the grouped value lives in `group_value`.',
    )
    group_value: str = Field(
        ...,
        description='The grouped value: a scope or workflow id, an interface, a model, a kind of usage, a composition mode, a tool family or name, a tool source, or a category (`modus`, `workflow`, `chat`, `scope`, `no_scope`). `workflow`: a workflow run (as an interface: one no client started). `chat`: the home chat with Modus. `no_scope`: your own request with no scope or workflow, e.g. via the API. `""`: the dimension does not apply.',
    )
    call_count: int = Field(
        ...,
        description='Number of calls in this bucket: LLM calls, plus context compositions and tool calls when your organization is billed for them. Compositions and tool calls carry no tokens.',
    )
    input_tokens: int = Field(..., description='Sum of input (prompt) tokens.')
    output_tokens: int = Field(..., description='Sum of output (response) tokens.')
    credits: float = Field(..., description='Credits consumed in this bucket.')


class UsageEntityStatus(str, Enum):
    __str__ = str.__str__
    accessible = 'accessible'
    restricted = 'restricted'
    deleted = 'deleted'


class UsageServiceAccountDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    user_id: str
    name: str = Field(..., description='The token name, or its id when the token was deleted.')


class UsageServiceAccountsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    service_accounts: list[UsageServiceAccountDto]


class UsageTopResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    available: bool = Field(
        ...,
        description='False when the daily return stats are missing or too far behind; `items` is then empty.',
    )
    data_through: str | None = Field(
        ...,
        alias='dataThrough',
        description='The last complete UTC day the stats count (`YYYY-MM-DD`).',
    )
    items: list[dict[str, Any]]


class UsageTotalsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    call_count: int
    input_tokens: int
    output_tokens: int
    credits: float = Field(
        ..., description='Total credits consumed across all buckets in the window.'
    )


class UsageUserDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: str = Field(
        ...,
        description='Acting-user email present in usage over the window.',
        examples=['jane@acme.com'],
    )


class UseDirectoryGroupResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    member_group_uid: str = Field(..., alias='memberGroupUid')
    created: bool = Field(
        ..., description='False when the backing member group already existed (idempotent re-use).'
    )
    sync_started: bool = Field(
        ...,
        alias='syncStarted',
        description='False when a members sync was already running (idempotent short-circuit) or the best-effort start failed.',
    )


class UserActivityResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    org_id: str
    since: str
    until: str
    first_activity_at: str | None
    kpis: ActivityKpisDto
    series: list[ActivitySeriesPointDto]
    users: list[ActivityUserDto]
    service_accounts: list[ActivityUserDto] = Field(
        ...,
        description='Service accounts, ranked like users but never counted in kpis, series or users.',
    )


class GroupPermissions(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    use: bool
    manage: bool


class Permission(str, Enum):
    __str__ = str.__str__
    use = 'use'
    manage = 'manage'


class SharedWithItem(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: EmailStr = Field(
        ...,
        pattern="^(?:[A-Za-z0-9_'+\\-]+\\.)*[A-Za-z0-9_'+\\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\\-]*\\.)+[A-Za-z]{2,}$",
    )
    user_id: str | None = Field(None, alias='userId')
    permission: Permission | None = None


class UserPreferenceInputDto1(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: Visibility
    group_permissions: dict[str, GroupPermissions] = Field(..., alias='groupPermissions')
    shared_with: list[SharedWithItem] = Field(..., alias='sharedWith', max_length=200)


class UserPreferenceInputDto2(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visible: bool


class UserPreferenceInputDto(RootModel[UserPreferenceInputDto1 | UserPreferenceInputDto2]):
    root: UserPreferenceInputDto1 | UserPreferenceInputDto2


class SharedWithItem1(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: EmailStr = Field(
        ...,
        pattern="^(?:[A-Za-z0-9_'+\\-]+\\.)*[A-Za-z0-9_'+\\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\\-]*\\.)+[A-Za-z]{2,}$",
    )
    user_id: str | None = Field(None, alias='userId')
    permission: Permission | None = None


class DefaultAccess(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: Visibility
    group_permissions: dict[str, GroupPermissions] = Field(..., alias='groupPermissions')
    shared_with: list[SharedWithItem1] = Field(..., alias='sharedWith', max_length=200)


class ArtifactCommentPins(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visible: bool


class UserPreferencesDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    default_access: DefaultAccess | None = None
    artifact_comment_pins: ArtifactCommentPins | None = None


class VersionPinDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    version_id: UUID = Field(..., alias='versionId')
    name: str | None


class WorkflowEdgeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Stable edge id, unique within the graph.', examples=['e1'])
    source: str = Field(..., description='Source node id.', examples=['1'])
    target: str = Field(..., description='Target node id.', examples=['2'])
    source_handle: str | None = Field(
        None,
        alias='sourceHandle',
        description='Source port handle (e.g. a condition branch). Omit for a single-output node.',
        examples=['branch_0'],
    )


class WorkflowEmailAddressStatus(str, Enum):
    __str__ = str.__str__
    active = 'active'
    disabled = 'disabled'


class WorkflowEventFieldType(str, Enum):
    __str__ = str.__str__
    id = 'id'
    string = 'string'


class WorkflowNodePositionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    x: float = Field(..., examples=[0])
    y: float = Field(..., examples=[50])


class WorkflowNodeType(str, Enum):
    __str__ = str.__str__
    start = 'start'
    action = 'action'
    condition = 'condition'
    agent = 'agent'
    human_approval = 'humanApproval'


class WorkflowRunOriginDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    source: str = Field(
        ...,
        description='Where the run came from, for example `api`, `schedule` or `email`. `unknown` for a run that did not record it. New values may be added.',
        examples=['schedule'],
    )
    from_: str | None = Field(
        None,
        alias='from',
        description='Email runs: the sender address.',
        examples=['dana@acme.com'],
    )
    from_name: str | None = Field(
        None,
        alias='fromName',
        description='Email runs: the sender display name, when the email has one.',
        examples=['Dana Cohen'],
    )
    subject: str | None = Field(
        None, description='Email runs: the subject line.', examples=['Invoice 4471 for October']
    )


class WorkflowRunSkippedAttachmentReason(str, Enum):
    __str__ = str.__str__
    too_large = 'too_large'
    too_many = 'too_many'


class WorkflowTriggerScheduleResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    frequency: Frequency = Field(
        ...,
        description='How often the Workflow runs. For "once", a successful scheduled run removes the Workflow and preserves run history.',
        examples=['daily'],
    )
    time_of_day: str | None = Field(
        None,
        description='Time of day in 24-hour HH:MM format. Required for hourly/daily/weekly/monthly; ignored for custom and once.',
        examples=['09:00'],
        pattern='^([01]\\d|2[0-3]):[0-5]\\d$',
    )
    run_at: AwareDatetime | None = Field(
        None,
        description='Required for once. A future instant with a UTC offset, for example 2028-04-13T15:30:00Z.',
    )
    timezone: str = Field(..., description='IANA timezone identifier.', examples=['UTC'])
    weekdays: list[Weekday] | None = Field(
        None,
        description='Required for weekly schedules. Lowercase day names.',
        examples=[['monday', 'wednesday', 'friday']],
    )
    day_of_month: int | None = Field(
        None,
        description='Required for monthly schedules. Calendar day 1-31.',
        examples=[15],
        ge=1,
        le=31,
    )
    cron_expressions: list[str] | None = Field(
        None,
        description='Required for custom schedules. Each entry is a 5-field POSIX cron expression.',
        examples=[['0 9 * * 1-5']],
    )
    cron_description: str | None = Field(
        None,
        description='Human-readable description of the custom schedule. Required when frequency=custom.',
        examples=['Weekdays at 9am'],
    )


class WorkflowWebhookDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    endpoint_path: str = Field(
        ...,
        alias='endpointPath',
        description='Webhook POST path, relative to your Modus API origin.',
        examples=['/api/v1/workflows/42/webhook/receive?orgId=org_example'],
    )
    configured: bool = Field(..., description='Whether a webhook secret has been generated.')
    active: bool = Field(
        ..., description='Whether the configured webhook can start the enabled, deployed workflow.'
    )


class WorkflowWebhookSecretDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    endpoint_path: str = Field(
        ...,
        alias='endpointPath',
        description='Webhook POST path, relative to your Modus API origin.',
        examples=['/api/v1/workflows/42/webhook/receive?orgId=org_example'],
    )
    configured: bool = Field(..., description='Whether a webhook secret has been generated.')
    active: bool = Field(
        ..., description='Whether the configured webhook can start the enabled, deployed workflow.'
    )
    secret: str = Field(
        ...,
        description='Send as Authorization: Bearer <secret>. Returned only on creation or rotation; store it securely.',
        examples=['modus_wh_example'],
    )


class WorkspaceAccessMode(str, Enum):
    __str__ = str.__str__
    all = 'all'
    manual = 'manual'


class WorkspaceTreeDisplayLabelsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    labels: dict[str, Any]


class WorkspaceTreePageResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    items: list[dict[str, Any]]
    next_cursor: str | None = Field(..., alias='nextCursor')


class ActiveConversationRunStatus(str, Enum):
    __str__ = str.__str__
    queued = 'queued'
    pending = 'pending'
    running = 'running'


class ActiveRunsBySessionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    session_ids: list[str] = Field(
        ...,
        alias='sessionIds',
        description='Conversation thread ids to check for non-terminal runs.',
        max_length=100,
    )


class Version(str, Enum):
    __str__ = str.__str__
    published = 'published'
    draft = 'draft'


class StreamProtocolVersion(IntEnum):
    integer_2 = 2


class ApprovalTargetDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tool_name: str = Field(..., alias='toolName')
    args: dict[str, Any]


class SubordinateSkillId(RootModel[int]):
    root: int = Field(..., ge=1)


class BrowserWriteTargetDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ..., description='Caller-supplied field identifier.', max_length=100, min_length=1
    )
    value: str = Field(..., description='Current field text for the draft.', max_length=100000)
    label: str | None = Field(
        None, description='Human-readable label for the field.', max_length=500
    )


class CancelRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization the run belongs to. Omit for PAT/SDK callers — falls back to the authenticated principal's org.",
    )
    reason: str | None = Field(
        None, description='Human-readable reason for the cancel, logged server-side only.'
    )
    last_seen_event_id: str | None = Field(
        None,
        alias='lastSeenEventId',
        description='Redis Stream id of the last SSE frame the client rendered, so the persisted partial message matches what the client saw. Falls back to the server-side accumulator when absent.',
    )


class DashboardAssistantViewDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    version_id: str | None = Field(
        None,
        alias='versionId',
        description='Published version shown to the viewer; absent = the active version.',
    )
    draft_revision: int | None = Field(
        None,
        alias='draftRevision',
        description='Revision of the working copy shown in draft view.',
        ge=1,
    )
    filters: dict[str, Any] = Field(
        ..., description='Backend filter values applied on screen when the message was sent.'
    )


class DocumentAttachmentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str = Field(..., alias='fileName', description='Original file name.')
    parsed_content: str | None = Field(None, alias='parsedContent')
    upload_id: str | None = Field(None, alias='uploadId')
    mime_type: str | None = Field(None, alias='mimeType')
    original_size: int | None = Field(None, alias='originalSize')
    storage_file_name: str | None = Field(None, alias='storageFileName')
    raw_content_s3_key: str | None = Field(None, alias='rawContentS3Key')
    size_bytes: int | None = Field(None, alias='sizeBytes')
    summary: str | None = None


class ErrorEnvelopeDto1(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    code: ApiErrorCode = Field(..., description='Modus-specific machine code.')
    status: ApiErrorStatus = Field(..., description='Canonical status string for the error.')
    message: str = Field(..., examples=['Run was not found or you lack permission.'])
    request_id: str = Field(..., alias='requestId', examples=['req_01HQ7K8ABCDEFGHIJKLMNOPQRS'])
    info: dict[str, Any] | None = Field(
        None,
        description='Optional domain-specific context. Shape varies per endpoint.',
        examples=[{'runId': 'run_abc123'}],
    )


class ErrorResponseDto1(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    error: ErrorEnvelopeDto1


class ScopeId(RootModel[int]):
    root: int = Field(..., ge=1)


class ImageAttachmentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    data: str | None = None
    mime_type: str | None = Field(None, alias='mimeType')
    name: str | None = None
    s3_key: str | None = Field(None, alias='s3Key')
    upload_id: str | None = Field(None, alias='uploadId')


class Decision(str, Enum):
    __str__ = str.__str__
    approve = 'approve'
    deny = 'deny'
    connected = 'connected'
    cancelled = 'cancelled'
    reauthorize = 'reauthorize'


class RunAdmissionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    run_id: str = Field(
        ...,
        alias='runId',
        description='Id of the admitted run. Stream it with GET /runs/{runId}/stream.',
    )
    status: str = Field(..., description='Status of the admitted run, e.g. `pending` or `queued`.')


class RunEventsPollEventDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="allow")
    id: str = Field(
        ...,
        description='Stream id of the event. Send the last one as `Last-Event-ID` to resume after it.',
    )
    type: str = Field(
        ...,
        description='Event type, such as `token`, `done`, `error` or `cancelled`. The other fields depend on it.',
    )


class RunEventsPollStatus(str, Enum):
    __str__ = str.__str__
    queued = 'queued'
    pending = 'pending'
    running = 'running'
    succeeded = 'succeeded'
    cancelled = 'cancelled'
    failed = 'failed'


class RunReasoningEffort(str, Enum):
    __str__ = str.__str__
    none = 'none'
    minimal = 'minimal'
    low = 'low'
    medium = 'medium'
    high = 'high'
    xhigh = 'xhigh'
    max = 'max'


class RunSource(str, Enum):
    __str__ = str.__str__
    home = 'home'
    agent_settings = 'agent_settings'
    agent = 'agent'
    api = 'api'
    modus_api = 'modus_api'
    mcp = 'mcp'
    slack = 'slack'
    slack_dm = 'slack_dm'
    teams = 'teams'
    context_chat = 'context_chat'
    context_suggestions = 'context_suggestions'
    dashboard_copilot = 'dashboard_copilot'
    dashboard_assistant = 'dashboard_assistant'
    email = 'email'
    webhook = 'webhook'
    app_event = 'app_event'
    other = 'other'


class SupplementalContextSource(str, Enum):
    __str__ = str.__str__
    slack = 'slack'
    teams = 'teams'
    mcp = 'mcp'
    email = 'email'


class UserContextDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: str | None = Field(
        None, description='End-user email for personalization; also used for usage attribution.'
    )
    name: str | None = Field(None, description='End-user display name.')
    timezone: str | None = Field(None, description='IANA timezone, e.g. America/New_York.')


class WorkflowActionSource(str, Enum):
    __str__ = str.__str__
    agent = 'agent'
    api = 'api'
    other = 'other'


class WriteApprovalActionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tool_name: str = Field(
        ..., alias='toolName', description='Exact tool name from the approval request.'
    )
    operation: str | None = Field(
        None,
        description='Exact operation from the approval request when the tool dispatches multiple actions.',
    )


class WriteApprovalBoundaryKind(str, Enum):
    __str__ = str.__str__
    conversation = 'conversation'


class WriteApprovalScopeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    actions: list[WriteApprovalActionDto] = Field(
        ...,
        description='Only these tools may run without another confirmation, including with different inputs.',
    )
    kind: WriteApprovalBoundaryKind = Field(
        ...,
        description='Limit this selection to one conversation without a named scope. Named scopes use their saved tool approvals.',
    )
    id: str = Field(
        ...,
        description='The full conversation thread id. A different conversation never auto-approves.',
    )


class AddAgentInterfaceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    type: AgentInterfaceType = Field(
        ...,
        description='Interface type. Only `slack`, `mcp`, and `teams` are accepted.',
        examples=['mcp'],
    )
    name: str = Field(
        ...,
        description='Display name for the interface.',
        examples=['Internal MCP'],
        max_length=200,
        min_length=1,
    )
    config: dict[str, Any] | None = Field(
        None,
        description='Chat interface settings. `accessMode` is `all`, `allow-list`, or `allow-org`. `allowedEmails` lists email addresses. `availableChannelIds` lists channel ids; empty or absent means every channel. An MCP interface accepts no config keys.',
        examples=[{}],
    )


class AddScopeInterfaceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    type: ChatInterfaceType = Field(
        ..., description='Chat platform. One interface per type per scope.', examples=['slack']
    )
    name: str | None = Field(
        None,
        description='Display name. Defaults to the chat platform name.',
        examples=['Support'],
        max_length=200,
        min_length=1,
    )
    config: ChatInterfaceConfigDto | None = None


class AgentInterfaceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Interface row id (UUID).',
        examples=['00000000-0000-4000-a000-000000000300'],
    )
    agent_id: int = Field(..., alias='agentId', description='Parent workflow id.', examples=[42])
    type: AgentInterfaceType = Field(
        ...,
        description='Interface type. `slack` and `teams` deliver chat triggers; `mcp` exposes the workflow as an MCP server.',
        examples=['mcp'],
    )
    name: str = Field(
        ...,
        description='Display name for the interface (shown in the SPA).',
        examples=['Internal MCP'],
    )
    config: dict[str, Any] = Field(
        ...,
        description='Shape depends on `type`. Chat interfaces use optional `accessMode` (`all`, `allow-list`, or `allow-org`), `allowedEmails`, and `availableChannelIds`. `mcp` uses an empty object.',
        examples=[{'accessMode': 'allow-org'}],
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='Creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='Most recent update timestamp.',
        examples=['2026-05-11T10:00:00.000Z'],
    )


class AgentSharedUserDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: str = Field(
        ...,
        description='Lowercased email of a user explicitly granted access to a workflow.',
        examples=['alice@example.com'],
    )
    added_at: str | None = Field(
        None,
        alias='addedAt',
        description='ISO-8601 timestamp at which this user was added to the share list.',
        examples=['2026-05-01T10:00:00Z'],
    )
    added_by: str | None = Field(
        None,
        alias='addedBy',
        description='Clerk user id of the principal that added this share entry.',
        examples=['user_2abc'],
    )
    user_id: str | None = Field(
        None,
        alias='userId',
        description='Clerk user id of the invited principal (optional — email is the primary key).',
        examples=['user_2xyz'],
    )
    permission: SharedUserPermission | None = Field(
        None, description='Individual access level. Manage includes use; omitted means use.'
    )


class ApplySelectionOpsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    ops: list[SelectionOpDto] = Field(
        ..., description='Selection ops, applied in order.', max_length=5000
    )
    toolset: dict[str, Any] | None = Field(
        None, description='The scope toolset after the edit, when the edit changed it.'
    )
    validate_only: bool | None = Field(
        None,
        alias='validateOnly',
        description='When true, run every check a commit would and return the scope that would be saved, without writing it. The response carries `connectionSet`, `toolset` and `contextSelections` as they would be stored, with secret header values withheld and no secret minted, and is marked `validateOnly: true` at the top level. Every other field keeps its stored value, so a preview still needs a second call without `validateOnly` to save.',
    )


class ArtifactDraftResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    title: str
    kind: DocumentArtifactKind
    folder_id: str | None = Field(..., alias='folderId')
    status: ArtifactDraftStatus
    description: str
    context_item_id: str = Field(..., alias='contextItemId')
    updated_at: str = Field(..., alias='updatedAt')
    can_manage: bool = Field(..., alias='canManage')


class ArtifactReportDownloadResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    download_url: str = Field(..., alias='downloadUrl')
    expires_at: str = Field(..., alias='expiresAt')
    file_name: str | None = Field(None, alias='fileName')
    content_type: str | None = Field(None, alias='contentType')
    kind: ArtifactKind | None = None
    revision: str | None = None
    title: str | None = None
    source_files: list[ArtifactSourceDownloadDto] = Field(
        ...,
        alias='sourceFiles',
        description='Working source files after requesting them as an artifact manager. Published editions and other readers receive an empty array.',
    )


class ArtifactVersionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    version: int
    kind: DashboardVersionKind
    created_at: AwareDatetime | None = Field(..., alias='createdAt')
    created_by: str | None = Field(..., alias='createdBy')
    pin_name: str | None = Field(..., alias='pinName')


class AuditActorDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    type: AuditActorType = Field(
        ..., description='Whether a person or a service account acted.', examples=['user']
    )
    id: str = Field(
        ..., description='Identifier of the person or service account.', examples=['user_2abc']
    )
    name: str = Field(
        ...,
        description='Email or service-account name when the action happened.',
        examples=['ada@example.com'],
    )


class AuditContextDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    ip: str | None = Field(
        None, description='Address the request came from.', examples=['203.0.113.7']
    )
    user_agent: str | None = Field(
        None,
        alias='userAgent',
        description='Browser or HTTP client string the request came with.',
        examples=['modus-cli/1.4.0'],
    )
    request_id: str | None = Field(
        None,
        alias='requestId',
        description='Identifier of the request, for support.',
        examples=['req_01HZX'],
    )
    client: str | None = Field(
        None,
        description='The client the request named: `spa`, `cli`, `sdk-ts`, `sdk-py` or `mcp`.',
        examples=['sdk-ts'],
    )
    client_name: str | None = Field(
        None,
        alias='clientName',
        description='The MCP client application, for an action taken through MCP.',
        examples=['Claude Desktop'],
    )
    credential: AuditCredential | None = Field(
        None,
        description='How the actor authenticated: `browser` (a web session), `pat` (a personal access token), `sat` (a service-account token) or `oauth` (an OAuth access token).',
        examples=['pat'],
    )
    token_id: str | None = Field(
        None,
        alias='tokenId',
        description='Identifier of the token used, never its value. Absent for a web session.',
        examples=['a3f1c2d4-5b6e-4f70-8a91-0b2c3d4e5f60'],
    )
    route: str | None = Field(
        None,
        description='The API route the action went through.',
        examples=['POST /v1/scopes/{id}/deploy'],
    )
    summary: str | None = Field(
        None,
        description="What the action did, in the API reference's words. Absent for events recorded before November 2026.",
        examples=['Deploy a scope'],
    )


class AuditEventDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Unique, time-ordered event identifier.',
        examples=['0192f3a4-7c1e-7a55-9d3e-2f1b6c8a9d10'],
    )
    occurred_at: str = Field(
        ...,
        alias='occurredAt',
        description='When the action happened, RFC 3339.',
        examples=['2026-11-20T09:15:30.123Z'],
    )
    action: str = Field(
        ..., description='What was done, as a dotted name.', examples=['scopes.deploy']
    )
    resource: str | None = Field(
        None,
        description='The id of what the action was done to; the action names its kind. Absent when there is no target.',
        examples=['sk_12'],
    )
    actor: AuditActorDto
    outcome: AuditOutcome = Field(
        ...,
        description='Whether the action went through. A `failure` is only a write refused for lack of permission, or a request made with an expired or revoked token.',
        examples=['success'],
    )
    reason: AuditFailureReason | None = Field(
        None,
        description='Why a `failure` failed. Absent for a success.',
        examples=['permission_denied'],
    )
    context: AuditContextDto


class AuditFacetsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    actions: list[str] = Field(
        ...,
        description='The distinct actions in the window, up to 200.',
        examples=[['scopes.deploy']],
    )
    action_summaries: list[AuditActionSummaryDto] = Field(
        ...,
        alias='actionSummaries',
        description='The summary of each action in `actions` whose events recorded one, to show in place of the action id.',
    )
    actors: list[AuditActorDto] = Field(
        ...,
        description='The distinct actors in the window, up to 200, each with the name it had at its latest event.',
    )


class BatchCreateCustomContextItemRelationsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    relations: list[CreateCustomContextItemRelationDto] = Field(
        ...,
        description='Relations to upsert. Idempotent by (fromUid, toUid, relationType); re-sending replaces edgeProperties.',
    )


class BatchCreateCustomContextItemRelationsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    relations: list[CustomContextItemRelationResponseDto] = Field(
        ..., description='The relations created or updated, in request order.'
    )
    upserted_count: int = Field(
        ...,
        alias='upsertedCount',
        description='Number of relations created or updated by the batch.',
        examples=[12],
    )


class BatchCreateCustomContextItemsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_items: list[CreatedCustomContextItemResponseDto] = Field(
        ...,
        alias='contextItems',
        description='Custom context items created or updated by the batch.',
    )


class BatchDeleteCustomContextItemsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    validate_only: bool | None = Field(
        None,
        alias='validateOnly',
        description='Return matching UIDs without deleting anything. Defaults to false.',
    )
    collection_id: str | None = Field(
        None,
        alias='collectionId',
        description='Narrow to one collection inside the source. Omit to target the whole source.',
        examples=['contracts'],
    )
    external_id: str | None = Field(
        None,
        alias='externalId',
        description='Narrow to one entity inside the collection. Requires `collectionId`.',
        examples=['contract-123'],
    )
    kind: CustomContextItemKind | None = Field(
        None,
        description='Which kind of item to delete at the selected path, for a non-cascade delete. An entity and its `entity_samples` share a path, so this disambiguates them. Defaults to the metadata item at the selected level (`source`/`collection`/`entity`). Must match the selector depth. Ignored when `cascade` is true.',
        examples=['entity'],
    )
    cascade: bool | None = Field(
        False, description='Delete descendants of the targeted node. Defaults to false.'
    )
    cursor: str | None = Field(
        None,
        description='Continuation cursor from a previous response `nextCursor`. Pass it to delete the next batch when a prior call was truncated.',
    )


class BatchDeleteCustomContextItemsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_items: list[CustomItemUidDto] | None = Field(
        None, alias='contextItems', description='Items matched on this page.'
    )
    validate_only: bool | None = Field(
        None, alias='validateOnly', description='True if this request only previewed the selection.'
    )
    deleted_count: int = Field(
        ...,
        alias='deletedCount',
        description='Number of custom context items deleted by this request.',
        examples=[8],
    )
    truncated: bool = Field(
        ...,
        description='True when more matching items were ahead of this batch; call again with `nextCursor` to continue the sweep.',
        examples=[False],
    )
    next_cursor: str | None = Field(
        ...,
        alias='nextCursor',
        description='Continuation cursor; pass as `cursor` to delete the next batch. `null` means no more matching items were ahead of the cursor at scan time. This is a forward pass, not a snapshot: items added, or recreated with a lower id, during the sweep are not guaranteed to be included — run a fresh pass (no cursor) to catch them.',
        examples=[None],
    )


class BatchUpdatedCustomItemsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    affected_count: int = Field(..., alias='affectedCount', description='Number of rows affected.')
    context_items: list[CustomItemUidDto] = Field(
        ..., alias='contextItems', description='Updated custom item UIDs in request order.'
    )


class BulkFinalizeItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    upload_id: str = Field(
        ...,
        alias='uploadId',
        description='Upload id returned by `uploadUrl` / `uploadUrls`.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    file_name: str = Field(
        ...,
        alias='fileName',
        description='File name returned alongside the upload id.',
        examples=['Q3-churn-report.pdf'],
    )
    folder_path: str | None = Field(
        None,
        alias='folderPath',
        description='Root-relative folder path for this upload (for example `reports/2026`). Omit to store at the Files root. To reuse a folder created by an upload, pass its `folderPath`.',
        examples=['reports/2026/Q3'],
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage this file. Applies only when the file is first created; omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the file has no owner.',
    )


class BulkUploadFromUrlItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: str | None = Field(
        None,
        description='Source URL to fetch.',
        examples=['https://example.com/reports/Q3-churn-report.pdf'],
    )
    file_name: str | None = Field(
        None,
        alias='fileName',
        description='Override file name. Inferred from the URL path when omitted.',
        examples=['Q3-churn-report.pdf'],
    )
    folder_path: str | None = Field(
        None,
        alias='folderPath',
        description='Root-relative folder path for this upload (for example `reports/2026`). Omit to store at the Files root. To reuse a folder created by an upload, pass its `folderPath`.',
        examples=['reports/2026/Q3'],
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage this file. Applies only when the file is first created; omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the file has no owner.',
    )


class BulkUploadFromUrlsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    urls: list[BulkUploadFromUrlItemDto] = Field(
        ..., description='URLs to fetch and upload. Max 100 per request.'
    )


class BulkUploadUrlsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uploaded: list[UploadUrlResponseDto] = Field(
        ..., description='Presigned upload slots for every file that passed validation.'
    )
    failed: list[FailedUploadUrlDto] = Field(
        ...,
        description='Per-item failures (bad MIME type, oversize, etc). Empty when every file succeeded.',
    )


class ClassificationFindingDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    info_type: str = Field(
        ..., alias='infoType', description='Google DLP detector name.', examples=['EMAIL_ADDRESS']
    )
    likelihood: str = Field(..., description='Detection confidence.', examples=['LIKELY'])
    sensitivity: ClassificationSensitivity
    locator: str = Field(
        ...,
        description='Field or source-part location. Contains no matched text.',
        examples=['/body'],
    )
    byte_offset: int | None = Field(
        None, alias='byteOffset', description='UTF-8 byte offset within the field.'
    )
    byte_length: int | None = Field(
        None, alias='byteLength', description='Length of the match in UTF-8 bytes.'
    )
    email_domain: str | None = Field(
        None,
        alias='emailDomain',
        description='Normalized email domain; the address is never included.',
        examples=['example.com'],
    )
    email_domain_relation: EmailDomainRelation | None = Field(None, alias='emailDomainRelation')
    stale: bool | None = Field(
        None, description='An earlier finding retained because a later inspection was incomplete.'
    )


class ConnectionCompletionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    setup_complete: bool | None = Field(
        None,
        alias='setupComplete',
        description='Whether the connection passed validation and has all required settings and workspace access. Omitted when adding a separate authentication.',
    )
    mining_ready: bool | None = Field(
        None,
        alias='miningReady',
        description='Whether the connection is configured for Context mining. Personal connections are never eligible. Check discovery results separately.',
    )
    remaining_steps: list[ConnectionSetupStepDto] | None = Field(
        None,
        alias='remainingSteps',
        description='Required steps in order. Saving credentials alone may leave workspace setup incomplete.',
    )
    success: Success
    connection_id: UUID = Field(..., alias='connectionId')
    is_new: bool = Field(..., alias='isNew')
    connection_mode: ConnectionMode = Field(..., alias='connectionMode')
    category: str | None = Field(
        None,
        description='The platform key; absent when the method was added as an auth of a saved connection.',
    )
    auth_id: UUID | None = Field(
        None,
        alias='authId',
        description='The added auth, when the method was added to a saved connection.',
    )
    method: str = Field(..., description='The auth method the connection was completed with.')
    validation: dict[str, Any] | None = Field(
        None,
        description='The shared connection validation result, when the completion validated posted inputs.',
    )
    validation_failed: bool | None = Field(None, alias='validationFailed')
    warnings: list[str] | None = Field(
        None, description='Non-blocking warnings from the validation.'
    )


class ContextItemAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: ContextItemVisibility
    group_permissions: dict[str, ContextItemGroupPermissionDto] = Field(
        ..., alias='groupPermissions', description='Permissions by group id.'
    )
    shared_with: list[ContextItemSharedUserDto] = Field(..., alias='sharedWith')
    owner_user_id: str | None = Field(
        ...,
        alias='ownerUserId',
        description='Null for an item created before items had owners; the first access change sets it.',
    )
    owner_email: str | None = Field(..., alias='ownerEmail')
    hides_direct_grants: bool = Field(
        ...,
        alias='hidesDirectGrants',
        description='True when some users have access through direct grants this configuration does not show. Saving it removes their access.',
    )


class ContextItemAccessResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str = Field(..., description='UUID of the context item.')
    access: ContextItemAccessDto
    can_manage: bool = Field(
        ...,
        alias='canManage',
        description='Whether the caller can edit, delete and change access to the item.',
    )


class ConversationMessageDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    type: ConversationMessageType = Field(
        ...,
        description='Message role. `human` and `ai` cover the user-visible turns; `system`, `tool`, and `unknown` are surfaced for completeness.',
        examples=['human'],
    )
    content: str = Field(
        ...,
        description='Text of the message. Tool calls an AI turn made are listed separately in `toolCalls`.',
        examples=['Run the churn analysis for last 30 days.'],
    )
    id: str | None = Field(
        None,
        description='Stable identifier for this message turn, when available.',
        examples=['msg_01HF8X3Z2K8E0'],
    )
    tool_calls: list[Any] | None = Field(
        None,
        alias='toolCalls',
        description='Tool invocations emitted by this message (AI turns). Shape mirrors the LangChain tool-call envelope.',
    )
    tool_call_id: str | None = Field(
        None,
        alias='toolCallId',
        description='Tool call id this message responds to (for `tool` turns).',
    )


class CreateCustomContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: CustomContextItemKind = Field(
        ..., description='Shape of custom context item to create.', examples=['entity']
    )
    source_id: str = Field(
        ...,
        alias='sourceId',
        description='Stable identifier for the customer-defined source.',
        examples=['billing-db'],
    )
    source_name: str | None = Field(
        None,
        alias='sourceName',
        description='Display name for the customer-defined source.',
        examples=['Billing database'],
    )
    collection_id: str | None = Field(
        None,
        alias='collectionId',
        description='Stable identifier for the collection inside the source.',
        examples=['contracts'],
    )
    collection_name: str | None = Field(
        None,
        alias='collectionName',
        description='Display name for the collection.',
        examples=['Contracts'],
    )
    external_id: str | None = Field(
        None,
        alias='externalId',
        description='Stable identifier for the entity inside the collection.',
        examples=['contract-123'],
    )
    field_name: str | None = Field(
        None,
        alias='fieldName',
        description='Field name for field-level custom context.',
        examples=['renewalDate'],
    )
    name: str | None = Field(
        None, description='Display name for the item.', examples=['Acme renewal contract']
    )
    entity_type: str | None = Field(
        None,
        alias='entityType',
        description='Customer-defined entity or field type.',
        examples=['contract'],
    )
    description: str | None = Field(
        None,
        description='Human-readable description. A non-blank description is kept, trimmed of surrounding whitespace; omit it or send a blank one and Modus generates one.',
        examples=['Enterprise contract renewal metadata from the internal billing system.'],
    )
    content: dict[str, Any] | None = Field(
        None,
        description='Main textual or structured content for the custom item. Long text or structured bodies are also split into searchable excerpts asynchronously.',
    )
    url: str | None = Field(
        None,
        description='Customer-facing URL for the source object, when available.',
        examples=['https://internal.example.com/contracts/contract-123'],
    )
    attributes: list[CustomAttributeDto] | None = Field(
        None, description='Structured attributes for entity-level custom context.'
    )
    data_type: str | None = Field(
        None,
        alias='dataType',
        description='Field data type for field-level custom context.',
        examples=['timestamp'],
    )
    value: dict[str, Any] | None = Field(
        None, description='Representative value for field-level custom context.'
    )
    samples: list[dict[str, Any]] | None = Field(
        None, description='Representative samples for entity sample context.'
    )
    raw: dict[str, Any] | None = Field(
        None,
        description='Customer-specific fields that should be retained but are not part of the normalized contract.',
    )
    topics: list[str] | None = Field(
        None, description='Topic tags for filtering.', examples=[['billing', 'renewals']]
    )
    idempotency_key: str | None = Field(
        None,
        alias='idempotencyKey',
        description='Optional stable key used to make single-item creates idempotent.',
        examples=['billing-db/contracts/contract-123'],
    )
    access: AccessPolicyDto | None = None


class CreateDashboardAlertDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tile_id: str = Field(..., alias='tileId')
    name: str
    operator: DashboardAlertOperator
    threshold: float
    schedule: DashboardAlertScheduleDto
    recipient_user_ids: list[str] = Field(..., alias='recipientUserIds')


class CreateDashboardElementDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expected_revision: int = Field(
        ...,
        alias='expectedRevision',
        description='Draft revision the change is based on; a stale value is rejected with 409.',
        ge=1,
    )
    tab_id: str | None = Field(
        None,
        alias='tabId',
        description='Destination tab id. Defaults to the first tab.',
        max_length=100,
    )
    kind: DashboardElementKind = Field(
        ..., description='Element to create: a chart, KPI, table or markdown tile, or a filter.'
    )
    title: str = Field(
        ...,
        description='Title shown on the element. Must contain a non-whitespace character.',
        max_length=500,
        min_length=1,
    )
    layout: DashboardElementLayoutDto = Field(..., description='Grid position of the new element.')


class CreateDocumentDraftDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str | None = None
    description: str | None = None
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage the item. Omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the item has no owner.',
    )
    request_id: UUID = Field(..., alias='requestId')
    kind: DocumentArtifactKind
    folder_id: UUID | None = Field(None, alias='folderId')


class CreateLinkDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: str = Field(
        ...,
        description='URL to extract content from. Invoked via Tavily.',
        examples=['https://example.com/blog/post'],
    )
    title: str | None = Field(
        None,
        description='Optional title override. When omitted, Tavily-derived metadata or the URL hostname is used.',
        examples=['Example blog post'],
    )
    is_crawl: bool | None = Field(
        False,
        alias='isCrawl',
        description='When true, runs a web search for the supplied URL and stores up to `pageLimit` results, which may come from other sites. It does not crawl the site’s pages.',
        examples=[False],
    )
    page_limit: int | None = Field(
        None,
        alias='pageLimit',
        description='Maximum number of search results to store when `isCrawl` is true. Ignored otherwise.',
        examples=[10],
        ge=1,
        le=200,
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage the item. Omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the item has no owner.',
    )


class CreateManagedTableDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope_id: int = Field(
        ...,
        alias='scopeId',
        description='Numeric ID of the published scope whose tool settings apply.',
        ge=1,
        le=2147483647,
    )
    name: str = Field(
        ...,
        description='Display name. Its normalized SQL name must be unique in the organization.',
        examples=['Renewal tracker'],
        max_length=200,
        min_length=1,
    )
    sql: str = Field(
        ...,
        description='Define the columns of an empty table with CREATE TABLE. Use the display name in lowercase with underscores.',
        examples=['CREATE TABLE "renewal_tracker" (customer_id VARCHAR NOT NULL, renewal_date DATE)'],
        max_length=32768,
        min_length=1,
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage the table. By default, everyone in the organization can view the table.',
    )


class CreateNoteDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str = Field(
        ...,
        description='Display title for the note. Used in the SPA list and as the s3 object filename.',
        examples=['Q3 churn analysis'],
    )
    content: str = Field(
        ...,
        description='Note body — markdown text. Stored in tenant S3 + context_items.',
        examples=['## Findings\n\nChurn rate increased 2.3% MoM.'],
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage the item. Omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the item has no owner.',
    )


class CreateOrgLearningDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage the item. Omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the item has no owner.',
    )
    learning_type: OrgLearningType = Field(..., alias='learningType')
    text: str
    term: str | None = None


class CreateSavedQueryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ..., description='Display name for the saved query.', examples=['Top customers Q3']
    )
    query: str | None = Field(
        None,
        description='SQL text. Stored in tenant S3 + context_items. May be omitted or empty when creating a placeholder saved query.',
        examples=['SELECT customer_id, SUM(amount) FROM orders GROUP BY 1 ORDER BY 2 DESC LIMIT 10'],
    )
    connection_id: str = Field(
        ...,
        alias='connectionId',
        description='Data connection id this query targets. Must reference an existing integration connection in the org.',
        examples=['00000000-0000-4000-a000-000000000111'],
    )
    description: str | None = Field(
        None,
        description='Optional one-line description shown in the SPA list.',
        examples=['Quarterly cohort by amount.'],
    )
    path: list[str] | None = Field(
        None,
        description='Optional hierarchical path identifying the data scope (e.g. `["database", "schema"]` for Snowflake; `["dataset"]` for BigQuery).',
        examples=[['my_dataset']],
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage the item. Omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the item has no owner.',
    )


class CreateScopeAccessRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    duration_minutes: int | None = Field(
        None,
        alias='durationMinutes',
        description='Access duration in minutes, starting on approval. Omit or use null for permanent access.',
        ge=1,
        le=525600,
    )
    permission: ScopeAccessPermission = Field(
        ..., description='Access requested from the scope owner.'
    )
    message: str | None = Field(
        None,
        description='Optional reason for the request, included in the owner’s email.',
        max_length=1000,
    )


class CreateScopeCustomContentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: CustomContextItemKind = Field(
        ..., description='Shape of custom context item to create.', examples=['entity']
    )
    source_id: str = Field(
        ...,
        alias='sourceId',
        description='Stable identifier for the customer-defined source.',
        examples=['billing-db'],
    )
    source_name: str | None = Field(
        None,
        alias='sourceName',
        description='Display name for the customer-defined source.',
        examples=['Billing database'],
    )
    collection_id: str | None = Field(
        None,
        alias='collectionId',
        description='Stable identifier for the collection inside the source.',
        examples=['contracts'],
    )
    collection_name: str | None = Field(
        None,
        alias='collectionName',
        description='Display name for the collection.',
        examples=['Contracts'],
    )
    external_id: str | None = Field(
        None,
        alias='externalId',
        description='Stable identifier for the entity inside the collection.',
        examples=['contract-123'],
    )
    field_name: str | None = Field(
        None,
        alias='fieldName',
        description='Field name for field-level custom context.',
        examples=['renewalDate'],
    )
    name: str | None = Field(
        None, description='Display name for the item.', examples=['Acme renewal contract']
    )
    entity_type: str | None = Field(
        None,
        alias='entityType',
        description='Customer-defined entity or field type.',
        examples=['contract'],
    )
    description: str | None = Field(
        None,
        description='Human-readable description. A non-blank description is kept, trimmed of surrounding whitespace; omit it or send a blank one and Modus generates one.',
        examples=['Enterprise contract renewal metadata from the internal billing system.'],
    )
    content: dict[str, Any] | None = Field(
        None,
        description='Main textual or structured content for the custom item. Long text or structured bodies are also split into searchable excerpts asynchronously.',
    )
    url: str | None = Field(
        None,
        description='Customer-facing URL for the source object, when available.',
        examples=['https://internal.example.com/contracts/contract-123'],
    )
    attributes: list[CustomAttributeDto] | None = Field(
        None, description='Structured attributes for entity-level custom context.'
    )
    data_type: str | None = Field(
        None,
        alias='dataType',
        description='Field data type for field-level custom context.',
        examples=['timestamp'],
    )
    value: dict[str, Any] | None = Field(
        None, description='Representative value for field-level custom context.'
    )
    samples: list[dict[str, Any]] | None = Field(
        None, description='Representative samples for entity sample context.'
    )
    raw: dict[str, Any] | None = Field(
        None,
        description='Customer-specific fields that should be retained but are not part of the normalized contract.',
    )
    topics: list[str] | None = Field(
        None, description='Topic tags for filtering.', examples=[['billing', 'renewals']]
    )
    access: AccessPolicyDto | None = None


class CreateScopeUserContentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: ScopeUserContentKind = Field(
        ..., description='Kind to create. Supply only the matching payload field.'
    )
    note: CreateNoteDto | None = Field(
        None, description='Note title, markdown body and optional access.'
    )
    link: CreateLinkDto | None = Field(
        None, description='Link URL, extraction options and optional access.'
    )
    saved_query: CreateSavedQueryDto | None = Field(
        None, alias='savedQuery', description='Saved query and its authorized data connection.'
    )
    file_upload: UploadFromUrlDto | None = Field(
        None,
        alias='fileUpload',
        description='File URL, destination folder and optional access. Processing continues asynchronously.',
    )


class CustomDeletionResultDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    validate_only: bool = Field(
        ..., alias='validateOnly', description='True when the request only previewed the selection.'
    )
    context_items: list[CustomItemUidDto] = Field(
        ...,
        alias='contextItems',
        description='Custom items selected for deletion, excluding generated excerpts.',
    )
    affected_count: int = Field(
        ...,
        alias='affectedCount',
        description='Number of custom items selected in a preview or deleted on execution.',
    )


class CustomPatchDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    patch: UpdateCustomContextItemDto


class DashboardAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: DashboardVisibility = Field(
        ...,
        description='custom: owner, groups and individuals together; shared: owner and groups; private: owner and individuals.',
    )
    group_permissions: dict[str, DashboardGroupPermissionDto] = Field(
        ...,
        alias='groupPermissions',
        description='Group id to permissions. Applies in custom and shared modes.',
    )
    shared_with: list[DashboardSharedUserDto] = Field(
        ...,
        alias='sharedWith',
        description='Individual grants. Applies in custom and private modes.',
    )


class DashboardAccessResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: DashboardVisibility
    group_permissions: dict[str, DashboardGroupPermissionDto] = Field(
        ..., alias='groupPermissions', description='Permissions by group id.'
    )
    shared_with: list[DashboardSharedUserDto] = Field(..., alias='sharedWith')
    owner_user_id: str = Field(..., alias='ownerUserId')
    owner_email: str | None = Field(..., alias='ownerEmail')


class DashboardChartConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="allow")
    bar_labels: dict[str, Any] | None = Field(
        None,
        alias='barLabels',
        description='Bar labels: values and totals booleans, format (number/currency/percent), decimalPlaces (0–20), currency (three-letter code), notation (standard/compact), color (hex). Totals include visible series in each signed stack.',
    )
    type: str = Field(
        ..., description='Any Chart.js chart type registered by the renderer.', min_length=1
    )
    label_column: str = Field(..., alias='labelColumn', max_length=500, min_length=1)
    datasets: list[DashboardChartDatasetDto] = Field(
        ...,
        description='Chart.js datasets. valueColumn maps SQL results to data; all other Chart.js dataset settings pass through.',
        min_length=1,
    )
    options: dict[str, Any] | None = Field(
        None, description='Full JSON-serializable Chart.js options object.'
    )


class DashboardElementsListResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tabs: list[DashboardTabDto] | None = Field(
        None, description='Ordered tabs with their tile and filter assignments.'
    )
    dashboard_id: str = Field(..., alias='dashboardId')
    draft_revision: int = Field(
        ...,
        alias='draftRevision',
        description='Current draft revision; pass it as expectedRevision on the next write.',
    )
    elements: list[DashboardElementSummaryDto]


class DashboardFilterDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    label: str
    type: DashboardFilterValueType
    required: bool
    quotation: DashboardQuotationStyle | None = None
    regex: str | None = None
    default_value: str | float | bool | list[str | float] | dict[str, Any] | None = Field(
        None,
        alias='defaultValue',
        description='Default filter value; a { start, end } object for date and datetime ranges.',
    )


class DashboardHistoryEntryResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    version: int | None
    kind: DashboardVersionKind
    created_at: AwareDatetime = Field(..., alias='createdAt')
    created_by: str = Field(..., alias='createdBy')
    pin_name: str | None = Field(..., alias='pinName')


class DashboardManagedTableReferenceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    table_id: UUID = Field(..., alias='tableId', description='Managed table ID.')
    scope_id: int = Field(
        ...,
        alias='scopeId',
        description='Published scope in which the dashboard viewer queries the table.',
        ge=1,
        le=2147483647,
    )
    join_tables: list[ManagedTableJoinDto] | None = Field(
        None,
        alias='joinTables',
        description='Additional managed tables available to the same query in this scope.',
        max_length=7,
    )


class DashboardSelectedVersionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str | None = Field(..., description='Null for the draft.')
    version_number: int | None = Field(..., alias='versionNumber', description='Null for the draft.')
    created_by_user_id: str = Field(..., alias='createdByUserId')
    created_at: str = Field(..., alias='createdAt', examples=['2026-09-16T10:00:00.000Z'])
    access: DashboardAccessResponseDto


class DashboardSummaryResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    total_items: int | None = Field(None, alias='totalItems')
    verified_count: int | None = Field(None, alias='verifiedCount')
    pending_count: int | None = Field(None, alias='pendingCount')
    integrations_connected: int | None = Field(None, alias='integrationsConnected')
    entity_count: int | None = Field(None, alias='entityCount')
    topic_count: int | None = Field(None, alias='topicCount')
    topics: list[TopicCountDto] | None = None
    sunburst_chart_data: dict[str, Any] | None = Field(None, alias='sunburstChartData')
    sunburst_mode: SunburstMode | None = Field(None, alias='sunburstMode')
    sunburst_buckets: list[dict[str, Any]] | None = Field(
        None,
        alias='sunburstBuckets',
        description='Only with `includeSunburstBuckets`, or in the sunburst section.',
    )
    sunburst_connection_meta: dict[str, Any] | None = Field(None, alias='sunburstConnectionMeta')


class DashboardTileDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    title: str
    kind: DashboardTileKind
    connection_id: str | None = Field(None, alias='connectionId')
    managed_table: DashboardManagedTableReferenceDto | None = Field(None, alias='managedTable')
    sql: str | None = None
    config: dict[str, Any]


class DashboardVersionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    dashboard_uid: str = Field(..., alias='dashboardUid')
    version_number: int | None = Field(
        ...,
        alias='versionNumber',
        description='Sequential number for published versions; null for draft snapshots.',
    )
    kind: DashboardVersionKind
    title: str
    description: str
    access: DashboardAccessResponseDto
    definition: dict[str, Any] = Field(
        ..., description='The definition as stored for this version.'
    )
    created_by_user_id: str = Field(..., alias='createdByUserId')
    created_at: str = Field(..., alias='createdAt', examples=['2026-09-16T10:00:00.000Z'])


class DataClassificationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    version: DataClassificationVersion
    status: DataClassificationStatus = Field(
        ...,
        description='Coverage of the available content. Sampled results cannot prove the absence of sensitive data.',
    )
    findings: list[ClassificationFindingDto]
    sensitive_info_types: list[str] = Field(..., alias='sensitiveInfoTypes')
    flagged_info_types: list[str] = Field(..., alias='flaggedInfoTypes')
    inspected_bytes: int = Field(..., alias='inspectedBytes')
    sampled_values: int = Field(..., alias='sampledValues')
    findings_truncated: bool = Field(..., alias='findingsTruncated')
    inspected_at: AwareDatetime = Field(..., alias='inspectedAt')
    policy_hash: str = Field(
        ...,
        alias='policyHash',
        description='Fingerprint of the organization domain policy used for the findings.',
    )


class DirectoryGroupDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    external_id: str = Field(..., alias='externalId')
    display_name: str = Field(..., alias='displayName')
    description: str | None
    member_count_direct: int | None = Field(..., alias='memberCountDirect')
    member_count_total: int | None = Field(..., alias='memberCountTotal')
    in_use: bool = Field(..., alias='inUse')
    member_group_uid: str | None = Field(..., alias='memberGroupUid')
    members_sync_status: DirectoryGroupMembersSyncStatusValue = Field(
        ..., alias='membersSyncStatus'
    )
    pending_first_sync: bool = Field(
        ...,
        alias='pendingFirstSync',
        description='True when the group is in use but its first members sync has not landed yet.',
    )
    deleted_in_directory_at: str | None = Field(..., alias='deletedInDirectoryAt')
    members_unmatched_count: int = Field(..., alias='membersUnmatchedCount')
    members_sync_error: str | None = Field(
        ...,
        alias='membersSyncError',
        description='Raw provider or guard message from the last failed members walk, for display beside a `membersSyncStatus: errored` badge. Null when nothing failed AND when the caller lacks `users:write` — this endpoint is reachable with narrower scopes, which do not entitle the caller to internal diagnostics. Never infer the error state from this field; use `membersSyncStatus`.',
    )
    members_synced_at: str | None = Field(
        ...,
        alias='membersSyncedAt',
        description='When the last SUCCESSFUL members walk landed. Null when one never has.',
    )


class DirectorySyncOverviewResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    enabled: bool
    provider: str | None = None
    status: DirectorySyncStatusValue | None = None
    groups_discovered: int | None = Field(None, alias='groupsDiscovered')
    sync_in_flight: bool | None = Field(None, alias='syncInFlight')
    can_retry: bool | None = Field(None, alias='canRetry')


class DiscoverResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tools: list[McpToolDefinitionDto] = Field(
        ..., description='Tool definitions advertised by the MCP server.'
    )


class EditCountsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    users: list[EditorCountDto]


class EmailAddressDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    address: str = Field(
        ...,
        description='Mail sent to this address starts the Workflow.',
        examples=['invoice-intake.k7m2q9x4p8vd@in.notifications.getmodus.com'],
    )
    label: str = Field(
        ...,
        description='The readable part of the address, from the Workflow name when the address was made.',
        examples=['invoice-intake'],
    )
    status: WorkflowEmailAddressStatus = Field(
        ..., description='`disabled` addresses drop all mail until turned on.'
    )
    created_at: AwareDatetime = Field(..., alias='createdAt')
    previous: PreviousEmailAddressDto | None = Field(
        ..., description='The rotated-out address while it still works.'
    )


class EraLoadResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    status: TestEnvironmentLoadStatus
    connections: int = Field(..., description='Connections the dataset load created.')


class EvaluationCadenceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    frequency: EvaluationCadenceFrequency | None = Field(None, description='Schedule frequency')
    time_of_day: str | None = Field(
        None, alias='timeOfDay', description='Time of day in HH:MM format', examples=['09:00']
    )
    timezone: str | None = Field(None, description='IANA timezone', examples=['America/New_York'])
    weekdays: list[str] | None = Field(
        None, description='Days of week for weekly frequency', examples=[['MONDAY', 'WEDNESDAY']]
    )
    day_of_month: int | None = Field(
        None, alias='dayOfMonth', description='Day of month for monthly frequency', ge=1, le=31
    )
    cron_expression: str | None = Field(
        None,
        alias='cronExpression',
        description='Cron expression for custom frequency',
        examples=['0 9 * * 1-5'],
    )


class EvaluationChannelsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    email: bool = Field(..., description='Enable email notifications')
    slack: EvaluationSlackChannelDto | None = Field(
        None, description='Slack notification configuration'
    )


class EvaluationNotificationsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    recipients: list[EvaluationRecipientDto] = Field(..., description='Notification recipients')
    channels: EvaluationChannelsDto = Field(..., description='Notification channels')


class EvaluationRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Run ID')
    skill_id: int = Field(..., alias='skillId', description='Scope ID')
    trigger: EvaluationRunTrigger = Field(..., description='How the run was triggered')
    status: EvaluationRunStatus = Field(..., description='Run status')
    started_at: AwareDatetime = Field(..., alias='startedAt', description='When the run started')
    finished_at: AwareDatetime | None = Field(
        None, alias='finishedAt', description='When the run finished'
    )
    total_cases: int = Field(
        ..., alias='totalCases', description='Total number of evaluation cases'
    )
    passed_cases: int = Field(..., alias='passedCases', description='Number of passed cases')
    failed_cases: int = Field(..., alias='failedCases', description='Number of failed cases')
    avg_score: float | None = Field(None, alias='avgScore', description='Average score (0-100)')
    is_regression: bool = Field(
        ..., alias='isRegression', description='Whether this run detected a regression'
    )
    judge_model: str | None = Field(None, alias='judgeModel', description='Judge model used')
    error_message: str | None = Field(
        None, alias='errorMessage', description='Error message if failed'
    )
    triggered_by_user_id: str | None = Field(
        None,
        alias='triggeredByUserId',
        description='The user, or service account (sat_…), that started a manual run, or the scope owner a scheduled run ran as. Null when the run recorded nobody.',
    )


class ExecuteDashboardTileDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    draft_revision: int | None = Field(None, alias='draftRevision')
    tile_id: str = Field(..., alias='tileId')
    filters: dict[str, Any]
    execution_id: str | None = Field(None, alias='executionId')
    skip_cache: bool | None = Field(None, alias='skipCache')
    refresh_cache: bool | None = Field(None, alias='refreshCache')
    view: DashboardView | None = None
    connection_id: str | None = Field(None, alias='connectionId')
    managed_table: DashboardManagedTableReferenceDto | None = Field(None, alias='managedTable')
    sql: str | None = None
    timeout_ms: int | None = Field(None, alias='timeoutMs')
    version_id: str | None = Field(None, alias='versionId')


class FileUploadResourceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    in_scope: bool | None = Field(
        None, alias='inScope', description='Whether the supplied scope selects the created item.'
    )
    id: str = Field(
        ...,
        description="The upload's id, the same value as `uploadId`; the audit log names the upload by it.",
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    upload_id: str = Field(
        ...,
        alias='uploadId',
        description='Upload id — same value returned by `uploadUrl`/`uploadUrls`.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    status: FileUploadResourceStatus = Field(
        ..., description='Current processing status.', examples=['ready']
    )
    file_name: str | None = Field(None, alias='fileName', examples=['Q3-churn-report.pdf'])
    folder_path: str | None = Field(
        None,
        alias='folderPath',
        description='Relative folder path within Files. Null at the Files root.',
        examples=['reports/2026/Q3'],
    )
    content_type: str | None = Field(None, alias='contentType', examples=['application/pdf'])
    file_size: int | None = Field(None, alias='fileSize', examples=[1048576])
    s3_key: str | None = Field(
        None, alias='s3Key', examples=['context_uploads/7a3f9d2c.../Q3-churn-report.pdf']
    )
    created_at: str | None = Field(None, alias='createdAt', examples=['2026-08-12T14:00:00.000Z'])
    summary: str | None = Field(
        None, description='Generated summary once parsing completes. Null until then.'
    )
    parsed: bool | None = Field(
        None, description='Whether the file was successfully parsed. Null while pending/processing.'
    )
    document_count: int | None = Field(None, alias='documentCount', examples=[1])
    error_message: str | None = Field(
        None, alias='errorMessage', description='Populated when `status` is `failed`.'
    )


class FilterCountsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: Success
    context_type_counts: list[ContextTypeFacetCountDto] | None = Field(
        None, alias='contextTypeCounts'
    )
    generic_entity_type_counts: list[GenericEntityTypeFacetCountDto] | None = Field(
        None, alias='genericEntityTypeCounts'
    )
    data_asset_counts: dict[str, Any] = Field(..., alias='dataAssetCounts')
    verification_status_counts: dict[str, int] | None = Field(
        None, alias='verificationStatusCounts'
    )
    update_source_counts: dict[str, int] | None = Field(None, alias='updateSourceCounts')
    topic_counts: dict[str, int] | None = Field(None, alias='topicCounts')
    total_unique_topics: int | None = Field(None, alias='totalUniqueTopics')
    topic_total_count: int | None = Field(None, alias='topicTotalCount')
    sensitive_info_type_counts: dict[str, int] | None = Field(None, alias='sensitiveInfoTypeCounts')
    sensitivity_level_counts: dict[str, int] | None = Field(None, alias='sensitivityLevelCounts')
    total_unique_sensitive_info_types: (
        int | None
    ) = Field(None, alias='totalUniqueSensitiveInfoTypes')
    sensitive_info_type_total_count: int | None = Field(None, alias='sensitiveInfoTypeTotalCount')
    source_kind_counts: SourceKindCountsDto | None = Field(
        None,
        alias='sourceKindCounts',
        description='Item count per source kind, counted under every filter but dataAssets and sourceKinds.',
    )


class FinalizeUploadDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str = Field(
        ...,
        alias='fileName',
        description='File name returned by `uploadUrl`, used to locate the uploaded object.',
        examples=['Q3-churn-report.pdf'],
    )
    folder_path: str | None = Field(
        None,
        alias='folderPath',
        description='Root-relative folder path for this upload (for example `reports/2026`). Omit to store at the Files root. To reuse a folder created by an upload, pass its `folderPath`.',
        examples=['reports/2026/Q3'],
    )
    access: UpdateContextItemAccessDto | None = Field(
        None,
        description='Who can view and manage this file. Applies only when the file is first created; omit to share it with everyone in the organization, with you as owner. A service-account token cannot set it (403); without it, the file has no owner.',
    )


class GroupAccessEntryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    group_id: str
    level: SensitivityLevel
    updated_at: str


class GroupAccessItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    group_id: str = Field(..., min_length=1)
    level: SensitivityLevel


class GroupAccessResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    entries: list[GroupAccessEntryDto]


class HttpIngestedDataRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    type: Literal['http'] = Field(..., examples=['http'])
    uri: str = Field(
        ...,
        description='Request URI exactly as sent.',
        examples=['https://api.example.com/v1/orders?status=open'],
    )
    method: str = Field(..., description='HTTP method exactly as sent.', examples=['GET'])
    body: str | None = Field(
        None,
        description='Request body exactly as sent. An omitted body is stored as an empty string, so both spellings of a bodiless request share one checksum.',
        examples=['{"status":"open"}'],
    )


class InboundEmailDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID
    received_at: AwareDatetime = Field(..., alias='receivedAt')
    from_: str = Field(..., alias='from', description='Sender address.')
    subject: str
    status: InboundEmailStatus
    reason: str | None = Field(
        ...,
        description='Why the email started no run, or started one with a caveat: one of sender_not_allowed, no_allowed_senders, auth_failed, rate_limited, not_deployed, workflow_disabled, no_owner, owner_not_allowed, auto_reply, run_start_failed, processing_failed, attachments_skipped, forwarding_confirmation, email_trigger_unavailable. A newer release may add codes, so show an unknown one generically.',
    )
    run_workflow_id: str | None = Field(
        None, alias='runWorkflowId', description='Workflow id of the run this email started.'
    )
    via_previous_address: bool = Field(
        ...,
        alias='viaPreviousAddress',
        description='The email reached the previous address during its grace period.',
    )
    forwarding_confirmation_code: (
        str | None
    ) = (
        Field(None, alias='forwardingConfirmationCode', description='The code from a mail provider forwarding confirmation email.')
    )
    skipped_attachment_count: int | None = Field(
        None,
        alias='skippedAttachmentCount',
        description='Attachments left out of the run for exceeding the size limits.',
    )


class InfoTypeDetailDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    info_type: str
    count: int
    default_level: SensitivityLevel = Field(..., alias='defaultLevel')


class IngestedDataResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    status: int | None = Field(
        None,
        description='HTTP status returned by the source endpoint.',
        examples=[200],
        ge=100,
        le=599,
    )
    format: IngestedDataResponseFormat = Field(..., examples=['json'])
    content: str = Field(
        ...,
        description='Response content exactly as received, including an empty response.',
        examples=['{"orders":[]}'],
    )


class ListAgentInterfacesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    interfaces: list[AgentInterfaceDto] = Field(
        ..., description='All interfaces attached to the workflow (in creation order).'
    )


class ListAuditEventsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    audit_events: list[AuditEventDto] = Field(
        ..., alias='auditEvents', description='One page of audit events.'
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` on the last page. Pass as `pageToken`, with the same filters and `orderBy`.',
    )


class ListDashboardVersionsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    versions: list[DashboardVersionDto] = Field(
        ...,
        description='Published versions only, newest first, each with its full definition; not paginated.',
    )


class ListDirectoryGroupsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    groups: list[DirectoryGroupDto]
    next_cursor: str | None = Field(..., alias='nextCursor')


class ListEvaluationRunsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    runs: list[EvaluationRunDto]
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page. Pass as `pageToken` on the next request.',
    )


class ListFilesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    files: list[FileUploadResourceDto] = Field(
        ..., description='Page of durable file uploads. Empty when none match.'
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page.',
        examples=['eyJjcmVhdGVkQXQiOiIyMDI2LTA1LTAxIiwidWlkIjoiYWJjIn0'],
    )


class ListInboundEmailsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    emails: list[InboundEmailDto] = Field(..., description='Newest first.')
    next_page_token: str | None = Field(..., alias='nextPageToken')
    summary: InboundEmailsSummaryDto | None = Field(None, description='First page only.')


class ListManagedTablesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tables: list[ManagedTableDto] = Field(..., description='A page of accessible managed tables.')
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque next-page token, or null when this is the last page.',
    )


class ListMemoriesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    memories: list[MemoryDto] = Field(..., description='Memories belonging to the scope.')
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page. Pass as `pageToken` on the next request.',
        examples=['eyJvZmZzZXQiOjI1LCJwYWdlU2l6ZSI6MjV9'],
    )


class ListOrgMembersResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    members: list[OrgMemberDto]


class ListScopeInterfacesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    interfaces: list[ScopeInterfaceDto] = Field(
        ..., description='Every chat interface on the scope (at most one per type).'
    )


class ListSkillVariationsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    next_page_token: str | None = Field(..., alias='nextPageToken')
    variations: list[SkillVariationVersionDto] = Field(..., description='Newest version first.')


class ListSuggestionQuestionsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    suggestions: list[SuggestionQuestionDto]
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page. Pass as `pageToken` on the next request.',
        examples=['eyJvZmZzZXQiOjUsInBhZ2VTaXplIjo1fQ'],
    )


class ListToolsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tools: list[ToolCatalogEntryDto] = Field(
        ..., description='Known tool/integration surfaces a scope can select in its toolset.'
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; null when this was the last page. Pass as `pageToken` on the next request.',
        examples=[None],
    )


class ListUsageUsersResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    users: list[UsageUserDto] = Field(..., description='Distinct acting-user emails in the window.')


class LookupContextItemResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    item: LookupContextItemRowDto | None = Field(
        ...,
        description="The matched row, or null when no row in the caller's tenant matches the supplied `(contextType, dataPath)`.",
    )


class ManagedTableQueryResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    revision: int = Field(..., description='Revision read or committed by this operation.', ge=1)
    results: list[ManagedTableQueryResultSetDto] = Field(
        ..., description='Bounded SELECT results in statement order.'
    )
    inputs: list[ManagedTableQueryInputRevisionDto] | None = Field(
        None, description='Pinned revisions of all inputs when the query joins tables.'
    )


class McpAuthConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    type: McpAuthType = Field(
        ..., description='Auth scheme used when connecting to the MCP server.', examples=['bearer']
    )
    bearer_token: str | None = Field(
        None,
        alias='bearerToken',
        description='Bearer token (required when `type=bearer`).',
        examples=['sk_test_abc123'],
    )
    headers: dict[str, Any] | None = Field(
        None,
        description='Header name → value map (required when `type=headers`).',
        examples=[{'X-Api-Key': 'sk_test_abc123'}],
    )


class McpConnectionDetailDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Opaque MCP connection id (UUID).',
        examples=['00000000-0000-4000-a000-000000000001'],
    )
    skill_id: int = Field(
        ...,
        alias='skillId',
        description='Numeric scope id this connection is attached to.',
        examples=[42],
    )
    name: str = Field(..., description='Human-friendly connection name.', examples=['GitHub MCP'])
    url: str = Field(..., description='MCP server URL.', examples=['https://api.example.com/mcp'])
    auth_type: AuthType = Field(
        ...,
        alias='authType',
        description='Auth scheme used when connecting to the MCP server.',
        examples=['bearer'],
    )
    tool_count: int = Field(
        ...,
        alias='toolCount',
        description='Number of tools discovered during the last discovery run.',
        examples=[7],
    )
    discovered_tools: list[McpToolDefinitionDto] = Field(
        ..., alias='discoveredTools', description='Full tool definitions including input schemas.'
    )
    discovery_completed_at: str = Field(
        ...,
        alias='discoveryCompletedAt',
        description='ISO-8601 timestamp when discovery last succeeded.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='ISO-8601 creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='ISO-8601 last-update timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )


class McpConnectionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Opaque MCP connection id (UUID).',
        examples=['00000000-0000-4000-a000-000000000001'],
    )
    skill_id: int = Field(
        ...,
        alias='skillId',
        description='Numeric scope id this connection is attached to.',
        examples=[42],
    )
    name: str = Field(..., description='Human-friendly connection name.', examples=['GitHub MCP'])
    url: str = Field(..., description='MCP server URL.', examples=['https://api.example.com/mcp'])
    auth_type: AuthType = Field(
        ...,
        alias='authType',
        description='Auth scheme used when connecting to the MCP server.',
        examples=['bearer'],
    )
    tool_count: int = Field(
        ...,
        alias='toolCount',
        description='Number of tools discovered during the last discovery run.',
        examples=[7],
    )
    discovered_tools: list[McpToolInfoDto] = Field(
        ...,
        alias='discoveredTools',
        description='Tool summaries discovered during the last discovery run. The full input schemas are surfaced by the get-connection-detail endpoint.',
    )
    discovery_completed_at: str = Field(
        ...,
        alias='discoveryCompletedAt',
        description='ISO-8601 timestamp when discovery last succeeded.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='ISO-8601 creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='ISO-8601 last-update timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )


class McpExposureCatalogEntryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    family: McpExposureFamily = Field(
        ..., description='Kind of tool this row exposes.', examples=['tool']
    )
    parent_key: str = Field(
        ...,
        alias='parentKey',
        description='Exposure key for the whole row.',
        examples=['toolset:web_search'],
    )
    toolset_key: str = Field(
        ...,
        alias='toolsetKey',
        description='Toolset entry this row comes from.',
        examples=['web_search'],
    )
    connection_id: str | None = Field(
        None,
        alias='connectionId',
        description='Connection this row belongs to, when the row is one connection.',
        examples=['c1111111-2222-4333-8444-555555555555'],
    )
    label: str = Field(..., description='Name shown for this row.', examples=['Web Search'])
    children: list[McpExposureCatalogChildDto] = Field(
        ...,
        description='Tools under this row. Selecting the parent key exposes all of them, including ones added later.',
    )


class McpExposureCatalogResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    entries: list[McpExposureCatalogEntryDto] = Field(
        ..., description='Tools this scope can expose. Rows you cannot access are left out.'
    )
    selected_keys: list[str] = Field(
        ...,
        alias='selectedKeys',
        description='Exposure keys from the resolved selection that are in the visible catalog. Discovery selects every visible key.',
        examples=[['toolset:web_search']],
    )
    unknown_keys: list[str] = Field(
        ...,
        alias='unknownKeys',
        description='Stored or sent keys that are not in the catalog. They are reported, not dropped.',
        examples=[['toolset:retired']],
    )
    discovery_allowed: bool = Field(
        ...,
        alias='discoveryAllowed',
        description='True when you can manage this scope. Manage is what allows exposing every current and future tool. This call is refused otherwise.',
        examples=[True],
    )
    hidden_selected_count: int = Field(
        ...,
        alias='hiddenSelectedCount',
        description='How many stored keys point at rows you cannot access. Those keys are not listed.',
        examples=[0],
    )


class McpToolExposureConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    version: McpToolExposureVersion = Field(
        ..., description='Exposure format. Always 1.', examples=[1]
    )
    mode: McpToolExposureMode = Field(
        ...,
        description='subset lists keys. discovery exposes every tool this scope can call.',
        examples=['discovery'],
    )
    allowed_integration_keys: list[str] = Field(
        ...,
        alias='allowedIntegrationKeys',
        description='Exposure keys when mode is subset. Empty for discovery.',
        examples=[[]],
    )


class MemberGroupDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    name: str
    description: str | None
    member_ids: list[str] | None = Field(
        None,
        description='Clerk user ids in this group. Present for native groups (the synthesized Everyone group included). Absent for directory-sourced groups — use `member_count`; membership is directory-managed.',
    )
    created_at: str
    updated_at: str
    source: MemberGroupSource | None = Field(
        None,
        description='Provenance of the group: org-managed ("native") or backed by an identity-provider directory group ("directory").',
        examples=['native'],
    )
    member_count: int | None = Field(
        None,
        description='Member count for directory-sourced groups. Present (and non-null) only when `source` is "directory".',
        examples=[42],
    )


class ModelSettingsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    reasoning_effort: ReasoningEffort | None = Field(
        None,
        alias='reasoningEffort',
        description='Optional reasoning effort for models that support it.',
    )
    context_window: int | None = Field(
        None, alias='contextWindow', description='Selected model context window in tokens.', ge=1
    )


class MutateMemberGroupResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    success: bool
    group: MemberGroupDto | None = None
    added: int | None = None
    removed: int | None = None


class NewActivityConnectionGroupDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connection_id: str = Field(..., alias='connectionId')
    connection_name: str | None = Field(..., alias='connectionName')
    platform: str
    count: int
    by_type: list[NewActivityTypeCountDto] = Field(
        ..., alias='byType', description='Most counted first.'
    )


class NewActivityConnectionsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    count: int
    groups: list[NewActivityConnectionGroupDto]


class NewActivityResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    window_start: str = Field(..., alias='windowStart')
    window_end: str = Field(..., alias='windowEnd')
    learnings: NewActivityLearningsDto
    uploads: NewActivityUploadsDto
    connections: NewActivityConnectionsDto


class PatchSkillMcpConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    config: SkillMcpInterfaceConfigDto = Field(
        ...,
        description='MCP interface config written to the scope draft. Takes effect on the next deploy.',
    )


class RecordSuggestionEventDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    event_type: SuggestionEventType = Field(
        ...,
        alias='eventType',
        description='First-party Home suggestion interaction.',
        examples=['clicked'],
    )
    source: SuggestionEventSource | None = Field(
        None, description='Product surface that emitted the event.', examples=['home']
    )
    skill_id: int | None = Field(
        None, alias='skillId', description='Selected Home scope id when known.'
    )
    thread_id: str | None = Field(
        None,
        alias='threadId',
        description='Conversation thread id when the event is tied to a chat.',
    )
    metadata: dict[str, Any] | None = Field(None, description='Event metadata.')


class ReplaceGroupAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    entries: list[GroupAccessItemDto] = Field(..., max_length=1000)


class ReplaceSensitivityOverridesDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    overrides: list[SensitivityOverrideItemDto] = Field(..., max_length=1000)


class ResolveScopeAccessRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    status: ScopeAccessRequestResolution = Field(
        ...,
        description='Set the request outcome. Granting immediately adds individual access on any scope; requesters may withdraw their own request.',
    )
    permission: ScopeAccessPermission | None = Field(
        None,
        description='Required when granting. The owner may choose a different level from the request.',
    )
    message: str | None = Field(
        None,
        description='Optional response included in the requester’s notification.',
        max_length=1000,
    )


class RootModelDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    unit_term: str = Field(
        ...,
        alias='unitTerm',
        description='What one selectable unit is called.',
        examples=['Repository'],
    )
    roots: list[RootObjectTypeDto] = Field(
        ..., description='The kinds of unit a scope may select on this connection.'
    )
    depth_below_root: DepthBelowRoot = Field(
        ...,
        alias='depthBelowRoot',
        description='How many levels below a unit a scope may still name. 0 means the unit itself only.',
        examples=[0],
    )


class SaveWorkspaceAccessPreferencesDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    integration_id: str = Field(..., alias='integrationId')
    mode: WorkspaceAccessMode
    include: list[dict[str, Any]]
    exclude: list[dict[str, Any]]
    display_map: dict[str, Any] | None = Field(None, alias='displayMap')
    scan_options: dict[str, Any] | None = Field(None, alias='scanOptions')


class ScopeAccessRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    duration_minutes: int | None = Field(
        ...,
        alias='durationMinutes',
        description='Requested duration in minutes; null means permanent access.',
    )
    expires_at: AwareDatetime | None = Field(
        ...,
        alias='expiresAt',
        description='Expiry of an approved temporary grant; null for pending or permanent requests.',
    )
    id: UUID
    scope_id: int = Field(..., alias='scopeId')
    requester_user_id: str = Field(..., alias='requesterUserId')
    requester_email: str = Field(
        ...,
        alias='requesterEmail',
        description='The requester’s verified email when the request was submitted.',
    )
    requested_permission: ScopeAccessPermission = Field(..., alias='requestedPermission')
    message: str
    status: ScopeAccessRequestStatus
    granted_permission: ScopeAccessPermission | None = Field(..., alias='grantedPermission')
    response_message: str = Field(..., alias='responseMessage')
    created_at: AwareDatetime = Field(..., alias='createdAt')
    resolved_at: AwareDatetime | None = Field(..., alias='resolvedAt')
    owner_notified: bool = Field(
        ...,
        alias='ownerNotified',
        description='Whether the owner notification was queued. Repeat the same create request to retry when false.',
    )
    requester_notified: bool = Field(
        ...,
        alias='requesterNotified',
        description='Whether the decision notification was queued. Repeat the same resolution to retry when false.',
    )


class ScopeAccessRequestStateDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    can_use: bool = Field(..., alias='canUse')
    can_manage: bool = Field(..., alias='canManage')
    can_request: bool = Field(
        ...,
        alias='canRequest',
        description='Whether this scope has an owner other than you who can review a request.',
    )
    visibility: ScopeAccessRequestVisibility
    request: ScopeAccessRequestDto | None


class ScopeContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    data_classification: DataClassificationDto | None = Field(
        None,
        alias='dataClassification',
        description='Informational sensitive-data findings and inspection coverage. Does not change access or redact content.',
    )
    file: FileUploadResourceDto | None = Field(
        None,
        description='Processing status and file metadata for an uploaded file on a scoped read.',
    )
    uid: str = Field(
        ...,
        description='Stable UUID for the context item. Use this on PATCH / DELETE / values endpoints.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    org_id: str = Field(
        ...,
        alias='orgId',
        description='Org UUID this item belongs to. Matches the caller’s principal.',
        examples=['00000000-0000-0000-0000-000000000001'],
    )
    context_type: str = Field(
        ...,
        alias='contextType',
        description='Per-row context type identifier — one of `note`, `link`, `saved_query`, plus the dozens of integration-driven types (e.g. `looker_dashboard_metadata`, `salesforce_object_field`).',
        examples=['note'],
    )
    content: dict[str, Any] = Field(
        ...,
        description='Type-specific JSON content. Shape varies by `contextType`; treat as opaque unless you know the kind.',
    )
    description: str | None = Field(
        None,
        description='Human-readable description (separate from the type-specific `content` blob).',
        examples=['Q3 churn analysis notes'],
    )
    user_feedback: UserFeedback = Field(
        ...,
        alias='userFeedback',
        description='User-supplied verification verdict. `positive` ≈ approved/verified; `negative` ≈ rejected/dismissed; `neutral` is the default.',
        examples=['neutral'],
    )
    topics: list[str] = Field(
        ...,
        description='Free-form topic tags. Used for sidebar filtering on the SPA.',
        examples=[['analytics', 'q3']],
    )
    connection_id: str | None = Field(
        None,
        alias='connectionId',
        description='Originating integration connection id, or a virtual connection id such as `custom` or `files` for org-owned context.',
        examples=['00000000-0000-4000-a000-000000000111'],
    )
    data_path: list[str] = Field(
        ...,
        alias='dataPath',
        description='Hierarchical path that places the item inside the data map (used for filtering by data asset).',
        examples=[['salesforce', '00000000-0000-4000-a000-000000000111', 'Account', 'Name']],
    )
    ancestry: list[ContextItemAncestorDto] | None = Field(
        None,
        description='Ordered ancestors. Omitted on older responses that do not yet include the field. Null means stored ancestry is unknown. An empty array means the item has no ancestors. Each entry uses `uid`, `display_name`, and `type`.',
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='Creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='Most recent update timestamp.',
        examples=['2026-05-11T10:00:00.000Z'],
    )
    last_update_metadata: dict[str, Any] | None = Field(
        None,
        alias='lastUpdateMetadata',
        description='Audit blob recording who/what last edited the item (`action`, `user_id`/`editedByName`/`editedByEmail`, `timestamp`). Used by the SPA to render the "Last Update" column.',
        examples=[{'action': 'auto_analysis', 'timestamp': '2026-05-11T10:00:00.000Z'}],
    )
    quality_score: float | None = Field(
        None,
        alias='qualityScore',
        description='How far answers may rely on the item, from 0 to 1. `0` means the item is not used to answer questions unless `userFeedback` is `positive`; `null` means it has no score and is used.',
        examples=[None],
        ge=0.0,
        le=1.0,
    )
    entity_type: str | None = Field(
        None,
        alias='entityType',
        description='Kind of thing the item describes as its source names it, such as `table`, `dashboard` or `account`.',
        examples=['table'],
    )
    integration: str | None = Field(
        None,
        description='Key of the platform the item came from; `user_content` for context added in Modus.',
        examples=['user_content'],
    )
    managed_by: str | None = Field(
        None,
        alias='managedBy',
        description='What maintains the item, such as `user` or `usage_mining` (generated from query history).',
        examples=['user'],
    )
    access: ContextItemAccessDto | None = Field(
        None, description='Present for notes, saved queries, links and uploaded files.'
    )
    can_manage: bool | None = Field(
        None,
        alias='canManage',
        description='Present for notes, saved queries, links and uploaded files.',
    )
    can_delete: bool | None = Field(
        None,
        alias='canDelete',
        description='Whether deleting the item is expected to succeed for the caller. It does not check the `context:write` scope the delete requires, nor the files inside a Files folder; the delete itself stays authoritative. Present on item reads.',
    )
    can_move: bool | None = Field(
        None,
        alias='canMove',
        description='Whether moving the item to another Files folder is expected to succeed for the caller. It does not check the `context:write` scope the move requires, nor the files inside a Files folder; the move itself stays authoritative. Present on item reads.',
    )


class ScopeMcpInterfaceInputDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str | None = Field(
        None,
        description='Interface id. Assigned when omitted.',
        examples=['00000000-0000-4000-a000-000000000500'],
    )
    type: ScopeMcpInterfaceType = Field(
        ..., description='Interface type. A scope has an MCP interface only.', examples=['mcp']
    )
    name: str | None = Field(
        None, description='Display name. Assigned when omitted.', examples=['MCP Server']
    )
    config: SkillMcpInterfaceConfigDto | None = Field(
        None, description='Core tools and the integrations this interface exposes.'
    )


class SearchContextEntitiesResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    entities: list[ContextEntityResultDto]
    standalone_items: list[StandaloneContextItemResultDto] = Field(..., alias='standaloneItems')
    next_page_token: str | None = Field(..., alias='nextPageToken')


class SearchContextItemsRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    page_token: str | None = Field(
        None,
        alias='pageToken',
        description="Opaque page token from a previous response's `nextPageToken`.",
    )
    page_size: int | None = Field(
        25,
        alias='pageSize',
        description='Max items per page. Defaults to 25. Must be between 1 and 200.',
        examples=[25],
        ge=1,
        le=200,
    )
    offset: int | None = Field(
        None, description='Offset for non-cursor pagination (use `pageToken` for deep pagination).'
    )
    from_end: bool | None = Field(
        None, alias='fromEnd', description='Fetch the last page (DESC at the tail).'
    )
    context_types: list[str] | None = Field(None, alias='contextTypes')
    exclude_context_types: list[str] | None = Field(
        None,
        alias='excludeContextTypes',
        description='Leave out items of these context types.',
        max_length=1000,
    )
    source_kinds: list[SourceKind] | None = Field(
        None,
        alias='sourceKinds',
        description='Also match items people added (uploads) or Modus learned (learnings), in addition to the selected dataAssets.',
    )
    source_kind_context_types: (
        SourceKindContextTypesDto | None
    ) = (
        Field(None, alias='sourceKindContextTypes', description='Narrows a source kind named in sourceKinds to these context types (1-200 per kind), without narrowing the selected dataAssets.')
    )
    verification_statuses: list[str] | None = Field(None, alias='verificationStatuses')
    topics: list[str] | None = None
    search_query: str | None = Field(
        None,
        alias='searchQuery',
        description='Word search: returns rows that contain every word of the query, case-insensitive.',
    )
    data_assets: list[DataAssetFilterDto] | None = Field(None, alias='dataAssets')
    update_sources: list[str] | None = Field(None, alias='updateSources')
    user_id: str | None = Field(None, alias='userId')
    time_bucket: TimeBucketDto | None = Field(None, alias='timeBucket')
    created_within_hours: int | None = Field(
        None,
        alias='createdWithinHours',
        description='Only items created in the last N hours. Applies beside `queryStructure` too.',
        ge=1,
        le=2160,
    )
    sensitive_info_types: list[str] | None = Field(None, alias='sensitiveInfoTypes')
    sensitivity_levels: list[SensitivityLevel] | None = Field(
        None,
        alias='sensitivityLevels',
        description='Match any selected sensitivity level. Non-sensitive requires a completed inspection without sensitive or flagged findings.',
    )
    query_structure: dict[str, Any] | None = Field(
        None,
        alias='queryStructure',
        description='Recursive AND/OR predicate tree. Opaque to this API; consumed by the underlying matched-set reader.',
    )


class SecuritySummaryDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    level_counts: LevelCountsDto = Field(..., alias='levelCounts')
    location_sunburst: SensitivityTreeNodeDto = Field(..., alias='locationSunburst')
    category_sunburst: SensitivityTreeNodeDto = Field(..., alias='categorySunburst')
    info_type_details: list[InfoTypeDetailDto] = Field(..., alias='infoTypeDetails')


class SharedUserDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expires_at: AwareDatetime | None = Field(
        None,
        alias='expiresAt',
        description='When this individual grant expires. Omit for permanent access.',
    )
    email: str = Field(
        ...,
        description='Lowercased email of a user explicitly granted access to a private scope.',
        examples=['alice@example.com'],
    )
    added_at: str | None = Field(
        None,
        alias='addedAt',
        description='ISO-8601 timestamp at which this user was added to the share list.',
        examples=['2026-05-01T10:00:00Z'],
    )
    added_by: str | None = Field(
        None,
        alias='addedBy',
        description='Clerk user id of the principal that added this share entry.',
        examples=['user_2abc'],
    )
    user_id: str | None = Field(
        None,
        alias='userId',
        description='Clerk user id of the invited user. Access checks match the user id or verified email.',
        examples=['user_2xyz'],
    )
    permission: SharedUserPermission | None = Field(
        None,
        description='Per-invitee access level. `manage` grants edit / deploy / delete (implies use); `use` (default) grants run-only.',
        examples=['use'],
    )


class SkillMcpInterfaceConfigResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    core_tools: McpCoreToolsConfigDto | None = Field(
        None,
        alias='coreTools',
        description='Get Answer, Get Context, and Teach Modus as they take effect.',
    )
    mcp_tool_exposure: McpToolExposureConfigDto | None = Field(
        None,
        alias='mcpToolExposure',
        description='Tools MCP clients can call, as they take effect.',
    )


class SlackChannelRefreshResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    status: SlackChannelRefreshStatus
    workflow_id: str = Field(..., alias='workflowId')


class SqlIngestedDataRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    type: Literal['sql'] = Field(..., examples=['sql'])
    query: str = Field(
        ...,
        description='SQL query exactly as executed.',
        examples=["SELECT * FROM orders WHERE created_at >= CURRENT_DATE - INTERVAL '7 days'"],
    )


class SuggestionAmendLearningEditDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    before: str
    after: str | None
    kind: SuggestionAmendLearningKind


class SuggestionAppliedChangesDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    description: str | None = None
    topics: list[str] | None = None
    user_feedback: SuggestionUserFeedback | None = Field(None, alias='userFeedback')


class SuggestionAppliedLearningDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: SuggestionLearningKind
    scope_id: int | None = Field(None, alias='scopeId')
    learning_type: SuggestionLearningType = Field(..., alias='learningType')
    text: str
    context_item_uid: str = Field(..., alias='contextItemUid')
    applied_at: str = Field(..., alias='appliedAt')
    applied_by: str = Field(..., alias='appliedBy')


class SuggestionAppliedUpdateDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: SuggestionUpdateKind
    uid: str
    changes: SuggestionAppliedChangesDto
    applied_at: str = Field(..., alias='appliedAt')
    applied_by: str = Field(..., alias='appliedBy')


class SuggestionLearningEditDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: SuggestionLearningKind
    scope_id: int | None = Field(None, alias='scopeId')
    learning_type: SuggestionLearningType = Field(..., alias='learningType')
    text: str
    related_item_uids: list[str] | None = Field(None, alias='relatedItemUids')


class SuggestionPromoteLearningEditDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: SuggestionPromoteLearningKind
    learning_type: SuggestionLearningType = Field(..., alias='learningType')
    text: str
    related_item_uids: list[str] = Field(..., alias='relatedItemUids')
    amendments: list[SuggestionLearningAmendmentDto]


class SuggestionSourceFixEditDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: SuggestionSourceFixKind
    uid: str
    correct_source_uid: str = Field(..., alias='correctSourceUid')
    proposed_change: str = Field(..., alias='proposedChange')
    source_url: str | None = Field(
        None,
        alias='sourceUrl',
        description='Link to the object in the source system, when the item content gives one.',
    )


class SuggestionUpdateEditDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    kind: SuggestionUpdateKind
    uid: str
    field: SuggestionEditableField
    before: str | list[str] | None
    after: str | list[str]


class SupportTicketDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uid: str
    title: str
    description: str
    status: SupportTicketStatus
    creator_user_id: str
    creator_email: str
    creator_name: str
    created_at: str
    updated_at: str


class TestSaveRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(..., description='Human-friendly connection name.', examples=['GitHub MCP'])
    url: str = Field(..., description='MCP server URL.', examples=['https://api.example.com/mcp'])
    auth: McpAuthConfigDto = Field(
        ...,
        description='Auth configuration. The plaintext values live on the wire only — the secrets gateway moves them into AWS Secrets Manager on successful save.',
    )


class ThreadUploadResultDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    upload_id: str = Field(..., alias='uploadId', examples=['7a3f9d2c-1111-4000-a000-000000000abc'])
    file_name: str = Field(
        ..., alias='fileName', description='Sanitized file name.', examples=['Q3-churn-report.pdf']
    )
    original_file_name: str | None = Field(
        None, alias='originalFileName', description='Name as uploaded, when sanitizing changed it.'
    )
    file_size: int = Field(..., alias='fileSize', description='Stored size in bytes.')
    content_type: str = Field(..., alias='contentType', description='Stored content type.')
    status: ThreadUploadStatus
    created_at: str = Field(..., alias='createdAt')
    completed_at: str = Field(..., alias='completedAt')
    parsed: bool
    parsed_content_preview: str | None = Field(..., alias='parsedContentPreview')
    has_parsed_content: bool = Field(
        ...,
        alias='hasParsedContent',
        description='Whether `POST …/{uploadId}/content-url` has parsed content to serve.',
    )
    parsed_content_full: str | None = Field(
        None,
        alias='parsedContentFull',
        description='Full parsed content, inlined when small enough.',
    )
    summary: str | None
    document_count: int | None = Field(None, alias='documentCount')
    parse_error: str | None = Field(None, alias='parseError')


class ToolAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    exclusions: list[ToolExclusionDto] = Field(..., max_length=100000)
    connected: list[ConnectedToolPlatformDto] = Field(
        ...,
        description='Platforms with enabled connections, by mode. No personal connection details are returned.',
    )
    usage: list[ToolScopeUsageDto] = Field(
        ...,
        description='Current published-scope selections, including tools already excluded. Exclusions override these selections at discovery and execution time.',
    )


class TriggerDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    trigger_type: TriggerType = Field(
        ...,
        description='Trigger kind. `schedule`, `email` and `app_event` carry a nested payload; the rest are opaque.',
        examples=['schedule'],
    )
    schedule: TriggerScheduleDto | None = Field(
        None,
        description='Schedule details. Required when trigger_type=schedule. Null for every other trigger.',
    )
    email: TriggerEmailDto | None = Field(
        None,
        description='Sender policy. Required when trigger_type=email. Null for every other trigger.',
    )
    app_event: AppEventTriggerDto | None = Field(
        None, description='Required for an app_event trigger.'
    )


class UpdateContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_type: str | None = Field(
        None,
        alias='contextType',
        description='Required when replacing content. Omit in safe mode, which infers the stored type.',
        examples=['note'],
    )
    content: dict[str, Any] | None = Field(
        None,
        description='Replacement content by type. In safe mode supply only changed note title/content, saved query name/query/path, link title or upload fileName.',
    )
    description: str | None = Field(
        None,
        description='Replacement description text. `null` clears it.',
        examples=['Updated description after review'],
    )
    user_feedback: UserFeedback | None = Field(
        None,
        alias='userFeedback',
        description='User-supplied verification verdict. `null` resets it to `neutral`.',
        examples=['positive'],
    )
    topics: list[str] | None = Field(
        None,
        description='Replacement topic tags. Pass `[]` or `null` to clear all tags.',
        examples=[['analytics', 'verified']],
    )
    custom: UpdateCustomContextItemDto | None = Field(
        None, description='Safe mode only. Typed custom edits must be supplied alone.'
    )


class UpdateEvaluationConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    enabled: bool | None = Field(None, description='Whether scheduled evaluations are enabled')
    cadence: EvaluationCadenceDto | None = Field(None, description='Schedule cadence configuration')
    judge_model: str | None = Field(
        None, alias='judgeModel', description='Model ID for the judge LLM'
    )
    judge_guidance: str | None = Field(
        None, alias='judgeGuidance', description='Custom guidance for the judge LLM'
    )
    notifications: EvaluationNotificationsDto | None = Field(
        None, description='Regression notification settings'
    )


class UsageEntityDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Scope or workflow id, as it appears in `group_value`.')
    status: UsageEntityStatus = Field(
        ...,
        description='`accessible`: you can use it. `restricted`: it exists but you are not allowed to use it. `deleted`: it was deleted or no longer exists.',
    )
    owner_user_id: str | None = Field(
        ..., description='User id of the owner of the scope or workflow, when it has one.'
    )
    owner_email: str | None = Field(
        ..., description='Email of the owner of the scope or workflow, when it has one.'
    )


class WorkflowEventFieldDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    key: str
    title: str
    type: WorkflowEventFieldType
    required: bool
    picker: str | None = None
    operators: list[str]
    options: list[str] | None = Field(
        None,
        description='Every value the field accepts. Absent when it accepts any text or a picker ID.',
    )


class WorkflowNodeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(..., description='Stable node id, unique within the graph.', examples=['1'])
    type: WorkflowNodeType = Field(
        ...,
        description='Node kind. Determines how the runtime interprets `data`.',
        examples=['start'],
    )
    position: WorkflowNodePositionDto | None = Field(
        None, description='Canvas position. Optional — preserved for builder layout when present.'
    )
    data: dict[str, Any] | None = Field(
        None,
        description='Shape varies by node `type`. For `condition` nodes: `data.condition = { branch_type: "ai_condition", modelCategory?: "decision" | "llm", branches: [{ id: string, text: string }], otherwise?: true }`. Set `branch_type` to `ai_condition`: the builder shows no branches without it. Every branch needs both keys: `text` is the condition the branch tests, in plain language, and is the only branch key that is read; `id` is a unique string such as "1". Saving a new or changed condition node with a branch that lacks either is rejected. Set `data.condition.modelCategory` to `decision` (default for new AI conditions) or `llm`. Existing conditions without a category use `llm`. For `agent` nodes, `data.agent.timeoutMinutes` accepts whole numbers from 1 to 60 (missing or invalid values use 20 minutes), subject to any earlier caller deadline.',
        examples=[{'agent': {'task': 'Prepare the weekly report', 'timeoutMinutes': 45}}],
    )


class WorkflowRunSkippedAttachmentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    reason: WorkflowRunSkippedAttachmentReason = Field(
        ...,
        description='Why the file was left out: `too_large` = over the per-file size limit; `too_many` = over the file count limit.',
    )


class WorkflowStructureDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    nodes: list[WorkflowNodeDto] | None = Field(
        None, description='Workflow nodes. Defaults to `[]`.'
    )
    edges: list[WorkflowEdgeDto] | None = Field(
        None, description='Directed edges connecting the nodes. Defaults to `[]`.'
    )


class WorkflowStructureResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    nodes: list[WorkflowNodeDto] | None = Field(
        None, description='Workflow nodes. Defaults to `[]`.'
    )
    edges: list[WorkflowEdgeDto] | None = Field(
        None, description='Directed edges connecting the nodes. Defaults to `[]`.'
    )


class WorkflowTriggerResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    trigger_type: TriggerType = Field(
        ...,
        description='Trigger kind. `schedule`, `email` and `app_event` carry a nested payload; the rest are opaque.',
        examples=['schedule'],
    )
    schedule: WorkflowTriggerScheduleResponseDto | None = Field(
        None,
        description='Schedule details. Required when trigger_type=schedule. Null for every other trigger.',
    )
    email: TriggerEmailDto | None = Field(
        None,
        description='Sender policy. Present when trigger_type=email. Null for every other trigger.',
    )
    app_event: AppEventTriggerDto | None = Field(
        None, description='Event binding. Null if its connection was deleted.'
    )


class ActiveConversationRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    run_id: str = Field(..., alias='runId', description='Run identifier.')
    session_id: str = Field(..., alias='sessionId', description='Conversation thread id.')
    status: ActiveConversationRunStatus = Field(..., description='Current non-terminal run status.')
    message: str | None = Field(None, description='User message that started the run.')
    scope_ids: list[int] | None = Field(
        None,
        alias='scopeIds',
        description='IDs of the scopes the run uses, or an empty array when it uses none. Only for a chat with scopes or with Modus: absent for workflow, co-pilot, dashboard, suggestion, graph and browser runs, and for runs that continue after an approval or a connection.',
        examples=[[42, 57]],
    )
    source: str | None = Field(None, description='Client interaction source for the run.')
    created_at: AwareDatetime = Field(..., alias='createdAt', description='Creation timestamp.')
    updated_at: AwareDatetime = Field(
        ..., alias='updatedAt', description='Most recent update timestamp.'
    )


class ActiveRunsBySessionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    runs: list[ActiveConversationRunDto]


class ActiveRunsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    runs: list[ActiveConversationRunDto]
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page, or `null` if there are no more active runs.',
    )


class AttachmentsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    images: list[ImageAttachmentDto] | None = None
    documents: list[DocumentAttachmentDto] | None = None


class BrowserDraftRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(
        ..., description='Instructions for the draft.', max_length=20000, min_length=1
    )
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Caller-owned run session. Reuse it for a follow-up.',
        max_length=200,
        min_length=1,
    )
    run_id: str | None = Field(
        None, alias='runId', description='Caller-supplied run ID.', max_length=200
    )
    subordinate_skill_ids: list[SubordinateSkillId] = Field(
        ...,
        alias='subordinateSkillIds',
        description='Published scopes that provide context for this draft.',
        max_length=50,
        min_length=1,
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None, alias='streamProtocolVersion', description='Run event stream protocol.'
    )
    target: BrowserWriteTargetDto = Field(
        ..., description='Current field contents supplied by the caller.'
    )


class RunEventsPollResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    events: list[RunEventsPollEventDto] = Field(
        ..., description='Events after the request cursor, oldest first.'
    )
    cursor: str = Field(
        ...,
        description='Stream id of the last event returned. Send it as `Last-Event-ID` on the next poll.',
    )
    status: RunEventsPollStatus = Field(
        ...,
        description='Current run status. A workflow run reports `pending` until it ends, then its terminal status.',
    )
    done: bool = Field(
        ...,
        description='True once a terminal event (`done`, `error`, `cancelled` or a `workflow_*` one) is in `events`: stop polling.',
    )


class RunModelSettingsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    reasoning_effort: RunReasoningEffort | None = Field(None, alias='reasoningEffort')
    context_window: int | None = Field(
        None, alias='contextWindow', description='Selected model context window in tokens.', ge=1
    )


class SupplementalContextDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    text: str = Field(
        ...,
        description="Background context in full (e.g. Slack/Teams thread + channel history, or an MCP client's note on its conversation), not only what is new. Stored with the turn until the conversation has stored one; after that, `followUpText` is stored instead when it is sent.",
    )
    follow_up_text: str | None = Field(
        None,
        alias='followUpText',
        description='Only the background that is new since the previous turn, stored instead of `text` once the conversation has stored a background. Empty when nothing is new.',
    )
    source: SupplementalContextSource = Field(
        ..., description='Producer that supplied the supplemental context.'
    )


class WorkflowActionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization the run belongs to. Omit for PAT/SDK callers — falls back to the authenticated principal's org.",
    )
    session_id: str = Field(
        ..., alias='sessionId', description='Client-generated session identifier.'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='File thread ID for document-scoped execution.'
    )
    workflow_action: dict[str, Any] = Field(
        ...,
        alias='workflowAction',
        description='Workflow action descriptor: toolId, toolName, aiDescription, runtimeScope, and any action-specific parameters.',
    )
    previous_outputs: list[dict[str, Any]] | None = Field(
        None,
        alias='previousOutputs',
        description='Outputs from earlier steps in a multi-step workflow, forwarded to the action runtime.',
    )
    user_timezone: str | None = Field(
        None,
        alias='userTimezone',
        description='IANA time zone name for the executing user (e.g. "America/New_York").',
    )
    run_id: str | None = Field(
        None,
        alias='runId',
        description='Optional client-supplied run ID. Idempotency-Key header takes precedence.',
    )
    automation_id: str | None = Field(
        None, alias='automationId', description='Workflow id for usage attribution.'
    )
    source: WorkflowActionSource | None = Field(
        None, description='UI surface that triggered this action.'
    )


class AccessConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: Visibility = Field(
        ...,
        description='custom combines group and individual grants. Legacy shared uses groups only; private uses individuals only.',
        examples=['shared'],
    )
    group_permissions: dict[str, GroupPermissionDto] = Field(
        ...,
        alias='groupPermissions',
        description='Map of group UUID to use and manage permissions. Applies in custom and shared modes.',
        examples=[{'group_eng_uuid': {'use': True, 'manage': False}}],
    )
    guardrails: list[str] = Field(
        ...,
        description='Free-form guardrail labels enforced at run time (e.g. PII redaction profile names).',
        examples=[[]],
    )
    shared_with: list[SharedUserDto] = Field(
        ...,
        alias='sharedWith',
        description='Individual grants. Applies in custom and private modes.',
        examples=[[]],
    )
    owner_user_id: str | None = Field(
        None,
        alias='ownerUserId',
        description='Clerk user id of the scope owner. Set on first write; cannot be changed by clients.',
        examples=['user_2abc'],
    )
    owner_email: str | None = Field(
        None,
        alias='ownerEmail',
        description='Lowercased email of the scope owner. Used by private-scope ACL when owner email matches.',
        examples=['alice@example.com'],
    )


class AgentAccessConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: Visibility = Field(
        ...,
        description='custom combines group and individual grants. Legacy shared uses groups only; private uses individuals only.',
        examples=['shared'],
    )
    group_permissions: dict[str, AgentGroupPermissionDto] = Field(
        ...,
        alias='groupPermissions',
        description='Map of group UUID to use and manage permissions. Applies in custom and shared modes.',
        examples=[{'group_eng_uuid': {'use': True, 'manage': False}}],
    )
    shared_with: list[AgentSharedUserDto] = Field(
        ...,
        alias='sharedWith',
        description='Individual grants. Applies in custom and private modes.',
        examples=[[]],
    )
    owner_user_id: str | None = Field(
        None,
        alias='ownerUserId',
        description='Clerk user id of the workflow owner. Set on first write for private workflows.',
        examples=['user_2abc'],
    )
    owner_email: str | None = Field(
        None,
        alias='ownerEmail',
        description='Lowercased email of the workflow owner. Used by private-workflow ACL when owner email matches.',
        examples=['alice@example.com'],
    )


class AgentSelectionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    model: str | None = Field(None, description='Override model name for the orchestration step.')
    model_settings: ModelSettingsDto | None = Field(
        None,
        alias='modelSettings',
        description='Model-specific runtime controls such as reasoning effort and context window.',
    )
    agents: list[AgentSelectionEntryDto] = Field(
        ...,
        description='Ordered list of scopes to invoke. Writes must contain at least one entry; a GET response may contain an empty list when the selection is cleared.',
    )


class AgentSelectionResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    model: str | None = Field(None, description='Override model name for the orchestration step.')
    model_settings: ModelSettingsDto | None = Field(
        None,
        alias='modelSettings',
        description='Model-specific runtime controls such as reasoning effort and context window.',
    )
    agents: list[AgentSelectionEntryDto] = Field(
        ...,
        description='Ordered list of scopes to invoke. Writes must contain at least one entry; a GET response may contain an empty list when the selection is cleared.',
    )


class AgentVariationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    trigger: WorkflowTriggerResponseDto | None = Field(
        None,
        description='`trigger_type` is `schedule`, `webhook`, `api`, `slack`, `email`, `app_event`, or `manual`. `schedule` is present only for a schedule trigger. Null until a trigger is saved.',
    )
    workflow_structure: WorkflowStructureResponseDto | None = Field(
        None,
        alias='workflowStructure',
        description='Workflow graph (`nodes` and `edges`) when `type` is `workflow`. Null when `type` is `task`.',
    )
    agent_selection: AgentSelectionResponseDto | None = Field(
        None,
        alias='agentSelection',
        description='Selected scopes and per-step config (`agents`, optional `model`) when `type` is `task`. Null when `type` is `workflow`.',
    )


class AssistantAccessDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    visibility: Visibility = Field(
        ...,
        description='custom combines group and individual grants. Legacy shared uses groups only; private uses individuals only.',
        examples=['shared'],
    )
    group_permissions: dict[str, GroupPermissionDto] = Field(
        ...,
        alias='groupPermissions',
        description='Map of group UUID to use and manage permissions. Applies in custom and shared modes.',
        examples=[{'group_eng_uuid': {'use': True, 'manage': False}}],
    )
    shared_with: list[SharedUserDto] = Field(
        ...,
        alias='sharedWith',
        description='Individual grants. Applies in custom and private modes.',
        examples=[[]],
    )


class AssistantDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: UUID
    name: str
    personal: bool
    owned: bool
    can_manage: bool = Field(..., alias='canManage')
    owner_user_id: str | None = Field(
        None, alias='ownerUserId', description='Current assistant owner.'
    )
    owner_email: str | None = Field(None, alias='ownerEmail', description='Current owner email.')
    can_transfer_ownership: bool | None = Field(
        None,
        alias='canTransferOwnership',
        description='Whether the caller can transfer the assistant and its connected scope.',
    )
    pending_ownership_transfer: (
        PendingOwnershipTransferDto | None
    ) = (
        Field(None, alias='pendingOwnershipTransfer', description='Pending transfer of the assistant and its connected scope. Accepting transfers both together.')
    )
    private_only: bool = Field(..., alias='privateOnly')
    member_ids: list[str] = Field(..., alias='memberIds')
    access: AccessConfigDto | None
    scope: AssistantScopeDto | None
    thread_id: str | None = Field(..., alias='threadId')


class AssistantSettingsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(..., description='Assistant name.', examples=['Research assistant'])
    access: AssistantAccessDto | None = Field(None, description='Assistant access configuration.')
    member_ids: list[str] | None = Field(
        None, alias='memberIds', description='Members of a linked assistant.'
    )


class BatchCreateCustomContextItemsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    items: list[CreateCustomContextItemDto] = Field(
        ...,
        description='Custom context items to upsert. Batch imports are idempotent by item hierarchy.',
    )


class BatchUpdateCustomItemsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    items: list[CustomPatchDto] = Field(..., max_length=100, min_length=1)


class BulkFinalizeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uploads: list[BulkFinalizeItemDto] = Field(
        ..., description='Uploads to finalize. Max 100 per request.'
    )


class BulkFinalizeResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    finalized: list[FileUploadResourceDto] = Field(
        ..., description='Resources for every upload that was finalized.'
    )
    failed: list[FailedFinalizeDto] = Field(
        ..., description='Per-item failures. Empty when every upload was finalized.'
    )


class BulkUploadFromUrlsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    uploaded: list[FileUploadResourceDto] = Field(
        ...,
        description='File upload resources for every URL that was fetched and landed successfully.',
    )
    failed: list[FailedUploadFromUrlDto] = Field(
        ..., description='Per-item failures. Empty when every URL succeeded.'
    )


class ConnectionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Integration connection UUID.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    name: str | None = Field(
        ...,
        description='Human-readable connection name configured in the org.',
        examples=['Production Warehouse'],
    )
    type: str | None = Field(
        ...,
        description='Effective integration category for the connection (e.g. postgresql, bigquery).',
        examples=['postgresql'],
    )
    root_model: RootModelDto | None = Field(
        None,
        alias='rootModel',
        description='How a scope selects units on this connection. Omitted when the connection has none.',
    )


class ContextItemDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    data_classification: DataClassificationDto | None = Field(
        None,
        alias='dataClassification',
        description='Informational sensitive-data findings and inspection coverage. Does not change access or redact content.',
    )
    file: FileUploadResourceDto | None = Field(
        None,
        description='Processing status and file metadata for an uploaded file on a scoped read.',
    )
    uid: str = Field(
        ...,
        description='Stable UUID for the context item. Use this on PATCH / DELETE / values endpoints.',
        examples=['7a3f9d2c-1111-4000-a000-000000000abc'],
    )
    org_id: str = Field(
        ...,
        alias='orgId',
        description='Org UUID this item belongs to. Matches the caller’s principal.',
        examples=['00000000-0000-0000-0000-000000000001'],
    )
    context_type: str = Field(
        ...,
        alias='contextType',
        description='Per-row context type identifier — one of `note`, `link`, `saved_query`, plus the dozens of integration-driven types (e.g. `looker_dashboard_metadata`, `salesforce_object_field`).',
        examples=['note'],
    )
    content: dict[str, Any] = Field(
        ...,
        description='Type-specific JSON content. Shape varies by `contextType`; treat as opaque unless you know the kind.',
    )
    description: str | None = Field(
        None,
        description='Human-readable description (separate from the type-specific `content` blob).',
        examples=['Q3 churn analysis notes'],
    )
    user_feedback: UserFeedback = Field(
        ...,
        alias='userFeedback',
        description='User-supplied verification verdict. `positive` ≈ approved/verified; `negative` ≈ rejected/dismissed; `neutral` is the default.',
        examples=['neutral'],
    )
    topics: list[str] = Field(
        ...,
        description='Free-form topic tags. Used for sidebar filtering on the SPA.',
        examples=[['analytics', 'q3']],
    )
    connection_id: str | None = Field(
        None,
        alias='connectionId',
        description='Originating integration connection id, or a virtual connection id such as `custom` or `files` for org-owned context.',
        examples=['00000000-0000-4000-a000-000000000111'],
    )
    data_path: list[str] = Field(
        ...,
        alias='dataPath',
        description='Hierarchical path that places the item inside the data map (used for filtering by data asset).',
        examples=[['salesforce', '00000000-0000-4000-a000-000000000111', 'Account', 'Name']],
    )
    ancestry: list[ContextItemAncestorDto] | None = Field(
        None,
        description='Ordered ancestors. Omitted on older responses that do not yet include the field. Null means stored ancestry is unknown. An empty array means the item has no ancestors. Each entry uses `uid`, `display_name`, and `type`.',
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='Creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='Most recent update timestamp.',
        examples=['2026-05-11T10:00:00.000Z'],
    )
    last_update_metadata: dict[str, Any] | None = Field(
        None,
        alias='lastUpdateMetadata',
        description='Audit blob recording who/what last edited the item (`action`, `user_id`/`editedByName`/`editedByEmail`, `timestamp`). Used by the SPA to render the "Last Update" column.',
        examples=[{'action': 'auto_analysis', 'timestamp': '2026-05-11T10:00:00.000Z'}],
    )
    quality_score: float | None = Field(
        None,
        alias='qualityScore',
        description='How far answers may rely on the item, from 0 to 1. `0` means the item is not used to answer questions unless `userFeedback` is `positive`; `null` means it has no score and is used.',
        examples=[None],
        ge=0.0,
        le=1.0,
    )
    entity_type: str | None = Field(
        None,
        alias='entityType',
        description='Kind of thing the item describes as its source names it, such as `table`, `dashboard` or `account`.',
        examples=['table'],
    )
    integration: str | None = Field(
        None,
        description='Key of the platform the item came from; `user_content` for context added in Modus.',
        examples=['user_content'],
    )
    managed_by: str | None = Field(
        None,
        alias='managedBy',
        description='What maintains the item, such as `user` or `usage_mining` (generated from query history).',
        examples=['user'],
    )
    access: ContextItemAccessDto | None = Field(
        None, description='Present for notes, saved queries, links and uploaded files.'
    )
    can_manage: bool | None = Field(
        None,
        alias='canManage',
        description='Present for notes, saved queries, links and uploaded files.',
    )
    can_delete: bool | None = Field(
        None,
        alias='canDelete',
        description='Whether deleting the item is expected to succeed for the caller. It does not check the `context:write` scope the delete requires, nor the files inside a Files folder; the delete itself stays authoritative. Present on item reads.',
    )
    can_move: bool | None = Field(
        None,
        alias='canMove',
        description='Whether moving the item to another Files folder is expected to succeed for the caller. It does not check the `context:write` scope the move requires, nor the files inside a Files folder; the move itself stays authoritative. Present on item reads.',
    )


class ConversationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    can_send: bool | None = Field(
        None,
        alias='canSend',
        description='Whether the caller may send another message in this conversation.',
    )
    thread_id: str = Field(
        ...,
        alias='threadId',
        description='Opaque thread/checkpoint id. It is not owned by a single scope; a conversation can span multiple workflows.',
        examples=['agent_42_abc-xyz'],
    )
    scope_id: int = Field(
        ...,
        alias='scopeId',
        description='Numeric scope id returned by the list/detail adapter. This is not conversation ownership.',
        examples=[42],
    )
    messages: list[ConversationMessageDto] = Field(
        ..., description='Conversation turns, in chronological order.'
    )
    message_window: ConversationMessageWindowDto | None = Field(
        None,
        alias='messageWindow',
        description='Present only when a bounded message window was requested and honored.',
    )
    model: str | None = Field(
        None,
        description='Identifier of the model the most recent turn ran on. Null when no turn recorded one. Absent when it could not be read, or on responses that predate the field.',
        examples=['claude-sonnet-5.5'],
    )
    scope_ids: list[int] | None = Field(
        None,
        alias='scopeIds',
        description='IDs of the scopes recorded for the most recent turn, or for a new fork the latest scopes of its source that its creator could use; ignore IDs of scopes that were deleted or that you cannot use. Empty when there were none, and absent when they were not recorded or could not be read, or when the caller may only read the conversation.',
        examples=[[42, 57]],
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='ISO-8601 timestamp of the first checkpoint for this thread.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='ISO-8601 timestamp of the latest checkpoint for this thread.',
        examples=['2026-05-01T11:00:00.000Z'],
    )


class CreateAgentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ...,
        description='Display name for the workflow. Will be slugified into a URL-safe path.',
        examples=['Daily Sales Report'],
        max_length=200,
        min_length=1,
    )
    type: AgentType = Field(
        ...,
        description='Workflow type. Only `workflow` is supported; `task` is accepted as a deprecated alias and silently upgraded to `workflow`.',
        examples=['workflow'],
    )
    description: str | None = Field(
        None,
        description='Optional one-paragraph description shown in the builder and workflow catalog.',
        examples=['Generates a daily sales report from CRM data.'],
    )
    trigger: TriggerDto | None = Field(
        None,
        description='Trigger configuration (schedule / webhook / api / slack / manual). Schedule shape is fully validated; other trigger types are opaque.',
    )
    agent_selection: AgentSelectionDto | None = Field(
        None,
        alias='agentSelection',
        description='Workflow selection (for task workflows): ordered scopes plus per-scope instructions.',
    )
    workflow_structure: WorkflowStructureDto | None = Field(
        None,
        alias='workflowStructure',
        description='Workflow graph (nodes + edges) when `type` is `workflow`. Unknown node/edge keys and out-of-enum node types are rejected with a 422.',
    )
    access_config: AgentAccessConfigDto | None = Field(
        None,
        alias='accessConfig',
        description='Access configuration. Omit to create the workflow private, with no group grants and no invitees; its creator can share it later. A service account token that omits it creates the workflow shared with the whole organization (use + manage), since it has no owner.',
    )


class CreateAssistantDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(..., description='Assistant name.', examples=['Research assistant'])
    id: UUID = Field(..., description='Client-generated assistant id.')
    access: AssistantAccessDto = Field(..., description='Assistant access configuration.')
    description: str | None = Field(None, description='Assistant description.')


class CreateIngestedDataDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    integration_type: str = Field(
        ..., description='Canonical Modus integration identifier.', examples=['generic']
    )
    request: SqlIngestedDataRequestDto | HttpIngestedDataRequestDto = Field(
        ..., discriminator='type'
    )
    response: IngestedDataResponseDto


class CreateSkillDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str = Field(
        ...,
        description='Display name for the scope. Will be slugified into a URL-safe path.',
        examples=['Customer Churn Analyzer'],
        max_length=200,
        min_length=1,
    )
    description: str | None = Field(
        None,
        description='Optional one-paragraph description shown in the builder and scope catalog.',
        examples=['Predicts churn risk for a customer given a 90-day usage window.'],
    )
    expected_output: str | None = Field(
        None,
        alias='expectedOutput',
        description='Optional summary of the expected output schema, used when supervising other scopes.',
        examples=['JSON: { churn_probability: number, drivers: string[] }'],
    )
    instructions: list[str] | None = Field(
        None,
        description='Ordered list of system-prompt instruction fragments. Joined at run time.',
        examples=[['You are a senior data analyst.', 'Always cite the SQL you used.']],
    )
    instruction_rules: list[InstructionRuleDto] | None = Field(
        None,
        alias='instructionRules',
        description='Full ordered instruction list with audiences. Use instead of instructions. Targeting never grants scope access.',
    )
    toolset: dict[str, Any] | None = Field(
        None,
        description="Map of tool key to configuration; unknown keys are rejected. Integrations require `<platform>.byConnection[connectionUuid] = { actions, rules? }`; actions are catalog action names and SQL platforms grant `query`. A platform people connect personally also takes `<platform>.personal = { actions, rules? }`, which runs on each runner’s own personal connection; a save that newly adds a personal connection's UUID to `byConnection` (or grants it new actions there) is rejected with HTTP 422. Flat entries, action-string arrays and retired keys are rejected with HTTP 422.",
        examples=[{'slack': {'byConnection': {'11111111-1111-4111-8111-111111111111': {'actions': ['send-message'], 'rules': {'allowedChannelIds': ['C1']}}}}}],
    )
    model: str | None = Field(
        None,
        description='Model identifier to use at run time (e.g. `claude-sonnet-4-5`). Falls back to org default when absent.',
        examples=['claude-sonnet-4-5'],
    )
    model_settings: ModelSettingsDto | None = Field(
        None,
        alias='modelSettings',
        description='Model-specific runtime controls such as reasoning effort and context window.',
    )
    connection_set: list[ConnectionSetItemDto] | None = Field(
        None,
        alias='connectionSet',
        description='Connections this scope can use. Each entry names a connection and what the scope reads under it in `preferences`; an entry without `preferences`, or with `path`, is refused with 400 `legacy_entry`.',
        examples=[[{'connection_id': '11111111-1111-4111-8111-111111111111', 'preferences': {'mode': 'manual', 'include': [{'path': [{'type': 'database', 'by': 'id', 'id': 'analytics'}]}], 'exclude': []}}]],
    )
    context_selections: list[dict[str, Any]] | None = Field(
        None,
        alias='contextSelections',
        description="Selected context items (sources / docs) the scope may read. The scope's own learnings and the org-wide learnings are added, each unless its include flag is false, when these selections neither mention learnings already nor are context filters without a rule-based query.",
        examples=[[]],
    )
    include_own_learnings: bool | None = Field(
        True,
        alias='includeOwnLearnings',
        description="Whether the scope reads what is taught while using it: learnings, facts, glossary terms and preferences. Defaults to true. Set false to create the scope without them; it can be included later in the scope's context selections.",
    )
    include_org_learnings: bool | None = Field(
        True,
        alias='includeOrgLearnings',
        description="Whether create adds the org-wide learnings path (`auto_generated:org`, what the organization taught Modus) to the scope's selections. Defaults to true, skipped when `contextSelections` already mention learnings or are context filters without a rule-based query; false only skips the addition, so selections naming the path still read it.",
    )
    interfaces: list[ScopeMcpInterfaceInputDto] | None = Field(
        None,
        description='MCP interface rows for this scope. Each row has type mcp, an optional id and name, and a config of core tools and exposed integrations. Omitted id and name are assigned.',
    )
    access_config: AccessConfigDto | None = Field(
        None,
        alias='accessConfig',
        description='Access configuration. Omit to use the default (full-org shared with use + manage).',
    )


class DashboardDefinitionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    allow_published_comments: bool | None = Field(
        None,
        alias='allowPublishedComments',
        description='Enable comments in the published dashboard web UI and Ask AI; off when omitted. Does not restrict the shared comment API. Publish the draft to apply.',
    )
    cache_ttl_seconds: int | None = Field(
        None,
        alias='cacheTtlSeconds',
        description='Cache duration in seconds for tiles and query dropdowns, overriding connection settings; defaults to 24 hours and 0 disables caching. Refresh fetches fresh data.',
        ge=0,
        le=604800,
    )
    query_timeout_seconds: int | None = Field(
        None,
        alias='queryTimeoutSeconds',
        description='Tile and dropdown queries time out after 30 seconds by default. Publish the draft to apply changes to viewers.',
        ge=1,
        le=30,
    )
    tiles: list[DashboardTileDto]
    filters: list[DashboardFilterDto]
    layout: dict[str, Any] | None = Field(
        None, description='Element positions and filter settings.'
    )


class DashboardDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    context_item_id: str = Field(..., alias='contextItemId')
    title: str
    description: str
    access: DashboardAccessResponseDto
    definition: DashboardDefinitionDto
    view: DashboardView
    selected_version: DashboardSelectedVersionDto = Field(..., alias='selectedVersion')
    draft_revision: int = Field(
        ...,
        alias='draftRevision',
        description='Current draft revision; pass it as expectedRevision on the next write.',
    )
    active_version_id: str | None = Field(..., alias='activeVersionId')
    updated_by_user_id: str = Field(..., alias='updatedByUserId')
    created_at: str = Field(..., alias='createdAt', examples=['2026-09-16T10:00:00.000Z'])
    updated_at: str = Field(..., alias='updatedAt', examples=['2026-09-16T10:00:00.000Z'])
    pending_ownership_transfer: PendingOwnershipTransferDto | None = Field(
        ..., alias='pendingOwnershipTransfer'
    )
    can_use: bool = Field(..., alias='canUse')
    can_manage: bool = Field(..., alias='canManage')


class DashboardElementDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    display: dict[str, Any] | None = Field(
        None,
        description='KPI number formatting and secondary value, or markdown banner colors and alignment.',
    )
    description: str | None = Field(
        None, description='Plain-language explanation displayed below a tile.'
    )
    id: str
    kind: DashboardElementKind
    title: str | None = None
    layout: dict[str, Any] | None = Field(
        ..., description='Grid position (x, y, w, h), or null when the element has none.'
    )
    connection_id: str | None = Field(
        None, alias='connectionId', description='Chart, KPI and table tiles.'
    )
    managed_table: DashboardManagedTableReferenceDto | None = Field(None, alias='managedTable')
    sql: str | None = Field(None, description='Chart, KPI and table tiles.')
    chart_config: dict[str, Any] | None = Field(
        None,
        alias='chartConfig',
        description='Chart tiles: the chart settings, or null when none are set.',
    )
    format: str | None = Field(None, description='KPI tiles: display format of the value.')
    markdown: str | None = Field(None, description='Markdown tiles.')
    filter_type: str | None = Field(
        None,
        alias='filterType',
        description='Filters: the filter type as stored, which can also be a storage type such as string_list.',
    )
    required: bool | None = None
    options: list[str] | None = None
    allow_multiple: bool | None = Field(None, alias='allowMultiple')
    quotation: str | None = Field(None, description='Filters: how the value is quoted in SQL.')
    regex: str | None = None
    options_query: dict[str, Any] | None = Field(
        None,
        alias='optionsQuery',
        description='Query dropdown filters: connectionId, sql, valueColumn and labelColumn.',
    )
    default_value: str | float | bool | list[str | float] | dict[str, Any] | None = Field(
        None,
        alias='defaultValue',
        description='Default filter value; a { start, end } object for date and datetime ranges.',
    )
    sql_references: list[str] | None = Field(
        None,
        alias='sqlReferences',
        description='Filters: the exact {{ ... }} templates tile SQL uses to reference this filter.',
    )


class DashboardElementPatchDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    display: dict[str, Any] | None = Field(
        None,
        description='KPI display: decimalPlaces (0–20), currency (three-letter code), notation (standard/compact), color (hex), secondaryValue (column, label, format and number settings). Markdown display: backgroundColor, textColor (hex), align (left/center/right). Replaces all display settings; null clears them.',
    )
    description: str | None = Field(
        None,
        description='Plain-language explanation displayed below the tile. An empty string clears it.',
        max_length=10000,
    )
    title: str | None = Field(
        None, description='Element title. Must contain a non-whitespace character.', max_length=500
    )
    connection_id: str | None = Field(
        None, alias='connectionId', description='Connection the tile query runs on.', max_length=200
    )
    managed_table: DashboardManagedTableReferenceDto | None = Field(None, alias='managedTable')
    sql: str | None = Field(
        None, description='SQL query of a chart, KPI or table tile.', max_length=100000
    )
    chart_config: DashboardChartConfigDto | None = Field(
        None, alias='chartConfig', description='Chart settings of a chart tile; null clears them.'
    )
    format: DashboardValueFormat | None = Field(None, description='Display format of a KPI value.')
    markdown: str | None = Field(
        None, description='Content of a markdown tile.', max_length=1000000
    )
    filter_type: DashboardFilterType | None = Field(
        None,
        alias='filterType',
        description='Use only the listed editor filter types. Configure a compatible defaultValue in the same patch.',
    )
    required: bool | None = Field(
        None, description='Whether the filter needs a value before tiles run.'
    )
    options: list[Option] | None = Field(None, description='Fixed choices of a dropdown filter.')
    allow_multiple: bool | None = Field(
        None, alias='allowMultiple', description='Whether a dropdown filter accepts several values.'
    )
    quotation: DashboardQuotationStyle | None = Field(
        None, description='How the filter value is quoted when inserted into SQL.'
    )
    regex: str | None = Field(
        None, description='Pattern a text filter value must match.', max_length=500
    )
    options_query: DashboardFilterOptionsQueryPatchDto | None = Field(
        None,
        alias='optionsQuery',
        description='Query that supplies the choices of a query dropdown filter.',
    )
    default_value: str | float | bool | DefaultValue | DefaultValue1 | None = Field(
        None,
        alias='defaultValue',
        description='Use { start, end } for date/datetime ranges; null clears the default. The value must match the filterType and allowMultiple setting.',
    )
    layout: DashboardElementLayoutDto | None = Field(
        None, description='New grid position of the element.'
    )


class DashboardElementResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    dashboard_id: str = Field(..., alias='dashboardId')
    draft_revision: int = Field(
        ...,
        alias='draftRevision',
        description='Current draft revision; pass it as expectedRevision on the next write.',
    )
    element: DashboardElementDto


class DiscoverRequestDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    url: str = Field(
        ...,
        description='MCP server URL to query for available tools.',
        examples=['https://api.example.com/mcp'],
    )
    auth: McpAuthConfigDto = Field(
        ..., description='Auth configuration to use when calling the MCP server.'
    )


class EvaluationConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    enabled: bool = Field(..., description='Whether scheduled evaluations are enabled')
    cadence: EvaluationCadenceDto | None = Field(None, description='Schedule cadence configuration')
    judge_model: str | None = Field(
        None,
        alias='judgeModel',
        description='Model ID for the judge LLM',
        examples=['openai/gpt-4o'],
    )
    judge_guidance: str | None = Field(
        None, alias='judgeGuidance', description='Custom guidance for the judge LLM'
    )
    notifications: EvaluationNotificationsDto = Field(
        ..., description='Regression notification settings'
    )


class ListConnectionsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    connections: list[ConnectionDto] = Field(
        ...,
        description='Page of integration connections the caller can `use`. Connections the caller cannot access are filtered out (not enumerated).',
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page. Pass as `pageToken` on the next request.',
    )


class ListContextItemsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_items: list[ContextItemDto] = Field(
        ...,
        alias='contextItems',
        description='Page of context items. Empty when no items match the filter.',
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page. Pass as `pageToken` on the next request. Required-but-nullable — the field is always present on every response.',
        examples=['eyJjcmVhdGVkQXQiOiIyMDI2LTA1LTAxIiwidWlkIjoiYWJjIn0'],
    )
    total_count: int | None = Field(
        None,
        alias='totalCount',
        description='Approximate total count of matching items (when known). Some filter combinations skip this for cost reasons.',
        examples=[142],
    )


class ListCustomContextItemsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_items: list[ContextItemDto] = Field(
        ..., alias='contextItems', description='Page of custom context items.'
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page.',
    )
    total_count: int | None = Field(
        ...,
        alias='totalCount',
        description='Approximate total count of matching custom context items, when known.',
    )


class ListDashboardsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    dashboards: list[DashboardDto] = Field(
        ...,
        description='Active view: published dashboards the caller can use. Draft view: dashboards the caller can manage. Each has its full definition; not paginated.',
    )


class ListMcpConnectionsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    next_page_token: str | None = Field(..., alias='nextPageToken')
    connections: list[McpConnectionDto] = Field(
        ..., description='MCP connections attached to this scope.'
    )


class ListMemberGroupsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    groups: list[MemberGroupDto]


class ListScopeAccessRequestsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    requests: list[ScopeAccessRequestDto]
    next_page_token: str | None = Field(..., alias='nextPageToken')


class ListSupportTicketsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    tickets: list[SupportTicketDto]


class ListUsageResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    org_id: str = Field(..., description='Organization id (`org_xxx`) the result is scoped to.')
    since: str
    until: str
    rollup: Rollup
    group_by: GroupBy = Field(..., description='Dimension that was grouped by in this response.')
    buckets: list[UsageBucketDto]
    totals: UsageTotalsDto
    entities: list[UsageEntityDto] | None = Field(
        None,
        description='Present when grouping by scope or workflow. One entry per scope or workflow id in `buckets`, saying whether you can access it. Unattributed usage (`group_value` `""`) and Modus chat (`chat`) are not scopes or workflows and have no entry. A restricted or deleted entry exposes only its id and owner.',
    )


class PatchSkillMcpConfigResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    config: SkillMcpInterfaceConfigResponseDto = Field(
        ..., description='MCP config in effect on the scope draft.'
    )


class PublishDashboardResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    dashboard: DashboardDto = Field(
        ..., description='The dashboard in its active view after publishing.'
    )
    version: DashboardVersionDto = Field(..., description='The version that was just published.')


class ScopeMcpInterfaceDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ..., description='Interface id.', examples=['00000000-0000-4000-a000-000000000500']
    )
    type: ScopeMcpInterfaceType = Field(
        ..., description='Interface type. A scope has an MCP interface only.', examples=['mcp']
    )
    name: str = Field(..., description='Display name.', examples=['MCP Server'])
    config: SkillMcpInterfaceConfigResponseDto = Field(
        ..., description='Core tools and tool exposure as they take effect.'
    )


class SkillVariationDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expected_output: str = Field(
        ...,
        alias='expectedOutput',
        description='Free-form expected-output prompt that constrains the scope’s reply.',
        examples=['A 3-bullet summary highlighting churn risk drivers.'],
    )
    instructions: list[str] = Field(
        ...,
        description='Ordered list of instruction blocks. Each entry is a free-form string the builder rendered into the system prompt.',
        examples=[['Be concise.', 'Always justify the score.']],
    )
    instruction_rules: list[InstructionRuleDto] | None = Field(
        None,
        alias='instructionRules',
        description='Full ordered list for managers when instructions have audiences. The instructions field contains only lines applicable to the caller.',
    )
    model: str = Field(
        ...,
        description='Provider-prefixed model id. The orchestrator routes by prefix.',
        examples=['anthropic/claude-sonnet-4.6'],
    )
    model_settings: ModelSettingsDto | None = Field(
        None,
        alias='modelSettings',
        description='Model-specific runtime controls such as reasoning effort and context window.',
    )
    toolset: dict[str, Any] = Field(
        ...,
        description='Map of tool key to configuration. Integrations use `<platform>.byConnection[connectionUuid] = { actions, rules? }`, plus `<platform>.personal = { actions, rules? }` for actions run on each runner’s own personal connection; SQL platforms grant `query`. General tools and MCP configurations keep their own formats.',
        examples=[{'postgresql': {'byConnection': {'11111111-1111-4111-8111-111111111111': {'actions': ['query']}}}, 'web_search': {'enabled': True}}],
    )
    connection_set: list[ConnectionSetItemReadDto] = Field(
        ...,
        alias='connectionSet',
        description='Connections attached to this variation, one entry per connection. Its `preferences` say what the scope reads under it; an entry with `preferences` can be sent back as it is on update. Drop an entry without them (a deleted connection) first.',
    )
    context_selections: list[dict[str, Any]] = Field(
        ...,
        alias='contextSelections',
        description='Context selections attached to the variation. Free-form builder objects.',
    )
    evaluations: list[EvaluationCaseDto] = Field(
        ..., description='Evaluation cases saved for this variation.'
    )
    interfaces: list[ScopeMcpInterfaceDto] = Field(
        ...,
        description='MCP interface for this scope. Each row has an id, type mcp, a name, and a config.',
    )
    supervision_subordinate_ids: list[str] = Field(
        ...,
        alias='supervisionSubordinateIds',
        description='IDs of scopes supervised by this scope (when it is a manager). Stringified for wire stability.',
        examples=[['12', '17']],
    )
    supervision_subordinate_descriptions: dict[str, str] = Field(
        ...,
        alias='supervisionSubordinateDescriptions',
        description='Map of subordinateId -> manager-provided description blurb.',
        examples=[{'12': 'Reads warehouse facts', '17': 'Drafts the report'}],
    )


class SuggestionExtendedResolutionOptionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str
    edits: list[SuggestionUpdateEditDto | SuggestionLearningEditDto | SuggestionAmendLearningEditDto | SuggestionPromoteLearningEditDto | SuggestionSourceFixEditDto]


class SuggestionResolutionOptionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str
    edits: list[SuggestionUpdateEditDto | SuggestionLearningEditDto]


class UpdateAgentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str | None = Field(
        None,
        description='New display name for the workflow.',
        examples=['Daily Sales Report v2'],
        max_length=200,
        min_length=1,
    )
    type: AgentType | None = Field(
        None,
        description='Workflow type. Only `workflow` is accepted; `task` is a legacy value that create upgrades to `workflow` and update rejects (422).',
        examples=['workflow'],
    )
    description: str | None = Field(
        None,
        description='Updated description. `null` clears it to an empty string.',
        examples=['Generates a daily sales report broken down by region.'],
    )
    trigger: TriggerDto | None = Field(
        None,
        description='Updated trigger configuration. Schedule shape is fully validated; other trigger types are opaque.',
    )
    agent_selection: AgentSelectionDto | None = Field(
        None, alias='agentSelection', description='Updated workflow selection.'
    )
    workflow_structure: WorkflowStructureDto | None = Field(
        None,
        alias='workflowStructure',
        description='Updated workflow graph (nodes + edges). Unknown node/edge keys and out-of-enum node types are rejected with a 422.',
    )
    access_config: AgentAccessConfigDto | None = Field(
        None,
        alias='accessConfig',
        description='Updated access configuration. The service rejects changes that would lock the caller out of use + manage.',
    )
    disconnect_dashboard_alert: (
        bool | None
    ) = (
        Field(None, alias='disconnectDashboardAlert', description='Acknowledge that this change disconnects the workflow from its dashboard alert. Required when name, trigger or workflowStructure change on a workflow whose dashboardAlert is set.', examples=[True])
    )


class UpdateDashboardDraftDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expected_revision: int = Field(
        ...,
        alias='expectedRevision',
        description='Draft revision the change is based on; a stale value is rejected with 409.',
        ge=1,
    )
    title: str | None = Field(
        None,
        description='New dashboard title. Must contain a non-whitespace character.',
        max_length=500,
    )
    description: str | None = Field(
        None, description='New dashboard description.', max_length=10000
    )
    definition: DashboardDefinitionDto = Field(
        ..., description='Replaces the whole draft definition.'
    )


class UpdateDashboardElementDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    expected_revision: int = Field(
        ...,
        alias='expectedRevision',
        description='Draft revision the change is based on; a stale value is rejected with 409.',
        ge=1,
    )
    patch: DashboardElementPatchDto = Field(
        ..., description='Fields to change; include at least one.'
    )


class UpdateSkillDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    name: str | None = Field(
        None,
        description='New display name for the scope.',
        examples=['Customer Churn Analyzer v2'],
        max_length=200,
        min_length=1,
    )
    description: str | None = Field(
        None,
        description='Updated description. `null` clears it to an empty string.',
        examples=['Predicts churn risk over a 180-day window.'],
    )
    expected_output: str | None = Field(
        None,
        alias='expectedOutput',
        description='Updated expected-output summary, used when this scope is supervised. `null` clears it to an empty string.',
        examples=['JSON: { churn_probability: number }'],
    )
    instructions: list[str] | None = Field(
        None,
        description='Updated instruction fragments. Replaces the prior list when present; `null` clears it.',
        examples=[['You are a senior data analyst.']],
    )
    instruction_rules: list[InstructionRuleDto] | None = Field(
        None,
        alias='instructionRules',
        description='Full ordered instruction list with audiences. Use instead of instructions. Targeting never grants scope access.',
    )
    toolset: dict[str, Any] | None = Field(
        None,
        description="Map of tool key to configuration; unknown keys are rejected. Integrations require `<platform>.byConnection[connectionUuid] = { actions, rules? }`; actions are catalog action names and SQL platforms grant `query`. A platform people connect personally also takes `<platform>.personal = { actions, rules? }`, which runs on each runner’s own personal connection; a save that newly adds a personal connection's UUID to `byConnection` (or grants it new actions there) is rejected with HTTP 422. Flat entries, action-string arrays and retired keys are rejected with HTTP 422.",
        examples=[{'slack': {'byConnection': {'11111111-1111-4111-8111-111111111111': {'actions': ['send-message'], 'rules': {'allowedChannelIds': ['C1']}}}}}],
    )
    model: str | None = Field(
        None,
        description='Updated model id. Pass `null` (explicit) to clear and use the org default.',
        examples=['claude-sonnet-4-5'],
    )
    model_settings: ModelSettingsDto | None = Field(
        None,
        alias='modelSettings',
        description='Updated model-specific runtime controls. Pass `null` to clear.',
    )
    connection_set: list[ConnectionSetItemDto] | None = Field(
        None,
        alias='connectionSet',
        description='Replacement connection list. Each entry names a connection and what the scope reads under it in `preferences`; an entry without `preferences`, or with `path`, is refused with 400 `legacy_entry`. `null` clears it.',
        examples=[[{'connection_id': '11111111-1111-4111-8111-111111111111', 'preferences': {'mode': 'manual', 'include': [{'path': [{'type': 'database', 'by': 'id', 'id': 'analytics'}]}], 'exclude': []}}]],
    )
    context_selections: list[dict[str, Any]] | None = Field(
        None,
        alias='contextSelections',
        description="Updated context selections (sources / docs the scope may read). Replaces the whole list, so send every selection to keep, including the scope's own learnings. `null` clears it. For an incremental edit, use Apply selection changes to a scope.",
        examples=[[]],
    )
    interfaces: list[ScopeMcpInterfaceInputDto] | None = Field(
        None,
        description='Updated MCP interface rows. Each row has type mcp, an optional id and name, and a config of core tools and exposed integrations. Omitted id and name are assigned. Replaces the whole list; `null` clears it.',
    )
    evaluations: list[EvaluationCaseInputDto] | None = Field(
        None,
        description='Replaces the whole evaluation list; send every case to keep. Omit `id` on a new case and one is assigned. To change one case, use POST, PATCH or DELETE /api/v1/scopes/{id}/evaluations/cases. `null` clears it.',
    )
    supervision_subordinate_descriptions: dict[str, str] | None = Field(
        None,
        alias='supervisionSubordinateDescriptions',
        description='Map of subordinate scope id (stringified) to the manager-provided description blurb. Replaces the prior map when present; `null` clears it.',
        examples=[{'12': 'Reads warehouse facts', '17': 'Drafts the report'}],
    )
    access_config: AccessConfigDto | None = Field(
        None,
        alias='accessConfig',
        description='Updated access configuration. The service rejects changes that would lock the caller out of use + manage.',
    )
    manager_id: int | None = Field(
        None,
        alias='managerId',
        description='Re-parent the scope under a new manager (or remove its current manager when null). When this field is present, all other fields are ignored.',
        examples=[17],
    )


class WorkflowDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: int = Field(
        ...,
        description='Numeric workflow id (stable per-org; not reused after delete).',
        examples=[42],
    )
    slug: str = Field(
        ...,
        description='URL-safe slug used in human-readable links. Unique per org.',
        examples=['customer-churn-agent-a3f'],
    )
    name: str = Field(
        ...,
        description='Display name of the workflow. Shown in the builder and in run logs.',
        examples=['Customer Churn Analyzer'],
    )
    description: str | None = Field(
        None,
        description='Optional one-paragraph description of what this workflow does.',
        examples=['Predicts churn risk for a customer given a 90-day usage window.'],
    )
    status: ResourceLifecycleStatus = Field(
        ...,
        description='Lifecycle status. `draft` = never deployed. `active` = deployed. `deleted` = soft-deleted.',
        examples=['active'],
    )
    type: AgentType = Field(
        ...,
        description='Type of workflow. `task` = single-step scope orchestration; `workflow` = multi-step graph.',
        examples=['task'],
    )
    org_uuid: str = Field(
        ...,
        alias='orgUuid',
        description='Org UUID this workflow belongs to. Matches the caller’s principal.',
        examples=['00000000-0000-0000-0000-000000000001'],
    )
    active_variation_id: str | None = Field(
        None,
        alias='activeVariationId',
        description='Active (deployed) variation id. Null until the workflow is first deployed.',
        examples=['00000000-0000-4000-a000-000000000100'],
    )
    draft_variation_id: str | None = Field(
        None,
        alias='draftVariationId',
        description='Most recent draft variation id. Null when there is no draft pending.',
        examples=['00000000-0000-4000-a000-000000000101'],
    )
    has_unpublished_changes: bool = Field(
        ...,
        alias='hasUnpublishedChanges',
        description='True when the draft variation differs from the active variation (deploy would publish changes).',
        examples=[False],
    )
    is_enabled: bool = Field(
        ...,
        alias='isEnabled',
        description='Whether the workflow’s schedule is currently active. Toggle via the workflow schedule API.',
        examples=[True],
    )
    access_config: AgentAccessConfigDto = Field(
        ...,
        alias='accessConfig',
        description='Access configuration — who in the org can use / manage this workflow.',
    )
    pending_ownership_transfer: (
        PendingOwnershipTransferDto | None
    ) = (
        Field(None, alias='pendingOwnershipTransfer', description='Pending ownership transfer awaiting recipient acceptance. Absent when no request is in flight.')
    )
    variation: AgentVariationDto | None = Field(
        None,
        description='Variation-detail payload (`trigger`, `workflowStructure`, `agentSelection`) for the requested view. Present on detail responses; absent on list rows.',
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='Creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='Most recent update timestamp.',
        examples=['2026-05-11T10:00:00.000Z'],
    )
    deleted_at: str | None = Field(
        None,
        alias='deletedAt',
        description='Soft-delete timestamp. Null for active workflows.',
        examples=[None],
    )
    can_manage: bool = Field(
        ...,
        alias='canManage',
        description='Whether the requesting principal can manage (edit/delete/deploy/toggle) this workflow. Derived server-side from the principal + accessConfig. Always present on every Workflow response.',
        examples=[True],
    )
    can_use: bool = Field(
        ...,
        alias='canUse',
        description='Whether the requesting principal can use (run, view history of) this workflow. Derived server-side from the principal + accessConfig. Always present on every Workflow response.',
        examples=[True],
    )
    manage_denial: ManageDenial | None = Field(
        ...,
        alias='manageDenial',
        description='Why `canManage` is false, for client-facing guidance: `needs_group_manage` (shared, but no group you belong to grants Manage) or `not_owner` (private, and you are not the owner). `null` when `canManage` is true. Derived server-side from the principal + accessConfig.',
        examples=['needs_group_manage'],
    )
    dashboard_alert: AgentDashboardAlertResponseDto | None = Field(
        None,
        alias='dashboardAlert',
        description='Set when a dashboard KPI alert generated this workflow. Changing its definition requires disconnectDashboardAlert.',
    )


class WorkflowEventDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    key: str
    title: str
    filters: list[WorkflowEventFieldDto]


class WorkflowEventsDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    workflow_events: list[WorkflowEventDto] = Field(..., alias='workflowEvents')


class WorkflowRunAttachmentDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    file_name: str = Field(
        ...,
        alias='fileName',
        description='File name as it was sent.',
        examples=['invoice-4471.pdf'],
    )
    mime_type: str | None = Field(
        None, alias='mimeType', description='MIME type, when known.', examples=['application/pdf']
    )
    size_bytes: int | None = Field(
        None, alias='sizeBytes', description='Size in bytes, when known.', examples=[182000]
    )
    skipped: WorkflowRunSkippedAttachmentDto | None = Field(
        None, description='Set when the trigger received the file but did not give it to the run.'
    )


class RunConfigDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    write_approval: WriteApprovalScopeDto | None = Field(
        None,
        alias='writeApproval',
        description='Auto-approve only the listed tools in this conversation, including with different inputs; omit to ask each time. Named scopes always use their persistent tool approvals, for the acting user or workflow owner. Explicit publish or workflow approval steps still require a decision.',
    )
    model: str | None = Field(None, description='Model id, e.g. claude-sonnet-4.6.')
    model_settings: RunModelSettingsDto | None = Field(
        None, alias='modelSettings', description='Model-specific runtime controls.'
    )
    context_selections: list[dict[str, Any]] | None = Field(
        None, alias='contextSelections', description='Context selections (runtime-owned shape).'
    )
    connection_selections: list[dict[str, Any]] | None = Field(
        None,
        alias='connectionSelections',
        description='Database connection selections (runtime-owned shape).',
    )
    connection_set: list[dict[str, Any]] | None = Field(
        None,
        alias='connectionSet',
        description="Connection-set entries (runtime-owned shape): `connection_id`, and optionally `preferences` (the connection's workspace-access preferences) and `path` (a row the preferences compile to).",
    )
    connection_all_mode_ids: list[str] | None = Field(None, alias='connectionAllModeIds')
    guardrails: list[str] | None = Field(None, description='Guardrail ids applied to the run.')
    toolset: dict[str, Any] | None = Field(None, description='Map of tool name to tool config.')
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    composer_file_offload: bool | None = Field(
        None, alias='composerFileOffload', description='Set false to keep composer output inline.'
    )


class RunEnvelopeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The user message to send.')
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None


class SkillRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The user message to send.')
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    subordinate_skill_ids: list[int] | None = Field(
        None,
        alias='subordinateSkillIds',
        description='Subordinate scope ids for an unsaved supervisor-scope draft test.',
    )


class AgentDeployResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    workflow: WorkflowDto = Field(
        ...,
        description='The workflow after the deploy. `hasUnpublishedChanges` is false and `activeVariationId` matches the newly-published variation.',
    )
    deployed_at: str = Field(
        ...,
        alias='deployedAt',
        description='Server-side timestamp at which the deploy completed.',
        examples=['2026-05-11T10:00:00.000Z'],
    )


class BatchGetContextItemsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    context_items: list[ContextItemDto] = Field(..., alias='contextItems')


class ContextSuggestionDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str
    fingerprint: str
    title: str
    problem: str
    priority: int
    reason: ContextSuggestionReason | None = Field(
        None,
        description='Why the suggestion exists. Absent on suggestions published before reasons were recorded.',
    )
    status: ContextSuggestionStatus = Field(
        ...,
        description='`obsolete`: closed automatically because its change is already in place. Suggestions about a deleted item are not listed.',
    )
    source_state: ContextSuggestionSourceState | None = Field(
        None,
        alias='sourceState',
        description='Whether the text an open suggestion quotes or would replace is still in its items. Approving a `changed` suggestion requires `acceptChangedSources`.',
    )
    recommended_resolution: str = Field(..., alias='recommendedResolution')
    alternative_resolutions: list[str] = Field(..., alias='alternativeResolutions')
    evidence: list[SuggestionEvidenceDto] | None = None
    proposed_change: SuggestionProposedChangeDto | None = Field(None, alias='proposedChange')
    resolution_options: list[SuggestionResolutionOptionDto] | None = Field(
        None, alias='resolutionOptions'
    )
    extended_resolution_options: list[SuggestionExtendedResolutionOptionDto] | None = Field(
        None,
        alias='extendedResolutionOptions',
        description='Ordered resolution options for suggestions with extended edits. Returned in place of resolutionOptions when requested.',
    )
    applied_edits: list[SuggestionAppliedUpdateDto | SuggestionAppliedLearningDto] | None = Field(
        None, alias='appliedEdits'
    )
    resolved_option_index: int | None = Field(None, alias='resolvedOptionIndex')
    resolved_at: str | None = Field(None, alias='resolvedAt')
    resolved_by: str | None = Field(None, alias='resolvedBy')
    resolved_by_display: str | None = Field(None, alias='resolvedByDisplay')
    dismissed_at: str | None = Field(None, alias='dismissedAt')
    dismissed_by: str | None = Field(None, alias='dismissedBy')
    dismissed_by_display: str | None = Field(None, alias='dismissedByDisplay')
    obsoleted_at: str | None = Field(None, alias='obsoletedAt')
    undone_at: str | None = Field(None, alias='undoneAt')
    undone_by: str | None = Field(None, alias='undoneBy')
    undone_by_display: str | None = Field(None, alias='undoneByDisplay')
    reopened_suggestion_id: str | None = Field(None, alias='reopenedSuggestionId')
    needs_review: bool | None = Field(None, alias='needsReview')


class CreateDashboardDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    title: str = Field(
        ...,
        description='Dashboard title. Must contain a non-whitespace character.',
        max_length=500,
        min_length=1,
    )
    description: str | None = Field(None, description='Dashboard description.', max_length=10000)
    definition: DashboardDefinitionDto = Field(
        ..., description='Tiles, filters and layout of the draft. Element ids must be unique.'
    )
    access: DashboardAccessDto | None = Field(
        None, description='Who can use and manage the dashboard.'
    )


class CreatedDashboardElementResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    dashboard_id: str = Field(..., alias='dashboardId')
    draft_revision: int = Field(
        ...,
        alias='draftRevision',
        description='Current draft revision; pass it as expectedRevision on the next write.',
    )
    element: DashboardElementDto
    id: str = Field(..., description='Id of the created element; the same as `element.id`.')


class GetAutomationRunResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: str = Field(
        ...,
        description='Composite run identifier (`workflowId:temporalRunId`).',
        examples=['wf_42_run_1:11111111-2222-3333-4444-555555555555'],
    )
    workflow_id: str = Field(
        ..., alias='workflowId', description='Workflow run identifier.', examples=['wf_42_run_1']
    )
    temporal_run_id: str | None = Field(
        None,
        alias='temporalRunId',
        description='Run identifier; a workflow may have multiple runs after a retry.',
    )
    agent_id: int = Field(..., alias='agentId', description='Parent workflow id.', examples=[42])
    agent_name: str = Field(
        ...,
        alias='agentName',
        description='Snapshot of the workflow name at the time the run was indexed.',
        examples=['Daily Sales Report'],
    )
    agent_type: AgentType = Field(
        ..., alias='agentType', description='Workflow type.', examples=['task']
    )
    status: str = Field(
        ...,
        description='Run status (running / awaiting_human / completed / error / cancelled).',
        examples=['completed'],
    )
    status_reason: StatusReason | None = Field(
        None,
        alias='statusReason',
        description='Display-only annotation of a completed run: `approval_timeout` when a human approval timed out, `agent_reported_issue` when a workflow step said it could not finish part of its task.',
    )
    trigger_type: str | None = Field(
        None,
        alias='triggerType',
        description='What started this run: `schedule`, `email`, `api`, `manual`, or the chat channel it came from.',
    )
    started_at: str | None = Field(None, alias='startedAt', description='ISO-8601 start timestamp.')
    ended_at: str | None = Field(
        None, alias='endedAt', description='ISO-8601 end timestamp; absent for in-flight runs.'
    )
    duration_ms: int | None = Field(
        None,
        alias='durationMs',
        description='Duration in milliseconds (when end timestamp is known).',
    )
    summary: str | None = Field(
        None, description='Short human-readable summary of the run outcome.'
    )
    pending_approval: dict[str, Any] | None = Field(
        None,
        alias='pendingApproval',
        description='Pending approval payload (only present when status is awaiting_human).',
    )
    source: AutomationRunSource = Field(
        ...,
        description='Where the payload was read from. `live-query` = the run is still in progress; `history` = a completed run.',
    )
    task_result: dict[str, Any] | None = Field(
        None,
        alias='taskResult',
        description='Final result of a `task`-typed workflow run. Free-form (depends on the workflow).',
    )
    task_error: str | None = Field(
        None, alias='taskError', description='Error message for a failed `task`-typed workflow run.'
    )
    workflow_nodes: list[dict[str, Any]] | None = Field(
        None,
        alias='workflowNodes',
        description='Per-node state for a `workflow`-typed workflow run.',
    )
    history_unavailable_reason: (
        str | None
    ) = (
        Field(None, alias='historyUnavailableReason', description='Set when history was unavailable; `source` will be `live-query` in that case.')
    )
    attachments: list[WorkflowRunAttachmentDto] | None = Field(
        None,
        description='Files the run was started with, and files its trigger left out. Empty when there were none.',
    )
    origin: WorkflowRunOriginDto | None = Field(None, description='Where the run came from.')


class ListAgentsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    workflows: list[WorkflowDto] = Field(
        ...,
        description='Page of workflows the caller can at least `use`. Workflows the caller cannot see are filtered out (not enumerated).',
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page. Pass as `pageToken` on the next request.',
    )


class ListSuggestionsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    suggestions: list[ContextSuggestionDto] = Field(
        ..., description='Prioritized suggestions available to the caller.'
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Continuation token for the next page, or null on the last page.',
    )


class ScopeDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    id: int = Field(
        ...,
        description='Numeric scope id (stable per-org; not reused after delete).',
        examples=[42],
    )
    slug: str = Field(
        ...,
        description='URL-safe slug used in human-readable links. Unique per org.',
        examples=['customer-churn-analyzer-a3f'],
    )
    name: str = Field(
        ...,
        description='Display name of the scope. Shown in the builder and in run logs.',
        examples=['Customer Churn Analyzer'],
    )
    description: str | None = Field(
        None,
        description='Optional one-paragraph description of what this scope does.',
        examples=['Predicts churn risk for a customer given a 90-day usage window.'],
    )
    generated_description: str | None = Field(
        None,
        alias='generatedDescription',
        description='Summary written for this scope so a caller can choose it. Null when none has been written.',
        examples=['Answers questions about warehouse revenue and churn.'],
    )
    status: ResourceLifecycleStatus = Field(
        ...,
        description='Lifecycle status. `draft` = never deployed. `active` = deployed. `deleted` = soft-deleted.',
        examples=['active'],
    )
    org_uuid: str = Field(
        ...,
        alias='orgUuid',
        description='Org UUID this scope belongs to. Matches the caller’s principal.',
        examples=['00000000-0000-0000-0000-000000000001'],
    )
    active_variation_id: str | None = Field(
        None,
        alias='activeVariationId',
        description='Active (deployed) variation id. Null until the scope is first deployed.',
        examples=['00000000-0000-4000-a000-000000000100'],
    )
    draft_variation_id: str | None = Field(
        None,
        alias='draftVariationId',
        description='Most recent draft variation id. Null when there is no draft pending.',
        examples=['00000000-0000-4000-a000-000000000101'],
    )
    has_unpublished_changes: bool = Field(
        ...,
        alias='hasUnpublishedChanges',
        description='True when the draft variation differs from the active variation (deploy would publish changes).',
        examples=[False],
    )
    access_config: AccessConfigDto = Field(
        ...,
        alias='accessConfig',
        description='Access configuration — who in the org can use / manage this scope.',
    )
    pending_ownership_transfer: (
        PendingOwnershipTransferDto | None
    ) = (
        Field(None, alias='pendingOwnershipTransfer', description='Pending ownership transfer awaiting recipient acceptance. Absent when no request is in flight.')
    )
    variation: SkillVariationDto | None = Field(
        None,
        description='Variation-detail payload (`toolset`, `instructions`, `model`, etc.) for the requested view. Present on detail responses; absent on list rows.',
    )
    created_at: str = Field(
        ...,
        alias='createdAt',
        description='Creation timestamp.',
        examples=['2026-05-01T10:00:00.000Z'],
    )
    updated_at: str = Field(
        ...,
        alias='updatedAt',
        description='Most recent update timestamp.',
        examples=['2026-05-11T10:00:00.000Z'],
    )
    deleted_at: str | None = Field(
        None,
        alias='deletedAt',
        description='Soft-delete timestamp. Null for active scopes.',
        examples=[None],
    )
    can_manage: bool = Field(
        ...,
        alias='canManage',
        description='Whether the requesting principal can manage (edit/delete/deploy) this scope. Derived server-side from the principal + accessConfig. Present on every Scope response.',
        examples=[True],
    )
    can_use: bool = Field(
        ...,
        alias='canUse',
        description='Whether the requesting principal can use (run, view history of) this scope. Derived server-side from the principal + accessConfig.',
        examples=[True],
    )
    manage_denial: ManageDenial | None = Field(
        ...,
        alias='manageDenial',
        description='Why `canManage` is false, for client-facing guidance: `needs_group_manage` (shared, but no group you belong to grants Manage) or `not_owner` (private, and you are not the owner). `null` when `canManage` is true.',
        examples=['needs_group_manage'],
    )
    validate_only: bool | None = Field(
        None,
        alias='validateOnly',
        description='Present and `true` only on an `applySelectionOps` preview (`validateOnly: true`): the `variation` below is the selection that **would** be saved, and nothing was written. Absent on every committed response. Without it a preview is indistinguishable from a commit -- the surrounding fields (`updatedAt`, `hasUnpublishedChanges`, `activeVariationId`, `draftVariationId`) all keep their stored values -- so a caller that stops here silently never saves the selection.',
        examples=[True],
    )


class AgentRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    message: str | None = Field(
        None,
        description="The run's input, which the workflow's first step receives. Omit it, or send an empty string, to trigger a run with no input.",
    )
    session_id: str | None = Field(
        None,
        alias='sessionId',
        description='A token you choose that threads runs into one conversation: send the same value on each run. Omit it for a one-off run; the server then assigns an id it does not return, so that run cannot be continued.',
    )
    config: RunConfigDto | None = Field(
        None,
        deprecated=True,
        description='Deprecated: ignored for workflow runs, whose steps use the model and tools set in the workflow. Omit it.',
    )
    file_thread_id: str | None = Field(
        None,
        alias='fileThreadId',
        deprecated=True,
        description='Deprecated and ignored: a workflow run takes its settings from the workflow. Omit it; see `message` and `sessionId` for what a run accepts.',
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        deprecated=True,
        description='Deprecated and ignored: a workflow run takes its settings from the workflow. Omit it; see `message` and `sessionId` for what a run accepts.',
    )
    experimental_features: bool | None = Field(
        None,
        alias='experimentalFeatures',
        deprecated=True,
        description='Deprecated and ignored: a workflow run takes its settings from the workflow. Omit it; see `message` and `sessionId` for what a run accepts.',
    )
    debug: bool | None = Field(
        None,
        deprecated=True,
        description='Deprecated and ignored: a workflow run takes its settings from the workflow. Omit it; see `message` and `sessionId` for what a run accepts.',
    )


class CopilotRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The user message to send.')
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    selected_node_id: str | None = Field(
        None, alias='selectedNodeId', description='Node id currently selected in the builder.'
    )


class DashboardAssistantRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The user message to send.')
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    subordinate_skill_ids: list[int] | None = Field(
        None,
        alias='subordinateSkillIds',
        description='Published subordinate Scope IDs selected in the dashboard editor.',
    )
    view: DashboardAssistantViewDto


class DashboardCopilotRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The user message to send.')
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    subordinate_skill_ids: list[int] | None = Field(
        None,
        alias='subordinateSkillIds',
        description='Published subordinate Scope IDs selected in the dashboard editor.',
    )


class FollowUpRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The user message to send.')
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    subordinate_skill_ids: list[int] | None = Field(
        None,
        alias='subordinateSkillIds',
        description='Saved scope ids to subordinate under this Modus run.',
    )
    scope_ids: list[ScopeId] | None = Field(
        None,
        alias='scopeIds',
        description='Scopes to run the follow-up with, replacing those of the run it follows. One id runs that scope, several run together, and an empty list uses no specific scope. Omit to keep the current behavior. Takes precedence over `subordinateSkillIds`. Applies only to scope and Modus chats.',
    )


class InterruptRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization the run belongs to. Omit for PAT/SDK callers — falls back to the authenticated principal's org.",
    )
    last_seen_event_id: str | None = Field(
        None,
        alias='lastSeenEventId',
        description='Redis Stream id of the last SSE frame the client rendered (see CancelRunDto).',
    )
    next_run: FollowUpRunDto = Field(
        ...,
        alias='nextRun',
        description="Follow-up turn that supersedes the current one. Its `sessionId` must be the run's conversation. Set `runId` so a retry returns the same run.",
    )


class ModusRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    message: str = Field(..., description='The user message to send.')
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    subordinate_skill_ids: list[int] | None = Field(
        None, alias='subordinateSkillIds', description='Saved scope ids to scope the Modus run to.'
    )


class ResumeRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    session_id: str = Field(
        ...,
        alias='sessionId',
        description='Opaque client-generated conversation token for continuity. The server NEVER derives the run target identity (scope/workflow/modus) from this string — target identity comes only from the request path and DTO (see RunTarget). It is used solely to thread successive turns of the same conversation together.',
    )
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization id. Ignored for authenticated callers — the server uses the principal's org.",
    )
    version: Version | None = Field(
        None, description='Saved version to run (scope/workflow; ignored for Modus).'
    )
    file_thread_id: str | None = Field(
        None, alias='fileThreadId', description='Document-scoped conversation thread id.'
    )
    config: RunConfigDto | None = None
    attachments: AttachmentsDto | None = None
    user_context: UserContextDto | None = Field(None, alias='userContext')
    supplemental_context: SupplementalContextDto | None = Field(None, alias='supplementalContext')
    source: RunSource | None = Field(None, description='Origin of the run.')
    run_id: str | None = Field(
        None, alias='runId', description='Client-supplied run id (Idempotency-Key header wins).'
    )
    stream_protocol_version: StreamProtocolVersion | None = Field(
        None,
        alias='streamProtocolVersion',
        description='Streaming protocol version. Version 2 supports assistant-content replacement events.',
    )
    experimental_features: bool | None = Field(None, alias='experimentalFeatures')
    debug: bool | None = None
    message: str | None = Field(
        None,
        description='Omit it. A resume carries no new message; a non-empty message is rejected.',
    )
    decision: Decision = Field(
        ...,
        description='Decision that resumes the interrupted run. Use reauthorize with the interruptId from authorization_required and a fresh credential to continue a read. It cannot approve a write.',
    )
    interrupt_id: str | None = Field(
        None,
        alias='interruptId',
        description='Id of the pending request to answer. Required for reauthorize. Other requests remain pending.',
        min_length=1,
    )
    approval_target: ApprovalTargetDto | None = Field(
        None,
        alias='approvalTarget',
        description='The paused call an approval decision answers. Only that call is resolved; other requests remain pending. Without a target or interruptId, the first pending approval is resolved.',
    )


class DeployResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scope: ScopeDto = Field(
        ...,
        description='The scope after the deploy. `hasUnpublishedChanges` is false and `activeVariationId` matches the newly-published variation.',
    )
    deployed_at: str = Field(
        ...,
        alias='deployedAt',
        description='Server-side timestamp at which the deploy completed.',
        examples=['2026-05-11T10:00:00.000Z'],
    )


class ListSkillsResponseDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    scopes: list[ScopeDto] = Field(
        ...,
        description='Page of scopes the caller can at least `use`. Scopes the caller cannot see are filtered out (not enumerated).',
    )
    next_page_token: str | None = Field(
        ...,
        alias='nextPageToken',
        description='Opaque token for the next page; `null` when this was the last page. Pass as `pageToken` on the next request.',
    )


class EditQueuedRunDto(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel, extra="ignore")
    organization_id: str | None = Field(
        None,
        alias='organizationId',
        description="Organization the run belongs to. Omit for PAT/SDK callers — falls back to the authenticated principal's org.",
    )
    next_run: FollowUpRunDto = Field(
        ..., alias='nextRun', description='New payload replacing the queued run.'
    )


SensitivityTreeNodeDto.model_rebuild()
