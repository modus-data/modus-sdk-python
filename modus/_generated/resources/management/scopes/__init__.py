# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional, Union

from modus._config import ModusConfig
from modus._generated.models import (
    AssistantDto,
    AssistantIdDto,
    CachedDescriptionDto,
    DiscoverResponseDto,
    GeneratedDescriptionDto,
    ListMcpConnectionsResponseDto,
    ListSkillVariationsResponseDto,
    McpConnectionDetailDto,
    McpConnectionDto,
    McpExposureCatalogRequestDto,
    McpExposureCatalogResponseDto,
    ScopeGoalOptionsDto,
    ScopeWriteApprovalsDto,
    SelectableCallTargetDto,
    SetScopeWriteApprovalDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.management.types import (
    CreatePersonalAssistant,
    ScopeGenerateDescriptionRequest,
    ScopeMcpCreateRequest,
    ScopeMcpDiscoverRequest,
    TransferAssistantOwnership,
    UpdatePersonalAssistant,
)
from modus.types.pagination import AsyncPage, Page
from modus.types.scopes import Skill
from modus.types.views import VariationView


class _ScopesResourceBase:
    """Generated base for the management ``scopes`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search: Optional[str] = None,
        view: Optional[VariationView] = None,
        manager_id: Optional[int] = None,
    ) -> Page[Skill]:
        """
        List scopes.

        Returns a paginated page of scopes the caller can at least ``use``. Scopes the caller cannot
        see are filtered out. Pagination uses an opaque token returned in ``next_page_token``.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            search: Case-insensitive substring filter on scope name.
            view: Variation view. ``active`` reads the deployed version, or the latest draft when
                nothing is published. ``draft`` reads the latest builder snapshot. ``published``
                reads only the published version, and only scopes you can use.
            manager_id: Return only scopes supervised by this manager scope id.

        Returns:
            A page of scopes.

        Example:
            >>> for scope in mgmt.scopes.list().auto_paging_iter():
            ...     print(scope.id, scope.name, scope.status)
        """
        validate_page_size(page_size)
        return self._list_page(page_size, page_token, search, view, manager_id)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search: Optional[str],
        view: Optional[VariationView],
        manager_id: Optional[int],
    ) -> Page[Skill]:
        params = aip_list_params(page_size, page_token)
        if search is not None:
            params["search"] = search
        if view is not None:
            params["view"] = view
        if manager_id is not None:
            params["managerId"] = manager_id
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "scopes",
            Skill.model_validate,
            lambda cur: self._list_page(page_size, cur, search, view, manager_id),
        )

    def get(self, scope_id: Union[int, str], *, view: Optional[VariationView] = None) -> Skill:
        """
        Get a scope.

        Returns a scope. ``view=active`` (default) is the deployed version, or the latest draft when
        nothing is published. ``view=draft`` is the latest edits. ``view=published`` is only the
        published version, and only if you can use the scope. Returns 404 if you cannot access it.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            view: Which version to read. Defaults to ``active``. ``published`` is only the published
                version, and only if you can use the scope.

        Example:
            >>> scope = mgmt.scopes.get("PLACEHOLDER_SCOPE_ID")
            >>> print(scope.name, scope.status)
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_get",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    def delete(self, scope_id: Union[int, str]) -> None:
        """
        Delete a scope.

        Deletes a scope. The scope can be restored later with POST /scopes/{id}/restore. Returns 404
        if the scope does not exist or is already deleted.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> mgmt.scopes.delete("PLACEHOLDER_SCOPE_ID")
        """
        validate_id(scope_id, name="scope_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_delete",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )

    def mcp_exposure_catalog(
        self,
        scope_id: Union[int, str],
        request: McpExposureCatalogRequestDto,
    ) -> McpExposureCatalogResponseDto:
        """
        Preview MCP exposure catalog.

        Lists tools this scope can expose to MCP clients. A field you send replaces the current
        draft; a field you omit stays as stored. Nothing is saved. Entries you cannot access are
        left out, and stored selections on them are counted in hiddenSelectedCount.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`McpExposureCatalogRequestDto`.

        Example:
            >>> catalog = mgmt.scopes.mcp_exposure_catalog(42, McpExposureCatalogRequestDto())
            >>> catalog.discovery_allowed
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_mcpExposureCatalog",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpExposureCatalogResponseDto.model_validate(raw)

    def restore(self, scope_id: Union[int, str]) -> Skill:
        """
        Restore a deleted scope.

        Restores a previously deleted scope and returns it. Restoring a scope that is already active
        returns it unchanged.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_restore",
                path_params={"id": scope_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    def cancel_ownership_transfer(self, scope_id: Union[int, str]) -> Skill:
        """
        Cancel ownership transfer.

        Cancels a pending ownership transfer. The current owner may cancel, the pending recipient
        may decline, and for a scope with no owner an organization owner may cancel.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_cancelOwnershipTransfer",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    def accept_ownership_transfer(self, scope_id: Union[int, str]) -> Skill:
        """
        Accept ownership transfer.

        Accepts a pending ownership transfer. Only the pending recipient may invoke this action.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_acceptOwnershipTransfer",
                path_params={"id": scope_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    def list_variations(
        self,
        scope_id: Union[int, str],
        *,
        limit: Optional[int] = None,
    ) -> ListSkillVariationsResponseDto:
        """
        List scope versions.

        Lists a scope's versions, newest first. Returns 404 if you cannot access the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            limit: Max versions to return. Defaults to 100 and is capped there.
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if limit is not None:
            query["limit"] = limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_listVariations",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ListSkillVariationsResponseDto.model_validate(raw)

    def discover_mcp_connections(self, request: ScopeMcpDiscoverRequest) -> DiscoverResponseDto:
        """
        List the tools an MCP server advertises.

        Stateless discovery — connects to the supplied MCP URL with the supplied auth config and
        returns the advertised tool definitions. No connection row is persisted.

        **Requires:** ``scopes:write``

        Args:
            request: Request body; see :class:`ScopeMcpDiscoverRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeMcpConnectionsController_discover",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DiscoverResponseDto.model_validate(raw)

    def create_mcp_connection(
        self,
        scope_id: Union[int, str],
        request: ScopeMcpCreateRequest,
    ) -> McpConnectionDto:
        """
        Test + save an MCP connection on a scope.

        Three-step saga: validate the MCP URL (SSRF/shape check), list tools, persist auth
        credentials in AWS Secrets Manager, then write the snapshot row. On snapshot-insert failure
        the secret is rolled back. Returns the persisted connection summary.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`ScopeMcpCreateRequest`.
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeMcpConnectionsController_create",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpConnectionDto.model_validate(raw)

    def list_mcp_connections(self, scope_id: Union[int, str]) -> ListMcpConnectionsResponseDto:
        """
        List MCP connections attached to a scope.

        Returns the scope’s MCP connections, newest first. The caller must be able to use the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeMcpConnectionsController_list",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return ListMcpConnectionsResponseDto.model_validate(raw)

    def get_mcp_connection(
        self,
        scope_id: Union[int, str],
        connection_id: Union[int, str],
    ) -> McpConnectionDetailDto:
        """
        Read a single MCP connection.

        Returns the full snapshot (including the rich tool definitions with input schemas) for one
        MCP connection on a scope. Caller must at least ``use`` the scope. Requires ``scopes:read``.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            connection_id: MCP connection UUID.
        """
        validate_id(scope_id, name="scope_id")
        validate_id(connection_id, name="connection_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeMcpConnectionsController_get",
                path_params={"id": scope_id, "connId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpConnectionDetailDto.model_validate(raw)

    def get_generated_description(
        self,
        scope_id: Union[int, str],
        *,
        variation_id: Optional[str] = None,
    ) -> CachedDescriptionDto:
        """
        Fetch the cached generated description for a scope.

        Returns the latest generated description for the requested variation, or the active
        variation if omitted. Returns null when no description exists. Requires access to the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            variation_id: Variation UUID. When omitted, the scope's active variation is used.
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if variation_id is not None:
            query["variationId"] = variation_id
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeDescriptionController_getGenerated",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return CachedDescriptionDto.model_validate(raw)

    def generate_description(
        self,
        scope_id: Union[int, str],
        request: ScopeGenerateDescriptionRequest,
    ) -> GeneratedDescriptionDto:
        """
        Generate a scope description.

        Synchronously generates an AI description for the scope's configuration via the LLM gateway.
        If a description already exists for the target variation and ``force=false``, the cached
        value is returned without invoking the LLM (``cached: true``). Requires manage permission on
        the scope.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`ScopeGenerateDescriptionRequest`.
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeDescriptionController_generate",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return GeneratedDescriptionDto.model_validate(raw)

    def list_selectable_call_targets(
        self,
        scope_id: Union[int, str],
    ) -> _List[SelectableCallTargetDto]:
        """
        List selectable call targets.

        Lists scopes that the given scope may call.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_selectableCallTargets",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return [SelectableCallTargetDto.model_validate(item) for item in raw]

    def get_goal_options(self, scope_id: Union[int, str]) -> ScopeGoalOptionsDto:
        """
        Suggest scope goals.

        Drafts example goals from the connections the caller can use and the scope purpose. The
        caller must be able to manage the scope.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeGoalOptionsController_get",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return ScopeGoalOptionsDto.model_validate(raw)

    def list_assistants(self) -> _List[AssistantDto]:
        """
        List assistants.

        Lists assistants the caller can use or manage, including their conversation identifiers.

        **Requires:** ``scopes:read``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_list",
            ),
            self._config.max_retries,
        )
        return [AssistantDto.model_validate(item) for item in raw]

    def create_assistant(self, request: CreatePersonalAssistant) -> AssistantIdDto:
        """
        Create an assistant.

        Creates an assistant owned by the authenticated person and publishes its scope.

        **Requires:** ``scopes:write``

        Args:
            request: Request body; see :class:`CreatePersonalAssistant`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    def update_assistant(
        self,
        assistant_id: Union[int, str],
        request: UpdatePersonalAssistant,
    ) -> AssistantIdDto:
        """
        Update an assistant.

        Updates an assistant the authenticated person is allowed to manage.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
            request: Request body; see :class:`UpdatePersonalAssistant`.
        """
        validate_id(assistant_id, name="assistant_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_update",
                path_params={"id": assistant_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    def delete_assistant(self, assistant_id: Union[int, str]) -> None:
        """
        Delete an assistant.

        Deletes an assistant owned or managed by the authenticated person.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
        """
        validate_id(assistant_id, name="assistant_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_remove",
                path_params={"id": assistant_id},
            ),
            self._config.max_retries,
        )

    def request_assistant_ownership_transfer(
        self,
        assistant_id: Union[int, str],
        request: TransferAssistantOwnership,
    ) -> AssistantIdDto:
        """
        Request assistant ownership transfer.

        Requests transfer of this assistant and its connected scope to another organization member.
        The caller must own both. Ownership changes together when the recipient accepts. Personal
        assistants cannot be transferred.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
            request: Request body; see :class:`TransferAssistantOwnership`.

        Example:
            >>> from modus.management import ModusManagement
            >>> from modus.management.types import TransferAssistantOwnership
            >>> # Authenticate as the current owner.
            >>> with ModusManagement() as mgmt:
            ...     result = mgmt.scopes.request_assistant_ownership_transfer("6af0d61e-6e80-46e3-9a2a-5a4378ce5a86", TransferAssistantOwnership(new_owner_user_id="user_recipient"))
            ...     print(result.id)

        Example:
            >>> import asyncio
            >>> from modus.management import AsyncModusManagement
            >>> from modus.management.types import TransferAssistantOwnership

            >>> async def main():
            ...     async with AsyncModusManagement() as mgmt:
            ...         result = await mgmt.scopes.request_assistant_ownership_transfer("6af0d61e-6e80-46e3-9a2a-5a4378ce5a86", TransferAssistantOwnership(new_owner_user_id="user_recipient"))
            ...         print(result.id)

            >>> asyncio.run(main())
        """
        validate_id(assistant_id, name="assistant_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_requestOwnershipTransfer",
                path_params={"id": assistant_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    def accept_assistant_ownership_transfer(self, assistant_id: Union[int, str]) -> AssistantIdDto:
        """
        Accept assistant ownership transfer.

        Accepts a pending transfer as its recipient, becoming owner of the assistant and its
        connected scope together.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.

        Example:
            >>> from modus.management import ModusManagement
            >>> # Authenticate as the recipient.
            >>> with ModusManagement() as mgmt:
            ...     result = mgmt.scopes.accept_assistant_ownership_transfer("6af0d61e-6e80-46e3-9a2a-5a4378ce5a86")
            ...     print(result.id)

        Example:
            >>> import asyncio
            >>> from modus.management import AsyncModusManagement

            >>> async def main():
            ...     async with AsyncModusManagement() as mgmt:
            ...         result = await mgmt.scopes.accept_assistant_ownership_transfer("6af0d61e-6e80-46e3-9a2a-5a4378ce5a86")
            ...         print(result.id)

            >>> asyncio.run(main())
        """
        validate_id(assistant_id, name="assistant_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_acceptOwnershipTransfer",
                path_params={"id": assistant_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    def cancel_assistant_ownership_transfer(self, assistant_id: Union[int, str]) -> AssistantIdDto:
        """
        Cancel assistant ownership transfer.

        Cancels the pending assistant and scope transfer. The owner can cancel and the recipient can
        decline. Neither owner changes.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.

        Example:
            >>> from modus.management import ModusManagement
            >>> # Authenticate as the owner or recipient.
            >>> with ModusManagement() as mgmt:
            ...     result = mgmt.scopes.cancel_assistant_ownership_transfer("6af0d61e-6e80-46e3-9a2a-5a4378ce5a86")
            ...     print(result.id)

        Example:
            >>> import asyncio
            >>> from modus.management import AsyncModusManagement

            >>> async def main():
            ...     async with AsyncModusManagement() as mgmt:
            ...         result = await mgmt.scopes.cancel_assistant_ownership_transfer("6af0d61e-6e80-46e3-9a2a-5a4378ce5a86")
            ...         print(result.id)

            >>> asyncio.run(main())
        """
        validate_id(assistant_id, name="assistant_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_cancelOwnershipTransfer",
                path_params={"id": assistant_id},
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    def write_approvals(self, scope_id: Union[int, str]) -> ScopeWriteApprovalsDto:
        """
        Get saved tool approvals.

        Lists the individual tools allowed without confirmation for you and workflows you own that
        use this scope. Requires use access to the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.

        Example:
            >>> approvals = mgmt.scopes.write_approvals(42)
            >>> approvals.actions
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_writeApprovals",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return ScopeWriteApprovalsDto.model_validate(raw)

    def set_write_approval(
        self,
        scope_id: Union[int, str],
        request: SetScopeWriteApprovalDto,
    ) -> ScopeWriteApprovalsDto:
        """
        Set a saved tool approval.

        Allows or revokes one tool for you and workflows you own that use this scope, including with
        different inputs. Requires use access. Other users keep their own approvals. Takes effect on
        subsequent runs without publishing. Other tools and explicit publish or workflow approval
        steps still require a decision.

        **Requires:** ``scopes:invoke``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`SetScopeWriteApprovalDto`.

        Example:
            >>> from modus.types.scopes import ScopeWriteApprovalActionDto, SetScopeWriteApprovalDto
            >>> request = SetScopeWriteApprovalDto(tool=ScopeWriteApprovalActionDto(tool_name="PLACEHOLDER_TOOL_NAME"), allowed=True)
            >>> approvals = mgmt.scopes.set_write_approval(42, request)
            >>> approvals.actions
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_setWriteApproval",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeWriteApprovalsDto.model_validate(raw)


class _AsyncScopesResourceBase:
    """Generated base for the management ``scopes`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search: Optional[str] = None,
        view: Optional[VariationView] = None,
        manager_id: Optional[int] = None,
    ) -> AsyncPage[Skill]:
        """
        List scopes.

        Returns a paginated page of scopes the caller can at least ``use``. Scopes the caller cannot
        see are filtered out. Pagination uses an opaque token returned in ``next_page_token``.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            search: Case-insensitive substring filter on scope name.
            view: Variation view. ``active`` reads the deployed version, or the latest draft when
                nothing is published. ``draft`` reads the latest builder snapshot. ``published``
                reads only the published version, and only scopes you can use.
            manager_id: Return only scopes supervised by this manager scope id.

        Returns:
            A page of scopes.
        """
        validate_page_size(page_size)
        return await self._list_page(page_size, page_token, search, view, manager_id)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search: Optional[str],
        view: Optional[VariationView],
        manager_id: Optional[int],
    ) -> AsyncPage[Skill]:
        params = aip_list_params(page_size, page_token)
        if search is not None:
            params["search"] = search
        if view is not None:
            params["view"] = view
        if manager_id is not None:
            params["managerId"] = manager_id
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "scopes",
            Skill.model_validate,
            lambda cur: self._list_page(page_size, cur, search, view, manager_id),
        )

    async def get(
        self,
        scope_id: Union[int, str],
        *,
        view: Optional[VariationView] = None,
    ) -> Skill:
        """
        Get a scope.

        Returns a scope. ``view=active`` (default) is the deployed version, or the latest draft when
        nothing is published. ``view=draft`` is the latest edits. ``view=published`` is only the
        published version, and only if you can use the scope. Returns 404 if you cannot access it.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            view: Which version to read. Defaults to ``active``. ``published`` is only the published
                version, and only if you can use the scope.
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_get",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    async def delete(self, scope_id: Union[int, str]) -> None:
        """
        Delete a scope.

        Deletes a scope. The scope can be restored later with POST /scopes/{id}/restore. Returns 404
        if the scope does not exist or is already deleted.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_delete",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )

    async def mcp_exposure_catalog(
        self,
        scope_id: Union[int, str],
        request: McpExposureCatalogRequestDto,
    ) -> McpExposureCatalogResponseDto:
        """
        Preview MCP exposure catalog.

        Lists tools this scope can expose to MCP clients. A field you send replaces the current
        draft; a field you omit stays as stored. Nothing is saved. Entries you cannot access are
        left out, and stored selections on them are counted in hiddenSelectedCount.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`McpExposureCatalogRequestDto`.
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_mcpExposureCatalog",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpExposureCatalogResponseDto.model_validate(raw)

    async def restore(self, scope_id: Union[int, str]) -> Skill:
        """
        Restore a deleted scope.

        Restores a previously deleted scope and returns it. Restoring a scope that is already active
        returns it unchanged.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_restore",
                path_params={"id": scope_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    async def cancel_ownership_transfer(self, scope_id: Union[int, str]) -> Skill:
        """
        Cancel ownership transfer.

        Cancels a pending ownership transfer. The current owner may cancel, the pending recipient
        may decline, and for a scope with no owner an organization owner may cancel.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_cancelOwnershipTransfer",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    async def accept_ownership_transfer(self, scope_id: Union[int, str]) -> Skill:
        """
        Accept ownership transfer.

        Accepts a pending ownership transfer. Only the pending recipient may invoke this action.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_acceptOwnershipTransfer",
                path_params={"id": scope_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    async def list_variations(
        self,
        scope_id: Union[int, str],
        *,
        limit: Optional[int] = None,
    ) -> ListSkillVariationsResponseDto:
        """
        List scope versions.

        Lists a scope's versions, newest first. Returns 404 if you cannot access the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            limit: Max versions to return. Defaults to 100 and is capped there.
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if limit is not None:
            query["limit"] = limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_listVariations",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ListSkillVariationsResponseDto.model_validate(raw)

    async def discover_mcp_connections(
        self,
        request: ScopeMcpDiscoverRequest,
    ) -> DiscoverResponseDto:
        """
        List the tools an MCP server advertises.

        Stateless discovery — connects to the supplied MCP URL with the supplied auth config and
        returns the advertised tool definitions. No connection row is persisted.

        **Requires:** ``scopes:write``

        Args:
            request: Request body; see :class:`ScopeMcpDiscoverRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeMcpConnectionsController_discover",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DiscoverResponseDto.model_validate(raw)

    async def create_mcp_connection(
        self,
        scope_id: Union[int, str],
        request: ScopeMcpCreateRequest,
    ) -> McpConnectionDto:
        """
        Test + save an MCP connection on a scope.

        Three-step saga: validate the MCP URL (SSRF/shape check), list tools, persist auth
        credentials in AWS Secrets Manager, then write the snapshot row. On snapshot-insert failure
        the secret is rolled back. Returns the persisted connection summary.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`ScopeMcpCreateRequest`.
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeMcpConnectionsController_create",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return McpConnectionDto.model_validate(raw)

    async def list_mcp_connections(
        self,
        scope_id: Union[int, str],
    ) -> ListMcpConnectionsResponseDto:
        """
        List MCP connections attached to a scope.

        Returns the scope’s MCP connections, newest first. The caller must be able to use the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeMcpConnectionsController_list",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return ListMcpConnectionsResponseDto.model_validate(raw)

    async def get_mcp_connection(
        self,
        scope_id: Union[int, str],
        connection_id: Union[int, str],
    ) -> McpConnectionDetailDto:
        """
        Read a single MCP connection.

        Returns the full snapshot (including the rich tool definitions with input schemas) for one
        MCP connection on a scope. Caller must at least ``use`` the scope. Requires ``scopes:read``.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            connection_id: MCP connection UUID.
        """
        validate_id(scope_id, name="scope_id")
        validate_id(connection_id, name="connection_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeMcpConnectionsController_get",
                path_params={"id": scope_id, "connId": connection_id},
            ),
            self._config.max_retries,
        )
        return McpConnectionDetailDto.model_validate(raw)

    async def get_generated_description(
        self,
        scope_id: Union[int, str],
        *,
        variation_id: Optional[str] = None,
    ) -> CachedDescriptionDto:
        """
        Fetch the cached generated description for a scope.

        Returns the latest generated description for the requested variation, or the active
        variation if omitted. Returns null when no description exists. Requires access to the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            variation_id: Variation UUID. When omitted, the scope's active variation is used.
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if variation_id is not None:
            query["variationId"] = variation_id
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeDescriptionController_getGenerated",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return CachedDescriptionDto.model_validate(raw)

    async def generate_description(
        self,
        scope_id: Union[int, str],
        request: ScopeGenerateDescriptionRequest,
    ) -> GeneratedDescriptionDto:
        """
        Generate a scope description.

        Synchronously generates an AI description for the scope's configuration via the LLM gateway.
        If a description already exists for the target variation and ``force=false``, the cached
        value is returned without invoking the LLM (``cached: true``). Requires manage permission on
        the scope.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`ScopeGenerateDescriptionRequest`.
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeDescriptionController_generate",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return GeneratedDescriptionDto.model_validate(raw)

    async def list_selectable_call_targets(
        self,
        scope_id: Union[int, str],
    ) -> _List[SelectableCallTargetDto]:
        """
        List selectable call targets.

        Lists scopes that the given scope may call.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_selectableCallTargets",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return [SelectableCallTargetDto.model_validate(item) for item in raw]

    async def get_goal_options(self, scope_id: Union[int, str]) -> ScopeGoalOptionsDto:
        """
        Suggest scope goals.

        Drafts example goals from the connections the caller can use and the scope purpose. The
        caller must be able to manage the scope.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeGoalOptionsController_get",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return ScopeGoalOptionsDto.model_validate(raw)

    async def list_assistants(self) -> _List[AssistantDto]:
        """
        List assistants.

        Lists assistants the caller can use or manage, including their conversation identifiers.

        **Requires:** ``scopes:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_list",
            ),
            self._config.max_retries,
        )
        return [AssistantDto.model_validate(item) for item in raw]

    async def create_assistant(self, request: CreatePersonalAssistant) -> AssistantIdDto:
        """
        Create an assistant.

        Creates an assistant owned by the authenticated person and publishes its scope.

        **Requires:** ``scopes:write``

        Args:
            request: Request body; see :class:`CreatePersonalAssistant`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    async def update_assistant(
        self,
        assistant_id: Union[int, str],
        request: UpdatePersonalAssistant,
    ) -> AssistantIdDto:
        """
        Update an assistant.

        Updates an assistant the authenticated person is allowed to manage.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
            request: Request body; see :class:`UpdatePersonalAssistant`.
        """
        validate_id(assistant_id, name="assistant_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_update",
                path_params={"id": assistant_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    async def delete_assistant(self, assistant_id: Union[int, str]) -> None:
        """
        Delete an assistant.

        Deletes an assistant owned or managed by the authenticated person.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
        """
        validate_id(assistant_id, name="assistant_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_remove",
                path_params={"id": assistant_id},
            ),
            self._config.max_retries,
        )

    async def request_assistant_ownership_transfer(
        self,
        assistant_id: Union[int, str],
        request: TransferAssistantOwnership,
    ) -> AssistantIdDto:
        """
        Request assistant ownership transfer.

        Requests transfer of this assistant and its connected scope to another organization member.
        The caller must own both. Ownership changes together when the recipient accepts. Personal
        assistants cannot be transferred.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
            request: Request body; see :class:`TransferAssistantOwnership`.
        """
        validate_id(assistant_id, name="assistant_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_requestOwnershipTransfer",
                path_params={"id": assistant_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    async def accept_assistant_ownership_transfer(
        self,
        assistant_id: Union[int, str],
    ) -> AssistantIdDto:
        """
        Accept assistant ownership transfer.

        Accepts a pending transfer as its recipient, becoming owner of the assistant and its
        connected scope together.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
        """
        validate_id(assistant_id, name="assistant_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_acceptOwnershipTransfer",
                path_params={"id": assistant_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    async def cancel_assistant_ownership_transfer(
        self,
        assistant_id: Union[int, str],
    ) -> AssistantIdDto:
        """
        Cancel assistant ownership transfer.

        Cancels the pending assistant and scope transfer. The owner can cancel and the recipient can
        decline. Neither owner changes.

        **Requires:** ``scopes:write``

        Args:
            assistant_id: Assistant UUID.
        """
        validate_id(assistant_id, name="assistant_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_cancelOwnershipTransfer",
                path_params={"id": assistant_id},
            ),
            self._config.max_retries,
        )
        return AssistantIdDto.model_validate(raw)

    async def write_approvals(self, scope_id: Union[int, str]) -> ScopeWriteApprovalsDto:
        """
        Get saved tool approvals.

        Lists the individual tools allowed without confirmation for you and workflows you own that
        use this scope. Requires use access to the scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_writeApprovals",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return ScopeWriteApprovalsDto.model_validate(raw)

    async def set_write_approval(
        self,
        scope_id: Union[int, str],
        request: SetScopeWriteApprovalDto,
    ) -> ScopeWriteApprovalsDto:
        """
        Set a saved tool approval.

        Allows or revokes one tool for you and workflows you own that use this scope, including with
        different inputs. Requires use access. Other users keep their own approvals. Takes effect on
        subsequent runs without publishing. Other tools and explicit publish or workflow approval
        steps still require a decision.

        **Requires:** ``scopes:invoke``

        Args:
            scope_id: Numeric scope id.
            request: Request body; see :class:`SetScopeWriteApprovalDto`.
        """
        validate_id(scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_setWriteApproval",
                path_params={"id": scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeWriteApprovalsDto.model_validate(raw)
