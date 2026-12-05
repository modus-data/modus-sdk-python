# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union

from modus._config import ModusConfig
from modus._generated.models import (
    DirectoryMappingConvertedItemDto,
    DirectoryMappingsResponseDto,
    DirectorySyncOverviewResponseDto,
    DirectorySyncSetupResponseDto,
    DisableDirectorySyncResponseDto,
    EnableDirectorySyncResponseDto,
    ListDirectoryGroupsResponseDto,
    RetryDirectorySyncResponseDto,
    UseDirectoryGroupResponseDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types import (
    ActivateDirectorySync,
    MapDirectorySyncGroup,
    MapDirectorySyncGroups,
)


class _DirectorySyncResourceBase:
    """Generated base for the management ``directorySync`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def get_overview(self) -> DirectorySyncOverviewResponseDto:
        """
        Get directory sync overview.

        Returns directory sync status without diagnostic details.

        **Requires:** ``users:read``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_getOverview",
            ),
            self._config.max_retries,
        )
        return DirectorySyncOverviewResponseDto.model_validate(raw)

    def get_setup(self) -> DirectorySyncSetupResponseDto:
        """
        Get directory sync DWD setup parameters.

        Returns the domain-wide-delegation client ID, service account address, and scopes an admin
        authorizes in the Workspace console. Returns 503 when the platform DWD secret is
        unconfigured.

        **Requires:** ``users:write``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_getSetup",
            ),
            self._config.max_retries,
        )
        return DirectorySyncSetupResponseDto.model_validate(raw)

    def activate(self, input: ActivateDirectorySync) -> EnableDirectorySyncResponseDto:
        """
        Activate directory sync.

        Starts directory sync for Google Workspace using the delegation authorized in Google Admin,
        or re-enables the Microsoft Entra tenant already on file.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`ActivateDirectorySync`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_activate",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return EnableDirectorySyncResponseDto.model_validate(raw)

    def disable(self) -> DisableDirectorySyncResponseDto:
        """
        Disable directory sync for the active org.

        Marks the tenant directory-sync row disabled. The ``google_workspace`` connection row and
        discovered catalog are kept, not deleted. Returns 404 when directory sync was never
        configured.

        **Requires:** ``users:write``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_disable",
            ),
            self._config.max_retries,
        )
        return DisableDirectorySyncResponseDto.model_validate(raw)

    def retry(self) -> RetryDirectorySyncResponseDto:
        """
        Retry the directory catalog sync now.

        Starts the catalog walk immediately after a failed or silently-dead attempt, instead of
        waiting for the daily schedule. Returns 409 when a walk is already running, sync is
        disabled, or the last walk succeeded; 429 inside the per-org cooldown; 503 when the walk
        could not be started.

        **Requires:** ``users:write``
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_retry",
            ),
            self._config.max_retries,
        )
        return RetryDirectorySyncResponseDto.model_validate(raw)

    def list_groups(
        self,
        *,
        query: Optional[str] = None,
        cursor: Optional[str] = None,
        page_size: Optional[int] = None,
        in_use: Optional[bool] = None,
    ) -> ListDirectoryGroupsResponseDto:
        """
        Browse the synced directory group catalog.

        Lists synced directory groups with optional name and in-use filters and cursor pagination.
        Returns 404 when directory sync is disabled.

        **Requires:** one of ``skills:write``, ``agents:write``, ``connections:manage``,
        ``context:write``, ``users:write``

        Args:
            query: Case-insensitive substring filter on the catalog display name.
            cursor: Opaque keyset cursor from a previous response's ``next_cursor``. Omit for the
                first page.
            page_size: Max catalog rows per page. Defaults to 25, max 100.
            in_use: When true, only return groups already in use (backed by a member group).
                Defaults to false (all groups).
        """
        _request_query: dict = {}
        if query is not None:
            _request_query["query"] = query
        if cursor is not None:
            _request_query["cursor"] = cursor
        if page_size is not None:
            _request_query["pageSize"] = page_size
        if in_use is not None:
            _request_query["inUse"] = in_use
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_listGroups",
                query=_request_query,
            ),
            self._config.max_retries,
        )
        return ListDirectoryGroupsResponseDto.model_validate(raw)

    def use_group(self, external_id: Union[int, str]) -> UseDirectoryGroupResponseDto:
        """
        Put a synced directory group to use.

        Marks a directory group in use and starts member sync. Returns 404 for an unknown group, 409
        when unavailable, and 429 when the sync limit is reached.

        **Requires:** one of ``skills:write``, ``agents:write``, ``connections:manage``,
        ``context:write``, ``users:write``

        Args:
            external_id: Provider ID returned by the directory group catalog.
        """
        validate_id(external_id, name="external_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_useGroup",
                path_params={"externalId": external_id},
            ),
            self._config.max_retries,
        )
        return UseDirectoryGroupResponseDto.model_validate(raw)

    def map_groups(self, input: MapDirectorySyncGroups) -> DirectoryMappingsResponseDto:
        """
        Convert native member groups into directory-backed ones.

        Atomically maps native groups to directory groups and starts membership refresh. Invalid
        mappings return 409.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`MapDirectorySyncGroups`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_mapGroups",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DirectoryMappingsResponseDto.model_validate(raw)

    def map_group(
        self,
        member_group_uid: Union[int, str],
        input: MapDirectorySyncGroup,
    ) -> DirectoryMappingConvertedItemDto:
        """
        Convert a native member group into a directory-backed one.

        Re-points the frozen native member group at a synced directory group, so its membership
        going forward comes from the identity provider. Triggers the org's directory-members
        orchestrator once to refresh membership promptly. Returns 409 when the mapping is invalid.

        **Requires:** ``users:write``

        Args:
            member_group_uid: Native member group ID.
            input: Request body; see :class:`MapDirectorySyncGroup`.
        """
        validate_id(member_group_uid, name="member_group_uid")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "DirectorySyncController_mapGroup",
                path_params={"memberGroupUid": member_group_uid},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DirectoryMappingConvertedItemDto.model_validate(raw)


class _AsyncDirectorySyncResourceBase:
    """Generated base for the management ``directorySync`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def get_overview(self) -> DirectorySyncOverviewResponseDto:
        """
        Get directory sync overview.

        Returns directory sync status without diagnostic details.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_getOverview",
            ),
            self._config.max_retries,
        )
        return DirectorySyncOverviewResponseDto.model_validate(raw)

    async def get_setup(self) -> DirectorySyncSetupResponseDto:
        """
        Get directory sync DWD setup parameters.

        Returns the domain-wide-delegation client ID, service account address, and scopes an admin
        authorizes in the Workspace console. Returns 503 when the platform DWD secret is
        unconfigured.

        **Requires:** ``users:write``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_getSetup",
            ),
            self._config.max_retries,
        )
        return DirectorySyncSetupResponseDto.model_validate(raw)

    async def activate(self, input: ActivateDirectorySync) -> EnableDirectorySyncResponseDto:
        """
        Activate directory sync.

        Starts directory sync for Google Workspace using the delegation authorized in Google Admin,
        or re-enables the Microsoft Entra tenant already on file.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`ActivateDirectorySync`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_activate",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return EnableDirectorySyncResponseDto.model_validate(raw)

    async def disable(self) -> DisableDirectorySyncResponseDto:
        """
        Disable directory sync for the active org.

        Marks the tenant directory-sync row disabled. The ``google_workspace`` connection row and
        discovered catalog are kept, not deleted. Returns 404 when directory sync was never
        configured.

        **Requires:** ``users:write``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_disable",
            ),
            self._config.max_retries,
        )
        return DisableDirectorySyncResponseDto.model_validate(raw)

    async def retry(self) -> RetryDirectorySyncResponseDto:
        """
        Retry the directory catalog sync now.

        Starts the catalog walk immediately after a failed or silently-dead attempt, instead of
        waiting for the daily schedule. Returns 409 when a walk is already running, sync is
        disabled, or the last walk succeeded; 429 inside the per-org cooldown; 503 when the walk
        could not be started.

        **Requires:** ``users:write``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_retry",
            ),
            self._config.max_retries,
        )
        return RetryDirectorySyncResponseDto.model_validate(raw)

    async def list_groups(
        self,
        *,
        query: Optional[str] = None,
        cursor: Optional[str] = None,
        page_size: Optional[int] = None,
        in_use: Optional[bool] = None,
    ) -> ListDirectoryGroupsResponseDto:
        """
        Browse the synced directory group catalog.

        Lists synced directory groups with optional name and in-use filters and cursor pagination.
        Returns 404 when directory sync is disabled.

        **Requires:** one of ``skills:write``, ``agents:write``, ``connections:manage``,
        ``context:write``, ``users:write``

        Args:
            query: Case-insensitive substring filter on the catalog display name.
            cursor: Opaque keyset cursor from a previous response's ``next_cursor``. Omit for the
                first page.
            page_size: Max catalog rows per page. Defaults to 25, max 100.
            in_use: When true, only return groups already in use (backed by a member group).
                Defaults to false (all groups).
        """
        _request_query: dict = {}
        if query is not None:
            _request_query["query"] = query
        if cursor is not None:
            _request_query["cursor"] = cursor
        if page_size is not None:
            _request_query["pageSize"] = page_size
        if in_use is not None:
            _request_query["inUse"] = in_use
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_listGroups",
                query=_request_query,
            ),
            self._config.max_retries,
        )
        return ListDirectoryGroupsResponseDto.model_validate(raw)

    async def use_group(self, external_id: Union[int, str]) -> UseDirectoryGroupResponseDto:
        """
        Put a synced directory group to use.

        Marks a directory group in use and starts member sync. Returns 404 for an unknown group, 409
        when unavailable, and 429 when the sync limit is reached.

        **Requires:** one of ``skills:write``, ``agents:write``, ``connections:manage``,
        ``context:write``, ``users:write``

        Args:
            external_id: Provider ID returned by the directory group catalog.
        """
        validate_id(external_id, name="external_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_useGroup",
                path_params={"externalId": external_id},
            ),
            self._config.max_retries,
        )
        return UseDirectoryGroupResponseDto.model_validate(raw)

    async def map_groups(self, input: MapDirectorySyncGroups) -> DirectoryMappingsResponseDto:
        """
        Convert native member groups into directory-backed ones.

        Atomically maps native groups to directory groups and starts membership refresh. Invalid
        mappings return 409.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`MapDirectorySyncGroups`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_mapGroups",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DirectoryMappingsResponseDto.model_validate(raw)

    async def map_group(
        self,
        member_group_uid: Union[int, str],
        input: MapDirectorySyncGroup,
    ) -> DirectoryMappingConvertedItemDto:
        """
        Convert a native member group into a directory-backed one.

        Re-points the frozen native member group at a synced directory group, so its membership
        going forward comes from the identity provider. Triggers the org's directory-members
        orchestrator once to refresh membership promptly. Returns 409 when the mapping is invalid.

        **Requires:** ``users:write``

        Args:
            member_group_uid: Native member group ID.
            input: Request body; see :class:`MapDirectorySyncGroup`.
        """
        validate_id(member_group_uid, name="member_group_uid")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "DirectorySyncController_mapGroup",
                path_params={"memberGroupUid": member_group_uid},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return DirectoryMappingConvertedItemDto.model_validate(raw)
