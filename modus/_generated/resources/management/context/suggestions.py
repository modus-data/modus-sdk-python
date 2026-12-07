# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.management.types import (
    ApproveSuggestion,
    ContextSuggestion,
    ContextSuggestionResolution,
    ContextSuggestionUndo,
)
from modus.types.pagination import AsyncPage, Page


class _ContextSuggestionsResourceBase:
    """Generated base for the management ``context.suggestions`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        include_extended_options: Optional[bool] = None,
    ) -> Page[ContextSuggestion]:
        """
        List context suggestions.

        Returns prioritized context suggestions visible to the caller.

        **Requires:** ``context:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque token from the previous suggestion page's nextPageToken. Omit for the
                first page.
            include_extended_options: Include suggestions that require extended resolution options.
                When omitted, a suggestion with any extended option is left out entirely, including
                its ordinary options.

        Returns:
            A page of suggestions.
        """
        validate_page_size(page_size, max_page_size=200)
        return self._list_page(page_size, page_token, include_extended_options)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        include_extended_options: Optional[bool],
    ) -> Page[ContextSuggestion]:
        params = aip_list_params(page_size, page_token)
        if include_extended_options is not None:
            params["includeExtendedOptions"] = include_extended_options
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextSuggestionsController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "suggestions",
            ContextSuggestion.model_validate,
            lambda cur: self._list_page(page_size, cur, include_extended_options),
        )

    def approve(self, id: str, request: ApproveSuggestion) -> ContextSuggestionResolution:
        """
        Approve a context suggestion.

        Applies the selected resolution option to the context items the caller can manage. A
        source-fix option only recommends a change: the user applies it in the source system, so it
        cannot be approved.

        **Requires:** ``context:write``

        Args:
            request: Request body; see :class:`ApproveSuggestion`.

        Example:
            >>> from modus.management.types import ApproveSuggestion

        Example:
            >>> mgmt.context.suggestions.approve('SUGGESTION_ID', ApproveSuggestion(option_index=0))
        """
        validate_id(id, name="id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextSuggestionsController_approve",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextSuggestionResolution.model_validate(raw)

    def dismiss(self, id: str) -> ContextSuggestionResolution:
        """
        Dismiss a context suggestion.

        Dismisses an open suggestion visible to the caller.

        **Requires:** ``context:write``
        """
        validate_id(id, name="id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextSuggestionsController_dismiss",
                path_params={"id": id},
            ),
            self._config.max_retries,
        )
        return ContextSuggestionResolution.model_validate(raw)

    def undo(self, id: str) -> ContextSuggestionUndo:
        """
        Undo a resolution and reopen the suggestion.

        Undoes the resolution and returns the identifier of the reopened suggestion.

        **Requires:** ``context:write``
        """
        validate_id(id, name="id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ContextSuggestionsController_undo",
                path_params={"id": id},
            ),
            self._config.max_retries,
        )
        return ContextSuggestionUndo.model_validate(raw)


class _AsyncContextSuggestionsResourceBase:
    """Generated base for the management ``context.suggestions`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        include_extended_options: Optional[bool] = None,
    ) -> AsyncPage[ContextSuggestion]:
        """
        List context suggestions.

        Returns prioritized context suggestions visible to the caller.

        **Requires:** ``context:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque token from the previous suggestion page's nextPageToken. Omit for the
                first page.
            include_extended_options: Include suggestions that require extended resolution options.
                When omitted, a suggestion with any extended option is left out entirely, including
                its ordinary options.

        Returns:
            A page of suggestions.
        """
        validate_page_size(page_size, max_page_size=200)
        return await self._list_page(page_size, page_token, include_extended_options)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        include_extended_options: Optional[bool],
    ) -> AsyncPage[ContextSuggestion]:
        params = aip_list_params(page_size, page_token)
        if include_extended_options is not None:
            params["includeExtendedOptions"] = include_extended_options
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextSuggestionsController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "suggestions",
            ContextSuggestion.model_validate,
            lambda cur: self._list_page(page_size, cur, include_extended_options),
        )

    async def approve(self, id: str, request: ApproveSuggestion) -> ContextSuggestionResolution:
        """
        Approve a context suggestion.

        Applies the selected resolution option to the context items the caller can manage. A
        source-fix option only recommends a change: the user applies it in the source system, so it
        cannot be approved.

        **Requires:** ``context:write``

        Args:
            request: Request body; see :class:`ApproveSuggestion`.
        """
        validate_id(id, name="id")
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextSuggestionsController_approve",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ContextSuggestionResolution.model_validate(raw)

    async def dismiss(self, id: str) -> ContextSuggestionResolution:
        """
        Dismiss a context suggestion.

        Dismisses an open suggestion visible to the caller.

        **Requires:** ``context:write``
        """
        validate_id(id, name="id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextSuggestionsController_dismiss",
                path_params={"id": id},
            ),
            self._config.max_retries,
        )
        return ContextSuggestionResolution.model_validate(raw)

    async def undo(self, id: str) -> ContextSuggestionUndo:
        """
        Undo a resolution and reopen the suggestion.

        Undoes the resolution and returns the identifier of the reopened suggestion.

        **Requires:** ``context:write``
        """
        validate_id(id, name="id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ContextSuggestionsController_undo",
                path_params={"id": id},
            ),
            self._config.max_retries,
        )
        return ContextSuggestionUndo.model_validate(raw)
