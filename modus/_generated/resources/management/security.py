# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from modus._config import ModusConfig
from modus._generated.models import (
    GroupAccessResponseDto,
    LevelCountsDto,
    SecuritySummaryDto,
    SensitivityOverridesResponseDto,
    ToolAccessDto,
    ToolExclusionsDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus.management.types import ReplaceGroupAccess, ReplaceSensitivityOverrides


class _SecurityResourceBase:
    """Generated base for the management ``security`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def get_finding_counts(self) -> LevelCountsDto:
        """
        Get sensitive and flagged item counts.

        Returns distinct Context item counts after applying organization classification overrides.
        An item with both sensitive and flagged findings counts once in each total.

        **Requires:** ``security:read``

        Example:
            >>> mgmt.security.get_finding_counts()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SecurityController_getFindingCounts",
            ),
            self._config.max_retries,
        )
        return LevelCountsDto.model_validate(raw)

    def get_summary(self) -> SecuritySummaryDto:
        """
        Get DLP sensitivity summary.

        Returns level counts (sensitive/flagged items) plus two sunburst chart trees: one by data
        location (integration → asset) and one by DLP category. Requires ``security:read``.

        **Requires:** ``security:read``

        Example:
            >>> mgmt.security.get_summary()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SecurityController_getSummary",
            ),
            self._config.max_retries,
        )
        return SecuritySummaryDto.model_validate(raw)

    def list_overrides(self) -> SensitivityOverridesResponseDto:
        """
        List sensitivity level overrides.

        Lists per-org overrides that override the platform defaults for DLP info-type sensitivity
        levels. Requires ``security:read``.

        **Requires:** ``security:read``

        Example:
            >>> mgmt.security.list_overrides()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SecurityController_listOverrides",
            ),
            self._config.max_retries,
        )
        return SensitivityOverridesResponseDto.model_validate(raw)

    def replace_overrides(
        self,
        input: ReplaceSensitivityOverrides,
    ) -> SensitivityOverridesResponseDto:
        """
        Replace sensitivity level overrides.

        Replaces ALL per-org sensitivity overrides in a single transaction. An empty array clears
        all overrides, restoring platform defaults. Requires ``security:write``.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ReplaceSensitivityOverrides`.

        Example:
            >>> from modus._generated.models import ReplaceSensitivityOverridesDto

        Example:
            >>> mgmt.security.replace_overrides(ReplaceSensitivityOverridesDto.model_validate({"overrides": []}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SecurityController_replaceOverrides",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SensitivityOverridesResponseDto.model_validate(raw)

    def list_group_access(self) -> GroupAccessResponseDto:
        """
        List group sensitivity access.

        Lists which member groups are allowed to access which sensitivity levels. Requires
        ``security:read``.

        **Requires:** ``security:read``

        Example:
            >>> mgmt.security.list_group_access()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SecurityController_listGroupAccess",
            ),
            self._config.max_retries,
        )
        return GroupAccessResponseDto.model_validate(raw)

    def replace_group_access(self, input: ReplaceGroupAccess) -> GroupAccessResponseDto:
        """
        Replace group sensitivity access.

        Replaces ALL group → level access assignments in a single transaction. An empty array clears
        all assignments. Requires ``security:write``.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ReplaceGroupAccess`.

        Example:
            >>> from modus._generated.models import ReplaceGroupAccessDto

        Example:
            >>> mgmt.security.replace_group_access(ReplaceGroupAccessDto.model_validate({"entries": []}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SecurityController_replaceGroupAccess",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return GroupAccessResponseDto.model_validate(raw)

    def get_tool_access(self) -> ToolAccessDto:
        """
        Get integration tool access.

        Returns organization-wide tool exclusions and connected platform status. All tools are
        allowed unless explicitly excluded. Personal and workspace connections have separate
        exclusions.

        **Requires:** ``security:read``

        Example:
            >>> mgmt.security.get_tool_access()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ToolAccessController_get",
            ),
            self._config.max_retries,
        )
        return ToolAccessDto.model_validate(raw)

    def replace_tool_exclusions(self, input: ToolExclusionsDto) -> ToolExclusionsDto:
        """
        Replace integration tool exclusions.

        Replaces all tool exclusions for the organization. Each exclusion identifies a platform
        operation and connection mode. An empty array restores access to every tool. New tools
        remain allowed by default. Exclusions apply when listing and executing tools, including
        saved workflows.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ToolExclusionsDto`.

        Example:
            >>> from modus._generated.models import ToolExclusionsDto

        Example:
            >>> mgmt.security.replace_tool_exclusions(ToolExclusionsDto.model_validate({"exclusions": []}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ToolAccessController_replace",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ToolExclusionsDto.model_validate(raw)


class _AsyncSecurityResourceBase:
    """Generated base for the management ``security`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def get_finding_counts(self) -> LevelCountsDto:
        """
        Get sensitive and flagged item counts.

        Returns distinct Context item counts after applying organization classification overrides.
        An item with both sensitive and flagged findings counts once in each total.

        **Requires:** ``security:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SecurityController_getFindingCounts",
            ),
            self._config.max_retries,
        )
        return LevelCountsDto.model_validate(raw)

    async def get_summary(self) -> SecuritySummaryDto:
        """
        Get DLP sensitivity summary.

        Returns level counts (sensitive/flagged items) plus two sunburst chart trees: one by data
        location (integration → asset) and one by DLP category. Requires ``security:read``.

        **Requires:** ``security:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SecurityController_getSummary",
            ),
            self._config.max_retries,
        )
        return SecuritySummaryDto.model_validate(raw)

    async def list_overrides(self) -> SensitivityOverridesResponseDto:
        """
        List sensitivity level overrides.

        Lists per-org overrides that override the platform defaults for DLP info-type sensitivity
        levels. Requires ``security:read``.

        **Requires:** ``security:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SecurityController_listOverrides",
            ),
            self._config.max_retries,
        )
        return SensitivityOverridesResponseDto.model_validate(raw)

    async def replace_overrides(
        self,
        input: ReplaceSensitivityOverrides,
    ) -> SensitivityOverridesResponseDto:
        """
        Replace sensitivity level overrides.

        Replaces ALL per-org sensitivity overrides in a single transaction. An empty array clears
        all overrides, restoring platform defaults. Requires ``security:write``.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ReplaceSensitivityOverrides`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SecurityController_replaceOverrides",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SensitivityOverridesResponseDto.model_validate(raw)

    async def list_group_access(self) -> GroupAccessResponseDto:
        """
        List group sensitivity access.

        Lists which member groups are allowed to access which sensitivity levels. Requires
        ``security:read``.

        **Requires:** ``security:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SecurityController_listGroupAccess",
            ),
            self._config.max_retries,
        )
        return GroupAccessResponseDto.model_validate(raw)

    async def replace_group_access(self, input: ReplaceGroupAccess) -> GroupAccessResponseDto:
        """
        Replace group sensitivity access.

        Replaces ALL group → level access assignments in a single transaction. An empty array clears
        all assignments. Requires ``security:write``.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ReplaceGroupAccess`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SecurityController_replaceGroupAccess",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return GroupAccessResponseDto.model_validate(raw)

    async def get_tool_access(self) -> ToolAccessDto:
        """
        Get integration tool access.

        Returns organization-wide tool exclusions and connected platform status. All tools are
        allowed unless explicitly excluded. Personal and workspace connections have separate
        exclusions.

        **Requires:** ``security:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ToolAccessController_get",
            ),
            self._config.max_retries,
        )
        return ToolAccessDto.model_validate(raw)

    async def replace_tool_exclusions(self, input: ToolExclusionsDto) -> ToolExclusionsDto:
        """
        Replace integration tool exclusions.

        Replaces all tool exclusions for the organization. Each exclusion identifies a platform
        operation and connection mode. An empty array restores access to every tool. New tools
        remain allowed by default. Exclusions apply when listing and executing tools, including
        saved workflows.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ToolExclusionsDto`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ToolAccessController_replace",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ToolExclusionsDto.model_validate(raw)
