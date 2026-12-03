# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional, Union

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types.context_operations import (
    CreateDashboardAlert,
    DashboardAlertRecipientOptionResponse,
    DashboardAlertResponse,
    ListDashboardAlertsResponse,
    UpdateDashboardAlert,
)


class _ContextDashboardAlertsResourceBase:
    """Generated base for the management ``context.dashboardAlerts`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(self, dashboard_id: str) -> ListDashboardAlertsResponse:
        """
        List dashboard alerts.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard ID.

        Example:
            >>> mgmt.context.dashboard_alerts.list("DASHBOARD_ID")
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardAlertsController_list",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return ListDashboardAlertsResponse.model_validate(raw)

    def list_recipients(
        self,
        dashboard_id: str,
        *,
        q: Optional[str] = None,
    ) -> _List[DashboardAlertRecipientOptionResponse]:
        """
        List eligible dashboard alert recipients.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard ID.

        Example:
            >>> mgmt.context.dashboard_alerts.list_recipients("DASHBOARD_ID")
        """
        validate_id(dashboard_id, name="dashboard_id")
        query: dict = {}
        if q is not None:
            query["q"] = q
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardAlertsController_recipientOptions",
                path_params={"dashboardId": dashboard_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return [DashboardAlertRecipientOptionResponse.model_validate(item) for item in raw]

    def create(self, dashboard_id: str, input: CreateDashboardAlert) -> DashboardAlertResponse:
        """
        Create a dashboard alert.

        **Requires:** ``context:read``, ``workflows:invoke``

        Args:
            dashboard_id: Dashboard ID.
            input: Request body; see :class:`CreateDashboardAlert`.

        Example:
            >>> from modus.management.types.context_operations import CreateDashboardAlert

        Example:
            >>> mgmt.context.dashboard_alerts.create("DASHBOARD_ID", CreateDashboardAlert.model_validate({"tileId": "tile-id", "name": "Weekly report", "operator": "above", "threshold": 1, "schedule": {"frequency": "hourly", "time_of_day": "09:00", "timezone": "UTC"}, "recipientUserIds": ["user_123"]}))
        """
        validate_id(dashboard_id, name="dashboard_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardAlertsController_create",
                path_params={"dashboardId": dashboard_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardAlertResponse.model_validate(raw)

    def update(
        self,
        dashboard_id: str,
        workflow_id: Union[int, str],
        input: UpdateDashboardAlert,
    ) -> DashboardAlertResponse:
        """
        Update a dashboard alert.

        **Requires:** ``context:read``, ``workflows:invoke``

        Args:
            dashboard_id: Dashboard ID.
            workflow_id: Workflow ID of the alert.
            input: Request body; see :class:`UpdateDashboardAlert`.

        Example:
            >>> from modus.management.types.context_operations import UpdateDashboardAlert

        Example:
            >>> mgmt.context.dashboard_alerts.update("DASHBOARD_ID", 42, UpdateDashboardAlert.model_validate({}))
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(workflow_id, name="workflow_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardAlertsController_update",
                path_params={"dashboardId": dashboard_id, "automationId": workflow_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardAlertResponse.model_validate(raw)

    def delete(self, dashboard_id: str, workflow_id: Union[int, str]) -> None:
        """
        Delete a dashboard alert.

        **Requires:** ``context:read``, ``workflows:invoke``

        Args:
            dashboard_id: Dashboard ID.
            workflow_id: Workflow ID of the alert.

        Example:
            >>> mgmt.context.dashboard_alerts.delete("DASHBOARD_ID", 42)
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(workflow_id, name="workflow_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "DashboardAlertsController_remove",
                path_params={"dashboardId": dashboard_id, "automationId": workflow_id},
            ),
            self._config.max_retries,
        )


class _AsyncContextDashboardAlertsResourceBase:
    """Generated base for the management ``context.dashboardAlerts`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(self, dashboard_id: str) -> ListDashboardAlertsResponse:
        """
        List dashboard alerts.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard ID.
        """
        validate_id(dashboard_id, name="dashboard_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardAlertsController_list",
                path_params={"dashboardId": dashboard_id},
            ),
            self._config.max_retries,
        )
        return ListDashboardAlertsResponse.model_validate(raw)

    async def list_recipients(
        self,
        dashboard_id: str,
        *,
        q: Optional[str] = None,
    ) -> _List[DashboardAlertRecipientOptionResponse]:
        """
        List eligible dashboard alert recipients.

        **Requires:** ``context:read``

        Args:
            dashboard_id: Dashboard ID.
        """
        validate_id(dashboard_id, name="dashboard_id")
        query: dict = {}
        if q is not None:
            query["q"] = q
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardAlertsController_recipientOptions",
                path_params={"dashboardId": dashboard_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return [DashboardAlertRecipientOptionResponse.model_validate(item) for item in raw]

    async def create(
        self,
        dashboard_id: str,
        input: CreateDashboardAlert,
    ) -> DashboardAlertResponse:
        """
        Create a dashboard alert.

        **Requires:** ``context:read``, ``workflows:invoke``

        Args:
            dashboard_id: Dashboard ID.
            input: Request body; see :class:`CreateDashboardAlert`.
        """
        validate_id(dashboard_id, name="dashboard_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardAlertsController_create",
                path_params={"dashboardId": dashboard_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardAlertResponse.model_validate(raw)

    async def update(
        self,
        dashboard_id: str,
        workflow_id: Union[int, str],
        input: UpdateDashboardAlert,
    ) -> DashboardAlertResponse:
        """
        Update a dashboard alert.

        **Requires:** ``context:read``, ``workflows:invoke``

        Args:
            dashboard_id: Dashboard ID.
            workflow_id: Workflow ID of the alert.
            input: Request body; see :class:`UpdateDashboardAlert`.
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(workflow_id, name="workflow_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardAlertsController_update",
                path_params={"dashboardId": dashboard_id, "automationId": workflow_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DashboardAlertResponse.model_validate(raw)

    async def delete(self, dashboard_id: str, workflow_id: Union[int, str]) -> None:
        """
        Delete a dashboard alert.

        **Requires:** ``context:read``, ``workflows:invoke``

        Args:
            dashboard_id: Dashboard ID.
            workflow_id: Workflow ID of the alert.
        """
        validate_id(dashboard_id, name="dashboard_id")
        validate_id(workflow_id, name="workflow_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DashboardAlertsController_remove",
                path_params={"dashboardId": dashboard_id, "automationId": workflow_id},
            ),
            self._config.max_retries,
        )
