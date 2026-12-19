# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types.context_operations import (
    BatchGetContextItemsRequest,
    BatchGetContextItemsResponse,
    ClearConnectionErrors,
    ClearContextItemErrors,
    ClearItemErrorsResponse,
    CoverageNodeItemsResponse,
    CoverageRefreshResponse,
    CoverageReportsResponse,
    DashboardSummaryResponse,
    DataAssetsResponse,
    EditCountsResponse,
    FilterCountsResponse,
    ImagePreviewResponse,
    ListContextItemsResponse,
    NewActivityResponse,
    RawObjectResponse,
    RequestRescanBody,
    RescanRequestedResponse,
    RescanStatusResponse,
    SearchContextEntitiesRequest,
    SearchContextEntitiesResponse,
    SearchContextItemsRequest,
    TimeQuantilesResponse,
    UsageTopResponse,
)


class _ContextReportingResourceBase:
    """Generated base for the management ``context.reporting`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def get_summary(
        self,
        *,
        include_sunburst_buckets: Optional[bool] = None,
        section: Optional[str] = None,
    ) -> DashboardSummaryResponse:
        """
        Get the Context dashboard summary.

        Aggregated totals + sunburst chart data + topic facets for the org-wide context dashboard.
        Pass a section to request one part at a time.

        **Requires:** ``context:read``

        Args:
            include_sunburst_buckets: When true, includes the raw sunburst bucket array in the
                response. Defaults to false.
            section: Returns only one independently rendered dashboard section.

        Returns:
            Aggregated dashboard payload.

        Example:
            >>> mgmt.context.reporting.get_summary()
        """
        query: dict = {}
        if include_sunburst_buckets is not None:
            query["includeSunburstBuckets"] = include_sunburst_buckets
        if section is not None:
            query["section"] = section
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_dashboardSummary",
                query=query,
            ),
            self._config.max_retries,
        )
        return DashboardSummaryResponse.model_validate(raw)

    def list_coverage(self) -> CoverageReportsResponse:
        """
        List Context coverage reports.

        Walks the datamap object-type hierarchy and returns one funnel-style coverage card per
        connection. Each contextType listed shows aggregated (expected, persisted, errored) counts.

        **Requires:** ``context:read``

        Returns:
            Array of per-connection coverage reports.

        Example:
            >>> mgmt.context.reporting.list_coverage()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_coverageReports",
            ),
            self._config.max_retries,
        )
        return CoverageReportsResponse.model_validate(raw)

    def refresh_coverage(
        self,
        connection_id: str,
        *,
        integration_type: str,
    ) -> CoverageRefreshResponse:
        """
        Refresh coverage for a connection.

        Requests fresh coverage counts for the selected connection.

        **Requires:** ``context:write``

        Returns:
            Handle for the requested refresh.

        Example:
            >>> mgmt.context.reporting.refresh_coverage("CONNECTION_ID", integration_type='postgres')
        """
        validate_id(connection_id, name="connection_id")
        query: dict = {"integrationType": integration_type}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_triggerCoverageRefresh",
                path_params={"connectionId": connection_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return CoverageRefreshResponse.model_validate(raw)

    def request_rescan(self, input: RequestRescanBody) -> RescanRequestedResponse:
        """
        Rescan a Context item.

        Queues a fresh scan of the item and everything under it. Returns a conflict if a rescan
        already covers the item.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`RequestRescanBody`.

        Returns:
            The started rescan: ``id`` names the mining workflow that runs it.

        Example:
            >>> from modus.management.types.context_operations import RequestRescanBody

        Example:
            >>> mgmt.context.reporting.request_rescan(RequestRescanBody.model_validate({"contextItemUid": "context-item-uid"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_requestRescan",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RescanRequestedResponse.model_validate(raw)

    def get_rescan_status(self, *, context_item_uid: str) -> RescanStatusResponse:
        """
        Get the rescan status of a Context item.

        Whether a rescan can start from the item, the queued or running rescan that already re-mines
        it with its progress, and the latest finished one with its final counts.

        **Requires:** ``context:read``

        Args:
            context_item_uid: Context item whose rescan state is reported.

        Returns:
            Rescan support and the covering rescan, if any.

        Example:
            >>> mgmt.context.reporting.get_rescan_status(context_item_uid='context-item-uid')
        """
        query: dict = {"contextItemUid": context_item_uid}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_rescanStatus",
                query=query,
            ),
            self._config.max_retries,
        )
        return RescanStatusResponse.model_validate(raw)

    def list_coverage_items(
        self,
        node_id: str,
        *,
        connection_id: str,
        context_type: str,
        child_identity_field: str,
        mode: Optional[str] = None,
        top_level_object_type_id: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> CoverageNodeItemsResponse:
        """
        List items for a Context coverage node.

        Drill-down for a single coverage funnel row — returns paginated items in the requested mode
        (``existing`` / ``missing`` / ``stale`` / ``errored``). Use ``connection_id``,
        ``context_type``, and ``child_identity_field`` to select the coverage row.

        **Requires:** ``context:read``

        Args:
            node_id: Opaque coverage-node identifier used for URL grouping.
            connection_id: Connection id the coverage report is rooted at.
            context_type: Context type the coverage row belongs to.
            child_identity_field: Field on the child object that identifies the row (e.g. ``Id``,
                ``email``).
            mode: Mode: ``existing`` (default), ``missing``, ``stale``, or ``errored``.
            top_level_object_type_id: Top-level object-type id (when applicable).
            cursor: Opaque cursor for the next page.
            limit: Max items per page.

        Returns:
            Paginated drill-down rows.

        Example:
            >>> mgmt.context.reporting.list_coverage_items("NODE_ID", connection_id='connection-id', context_type='postgres_table', child_identity_field='child-identity-field')
        """
        validate_id(node_id, name="node_id")
        query: dict = {
            "connectionId": connection_id,
            "contextType": context_type,
            "childIdentityField": child_identity_field,
        }
        if mode is not None:
            query["mode"] = mode
        if top_level_object_type_id is not None:
            query["topLevelObjectTypeId"] = top_level_object_type_id
        if cursor is not None:
            query["cursor"] = cursor
        if limit is not None:
            query["limit"] = limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_coverageNodeItems",
                path_params={"nodeId": node_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return CoverageNodeItemsResponse.model_validate(raw)

    def get_edit_counts(self) -> EditCountsResponse:
        """
        Get Context edit counts by editor.

        Returns the count of manual edits per editor (resolved from the
        ``last_update_metadata.editedByEmail`` / ``edited_by_name`` audit fields). Used by the
        dashboard sidebar to render the editors filter list.

        **Requires:** ``context:read``

        Returns:
            Editor counts.

        Example:
            >>> mgmt.context.reporting.get_edit_counts()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_userEditCounts",
            ),
            self._config.max_retries,
        )
        return EditCountsResponse.model_validate(raw)

    def get_time_quantiles(self) -> TimeQuantilesResponse:
        """
        Get Context update-age quantiles.

        Computes 25th/50th/75th percentile of context-item ``updated_at`` age (last 90 days). The
        values are expressed in seconds.

        **Requires:** ``context:read``

        Returns:
            Quantile triple or null when there are no recent items.

        Example:
            >>> mgmt.context.reporting.get_time_quantiles()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_timeQuantiles",
            ),
            self._config.max_retries,
        )
        return TimeQuantilesResponse.model_validate(raw)

    def get_filter_counts(
        self,
        *,
        facets: Optional[_List[str]] = None,
        context_types: Optional[_List[str]] = None,
        verification_statuses: Optional[_List[str]] = None,
        update_sources: Optional[_List[str]] = None,
        user_id: Optional[str] = None,
        topics: Optional[_List[str]] = None,
        topic_limit: Optional[int] = None,
        topic_offset: Optional[int] = None,
        topic_search: Optional[str] = None,
        data_assets: Optional[str] = None,
        time_bucket: Optional[str] = None,
        created_within_hours: Optional[int] = None,
        sensitive_info_types: Optional[_List[str]] = None,
        sensitivity_levels: Optional[_List[str]] = None,
        sensitive_info_type_limit: Optional[int] = None,
        sensitive_info_type_offset: Optional[int] = None,
        sensitive_info_type_search: Optional[str] = None,
        exclude_context_types: Optional[_List[str]] = None,
        source_kinds: Optional[_List[str]] = None,
        source_kind_context_types: Optional[str] = None,
    ) -> FilterCountsResponse:
        """
        Get filtered Context facet counts.

        Returns requested dashboard facet counts with cross-filtering applied (each facet count
        reflects the *other* selected filters). Omitting ``facets`` returns every family.

        **Requires:** ``context:read``

        Args:
            data_assets: URL-encoded JSON array of ``{ connection_id, path?, database?, schema?,
                contextTypes? }``. Used to cross-filter facet counts by selected data assets.
                ``context_types``: Only this connection's items of these context types (1-200).
                Allowed on a whole-connection entry (no path) when no entry in the same list has a
                path.
            time_bucket: URL-encoded JSON ``{ lowerHours, upperHours }``. ``upperHours: null`` for
                open-ended.
            created_within_hours: Count only items created in the last N hours.
            sensitivity_levels: Match any selected sensitivity level. Non-sensitive requires a
                completed inspection without sensitive or flagged findings.
            exclude_context_types: Leave out items of these context types. Repeat the parameter or
                separate values with commas.
            source_kinds: Also match items people added (uploads) or Modus learned (learnings), in
                addition to the selected dataAssets. Repeat the parameter or separate values with
                commas.
            source_kind_context_types: URL-encoded JSON ``{ uploads?: string[]; learnings?: string[]
                }``. Narrows a source kind named in sourceKinds to these context types (1-200 per
                kind), without narrowing the selected dataAssets.

        Returns:
            Facet counts for the dashboard sidebar.

        Example:
            >>> mgmt.context.reporting.get_filter_counts()
        """
        query: dict = {}
        if facets is not None:
            query["facets"] = facets
        if context_types is not None:
            query["contextTypes"] = context_types
        if verification_statuses is not None:
            query["verificationStatuses"] = verification_statuses
        if update_sources is not None:
            query["updateSources"] = update_sources
        if user_id is not None:
            query["userId"] = user_id
        if topics is not None:
            query["topics"] = topics
        if topic_limit is not None:
            query["topicLimit"] = topic_limit
        if topic_offset is not None:
            query["topicOffset"] = topic_offset
        if topic_search is not None:
            query["topicSearch"] = topic_search
        if data_assets is not None:
            query["dataAssets"] = data_assets
        if time_bucket is not None:
            query["timeBucket"] = time_bucket
        if created_within_hours is not None:
            query["createdWithinHours"] = created_within_hours
        if sensitive_info_types is not None:
            query["sensitiveInfoTypes"] = sensitive_info_types
        if sensitivity_levels is not None:
            query["sensitivityLevels"] = sensitivity_levels
        if sensitive_info_type_limit is not None:
            query["sensitiveInfoTypeLimit"] = sensitive_info_type_limit
        if sensitive_info_type_offset is not None:
            query["sensitiveInfoTypeOffset"] = sensitive_info_type_offset
        if sensitive_info_type_search is not None:
            query["sensitiveInfoTypeSearch"] = sensitive_info_type_search
        if exclude_context_types is not None:
            query["excludeContextTypes"] = exclude_context_types
        if source_kinds is not None:
            query["sourceKinds"] = source_kinds
        if source_kind_context_types is not None:
            query["sourceKindContextTypes"] = source_kind_context_types
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_filterCounts",
                query=query,
            ),
            self._config.max_retries,
        )
        return FilterCountsResponse.model_validate(raw)

    def list_data_assets(
        self,
        *,
        include: Optional[_List[str]] = None,
        category: Optional[str] = None,
        connection_id: Optional[str] = None,
        parent_path: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        search: Optional[str] = None,
        context_types: Optional[_List[str]] = None,
        verification_statuses: Optional[_List[str]] = None,
        update_sources: Optional[_List[str]] = None,
        user_id: Optional[str] = None,
        topics: Optional[_List[str]] = None,
        time_bucket: Optional[str] = None,
        sensitive_info_types: Optional[_List[str]] = None,
        sensitivity_levels: Optional[_List[str]] = None,
        exclude_context_types: Optional[_List[str]] = None,
    ) -> DataAssetsResponse:
        """
        List Context data assets.

        Returns connection summaries plus a paginated slice of asset rows in the requested category.
        Pass a category or connection to narrow the result. With a connection, ``parent_path`` lists
        the assets one level below that path instead.

        **Requires:** ``context:read``

        Args:
            include: ``context_type_counts`` adds ``context_type_counts`` to each connection: its
                item count per context type, under the same filters as its ``filtered_count``. Like
                that count, it ignores the data-asset selection, including any context types picked
                for a connection, so picking one type never zeroes the others; ``context_types`` and
                the other filters still apply. Repeat the parameter or separate values with commas.
            category: Limit results to one platform category (e.g. ``salesforce``).
            connection_id: Limit results to one specific connection (UUID). Required with
                ``parent_path``.
            parent_path: A JSON array of at most one path segment under ``connection_id``. When set,
                lists the assets one segment below that path instead of the connection's top-level
                assets: ``[]`` lists its first level, ``["<id>"]`` the assets inside that
                first-level asset.
            search: Case-insensitive substring search over display_name or path.
            time_bucket: URL-encoded JSON ``{ lowerHours, upperHours }``. ``upperHours: null`` for
                open-ended.
            sensitivity_levels: Match any selected sensitivity level. Non-sensitive requires a
                completed inspection without sensitive or flagged findings.
            exclude_context_types: Leave out items of these context types. Repeat the parameter or
                separate values with commas.

        Returns:
            Paginated data asset entries.

        Example:
            >>> mgmt.context.reporting.list_data_assets()
        """
        query: dict = {}
        if include is not None:
            query["include"] = include
        if category is not None:
            query["category"] = category
        if connection_id is not None:
            query["connectionId"] = connection_id
        if parent_path is not None:
            query["parentPath"] = parent_path
        if limit is not None:
            query["limit"] = limit
        if offset is not None:
            query["offset"] = offset
        if search is not None:
            query["search"] = search
        if context_types is not None:
            query["contextTypes"] = context_types
        if verification_statuses is not None:
            query["verificationStatuses"] = verification_statuses
        if update_sources is not None:
            query["updateSources"] = update_sources
        if user_id is not None:
            query["userId"] = user_id
        if topics is not None:
            query["topics"] = topics
        if time_bucket is not None:
            query["timeBucket"] = time_bucket
        if sensitive_info_types is not None:
            query["sensitiveInfoTypes"] = sensitive_info_types
        if sensitivity_levels is not None:
            query["sensitivityLevels"] = sensitivity_levels
        if exclude_context_types is not None:
            query["excludeContextTypes"] = exclude_context_types
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextReportingController_dataAssets",
                query=query,
            ),
            self._config.max_retries,
        )
        return DataAssetsResponse.model_validate(raw)

    def get_image_preview(self, uid: str) -> ImagePreviewResponse:
        """
        Get a Context item image preview URL.

        **Requires:** ``context:read``

        Args:
            uid: Context item ID.

        Example:
            >>> mgmt.context.reporting.get_image_preview("UID")
        """
        validate_id(uid, name="uid")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemsController_imagePreview",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return ImagePreviewResponse.model_validate(raw)

    def get_item_attachment(self, *, uid: str, s3_key: str) -> RawObjectResponse:
        """
        Get a Context item attachment.

        Returns the UTF-8 content of an attachment referenced by a readable Context item. Pass the
        item ID and the attachment key.

        **Requires:** ``context:read``

        Args:
            uid: UUID of the context item whose body this key holds.
            s3_key: Tenant-scoped S3 key (forwarded verbatim to the storage helper).

        Example:
            >>> mgmt.context.reporting.get_item_attachment(uid='7a3f9d2c-1111-4000-a000-000000000abc', s3_key='notes/abc-123/content.md')
        """
        query: dict = {"uid": uid, "s3Key": s3_key}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemsController_rawObject",
                query=query,
            ),
            self._config.max_retries,
        )
        return RawObjectResponse.model_validate(raw)

    def batch_get_items(self, input: BatchGetContextItemsRequest) -> BatchGetContextItemsResponse:
        """
        Get Context items by their IDs.

        Returns context items for the supplied UIDs in request order. Missing or inaccessible items
        are omitted.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`BatchGetContextItemsRequest`.

        Example:
            >>> from modus.management.types.context_operations import BatchGetContextItemsRequest

        Example:
            >>> mgmt.context.reporting.batch_get_items(BatchGetContextItemsRequest.model_validate({"uids": ["7a3f9d2c-1111-4000-a000-000000000abc", "8b4c1f3d-2222-4000-a000-000000000def"]}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemsController_batchGet",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return BatchGetContextItemsResponse.model_validate(raw)

    def search_items(self, input: SearchContextItemsRequest) -> ListContextItemsResponse:
        """
        Search Context items.

        Search with a recursive AND/OR filter using ``query_structure``, ``list_data_assets``,
        ``update_sources``, ``user_id``, ``time_bucket``, and ``from_end``.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`SearchContextItemsRequest`.

        Example:
            >>> from modus.management.types.context_operations import SearchContextItemsRequest

        Example:
            >>> mgmt.context.reporting.search_items(SearchContextItemsRequest.model_validate({}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemsController_search",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ListContextItemsResponse.model_validate(raw)

    def search_entities(self, input: SearchContextEntitiesRequest) -> SearchContextEntitiesResponse:
        """
        Search Context entities.

        Returns matching integration entities such as tables and channels, plus standalone items
        such as notes and files. ``mode: 'picker'`` drives a lazy asset tree instead, with
        ``child_count`` and keyset/offset ``next_page_token`` paging, or looks up exact
        ``data_paths`` or ``leaf_ids``.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`SearchContextEntitiesRequest`.

        Example:
            >>> from modus.management.types.context_operations import SearchContextEntitiesRequest

        Example:
            >>> mgmt.context.reporting.search_entities(SearchContextEntitiesRequest.model_validate({}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemsController_searchEntities",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SearchContextEntitiesResponse.model_validate(raw)

    def clear_item_errors(self, input: ClearContextItemErrors) -> ClearItemErrorsResponse:
        """
        Clear a group of Context item errors.

        Clears the errors of one context-type partition across the organization. To clear one
        connection or one row, use the connection route.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`ClearContextItemErrors`.

        Example:
            >>> from modus.management.types.context_operations import ClearContextItemErrors

        Example:
            >>> mgmt.context.reporting.clear_item_errors(ClearContextItemErrors.model_validate({"contextType": "salesforce_object_field"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemsController_clearErrors",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ClearItemErrorsResponse.model_validate(raw)

    def clear_connection_errors(
        self,
        connection_id: str,
        input: ClearConnectionErrors,
    ) -> ClearItemErrorsResponse:
        """
        Clear the Context item errors of a connection.

        Clears the errors of one context-type partition for the connection, or of one row when
        ``data_path`` is given.

        **Requires:** ``context:write``

        Args:
            connection_id: Connection ID.
            input: Request body; see :class:`ClearConnectionErrors`.

        Example:
            >>> from modus.management.types.context_operations import ClearConnectionErrors

        Example:
            >>> mgmt.context.reporting.clear_connection_errors("CONNECTION_ID", ClearConnectionErrors.model_validate({"contextType": "salesforce_object_field"}))
        """
        validate_id(connection_id, name="connection_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextItemsController_clearConnectionErrors",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ClearItemErrorsResponse.model_validate(raw)

    def get_new_activity(self, *, days: int) -> NewActivityResponse:
        """
        Get recent Context activity.

        **Requires:** ``context:read``

        Example:
            >>> mgmt.context.reporting.get_new_activity(days=7)
        """
        query: dict = {"days": days}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextActivityController_getNew",
                query=query,
            ),
            self._config.max_retries,
        )
        return NewActivityResponse.model_validate(raw)

    def get_top_usage(self, *, days: int, limit: Optional[int] = None) -> UsageTopResponse:
        """
        Get the most-used Context items.

        **Requires:** ``context:read``

        Example:
            >>> mgmt.context.reporting.get_top_usage(days=7)
        """
        query: dict = {"days": days}
        if limit is not None:
            query["limit"] = limit
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextUsageController_getTop",
                query=query,
            ),
            self._config.max_retries,
        )
        return UsageTopResponse.model_validate(raw)


class _AsyncContextReportingResourceBase:
    """Generated base for the management ``context.reporting`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def get_summary(
        self,
        *,
        include_sunburst_buckets: Optional[bool] = None,
        section: Optional[str] = None,
    ) -> DashboardSummaryResponse:
        """
        Get the Context dashboard summary.

        Aggregated totals + sunburst chart data + topic facets for the org-wide context dashboard.
        Pass a section to request one part at a time.

        **Requires:** ``context:read``

        Args:
            include_sunburst_buckets: When true, includes the raw sunburst bucket array in the
                response. Defaults to false.
            section: Returns only one independently rendered dashboard section.

        Returns:
            Aggregated dashboard payload.
        """
        query: dict = {}
        if include_sunburst_buckets is not None:
            query["includeSunburstBuckets"] = include_sunburst_buckets
        if section is not None:
            query["section"] = section
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_dashboardSummary",
                query=query,
            ),
            self._config.max_retries,
        )
        return DashboardSummaryResponse.model_validate(raw)

    async def list_coverage(self) -> CoverageReportsResponse:
        """
        List Context coverage reports.

        Walks the datamap object-type hierarchy and returns one funnel-style coverage card per
        connection. Each contextType listed shows aggregated (expected, persisted, errored) counts.

        **Requires:** ``context:read``

        Returns:
            Array of per-connection coverage reports.
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_coverageReports",
            ),
            self._config.max_retries,
        )
        return CoverageReportsResponse.model_validate(raw)

    async def refresh_coverage(
        self,
        connection_id: str,
        *,
        integration_type: str,
    ) -> CoverageRefreshResponse:
        """
        Refresh coverage for a connection.

        Requests fresh coverage counts for the selected connection.

        **Requires:** ``context:write``

        Returns:
            Handle for the requested refresh.
        """
        validate_id(connection_id, name="connection_id")
        query: dict = {"integrationType": integration_type}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_triggerCoverageRefresh",
                path_params={"connectionId": connection_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return CoverageRefreshResponse.model_validate(raw)

    async def request_rescan(self, input: RequestRescanBody) -> RescanRequestedResponse:
        """
        Rescan a Context item.

        Queues a fresh scan of the item and everything under it. Returns a conflict if a rescan
        already covers the item.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`RequestRescanBody`.

        Returns:
            The started rescan: ``id`` names the mining workflow that runs it.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_requestRescan",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RescanRequestedResponse.model_validate(raw)

    async def get_rescan_status(self, *, context_item_uid: str) -> RescanStatusResponse:
        """
        Get the rescan status of a Context item.

        Whether a rescan can start from the item, the queued or running rescan that already re-mines
        it with its progress, and the latest finished one with its final counts.

        **Requires:** ``context:read``

        Args:
            context_item_uid: Context item whose rescan state is reported.

        Returns:
            Rescan support and the covering rescan, if any.
        """
        query: dict = {"contextItemUid": context_item_uid}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_rescanStatus",
                query=query,
            ),
            self._config.max_retries,
        )
        return RescanStatusResponse.model_validate(raw)

    async def list_coverage_items(
        self,
        node_id: str,
        *,
        connection_id: str,
        context_type: str,
        child_identity_field: str,
        mode: Optional[str] = None,
        top_level_object_type_id: Optional[str] = None,
        cursor: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> CoverageNodeItemsResponse:
        """
        List items for a Context coverage node.

        Drill-down for a single coverage funnel row — returns paginated items in the requested mode
        (``existing`` / ``missing`` / ``stale`` / ``errored``). Use ``connection_id``,
        ``context_type``, and ``child_identity_field`` to select the coverage row.

        **Requires:** ``context:read``

        Args:
            node_id: Opaque coverage-node identifier used for URL grouping.
            connection_id: Connection id the coverage report is rooted at.
            context_type: Context type the coverage row belongs to.
            child_identity_field: Field on the child object that identifies the row (e.g. ``Id``,
                ``email``).
            mode: Mode: ``existing`` (default), ``missing``, ``stale``, or ``errored``.
            top_level_object_type_id: Top-level object-type id (when applicable).
            cursor: Opaque cursor for the next page.
            limit: Max items per page.

        Returns:
            Paginated drill-down rows.
        """
        validate_id(node_id, name="node_id")
        query: dict = {
            "connectionId": connection_id,
            "contextType": context_type,
            "childIdentityField": child_identity_field,
        }
        if mode is not None:
            query["mode"] = mode
        if top_level_object_type_id is not None:
            query["topLevelObjectTypeId"] = top_level_object_type_id
        if cursor is not None:
            query["cursor"] = cursor
        if limit is not None:
            query["limit"] = limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_coverageNodeItems",
                path_params={"nodeId": node_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return CoverageNodeItemsResponse.model_validate(raw)

    async def get_edit_counts(self) -> EditCountsResponse:
        """
        Get Context edit counts by editor.

        Returns the count of manual edits per editor (resolved from the
        ``last_update_metadata.editedByEmail`` / ``edited_by_name`` audit fields). Used by the
        dashboard sidebar to render the editors filter list.

        **Requires:** ``context:read``

        Returns:
            Editor counts.
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_userEditCounts",
            ),
            self._config.max_retries,
        )
        return EditCountsResponse.model_validate(raw)

    async def get_time_quantiles(self) -> TimeQuantilesResponse:
        """
        Get Context update-age quantiles.

        Computes 25th/50th/75th percentile of context-item ``updated_at`` age (last 90 days). The
        values are expressed in seconds.

        **Requires:** ``context:read``

        Returns:
            Quantile triple or null when there are no recent items.
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_timeQuantiles",
            ),
            self._config.max_retries,
        )
        return TimeQuantilesResponse.model_validate(raw)

    async def get_filter_counts(
        self,
        *,
        facets: Optional[_List[str]] = None,
        context_types: Optional[_List[str]] = None,
        verification_statuses: Optional[_List[str]] = None,
        update_sources: Optional[_List[str]] = None,
        user_id: Optional[str] = None,
        topics: Optional[_List[str]] = None,
        topic_limit: Optional[int] = None,
        topic_offset: Optional[int] = None,
        topic_search: Optional[str] = None,
        data_assets: Optional[str] = None,
        time_bucket: Optional[str] = None,
        created_within_hours: Optional[int] = None,
        sensitive_info_types: Optional[_List[str]] = None,
        sensitivity_levels: Optional[_List[str]] = None,
        sensitive_info_type_limit: Optional[int] = None,
        sensitive_info_type_offset: Optional[int] = None,
        sensitive_info_type_search: Optional[str] = None,
        exclude_context_types: Optional[_List[str]] = None,
        source_kinds: Optional[_List[str]] = None,
        source_kind_context_types: Optional[str] = None,
    ) -> FilterCountsResponse:
        """
        Get filtered Context facet counts.

        Returns requested dashboard facet counts with cross-filtering applied (each facet count
        reflects the *other* selected filters). Omitting ``facets`` returns every family.

        **Requires:** ``context:read``

        Args:
            data_assets: URL-encoded JSON array of ``{ connection_id, path?, database?, schema?,
                contextTypes? }``. Used to cross-filter facet counts by selected data assets.
                ``context_types``: Only this connection's items of these context types (1-200).
                Allowed on a whole-connection entry (no path) when no entry in the same list has a
                path.
            time_bucket: URL-encoded JSON ``{ lowerHours, upperHours }``. ``upperHours: null`` for
                open-ended.
            created_within_hours: Count only items created in the last N hours.
            sensitivity_levels: Match any selected sensitivity level. Non-sensitive requires a
                completed inspection without sensitive or flagged findings.
            exclude_context_types: Leave out items of these context types. Repeat the parameter or
                separate values with commas.
            source_kinds: Also match items people added (uploads) or Modus learned (learnings), in
                addition to the selected dataAssets. Repeat the parameter or separate values with
                commas.
            source_kind_context_types: URL-encoded JSON ``{ uploads?: string[]; learnings?: string[]
                }``. Narrows a source kind named in sourceKinds to these context types (1-200 per
                kind), without narrowing the selected dataAssets.

        Returns:
            Facet counts for the dashboard sidebar.
        """
        query: dict = {}
        if facets is not None:
            query["facets"] = facets
        if context_types is not None:
            query["contextTypes"] = context_types
        if verification_statuses is not None:
            query["verificationStatuses"] = verification_statuses
        if update_sources is not None:
            query["updateSources"] = update_sources
        if user_id is not None:
            query["userId"] = user_id
        if topics is not None:
            query["topics"] = topics
        if topic_limit is not None:
            query["topicLimit"] = topic_limit
        if topic_offset is not None:
            query["topicOffset"] = topic_offset
        if topic_search is not None:
            query["topicSearch"] = topic_search
        if data_assets is not None:
            query["dataAssets"] = data_assets
        if time_bucket is not None:
            query["timeBucket"] = time_bucket
        if created_within_hours is not None:
            query["createdWithinHours"] = created_within_hours
        if sensitive_info_types is not None:
            query["sensitiveInfoTypes"] = sensitive_info_types
        if sensitivity_levels is not None:
            query["sensitivityLevels"] = sensitivity_levels
        if sensitive_info_type_limit is not None:
            query["sensitiveInfoTypeLimit"] = sensitive_info_type_limit
        if sensitive_info_type_offset is not None:
            query["sensitiveInfoTypeOffset"] = sensitive_info_type_offset
        if sensitive_info_type_search is not None:
            query["sensitiveInfoTypeSearch"] = sensitive_info_type_search
        if exclude_context_types is not None:
            query["excludeContextTypes"] = exclude_context_types
        if source_kinds is not None:
            query["sourceKinds"] = source_kinds
        if source_kind_context_types is not None:
            query["sourceKindContextTypes"] = source_kind_context_types
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_filterCounts",
                query=query,
            ),
            self._config.max_retries,
        )
        return FilterCountsResponse.model_validate(raw)

    async def list_data_assets(
        self,
        *,
        include: Optional[_List[str]] = None,
        category: Optional[str] = None,
        connection_id: Optional[str] = None,
        parent_path: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        search: Optional[str] = None,
        context_types: Optional[_List[str]] = None,
        verification_statuses: Optional[_List[str]] = None,
        update_sources: Optional[_List[str]] = None,
        user_id: Optional[str] = None,
        topics: Optional[_List[str]] = None,
        time_bucket: Optional[str] = None,
        sensitive_info_types: Optional[_List[str]] = None,
        sensitivity_levels: Optional[_List[str]] = None,
        exclude_context_types: Optional[_List[str]] = None,
    ) -> DataAssetsResponse:
        """
        List Context data assets.

        Returns connection summaries plus a paginated slice of asset rows in the requested category.
        Pass a category or connection to narrow the result. With a connection, ``parent_path`` lists
        the assets one level below that path instead.

        **Requires:** ``context:read``

        Args:
            include: ``context_type_counts`` adds ``context_type_counts`` to each connection: its
                item count per context type, under the same filters as its ``filtered_count``. Like
                that count, it ignores the data-asset selection, including any context types picked
                for a connection, so picking one type never zeroes the others; ``context_types`` and
                the other filters still apply. Repeat the parameter or separate values with commas.
            category: Limit results to one platform category (e.g. ``salesforce``).
            connection_id: Limit results to one specific connection (UUID). Required with
                ``parent_path``.
            parent_path: A JSON array of at most one path segment under ``connection_id``. When set,
                lists the assets one segment below that path instead of the connection's top-level
                assets: ``[]`` lists its first level, ``["<id>"]`` the assets inside that
                first-level asset.
            search: Case-insensitive substring search over display_name or path.
            time_bucket: URL-encoded JSON ``{ lowerHours, upperHours }``. ``upperHours: null`` for
                open-ended.
            sensitivity_levels: Match any selected sensitivity level. Non-sensitive requires a
                completed inspection without sensitive or flagged findings.
            exclude_context_types: Leave out items of these context types. Repeat the parameter or
                separate values with commas.

        Returns:
            Paginated data asset entries.
        """
        query: dict = {}
        if include is not None:
            query["include"] = include
        if category is not None:
            query["category"] = category
        if connection_id is not None:
            query["connectionId"] = connection_id
        if parent_path is not None:
            query["parentPath"] = parent_path
        if limit is not None:
            query["limit"] = limit
        if offset is not None:
            query["offset"] = offset
        if search is not None:
            query["search"] = search
        if context_types is not None:
            query["contextTypes"] = context_types
        if verification_statuses is not None:
            query["verificationStatuses"] = verification_statuses
        if update_sources is not None:
            query["updateSources"] = update_sources
        if user_id is not None:
            query["userId"] = user_id
        if topics is not None:
            query["topics"] = topics
        if time_bucket is not None:
            query["timeBucket"] = time_bucket
        if sensitive_info_types is not None:
            query["sensitiveInfoTypes"] = sensitive_info_types
        if sensitivity_levels is not None:
            query["sensitivityLevels"] = sensitivity_levels
        if exclude_context_types is not None:
            query["excludeContextTypes"] = exclude_context_types
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextReportingController_dataAssets",
                query=query,
            ),
            self._config.max_retries,
        )
        return DataAssetsResponse.model_validate(raw)

    async def get_image_preview(self, uid: str) -> ImagePreviewResponse:
        """
        Get a Context item image preview URL.

        **Requires:** ``context:read``

        Args:
            uid: Context item ID.
        """
        validate_id(uid, name="uid")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemsController_imagePreview",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return ImagePreviewResponse.model_validate(raw)

    async def get_item_attachment(self, *, uid: str, s3_key: str) -> RawObjectResponse:
        """
        Get a Context item attachment.

        Returns the UTF-8 content of an attachment referenced by a readable Context item. Pass the
        item ID and the attachment key.

        **Requires:** ``context:read``

        Args:
            uid: UUID of the context item whose body this key holds.
            s3_key: Tenant-scoped S3 key (forwarded verbatim to the storage helper).
        """
        query: dict = {"uid": uid, "s3Key": s3_key}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemsController_rawObject",
                query=query,
            ),
            self._config.max_retries,
        )
        return RawObjectResponse.model_validate(raw)

    async def batch_get_items(
        self,
        input: BatchGetContextItemsRequest,
    ) -> BatchGetContextItemsResponse:
        """
        Get Context items by their IDs.

        Returns context items for the supplied UIDs in request order. Missing or inaccessible items
        are omitted.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`BatchGetContextItemsRequest`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemsController_batchGet",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return BatchGetContextItemsResponse.model_validate(raw)

    async def search_items(self, input: SearchContextItemsRequest) -> ListContextItemsResponse:
        """
        Search Context items.

        Search with a recursive AND/OR filter using ``query_structure``, ``list_data_assets``,
        ``update_sources``, ``user_id``, ``time_bucket``, and ``from_end``.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`SearchContextItemsRequest`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemsController_search",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ListContextItemsResponse.model_validate(raw)

    async def search_entities(
        self,
        input: SearchContextEntitiesRequest,
    ) -> SearchContextEntitiesResponse:
        """
        Search Context entities.

        Returns matching integration entities such as tables and channels, plus standalone items
        such as notes and files. ``mode: 'picker'`` drives a lazy asset tree instead, with
        ``child_count`` and keyset/offset ``next_page_token`` paging, or looks up exact
        ``data_paths`` or ``leaf_ids``.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`SearchContextEntitiesRequest`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemsController_searchEntities",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SearchContextEntitiesResponse.model_validate(raw)

    async def clear_item_errors(self, input: ClearContextItemErrors) -> ClearItemErrorsResponse:
        """
        Clear a group of Context item errors.

        Clears the errors of one context-type partition across the organization. To clear one
        connection or one row, use the connection route.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`ClearContextItemErrors`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemsController_clearErrors",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ClearItemErrorsResponse.model_validate(raw)

    async def clear_connection_errors(
        self,
        connection_id: str,
        input: ClearConnectionErrors,
    ) -> ClearItemErrorsResponse:
        """
        Clear the Context item errors of a connection.

        Clears the errors of one context-type partition for the connection, or of one row when
        ``data_path`` is given.

        **Requires:** ``context:write``

        Args:
            connection_id: Connection ID.
            input: Request body; see :class:`ClearConnectionErrors`.
        """
        validate_id(connection_id, name="connection_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextItemsController_clearConnectionErrors",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ClearItemErrorsResponse.model_validate(raw)

    async def get_new_activity(self, *, days: int) -> NewActivityResponse:
        """
        Get recent Context activity.

        **Requires:** ``context:read``
        """
        query: dict = {"days": days}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextActivityController_getNew",
                query=query,
            ),
            self._config.max_retries,
        )
        return NewActivityResponse.model_validate(raw)

    async def get_top_usage(self, *, days: int, limit: Optional[int] = None) -> UsageTopResponse:
        """
        Get the most-used Context items.

        **Requires:** ``context:read``
        """
        query: dict = {"days": days}
        if limit is not None:
            query["limit"] = limit
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextUsageController_getTop",
                query=query,
            ),
            self._config.max_retries,
        )
        return UsageTopResponse.model_validate(raw)
