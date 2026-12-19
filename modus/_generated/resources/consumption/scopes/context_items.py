# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional, Union

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.types.context import (
    ContextItem,
    ContextItemDeletion,
    CreateScopeCustomContent,
    CreateScopeUserContent,
    ScopeContextItem,
    ScopeContextItemMutation,
    UpdateScopeContextItem,
)
from modus.types.pagination import AsyncPage, Page


class _ScopesContextItemsResourceBase:
    """Generated base for the consumption ``scopes.contextItems`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig, scope_id: Union[int, str]) -> None:
        self._http = http
        self._config = config
        self._scope_id = scope_id

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        view: Optional[str] = None,
        context_types: Optional[_List[str]] = None,
        topics: Optional[_List[str]] = None,
        search_query: Optional[str] = None,
    ) -> Page[ContextItem]:
        """
        List accessible context items.

        Use GET /context/items with viaScope to list accessible items, including items outside the
        scope selection. Results are paginated by UID.

        **Requires:** ``scopes:invoke``, ``context:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            view: Scope version to use. Draft access requires permission to manage the scope.
            context_types: Filter by one or more context types (repeat the query param). Example:
                ``?contextTypes=note&contextTypes=saved_query``.
            topics: Filter by topic tag.
            search_query: Word search: returns rows that contain every word of the query,
                case-insensitive.

        Returns:
            A page of contextItems.

        Example:
            page = client.scopes.context_items(42).list(page_size=20)
            print(page.items)
        """
        validate_page_size(page_size, max_page_size=200)
        return self._list_page(page_size, page_token, view, context_types, topics, search_query)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        view: Optional[str],
        context_types: Optional[_List[str]],
        topics: Optional[_List[str]],
        search_query: Optional[str],
    ) -> Page[ContextItem]:
        validate_id(self._scope_id, name="scope_id")
        params = aip_list_params(page_size, page_token)
        if view is not None:
            params["view"] = view
        if context_types is not None:
            params["contextTypes"] = context_types
        if topics is not None:
            params["topics"] = topics
        if search_query is not None:
            params["searchQuery"] = search_query
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeContextItemsController_list",
                path_params={"id": self._scope_id},
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "contextItems",
            ContextItem.model_validate,
            lambda cur: self._list_page(page_size, cur, view, context_types, topics, search_query),
        )

    def get(self, item_id: Union[int, str], *, view: Optional[str] = None) -> ScopeContextItem:
        """
        Get a context item.

        Use GET /context/items/{uid} with viaScope to get an accessible item and its file processing
        status.

        **Requires:** ``scopes:invoke``, ``context:read``

        Args:
            item_id: Context item UID.
            view: Scope version to use. Draft access requires permission to manage the scope.

        Example:
            item = client.scopes.context_items(42).get('item-uid')
            print(item.content)
        """
        validate_id(item_id, name="item_id")
        validate_id(self._scope_id, name="scope_id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeContextItemsController_get",
                path_params={"id": self._scope_id, "itemId": item_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ScopeContextItem.model_validate(raw)

    def create_user_content(
        self,
        request: CreateScopeUserContent,
        *,
        view: Optional[str] = None,
    ) -> ScopeContextItemMutation:
        """
        Create user content through a scope.

        Use POST /context/notes, /context/saved-queries, /context/links or
        /context/files/upload-from-url with viaScope. Send the matching payload directly.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeUserContent`.
            view: Scope version to use. Draft access requires permission to manage the scope.

        Example:
            from modus.types.context import CreateScopeUserContent
            request = CreateScopeUserContent.model_validate({'kind': 'note', 'note': {'title': 'Decision', 'content': 'Use weekly reporting.'}})
            item = client.scopes.context_items(42).create_user_content(request)
            print(item.context_item_id, item.in_scope)
        """
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeContextItemsController_createUserContent",
                path_params={"id": self._scope_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeContextItemMutation.model_validate(raw)

    def create_custom(
        self,
        request: CreateScopeCustomContent,
        *,
        view: Optional[str] = None,
    ) -> ScopeContextItemMutation:
        """
        Create custom context through a scope.

        Use POST /context/custom-items with viaScope to create custom context without overwriting
        existing items.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeCustomContent`.
            view: Scope version to use. Draft access requires permission to manage the scope.

        Example:
            from modus.types.context import CreateScopeCustomContent
            request = CreateScopeCustomContent.model_validate({'kind': 'source', 'sourceId': 'crm', 'name': 'CRM'})
            item = client.scopes.context_items(42).create_custom(request)
            print(item.context_item_id)
        """
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeContextItemsController_createCustom",
                path_params={"id": self._scope_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeContextItemMutation.model_validate(raw)

    def update(
        self,
        item_id: Union[int, str],
        request: UpdateScopeContextItem,
        *,
        view: Optional[str] = None,
    ) -> ScopeContextItemMutation:
        """
        Edit a context item.

        Use PATCH /context/items/{uid} with viaScope to edit allowed fields while preserving
        system-managed content.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            item_id: Context item UID.
            request: Request body; see :class:`UpdateScopeContextItem`.
            view: Scope version to use. Draft access requires permission to manage the scope.

        Example:
            from modus.types.context import UpdateScopeContextItem
            request = UpdateScopeContextItem.model_validate({'content': {'title': 'Updated decision'}})
            result = client.scopes.context_items(42).update('item-uid', request)
            print(result.in_scope)
        """
        validate_id(item_id, name="item_id")
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(
            mode="json", by_alias=True, exclude_none=False, exclude_unset=True
        )
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeContextItemsController_update",
                path_params={"id": self._scope_id, "itemId": item_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeContextItemMutation.model_validate(raw)

    def delete(
        self,
        item_id: Union[int, str],
        *,
        view: Optional[str] = None,
        confirm: bool,
    ) -> ContextItemDeletion:
        """
        Delete a context item.

        Use DELETE /context/items/{uid} with viaScope and confirm=true to delete an authorized item
        and its descendants.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            item_id: Context item UID.
            view: Scope version to use. Draft access requires permission to manage the scope.
            confirm: Must be true after the caller confirms deletion of this item and its
                descendants.

        Example:
            client.scopes.context_items(42).delete('item-uid', confirm=True)
        """
        validate_id(item_id, name="item_id")
        validate_id(self._scope_id, name="scope_id")
        query: dict = {"confirm": confirm}
        if view is not None:
            query["view"] = view
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeContextItemsController_delete",
                path_params={"id": self._scope_id, "itemId": item_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextItemDeletion.model_validate(raw)


class _AsyncScopesContextItemsResourceBase:
    """Generated base for the consumption ``scopes.contextItems`` resource."""

    def __init__(
        self,
        http: AsyncHttpClient,
        config: ModusConfig,
        scope_id: Union[int, str],
    ) -> None:
        self._http = http
        self._config = config
        self._scope_id = scope_id

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        view: Optional[str] = None,
        context_types: Optional[_List[str]] = None,
        topics: Optional[_List[str]] = None,
        search_query: Optional[str] = None,
    ) -> AsyncPage[ContextItem]:
        """
        List accessible context items.

        Use GET /context/items with viaScope to list accessible items, including items outside the
        scope selection. Results are paginated by UID.

        **Requires:** ``scopes:invoke``, ``context:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            view: Scope version to use. Draft access requires permission to manage the scope.
            context_types: Filter by one or more context types (repeat the query param). Example:
                ``?contextTypes=note&contextTypes=saved_query``.
            topics: Filter by topic tag.
            search_query: Word search: returns rows that contain every word of the query,
                case-insensitive.

        Returns:
            A page of contextItems.
        """
        validate_page_size(page_size, max_page_size=200)
        return await self._list_page(
            page_size, page_token, view, context_types, topics, search_query
        )

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        view: Optional[str],
        context_types: Optional[_List[str]],
        topics: Optional[_List[str]],
        search_query: Optional[str],
    ) -> AsyncPage[ContextItem]:
        validate_id(self._scope_id, name="scope_id")
        params = aip_list_params(page_size, page_token)
        if view is not None:
            params["view"] = view
        if context_types is not None:
            params["contextTypes"] = context_types
        if topics is not None:
            params["topics"] = topics
        if search_query is not None:
            params["searchQuery"] = search_query
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeContextItemsController_list",
                path_params={"id": self._scope_id},
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "contextItems",
            ContextItem.model_validate,
            lambda cur: self._list_page(page_size, cur, view, context_types, topics, search_query),
        )

    async def get(
        self,
        item_id: Union[int, str],
        *,
        view: Optional[str] = None,
    ) -> ScopeContextItem:
        """
        Get a context item.

        Use GET /context/items/{uid} with viaScope to get an accessible item and its file processing
        status.

        **Requires:** ``scopes:invoke``, ``context:read``

        Args:
            item_id: Context item UID.
            view: Scope version to use. Draft access requires permission to manage the scope.
        """
        validate_id(item_id, name="item_id")
        validate_id(self._scope_id, name="scope_id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeContextItemsController_get",
                path_params={"id": self._scope_id, "itemId": item_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ScopeContextItem.model_validate(raw)

    async def create_user_content(
        self,
        request: CreateScopeUserContent,
        *,
        view: Optional[str] = None,
    ) -> ScopeContextItemMutation:
        """
        Create user content through a scope.

        Use POST /context/notes, /context/saved-queries, /context/links or
        /context/files/upload-from-url with viaScope. Send the matching payload directly.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeUserContent`.
            view: Scope version to use. Draft access requires permission to manage the scope.
        """
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeContextItemsController_createUserContent",
                path_params={"id": self._scope_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeContextItemMutation.model_validate(raw)

    async def create_custom(
        self,
        request: CreateScopeCustomContent,
        *,
        view: Optional[str] = None,
    ) -> ScopeContextItemMutation:
        """
        Create custom context through a scope.

        Use POST /context/custom-items with viaScope to create custom context without overwriting
        existing items.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeCustomContent`.
            view: Scope version to use. Draft access requires permission to manage the scope.
        """
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeContextItemsController_createCustom",
                path_params={"id": self._scope_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeContextItemMutation.model_validate(raw)

    async def update(
        self,
        item_id: Union[int, str],
        request: UpdateScopeContextItem,
        *,
        view: Optional[str] = None,
    ) -> ScopeContextItemMutation:
        """
        Edit a context item.

        Use PATCH /context/items/{uid} with viaScope to edit allowed fields while preserving
        system-managed content.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            item_id: Context item UID.
            request: Request body; see :class:`UpdateScopeContextItem`.
            view: Scope version to use. Draft access requires permission to manage the scope.
        """
        validate_id(item_id, name="item_id")
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(
            mode="json", by_alias=True, exclude_none=False, exclude_unset=True
        )
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeContextItemsController_update",
                path_params={"id": self._scope_id, "itemId": item_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeContextItemMutation.model_validate(raw)

    async def delete(
        self,
        item_id: Union[int, str],
        *,
        view: Optional[str] = None,
        confirm: bool,
    ) -> ContextItemDeletion:
        """
        Delete a context item.

        Use DELETE /context/items/{uid} with viaScope and confirm=true to delete an authorized item
        and its descendants.

        **Requires:** ``scopes:invoke``, ``context:write``

        Args:
            item_id: Context item UID.
            view: Scope version to use. Draft access requires permission to manage the scope.
            confirm: Must be true after the caller confirms deletion of this item and its
                descendants.
        """
        validate_id(item_id, name="item_id")
        validate_id(self._scope_id, name="scope_id")
        query: dict = {"confirm": confirm}
        if view is not None:
            query["view"] = view
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeContextItemsController_delete",
                path_params={"id": self._scope_id, "itemId": item_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextItemDeletion.model_validate(raw)
