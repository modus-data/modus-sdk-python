# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional

from modus._config import ModusConfig
from modus._generated.models import AuditEventCountResponseDto, AuditFacetsResponseDto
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
        outcome: Optional[_List[str]] = None,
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
            outcome: Only events with any of these outcomes: ``success`` or ``failure``. Repeat the
                parameter for several values.
            order_by: ``occurredAt asc`` or ``occurredAt desc`` (default).

        Returns:
            A page of auditEvents.
        """
        validate_page_size(page_size, max_page_size=200)
        return self._list_page(page_size, page_token, from_, to, resource, outcome, order_by)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        from_: Optional[str],
        to: Optional[str],
        resource: Optional[str],
        outcome: Optional[_List[str]],
        order_by: Optional[AuditEventOrder],
    ) -> Page[AuditEvent]:
        params = aip_list_params(page_size, page_token)
        if from_ is not None:
            params["from"] = from_
        if to is not None:
            params["to"] = to
        if resource is not None:
            params["resource"] = resource
        if outcome is not None:
            params["outcome"] = outcome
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
            lambda cur: self._list_page(page_size, cur, from_, to, resource, outcome, order_by),
        )

    def list_facets(self, *, from_: str, to: str) -> AuditFacetsResponseDto:
        """
        List audit event filter values.

        Returns the distinct actions and actors of the events in a time window (at most 92 days), up
        to 200 of each, to offer as choices for the ``action`` and ``actor_id`` filters. Requires an
        owner or admin, or a token granted ``audit:read``.

        **Requires:** ``audit:read``

        Args:
            from_: Read values from events at or after this time (RFC 3339).
            to: Read values from events before this time (RFC 3339); exclusive.

        Example:
            >>> mgmt.audit_events.list_facets(from='2026-11-30T12:00:00Z', to='2026-11-30T12:00:00Z')
        """
        query: dict = {"from": from_, "to": to}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AuditEventsController_facets",
                query=query,
            ),
            self._config.max_retries,
        )
        return AuditFacetsResponseDto.model_validate(raw)

    def count(
        self,
        *,
        actor_id: Optional[_List[str]] = None,
        action: Optional[_List[str]] = None,
        resource: Optional[str] = None,
        actor_type: Optional[_List[str]] = None,
        credential: Optional[_List[str]] = None,
        client: Optional[_List[str]] = None,
        outcome: Optional[_List[str]] = None,
        from_: str,
        to: str,
    ) -> AuditEventCountResponseDto:
        """
        Count audit events.

        Returns how many events an export of the same time range (at most 92 days) and filters would
        hold, counted no further than ``exportLimit + 1``: a ``count`` above ``export_limit`` means
        more than ``export_limit`` events match and the export would be refused. Requires an owner
        or admin, or a token granted ``audit:read``.

        **Requires:** ``audit:read``

        Args:
            actor_id: Only events by any of these actor ids. Repeat the parameter for several
                values.
            action: Only events with any of these exact actions, e.g. ``scopes.deploy``. Repeat the
                parameter for several values.
            resource: Only events on exactly this resource id.
            actor_type: Only events by an actor of any of these types. Repeat the parameter for
                several values.
            credential: Only events authenticated with any of these credentials. Repeat the
                parameter for several values.
            client: Only events from any of these client kinds; ``none`` matches events that named
                no client. Repeat the parameter for several values.
            outcome: Only events with any of these outcomes: ``success`` or ``failure``. Repeat the
                parameter for several values.
            from_: Count events at or after this time (RFC 3339).
            to: Count events before this time (RFC 3339); exclusive. At most 92 days after ``from``.

        Example:
            >>> mgmt.audit_events.count(from='2026-11-30T12:00:00Z', to='2026-11-30T12:00:00Z')
        """
        query: dict = {"from": from_, "to": to}
        if actor_id is not None:
            query["actorId"] = actor_id
        if action is not None:
            query["action"] = action
        if resource is not None:
            query["resource"] = resource
        if actor_type is not None:
            query["actorType"] = actor_type
        if credential is not None:
            query["credential"] = credential
        if client is not None:
            query["client"] = client
        if outcome is not None:
            query["outcome"] = outcome
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AuditEventsController_count",
                query=query,
            ),
            self._config.max_retries,
        )
        return AuditEventCountResponseDto.model_validate(raw)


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
        outcome: Optional[_List[str]] = None,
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
            outcome: Only events with any of these outcomes: ``success`` or ``failure``. Repeat the
                parameter for several values.
            order_by: ``occurredAt asc`` or ``occurredAt desc`` (default).

        Returns:
            A page of auditEvents.
        """
        validate_page_size(page_size, max_page_size=200)
        return await self._list_page(page_size, page_token, from_, to, resource, outcome, order_by)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        from_: Optional[str],
        to: Optional[str],
        resource: Optional[str],
        outcome: Optional[_List[str]],
        order_by: Optional[AuditEventOrder],
    ) -> AsyncPage[AuditEvent]:
        params = aip_list_params(page_size, page_token)
        if from_ is not None:
            params["from"] = from_
        if to is not None:
            params["to"] = to
        if resource is not None:
            params["resource"] = resource
        if outcome is not None:
            params["outcome"] = outcome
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
            lambda cur: self._list_page(page_size, cur, from_, to, resource, outcome, order_by),
        )

    async def list_facets(self, *, from_: str, to: str) -> AuditFacetsResponseDto:
        """
        List audit event filter values.

        Returns the distinct actions and actors of the events in a time window (at most 92 days), up
        to 200 of each, to offer as choices for the ``action`` and ``actor_id`` filters. Requires an
        owner or admin, or a token granted ``audit:read``.

        **Requires:** ``audit:read``

        Args:
            from_: Read values from events at or after this time (RFC 3339).
            to: Read values from events before this time (RFC 3339); exclusive.
        """
        query: dict = {"from": from_, "to": to}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AuditEventsController_facets",
                query=query,
            ),
            self._config.max_retries,
        )
        return AuditFacetsResponseDto.model_validate(raw)

    async def count(
        self,
        *,
        actor_id: Optional[_List[str]] = None,
        action: Optional[_List[str]] = None,
        resource: Optional[str] = None,
        actor_type: Optional[_List[str]] = None,
        credential: Optional[_List[str]] = None,
        client: Optional[_List[str]] = None,
        outcome: Optional[_List[str]] = None,
        from_: str,
        to: str,
    ) -> AuditEventCountResponseDto:
        """
        Count audit events.

        Returns how many events an export of the same time range (at most 92 days) and filters would
        hold, counted no further than ``exportLimit + 1``: a ``count`` above ``export_limit`` means
        more than ``export_limit`` events match and the export would be refused. Requires an owner
        or admin, or a token granted ``audit:read``.

        **Requires:** ``audit:read``

        Args:
            actor_id: Only events by any of these actor ids. Repeat the parameter for several
                values.
            action: Only events with any of these exact actions, e.g. ``scopes.deploy``. Repeat the
                parameter for several values.
            resource: Only events on exactly this resource id.
            actor_type: Only events by an actor of any of these types. Repeat the parameter for
                several values.
            credential: Only events authenticated with any of these credentials. Repeat the
                parameter for several values.
            client: Only events from any of these client kinds; ``none`` matches events that named
                no client. Repeat the parameter for several values.
            outcome: Only events with any of these outcomes: ``success`` or ``failure``. Repeat the
                parameter for several values.
            from_: Count events at or after this time (RFC 3339).
            to: Count events before this time (RFC 3339); exclusive. At most 92 days after ``from``.
        """
        query: dict = {"from": from_, "to": to}
        if actor_id is not None:
            query["actorId"] = actor_id
        if action is not None:
            query["action"] = action
        if resource is not None:
            query["resource"] = resource
        if actor_type is not None:
            query["actorType"] = actor_type
        if credential is not None:
            query["credential"] = credential
        if client is not None:
            query["client"] = client
        if outcome is not None:
            query["outcome"] = outcome
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AuditEventsController_count",
                query=query,
            ),
            self._config.max_retries,
        )
        return AuditEventCountResponseDto.model_validate(raw)
