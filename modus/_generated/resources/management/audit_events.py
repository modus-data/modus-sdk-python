# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_page_size
from modus.management.types.audit_events import AuditEvent, AuditEventOrder
from modus.types.pagination import AsyncPage, Page


class _AuditEventsResourceBase:
    """Generated base for the management ``auditEvents`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page_size: int = 50,
        page_token: Optional[str] = None,
        from_: Optional[str] = None,
        to: Optional[str] = None,
        resource: Optional[str] = None,
        order_by: Optional[AuditEventOrder] = None,
    ) -> Page[AuditEvent]:
        """
        List audit events.

        Returns who did what and when in your organization, newest first by default. Events are kept
        for 92 days. Filter by time range, actor, action or resource; every filter matches exactly.
        Order with ``orderBy=occurredAt asc`` or ``occurredAt desc``. Requires an owner or admin, or
        a token granted ``audit:read``.

        **Requires:** ``audit:read``

        Args:
            page_size: Items per page. Defaults to 50.
            page_token: Opaque token from a previous response's ``next_page_token``.
            from_: Only events at or after this time (RFC 3339).
            to: Only events before this time (RFC 3339); exclusive.
            resource: Only events on exactly this resource id.
            order_by: ``occurredAt asc`` or ``occurredAt desc`` (default).

        Returns:
            A page of auditEvents.
        """
        validate_page_size(page_size, max_page_size=200)
        return self._list_page(page_size, page_token, from_, to, resource, order_by)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        from_: Optional[str],
        to: Optional[str],
        resource: Optional[str],
        order_by: Optional[AuditEventOrder],
    ) -> Page[AuditEvent]:
        params = aip_list_params(page_size, page_token)
        if from_ is not None:
            params["from"] = from_
        if to is not None:
            params["to"] = to
        if resource is not None:
            params["resource"] = resource
        if order_by is not None:
            params["orderBy"] = order_by
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "AuditEventsController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "auditEvents",
            AuditEvent.model_validate,
            lambda cur: self._list_page(page_size, cur, from_, to, resource, order_by),
        )


class _AsyncAuditEventsResourceBase:
    """Generated base for the management ``auditEvents`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page_size: int = 50,
        page_token: Optional[str] = None,
        from_: Optional[str] = None,
        to: Optional[str] = None,
        resource: Optional[str] = None,
        order_by: Optional[AuditEventOrder] = None,
    ) -> AsyncPage[AuditEvent]:
        """
        List audit events.

        Returns who did what and when in your organization, newest first by default. Events are kept
        for 92 days. Filter by time range, actor, action or resource; every filter matches exactly.
        Order with ``orderBy=occurredAt asc`` or ``occurredAt desc``. Requires an owner or admin, or
        a token granted ``audit:read``.

        **Requires:** ``audit:read``

        Args:
            page_size: Items per page. Defaults to 50.
            page_token: Opaque token from a previous response's ``next_page_token``.
            from_: Only events at or after this time (RFC 3339).
            to: Only events before this time (RFC 3339); exclusive.
            resource: Only events on exactly this resource id.
            order_by: ``occurredAt asc`` or ``occurredAt desc`` (default).

        Returns:
            A page of auditEvents.
        """
        validate_page_size(page_size, max_page_size=200)
        return await self._list_page(page_size, page_token, from_, to, resource, order_by)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        from_: Optional[str],
        to: Optional[str],
        resource: Optional[str],
        order_by: Optional[AuditEventOrder],
    ) -> AsyncPage[AuditEvent]:
        params = aip_list_params(page_size, page_token)
        if from_ is not None:
            params["from"] = from_
        if to is not None:
            params["to"] = to
        if resource is not None:
            params["resource"] = resource
        if order_by is not None:
            params["orderBy"] = order_by
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AuditEventsController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "auditEvents",
            AuditEvent.model_validate,
            lambda cur: self._list_page(page_size, cur, from_, to, resource, order_by),
        )
