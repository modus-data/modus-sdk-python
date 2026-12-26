"""Custom context items resource — customer-owned context CRUD."""

from __future__ import annotations

from typing import Any, Dict, List, Mapping, Optional, Sequence, Union, cast

from pydantic import BaseModel

from modus._config import ModusConfig
from modus._exceptions import ModusError
from modus._generated.models import (
    BatchCreateCustomContextItemRelationsResponseDto,
    BatchDeleteCustomContextItemsResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import (
    aip_list_params,
    build_aip_page,
    build_async_aip_page,
)
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.management.types.context_operations import (
    BatchUpdateCustomItems,
    BatchUpdatedCustomItems,
    CustomDeletionResult,
    DeleteCustomRelations,
    DeleteCustomUids,
    DeletedCustomRelations,
    MoveCustomItem,
    MovedCustomItems,
    PruneCustomCollection,
)
from modus.types.context import (
    ContextItem,
    ContextItemDeletion,
    CreateCustomContextItemDto,
    CreateCustomContextItemRelationDto,
    CreatedCustomContextItem,
    UpdateCustomContextItemDto,
    UpdatedCustomContextItem,
)
from modus.types.pagination import AsyncPage, Page

_FIELD_ALIASES = {
    "edge_properties": "edgeProperties",
    "source_id": "sourceId",
    "source_name": "sourceName",
    "collection_id": "collectionId",
    "collection_name": "collectionName",
    "external_id": "externalId",
    "field_name": "fieldName",
    "entity_type": "entityType",
    "data_type": "dataType",
    "idempotency_key": "idempotencyKey",
    "from_uid": "fromUid",
    "to_uid": "toUid",
    "relation_type": "relationType",
}


def _omit_none(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {key: value for key, value in payload.items() if value is not None}


def _with_created_uid(data: Dict[str, Any]) -> CreatedCustomContextItem:
    out = dict(data)
    context_item_id = out.get("contextItemId")
    if not isinstance(context_item_id, str) or not context_item_id:
        raise ModusError(
            "Custom context create response missing non-empty string contextItemId"
        )
    out["uid"] = context_item_id
    return cast(CreatedCustomContextItem, out)


def _wire_payload(payload: Union[BaseModel, Mapping[str, Any]]) -> Dict[str, Any]:
    if isinstance(payload, BaseModel):
        body = payload.model_dump(mode="json", by_alias=True, exclude_none=True)
        if isinstance(payload, BatchUpdateCustomItems):
            # Omission leaves the description alone. Explicit null must reach API validation.
            for item, wire in zip(payload.items, body["items"], strict=True):
                if item.patch.description is None and "description" in item.patch.model_fields_set:
                    wire["patch"]["description"] = None
        return body
    return _omit_none(
        {_FIELD_ALIASES.get(key, key): value for key, value in payload.items()}
    )


def _item_payload(item: Optional[BaseModel], fields: Dict[str, Any]) -> Dict[str, Any]:
    """The model's fields, then the keyword fields over them."""
    return {**(_wire_payload(item) if item is not None else {}), **_wire_payload(fields)}


def _batch_delete_body(
    collection_id: Optional[str],
    external_id: Optional[str],
    kind: Optional[str],
    cascade: Optional[bool],
    cursor: Optional[str],
    validate_only: Optional[bool],
) -> Dict[str, Any]:
    return _omit_none(
        {
            "collectionId": collection_id,
            "externalId": external_id,
            "kind": kind,
            "cascade": cascade,
            "cursor": cursor,
            "validateOnly": validate_only,
        }
    )


def _custom_list_params(
    page_size: int,
    page_token: Optional[str],
    search_query: Optional[str],
    topics: Optional[List[str]],
    context_types: Optional[List[str]],
    source_id: Optional[str] = None,
    collection_id: Optional[str] = None,
    external_id: Optional[str] = None,
) -> Dict[str, Any]:
    return aip_list_params(
        page_size,
        page_token,
        **_omit_none(
            {
                "searchQuery": search_query,
                "topics": topics,
                "contextTypes": context_types,
                "sourceId": source_id,
                "collectionId": collection_id,
                "externalId": external_id,
            }
        ),
    )


class CustomContextItemsResource:
    """Customer-owned context items for internal systems and custom databases."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search_query: Optional[str] = None,
        topics: Optional[List[str]] = None,
        context_types: Optional[List[str]] = None,
        source_id: Optional[str] = None,
        collection_id: Optional[str] = None,
        external_id: Optional[str] = None,
    ) -> Page[ContextItem]:
        """List custom context items in the organization.

        Args:
            page_size: Maximum items per page.
            page_token: Cursor from a previous page.
            search_query: Word search: returns rows that contain every word of
                the query, case-insensitive.
            topics: Optional topic filters.
            context_types: Custom types such as ``custom_field_metadata``.
            source_id: Restrict to one customer-defined source and everything beneath it.
            collection_id: Restrict to one collection inside the source. Requires ``source_id``.
            external_id: Restrict to one entity inside the collection. Requires
                ``source_id`` and ``collection_id``.

        Returns:
            A page of custom context items.

        Example:
            >>> for item in mgmt.context.custom_items.list(source_id="billing-db").auto_paging_iter():
            ...     print(item.uid, item.context_type)
        """
        validate_page_size(page_size)
        return self._list_page(
            page_size, page_token, search_query, topics, context_types, source_id, collection_id, external_id
        )

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search_query: Optional[str],
        topics: Optional[List[str]],
        context_types: Optional[List[str]],
        source_id: Optional[str] = None,
        collection_id: Optional[str] = None,
        external_id: Optional[str] = None,
    ) -> Page[ContextItem]:
        params = _custom_list_params(
            page_size, page_token, search_query, topics, context_types, source_id, collection_id, external_id
        )
        data = with_retry(
            lambda: invoke_operation(
                self._http, "CustomContextItemsController_list", query=params
            ),
            self._config.max_retries,
        )
        return build_aip_page(
            data,
            "contextItems",
            ContextItem,
            lambda cur: self._list_page(
                page_size, cur, search_query, topics, context_types, source_id, collection_id, external_id
            ),
        )

    def get(self, uid: str) -> ContextItem:
        """Fetch one custom context item by uid.

        Args:
            uid: Custom context item identifier.

        Returns:
            The matching custom context item.

        Example:
            >>> item = mgmt.context.custom_items.get("PLACEHOLDER_UID")
            >>> item.context_type
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_get",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return ContextItem.model_validate(data)

    def create(
        self, item: Optional[CreateCustomContextItemDto] = None, **payload: Any
    ) -> CreatedCustomContextItem:
        """Create a custom context item for an internal system or custom database.

        Args:
            item: The item as a ``CreateCustomContextItemDto``. Optional: pass the
                fields as keyword arguments instead, or both (the keywords win).
            **payload: Item fields such as ``kind``, ``source_id``, ``name``,
                ``content``, ``access``, and optional hierarchy / attribute keys.

        Returns:
            Create acknowledgement dict (``contextItemId``, ``uid``, ``contextType``,
            ``dataPath``, ``title``).

        Example:
            >>> created = mgmt.context.custom_items.create(
            ...     kind="entity",
            ...     source_id="my-source",
            ...     name="Q3 churn notes",
            ...     content={"summary": "Key findings…"},
            ... )
            >>> created["uid"]
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_create",
                json_body=_item_payload(item, payload),
            ),
            self._config.max_retries,
        )
        return _with_created_uid(dict(data))

    def batch_create(
        self, items: Sequence[Union[CreateCustomContextItemDto, Mapping[str, Any]]]
    ) -> List[CreatedCustomContextItem]:
        """Create or update a batch of custom context items by stable hierarchy.

        Args:
            items: ``CreateCustomContextItemDto`` models, or dicts with the same
                fields as ``create`` (``kind``, ``source_id`` / ``sourceId``,
                ``name``, ``content``, …).

        Returns:
            List of create acknowledgement dicts, each including ``uid``.

        Example:
            >>> created = mgmt.context.custom_items.batch_create(
            ...     [
            ...         {
            ...             "kind": "entity",
            ...             "sourceId": "my-source",
            ...             "name": "Q3 churn notes",
            ...             "content": {"summary": "Key findings"},
            ...         }
            ...     ]
            ... )
            >>> print(created[0]["uid"])
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_batchCreate",
                json_body={"items": [_wire_payload(item) for item in items]},
            ),
            self._config.max_retries,
        )
        raw_items = dict(data).get("contextItems", [])
        return (
            [_with_created_uid(dict(item)) for item in raw_items]
            if isinstance(raw_items, list)
            else []
        )

    def create_relations(self, relations: Sequence[Union[CreateCustomContextItemRelationDto, Mapping[str, Any]]]) -> int:
        """Create or update typed relations between context items.

        Args:
            relations: ``CreateCustomContextItemRelationDto`` models, or dicts with
                ``from_uid``, ``to_uid``, ``relation_type``, and optional flat ``edge_properties`` (primitives or primitive arrays). Omitting ``edge_properties`` replaces the stored map with ``{}``.

        Returns:
            Number of relations created or updated.

        Example:
            >>> count = mgmt.context.custom_items.create_relations(
            ...     [{
            ...         "from_uid": "SOURCE_UID",
            ...         "to_uid": "TARGET_UID",
            ...         "relation_type": "depends_on",
            ...         "edge_properties": {"source_file": "go.mod"},
            ...     }]
            ... )
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_createRelations",
                json_body={
                    "relations": [_wire_payload(relation) for relation in relations]
                },
            ),
            self._config.max_retries,
        )
        return int(
            BatchCreateCustomContextItemRelationsResponseDto.model_validate(
                data
            ).upserted_count
        )

    def update(
        self, uid: str, item: Optional[UpdateCustomContextItemDto] = None, **payload: Any
    ) -> UpdatedCustomContextItem:
        """Update mutable fields on a custom context item.

        Args:
            uid: Custom context item identifier.
            item: The fields as an ``UpdateCustomContextItemDto``. Optional: pass them
                as keyword arguments instead, or both (the keywords win).
            **payload: Fields to update, such as description or topics.

        Returns:
            The update acknowledgement dict (``uid``).

        Example:
            >>> mgmt.context.custom_items.update(
            ...     "PLACEHOLDER_UID",
            ...     description="Updated summary",
            ... )
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_update",
                path_params={"uid": uid},
                json_body=_item_payload(item, payload),
            ),
            self._config.max_retries,
        )
        return cast(UpdatedCustomContextItem, dict(data))

    def batch_update(self, input: BatchUpdateCustomItems) -> BatchUpdatedCustomItems:
        """Apply up to 100 partial updates in one transaction.

        Args:
            input: One patch per distinct custom item UID.

        Returns:
            The affected count and updated UIDs in request order.

        Raises:
            UnprocessableError: A patch cannot be applied. All changes roll back.

        Example:
            >>> from modus.management.types.context_operations import BatchUpdateCustomItems
            >>> changes = BatchUpdateCustomItems.model_validate({
            ...     "items": [{"uid": "ITEM_UID", "patch": {"topics": ["billing"]}}]
            ... })
            >>> result = mgmt.context.custom_items.batch_update(changes)
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomManagementController_batchUpdate",
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return BatchUpdatedCustomItems.model_validate(data)

    def delete_relations(self, input: DeleteCustomRelations) -> DeletedCustomRelations:
        """Remove directed relations between visible context items.

        Args:
            input: Up to 500 source UID, target UID and relation type triples.

        Returns:
            The removed relations and their count. Missing relations are ignored.

        Example:
            >>> from modus.management.types.context_operations import DeleteCustomRelations
            >>> keys = [{"fromUid": "a", "toUid": "b", "relationType": "uses"}]
            >>> result = mgmt.context.custom_items.delete_relations(DeleteCustomRelations.model_validate({"relations": keys}))
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomManagementController_deleteRelations",
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return DeletedCustomRelations.model_validate(data)

    def prune(
        self, source_id: str, collection_id: str, input: PruneCustomCollection
    ) -> BatchDeleteCustomContextItemsResponseDto:
        """Prune stale entities, samples and fields from a custom collection.

        Args:
            source_id: Source containing the collection.
            collection_id: Collection to prune.
            input: Nonempty list of external IDs to keep. Set validate_only to
                preview or pass cursor to continue with the next page.

        Returns:
            Matching items, deletion count and continuation cursor.

        Example:
            >>> from modus.management.types.context_operations import PruneCustomCollection
            >>> selection = PruneCustomCollection(external_ids_to_keep=["c-1"], validate_only=True)
            >>> preview = mgmt.context.custom_items.prune("billing", "contracts", selection)
        """
        validate_id(source_id, name="source_id")
        validate_id(collection_id, name="collection_id")
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_prune",
                path_params={"sourceId": source_id, "collectionId": collection_id},
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return BatchDeleteCustomContextItemsResponseDto.model_validate(data)

    def delete_by_uids(self, input: DeleteCustomUids) -> CustomDeletionResult:
        """Preview or delete up to 1,000 custom items.

        Args:
            input: Required UIDs. Set ``validate_only=True`` to preview, or omit it to delete.
                Set ``cascade=True`` to include visible descendants and samples.

        Returns:
            The selected UIDs, affected count and whether this was a preview.

        Example:
            >>> from modus.management.types.context_operations import DeleteCustomUids
            >>> selection = DeleteCustomUids(uids=["ITEM_UID"], validate_only=True)
            >>> preview = mgmt.context.custom_items.delete_by_uids(selection)
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomManagementController_deleteByUids",
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return CustomDeletionResult.model_validate(data)

    def move(self, uid: str, input: MoveCustomItem) -> MovedCustomItems:
        """Move a custom item and its descendants to an empty path at the same depth.

        Args:
            uid: UID of the item to move.
            input: Full destination path, including the source ID.

        Returns:
            A map from each old UID to its new UID for subsequent requests.

        Example:
            >>> from modus.management.types.context_operations import MoveCustomItem
            >>> path = MoveCustomItem(source_id="billing", collection_id="archive")
            >>> moved = mgmt.context.custom_items.move("ITEM_UID", path)
        """
        validate_id(uid, name="uid")
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomManagementController_move",
                path_params={"uid": uid},
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return MovedCustomItems.model_validate(data)

    def delete(self, uid: str) -> ContextItemDeletion:
        """Delete a custom context item.

        Args:
            uid: Custom context item identifier.

        Returns:
            Deletion metadata for the removed item.

        Example:
            >>> result = mgmt.context.custom_items.delete("PLACEHOLDER_UID")
            >>> result.uid
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_delete",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return ContextItemDeletion.model_validate(raw)

    def batch_delete(
        self,
        *,
        source_id: str,
        collection_id: Optional[str] = None,
        external_id: Optional[str] = None,
        kind: Optional[str] = None,
        cascade: Optional[bool] = None,
        cursor: Optional[str] = None,
        validate_only: Optional[bool] = None,
    ) -> BatchDeleteCustomContextItemsResponseDto:
        """Delete custom context items selected by source key.

        Only items you can manage are deleted, and integration-derived context
        items are never affected. By default only the targeted node is removed.
        Use ``cascade`` to include descendants.
        Each call processes up to 1000 items. When ``truncated`` is true, call
        again with ``cursor=next_cursor``. Run a fresh pass to catch items
        added or recreated behind the cursor during the sweep.

        Args:
            source_id: Source to delete from. Required.
            collection_id: Narrow to one collection inside the source.
            external_id: Narrow to one entity inside the collection. Requires ``collection_id``.
            kind: Which kind to delete at the selected path for a non-cascade delete; disambiguates
                an entity from its samples at the same path. Defaults to the metadata item.
            cascade: Also delete everything beneath the targeted node.
            validate_only: Preview matching UIDs without deleting anything.
            cursor: Continuation cursor from a previous response ``next_cursor``.

        Returns:
            Deletion count, cursor and UIDs deleted or previewed on this page.

        Example:
            >>> result = mgmt.context.custom_items.batch_delete(
            ...     source_id="billing-db", collection_id="contracts", cascade=True
            ... )
            >>> result.deleted_count, result.truncated
        """
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "CustomContextItemsController_batchDelete",
                path_params={"sourceId": source_id},
                json_body=_batch_delete_body(collection_id, external_id, kind, cascade, cursor, validate_only),
            ),
            self._config.max_retries,
        )
        return BatchDeleteCustomContextItemsResponseDto.model_validate(data)


class AsyncCustomContextItemsResource:
    """Customer-owned context items for internal systems and custom databases."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search_query: Optional[str] = None,
        topics: Optional[List[str]] = None,
        context_types: Optional[List[str]] = None,
        source_id: Optional[str] = None,
        collection_id: Optional[str] = None,
        external_id: Optional[str] = None,
    ) -> AsyncPage[ContextItem]:
        """List custom context items in the organization.

        Args:
            page_size: Maximum items per page.
            page_token: Cursor from a previous page.
            search_query: Word search: returns rows that contain every word of
                the query, case-insensitive.
            topics: Optional topic filters.
            context_types: Custom types such as ``custom_field_metadata``.
            source_id: Restrict to one customer-defined source and everything beneath it.
            collection_id: Restrict to one collection inside the source. Requires ``source_id``.
            external_id: Restrict to one entity inside the collection. Requires
                ``source_id`` and ``collection_id``.

        Returns:
            A page of custom context items.
        """
        validate_page_size(page_size)
        return await self._list_page(
            page_size, page_token, search_query, topics, context_types, source_id, collection_id, external_id
        )

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search_query: Optional[str],
        topics: Optional[List[str]],
        context_types: Optional[List[str]],
        source_id: Optional[str] = None,
        collection_id: Optional[str] = None,
        external_id: Optional[str] = None,
    ) -> AsyncPage[ContextItem]:
        params = _custom_list_params(
            page_size, page_token, search_query, topics, context_types, source_id, collection_id, external_id
        )
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http, "CustomContextItemsController_list", query=params
            ),
            self._config.max_retries,
        )
        return build_async_aip_page(
            data,
            "contextItems",
            ContextItem,
            lambda cur: self._list_page(
                page_size, cur, search_query, topics, context_types, source_id, collection_id, external_id
            ),
        )

    async def get(self, uid: str) -> ContextItem:
        """Fetch one custom context item by uid.

        Args:
            uid: Custom context item identifier.

        Returns:
            The matching custom context item.
        """
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_get",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return ContextItem.model_validate(data)

    async def create(
        self, item: Optional[CreateCustomContextItemDto] = None, **payload: Any
    ) -> CreatedCustomContextItem:
        """Create a custom context item for an internal system or custom database."""
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_create",
                json_body=_item_payload(item, payload),
            ),
            self._config.max_retries,
        )
        return _with_created_uid(dict(data))

    async def batch_create(
        self, items: Sequence[Union[CreateCustomContextItemDto, Mapping[str, Any]]]
    ) -> List[CreatedCustomContextItem]:
        """Create or update a batch of custom context items by stable hierarchy."""
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_batchCreate",
                json_body={"items": [_wire_payload(item) for item in items]},
            ),
            self._config.max_retries,
        )
        raw_items = dict(data).get("contextItems", [])
        return (
            [_with_created_uid(dict(item)) for item in raw_items]
            if isinstance(raw_items, list)
            else []
        )

    async def create_relations(self, relations: Sequence[Union[CreateCustomContextItemRelationDto, Mapping[str, Any]]]) -> int:
        """Create or update typed relations between context items.

        Args:
            relations: ``CreateCustomContextItemRelationDto`` models, or dicts with
                ``from_uid``, ``to_uid``, ``relation_type``, and optional flat ``edge_properties`` (primitives or primitive arrays). Omitting ``edge_properties`` replaces the stored map with ``{}``.

        Returns:
            Number of relations created or updated.
        """
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_createRelations",
                json_body={
                    "relations": [_wire_payload(relation) for relation in relations]
                },
            ),
            self._config.max_retries,
        )
        return int(
            BatchCreateCustomContextItemRelationsResponseDto.model_validate(
                data
            ).upserted_count
        )

    async def update(
        self, uid: str, item: Optional[UpdateCustomContextItemDto] = None, **payload: Any
    ) -> UpdatedCustomContextItem:
        """Update mutable fields on a custom context item.

        Args:
            uid: Custom context item identifier.
            item: The fields as an ``UpdateCustomContextItemDto``. Optional: pass them
                as keyword arguments instead, or both (the keywords win).
            **payload: Fields to update, such as description or topics.

        Returns:
            The update acknowledgement dict (``uid``).
        """
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_update",
                path_params={"uid": uid},
                json_body=_item_payload(item, payload),
            ),
            self._config.max_retries,
        )
        return cast(UpdatedCustomContextItem, dict(data))

    async def batch_update(self, input: BatchUpdateCustomItems) -> BatchUpdatedCustomItems:
        """Apply up to 100 partial updates in one transaction.

        Args:
            input: One patch per distinct custom item UID.

        Returns:
            The affected count and updated UIDs in request order.

        Raises:
            UnprocessableError: A patch cannot be applied. All changes roll back.
        """
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomManagementController_batchUpdate",
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return BatchUpdatedCustomItems.model_validate(data)

    async def delete_relations(self, input: DeleteCustomRelations) -> DeletedCustomRelations:
        """Remove directed relations between visible context items.

        Args:
            input: Up to 500 source UID, target UID and relation type triples.

        Returns:
            The removed relations and their count. Missing relations are ignored.
        """
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomManagementController_deleteRelations",
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return DeletedCustomRelations.model_validate(data)

    async def prune(
        self, source_id: str, collection_id: str, input: PruneCustomCollection
    ) -> BatchDeleteCustomContextItemsResponseDto:
        """Prune stale entities, samples and fields from a custom collection.

        Args:
            source_id: Source containing the collection.
            collection_id: Collection to prune.
            input: Nonempty list of external IDs to keep. Set validate_only to
                preview or pass cursor to continue with the next page.

        Returns:
            Matching items, deletion count and continuation cursor.
        """
        validate_id(source_id, name="source_id")
        validate_id(collection_id, name="collection_id")
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_prune",
                path_params={"sourceId": source_id, "collectionId": collection_id},
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return BatchDeleteCustomContextItemsResponseDto.model_validate(data)

    async def delete_by_uids(self, input: DeleteCustomUids) -> CustomDeletionResult:
        """Preview or delete up to 1,000 custom items.

        Args:
            input: Required UIDs. Set ``validate_only=True`` to preview, or omit it to delete.
                Set ``cascade=True`` to include visible descendants and samples.

        Returns:
            The selected UIDs, affected count and whether this was a preview.
        """
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomManagementController_deleteByUids",
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return CustomDeletionResult.model_validate(data)

    async def move(self, uid: str, input: MoveCustomItem) -> MovedCustomItems:
        """Move a custom item and its descendants to an empty path at the same depth.

        Args:
            uid: UID of the item to move.
            input: Full destination path, including the source ID.

        Returns:
            A map from each old UID to its new UID for subsequent requests.
        """
        validate_id(uid, name="uid")
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomManagementController_move",
                path_params={"uid": uid},
                json_body=_wire_payload(input),
            ),
            self._config.max_retries,
        )
        return MovedCustomItems.model_validate(data)

    async def delete(self, uid: str) -> ContextItemDeletion:
        """Delete a custom context item.

        Args:
            uid: Custom context item identifier.

        Returns:
            Deletion metadata for the removed item.
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_delete",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return ContextItemDeletion.model_validate(raw)

    async def batch_delete(
        self,
        *,
        source_id: str,
        collection_id: Optional[str] = None,
        external_id: Optional[str] = None,
        kind: Optional[str] = None,
        cascade: Optional[bool] = None,
        cursor: Optional[str] = None,
        validate_only: Optional[bool] = None,
    ) -> BatchDeleteCustomContextItemsResponseDto:
        """Delete custom context items selected by source key.

        Only items you can manage are deleted, and integration-derived context
        items are never affected. By default only the targeted node is removed.
        Use ``cascade`` to include descendants.
        Each call processes up to 1000 items. When ``truncated`` is true, call
        again with ``cursor=next_cursor``. Run a fresh pass to catch items
        added or recreated behind the cursor during the sweep.

        Args:
            source_id: Source to delete from. Required.
            collection_id: Narrow to one collection inside the source.
            external_id: Narrow to one entity inside the collection. Requires ``collection_id``.
            kind: Which kind to delete at the selected path for a non-cascade delete; disambiguates
                an entity from its samples at the same path. Defaults to the metadata item.
            cascade: Also delete everything beneath the targeted node.
            validate_only: Preview matching UIDs without deleting anything.
            cursor: Continuation cursor from a previous response ``next_cursor``.

        Returns:
            Deletion count, cursor and UIDs deleted or previewed on this page.
        """
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CustomContextItemsController_batchDelete",
                path_params={"sourceId": source_id},
                json_body=_batch_delete_body(collection_id, external_id, kind, cascade, cursor, validate_only),
            ),
            self._config.max_retries,
        )
        return BatchDeleteCustomContextItemsResponseDto.model_validate(data)
