# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from modus._config import ModusConfig
from modus._generated.models import CompletionResponse
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus.types import CompletionRequest


class _CompletionsResourceBase:
    """Generated base for the consumption ``completions`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def create(self, request: CompletionRequest) -> CompletionResponse:
        """
        Generate a text completion.

        **Requires:** one of ``workflows:invoke``, ``connections:manage``

        Args:
            request: Request body; see :class:`CompletionRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "CompletionsController_createCompletion",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return CompletionResponse.model_validate(raw)


class _AsyncCompletionsResourceBase:
    """Generated base for the consumption ``completions`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def create(self, request: CompletionRequest) -> CompletionResponse:
        """
        Generate a text completion.

        **Requires:** one of ``workflows:invoke``, ``connections:manage``

        Args:
            request: Request body; see :class:`CompletionRequest`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "CompletionsController_createCompletion",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return CompletionResponse.model_validate(raw)
