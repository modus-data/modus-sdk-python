# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import List as _List
from typing import Optional, Union

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types.context_operations import (
    ArtifactDirectoryResponse,
    ArtifactDraftResponse,
    ArtifactEditionSavedResponse,
    ArtifactFolderResponse,
    ArtifactPublishedResponse,
    ArtifactReportDownloadResponse,
    ArtifactRestoredResponse,
    ArtifactTitleResponse,
    ArtifactVersionDownloadResponse,
    ArtifactVersionResponse,
    CreateArtifactFolder,
    CreateDocumentDraft,
    PlaceArtifact,
    PublishArtifact,
    PublishedArtifactDownload,
    PublishedArtifactListResponse,
    RenameDocument,
    SaveArtifactEdition,
    SavedArtifactResponse,
    SavedReportLookupResponse,
    SaveGeneratedReport,
    VersionPin,
)


class _ContextArtifactsResourceBase:
    """Generated base for the management ``context.artifacts`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page: Optional[int] = None,
        search: Optional[str] = None,
        folder_id: Optional[str] = None,
        kind: Optional[str] = None,
        selected_id: Optional[str] = None,
        selected_kind: Optional[str] = None,
    ) -> ArtifactDirectoryResponse:
        """
        List artifacts and folders.

        **Requires:** ``context:read``

        Example:
            >>> mgmt.context.artifacts.list()
        """
        query: dict = {}
        if page is not None:
            query["page"] = page
        if search is not None:
            query["search"] = search
        if folder_id is not None:
            query["folderId"] = folder_id
        if kind is not None:
            query["kind"] = kind
        if selected_id is not None:
            query["selectedId"] = selected_id
        if selected_kind is not None:
            query["selectedKind"] = selected_kind
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return ArtifactDirectoryResponse.model_validate(raw)

    def get_download(
        self,
        id: str,
        *,
        view: Optional[str] = None,
        include_source_files: Optional[bool] = None,
    ) -> ArtifactReportDownloadResponse:
        """
        Get an artifact download URL.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.
            view: Artifact edition to download.
            include_source_files: Include the source files needed to reopen the working edition.
                Requires manage access to the artifact.

        Example:
            >>> mgmt.context.artifacts.get_download('ARTIFACT_ID', view='draft', include_source_files=True)
        """
        validate_id(id, name="id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        if include_source_files is not None:
            query["includeSourceFiles"] = include_source_files
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_download",
                path_params={"id": id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ArtifactReportDownloadResponse.model_validate(raw)

    def find_saved_report(self, input: SaveGeneratedReport) -> SavedReportLookupResponse:
        """
        Find a report saved from a conversation.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`SaveGeneratedReport`.

        Example:
            >>> from modus.management.types.context_operations import SaveGeneratedReport

        Example:
            >>> mgmt.context.artifacts.find_saved_report(SaveGeneratedReport.model_validate({"threadId": "thread-id", "filePath": "reports/weekly.html"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_findSavedReport",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedReportLookupResponse.model_validate(raw)

    def save_report(self, input: SaveGeneratedReport) -> SavedArtifactResponse:
        """
        Save a report from a conversation.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`SaveGeneratedReport`.

        Example:
            >>> from modus.management.types.context_operations import SaveGeneratedReport

        Example:
            >>> mgmt.context.artifacts.save_report(SaveGeneratedReport.model_validate({"threadId": "thread-id", "filePath": "reports/weekly.html"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_saveReport",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedArtifactResponse.model_validate(raw)

    def create_draft(self, input: CreateDocumentDraft) -> ArtifactDraftResponse:
        """
        Create an artifact draft.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`CreateDocumentDraft`.

        Example:
            >>> from modus.management.types.context_operations import CreateDocumentDraft

        Example:
            >>> mgmt.context.artifacts.create_draft(CreateDocumentDraft.model_validate({"requestId": "65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba", "kind": "report"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_createDraft",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactDraftResponse.model_validate(raw)

    def rename(self, id: str, input: RenameDocument) -> ArtifactTitleResponse:
        """
        Rename an artifact.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`RenameDocument`.

        Example:
            >>> from modus.management.types.context_operations import RenameDocument

        Example:
            >>> mgmt.context.artifacts.rename("ID", RenameDocument.model_validate({"title": "title", "expectedTitle": "expected-title"}))
        """
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_rename",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactTitleResponse.model_validate(raw)

    def set_version_pin(self, kind: str, id: str, input: VersionPin) -> None:
        """
        Set or clear an artifact version pin.

        **Requires:** ``context:write``

        Args:
            kind: Artifact kind.
            id: Artifact ID.
            input: Request body; see :class:`VersionPin`.

        Example:
            >>> from modus.management.types.context_operations import VersionPin

        Example:
            >>> mgmt.context.artifacts.set_version_pin("dashboard", "ID", VersionPin.model_validate({"versionId": "65fe8d02-3bb0-41d4-980a-10dc9ebbc6ba", "name": None}))
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_setVersionPin",
                path_params={"kind": kind, "id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    def list_versions(self, id: str) -> _List[ArtifactVersionResponse]:
        """
        List artifact versions.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.

        Example:
            >>> mgmt.context.artifacts.list_versions("ID")
        """
        validate_id(id, name="id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_versions",
                path_params={"id": id},
            ),
            self._config.max_retries,
        )
        return [ArtifactVersionResponse.model_validate(item) for item in raw]

    def get_version_download(self, id: str, version_id: str) -> ArtifactVersionDownloadResponse:
        """
        Get an artifact version download URL.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.
            version_id: Artifact version ID.

        Example:
            >>> mgmt.context.artifacts.get_version_download("ID", "VERSION_ID")
        """
        validate_id(id, name="id")
        validate_id(version_id, name="version_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_versionDownload",
                path_params={"id": id, "versionId": version_id},
            ),
            self._config.max_retries,
        )
        return ArtifactVersionDownloadResponse.model_validate(raw)

    def restore_version(
        self,
        id: str,
        version_id: str,
        input: PublishArtifact,
    ) -> ArtifactRestoredResponse:
        """
        Restore an artifact version.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            version_id: Artifact version ID.
            input: Request body; see :class:`PublishArtifact`.

        Example:
            >>> from modus.management.types.context_operations import PublishArtifact

        Example:
            >>> mgmt.context.artifacts.restore_version("ID", "VERSION_ID", PublishArtifact.model_validate({"expectedRevision": "expected-revision", "expectedTitle": "expected-title"}))
        """
        validate_id(id, name="id")
        validate_id(version_id, name="version_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_restore",
                path_params={"id": id, "versionId": version_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactRestoredResponse.model_validate(raw)

    def publish(self, id: str, input: PublishArtifact) -> ArtifactPublishedResponse:
        """
        Publish an artifact.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`PublishArtifact`.

        Example:
            >>> from modus.management.types.context_operations import PublishArtifact

        Example:
            >>> mgmt.context.artifacts.publish("ID", PublishArtifact.model_validate({"expectedRevision": "expected-revision", "expectedTitle": "expected-title"}))
        """
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_publish",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactPublishedResponse.model_validate(raw)

    def save_edition(self, id: str, input: SaveArtifactEdition) -> ArtifactEditionSavedResponse:
        """
        Save an artifact edition from a conversation.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`SaveArtifactEdition`.

        Example:
            >>> from modus.management.types.context_operations import SaveArtifactEdition

        Example:
            >>> mgmt.context.artifacts.save_edition("ID", SaveArtifactEdition.model_validate({"threadId": "thread-id", "filePath": "reports/weekly.html", "previewSha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "expectedRevision": "expected-revision"}))
        """
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_saveEdition",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactEditionSavedResponse.model_validate(raw)

    def move(self, kind: str, id: str, input: PlaceArtifact) -> None:
        """
        Move an artifact to a folder.

        **Requires:** ``context:write``

        Args:
            kind: Artifact kind.
            id: Artifact ID.
            input: Request body; see :class:`PlaceArtifact`.

        Example:
            >>> from modus.management.types.context_operations import PlaceArtifact

        Example:
            >>> mgmt.context.artifacts.move("dashboard", "ID", PlaceArtifact.model_validate({"folderId": "00000000-0000-4000-a000-000000000001"}))
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_place",
                path_params={"kind": kind, "id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    def create_folder(self, input: CreateArtifactFolder) -> ArtifactFolderResponse:
        """
        Create an artifact folder.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`CreateArtifactFolder`.

        Example:
            >>> from modus.management.types.context_operations import CreateArtifactFolder

        Example:
            >>> mgmt.context.artifacts.create_folder(CreateArtifactFolder.model_validate({"name": "Weekly report"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_createFolder",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactFolderResponse.model_validate(raw)

    def delete_folder(self, folder_id: str) -> None:
        """
        Delete an artifact folder.

        **Requires:** ``context:write``

        Args:
            folder_id: Artifact folder ID.

        Example:
            >>> mgmt.context.artifacts.delete_folder("FOLDER_ID")
        """
        validate_id(folder_id, name="folder_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_deleteFolder",
                path_params={"folderId": folder_id},
            ),
            self._config.max_retries,
        )

    def delete(self, kind: str, id: str) -> None:
        """
        Delete an artifact.

        **Requires:** ``context:write``

        Args:
            kind: Artifact kind.
            id: Artifact ID.

        Example:
            >>> mgmt.context.artifacts.delete("dashboard", "ID")
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ArtifactsController_delete",
                path_params={"kind": kind, "id": id},
            ),
            self._config.max_retries,
        )

    def get_published_file(self, name: str) -> PublishedArtifactDownload:
        """
        Get a published file.

        Returns a published artifact by name. Access is limited to users who can use the scope that
        published the file.

        **Requires:** ``scopes:read``

        Args:
            name: Published display name.

        Example:
            >>> mgmt.context.artifacts.get_published_file("NAME")
        """
        validate_id(name, name="name")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "PublishedArtifactsController_get",
                path_params={"name": name},
            ),
            self._config.max_retries,
        )
        return PublishedArtifactDownload.model_validate(raw)

    def list_scope_published_files(
        self,
        scope_id: Union[int, str],
    ) -> PublishedArtifactListResponse:
        """
        List published files for a scope.

        Returns published artifacts owned by the given scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.

        Example:
            >>> mgmt.context.artifacts.list_scope_published_files(42)
        """
        validate_id(scope_id, name="scope_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopePublishedArtifactsController_list",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return PublishedArtifactListResponse.model_validate(raw)

    def unpublish_scope_file(self, scope_id: Union[int, str], name: str) -> None:
        """
        Unpublish a file for a scope.

        Removes a published artifact by name for the given scope.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            name: Published display name.

        Example:
            >>> mgmt.context.artifacts.unpublish_scope_file(42, "NAME")
        """
        validate_id(scope_id, name="scope_id")
        validate_id(name, name="name")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "ScopePublishedArtifactsController_unpublish",
                path_params={"id": scope_id, "name": name},
            ),
            self._config.max_retries,
        )


class _AsyncContextArtifactsResourceBase:
    """Generated base for the management ``context.artifacts`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page: Optional[int] = None,
        search: Optional[str] = None,
        folder_id: Optional[str] = None,
        kind: Optional[str] = None,
        selected_id: Optional[str] = None,
        selected_kind: Optional[str] = None,
    ) -> ArtifactDirectoryResponse:
        """
        List artifacts and folders.

        **Requires:** ``context:read``
        """
        query: dict = {}
        if page is not None:
            query["page"] = page
        if search is not None:
            query["search"] = search
        if folder_id is not None:
            query["folderId"] = folder_id
        if kind is not None:
            query["kind"] = kind
        if selected_id is not None:
            query["selectedId"] = selected_id
        if selected_kind is not None:
            query["selectedKind"] = selected_kind
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return ArtifactDirectoryResponse.model_validate(raw)

    async def get_download(
        self,
        id: str,
        *,
        view: Optional[str] = None,
        include_source_files: Optional[bool] = None,
    ) -> ArtifactReportDownloadResponse:
        """
        Get an artifact download URL.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.
            view: Artifact edition to download.
            include_source_files: Include the source files needed to reopen the working edition.
                Requires manage access to the artifact.
        """
        validate_id(id, name="id")
        query: dict = {}
        if view is not None:
            query["view"] = view
        if include_source_files is not None:
            query["includeSourceFiles"] = include_source_files
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_download",
                path_params={"id": id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ArtifactReportDownloadResponse.model_validate(raw)

    async def find_saved_report(self, input: SaveGeneratedReport) -> SavedReportLookupResponse:
        """
        Find a report saved from a conversation.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`SaveGeneratedReport`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_findSavedReport",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedReportLookupResponse.model_validate(raw)

    async def save_report(self, input: SaveGeneratedReport) -> SavedArtifactResponse:
        """
        Save a report from a conversation.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`SaveGeneratedReport`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_saveReport",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return SavedArtifactResponse.model_validate(raw)

    async def create_draft(self, input: CreateDocumentDraft) -> ArtifactDraftResponse:
        """
        Create an artifact draft.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`CreateDocumentDraft`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_createDraft",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactDraftResponse.model_validate(raw)

    async def rename(self, id: str, input: RenameDocument) -> ArtifactTitleResponse:
        """
        Rename an artifact.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`RenameDocument`.
        """
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_rename",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactTitleResponse.model_validate(raw)

    async def set_version_pin(self, kind: str, id: str, input: VersionPin) -> None:
        """
        Set or clear an artifact version pin.

        **Requires:** ``context:write``

        Args:
            kind: Artifact kind.
            id: Artifact ID.
            input: Request body; see :class:`VersionPin`.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=False, exclude_unset=True)
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_setVersionPin",
                path_params={"kind": kind, "id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    async def list_versions(self, id: str) -> _List[ArtifactVersionResponse]:
        """
        List artifact versions.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.
        """
        validate_id(id, name="id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_versions",
                path_params={"id": id},
            ),
            self._config.max_retries,
        )
        return [ArtifactVersionResponse.model_validate(item) for item in raw]

    async def get_version_download(
        self,
        id: str,
        version_id: str,
    ) -> ArtifactVersionDownloadResponse:
        """
        Get an artifact version download URL.

        **Requires:** ``context:read``

        Args:
            id: Artifact ID.
            version_id: Artifact version ID.
        """
        validate_id(id, name="id")
        validate_id(version_id, name="version_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_versionDownload",
                path_params={"id": id, "versionId": version_id},
            ),
            self._config.max_retries,
        )
        return ArtifactVersionDownloadResponse.model_validate(raw)

    async def restore_version(
        self,
        id: str,
        version_id: str,
        input: PublishArtifact,
    ) -> ArtifactRestoredResponse:
        """
        Restore an artifact version.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            version_id: Artifact version ID.
            input: Request body; see :class:`PublishArtifact`.
        """
        validate_id(id, name="id")
        validate_id(version_id, name="version_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_restore",
                path_params={"id": id, "versionId": version_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactRestoredResponse.model_validate(raw)

    async def publish(self, id: str, input: PublishArtifact) -> ArtifactPublishedResponse:
        """
        Publish an artifact.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`PublishArtifact`.
        """
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_publish",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactPublishedResponse.model_validate(raw)

    async def save_edition(
        self,
        id: str,
        input: SaveArtifactEdition,
    ) -> ArtifactEditionSavedResponse:
        """
        Save an artifact edition from a conversation.

        **Requires:** ``context:write``

        Args:
            id: Artifact ID.
            input: Request body; see :class:`SaveArtifactEdition`.
        """
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_saveEdition",
                path_params={"id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactEditionSavedResponse.model_validate(raw)

    async def move(self, kind: str, id: str, input: PlaceArtifact) -> None:
        """
        Move an artifact to a folder.

        **Requires:** ``context:write``

        Args:
            kind: Artifact kind.
            id: Artifact ID.
            input: Request body; see :class:`PlaceArtifact`.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_place",
                path_params={"kind": kind, "id": id},
                json_body=body,
            ),
            self._config.max_retries,
        )

    async def create_folder(self, input: CreateArtifactFolder) -> ArtifactFolderResponse:
        """
        Create an artifact folder.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`CreateArtifactFolder`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_createFolder",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ArtifactFolderResponse.model_validate(raw)

    async def delete_folder(self, folder_id: str) -> None:
        """
        Delete an artifact folder.

        **Requires:** ``context:write``

        Args:
            folder_id: Artifact folder ID.
        """
        validate_id(folder_id, name="folder_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_deleteFolder",
                path_params={"folderId": folder_id},
            ),
            self._config.max_retries,
        )

    async def delete(self, kind: str, id: str) -> None:
        """
        Delete an artifact.

        **Requires:** ``context:write``

        Args:
            kind: Artifact kind.
            id: Artifact ID.
        """
        validate_id(kind, name="kind")
        validate_id(id, name="id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ArtifactsController_delete",
                path_params={"kind": kind, "id": id},
            ),
            self._config.max_retries,
        )

    async def get_published_file(self, name: str) -> PublishedArtifactDownload:
        """
        Get a published file.

        Returns a published artifact by name. Access is limited to users who can use the scope that
        published the file.

        **Requires:** ``scopes:read``

        Args:
            name: Published display name.
        """
        validate_id(name, name="name")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "PublishedArtifactsController_get",
                path_params={"name": name},
            ),
            self._config.max_retries,
        )
        return PublishedArtifactDownload.model_validate(raw)

    async def list_scope_published_files(
        self,
        scope_id: Union[int, str],
    ) -> PublishedArtifactListResponse:
        """
        List published files for a scope.

        Returns published artifacts owned by the given scope.

        **Requires:** ``scopes:read``

        Args:
            scope_id: Numeric scope id.
        """
        validate_id(scope_id, name="scope_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopePublishedArtifactsController_list",
                path_params={"id": scope_id},
            ),
            self._config.max_retries,
        )
        return PublishedArtifactListResponse.model_validate(raw)

    async def unpublish_scope_file(self, scope_id: Union[int, str], name: str) -> None:
        """
        Unpublish a file for a scope.

        Removes a published artifact by name for the given scope.

        **Requires:** ``scopes:write``

        Args:
            scope_id: Numeric scope id.
            name: Published display name.
        """
        validate_id(scope_id, name="scope_id")
        validate_id(name, name="name")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ScopePublishedArtifactsController_unpublish",
                path_params={"id": scope_id, "name": name},
            ),
            self._config.max_retries,
        )
