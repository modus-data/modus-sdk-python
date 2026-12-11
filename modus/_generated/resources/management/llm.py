# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from modus._config import ModusConfig
from modus._generated.models import LlmProviderCatalogResponseDto, ModelRoutingDto
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus.management.types import ModelAvailability, UpdateModelRouting


class _LlmResourceBase:
    """Generated base for the management ``llm`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list_providers(self) -> LlmProviderCatalogResponseDto:
        """
        List LLM provider metadata.

        Lists provider identifiers, aliases, types, and health without credential or configuration
        details.

        **Requires:** ``users:write``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "LlmController_listProviderCatalog",
            ),
            self._config.max_retries,
        )
        return LlmProviderCatalogResponseDto.model_validate(raw)

    def get_model_routing(self) -> ModelRoutingDto:
        """
        Get model routing configuration.

        Returns the organization's LLM provider accounts in the order they are tried for every
        model, and whether Modus's own accounts back them up.

        **Requires:** ``llm-routing:manage``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "LlmController_getModelRouting",
            ),
            self._config.max_retries,
        )
        return ModelRoutingDto.model_validate(raw)

    def update_model_routing(self, request: UpdateModelRouting) -> ModelRoutingDto:
        """
        Update model routing configuration.

        Saves the order the organization's provider accounts are tried in, the Modus fall-back
        switch, or both; an omitted field keeps its saved value. ``account_order`` must list every
        account exactly once, and fall-back cannot be off with no accounts (400). Returns the saved
        routing.

        **Requires:** ``llm-routing:manage``

        Args:
            request: Request body; see :class:`UpdateModelRouting`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "LlmController_updateModelRouting",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ModelRoutingDto.model_validate(raw)

    def get_model_availability(self) -> ModelAvailability:
        """
        Get organization model availability.

        Returns the models hidden from new selections in the active organization.

        **Requires:** ``users:read``

        Example:
            >>> mgmt.llm.get_model_availability()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ModelAvailabilityController_getModelAvailability",
            ),
            self._config.max_retries,
        )
        return ModelAvailability.model_validate(raw)

    def update_model_availability(self, input: ModelAvailability) -> ModelAvailability:
        """
        Update organization model availability.

        Sets the models hidden from new selections in the active organization. Restricted to
        organization owners and admins.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`ModelAvailability`.

        Example:
            >>> from modus._generated.models import ModelAvailabilityDto

        Example:
            >>> mgmt.llm.update_model_availability(ModelAvailabilityDto.model_validate({"disabledModelIds": ["gpt-5-mini"]}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ModelAvailabilityController_updateModelAvailability",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ModelAvailability.model_validate(raw)


class _AsyncLlmResourceBase:
    """Generated base for the management ``llm`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list_providers(self) -> LlmProviderCatalogResponseDto:
        """
        List LLM provider metadata.

        Lists provider identifiers, aliases, types, and health without credential or configuration
        details.

        **Requires:** ``users:write``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "LlmController_listProviderCatalog",
            ),
            self._config.max_retries,
        )
        return LlmProviderCatalogResponseDto.model_validate(raw)

    async def get_model_routing(self) -> ModelRoutingDto:
        """
        Get model routing configuration.

        Returns the organization's LLM provider accounts in the order they are tried for every
        model, and whether Modus's own accounts back them up.

        **Requires:** ``llm-routing:manage``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "LlmController_getModelRouting",
            ),
            self._config.max_retries,
        )
        return ModelRoutingDto.model_validate(raw)

    async def update_model_routing(self, request: UpdateModelRouting) -> ModelRoutingDto:
        """
        Update model routing configuration.

        Saves the order the organization's provider accounts are tried in, the Modus fall-back
        switch, or both; an omitted field keeps its saved value. ``account_order`` must list every
        account exactly once, and fall-back cannot be off with no accounts (400). Returns the saved
        routing.

        **Requires:** ``llm-routing:manage``

        Args:
            request: Request body; see :class:`UpdateModelRouting`.
        """
        body = request.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "LlmController_updateModelRouting",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ModelRoutingDto.model_validate(raw)

    async def get_model_availability(self) -> ModelAvailability:
        """
        Get organization model availability.

        Returns the models hidden from new selections in the active organization.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ModelAvailabilityController_getModelAvailability",
            ),
            self._config.max_retries,
        )
        return ModelAvailability.model_validate(raw)

    async def update_model_availability(self, input: ModelAvailability) -> ModelAvailability:
        """
        Update organization model availability.

        Sets the models hidden from new selections in the active organization. Restricted to
        organization owners and admins.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`ModelAvailability`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ModelAvailabilityController_updateModelAvailability",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ModelAvailability.model_validate(raw)
