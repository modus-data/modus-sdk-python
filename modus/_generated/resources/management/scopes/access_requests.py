# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.management.types.scope_access_requests import (
    CreateScopeAccessRequest,
    ResolveScopeAccessRequest,
    ScopeAccessRequest,
    ScopeAccessRequestState,
)
from modus.types.pagination import AsyncPage, Page


class _ScopesAccessRequestsResourceBase:
    """Generated base for the management ``scopes.accessRequests`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig, scope_id: Union[int, str]) -> None:
        self._http = http
        self._config = config
        self._scope_id = scope_id

    def get(self) -> ScopeAccessRequestState:
        """
        Get your scope access request.

        Returns your access and latest request without exposing scope contents. Available to
        organization members even without scope access. Missing scopes return 404.

        **Requires:** ``scopes:read``

        Example:
            >>> result = mgmt.scopes.access_requests(42).get()
            >>> print(result)
        """
        validate_id(self._scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeAccessRequestsController_status",
                path_params={"id": self._scope_id},
            ),
            self._config.max_retries,
        )
        return ScopeAccessRequestState.model_validate(raw)

    def create(self, request: CreateScopeAccessRequest) -> ScopeAccessRequest:
        """
        Request scope access.

        Request Use or Manage access and notify the owner. Repeating a pending request retries its
        notification. After dismissal or withdrawal, wait 24 hours from the previous request. After
        approval, request again immediately if the requested access is not effective. Requires a
        person with a verified email.

        **Requires:** ``scopes:read``

        Args:
            request: Request body; see :class:`CreateScopeAccessRequest`.

        Example:
            >>> result = mgmt.scopes.access_requests(42).create(CreateScopeAccessRequest(permission="use", message="For the support review" ))
            >>> print(result)
        """
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeAccessRequestsController_create",
                path_params={"id": self._scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeAccessRequest.model_validate(raw)

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        request_id: Optional[str] = None,
    ) -> Page[ScopeAccessRequest]:
        """
        List scope access requests.

        Lists requests newest first for the current scope owner only. Returns a page; pass
        nextPageToken as pageToken to fetch the next page.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: The nextPageToken returned by the preceding page.
            request_id: Show one request, for example when opening its notification link.

        Returns:
            A page of requests.

        Example:
            >>> result = mgmt.scopes.access_requests(42).list()
            >>> print(result)
        """
        validate_page_size(page_size)
        return self._list_page(page_size, page_token, request_id)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        request_id: Optional[str],
    ) -> Page[ScopeAccessRequest]:
        validate_id(self._scope_id, name="scope_id")
        params = aip_list_params(page_size, page_token)
        if request_id is not None:
            params["requestId"] = request_id
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeAccessRequestsController_list",
                path_params={"id": self._scope_id},
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "requests",
            ScopeAccessRequest.model_validate,
            lambda cur: self._list_page(page_size, cur, request_id),
        )

    def resolve(self, request_id: str, request: ResolveScopeAccessRequest) -> ScopeAccessRequest:
        """
        Resolve a scope access request.

        Owners with scopes:write can immediately grant individual Use or Manage access on any scope,
        or dismiss a request; requesters can withdraw their own request. The owner chooses the
        access level; existing group access and higher individual access are preserved. Repeat the
        same resolution to retry its email safely.

        **Requires:** ``scopes:read``

        Args:
            request_id: Access request id.
            request: Request body; see :class:`ResolveScopeAccessRequest`.

        Example:
            >>> result = mgmt.scopes.access_requests(42).resolve("00000000-0000-4000-a000-000000000001", ResolveScopeAccessRequest(status="granted", permission="use"))
            >>> print(result)
        """
        validate_id(request_id, name="request_id")
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeAccessRequestsController_resolve",
                path_params={"id": self._scope_id, "requestId": request_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeAccessRequest.model_validate(raw)


class _AsyncScopesAccessRequestsResourceBase:
    """Generated base for the management ``scopes.accessRequests`` resource."""

    def __init__(
        self,
        http: AsyncHttpClient,
        config: ModusConfig,
        scope_id: Union[int, str],
    ) -> None:
        self._http = http
        self._config = config
        self._scope_id = scope_id

    async def get(self) -> ScopeAccessRequestState:
        """
        Get your scope access request.

        Returns your access and latest request without exposing scope contents. Available to
        organization members even without scope access. Missing scopes return 404.

        **Requires:** ``scopes:read``
        """
        validate_id(self._scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeAccessRequestsController_status",
                path_params={"id": self._scope_id},
            ),
            self._config.max_retries,
        )
        return ScopeAccessRequestState.model_validate(raw)

    async def create(self, request: CreateScopeAccessRequest) -> ScopeAccessRequest:
        """
        Request scope access.

        Request Use or Manage access and notify the owner. Repeating a pending request retries its
        notification. After dismissal or withdrawal, wait 24 hours from the previous request. After
        approval, request again immediately if the requested access is not effective. Requires a
        person with a verified email.

        **Requires:** ``scopes:read``

        Args:
            request: Request body; see :class:`CreateScopeAccessRequest`.
        """
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeAccessRequestsController_create",
                path_params={"id": self._scope_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeAccessRequest.model_validate(raw)

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        request_id: Optional[str] = None,
    ) -> AsyncPage[ScopeAccessRequest]:
        """
        List scope access requests.

        Lists requests newest first for the current scope owner only. Returns a page; pass
        nextPageToken as pageToken to fetch the next page.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: The nextPageToken returned by the preceding page.
            request_id: Show one request, for example when opening its notification link.

        Returns:
            A page of requests.
        """
        validate_page_size(page_size)
        return await self._list_page(page_size, page_token, request_id)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        request_id: Optional[str],
    ) -> AsyncPage[ScopeAccessRequest]:
        validate_id(self._scope_id, name="scope_id")
        params = aip_list_params(page_size, page_token)
        if request_id is not None:
            params["requestId"] = request_id
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeAccessRequestsController_list",
                path_params={"id": self._scope_id},
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "requests",
            ScopeAccessRequest.model_validate,
            lambda cur: self._list_page(page_size, cur, request_id),
        )

    async def resolve(
        self,
        request_id: str,
        request: ResolveScopeAccessRequest,
    ) -> ScopeAccessRequest:
        """
        Resolve a scope access request.

        Owners with scopes:write can immediately grant individual Use or Manage access on any scope,
        or dismiss a request; requesters can withdraw their own request. The owner chooses the
        access level; existing group access and higher individual access are preserved. Repeat the
        same resolution to retry its email safely.

        **Requires:** ``scopes:read``

        Args:
            request_id: Access request id.
            request: Request body; see :class:`ResolveScopeAccessRequest`.
        """
        validate_id(request_id, name="request_id")
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeAccessRequestsController_resolve",
                path_params={"id": self._scope_id, "requestId": request_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeAccessRequest.model_validate(raw)
