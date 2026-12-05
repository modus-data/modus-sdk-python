"""Dashboard document, version, access, element and layout types — re-exported from API DTOs."""

from __future__ import annotations

from .._generated.models import (
    CreatedDashboardElementResponseDto,
    DashboardAccessDto,
    DashboardDefinitionDto,
    DashboardDraftSnapshotDto,
    DashboardDto,
    DashboardElementDto,
    DashboardElementKind,
    DashboardElementLayoutDto,
    DashboardElementPatchDto,
    DashboardElementResponseDto,
    DashboardElementsListResponseDto,
    DashboardElementSummaryDto,
    DashboardGroupPermissionDto,
    DashboardLayoutElementDto,
    DashboardSharedUserDto,
    DashboardSharePermission,
    DashboardTabDto,
    DashboardVersionDto,
    DashboardVersionKind,
    DashboardView,
    DashboardVisibility,
    PublishDashboardResponseDto,
)

Dashboard = DashboardDto
DashboardAccess = DashboardAccessDto
DashboardDefinition = DashboardDefinitionDto
DashboardDraftSnapshot = DashboardDraftSnapshotDto
DashboardElement = DashboardElementDto
DashboardElementLayout = DashboardElementLayoutDto
DashboardElementPatch = DashboardElementPatchDto
DashboardElementResult = DashboardElementResponseDto
CreatedDashboardElement = CreatedDashboardElementResponseDto
DashboardElementsList = DashboardElementsListResponseDto
DashboardElementSummary = DashboardElementSummaryDto
DashboardGroupPermission = DashboardGroupPermissionDto
DashboardLayoutElement = DashboardLayoutElementDto
DashboardTab = DashboardTabDto
DashboardPublishResult = PublishDashboardResponseDto
DashboardSharedUser = DashboardSharedUserDto
DashboardVersion = DashboardVersionDto

__all__ = [
    "Dashboard",
    "DashboardAccess",
    "DashboardDefinition",
    "DashboardDraftSnapshot",
    "DashboardElement",
    "DashboardElementKind",
    "DashboardElementLayout",
    "DashboardElementPatch",
    "DashboardElementResult",
    "CreatedDashboardElement",
    "DashboardElementSummary",
    "DashboardElementsList",
    "DashboardGroupPermission",
    "DashboardLayoutElement",
    "DashboardTab",
    "DashboardPublishResult",
    "DashboardSharePermission",
    "DashboardSharedUser",
    "DashboardVersion",
    "DashboardVersionKind",
    "DashboardView",
    "DashboardVisibility",
]
