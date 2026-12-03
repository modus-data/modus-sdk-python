# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional

from modus._config import ModusConfig
from modus._generated.models import (
    ConversationRecipientsResponseDto,
    ShareConversationDto,
    SharedConversationsResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.types.conversations import Conversation, ForkConversationRequest, ForkConversationResult


class _ModusConversationsResourceBase:
    """Generated base for the consumption ``modus.conversations`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def get(self, thread_id: str) -> Conversation:
        """
        Get a Modus conversation.

        Returns the full message history for a conversation thread.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Thread id from a conversation list or chat response.
        """
        validate_id(thread_id, name="thread_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ModusConversationsController_get",
                path_params={"threadId": thread_id},
            ),
            self._config.max_retries,
        )
        return Conversation.model_validate(raw)

    def list_shared(
        self,
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> SharedConversationsResponseDto:
        """
        List shared conversations.

        Returns conversations shared with the authenticated user.

        **Requires:** ``scopes:read``

        Args:
            page_token: Token from the previous page.
            page_size: Maximum results per page; defaults to 100.

        Example:
            >>> shared = client.modus.conversations.list_shared()
        """
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConversationSharingController_received",
                query=query,
            ),
            self._config.max_retries,
        )
        return SharedConversationsResponseDto.model_validate(raw)

    def list_recipients(
        self,
        thread_id: str,
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> ConversationRecipientsResponseDto:
        """
        List conversation recipients.

        Returns user IDs with access to a conversation owned by the caller.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Conversation thread ID.
            page_token: Token from the previous page.
            page_size: Maximum results per page; defaults to 100.

        Example:
            >>> readers = client.modus.conversations.list_recipients(thread_id)
        """
        validate_id(thread_id, name="thread_id")
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConversationSharingController_recipients",
                path_params={"threadId": thread_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ConversationRecipientsResponseDto.model_validate(raw)

    def share(self, thread_id: str, user_id: str, request: ShareConversationDto) -> None:
        """
        Share a conversation.

        Grants a member of the organization read access to the conversation and its files.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Conversation thread ID.
            user_id: Organization member user ID.
            request: Request body; see :class:`ShareConversationDto`.

        Returns:
            Conversation access granted.

        Example:
            >>> client.modus.conversations.share(thread_id, user_id, {"title": "Quarterly review"})
        """
        validate_id(thread_id, name="thread_id")
        validate_id(user_id, name="user_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ConversationSharingController_share",
                path_params={"threadId": thread_id, "userId": user_id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    def revoke_share(self, thread_id: str, user_id: str) -> None:
        """
        Revoke conversation access.

        Revokes a member’s access to a shared conversation.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Conversation thread ID.
            user_id: Organization member user ID.

        Returns:
            Conversation access revoked.

        Example:
            >>> client.modus.conversations.revoke_share(thread_id, user_id)
        """
        validate_id(thread_id, name="thread_id")
        validate_id(user_id, name="user_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ConversationSharingController_revoke",
                path_params={"threadId": thread_id, "userId": user_id},
            ),
            self._config.max_retries,
        )

    def fork(self, thread_id: str, request: ForkConversationRequest) -> ForkConversationResult:
        """
        Fork a conversation.

        Creates a private copy of a readable conversation without changing the source. Assistant
        fork points include the reply. User fork points return an unsent draft unless includeReply
        is true, which copies the user message and following reply.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: ID of a conversation the caller can read.
            request: Request body; see :class:`ForkConversationRequest`.

        Example:
            >>> from modus.types.conversations import ForkConversationRequest
            >>> fork = client.modus.conversations.fork(thread_id, ForkConversationRequest(message_id="message-id"))
        """
        validate_id(thread_id, name="thread_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ConversationForkController_fork",
                path_params={"threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ForkConversationResult.model_validate(raw)


class _AsyncModusConversationsResourceBase:
    """Generated base for the consumption ``modus.conversations`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def get(self, thread_id: str) -> Conversation:
        """
        Get a Modus conversation.

        Returns the full message history for a conversation thread.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Thread id from a conversation list or chat response.
        """
        validate_id(thread_id, name="thread_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ModusConversationsController_get",
                path_params={"threadId": thread_id},
            ),
            self._config.max_retries,
        )
        return Conversation.model_validate(raw)

    async def list_shared(
        self,
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> SharedConversationsResponseDto:
        """
        List shared conversations.

        Returns conversations shared with the authenticated user.

        **Requires:** ``scopes:read``

        Args:
            page_token: Token from the previous page.
            page_size: Maximum results per page; defaults to 100.
        """
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConversationSharingController_received",
                query=query,
            ),
            self._config.max_retries,
        )
        return SharedConversationsResponseDto.model_validate(raw)

    async def list_recipients(
        self,
        thread_id: str,
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> ConversationRecipientsResponseDto:
        """
        List conversation recipients.

        Returns user IDs with access to a conversation owned by the caller.

        **Requires:** ``scopes:read``

        Args:
            thread_id: Conversation thread ID.
            page_token: Token from the previous page.
            page_size: Maximum results per page; defaults to 100.
        """
        validate_id(thread_id, name="thread_id")
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConversationSharingController_recipients",
                path_params={"threadId": thread_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ConversationRecipientsResponseDto.model_validate(raw)

    async def share(self, thread_id: str, user_id: str, request: ShareConversationDto) -> None:
        """
        Share a conversation.

        Grants a member of the organization read access to the conversation and its files.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Conversation thread ID.
            user_id: Organization member user ID.
            request: Request body; see :class:`ShareConversationDto`.

        Returns:
            Conversation access granted.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(user_id, name="user_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConversationSharingController_share",
                path_params={"threadId": thread_id, "userId": user_id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    async def revoke_share(self, thread_id: str, user_id: str) -> None:
        """
        Revoke conversation access.

        Revokes a member’s access to a shared conversation.

        **Requires:** ``scopes:write``

        Args:
            thread_id: Conversation thread ID.
            user_id: Organization member user ID.

        Returns:
            Conversation access revoked.
        """
        validate_id(thread_id, name="thread_id")
        validate_id(user_id, name="user_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConversationSharingController_revoke",
                path_params={"threadId": thread_id, "userId": user_id},
            ),
            self._config.max_retries,
        )

    async def fork(
        self,
        thread_id: str,
        request: ForkConversationRequest,
    ) -> ForkConversationResult:
        """
        Fork a conversation.

        Creates a private copy of a readable conversation without changing the source. Assistant
        fork points include the reply. User fork points return an unsent draft unless includeReply
        is true, which copies the user message and following reply.

        **Requires:** ``scopes:invoke``

        Args:
            thread_id: ID of a conversation the caller can read.
            request: Request body; see :class:`ForkConversationRequest`.
        """
        validate_id(thread_id, name="thread_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ConversationForkController_fork",
                path_params={"threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ForkConversationResult.model_validate(raw)
