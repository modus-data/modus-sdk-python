# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional, Union

from modus._config import ModusConfig
from modus._generated.models import (
    ConnectionGroupAccessResponseDto,
    ConnectionIdResponseDto,
    ConnectionSuggestionResponseDto,
    ConnectionViewsResponseDto,
    DisconnectPipedreamAccountResponse,
    EraLoadResponseDto,
    ListPipedreamAccountsResponse,
    ListPipedreamActionsResponse,
    ListPipedreamAppsResponse,
    McpServerProbeResponseDto,
    McpServersResponseDto,
    McpServerToolCountResponseDto,
    McpServerToolsResponseDto,
    PausedConnectionsPageDto,
    PlatformToolActionsResponseDto,
    ProbeConnectionResponseDto,
    RenameConnectionResponseDto,
    SaveCacheSettingsResponseDto,
    SaveConnectionGroupAccessResponseDto,
    SaveConnectionProfilesResponseDto,
    SaveConnectionSettingsResponseDto,
    SaveWorkspaceAccessPreferencesResponseDto,
    SlackChannelRefreshResponseDto,
    SlackChannelsResponseDto,
    SlackConnectionRulesResponseDto,
    TriggerOrchestratorResponseDto,
    WorkspaceTreeDisplayLabelsResponseDto,
    WorkspaceTreePageResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types import (
    CompleteMcpServerAuthorization,
    ConnectionAdminConsent,
    ConnectionAdminConsentResult,
    ConnectionAuthorization,
    ConnectionAuthorizationRequest,
    ConnectionCredentialTest,
    ConnectionCredentialValidation,
    ConnectionSetup,
    ConnectionSetupCompletion,
    ConnectionSetupResult,
    ConnectionSuggestionRequest,
    IntegrationAppAuthorization,
    McpServerAuthorization,
    McpServerAuthorizationResult,
    McpServerConnected,
    McpServerCredential,
    McpServerProbeRequest,
    McpServerUnsavedTest,
    RemovedConnectionAuthentication,
    RenameConnection,
    ResolveWorkspaceTreeDisplays,
    SavedMcpServer,
    SaveMcpServer,
    UpdateConnectionCachePolicy,
    UpdateConnectionGroupAccess,
    UpdateConnectionProfiles,
    UpdateConnectionSettings,
    UpdateWorkspaceAccess,
)


class _ConnectionsResourceBase:
    """Generated base for the management ``connections`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def delete(self, connection_id: Union[int, str]) -> ConnectionIdResponseDto:
        """
        Delete a connection.

        Deletes a connection and starts cleanup. Personal connections require their owner; other
        connections require management access.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionManagementController_deleteManagedConnection",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return ConnectionIdResponseDto.model_validate(raw)

    def get_slack_rules(self, connection_id: Union[int, str]) -> SlackConnectionRulesResponseDto:
        """
        Get Slack connection rules.

        **Requires:** ``context:read``
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SlackConnectionController_slackConnectionRules",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return SlackConnectionRulesResponseDto.model_validate(raw)

    def refresh_slack_channels(
        self,
        connection_id: Union[int, str],
    ) -> SlackChannelRefreshResponseDto:
        """
        Refresh Slack channels.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SlackConnectionController_refreshInventory",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return SlackChannelRefreshResponseDto.model_validate(raw)

    def list_paused(self) -> PausedConnectionsPageDto:
        """
        List paused connections.

        Lists paused connections visible to the caller.

        **Requires:** ``context:read``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionManagementController_listPausedOverview",
            ),
            self._config.max_retries,
        )
        return PausedConnectionsPageDto.model_validate(raw)

    def list_views(
        self,
        *,
        limit: Optional[int] = None,
        categories: Optional[_List[str]] = None,
        operation: Optional[str] = None,
        connection_ids: Optional[_List[str]] = None,
        include_disabled: Optional[bool] = None,
        connection_type: Optional[str] = None,
    ) -> ConnectionViewsResponseDto:
        """
        List connection views.

        Lists saved connections. A row with ``accessDenied: true`` (no Use) carries only its
        identity. ``canManage: true`` means you hold Manage, which lets you edit the connection and
        wire it into scopes; a usable row with no ``error`` and ``canManage: false`` returns
        ``settings: {}``.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if limit is not None:
            query["limit"] = limit
        if categories is not None:
            query["categories"] = categories
        if operation is not None:
            query["operation"] = operation
        if connection_ids is not None:
            query["connectionIds"] = connection_ids
        if include_disabled is not None:
            query["includeDisabled"] = include_disabled
        if connection_type is not None:
            query["connectionType"] = connection_type
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_views",
                query=query,
            ),
            self._config.max_retries,
        )
        return ConnectionViewsResponseDto.model_validate(raw)

    def get_access(self, connection_id: Union[int, str]) -> ConnectionGroupAccessResponseDto:
        """
        Get connection group access.

        Returns each group's grant. ``use`` lets the group's members reach the connection through
        scopes; ``manage`` also lets them edit it, change its access and wire it into scopes, and
        always includes ``use``. Needs a role that can view integrations, and Use on the connection.

        **Requires:** ``context:read``
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_getAccess",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return ConnectionGroupAccessResponseDto.model_validate(raw)

    def update_access(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionGroupAccess,
    ) -> SaveConnectionGroupAccessResponseDto:
        """
        Update connection group access.

        Replaces the groups' grants; ``{use: false, manage: true}`` is stored as Use and Manage.
        Where separate grants are enabled, ``{use: true, manage: false}`` grants Use only, and
        returns 400 unless a group with members keeps ``manage`` and you keep it too.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionGroupAccess`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_updateAccess",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveConnectionGroupAccessResponseDto.model_validate(raw)

    def list_apps(
        self,
        *,
        search: Optional[str] = None,
        after: Optional[str] = None,
        before: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> ListPipedreamAppsResponse:
        """
        List integration apps.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if search is not None:
            query["search"] = search
        if after is not None:
            query["after"] = after
        if before is not None:
            query["before"] = before
        if limit is not None:
            query["limit"] = limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "PipedreamController_listApps",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListPipedreamAppsResponse.model_validate(raw)

    def list_app_actions(
        self,
        slug: Union[int, str],
        *,
        q: Optional[str] = None,
        after: Optional[str] = None,
        before: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> ListPipedreamActionsResponse:
        """
        List integration app actions.

        **Requires:** ``context:read``
        """
        validate_id(slug, name="slug")
        query: dict = {}
        if q is not None:
            query["q"] = q
        if after is not None:
            query["after"] = after
        if before is not None:
            query["before"] = before
        if limit is not None:
            query["limit"] = limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "PipedreamController_listActions",
                path_params={"slug": slug},
                query=query,
            ),
            self._config.max_retries,
        )
        return ListPipedreamActionsResponse.model_validate(raw)

    def update_profiles(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionProfiles,
    ) -> SaveConnectionProfilesResponseDto:
        """
        Update connection profiles.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionProfiles`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_updateProfiles",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveConnectionProfilesResponseDto.model_validate(raw)

    def update_workspace_access(
        self,
        connection_id: Union[int, str],
        request: UpdateWorkspaceAccess,
    ) -> SaveWorkspaceAccessPreferencesResponseDto:
        """
        Update workspace access.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateWorkspaceAccess`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_updateWorkspaceAccess",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveWorkspaceAccessPreferencesResponseDto.model_validate(raw)

    def update_cache_policy(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionCachePolicy,
    ) -> SaveCacheSettingsResponseDto:
        """
        Update connection cache policy.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionCachePolicy`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_updateCachePolicy",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveCacheSettingsResponseDto.model_validate(raw)

    def update_name(
        self,
        connection_id: Union[int, str],
        request: RenameConnection,
    ) -> RenameConnectionResponseDto:
        """
        Rename a connection.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`RenameConnection`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_updateName",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RenameConnectionResponseDto.model_validate(raw)

    def list_tree_children(
        self,
        connection_id: Union[int, str],
        *,
        object_type: str,
        cursor: Optional[str] = None,
        page_size: Optional[int] = None,
        parent: Optional[str] = None,
    ) -> WorkspaceTreePageResponseDto:
        """
        List workspace tree children.

        **Requires:** ``context:read``

        Args:
            object_type: The tree family whose nodes are listed.
            cursor: Continuation token from a previous page.
            parent: Typed id-path of the parent node; omit for the roots.
        """
        validate_id(connection_id, name="connection_id")
        query: dict = {"objectType": object_type}
        if cursor is not None:
            query["cursor"] = cursor
        if page_size is not None:
            query["pageSize"] = page_size
        if parent is not None:
            query["parent"] = parent
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionCapabilitiesController_treeChildren",
                path_params={"connectionId": connection_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return WorkspaceTreePageResponseDto.model_validate(raw)

    def search_tree(
        self,
        connection_id: Union[int, str],
        *,
        object_type: str,
        cursor: Optional[str] = None,
        page_size: Optional[int] = None,
        query: str,
    ) -> WorkspaceTreePageResponseDto:
        """
        Search a connection workspace tree.

        **Requires:** ``context:read``

        Args:
            cursor: Continuation token from a previous page.
        """
        validate_id(connection_id, name="connection_id")
        _request_query: dict = {"objectType": object_type, "query": query}
        if cursor is not None:
            _request_query["cursor"] = cursor
        if page_size is not None:
            _request_query["pageSize"] = page_size
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionCapabilitiesController_treeSearch",
                path_params={"connectionId": connection_id},
                query=_request_query,
            ),
            self._config.max_retries,
        )
        return WorkspaceTreePageResponseDto.model_validate(raw)

    def list_actions(
        self,
        platform: Union[int, str],
        *,
        connection_mode: Optional[str] = None,
        connection_id: Optional[str] = None,
    ) -> PlatformToolActionsResponseDto:
        """
        List integration actions.

        **Requires:** ``context:read``
        """
        validate_id(platform, name="platform")
        query: dict = {}
        if connection_mode is not None:
            query["connectionMode"] = connection_mode
        if connection_id is not None:
            query["connectionId"] = connection_id
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "HostedConnectionsController_listActions",
                path_params={"platform": platform},
                query=query,
            ),
            self._config.max_retries,
        )
        return PlatformToolActionsResponseDto.model_validate(raw)

    def list_mcp_servers(self) -> McpServersResponseDto:
        """
        List MCP servers.

        Lists the MCP server connections visible to the caller.

        **Requires:** ``context:read``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_list",
            ),
            self._config.max_retries,
        )
        return McpServersResponseDto.model_validate(raw)

    def probe_mcp_server(self, request: McpServerProbeRequest) -> McpServerProbeResponseDto:
        """
        Probe an MCP server.

        Checks an MCP server URL for reachability and supported authentication.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`McpServerProbeRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_probe",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerProbeResponseDto.model_validate(raw)

    def test_unsaved_mcp_server(
        self,
        request: McpServerUnsavedTest,
    ) -> McpServerToolCountResponseDto:
        """
        Test an MCP server.

        Tests an unsaved MCP server configuration using supplied credentials.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`McpServerUnsavedTest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_testUnsaved",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerToolCountResponseDto.model_validate(raw)

    def test_mcp_server(self, connection_id: Union[int, str]) -> McpServerToolCountResponseDto:
        """
        Test a saved MCP server.

        Tests a saved MCP server connection available to the caller.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            connection_id: MCP server connection UUID.
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_test",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerToolCountResponseDto.model_validate(raw)

    def refresh_mcp_server_tools(self, connection_id: Union[int, str]) -> McpServerToolsResponseDto:
        """
        Refresh MCP server tools.

        Refreshes the tool snapshot for a saved MCP server connection.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            connection_id: MCP server connection UUID.
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_refreshTools",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerToolsResponseDto.model_validate(raw)

    def update_settings(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionSettings,
    ) -> SaveConnectionSettingsResponseDto:
        """
        Update connection settings.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionSettings`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionCapabilitiesController_updateSettings",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveConnectionSettingsResponseDto.model_validate(raw)

    def probe(self, connection_id: Union[int, str]) -> ProbeConnectionResponseDto:
        """
        Probe a connection.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_probePublic",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return ProbeConnectionResponseDto.model_validate(raw)

    def start_discovery(self, connection_id: Union[int, str]) -> TriggerOrchestratorResponseDto:
        """
        Start connection discovery.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_startDiscovery",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return TriggerOrchestratorResponseDto.model_validate(raw)

    def disconnect_account(self, account_id: Union[int, str]) -> DisconnectPipedreamAccountResponse:
        """
        Disconnect an integration account.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(account_id, name="account_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "PipedreamController_disconnectAccount",
                path_params={"accountId": account_id},
            ),
            self._config.max_retries,
        )
        return DisconnectPipedreamAccountResponse.model_validate(raw)

    def resolve_tree_displays(
        self,
        connection_id: Union[int, str],
        request: ResolveWorkspaceTreeDisplays,
    ) -> WorkspaceTreeDisplayLabelsResponseDto:
        """
        Resolve workspace tree display labels.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`ResolveWorkspaceTreeDisplays`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionCapabilitiesController_resolveDisplays",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return WorkspaceTreeDisplayLabelsResponseDto.model_validate(raw)

    def load_test_environment(self) -> EraLoadResponseDto:
        """
        Load a test environment.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "EraConnectionsController_load",
                json_body={},
            ),
            self._config.max_retries,
        )
        return EraLoadResponseDto.model_validate(raw)

    def list_slack_channels(
        self,
        connection_id: Union[int, str],
        *,
        search_query: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> SlackChannelsResponseDto:
        """
        List Slack channels.

        **Requires:** ``context:read``
        """
        validate_id(connection_id, name="connection_id")
        query: dict = {}
        if search_query is not None:
            query["searchQuery"] = search_query
        if offset is not None:
            query["offset"] = offset
        if limit is not None:
            query["limit"] = limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SlackConnectionController_slackChannels",
                path_params={"connectionId": connection_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return SlackChannelsResponseDto.model_validate(raw)

    def suggest_setup(
        self,
        platform: Union[int, str],
        request: ConnectionSuggestionRequest,
    ) -> ConnectionSuggestionResponseDto:
        """
        Get connection setup suggestions.

        **Requires:** ``context:read``

        Args:
            request: Request body; see :class:`ConnectionSuggestionRequest`.
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSuggestionsController_suggestion",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionSuggestionResponseDto.model_validate(raw)

    def list_account_summaries(
        self,
        *,
        app: Optional[str] = None,
        oauth_app_id: Optional[str] = None,
        after: Optional[str] = None,
        before: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> ListPipedreamAccountsResponse:
        """
        List connected integration accounts.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if app is not None:
            query["app"] = app
        if oauth_app_id is not None:
            query["oauthAppId"] = oauth_app_id
        if after is not None:
            query["after"] = after
        if before is not None:
            query["before"] = before
        if limit is not None:
            query["limit"] = limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "PipedreamController_listAccountSummaries",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListPipedreamAccountsResponse.model_validate(raw)

    def get_setup(self, platform: Union[int, str]) -> ConnectionSetup:
        """
        Get integration connection setup requirements.

        Returns supported authentication methods and their input schemas. Use these method names and
        fields to test credentials or start authorization, then complete setup.

        **Requires:** ``context:read``

        Example:
            >>> result = mgmt.connections.get_setup('snowflake')
        """
        validate_id(platform, name="platform")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_setup",
                path_params={"platform": platform},
            ),
            self._config.max_retries,
        )
        return ConnectionSetup.model_validate(raw)

    def start_authorization(
        self,
        platform: Union[int, str],
        request: ConnectionAuthorizationRequest,
    ) -> ConnectionAuthorization:
        """
        Start a connection setup session.

        Returns an authorization URL and session ID. Open the URL, authorize with the provider, then
        complete setup with the session ID. Supply connectionId to reconnect.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            platform: Catalog platform key.
            request: Request body; see :class:`ConnectionAuthorizationRequest`.

        Example:
            >>> from modus.management.types import ConnectionAuthorizationRequest
            >>> request = ConnectionAuthorizationRequest.model_validate({'method': 'app', 'mode': 'workspace'})
            >>> result = mgmt.connections.start_authorization('github', request)
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_session",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionAuthorization.model_validate(raw)

    def test_credentials(
        self,
        platform: Union[int, str],
        request: ConnectionCredentialTest,
    ) -> ConnectionCredentialValidation:
        """
        Test connection credentials.

        Validates supplied connection details without saving a connection. Read the platform setup
        requirements for its method names and input fields.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            platform: Catalog platform key.
            request: Request body; see :class:`ConnectionCredentialTest`.

        Example:
            >>> from modus.management.types import ConnectionCredentialTest
            >>> request = ConnectionCredentialTest.model_validate({'method': 'password', 'mode': 'workspace', 'inputs': {'account_identifier': 'YOUR_ACCOUNT', 'username': 'READER', 'warehouse_name': 'ANALYTICS_WH', 'password': 'YOUR_PASSWORD'}})
            >>> result = mgmt.connections.test_credentials('snowflake', request)
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_probe",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionCredentialValidation.model_validate(raw)

    def complete_setup(
        self,
        platform: Union[int, str],
        request: ConnectionSetupCompletion,
    ) -> ConnectionSetupResult:
        """
        Create or reconnect an integration connection.

        Validates and saves supplied credentials or a completed authorization session. Omit
        connectionId to create; supply it to update. Use workspace access and discovery operations
        to finish data selection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            platform: Catalog platform key.
            request: Request body; see :class:`ConnectionSetupCompletion`.

        Example:
            >>> from modus.management.types import ConnectionSetupCompletion
            >>> request = ConnectionSetupCompletion.model_validate({'method': 'password', 'mode': 'workspace', 'submission': {'inputs': {'account_identifier': 'YOUR_ACCOUNT', 'username': 'READER', 'warehouse_name': 'ANALYTICS_WH', 'password': 'YOUR_PASSWORD'}}})
            >>> result = mgmt.connections.complete_setup('snowflake', request)
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_complete",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionSetupResult.model_validate(raw)

    def record_admin_consent(self, request: ConnectionAdminConsent) -> ConnectionAdminConsentResult:
        """
        Record connection admin consent.

        Records the provider callback state and tenant for a pending Microsoft admin-consent
        session. Complete setup after consent is recorded.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            request: Request body; see :class:`ConnectionAdminConsent`.

        Example:
            >>> from modus.management.types import ConnectionAdminConsent
            >>> request = ConnectionAdminConsent.model_validate({'state': 'session', 'tenant': 'tenant'})
            >>> result = mgmt.connections.record_admin_consent(request)
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_recordConsent",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionAdminConsentResult.model_validate(raw)

    def add_authentication(
        self,
        connection_id: Union[int, str],
        method: Union[int, str],
    ) -> ConnectionAuthorization:
        """
        Start adding connection authentication.

        Returns an authorization URL for an additional authentication method on an existing
        connection. Complete setup with the returned session ID.

        **Requires:** one of ``connections:manage``, ``context:write``

        Example:
            >>> result = mgmt.connections.add_authentication('CONNECTION_ID', 'oauth')
        """
        validate_id(connection_id, name="connection_id")
        validate_id(method, name="method")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_addedAuthSession",
                path_params={"connectionId": connection_id, "method": method},
            ),
            self._config.max_retries,
        )
        return ConnectionAuthorization.model_validate(raw)

    def reconnect_authentication(
        self,
        connection_id: Union[int, str],
        method: Union[int, str],
    ) -> ConnectionAuthorization:
        """
        Reconnect connection authentication.

        Returns an authorization URL to reconnect an existing additional authentication method.
        Complete setup with the returned session ID.

        **Requires:** one of ``connections:manage``, ``context:write``

        Example:
            >>> result = mgmt.connections.reconnect_authentication('CONNECTION_ID', 'oauth')
        """
        validate_id(connection_id, name="connection_id")
        validate_id(method, name="method")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_addedAuthReconnectSession",
                path_params={"connectionId": connection_id, "method": method},
            ),
            self._config.max_retries,
        )
        return ConnectionAuthorization.model_validate(raw)

    def remove_authentication(
        self,
        connection_id: Union[int, str],
        auth_id: Union[int, str],
    ) -> RemovedConnectionAuthentication:
        """
        Remove connection authentication.

        Revokes an additional authentication method. Removing a required authentication method also
        deletes the connection.

        **Requires:** one of ``connections:manage``, ``context:write``

        Example:
            >>> result = mgmt.connections.remove_authentication('CONNECTION_ID', 'AUTH_ID')
        """
        validate_id(connection_id, name="connection_id")
        validate_id(auth_id, name="auth_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionLifecycleController_removeAddedAuth",
                path_params={"connectionId": connection_id, "authId": auth_id},
            ),
            self._config.max_retries,
        )
        return RemovedConnectionAuthentication.model_validate(raw)

    def start_app_authorization(self) -> IntegrationAppAuthorization:
        """
        Start integration app authorization.

        Returns a short-lived connect link and token for the organization. Open the link to
        authorize an app, then list connected accounts to retrieve the new account.

        **Requires:** one of ``connections:manage``, ``context:write``

        Example:
            >>> result = mgmt.connections.start_app_authorization()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "PipedreamController_createConnectToken",
            ),
            self._config.max_retries,
        )
        return IntegrationAppAuthorization.model_validate(raw)

    def create_mcp_server(self, request: SaveMcpServer) -> SavedMcpServer:
        """
        Create an MCP server.

        Creates an MCP server connection using the supplied configuration.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            request: Request body; see :class:`SaveMcpServer`.

        Example:
            >>> from modus.management.types import SaveMcpServer
            >>> request = SaveMcpServer.model_validate({'name': 'Tools', 'mcp_url': 'https://example.com/mcp', 'auth_method': 'token', 'identity': 'workspace', 'token': 'example-secret'})
            >>> result = mgmt.connections.create_mcp_server(request)
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedMcpServer.model_validate(raw)

    def update_mcp_server(
        self,
        connection_id: Union[int, str],
        request: SaveMcpServer,
    ) -> SavedMcpServer:
        """
        Update an MCP server.

        Updates an MCP server connection the caller may manage.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.
            request: Request body; see :class:`SaveMcpServer`.

        Example:
            >>> from modus.management.types import SaveMcpServer
            >>> request = SaveMcpServer.model_validate({'name': 'Tools', 'mcp_url': 'https://example.com/mcp', 'auth_method': 'token', 'identity': 'workspace', 'token': 'example-secret'})
            >>> result = mgmt.connections.update_mcp_server('CONNECTION_ID', request)
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_update",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedMcpServer.model_validate(raw)

    def save_mcp_server_credential(
        self,
        connection_id: Union[int, str],
        request: McpServerCredential,
    ) -> McpServerConnected:
        """
        Save a personal MCP credential.

        Saves the caller’s personal credential for an MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.
            request: Request body; see :class:`McpServerCredential`.

        Example:
            >>> from modus.management.types import McpServerCredential
            >>> request = McpServerCredential.model_validate({'token': 'example-secret'})
            >>> result = mgmt.connections.save_mcp_server_credential('CONNECTION_ID', request)
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_saveUserCredential",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerConnected.model_validate(raw)

    def delete_mcp_server_credential(self, connection_id: Union[int, str]) -> McpServerConnected:
        """
        Delete a personal MCP credential.

        Removes the caller’s personal credential from an MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.

        Example:
            >>> result = mgmt.connections.delete_mcp_server_credential('CONNECTION_ID')
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_deleteUserCredential",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerConnected.model_validate(raw)

    def start_mcp_server_authorization(
        self,
        connection_id: Union[int, str],
    ) -> McpServerAuthorization:
        """
        Start MCP server authorization.

        Starts the caller’s OAuth authorization for a personal MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.

        Example:
            >>> result = mgmt.connections.start_mcp_server_authorization('CONNECTION_ID')
        """
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_startOAuth",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerAuthorization.model_validate(raw)

    def complete_mcp_server_authorization(
        self,
        request: CompleteMcpServerAuthorization,
    ) -> McpServerAuthorizationResult:
        """
        Complete MCP server authorization.

        Completes the caller’s pending OAuth authorization for an MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            request: Request body; see :class:`CompleteMcpServerAuthorization`.

        Example:
            >>> from modus.management.types import CompleteMcpServerAuthorization
            >>> request = CompleteMcpServerAuthorization.model_validate({'state': 'session', 'code': 'code'})
            >>> result = mgmt.connections.complete_mcp_server_authorization(request)
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "McpServersController_completeOAuth",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerAuthorizationResult.model_validate(raw)


class _AsyncConnectionsResourceBase:
    """Generated base for the management ``connections`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def delete(self, connection_id: Union[int, str]) -> ConnectionIdResponseDto:
        """
        Delete a connection.

        Deletes a connection and starts cleanup. Personal connections require their owner; other
        connections require management access.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionManagementController_deleteManagedConnection",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return ConnectionIdResponseDto.model_validate(raw)

    async def get_slack_rules(
        self,
        connection_id: Union[int, str],
    ) -> SlackConnectionRulesResponseDto:
        """
        Get Slack connection rules.

        **Requires:** ``context:read``
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SlackConnectionController_slackConnectionRules",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return SlackConnectionRulesResponseDto.model_validate(raw)

    async def refresh_slack_channels(
        self,
        connection_id: Union[int, str],
    ) -> SlackChannelRefreshResponseDto:
        """
        Refresh Slack channels.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SlackConnectionController_refreshInventory",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return SlackChannelRefreshResponseDto.model_validate(raw)

    async def list_paused(self) -> PausedConnectionsPageDto:
        """
        List paused connections.

        Lists paused connections visible to the caller.

        **Requires:** ``context:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionManagementController_listPausedOverview",
            ),
            self._config.max_retries,
        )
        return PausedConnectionsPageDto.model_validate(raw)

    async def list_views(
        self,
        *,
        limit: Optional[int] = None,
        categories: Optional[_List[str]] = None,
        operation: Optional[str] = None,
        connection_ids: Optional[_List[str]] = None,
        include_disabled: Optional[bool] = None,
        connection_type: Optional[str] = None,
    ) -> ConnectionViewsResponseDto:
        """
        List connection views.

        Lists saved connections. A row with ``accessDenied: true`` (no Use) carries only its
        identity. ``canManage: true`` means you hold Manage, which lets you edit the connection and
        wire it into scopes; a usable row with no ``error`` and ``canManage: false`` returns
        ``settings: {}``.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if limit is not None:
            query["limit"] = limit
        if categories is not None:
            query["categories"] = categories
        if operation is not None:
            query["operation"] = operation
        if connection_ids is not None:
            query["connectionIds"] = connection_ids
        if include_disabled is not None:
            query["includeDisabled"] = include_disabled
        if connection_type is not None:
            query["connectionType"] = connection_type
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_views",
                query=query,
            ),
            self._config.max_retries,
        )
        return ConnectionViewsResponseDto.model_validate(raw)

    async def get_access(self, connection_id: Union[int, str]) -> ConnectionGroupAccessResponseDto:
        """
        Get connection group access.

        Returns each group's grant. ``use`` lets the group's members reach the connection through
        scopes; ``manage`` also lets them edit it, change its access and wire it into scopes, and
        always includes ``use``. Needs a role that can view integrations, and Use on the connection.

        **Requires:** ``context:read``
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_getAccess",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return ConnectionGroupAccessResponseDto.model_validate(raw)

    async def update_access(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionGroupAccess,
    ) -> SaveConnectionGroupAccessResponseDto:
        """
        Update connection group access.

        Replaces the groups' grants; ``{use: false, manage: true}`` is stored as Use and Manage.
        Where separate grants are enabled, ``{use: true, manage: false}`` grants Use only, and
        returns 400 unless a group with members keeps ``manage`` and you keep it too.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionGroupAccess`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_updateAccess",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveConnectionGroupAccessResponseDto.model_validate(raw)

    async def list_apps(
        self,
        *,
        search: Optional[str] = None,
        after: Optional[str] = None,
        before: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> ListPipedreamAppsResponse:
        """
        List integration apps.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if search is not None:
            query["search"] = search
        if after is not None:
            query["after"] = after
        if before is not None:
            query["before"] = before
        if limit is not None:
            query["limit"] = limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "PipedreamController_listApps",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListPipedreamAppsResponse.model_validate(raw)

    async def list_app_actions(
        self,
        slug: Union[int, str],
        *,
        q: Optional[str] = None,
        after: Optional[str] = None,
        before: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> ListPipedreamActionsResponse:
        """
        List integration app actions.

        **Requires:** ``context:read``
        """
        validate_id(slug, name="slug")
        query: dict = {}
        if q is not None:
            query["q"] = q
        if after is not None:
            query["after"] = after
        if before is not None:
            query["before"] = before
        if limit is not None:
            query["limit"] = limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "PipedreamController_listActions",
                path_params={"slug": slug},
                query=query,
            ),
            self._config.max_retries,
        )
        return ListPipedreamActionsResponse.model_validate(raw)

    async def update_profiles(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionProfiles,
    ) -> SaveConnectionProfilesResponseDto:
        """
        Update connection profiles.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionProfiles`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_updateProfiles",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveConnectionProfilesResponseDto.model_validate(raw)

    async def update_workspace_access(
        self,
        connection_id: Union[int, str],
        request: UpdateWorkspaceAccess,
    ) -> SaveWorkspaceAccessPreferencesResponseDto:
        """
        Update workspace access.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateWorkspaceAccess`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_updateWorkspaceAccess",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveWorkspaceAccessPreferencesResponseDto.model_validate(raw)

    async def update_cache_policy(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionCachePolicy,
    ) -> SaveCacheSettingsResponseDto:
        """
        Update connection cache policy.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionCachePolicy`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_updateCachePolicy",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveCacheSettingsResponseDto.model_validate(raw)

    async def update_name(
        self,
        connection_id: Union[int, str],
        request: RenameConnection,
    ) -> RenameConnectionResponseDto:
        """
        Rename a connection.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`RenameConnection`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_updateName",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RenameConnectionResponseDto.model_validate(raw)

    async def list_tree_children(
        self,
        connection_id: Union[int, str],
        *,
        object_type: str,
        cursor: Optional[str] = None,
        page_size: Optional[int] = None,
        parent: Optional[str] = None,
    ) -> WorkspaceTreePageResponseDto:
        """
        List workspace tree children.

        **Requires:** ``context:read``

        Args:
            object_type: The tree family whose nodes are listed.
            cursor: Continuation token from a previous page.
            parent: Typed id-path of the parent node; omit for the roots.
        """
        validate_id(connection_id, name="connection_id")
        query: dict = {"objectType": object_type}
        if cursor is not None:
            query["cursor"] = cursor
        if page_size is not None:
            query["pageSize"] = page_size
        if parent is not None:
            query["parent"] = parent
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionCapabilitiesController_treeChildren",
                path_params={"connectionId": connection_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return WorkspaceTreePageResponseDto.model_validate(raw)

    async def search_tree(
        self,
        connection_id: Union[int, str],
        *,
        object_type: str,
        cursor: Optional[str] = None,
        page_size: Optional[int] = None,
        query: str,
    ) -> WorkspaceTreePageResponseDto:
        """
        Search a connection workspace tree.

        **Requires:** ``context:read``

        Args:
            cursor: Continuation token from a previous page.
        """
        validate_id(connection_id, name="connection_id")
        _request_query: dict = {"objectType": object_type, "query": query}
        if cursor is not None:
            _request_query["cursor"] = cursor
        if page_size is not None:
            _request_query["pageSize"] = page_size
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionCapabilitiesController_treeSearch",
                path_params={"connectionId": connection_id},
                query=_request_query,
            ),
            self._config.max_retries,
        )
        return WorkspaceTreePageResponseDto.model_validate(raw)

    async def list_actions(
        self,
        platform: Union[int, str],
        *,
        connection_mode: Optional[str] = None,
        connection_id: Optional[str] = None,
    ) -> PlatformToolActionsResponseDto:
        """
        List integration actions.

        **Requires:** ``context:read``
        """
        validate_id(platform, name="platform")
        query: dict = {}
        if connection_mode is not None:
            query["connectionMode"] = connection_mode
        if connection_id is not None:
            query["connectionId"] = connection_id
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "HostedConnectionsController_listActions",
                path_params={"platform": platform},
                query=query,
            ),
            self._config.max_retries,
        )
        return PlatformToolActionsResponseDto.model_validate(raw)

    async def list_mcp_servers(self) -> McpServersResponseDto:
        """
        List MCP servers.

        Lists the MCP server connections visible to the caller.

        **Requires:** ``context:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_list",
            ),
            self._config.max_retries,
        )
        return McpServersResponseDto.model_validate(raw)

    async def probe_mcp_server(self, request: McpServerProbeRequest) -> McpServerProbeResponseDto:
        """
        Probe an MCP server.

        Checks an MCP server URL for reachability and supported authentication.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`McpServerProbeRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_probe",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerProbeResponseDto.model_validate(raw)

    async def test_unsaved_mcp_server(
        self,
        request: McpServerUnsavedTest,
    ) -> McpServerToolCountResponseDto:
        """
        Test an MCP server.

        Tests an unsaved MCP server configuration using supplied credentials.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`McpServerUnsavedTest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_testUnsaved",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerToolCountResponseDto.model_validate(raw)

    async def test_mcp_server(
        self,
        connection_id: Union[int, str],
    ) -> McpServerToolCountResponseDto:
        """
        Test a saved MCP server.

        Tests a saved MCP server connection available to the caller.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            connection_id: MCP server connection UUID.
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_test",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerToolCountResponseDto.model_validate(raw)

    async def refresh_mcp_server_tools(
        self,
        connection_id: Union[int, str],
    ) -> McpServerToolsResponseDto:
        """
        Refresh MCP server tools.

        Refreshes the tool snapshot for a saved MCP server connection.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            connection_id: MCP server connection UUID.
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_refreshTools",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerToolsResponseDto.model_validate(raw)

    async def update_settings(
        self,
        connection_id: Union[int, str],
        request: UpdateConnectionSettings,
    ) -> SaveConnectionSettingsResponseDto:
        """
        Update connection settings.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`UpdateConnectionSettings`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionCapabilitiesController_updateSettings",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SaveConnectionSettingsResponseDto.model_validate(raw)

    async def probe(self, connection_id: Union[int, str]) -> ProbeConnectionResponseDto:
        """
        Probe a connection.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_probePublic",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return ProbeConnectionResponseDto.model_validate(raw)

    async def start_discovery(
        self,
        connection_id: Union[int, str],
    ) -> TriggerOrchestratorResponseDto:
        """
        Start connection discovery.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_startDiscovery",
                path_params={"connectionId": connection_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return TriggerOrchestratorResponseDto.model_validate(raw)

    async def disconnect_account(
        self,
        account_id: Union[int, str],
    ) -> DisconnectPipedreamAccountResponse:
        """
        Disconnect an integration account.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(account_id, name="account_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "PipedreamController_disconnectAccount",
                path_params={"accountId": account_id},
            ),
            self._config.max_retries,
        )
        return DisconnectPipedreamAccountResponse.model_validate(raw)

    async def resolve_tree_displays(
        self,
        connection_id: Union[int, str],
        request: ResolveWorkspaceTreeDisplays,
    ) -> WorkspaceTreeDisplayLabelsResponseDto:
        """
        Resolve workspace tree display labels.

        **Requires:** ``context:read`` and one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`ResolveWorkspaceTreeDisplays`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionCapabilitiesController_resolveDisplays",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return WorkspaceTreeDisplayLabelsResponseDto.model_validate(raw)

    async def load_test_environment(self) -> EraLoadResponseDto:
        """
        Load a test environment.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "EraConnectionsController_load",
                json_body={},
            ),
            self._config.max_retries,
        )
        return EraLoadResponseDto.model_validate(raw)

    async def list_slack_channels(
        self,
        connection_id: Union[int, str],
        *,
        search_query: Optional[str] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> SlackChannelsResponseDto:
        """
        List Slack channels.

        **Requires:** ``context:read``
        """
        validate_id(connection_id, name="connection_id")
        query: dict = {}
        if search_query is not None:
            query["searchQuery"] = search_query
        if offset is not None:
            query["offset"] = offset
        if limit is not None:
            query["limit"] = limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SlackConnectionController_slackChannels",
                path_params={"connectionId": connection_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return SlackChannelsResponseDto.model_validate(raw)

    async def suggest_setup(
        self,
        platform: Union[int, str],
        request: ConnectionSuggestionRequest,
    ) -> ConnectionSuggestionResponseDto:
        """
        Get connection setup suggestions.

        **Requires:** ``context:read``

        Args:
            request: Request body; see :class:`ConnectionSuggestionRequest`.
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSuggestionsController_suggestion",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionSuggestionResponseDto.model_validate(raw)

    async def list_account_summaries(
        self,
        *,
        app: Optional[str] = None,
        oauth_app_id: Optional[str] = None,
        after: Optional[str] = None,
        before: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> ListPipedreamAccountsResponse:
        """
        List connected integration accounts.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if app is not None:
            query["app"] = app
        if oauth_app_id is not None:
            query["oauthAppId"] = oauth_app_id
        if after is not None:
            query["after"] = after
        if before is not None:
            query["before"] = before
        if limit is not None:
            query["limit"] = limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "PipedreamController_listAccountSummaries",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListPipedreamAccountsResponse.model_validate(raw)

    async def get_setup(self, platform: Union[int, str]) -> ConnectionSetup:
        """
        Get integration connection setup requirements.

        Returns supported authentication methods and their input schemas. Use these method names and
        fields to test credentials or start authorization, then complete setup.

        **Requires:** ``context:read``
        """
        validate_id(platform, name="platform")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_setup",
                path_params={"platform": platform},
            ),
            self._config.max_retries,
        )
        return ConnectionSetup.model_validate(raw)

    async def start_authorization(
        self,
        platform: Union[int, str],
        request: ConnectionAuthorizationRequest,
    ) -> ConnectionAuthorization:
        """
        Start a connection setup session.

        Returns an authorization URL and session ID. Open the URL, authorize with the provider, then
        complete setup with the session ID. Supply connectionId to reconnect.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            platform: Catalog platform key.
            request: Request body; see :class:`ConnectionAuthorizationRequest`.
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_session",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionAuthorization.model_validate(raw)

    async def test_credentials(
        self,
        platform: Union[int, str],
        request: ConnectionCredentialTest,
    ) -> ConnectionCredentialValidation:
        """
        Test connection credentials.

        Validates supplied connection details without saving a connection. Read the platform setup
        requirements for its method names and input fields.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            platform: Catalog platform key.
            request: Request body; see :class:`ConnectionCredentialTest`.
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_probe",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionCredentialValidation.model_validate(raw)

    async def complete_setup(
        self,
        platform: Union[int, str],
        request: ConnectionSetupCompletion,
    ) -> ConnectionSetupResult:
        """
        Create or reconnect an integration connection.

        Validates and saves supplied credentials or a completed authorization session. Omit
        connectionId to create; supply it to update. Use workspace access and discovery operations
        to finish data selection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            platform: Catalog platform key.
            request: Request body; see :class:`ConnectionSetupCompletion`.
        """
        validate_id(platform, name="platform")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_complete",
                path_params={"platform": platform},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionSetupResult.model_validate(raw)

    async def record_admin_consent(
        self,
        request: ConnectionAdminConsent,
    ) -> ConnectionAdminConsentResult:
        """
        Record connection admin consent.

        Records the provider callback state and tenant for a pending Microsoft admin-consent
        session. Complete setup after consent is recorded.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            request: Request body; see :class:`ConnectionAdminConsent`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_recordConsent",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ConnectionAdminConsentResult.model_validate(raw)

    async def add_authentication(
        self,
        connection_id: Union[int, str],
        method: Union[int, str],
    ) -> ConnectionAuthorization:
        """
        Start adding connection authentication.

        Returns an authorization URL for an additional authentication method on an existing
        connection. Complete setup with the returned session ID.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        validate_id(method, name="method")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_addedAuthSession",
                path_params={"connectionId": connection_id, "method": method},
            ),
            self._config.max_retries,
        )
        return ConnectionAuthorization.model_validate(raw)

    async def reconnect_authentication(
        self,
        connection_id: Union[int, str],
        method: Union[int, str],
    ) -> ConnectionAuthorization:
        """
        Reconnect connection authentication.

        Returns an authorization URL to reconnect an existing additional authentication method.
        Complete setup with the returned session ID.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        validate_id(method, name="method")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_addedAuthReconnectSession",
                path_params={"connectionId": connection_id, "method": method},
            ),
            self._config.max_retries,
        )
        return ConnectionAuthorization.model_validate(raw)

    async def remove_authentication(
        self,
        connection_id: Union[int, str],
        auth_id: Union[int, str],
    ) -> RemovedConnectionAuthentication:
        """
        Remove connection authentication.

        Revokes an additional authentication method. Removing a required authentication method also
        deletes the connection.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        validate_id(connection_id, name="connection_id")
        validate_id(auth_id, name="auth_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionLifecycleController_removeAddedAuth",
                path_params={"connectionId": connection_id, "authId": auth_id},
            ),
            self._config.max_retries,
        )
        return RemovedConnectionAuthentication.model_validate(raw)

    async def start_app_authorization(self) -> IntegrationAppAuthorization:
        """
        Start integration app authorization.

        Returns a short-lived connect link and token for the organization. Open the link to
        authorize an app, then list connected accounts to retrieve the new account.

        **Requires:** one of ``connections:manage``, ``context:write``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "PipedreamController_createConnectToken",
            ),
            self._config.max_retries,
        )
        return IntegrationAppAuthorization.model_validate(raw)

    async def create_mcp_server(self, request: SaveMcpServer) -> SavedMcpServer:
        """
        Create an MCP server.

        Creates an MCP server connection using the supplied configuration.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            request: Request body; see :class:`SaveMcpServer`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedMcpServer.model_validate(raw)

    async def update_mcp_server(
        self,
        connection_id: Union[int, str],
        request: SaveMcpServer,
    ) -> SavedMcpServer:
        """
        Update an MCP server.

        Updates an MCP server connection the caller may manage.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.
            request: Request body; see :class:`SaveMcpServer`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_update",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedMcpServer.model_validate(raw)

    async def save_mcp_server_credential(
        self,
        connection_id: Union[int, str],
        request: McpServerCredential,
    ) -> McpServerConnected:
        """
        Save a personal MCP credential.

        Saves the caller’s personal credential for an MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.
            request: Request body; see :class:`McpServerCredential`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_saveUserCredential",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerConnected.model_validate(raw)

    async def delete_mcp_server_credential(
        self,
        connection_id: Union[int, str],
    ) -> McpServerConnected:
        """
        Delete a personal MCP credential.

        Removes the caller’s personal credential from an MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_deleteUserCredential",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerConnected.model_validate(raw)

    async def start_mcp_server_authorization(
        self,
        connection_id: Union[int, str],
    ) -> McpServerAuthorization:
        """
        Start MCP server authorization.

        Starts the caller’s OAuth authorization for a personal MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            connection_id: MCP server connection UUID.
        """
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_startOAuth",
                path_params={"connectionId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpServerAuthorization.model_validate(raw)

    async def complete_mcp_server_authorization(
        self,
        request: CompleteMcpServerAuthorization,
    ) -> McpServerAuthorizationResult:
        """
        Complete MCP server authorization.

        Completes the caller’s pending OAuth authorization for an MCP server connection.

        **Requires:** one of ``connections:manage``, ``context:write``, ``connections:own``

        Args:
            request: Request body; see :class:`CompleteMcpServerAuthorization`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "McpServersController_completeOAuth",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpServerAuthorizationResult.model_validate(raw)
