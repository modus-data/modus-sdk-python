# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union

from modus._config import ModusConfig
from modus._generated.models import (
    RouteScopeResponseDto,
    ThreadUploadContentUrlDto,
    ThreadUploadResultDto,
    ThreadUploadUrlResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.types import ScopeRouteRequest, ThreadUploadFileName, ThreadUploadRequest
from modus.types.conversations import Conversation
from modus.types.pagination import AsyncPage, Page
from modus.types.scopes import Skill
from modus.types.views import VariationView


class _ScopesResourceBase:
    """Generated base for the consumption ``scopes`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search: Optional[str] = None,
        view: Optional[VariationView] = None,
        manager_id: Optional[int] = None,
    ) -> Page[Skill]:
        """
        List scopes.

        Returns a paginated page of scopes the caller can at least ``use``. Scopes the caller cannot
        see are filtered out. Pagination uses an opaque token returned in ``next_page_token``.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            search: Case-insensitive substring filter on scope name.
            view: Variation view. ``active`` reads the deployed version, or the latest draft when
                nothing is published. ``draft`` reads the latest builder snapshot. ``published``
                reads only the published version, and only scopes you can use.
            manager_id: Return only scopes supervised by this manager scope id.

        Returns:
            A page of scopes.

        Example:
            >>> for scope in client.scopes.list().auto_paging_iter():
            ...     print(scope.id, scope.name, scope.status)
        """
        validate_page_size(page_size)
        return self._list_page(page_size, page_token, search, view, manager_id)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search: Optional[str],
        view: Optional[VariationView],
        manager_id: Optional[int],
    ) -> Page[Skill]:
        params = aip_list_params(page_size, page_token)
        if search is not None:
            params["search"] = search
        if view is not None:
            params["view"] = view
        if manager_id is not None:
            params["managerId"] = manager_id
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "scopes",
            Skill.model_validate,
            lambda cur: self._list_page(page_size, cur, search, view, manager_id),
        )

    def get(self, scope_id: Union[int, str], *, view: Optional[VariationView] = None) -> Skill:
        """
        Get a scope.

        Returns a scope. ``view=active`` (default) is the deployed version, or the latest draft when
        nothing is published. ``view=draft`` is the latest edits. ``view=published`` is only the
        published version, and only if you can use the scope. Returns 404 if you cannot access it.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            view: Which version to read. Defaults to ``active``. ``published`` is only the published
                version, and only if you can use the scope.

        Example:
            >>> first = client.scopes.list().items[0]
            >>> scope = client.scopes.get(first.id)
            >>> print(scope.name, scope.status)
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopesController_get",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    def route(self, request: ScopeRouteRequest) -> RouteScopeResponseDto:
        """
        Pick the scope for a chat message.

        Picks which of the published scopes the caller may use fits a chat message, or the scopes to
        offer the caller when it cannot pick one.

        **Requires:** ``scopes:read``

        Args:
            request: Request body; see :class:`ScopeRouteRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeRoutingController_route",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RouteScopeResponseDto.model_validate(raw)

    def create_upload_url(
        self,
        thread_id: Union[int, str],
        request: ThreadUploadRequest,
    ) -> ThreadUploadUrlResponseDto:
        """
        Create a conversation upload URL.

        Creates a short-lived URL for uploading a file to a conversation.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: Conversation thread identifier.
            request: Request body; see :class:`ThreadUploadRequest`.
        """
        validate_id(thread_id, name="thread_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ThreadUploadsController_uploadUrl",
                path_params={"threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ThreadUploadUrlResponseDto.model_validate(raw)

    def finalize_upload(
        self,
        thread_id: Union[int, str],
        upload_id: Union[int, str],
        request: ThreadUploadFileName,
    ) -> ThreadUploadResultDto:
        """
        Finalize a conversation upload.

        Finalizes an uploaded file so it can be used in a conversation.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: Conversation thread identifier.
            upload_id: Upload identifier.
            request: Request body; see :class:`ThreadUploadFileName`.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(upload_id, name="upload_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ThreadUploadsController_finalize",
                path_params={"threadId": thread_id, "uploadId": upload_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ThreadUploadResultDto.model_validate(raw)

    def get_upload_content_url(
        self,
        thread_id: Union[int, str],
        upload_id: Union[int, str],
        request: ThreadUploadFileName,
    ) -> ThreadUploadContentUrlDto:
        """
        Get conversation upload content URL.

        Returns a short-lived URL for the parsed content of an uploaded file.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: Conversation thread identifier.
            upload_id: Upload identifier.
            request: Request body; see :class:`ThreadUploadFileName`.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(upload_id, name="upload_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ThreadUploadsController_content",
                path_params={"threadId": thread_id, "uploadId": upload_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ThreadUploadContentUrlDto.model_validate(raw)

    def get_assistant_history(
        self,
        thread_id: Union[int, str],
        *,
        before_message_index: Optional[int] = None,
    ) -> Conversation:
        """
        Get assistant conversation history.

        Returns the caller’s assistant conversation, with an optional earlier message window.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Assistant conversation thread id.
            before_message_index: Read messages before this index.
        """
        validate_id(thread_id, name="thread_id")
        query: dict = {}
        if before_message_index is not None:
            query["beforeMessageIndex"] = before_message_index
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AssistantsController_history",
                path_params={"threadId": thread_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return Conversation.model_validate(raw)


class _AsyncScopesResourceBase:
    """Generated base for the consumption ``scopes`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search: Optional[str] = None,
        view: Optional[VariationView] = None,
        manager_id: Optional[int] = None,
    ) -> AsyncPage[Skill]:
        """
        List scopes.

        Returns a paginated page of scopes the caller can at least ``use``. Scopes the caller cannot
        see are filtered out. Pagination uses an opaque token returned in ``next_page_token``.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            search: Case-insensitive substring filter on scope name.
            view: Variation view. ``active`` reads the deployed version, or the latest draft when
                nothing is published. ``draft`` reads the latest builder snapshot. ``published``
                reads only the published version, and only scopes you can use.
            manager_id: Return only scopes supervised by this manager scope id.

        Returns:
            A page of scopes.
        """
        validate_page_size(page_size)
        return await self._list_page(page_size, page_token, search, view, manager_id)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search: Optional[str],
        view: Optional[VariationView],
        manager_id: Optional[int],
    ) -> AsyncPage[Skill]:
        params = aip_list_params(page_size, page_token)
        if search is not None:
            params["search"] = search
        if view is not None:
            params["view"] = view
        if manager_id is not None:
            params["managerId"] = manager_id
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "scopes",
            Skill.model_validate,
            lambda cur: self._list_page(page_size, cur, search, view, manager_id),
        )

    async def get(
        self,
        scope_id: Union[int, str],
        *,
        view: Optional[VariationView] = None,
    ) -> Skill:
        """
        Get a scope.

        Returns a scope. ``view=active`` (default) is the deployed version, or the latest draft when
        nothing is published. ``view=draft`` is the latest edits. ``view=published`` is only the
        published version, and only if you can use the scope. Returns 404 if you cannot access it.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
            view: Which version to read. Defaults to ``active``. ``published`` is only the published
                version, and only if you can use the scope.
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopesController_get",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return Skill.model_validate(raw)

    async def route(self, request: ScopeRouteRequest) -> RouteScopeResponseDto:
        """
        Pick the scope for a chat message.

        Picks which of the published scopes the caller may use fits a chat message, or the scopes to
        offer the caller when it cannot pick one.

        **Requires:** ``scopes:read``

        Args:
            request: Request body; see :class:`ScopeRouteRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeRoutingController_route",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RouteScopeResponseDto.model_validate(raw)

    async def create_upload_url(
        self,
        thread_id: Union[int, str],
        request: ThreadUploadRequest,
    ) -> ThreadUploadUrlResponseDto:
        """
        Create a conversation upload URL.

        Creates a short-lived URL for uploading a file to a conversation.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: Conversation thread identifier.
            request: Request body; see :class:`ThreadUploadRequest`.
        """
        validate_id(thread_id, name="thread_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ThreadUploadsController_uploadUrl",
                path_params={"threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ThreadUploadUrlResponseDto.model_validate(raw)

    async def finalize_upload(
        self,
        thread_id: Union[int, str],
        upload_id: Union[int, str],
        request: ThreadUploadFileName,
    ) -> ThreadUploadResultDto:
        """
        Finalize a conversation upload.

        Finalizes an uploaded file so it can be used in a conversation.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: Conversation thread identifier.
            upload_id: Upload identifier.
            request: Request body; see :class:`ThreadUploadFileName`.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(upload_id, name="upload_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ThreadUploadsController_finalize",
                path_params={"threadId": thread_id, "uploadId": upload_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ThreadUploadResultDto.model_validate(raw)

    async def get_upload_content_url(
        self,
        thread_id: Union[int, str],
        upload_id: Union[int, str],
        request: ThreadUploadFileName,
    ) -> ThreadUploadContentUrlDto:
        """
        Get conversation upload content URL.

        Returns a short-lived URL for the parsed content of an uploaded file.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: Conversation thread identifier.
            upload_id: Upload identifier.
            request: Request body; see :class:`ThreadUploadFileName`.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(upload_id, name="upload_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ThreadUploadsController_content",
                path_params={"threadId": thread_id, "uploadId": upload_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ThreadUploadContentUrlDto.model_validate(raw)

    async def get_assistant_history(
        self,
        thread_id: Union[int, str],
        *,
        before_message_index: Optional[int] = None,
    ) -> Conversation:
        """
        Get assistant conversation history.

        Returns the caller’s assistant conversation, with an optional earlier message window.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Assistant conversation thread id.
            before_message_index: Read messages before this index.
        """
        validate_id(thread_id, name="thread_id")
        query: dict = {}
        if before_message_index is not None:
            query["beforeMessageIndex"] = before_message_index
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AssistantsController_history",
                path_params={"threadId": thread_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return Conversation.model_validate(raw)
