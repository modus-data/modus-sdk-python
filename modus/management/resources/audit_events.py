"""Audit events resource: who did what and when in your organization."""

from __future__ import annotations

from modus._generated.resources.management.audit_events import (
    _AsyncAuditEventsResourceBase,
    _AuditEventsResourceBase,
)
from modus._openapi_invoke import get_operation, operation_base_url
from modus.management.types import AuditExportRequest


class AuditEventsResource(_AuditEventsResourceBase):
    """Read the audit log. Requires an owner or admin API key."""

    def export_file(self, request: AuditExportRequest) -> str:
        """Download the matching audit events as UTF-8 CSV or JSON text.

        Args:
            request: Export format, time window and optional event filters.

        Examples:
            >>> mgmt.audit_events.export_file(request)
        """
        op = get_operation("AuditEventsController_export")
        return self._http.post_text(
            op["path"], json=request.model_dump(mode="json", by_alias=True, exclude_none=True),
            base_url=operation_base_url(self._http, op),
        )


class AsyncAuditEventsResource(_AsyncAuditEventsResourceBase):
    """Read the audit log (async). Requires an owner or admin API key."""

    async def export_file(self, request: AuditExportRequest) -> str:
        """Download the matching audit events as UTF-8 CSV or JSON text.

        Args:
            request: Export format, time window and optional event filters.

        Examples:
            >>> mgmt.audit_events.export_file(request)
        """
        op = get_operation("AuditEventsController_export")
        return await self._http.post_text(
            op["path"], json=request.model_dump(mode="json", by_alias=True, exclude_none=True),
            base_url=operation_base_url(self._http, op),
        )
