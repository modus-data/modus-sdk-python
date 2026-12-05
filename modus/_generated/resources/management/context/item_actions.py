# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Union

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.types.context import (
    ContextItemDeletion,
    ContextItemMutation,
    CreateScopeCustomContent,
    CreateScopeUserContent,
    UpdateScopeContextItem,
)


class _ContextItemActionsResourceBase:
    """Generated base for the management ``context.itemActions`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def create_user_content(self, request: CreateScopeUserContent) -> ContextItemMutation:
        """
        Create user content.

        Creates a note, saved query, link or uploaded file using the caller permissions. Supply
        exactly the payload matching kind. File processing continues asynchronously.

        **Requires:** ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeUserContent`.

        Example:
            from modus.types.context import CreateScopeUserContent
            request = CreateScopeUserContent.model_validate({'kind': 'note', 'note': {'title': 'Decision', 'content': 'Use weekly reporting.'}})
            item = mgmt.context.item_actions.create_user_content(request)
            print(item.uid)
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemActionsController_createUserContent",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextItemMutation.model_validate(raw)

    def create_custom(self, request: CreateScopeCustomContent) -> ContextItemMutation:
        """
        Create custom context.

        Creates a source, collection, entity, field or entity samples using the caller permissions.
        Existing items are not overwritten.

        **Requires:** ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeCustomContent`.

        Example:
            from modus.types.context import CreateScopeCustomContent
            request = CreateScopeCustomContent.model_validate({'kind': 'source', 'sourceId': 'crm', 'name': 'CRM'})
            item = mgmt.context.item_actions.create_custom(request)
            print(item.uid)
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemActionsController_createCustom",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextItemMutation.model_validate(raw)

    def update(
        self,
        item_id: Union[int, str],
        request: UpdateScopeContextItem,
    ) -> ContextItemMutation:
        """
        Patch context item fields.

        Edits allowed user-content fields, metadata or typed custom content. Unchanged and
        system-managed fields are preserved. Requires read and management access to the item.

        **Requires:** ``context:write``

        Args:
            item_id: Context item UID.
            request: Request body; see :class:`UpdateScopeContextItem`.

        Example:
            from modus.types.context import UpdateScopeContextItem
            request = UpdateScopeContextItem.model_validate({'content': {'title': 'Updated decision'}})
            result = mgmt.context.item_actions.update('item-uid', request)
            print(result.uid)
        """
        validate_id(item_id, name="item_id")
        body = request.model_dump(
            mode="json", by_alias=True, exclude_none=False, exclude_unset=True
        )
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemActionsController_update",
                path_params={"itemId": item_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextItemMutation.model_validate(raw)

    def delete(self, item_id: Union[int, str], *, confirm: bool) -> ContextItemDeletion:
        """
        Delete an authorized context tree.

        Soft-deletes an item and its descendants after confirmation. Requires read and management
        access to every affected item. Integration-owned items follow their existing deletion rules.

        **Requires:** ``context:write``

        Args:
            item_id: Context item UID.
            confirm: Must be true after the caller confirms deletion of this item and its
                descendants.

        Example:
            mgmt.context.item_actions.delete('item-uid', confirm=True)
        """
        validate_id(item_id, name="item_id")
        query: dict = {"confirm": confirm}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemActionsController_delete",
                path_params={"itemId": item_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextItemDeletion.model_validate(raw)


class _AsyncContextItemActionsResourceBase:
    """Generated base for the management ``context.itemActions`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def create_user_content(self, request: CreateScopeUserContent) -> ContextItemMutation:
        """
        Create user content.

        Creates a note, saved query, link or uploaded file using the caller permissions. Supply
        exactly the payload matching kind. File processing continues asynchronously.

        **Requires:** ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeUserContent`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemActionsController_createUserContent",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextItemMutation.model_validate(raw)

    async def create_custom(self, request: CreateScopeCustomContent) -> ContextItemMutation:
        """
        Create custom context.

        Creates a source, collection, entity, field or entity samples using the caller permissions.
        Existing items are not overwritten.

        **Requires:** ``context:write``

        Args:
            request: Request body; see :class:`CreateScopeCustomContent`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemActionsController_createCustom",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextItemMutation.model_validate(raw)

    async def update(
        self,
        item_id: Union[int, str],
        request: UpdateScopeContextItem,
    ) -> ContextItemMutation:
        """
        Patch context item fields.

        Edits allowed user-content fields, metadata or typed custom content. Unchanged and
        system-managed fields are preserved. Requires read and management access to the item.

        **Requires:** ``context:write``

        Args:
            item_id: Context item UID.
            request: Request body; see :class:`UpdateScopeContextItem`.
        """
        validate_id(item_id, name="item_id")
        body = request.model_dump(
            mode="json", by_alias=True, exclude_none=False, exclude_unset=True
        )
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemActionsController_update",
                path_params={"itemId": item_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextItemMutation.model_validate(raw)

    async def delete(self, item_id: Union[int, str], *, confirm: bool) -> ContextItemDeletion:
        """
        Delete an authorized context tree.

        Soft-deletes an item and its descendants after confirmation. Requires read and management
        access to every affected item. Integration-owned items follow their existing deletion rules.

        **Requires:** ``context:write``

        Args:
            item_id: Context item UID.
            confirm: Must be true after the caller confirms deletion of this item and its
                descendants.
        """
        validate_id(item_id, name="item_id")
        query: dict = {"confirm": confirm}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemActionsController_delete",
                path_params={"itemId": item_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ContextItemDeletion.model_validate(raw)
