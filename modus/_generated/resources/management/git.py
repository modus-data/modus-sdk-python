# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from modus._config import ModusConfig
from modus._generated.models import (
    GitConnectForkResponseDto,
    GitDisconnectResponseDto,
    GitForkStateResponseDto,
    GitStatusResponseDto,
    GitSyncStateResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types import ConnectGitFork


class _GitResourceBase:
    """Generated base for the management ``git`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def get_status(self) -> GitStatusResponseDto:
        """
        Get git connection status.

        **Requires:** ``users:read``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "GitSyncController_getStatus",
            ),
            self._config.max_retries,
        )
        return GitStatusResponseDto.model_validate(raw)

    def list_sync_state(self) -> GitSyncStateResponseDto:
        """
        List git sync state.

        **Requires:** ``users:read``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "GitSyncController_listSyncState",
            ),
            self._config.max_retries,
        )
        return GitSyncStateResponseDto.model_validate(raw)

    def get_fork_state(self, *, connection_id: str) -> GitForkStateResponseDto:
        """
        Get git fork state.

        **Requires:** ``users:read``
        """
        query: dict = {"connectionId": connection_id}
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "GitSyncController_listForkState",
                query=query,
            ),
            self._config.max_retries,
        )
        return GitForkStateResponseDto.model_validate(raw)

    def disconnect(self) -> GitDisconnectResponseDto:
        """
        Disconnect git.

        **Requires:** ``users:write``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "GitSyncController_disconnect",
            ),
            self._config.max_retries,
        )
        return GitDisconnectResponseDto.model_validate(raw)

    def connect_fork(
        self,
        connection_id: str,
        request: ConnectGitFork,
    ) -> GitConnectForkResponseDto:
        """
        Connect a git fork.

        **Requires:** ``users:write``

        Args:
            connection_id: Git connection ID.
            request: Request body; see :class:`ConnectGitFork`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "GitSyncController_connectPublicFork",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return GitConnectForkResponseDto.model_validate(raw)


class _AsyncGitResourceBase:
    """Generated base for the management ``git`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def get_status(self) -> GitStatusResponseDto:
        """
        Get git connection status.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "GitSyncController_getStatus",
            ),
            self._config.max_retries,
        )
        return GitStatusResponseDto.model_validate(raw)

    async def list_sync_state(self) -> GitSyncStateResponseDto:
        """
        List git sync state.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "GitSyncController_listSyncState",
            ),
            self._config.max_retries,
        )
        return GitSyncStateResponseDto.model_validate(raw)

    async def get_fork_state(self, *, connection_id: str) -> GitForkStateResponseDto:
        """
        Get git fork state.

        **Requires:** ``users:read``
        """
        query: dict = {"connectionId": connection_id}
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "GitSyncController_listForkState",
                query=query,
            ),
            self._config.max_retries,
        )
        return GitForkStateResponseDto.model_validate(raw)

    async def disconnect(self) -> GitDisconnectResponseDto:
        """
        Disconnect git.

        **Requires:** ``users:write``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "GitSyncController_disconnect",
            ),
            self._config.max_retries,
        )
        return GitDisconnectResponseDto.model_validate(raw)

    async def connect_fork(
        self,
        connection_id: str,
        request: ConnectGitFork,
    ) -> GitConnectForkResponseDto:
        """
        Connect a git fork.

        **Requires:** ``users:write``

        Args:
            connection_id: Git connection ID.
            request: Request body; see :class:`ConnectGitFork`.
        """
        validate_id(connection_id, name="connection_id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "GitSyncController_connectPublicFork",
                path_params={"connectionId": connection_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return GitConnectForkResponseDto.model_validate(raw)
