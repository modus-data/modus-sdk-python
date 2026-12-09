# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types.context_operations import (
    ArtifactCommentCountsResponse,
    ArtifactCommentThreadIdResponse,
    ArtifactCommentThreadResponse,
    Message,
    NewThread,
    UpdateThread,
)


class _ContextArtifactCommentsResourceBase:
    """Generated base for the management ``context.artifactComments`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(self, kind: str, id: str) -> _List[ArtifactCommentThreadResponse]:
        """
        List artifact comment threads.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.

        Example:
            >>> mgmt.context.artifact_comments.list("dashboard", "ID")
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactCommentsController_list",
                path_params={"kind": kind, "id": id},
            ),
            self._config.max_retries,
        )
        return [ArtifactCommentThreadResponse.model_validate(item) for item in raw]

    def get_counts(self, kind: str, id: str) -> ArtifactCommentCountsResponse:
        """
        Get artifact comment counts.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.

        Example:
            >>> mgmt.context.artifact_comments.get_counts("dashboard", "ID")
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactCommentsController_counts",
                path_params={"kind": kind, "id": id},
            ),
            self._config.max_retries,
        )
        return ArtifactCommentCountsResponse.model_validate(raw)

    def create(self, kind: str, id: str, input: NewThread) -> ArtifactCommentThreadIdResponse:
        """
        Add an artifact comment.

        Artifact viewers can comment without permission to edit artifact content.

        **Requires:** one of ``context:read``, ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`NewThread`.

        Example:
            >>> from modus.management.types.context_operations import NewThread

        Example:
            >>> mgmt.context.artifact_comments.create("dashboard", "ID", NewThread.model_validate({"requestId": "65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba", "body": "Please review this report.", "mentions": []}))
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactCommentsController_create",
                path_params={"kind": kind, "id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactCommentThreadIdResponse.model_validate(raw)

    def reply(
        self,
        kind: str,
        id: str,
        thread_id: str,
        input: Message,
    ) -> ArtifactCommentThreadIdResponse:
        """
        Reply to an artifact comment thread.

        Artifact viewers can reply without permission to edit artifact content.

        **Requires:** one of ``context:read``, ``context:write``

        Args:
            id: Artifact ID.
            thread_id: Comment thread ID.
            input: Request body; see :class:`Message`.

        Example:
            >>> from modus.management.types.context_operations import Message

        Example:
            >>> mgmt.context.artifact_comments.reply("dashboard", "ID", "THREAD_ID", Message.model_validate({"requestId": "65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba", "body": "Please review this report.", "mentions": []}))
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        validate_id(thread_id, name="thread_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactCommentsController_reply",
                path_params={"kind": kind, "id": id, "threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactCommentThreadIdResponse.model_validate(raw)

    def update(self, kind: str, id: str, thread_id: str, input: UpdateThread) -> None:
        """
        Update an artifact comment thread.

        Viewers can assign or resolve threads and edit their own messages. Message edits require the
        exact current text, preserve the location, clear mention tags, and return 409 if the text
        changed. Send message edits separately from assignment or resolution.

        **Requires:** one of ``context:read``, ``context:write``

        Args:
            id: Artifact ID.
            thread_id: Comment thread ID.
            input: Request body; see :class:`UpdateThread`.

        Example:
            >>> from modus.management.types.context_operations import UpdateThread

        Example:
            >>> mgmt.context.artifact_comments.update("dashboard", "ID", "THREAD_ID", UpdateThread.model_validate({"message": {"id": "MESSAGE_ID", "expectedBody": "Original note", "body": "Revised note"}}))
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        validate_id(thread_id, name="thread_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactCommentsController_update",
                path_params={"kind": kind, "id": id, "threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )


class _AsyncContextArtifactCommentsResourceBase:
    """Generated base for the management ``context.artifactComments`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(self, kind: str, id: str) -> _List[ArtifactCommentThreadResponse]:
        """
        List artifact comment threads.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactCommentsController_list",
                path_params={"kind": kind, "id": id},
            ),
            self._config.max_retries,
        )
        return [ArtifactCommentThreadResponse.model_validate(item) for item in raw]

    async def get_counts(self, kind: str, id: str) -> ArtifactCommentCountsResponse:
        """
        Get artifact comment counts.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactCommentsController_counts",
                path_params={"kind": kind, "id": id},
            ),
            self._config.max_retries,
        )
        return ArtifactCommentCountsResponse.model_validate(raw)

    async def create(self, kind: str, id: str, input: NewThread) -> ArtifactCommentThreadIdResponse:
        """
        Add an artifact comment.

        Artifact viewers can comment without permission to edit artifact content.

        **Requires:** one of ``context:read``, ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`NewThread`.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactCommentsController_create",
                path_params={"kind": kind, "id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactCommentThreadIdResponse.model_validate(raw)

    async def reply(
        self,
        kind: str,
        id: str,
        thread_id: str,
        input: Message,
    ) -> ArtifactCommentThreadIdResponse:
        """
        Reply to an artifact comment thread.

        Artifact viewers can reply without permission to edit artifact content.

        **Requires:** one of ``context:read``, ``context:write``

        Args:
            id: Artifact ID.
            thread_id: Comment thread ID.
            input: Request body; see :class:`Message`.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        validate_id(thread_id, name="thread_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactCommentsController_reply",
                path_params={"kind": kind, "id": id, "threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactCommentThreadIdResponse.model_validate(raw)

    async def update(self, kind: str, id: str, thread_id: str, input: UpdateThread) -> None:
        """
        Update an artifact comment thread.

        Viewers can assign or resolve threads and edit their own messages. Message edits require the
        exact current text, preserve the location, clear mention tags, and return 409 if the text
        changed. Send message edits separately from assignment or resolution.

        **Requires:** one of ``context:read``, ``context:write``

        Args:
            id: Artifact ID.
            thread_id: Comment thread ID.
            input: Request body; see :class:`UpdateThread`.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        validate_id(thread_id, name="thread_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactCommentsController_update",
                path_params={"kind": kind, "id": id, "threadId": thread_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
