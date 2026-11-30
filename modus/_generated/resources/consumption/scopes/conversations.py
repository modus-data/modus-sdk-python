# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Protocol, Union

from modus._config import ModusConfig
from modus._generated.models import (
    ConversationFileDownloadDto,
    ConversationFilesResponseDto,
    RenameConversationResponseDto,
    SearchConversationsResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._query import update_mask_query
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.types import ConversationRenameRequest
from modus.types.conversations import ConversationListItem
from modus.types.pagination import AsyncPage, Page


class _Operations(Protocol):
    @property
    def list(self) -> str: ...


class _ScopesConversationsResourceBase:
    """Generated base for the consumption ``scopes.conversations`` resource."""

    def __init__(
        self,
        http: HttpClient,
        config: ModusConfig,
        scope_id: Union[int, str],
        ops: _Operations,
    ) -> None:
        self._http = http
        self._config = config
        self._scope_id = scope_id
        self._ops = ops

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        source: Optional[str] = None,
        source_ref: Optional[str] = None,
    ) -> Page[ConversationListItem]:
        """
        List scope conversations.

        Returns a page of conversation summaries (most recently updated first) for a scope. Use
        ``id=0`` for your cross-scope recent history. A conversation you took no part in shows only
        who took part and when. Pass ``next_page_token`` as ``page_token`` for the next page.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            source: Return only conversations started from this UI surface. Matches only
                conversations you took part in.
            source_ref: Narrow ``source`` to one instance of that surface — for
                ``dashboard_copilot`` or ``dashboard_assistant``, a dashboard id (both scope
                conversation history per dashboard). Requires ``source``; sent alone it is a 422.

        Returns:
            A page of conversations.

        Example:
            >>> for row in client.scopes.conversations(scope_id).list(page_size=10):
            ...     print(row.thread_id, row.first_message, row.message_count)
        """
        validate_page_size(page_size)
        return self._list_page(page_size, page_token, source, source_ref)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        source: Optional[str],
        source_ref: Optional[str],
    ) -> Page[ConversationListItem]:
        validate_id(self._scope_id, name="scope_id")
        params = aip_list_params(page_size, page_token)
        if source is not None:
            params["source"] = source
        if source_ref is not None:
            params["sourceRef"] = source_ref
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.list,
                path_params={"id": self._scope_id},
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "conversations",
            ConversationListItem.model_validate,
            lambda cur: self._list_page(page_size, cur, source, source_ref),
        )

    def search(
        self,
        *,
        q: str,
        limit_per_level: Optional[float] = None,
    ) -> SearchConversationsResponseDto:
        """
        Search conversations.

        Search titles and recent messages, returning up to 10 matches per category. Use scope ID 0
        to search your conversation history across scopes.

        **Requires:** ``scopes:read``

        Args:
            q: Free-text query. Title matches search user-managed titles; content matches scan
                recent message bodies.
            limit_per_level: Maximum matches returned per search level (title and content). Must be
                between 1 and 10.
        """
        validate_id(self._scope_id, name="scope_id")
        query: dict = {"q": q}
        if limit_per_level is not None:
            query["limitPerLevel"] = limit_per_level
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeConversationsController_search",
                path_params={"id": self._scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return SearchConversationsResponseDto.model_validate(raw)

    def delete(self, thread_id: Union[int, str]) -> None:
        """
        Delete a conversation thread.

        Permanently deletes the conversation and its history. Participants and scope managers may
        delete it. Repeated deletion succeeds. Use scope ID 0 for cross-scope history.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Opaque thread id to delete.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(self._scope_id, name="scope_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeConversationsController_delete",
                path_params={"id": self._scope_id, "threadId": thread_id},
            ),
            self._config.max_retries,
        )

    def rename(
        self,
        thread_id: Union[int, str],
        request: ConversationRenameRequest,
        *,
        update_mask: Optional[str] = None,
    ) -> RenameConversationResponseDto:
        """
        Rename a conversation thread.

        Participants can update the conversation title. Use scope ID 0 for cross-scope history. An
        update mask excluding title leaves it unchanged.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Opaque thread id to rename.
            request: Request body; see :class:`ConversationRenameRequest`.
            update_mask: Comma-separated list of fields to update. Omit to update all provided
                fields.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        update_mask_params = update_mask_query(update_mask)
        if update_mask_params is not None:
            query.update(update_mask_params)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeConversationsController_rename",
                path_params={"id": self._scope_id, "threadId": thread_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RenameConversationResponseDto.model_validate(raw)

    def files(self, thread_id: Union[int, str]) -> ConversationFilesResponseDto:
        """
        List files attached to a conversation thread.

        Returns file metadata. Download a file with its path. Participants and explicit recipients
        can list a conversation’s files.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Opaque thread id whose files to enumerate.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(self._scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeConversationsController_files",
                path_params={"id": self._scope_id, "threadId": thread_id},
            ),
            self._config.max_retries,
        )
        return ConversationFilesResponseDto.model_validate(raw)

    def file(
        self,
        thread_id: Union[int, str],
        file_path: Union[int, str],
    ) -> ConversationFileDownloadDto:
        """
        Download a conversation file.

        Returns a file as base64. Encode slashes in filePath as %2F. Participants, explicit
        recipients and system callers may download; scope ID 0 selects cross-scope history.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Opaque thread/checkpoint id that contains the file.
            file_path: URL-encoded path to the file in the deepagents virtual filesystem (e.g.
                ``%2Foutput%2Freport.csv``).
        """
        validate_id(thread_id, name="thread_id")
        validate_id(file_path, name="file_path")
        validate_id(self._scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeConversationsController_file",
                path_params={"id": self._scope_id, "threadId": thread_id, "filePath": file_path},
            ),
            self._config.max_retries,
        )
        return ConversationFileDownloadDto.model_validate(raw)


class _AsyncScopesConversationsResourceBase:
    """Generated base for the consumption ``scopes.conversations`` resource."""

    def __init__(
        self,
        http: AsyncHttpClient,
        config: ModusConfig,
        scope_id: Union[int, str],
        ops: _Operations,
    ) -> None:
        self._http = http
        self._config = config
        self._scope_id = scope_id
        self._ops = ops

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        source: Optional[str] = None,
        source_ref: Optional[str] = None,
    ) -> AsyncPage[ConversationListItem]:
        """
        List scope conversations.

        Returns a page of conversation summaries (most recently updated first) for a scope. Use
        ``id=0`` for your cross-scope recent history. A conversation you took no part in shows only
        who took part and when. Pass ``next_page_token`` as ``page_token`` for the next page.

        **Requires:** ``scopes:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            source: Return only conversations started from this UI surface. Matches only
                conversations you took part in.
            source_ref: Narrow ``source`` to one instance of that surface — for
                ``dashboard_copilot`` or ``dashboard_assistant``, a dashboard id (both scope
                conversation history per dashboard). Requires ``source``; sent alone it is a 422.

        Returns:
            A page of conversations.
        """
        validate_page_size(page_size)
        return await self._list_page(page_size, page_token, source, source_ref)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        source: Optional[str],
        source_ref: Optional[str],
    ) -> AsyncPage[ConversationListItem]:
        validate_id(self._scope_id, name="scope_id")
        params = aip_list_params(page_size, page_token)
        if source is not None:
            params["source"] = source
        if source_ref is not None:
            params["sourceRef"] = source_ref
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.list,
                path_params={"id": self._scope_id},
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "conversations",
            ConversationListItem.model_validate,
            lambda cur: self._list_page(page_size, cur, source, source_ref),
        )

    async def search(
        self,
        *,
        q: str,
        limit_per_level: Optional[float] = None,
    ) -> SearchConversationsResponseDto:
        """
        Search conversations.

        Search titles and recent messages, returning up to 10 matches per category. Use scope ID 0
        to search your conversation history across scopes.

        **Requires:** ``scopes:read``

        Args:
            q: Free-text query. Title matches search user-managed titles; content matches scan
                recent message bodies.
            limit_per_level: Maximum matches returned per search level (title and content). Must be
                between 1 and 10.
        """
        validate_id(self._scope_id, name="scope_id")
        query: dict = {"q": q}
        if limit_per_level is not None:
            query["limitPerLevel"] = limit_per_level
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeConversationsController_search",
                path_params={"id": self._scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return SearchConversationsResponseDto.model_validate(raw)

    async def delete(self, thread_id: Union[int, str]) -> None:
        """
        Delete a conversation thread.

        Permanently deletes the conversation and its history. Participants and scope managers may
        delete it. Repeated deletion succeeds. Use scope ID 0 for cross-scope history.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Opaque thread id to delete.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(self._scope_id, name="scope_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeConversationsController_delete",
                path_params={"id": self._scope_id, "threadId": thread_id},
            ),
            self._config.max_retries,
        )

    async def rename(
        self,
        thread_id: Union[int, str],
        request: ConversationRenameRequest,
        *,
        update_mask: Optional[str] = None,
    ) -> RenameConversationResponseDto:
        """
        Rename a conversation thread.

        Participants can update the conversation title. Use scope ID 0 for cross-scope history. An
        update mask excluding title leaves it unchanged.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Opaque thread id to rename.
            request: Request body; see :class:`ConversationRenameRequest`.
            update_mask: Comma-separated list of fields to update. Omit to update all provided
                fields.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(self._scope_id, name="scope_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        update_mask_params = update_mask_query(update_mask)
        if update_mask_params is not None:
            query.update(update_mask_params)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeConversationsController_rename",
                path_params={"id": self._scope_id, "threadId": thread_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return RenameConversationResponseDto.model_validate(raw)

    async def files(self, thread_id: Union[int, str]) -> ConversationFilesResponseDto:
        """
        List files attached to a conversation thread.

        Returns file metadata. Download a file with its path. Participants and explicit recipients
        can list a conversation’s files.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Opaque thread id whose files to enumerate.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(self._scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeConversationsController_files",
                path_params={"id": self._scope_id, "threadId": thread_id},
            ),
            self._config.max_retries,
        )
        return ConversationFilesResponseDto.model_validate(raw)

    async def file(
        self,
        thread_id: Union[int, str],
        file_path: Union[int, str],
    ) -> ConversationFileDownloadDto:
        """
        Download a conversation file.

        Returns a file as base64. Encode slashes in filePath as %2F. Participants, explicit
        recipients and system callers may download; scope ID 0 selects cross-scope history.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Opaque thread/checkpoint id that contains the file.
            file_path: URL-encoded path to the file in the deepagents virtual filesystem (e.g.
                ``%2Foutput%2Freport.csv``).
        """
        validate_id(thread_id, name="thread_id")
        validate_id(file_path, name="file_path")
        validate_id(self._scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeConversationsController_file",
                path_params={"id": self._scope_id, "threadId": thread_id, "filePath": file_path},
            ),
            self._config.max_retries,
        )
        return ConversationFileDownloadDto.model_validate(raw)
