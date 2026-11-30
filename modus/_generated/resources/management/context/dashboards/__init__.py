# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List
from typing import List as _List

from modus._config import ModusConfig
from modus._generated.models import (
    ListDashboardDraftSnapshotsResponseDto,
    ListDashboardVersionsResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types.context_dashboards import (
    Dashboard,
    DashboardDraftSnapshot,
    DashboardVersion,
)
from modus.management.types.context_operations import (
    DashboardExecutionCancelledResponse,
    DashboardFilterOptionsResponse,
    DashboardHistoryEntryResponse,
    DashboardTileExecutionResponse,
    EmailDashboard,
    ExecuteDashboardFilterOptions,
    ExecuteDashboardTile,
)


class _ContextDashboardsResourceBase:
    """Generated base for the management ``context.dashboards`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def delete(self, dashboard_id: str) -> None:
        """
        Delete a dashboard.

        Removes the dashboard from every listing and deletes its alert workflows. It cannot be
        restored through the API.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.

        Example:
            >>> mgmt.context.dashboards.delete("DASHBOARD_ID")
        """
        validate_id(dashboard_id, name="dashboard_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_delete",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )

    def list_draft_snapshots(self, dashboard_id: str) -> List[DashboardDraftSnapshot]:
        """
        List dashboard draft snapshots.

        Returns ids and timestamps of the most recent draft snapshots. Editors only.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.

        Example:
            >>> snapshots = mgmt.context.dashboards.list_draft_snapshots("DASHBOARD_ID")
            >>> [s.uid for s in snapshots]
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_listDraftSnapshots",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return ListDashboardDraftSnapshotsResponseDto.model_validate(raw).snapshots

    def cancel_ownership_transfer(self, dashboard_id: str) -> Dashboard:
        """
        Cancel an ownership transfer.

        Owner only. Clears the pending transfer and returns the dashboard.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.

        Example:
            >>> mgmt.context.dashboards.cancel_ownership_transfer("DASHBOARD_ID")
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_cancelOwnership",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    def accept_ownership_transfer(self, dashboard_id: str) -> Dashboard:
        """
        Accept an ownership transfer.

        Recipient only. Makes you the owner and clears the pending transfer.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.

        Example:
            >>> mgmt.context.dashboards.accept_ownership_transfer("DASHBOARD_ID")
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_acceptOwnership",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    def list_versions(self, dashboard_id: str) -> List[DashboardVersion]:
        """
        List dashboard versions.

        Returns the published versions, newest first, each with its full definition. Draft snapshots
        are not included. The response is not paginated and can be large.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.

        Example:
            >>> versions = mgmt.context.dashboards.list_versions("DASHBOARD_ID")
            >>> [(v.uid, v.version_number) for v in versions]
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_listVersions",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return ListDashboardVersionsResponseDto.model_validate(raw).versions

    def get_version(self, dashboard_id: str, version_id: str) -> Dashboard:
        """
        Get a dashboard version.

        Returns the dashboard as it was in the given version. For a draft snapshot (editors only)
        the view is reported as active and selectedVersion.versionNumber is null.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            version_id: Version id, or a draft snapshot id for editors.

        Example:
            >>> old = mgmt.context.dashboards.get_version("DASHBOARD_ID", "VERSION_ID")
            >>> old.selected_version.version_number
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(version_id, name="version_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_getVersion",
                path_params={"dashboardId": dashboard_id, "versionId": version_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    def restore_version(self, dashboard_id: str, version_id: str) -> Dashboard:
        """
        Restore a dashboard version.

        Replaces the current draft with the content of the given version. The outgoing draft is kept
        as a draft snapshot. Returns the draft view.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            version_id: Version id, or a draft snapshot id for editors.

        Example:
            >>> mgmt.context.dashboards.restore_version("DASHBOARD_ID", "VERSION_ID")
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(version_id, name="version_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_restore",
                path_params={"dashboardId": dashboard_id, "versionId": version_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    def list_history(self, dashboard_id: str, *, kind: str) -> _List[DashboardHistoryEntryResponse]:
        """
        List dashboard history.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.

        Example:
            >>> mgmt.context.dashboards.list_history("DASHBOARD_ID", kind='published')
        """
        validate_id(dashboard_id, name="dashboard_id")
        query: dict = {"kind": kind}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_history",
                path_params={"dashboardId": dashboard_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return [DashboardHistoryEntryResponse.model_validate(item) for item in raw]

    def email(self, dashboard_id: str, input: EmailDashboard) -> None:
        """
        Email a published dashboard link.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            input: Request body; see :class:`EmailDashboard`.

        Example:
            >>> from modus.management.types.context_operations import EmailDashboard

        Example:
            >>> mgmt.context.dashboards.email("DASHBOARD_ID", EmailDashboard.model_validate({"email": "member@example.com", "requestId": "65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba"}))
        """
        validate_id(dashboard_id, name="dashboard_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_email",
                path_params={"dashboardId": dashboard_id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    def execute_tile(
        self,
        dashboard_id: str,
        input: ExecuteDashboardTile,
    ) -> DashboardTileExecutionResponse:
        """
        Run a dashboard tile.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            input: Request body; see :class:`ExecuteDashboardTile`.

        Example:
            >>> from modus.management.types.context_operations import ExecuteDashboardTile

        Example:
            >>> mgmt.context.dashboards.execute_tile("DASHBOARD_ID", ExecuteDashboardTile.model_validate({"tileId": "tile-id", "filters": {}}))
        """
        validate_id(dashboard_id, name="dashboard_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_execute",
                path_params={"dashboardId": dashboard_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardTileExecutionResponse.model_validate(raw)

    def get_filter_options(
        self,
        dashboard_id: str,
        filter_id: str,
        input: ExecuteDashboardFilterOptions,
    ) -> DashboardFilterOptionsResponse:
        """
        Get options for a dashboard filter.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            filter_id: Dashboard filter ID.
            input: Request body; see :class:`ExecuteDashboardFilterOptions`.

        Example:
            >>> from modus.management.types.context_operations import ExecuteDashboardFilterOptions

        Example:
            >>> mgmt.context.dashboards.get_filter_options("DASHBOARD_ID", "FILTER_ID", ExecuteDashboardFilterOptions.model_validate({}))
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(filter_id, name="filter_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_filterOptions",
                path_params={"dashboardId": dashboard_id, "filterId": filter_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardFilterOptionsResponse.model_validate(raw)

    def cancel_execution(
        self,
        dashboard_id: str,
        execution_id: str,
    ) -> DashboardExecutionCancelledResponse:
        """
        Cancel a dashboard tile query.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            execution_id: Execution ID supplied when running the query.

        Example:
            >>> mgmt.context.dashboards.cancel_execution("DASHBOARD_ID", "EXECUTION_ID")
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(execution_id, name="execution_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardsController_cancelExecution",
                path_params={"dashboardId": dashboard_id, "executionId": execution_id},
            ),
            self._config.max_retries,
        )
        return DashboardExecutionCancelledResponse.model_validate(raw)


class _AsyncContextDashboardsResourceBase:
    """Generated base for the management ``context.dashboards`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def delete(self, dashboard_id: str) -> None:
        """
        Delete a dashboard.

        Removes the dashboard from every listing and deletes its alert workflows. It cannot be
        restored through the API.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
        """
        validate_id(dashboard_id, name="dashboard_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_delete",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )

    async def list_draft_snapshots(self, dashboard_id: str) -> List[DashboardDraftSnapshot]:
        """
        List dashboard draft snapshots.

        Returns ids and timestamps of the most recent draft snapshots. Editors only.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_listDraftSnapshots",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return ListDashboardDraftSnapshotsResponseDto.model_validate(raw).snapshots

    async def cancel_ownership_transfer(self, dashboard_id: str) -> Dashboard:
        """
        Cancel an ownership transfer.

        Owner only. Clears the pending transfer and returns the dashboard.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_cancelOwnership",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    async def accept_ownership_transfer(self, dashboard_id: str) -> Dashboard:
        """
        Accept an ownership transfer.

        Recipient only. Makes you the owner and clears the pending transfer.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_acceptOwnership",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    async def list_versions(self, dashboard_id: str) -> List[DashboardVersion]:
        """
        List dashboard versions.

        Returns the published versions, newest first, each with its full definition. Draft snapshots
        are not included. The response is not paginated and can be large.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_listVersions",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return ListDashboardVersionsResponseDto.model_validate(raw).versions

    async def get_version(self, dashboard_id: str, version_id: str) -> Dashboard:
        """
        Get a dashboard version.

        Returns the dashboard as it was in the given version. For a draft snapshot (editors only)
        the view is reported as active and selectedVersion.versionNumber is null.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            version_id: Version id, or a draft snapshot id for editors.
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(version_id, name="version_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_getVersion",
                path_params={"dashboardId": dashboard_id, "versionId": version_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    async def restore_version(self, dashboard_id: str, version_id: str) -> Dashboard:
        """
        Restore a dashboard version.

        Replaces the current draft with the content of the given version. The outgoing draft is kept
        as a draft snapshot. Returns the draft view.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            version_id: Version id, or a draft snapshot id for editors.
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(version_id, name="version_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_restore",
                path_params={"dashboardId": dashboard_id, "versionId": version_id},
            ),
            self._config.max_retries,
        )
        return Dashboard.model_validate(raw)

    async def list_history(
        self,
        dashboard_id: str,
        *,
        kind: str,
    ) -> _List[DashboardHistoryEntryResponse]:
        """
        List dashboard history.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
        """
        validate_id(dashboard_id, name="dashboard_id")
        query: dict = {"kind": kind}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_history",
                path_params={"dashboardId": dashboard_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return [DashboardHistoryEntryResponse.model_validate(item) for item in raw]

    async def email(self, dashboard_id: str, input: EmailDashboard) -> None:
        """
        Email a published dashboard link.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            input: Request body; see :class:`EmailDashboard`.
        """
        validate_id(dashboard_id, name="dashboard_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_email",
                path_params={"dashboardId": dashboard_id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    async def execute_tile(
        self,
        dashboard_id: str,
        input: ExecuteDashboardTile,
    ) -> DashboardTileExecutionResponse:
        """
        Run a dashboard tile.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            input: Request body; see :class:`ExecuteDashboardTile`.
        """
        validate_id(dashboard_id, name="dashboard_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_execute",
                path_params={"dashboardId": dashboard_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardTileExecutionResponse.model_validate(raw)

    async def get_filter_options(
        self,
        dashboard_id: str,
        filter_id: str,
        input: ExecuteDashboardFilterOptions,
    ) -> DashboardFilterOptionsResponse:
        """
        Get options for a dashboard filter.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            filter_id: Dashboard filter ID.
            input: Request body; see :class:`ExecuteDashboardFilterOptions`.
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(filter_id, name="filter_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_filterOptions",
                path_params={"dashboardId": dashboard_id, "filterId": filter_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardFilterOptionsResponse.model_validate(raw)

    async def cancel_execution(
        self,
        dashboard_id: str,
        execution_id: str,
    ) -> DashboardExecutionCancelledResponse:
        """
        Cancel a dashboard tile query.

        **Requires:** ``context:write``

        Args:
            dashboard_id: Dashboard id, as shown in the app URL.
            execution_id: Execution ID supplied when running the query.
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(execution_id, name="execution_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardsController_cancelExecution",
                path_params={"dashboardId": dashboard_id, "executionId": execution_id},
            ),
            self._config.max_retries,
        )
        return DashboardExecutionCancelledResponse.model_validate(raw)
