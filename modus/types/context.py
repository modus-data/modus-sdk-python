"""Context types — re-exported from OpenAPI DTOs."""

from __future__ import annotations

from typing import List, Optional, TypedDict

from .._generated.models import (
    ContextItemAccessDto,
    ContextItemAccessResponseDto,
    ContextItemAncestorDto,
    ContextItemDto,
    ContextItemGroupPermissionDto,
    ContextItemMutationDto,
    ContextItemSharedUserDto,
    ContextItemSharePermission,
    ContextItemVisibility,
    CreateCustomContextItemDto,
    CreateCustomContextItemRelationDto,
    CreatedContextItemResponseDto,
    CreateScopeCustomContentDto,
    CreateScopeUserContentDto,
    CustomAttributeDto,
    CustomContextItemKind,
    DeleteContextItemResponseDto,
    LookupContextItemRowDto,
    MoveContextItemResponseDto,
    QueryContextItemsRequestDto,
    QueryContextItemsResponseDto,
    ScopeContextItemDto,
    ScopeContextItemMutationDto,
    UpdateCustomContextItemDto,
    UpdateScopeContextItemDto,
)

ContextItemMutation = ContextItemMutationDto
ScopeContextItem = ScopeContextItemDto
ScopeContextItemMutation = ScopeContextItemMutationDto
CreateScopeUserContent = CreateScopeUserContentDto
CreateScopeCustomContent = CreateScopeCustomContentDto
UpdateScopeContextItem = UpdateScopeContextItemDto
ContextItem = ContextItemDto
ContextItemAncestor = ContextItemAncestorDto
ContextItemLookupRow = LookupContextItemRowDto
ContextItemsQuery = QueryContextItemsRequestDto
ContextItemsQueryResult = QueryContextItemsResponseDto
ContextItemDeletion = DeleteContextItemResponseDto
ContextItemMove = MoveContextItemResponseDto
ContextItemAccess = ContextItemAccessDto
ContextItemAccessUpdate = ContextItemAccessResponseDto
ContextItemGroupPermission = ContextItemGroupPermissionDto
ContextItemSharedUser = ContextItemSharedUserDto


class CreatedContextItem(CreatedContextItemResponseDto):
    """Create response; ``uid`` names the created item, as on list and get."""


class CreatedCustomContextItem(TypedDict):
    """``custom_items.create`` result: the API's response, plus ``uid``."""

    contextItemId: str
    uid: str
    """Same value as ``contextItemId``: prefer it in new code (list/get parity)."""
    contextType: str
    dataPath: List[str]
    title: Optional[str]


class UpdatedCustomContextItem(TypedDict):
    """``custom_items.update`` result."""

    uid: str


# OpenAPI context_type is a string; keep a loose alias for annotations in user code.
ContextType = str

__all__ = [
    "ScopeContextItem",
    "ScopeContextItemMutation",
    "CreateScopeUserContent",
    "CreateScopeCustomContent",
    "UpdateScopeContextItem",

    "ContextItem",
    "ContextItemAccess",
    "ContextItemAccessUpdate",
    "ContextItemGroupPermission",
    "ContextItemSharedUser",
    "ContextItemSharePermission",
    "ContextItemVisibility",
    "ContextItemAncestor",
    "ContextItemAncestorDto",
    "ContextItemDeletion",
    "ContextItemMutation",
    "ContextItemMove",
    "ContextItemDto",
    "ContextItemLookupRow",
    "ContextItemsQuery",
    "ContextItemsQueryResult",
    "ContextType",
    "CreateCustomContextItemDto",
    "CreateCustomContextItemRelationDto",
    "CreatedContextItem",
    "CreatedCustomContextItem",
    "CustomAttributeDto",
    "CustomContextItemKind",
    "LookupContextItemRowDto",
    "UpdateCustomContextItemDto",
    "UpdatedCustomContextItem",
]
