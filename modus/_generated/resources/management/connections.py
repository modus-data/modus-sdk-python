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
    ConnectionSuggestionRequest,
    McpServerProbeRequest,
    McpServerUnsavedTest,
    RenameConnection,
    ResolveWorkspaceTreeDisplays,
    StartConnectionDiscovery,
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

    def start_discovery(
        self,
        connection_id: Union[int, str],
        request: StartConnectionDiscovery,
    ) -> TriggerOrchestratorResponseDto:
        """
        Start connection discovery.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`StartConnectionDiscovery`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionSettingsController_startDiscovery",
                path_params={"connectionId": connection_id},
                json_body=body,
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
        request: StartConnectionDiscovery,
    ) -> TriggerOrchestratorResponseDto:
        """
        Start connection discovery.

        **Requires:** one of ``connections:manage``, ``context:write``

        Args:
            request: Request body; see :class:`StartConnectionDiscovery`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionSettingsController_startDiscovery",
                path_params={"connectionId": connection_id},
                json_body=body,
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
