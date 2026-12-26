"""Request and response types for Context management operations."""

from ..._generated import models as _models

ArtifactCommentCountsResponse = _models.ArtifactCommentCountsResponseDto
ArtifactCommentThreadIdResponse = _models.ArtifactCommentThreadIdResponseDto
ArtifactCommentThreadResponse = _models.ArtifactCommentThreadResponseDto
ArtifactDirectoryResponse = _models.ArtifactDirectoryResponseDto
ArtifactDraftResponse = _models.ArtifactDraftResponseDto
ArtifactEditionSavedResponse = _models.ArtifactEditionSavedResponseDto
ArtifactFolderResponse = _models.ArtifactFolderResponseDto
ArtifactPublishedResponse = _models.ArtifactPublishedResponseDto
ArtifactReportDownloadResponse = _models.ArtifactReportDownloadResponseDto
ArtifactRestoredResponse = _models.ArtifactRestoredResponseDto
ArtifactTitleResponse = _models.ArtifactTitleResponseDto
ArtifactVersionDownloadResponse = _models.ArtifactVersionDownloadResponseDto
ArtifactVersionResponse = _models.ArtifactVersionResponseDto
BatchGetContextItemsRequest = _models.BatchGetContextItemsRequestDto
BatchGetContextItemsResponse = _models.BatchGetContextItemsResponseDto
ClearConnectionErrors = _models.ClearConnectionErrorsDto
ClearContextItemErrors = _models.ClearContextItemErrorsDto
ClearItemErrorsResponse = _models.ClearItemErrorsResponseDto
ContextGraphNodeRelationsResponse = _models.ContextGraphNodeRelationsResponseDto
ContextGraphScopeAnchor = _models.ContextGraphScopeAnchorDto
ContextGraphScopeRequest = _models.ContextGraphScopeRequestDto
ContextGraphScopeResponse = _models.ContextGraphScopeResponseDto
ContextGraphCypherRequest = _models.ContextGraphCypherRequestDto
ContextGraphCypherResponse = _models.ContextGraphCypherResponseDto
ContextGraphViewResponse = _models.ContextGraphViewResponseDto
CoverageNodeItemsResponse = _models.CoverageNodeItemsResponseDto
CoverageRefreshResponse = _models.CoverageRefreshResponseDto
CoverageReportsResponse = _models.CoverageReportsResponseDto
CreateArtifactFolder = _models.CreateArtifactFolderDto
CreateDashboardAlert = _models.CreateDashboardAlertDto
CreateDocumentDraft = _models.CreateDocumentDraftDto
CreateOrgLearning = _models.CreateOrgLearningDto
DashboardAlertRecipientOptionResponse = _models.DashboardAlertRecipientOptionResponseDto
DashboardAlertResponse = _models.DashboardAlertResponseDto
DashboardExecutionCancelledResponse = _models.DashboardExecutionCancelledResponseDto
DashboardFilterOptionsResponse = _models.DashboardFilterOptionsResponseDto
DashboardHistoryEntryResponse = _models.DashboardHistoryEntryResponseDto
DashboardSummaryResponse = _models.DashboardSummaryResponseDto
DashboardTileExecutionResponse = _models.DashboardTileExecutionResponseDto
DataAssetsResponse = _models.DataAssetsResponseDto
EditCountsResponse = _models.EditCountsResponseDto
EmailDashboard = _models.EmailDashboardDto
ExecuteDashboardFilterOptions = _models.ExecuteDashboardFilterOptionsDto
ExecuteDashboardTile = _models.ExecuteDashboardTileDto
FilterCountsResponse = _models.FilterCountsResponseDto
ImagePreviewResponse = _models.ImagePreviewResponseDto
ListContextItemsResponse = _models.ListContextItemsResponseDto
ListDashboardAlertsResponse = _models.ListDashboardAlertsResponseDto
ListOrgLearningsResponse = _models.ListOrgLearningsResponseDto
Message = _models.MessageDto
NewActivityResponse = _models.NewActivityResponseDto
NewThread = _models.NewThreadDto
OrgLearningUidResponse = _models.OrgLearningUidResponseDto
PlaceArtifact = _models.PlaceArtifactDto
PublishArtifact = _models.PublishArtifactDto
PublishedArtifactDownload = _models.PublishedArtifactDownloadDto
PublishedArtifactListResponse = _models.PublishedArtifactListResponseDto
RawObjectResponse = _models.RawObjectResponseDto
RenameDocument = _models.RenameDocumentDto
RequestRescanBody = _models.RequestRescanBodyDto
RescanRequestedResponse = _models.RescanOperationResponseDto
RescanStatusResponse = _models.RescanStatusResponseDto
SaveArtifactEdition = _models.SaveArtifactEditionDto
SaveGeneratedReport = _models.SaveGeneratedReportDto
SavedArtifactResponse = _models.SavedArtifactResponseDto
SavedReportLookupResponse = _models.SavedReportLookupResponseDto
SearchContextEntitiesRequest = _models.SearchContextEntitiesRequestDto
SearchContextEntitiesResponse = _models.SearchContextEntitiesResponseDto
SearchContextItemsRequest = _models.SearchContextItemsRequestDto
TimeQuantilesResponse = _models.TimeQuantilesResponseDto
UpdateDashboardAlert = _models.UpdateDashboardAlertDto
UpdateOrgLearning = _models.UpdateOrgLearningDto
UpdateThread = _models.UpdateThreadDto
UsageTopResponse = _models.UsageTopResponseDto
VersionPin = _models.VersionPinDto

CustomDeletionResult = _models.CustomDeletionResultDto
BatchUpdateCustomItems = _models.BatchUpdateCustomItemsDto
BatchUpdatedCustomItems = _models.BatchUpdatedCustomItemsDto
DeleteCustomRelations = _models.DeleteCustomRelationsDto
DeletedCustomRelations = _models.DeletedCustomRelationsDto
PruneCustomCollection = _models.PruneCustomCollectionDto
DeleteCustomUids = _models.DeleteCustomUidsDto
MoveCustomItem = _models.MoveCustomItemDto
MovedCustomItems = _models.MovedCustomItemsDto

__all__ = [
    'CustomDeletionResult',
    'BatchUpdateCustomItems',
    'BatchUpdatedCustomItems',
    'DeleteCustomRelations',
    'DeletedCustomRelations',
    'PruneCustomCollection',
    'DeleteCustomUids',
    'MoveCustomItem',
    'MovedCustomItems',
    'ArtifactCommentCountsResponse',
    'ArtifactCommentThreadIdResponse',
    'ArtifactCommentThreadResponse',
    'ArtifactDirectoryResponse',
    'ArtifactDraftResponse',
    'ArtifactEditionSavedResponse',
    'ArtifactFolderResponse',
    'ArtifactPublishedResponse',
    'ArtifactReportDownloadResponse',
    'ArtifactRestoredResponse',
    'ArtifactTitleResponse',
    'ArtifactVersionDownloadResponse',
    'ArtifactVersionResponse',
    'BatchGetContextItemsRequest',
    'BatchGetContextItemsResponse',
    'ClearConnectionErrors',
    'ClearContextItemErrors',
    'ClearItemErrorsResponse',
    'ContextGraphNodeRelationsResponse',
    'ContextGraphViewResponse',
    'ContextGraphScopeAnchor',
    'ContextGraphScopeRequest',
    'ContextGraphScopeResponse',
    'ContextGraphCypherRequest',
    'ContextGraphCypherResponse',
    'CoverageNodeItemsResponse',
    'CoverageRefreshResponse',
    'CoverageReportsResponse',
    'CreateArtifactFolder',
    'CreateDashboardAlert',
    'CreateDocumentDraft',
    'CreateOrgLearning',
    'DashboardAlertRecipientOptionResponse',
    'DashboardAlertResponse',
    'DashboardExecutionCancelledResponse',
    'DashboardFilterOptionsResponse',
    'DashboardHistoryEntryResponse',
    'DashboardSummaryResponse',
    'DashboardTileExecutionResponse',
    'DataAssetsResponse',
    'EditCountsResponse',
    'EmailDashboard',
    'ExecuteDashboardFilterOptions',
    'ExecuteDashboardTile',
    'FilterCountsResponse',
    'ImagePreviewResponse',
    'ListContextItemsResponse',
    'ListDashboardAlertsResponse',
    'ListOrgLearningsResponse',
    'Message',
    'NewActivityResponse',
    'NewThread',
    'OrgLearningUidResponse',
    'PlaceArtifact',
    'PublishArtifact',
    'PublishedArtifactDownload',
    'PublishedArtifactListResponse',
    'RawObjectResponse',
    'RenameDocument',
    'RequestRescanBody',
    'RescanRequestedResponse',
    'RescanStatusResponse',
    'SaveArtifactEdition',
    'SaveGeneratedReport',
    'SavedArtifactResponse',
    'SavedReportLookupResponse',
    'SearchContextEntitiesRequest',
    'SearchContextEntitiesResponse',
    'SearchContextItemsRequest',
    'TimeQuantilesResponse',
    'UpdateDashboardAlert',
    'UpdateOrgLearning',
    'UpdateThread',
    'UsageTopResponse',
    'VersionPin',
]
