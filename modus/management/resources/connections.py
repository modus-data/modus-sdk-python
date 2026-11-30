"""Manage connections in the organization."""

from typing import Any

from modus._generated.resources.management.connections import (
    _AsyncConnectionsResourceBase,
    _ConnectionsResourceBase,
)
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry


class ConnectionsResource(_ConnectionsResourceBase):
    """Manage connections in the organization."""

    def prepare_approval_delivery(self, connection_id: str, approver_email: str) -> dict[str, Any]:
        """Prepare an approval recipient and return provider-specific delivery details.

        Args:
            connection_id: Connection identifier.
            approver_email: Email of the person who will approve.
        """
        return with_retry(
            lambda: invoke_operation(
                self._http,
                "ConnectionCapabilitiesController_preparePublicApprovalDelivery",
                path_params={"connectionId": connection_id},
                json_body={"approverEmail": approver_email},
            ),
            self._config.max_retries,
        )["result"]


class AsyncConnectionsResource(_AsyncConnectionsResourceBase):
    """Manage connections in the organization asynchronously."""

    async def prepare_approval_delivery(
        self, connection_id: str, approver_email: str
    ) -> dict[str, Any]:
        """Prepare an approval recipient and return provider-specific delivery details."""
        result = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConnectionCapabilitiesController_preparePublicApprovalDelivery",
                path_params={"connectionId": connection_id},
                json_body={"approverEmail": approver_email},
            ),
            self._config.max_retries,
        )
        return result["result"]
