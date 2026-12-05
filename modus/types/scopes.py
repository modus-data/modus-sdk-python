"""Scope read types — re-exported from OpenAPI DTOs."""

from __future__ import annotations

from .._generated.models import (
    AccessConfigDto,
    CachedDescriptionDto,
    ConversationFileDownloadDto,
    ConversationFilesResponseDto,
    DiscoverRequestDto,
    DiscoverResponseDto,
    GeneratedDescriptionDto,
    GenerateDescriptionRequestDto,
    ListMcpConnectionsResponseDto,
    ListSkillVariationsResponseDto,
    McpConnectionDetailDto,
    McpConnectionDto,
    McpExposureCatalogEntryDto,
    McpExposureCatalogRequestDto,
    McpExposureCatalogResponseDto,
    RenameConversationRequestDto,
    RenameConversationResponseDto,
    ResourceLifecycleStatus,
    RouteScopeRequestDto,
    RouteScopeResponseDto,
    ScopeDto,
    ScopeGoalOptionsDto,
    SearchConversationsResponseDto,
    SelectableCallTargetDto,
    SkillVariationDto,
    TestSaveRequestDto,
    ThreadUploadContentUrlDto,
    ThreadUploadFileNameDto,
    ThreadUploadResultDto,
    ThreadUploadUrlDto,
    ThreadUploadUrlResponseDto,
)

Scope = ScopeDto
ScopeStatus = ResourceLifecycleStatus
ScopeVariation = SkillVariationDto
# Deprecated product name. Prefer Scope.
Skill = ScopeDto

__all__ = [
    "AccessConfigDto",
    "ScopeGoalOptionsDto",
    "ListSkillVariationsResponseDto",
    "SelectableCallTargetDto",
    "DiscoverRequestDto",
    "DiscoverResponseDto",
    "TestSaveRequestDto",
    "McpConnectionDto",
    "McpConnectionDetailDto",
    "ListMcpConnectionsResponseDto",
    "CachedDescriptionDto",
    "GenerateDescriptionRequestDto",
    "GeneratedDescriptionDto",
    "RouteScopeRequestDto",
    "RouteScopeResponseDto",
    "SearchConversationsResponseDto",
    "RenameConversationRequestDto",
    "RenameConversationResponseDto",
    "ConversationFilesResponseDto",
    "ConversationFileDownloadDto",
    "ThreadUploadUrlDto",
    "ThreadUploadUrlResponseDto",
    "ThreadUploadFileNameDto",
    "ThreadUploadResultDto",
    "ThreadUploadContentUrlDto",

    "McpExposureCatalogEntryDto",
    "McpExposureCatalogRequestDto",
    "McpExposureCatalogResponseDto",
    "Scope",
    "ScopeDto",
    "ScopeStatus",
    "ScopeVariation",
    "Skill",
]
