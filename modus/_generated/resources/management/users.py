# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union

from modus._config import ModusConfig
from modus._generated.models import (
    ListSupportTicketsResponseDto,
    MemberGroupDto,
    MutateMemberGroupResponseDto,
    MyMemberGroupIdsResponseDto,
    OrganizationProfileDto,
    OrganizationSettingsDto,
    SaveScopeTenantDto,
    ScopeTenantColumnDto,
    ScopeTenantOptionsDto,
    ScopeTenantPageDto,
    ScopeTenantWriteResultDto,
    SettingValueResponseDto,
    SupportTicketDto,
    UpdateOrganizationResponseDto,
    UserPreferencesDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._query import update_mask_query
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types import (
    CreateMemberGroup,
    CreateSupportTicket,
    MutateMembers,
    SetOrgSetting,
    UpdateMemberGroup,
    UpdateOrganization,
    UpdateOrganizationProfile,
    UserPreferenceInput,
)


class _UsersResourceBase:
    """Generated base for the management ``users`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list_support_tickets(self) -> ListSupportTicketsResponseDto:
        """
        List support tickets for the active org.

        Returns the 100 most-recently-created support tickets for the principal’s active
        organization. Requires ``users:read``.

        **Requires:** ``users:read``

        Example:
            >>> mgmt.users.list_support_tickets()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SupportTicketsController_list",
            ),
            self._config.max_retries,
        )
        return ListSupportTicketsResponseDto.model_validate(raw)

    def create_support_ticket(self, input: CreateSupportTicket) -> SupportTicketDto:
        """
        Create a support ticket for the active org.

        Inserts a row in the tenant ``support_ticket`` table. ``creator_user_id`` is taken from the
        principal — the body fields are creator display metadata. Requires ``users:write``.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`CreateSupportTicket`.

        Example:
            >>> from modus._generated.models import CreateSupportTicketDto

        Example:
            >>> mgmt.users.create_support_ticket(CreateSupportTicketDto.model_validate({"title": "title", "description": "description"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "SupportTicketsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SupportTicketDto.model_validate(raw)

    def update_organization(
        self,
        input: UpdateOrganization,
        *,
        update_mask: Optional[str] = None,
    ) -> UpdateOrganizationResponseDto:
        """
        Update the active organization's Clerk public_metadata.

        Updates public metadata for the active organization. An update mask excluding publicMetadata
        leaves it unchanged.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`UpdateOrganization`.
            update_mask: Comma-separated list of fields to update. Omit to update all provided
                fields.

        Example:
            >>> from modus._generated.models import UpdateOrganizationDto

        Example:
            >>> mgmt.users.update_organization(UpdateOrganizationDto.model_validate({"publicMetadata": {}}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        update_mask_params = update_mask_query(update_mask)
        if update_mask_params is not None:
            query.update(update_mask_params)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrganizationController_update",
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return UpdateOrganizationResponseDto.model_validate(raw)

    def get_organization_profile(self) -> OrganizationProfileDto:
        """
        Get the active organization company profile.

        Returns the description of the active organization.

        **Requires:** ``users:read``

        Example:
            >>> mgmt.users.get_organization_profile()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrganizationController_getProfile",
            ),
            self._config.max_retries,
        )
        return OrganizationProfileDto.model_validate(raw)

    def update_organization_profile(
        self,
        input: UpdateOrganizationProfile,
    ) -> OrganizationProfileDto:
        """
        Update the active organization company profile.

        Updates the description of the active organization. Restricted to organization owners.

        **Requires:** ``organization-profile:write``

        Args:
            input: Request body; see :class:`UpdateOrganizationProfile`.

        Example:
            >>> from modus._generated.models import UpdateOrganizationProfileDto

        Example:
            >>> mgmt.users.update_organization_profile(UpdateOrganizationProfileDto.model_validate({}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrganizationController_updateProfile",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return OrganizationProfileDto.model_validate(raw)

    def list_my_member_group_ids(self) -> MyMemberGroupIdsResponseDto:
        """
        List the calling user's own member-group ids.

        Returns every group uid the caller belongs to, including "__everyone__" and any
        directory-sourced groups. Lets the SPA resolve its own membership without the list endpoint
        exposing other users' directory membership.

        **Requires:** ``users:read``

        Example:
            >>> mgmt.users.list_my_member_group_ids()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "MemberGroupsController_mine",
            ),
            self._config.max_retries,
        )
        return MyMemberGroupIdsResponseDto.model_validate(raw)

    def create_member_group(self, input: CreateMemberGroup) -> MemberGroupDto:
        """
        Create a member group.

        Creates a tenant-scoped member group. Requires ``users:write``. Returns 409 when the name
        collides.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`CreateMemberGroup`.

        Example:
            >>> from modus._generated.models import CreateMemberGroupDto

        Example:
            >>> mgmt.users.create_member_group(CreateMemberGroupDto.model_validate({"name": "Weekly report"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "MemberGroupsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return MemberGroupDto.model_validate(raw)

    def update_member_group(
        self,
        group_id: str,
        input: UpdateMemberGroup,
        *,
        update_mask: Optional[str] = None,
    ) -> MutateMemberGroupResponseDto:
        """
        Update a member group.

        Renames or re-descriptions a tenant member group. Requires ``users:write``. Returns 404 for
        unknown ids and 409 for duplicate names. Pass ``?updateMask=<csv>`` to restrict the write to
        specific top-level fields; an absent mask preserves the legacy "write every body field"
        behaviour.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`UpdateMemberGroup`.
            update_mask: Comma-separated list of fields to update. Omit to update all provided
                fields.

        Example:
            >>> from modus._generated.models import UpdateMemberGroupDto

        Example:
            >>> mgmt.users.update_member_group("GROUP_ID", UpdateMemberGroupDto.model_validate({}))
        """
        validate_id(group_id, name="group_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        query: dict = {}
        update_mask_params = update_mask_query(update_mask)
        if update_mask_params is not None:
            query.update(update_mask_params)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "MemberGroupsController_update",
                path_params={"groupId": group_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    def delete_member_group(self, group_id: str) -> MutateMemberGroupResponseDto:
        """
        Delete a member group.

        Deletes a tenant member group and its memberships, and removes it from every connection
        access policy that grants it. Returns 409 when the group is the only one granted access to a
        connection, or holds its last Manage grant. Requires ``users:write``.

        **Requires:** ``users:write``

        Example:
            >>> mgmt.users.delete_member_group("GROUP_ID")
        """
        validate_id(group_id, name="group_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "MemberGroupsController_delete",
                path_params={"groupId": group_id},
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    def add_group_members(
        self,
        group_id: str,
        input: MutateMembers,
    ) -> MutateMemberGroupResponseDto:
        """
        Add Clerk users to a member group.

        Adds the given Clerk user ids to the group in one call. Each user id is validated against
        the live Clerk org roster — unknown ids return 400. Requires ``users:write``.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`MutateMembers`.

        Example:
            >>> from modus._generated.models import MutateMembersDto

        Example:
            >>> mgmt.users.add_group_members("GROUP_ID", MutateMembersDto.model_validate({"clerkUserIds": ["clerk-user-id"]}))
        """
        validate_id(group_id, name="group_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "MemberGroupsController_addMembers",
                path_params={"groupId": group_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    def list_organization_settings(self) -> OrganizationSettingsDto:
        """
        List the organization's settings.

        **Requires:** ``users:read``

        Example:
            >>> mgmt.users.list_organization_settings()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrgSettingsController_list",
            ),
            self._config.max_retries,
        )
        return OrganizationSettingsDto.model_validate(raw)

    def set_organization_setting(self, key: str, input: SetOrgSetting) -> SettingValueResponseDto:
        """
        Set one of the organization's settings.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`SetOrgSetting`.

        Example:
            >>> from modus._generated.models import SetOrgSettingDto

        Example:
            >>> mgmt.users.set_organization_setting("KEY", SetOrgSettingDto.model_validate({"value": "value"}))
        """
        validate_id(key, name="key")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrgSettingsController_set",
                path_params={"key": key},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SettingValueResponseDto.model_validate(raw)

    def reset_organization_setting(self, key: str) -> None:
        """
        Reset one of the organization's settings to its default.

        **Requires:** ``users:write``

        Example:
            >>> mgmt.users.reset_organization_setting("KEY")
        """
        validate_id(key, name="key")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "OrgSettingsController_reset",
                path_params={"key": key},
            ),
            self._config.max_retries,
        )

    def list_preferences(self) -> UserPreferencesDto:
        """
        List the caller's preferences.

        **Requires:** ``users:read``

        Example:
            >>> mgmt.users.list_preferences()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "UserPreferencesController_list",
            ),
            self._config.max_retries,
        )
        return UserPreferencesDto.model_validate(raw)

    def set_preference(self, key: str, input: UserPreferenceInput) -> SettingValueResponseDto:
        """
        Set one of the caller's preferences.

        **Requires:** ``preferences:write``

        Args:
            input: Request body; see :class:`UserPreferenceInput`.

        Example:
            >>> from modus._generated.models import UserPreferenceInputDto

        Example:
            >>> mgmt.users.set_preference("KEY", UserPreferenceInputDto.model_validate({"visibility": "shared", "groupPermissions": {}, "sharedWith": []}))
        """
        validate_id(key, name="key")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "UserPreferencesController_set",
                path_params={"key": key},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SettingValueResponseDto.model_validate(raw)

    def reset_preference(self, key: str) -> None:
        """
        Reset one of the caller's preferences to the system default.

        **Requires:** ``preferences:write``

        Example:
            >>> mgmt.users.reset_preference("KEY")
        """
        validate_id(key, name="key")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "UserPreferencesController_reset",
                path_params={"key": key},
            ),
            self._config.max_retries,
        )

    def add_group_member(self, group_id: str, user_id: str) -> MutateMemberGroupResponseDto:
        """
        Add a Clerk user to a member group.

        Adds the Clerk user to the group; a user already in it is left as is. The user id is
        validated against the live Clerk org roster — an unknown id returns 400. Requires
        ``users:write``.

        **Requires:** ``users:write``

        Example:
            >>> mgmt.users.add_group_member("GROUP_ID", "USER_ID")
        """
        validate_id(group_id, name="group_id")
        validate_id(user_id, name="user_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "MemberGroupsController_addMember",
                path_params={"groupId": group_id, "userId": user_id},
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    def remove_group_member(self, group_id: str, user_id: str) -> MutateMemberGroupResponseDto:
        """
        Remove a Clerk user from a member group.

        Removes the Clerk user from the group. Idempotent — a no-op for a user not in the group.
        Requires ``users:write``.

        **Requires:** ``users:write``

        Example:
            >>> mgmt.users.remove_group_member("GROUP_ID", "USER_ID")
        """
        validate_id(group_id, name="group_id")
        validate_id(user_id, name="user_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "MemberGroupsController_removeMember",
                path_params={"groupId": group_id, "userId": user_id},
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    def list_scope_tenants(
        self,
        *,
        search: Optional[str] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> ScopeTenantPageDto:
        """
        List active scope tenants, values and columns.

        **Requires:** ``security:read``

        Args:
            search: Search by part of the tenant name.
            page_size: Number of rows to return. Defaults to 25.
            page_token: Continue from nextPageToken.

        Example:
            >>> mgmt.users.list_scope_tenants()
        """
        query: dict = {}
        if search is not None:
            query["search"] = search
        if page_size is not None:
            query["pageSize"] = page_size
        if page_token is not None:
            query["pageToken"] = page_token
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeTenantsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return ScopeTenantPageDto.model_validate(raw)

    def list_scope_tenant_options(
        self,
        scope_id: Union[int, str],
        *,
        search: Optional[str] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        view: Optional[str] = None,
        thread_id: Optional[str] = None,
    ) -> ScopeTenantOptionsDto:
        """
        List tenant choices for a scope without custom cell values.

        A required scope needs a tenant when starting a chat. Supply threadId to recover boundTenant
        for an existing chat. The draft view requires management access to the scope.

        **Requires:** one of ``scopes:invoke``

        Args:
            scope_id: Numeric scope id.
            search: Search by part of the tenant name.
            page_size: Number of rows to return. Defaults to 25.
            page_token: Continue from nextPageToken.
            view: Draft requires scope management access.
            thread_id: Conversation thread ID to recover the locked selection. Requires thread
                access.

        Example:
            >>> mgmt.users.list_scope_tenant_options(42)
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if search is not None:
            query["search"] = search
        if page_size is not None:
            query["pageSize"] = page_size
        if page_token is not None:
            query["pageToken"] = page_token
        if view is not None:
            query["view"] = view
        if thread_id is not None:
            query["threadId"] = thread_id
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeTenantsController_options",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ScopeTenantOptionsDto.model_validate(raw)

    def save_scope_tenant(self, input: SaveScopeTenantDto) -> ScopeTenantWriteResultDto:
        """
        Create, edit or archive a scope tenant.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`SaveScopeTenantDto`.

        Example:
            >>> from modus._generated.models import SaveScopeTenantDto

        Example:
            >>> mgmt.users.save_scope_tenant(SaveScopeTenantDto.model_validate({"tenantName": "Aster", "values": {}}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeTenantsController_save",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeTenantWriteResultDto.model_validate(raw)

    def save_scope_tenant_column(self, input: ScopeTenantColumnDto) -> ScopeTenantWriteResultDto:
        """
        Define, relabel, reorder or archive a tenant column.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ScopeTenantColumnDto`.

        Example:
            >>> from modus._generated.models import ScopeTenantColumnDto

        Example:
            >>> mgmt.users.save_scope_tenant_column(ScopeTenantColumnDto.model_validate({"key": "project", "label": "Project", "position": 0}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopeTenantsController_saveColumn",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeTenantWriteResultDto.model_validate(raw)


class _AsyncUsersResourceBase:
    """Generated base for the management ``users`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list_support_tickets(self) -> ListSupportTicketsResponseDto:
        """
        List support tickets for the active org.

        Returns the 100 most-recently-created support tickets for the principal’s active
        organization. Requires ``users:read``.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SupportTicketsController_list",
            ),
            self._config.max_retries,
        )
        return ListSupportTicketsResponseDto.model_validate(raw)

    async def create_support_ticket(self, input: CreateSupportTicket) -> SupportTicketDto:
        """
        Create a support ticket for the active org.

        Inserts a row in the tenant ``support_ticket`` table. ``creator_user_id`` is taken from the
        principal — the body fields are creator display metadata. Requires ``users:write``.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`CreateSupportTicket`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "SupportTicketsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SupportTicketDto.model_validate(raw)

    async def update_organization(
        self,
        input: UpdateOrganization,
        *,
        update_mask: Optional[str] = None,
    ) -> UpdateOrganizationResponseDto:
        """
        Update the active organization's Clerk public_metadata.

        Updates public metadata for the active organization. An update mask excluding publicMetadata
        leaves it unchanged.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`UpdateOrganization`.
            update_mask: Comma-separated list of fields to update. Omit to update all provided
                fields.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        query: dict = {}
        update_mask_params = update_mask_query(update_mask)
        if update_mask_params is not None:
            query.update(update_mask_params)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrganizationController_update",
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return UpdateOrganizationResponseDto.model_validate(raw)

    async def get_organization_profile(self) -> OrganizationProfileDto:
        """
        Get the active organization company profile.

        Returns the description of the active organization.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrganizationController_getProfile",
            ),
            self._config.max_retries,
        )
        return OrganizationProfileDto.model_validate(raw)

    async def update_organization_profile(
        self,
        input: UpdateOrganizationProfile,
    ) -> OrganizationProfileDto:
        """
        Update the active organization company profile.

        Updates the description of the active organization. Restricted to organization owners.

        **Requires:** ``organization-profile:write``

        Args:
            input: Request body; see :class:`UpdateOrganizationProfile`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrganizationController_updateProfile",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return OrganizationProfileDto.model_validate(raw)

    async def list_my_member_group_ids(self) -> MyMemberGroupIdsResponseDto:
        """
        List the calling user's own member-group ids.

        Returns every group uid the caller belongs to, including "__everyone__" and any
        directory-sourced groups. Lets the SPA resolve its own membership without the list endpoint
        exposing other users' directory membership.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "MemberGroupsController_mine",
            ),
            self._config.max_retries,
        )
        return MyMemberGroupIdsResponseDto.model_validate(raw)

    async def create_member_group(self, input: CreateMemberGroup) -> MemberGroupDto:
        """
        Create a member group.

        Creates a tenant-scoped member group. Requires ``users:write``. Returns 409 when the name
        collides.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`CreateMemberGroup`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "MemberGroupsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return MemberGroupDto.model_validate(raw)

    async def update_member_group(
        self,
        group_id: str,
        input: UpdateMemberGroup,
        *,
        update_mask: Optional[str] = None,
    ) -> MutateMemberGroupResponseDto:
        """
        Update a member group.

        Renames or re-descriptions a tenant member group. Requires ``users:write``. Returns 404 for
        unknown ids and 409 for duplicate names. Pass ``?updateMask=<csv>`` to restrict the write to
        specific top-level fields; an absent mask preserves the legacy "write every body field"
        behaviour.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`UpdateMemberGroup`.
            update_mask: Comma-separated list of fields to update. Omit to update all provided
                fields.
        """
        validate_id(group_id, name="group_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        query: dict = {}
        update_mask_params = update_mask_query(update_mask)
        if update_mask_params is not None:
            query.update(update_mask_params)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "MemberGroupsController_update",
                path_params={"groupId": group_id},
                query=query,
                json_body=body,
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    async def delete_member_group(self, group_id: str) -> MutateMemberGroupResponseDto:
        """
        Delete a member group.

        Deletes a tenant member group and its memberships, and removes it from every connection
        access policy that grants it. Returns 409 when the group is the only one granted access to a
        connection, or holds its last Manage grant. Requires ``users:write``.

        **Requires:** ``users:write``
        """
        validate_id(group_id, name="group_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "MemberGroupsController_delete",
                path_params={"groupId": group_id},
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    async def add_group_members(
        self,
        group_id: str,
        input: MutateMembers,
    ) -> MutateMemberGroupResponseDto:
        """
        Add Clerk users to a member group.

        Adds the given Clerk user ids to the group in one call. Each user id is validated against
        the live Clerk org roster — unknown ids return 400. Requires ``users:write``.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`MutateMembers`.
        """
        validate_id(group_id, name="group_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "MemberGroupsController_addMembers",
                path_params={"groupId": group_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    async def list_organization_settings(self) -> OrganizationSettingsDto:
        """
        List the organization's settings.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrgSettingsController_list",
            ),
            self._config.max_retries,
        )
        return OrganizationSettingsDto.model_validate(raw)

    async def set_organization_setting(
        self,
        key: str,
        input: SetOrgSetting,
    ) -> SettingValueResponseDto:
        """
        Set one of the organization's settings.

        **Requires:** ``users:write``

        Args:
            input: Request body; see :class:`SetOrgSetting`.
        """
        validate_id(key, name="key")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrgSettingsController_set",
                path_params={"key": key},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SettingValueResponseDto.model_validate(raw)

    async def reset_organization_setting(self, key: str) -> None:
        """
        Reset one of the organization's settings to its default.

        **Requires:** ``users:write``
        """
        validate_id(key, name="key")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrgSettingsController_reset",
                path_params={"key": key},
            ),
            self._config.max_retries,
        )

    async def list_preferences(self) -> UserPreferencesDto:
        """
        List the caller's preferences.

        **Requires:** ``users:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "UserPreferencesController_list",
            ),
            self._config.max_retries,
        )
        return UserPreferencesDto.model_validate(raw)

    async def set_preference(self, key: str, input: UserPreferenceInput) -> SettingValueResponseDto:
        """
        Set one of the caller's preferences.

        **Requires:** ``preferences:write``

        Args:
            input: Request body; see :class:`UserPreferenceInput`.
        """
        validate_id(key, name="key")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "UserPreferencesController_set",
                path_params={"key": key},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SettingValueResponseDto.model_validate(raw)

    async def reset_preference(self, key: str) -> None:
        """
        Reset one of the caller's preferences to the system default.

        **Requires:** ``preferences:write``
        """
        validate_id(key, name="key")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "UserPreferencesController_reset",
                path_params={"key": key},
            ),
            self._config.max_retries,
        )

    async def add_group_member(self, group_id: str, user_id: str) -> MutateMemberGroupResponseDto:
        """
        Add a Clerk user to a member group.

        Adds the Clerk user to the group; a user already in it is left as is. The user id is
        validated against the live Clerk org roster — an unknown id returns 400. Requires
        ``users:write``.

        **Requires:** ``users:write``
        """
        validate_id(group_id, name="group_id")
        validate_id(user_id, name="user_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "MemberGroupsController_addMember",
                path_params={"groupId": group_id, "userId": user_id},
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    async def remove_group_member(
        self,
        group_id: str,
        user_id: str,
    ) -> MutateMemberGroupResponseDto:
        """
        Remove a Clerk user from a member group.

        Removes the Clerk user from the group. Idempotent — a no-op for a user not in the group.
        Requires ``users:write``.

        **Requires:** ``users:write``
        """
        validate_id(group_id, name="group_id")
        validate_id(user_id, name="user_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "MemberGroupsController_removeMember",
                path_params={"groupId": group_id, "userId": user_id},
            ),
            self._config.max_retries,
        )
        return MutateMemberGroupResponseDto.model_validate(raw)

    async def list_scope_tenants(
        self,
        *,
        search: Optional[str] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> ScopeTenantPageDto:
        """
        List active scope tenants, values and columns.

        **Requires:** ``security:read``

        Args:
            search: Search by part of the tenant name.
            page_size: Number of rows to return. Defaults to 25.
            page_token: Continue from nextPageToken.
        """
        query: dict = {}
        if search is not None:
            query["search"] = search
        if page_size is not None:
            query["pageSize"] = page_size
        if page_token is not None:
            query["pageToken"] = page_token
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeTenantsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return ScopeTenantPageDto.model_validate(raw)

    async def list_scope_tenant_options(
        self,
        scope_id: Union[int, str],
        *,
        search: Optional[str] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
        view: Optional[str] = None,
        thread_id: Optional[str] = None,
    ) -> ScopeTenantOptionsDto:
        """
        List tenant choices for a scope without custom cell values.

        A required scope needs a tenant when starting a chat. Supply threadId to recover boundTenant
        for an existing chat. The draft view requires management access to the scope.

        **Requires:** one of ``scopes:invoke``

        Args:
            scope_id: Numeric scope id.
            search: Search by part of the tenant name.
            page_size: Number of rows to return. Defaults to 25.
            page_token: Continue from nextPageToken.
            view: Draft requires scope management access.
            thread_id: Conversation thread ID to recover the locked selection. Requires thread
                access.
        """
        validate_id(scope_id, name="scope_id")
        query: dict = {}
        if search is not None:
            query["search"] = search
        if page_size is not None:
            query["pageSize"] = page_size
        if page_token is not None:
            query["pageToken"] = page_token
        if view is not None:
            query["view"] = view
        if thread_id is not None:
            query["threadId"] = thread_id
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeTenantsController_options",
                path_params={"id": scope_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ScopeTenantOptionsDto.model_validate(raw)

    async def save_scope_tenant(self, input: SaveScopeTenantDto) -> ScopeTenantWriteResultDto:
        """
        Create, edit or archive a scope tenant.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`SaveScopeTenantDto`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeTenantsController_save",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeTenantWriteResultDto.model_validate(raw)

    async def save_scope_tenant_column(
        self,
        input: ScopeTenantColumnDto,
    ) -> ScopeTenantWriteResultDto:
        """
        Define, relabel, reorder or archive a tenant column.

        **Requires:** ``security:write``

        Args:
            input: Request body; see :class:`ScopeTenantColumnDto`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopeTenantsController_saveColumn",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ScopeTenantWriteResultDto.model_validate(raw)
