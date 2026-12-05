"""Context resource — knowledge base management (modus.management)."""

from __future__ import annotations

from typing import List, Optional

from modus._config import ModusConfig
from modus._generated.models import (
    CreateLinkDto,
    CreateNoteDto,
    CreateSavedQueryDto,
)
from modus._generated.resources.management.context.artifact_comments import (
    _AsyncContextArtifactCommentsResourceBase,
    _ContextArtifactCommentsResourceBase,
)
from modus._generated.resources.management.context.artifacts import (
    _AsyncContextArtifactsResourceBase,
    _ContextArtifactsResourceBase,
)
from modus._generated.resources.management.context.dashboard_alerts import (
    _AsyncContextDashboardAlertsResourceBase,
    _ContextDashboardAlertsResourceBase,
)
from modus._generated.resources.management.context.graph import (
    _AsyncContextGraphResourceBase,
    _ContextGraphResourceBase,
)
from modus._generated.resources.management.context.item_actions import (
    _AsyncContextItemActionsResourceBase,
    _ContextItemActionsResourceBase,
)
from modus._generated.resources.management.context.org_learnings import (
    _AsyncContextOrgLearningsResourceBase,
    _ContextOrgLearningsResourceBase,
)
from modus._generated.resources.management.context.reporting import (
    _AsyncContextReportingResourceBase,
    _ContextReportingResourceBase,
)
from modus._generated.resources.management.context.suggestions import (
    _AsyncContextSuggestionsResourceBase,
    _ContextSuggestionsResourceBase,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry

from ...._exceptions import ValidationError
from ...types.context import ContextItem, CreatedContextItem, UserFeedback
from ._content_merge import (
    async_resolve_existing_content,
    async_update_with_merged_content,
    merge_link_content,
    merge_note_content,
    merge_saved_query_content,
    resolve_existing_content,
    update_with_merged_content,
)
from .custom_items import AsyncCustomContextItemsResource, CustomContextItemsResource
from .dashboards import AsyncDashboardsResource, DashboardsResource
from .files import AsyncContextFilesResource, ContextFilesResource
from .items import AsyncContextItemsResource, ContextItemsResource


class ContextItemActionsResource(_ContextItemActionsResourceBase):
    """Create and patch typed context content, or delete an authorized context tree."""


class AsyncContextItemActionsResource(_AsyncContextItemActionsResourceBase):
    """Manage typed context content asynchronously."""


class ContextSuggestionsResource(_ContextSuggestionsResourceBase):
    """Review context suggestions visible to the caller."""


class AsyncContextSuggestionsResource(_AsyncContextSuggestionsResourceBase):
    """Review context suggestions asynchronously."""


class ContextArtifactsResource(_ContextArtifactsResourceBase):
    """Manage artifact drafts, folders, publications, and versions."""


class AsyncContextArtifactsResource(_AsyncContextArtifactsResourceBase):
    """Manage artifact drafts, folders, publications, and versions."""


class ContextArtifactCommentsResource(_ContextArtifactCommentsResourceBase):
    """List and manage artifact comment threads."""


class AsyncContextArtifactCommentsResource(_AsyncContextArtifactCommentsResourceBase):
    """List and manage artifact comment threads."""


class ContextDashboardAlertsResource(_ContextDashboardAlertsResourceBase):
    """Configure and manage published dashboard alerts."""


class AsyncContextDashboardAlertsResource(_AsyncContextDashboardAlertsResourceBase):
    """Configure and manage published dashboard alerts."""


class ContextGraphResource(_ContextGraphResourceBase):
    """Read the Context graph and its node relations."""


class AsyncContextGraphResource(_AsyncContextGraphResourceBase):
    """Read the Context graph and its node relations."""


class ContextOrgLearningsResource(_ContextOrgLearningsResourceBase):
    """List and manage organization learnings."""


class AsyncContextOrgLearningsResource(_AsyncContextOrgLearningsResourceBase):
    """List and manage organization learnings."""


class ContextReportingResource(_ContextReportingResourceBase):
    """Read Context reports and manage coverage refreshes."""


class AsyncContextReportingResource(_AsyncContextReportingResourceBase):
    """Read Context reports and manage coverage refreshes."""


class ContextResource:
    """
    Full knowledge base access for modus.management.ModusManagement.

    mgmt.context.items.list()               → Page[ContextItem]
    mgmt.context.items.list(connection_ids=["files"], parent_uids=[]) → Files root
    mgmt.context.items.get(uid)             → ContextItem
    mgmt.context.items.update(uid, ...)     → ContextItem
    mgmt.context.items.delete(uid)          → ContextItemDeletion
    mgmt.context.items.move(uid, destination_folder_uid=...) → ContextItemMove
    mgmt.context.create_note(title, content)              → CreatedContextItem
    mgmt.context.update_note(uid, title=..., body=...)    → ContextItem
    mgmt.context.create_saved_query(name, query, ...)     → CreatedContextItem
    mgmt.context.update_saved_query(uid, name=..., ...)   → ContextItem
    mgmt.context.create_link(url, ...)                    → CreatedContextItem
    mgmt.context.update_link(uid, title=..., url=...)     → ContextItem
    mgmt.context.files.upload(path)                       → FileUpload
    mgmt.context.files.upload_dir(dir_path)                → UploadDirResult
    mgmt.context.dashboards.elements(dashboard_id).list()  → DashboardElementsList
    mgmt.context.dashboards.update_layout(dashboard_id, ...) → Dashboard
    """

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config
        self.item_actions = ContextItemActionsResource(http, config)
        self.items = ContextItemsResource(http, config)
        self.custom_items = CustomContextItemsResource(http, config)
        self.files = ContextFilesResource(http, config)
        self.suggestions = ContextSuggestionsResource(http, config)
        self.dashboards = DashboardsResource(http, config)
        self.artifacts = ContextArtifactsResource(http, config)
        self.artifact_comments = ContextArtifactCommentsResource(http, config)
        self.dashboard_alerts = ContextDashboardAlertsResource(http, config)
        self.graph = ContextGraphResource(http, config)
        self.org_learnings = ContextOrgLearningsResource(http, config)
        self.reporting = ContextReportingResource(http, config)

    def _create(self, operation_id: str, payload: dict) -> CreatedContextItem:
        data = with_retry(
            lambda: invoke_operation(
                self._http, operation_id, json_body=payload
            ),
            self._config.max_retries,
        )
        return CreatedContextItem.model_validate(data)

    def create_note(self, title: str, content: str) -> CreatedContextItem:
        """Add a free-form text note to the Modus knowledge base.

        Args:
            title:   Display title for the note.
            content: Markdown body text.

        Returns:
            Created item with its new ``uid``.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> created = mgmt.context.create_note("Runbook", "# Steps\\n1. Check logs")
            >>> created.uid
        """
        body = CreateNoteDto(title=title, content=content)
        return self._create(
            "ContextCreatorsController_createNote",
            body.model_dump(by_alias=True, exclude_none=True),
        )

    def update_note(
        self,
        uid: str,
        *,
        title: str,
        body: str,
        existing: ContextItem | None = None,
        description: Optional[str] = None,
        user_feedback: UserFeedback | str | None = None,
        topics: Optional[List[str]] = None,
    ) -> ContextItem:
        """Update a note's title and markdown body.

        Preserves server-owned fields (``noteId``, ``s3Key``, …) on the
        existing ``content`` blob. Pass ``existing`` to skip a GET when you
        already have the item from a list call.

        Args:
            uid: Context item uid.
            title: New display title.
            body: New markdown body.
            existing: Optional already-fetched item (skips a GET).
            description: Optional item description override.
            user_feedback: Optional feedback label or enum.
            topics: Optional topic tags.

        Returns:
            The updated ``ContextItem``.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> item = mgmt.context.update_note(
            ...     "PLACEHOLDER_UID",
            ...     title="Runbook",
            ...     body="# Steps\\n1. Check logs\\n2. Escalate",
            ... )
            >>> item.uid
        """
        content = resolve_existing_content(
            self.items, uid, context_type="note", existing=existing
        )
        merged = merge_note_content(content, title=title, body=body)
        return update_with_merged_content(
            self.items,
            uid,
            context_type="note",
            merged_content=merged,
            existing=existing,
            description=description,
            user_feedback=user_feedback,
            topics=topics,
        )

    def create_saved_query(
        self, name: str, query: Optional[str] = None, *, connection_id: str,
        description: Optional[str] = None, path: Optional[List[str]] = None,
    ) -> CreatedContextItem:
        """Save a SQL query to the Modus knowledge base.

        Args:
            name:          Display name for the saved query.
            query:         SQL text (optional at create if you set it later).
            connection_id: Data connection the query runs against.
            description:   Optional human-readable description.
            path:          Optional hierarchical path segments for organisation.

        Returns:
            Created item with its new ``uid``.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> created = mgmt.context.create_saved_query(
            ...     "Monthly ARR",
            ...     query="select * from arr_monthly",
            ...     connection_id="conn_warehouse",
            ... )
            >>> created.uid
        """
        body = CreateSavedQueryDto(
            name=name,
            query=query,
            connection_id=connection_id,
            description=description,
            path=path,
        )
        return self._create(
            "ContextCreatorsController_createSavedQuery",
            body.model_dump(by_alias=True, exclude_none=True),
        )

    def update_saved_query(
        self,
        uid: str,
        *,
        name: str,
        query: str,
        connection_id: Optional[str] = None,
        path: Optional[List[str]] = None,
        existing: ContextItem | None = None,
        description: Optional[str] = None,
        user_feedback: UserFeedback | str | None = None,
        topics: Optional[List[str]] = None,
    ) -> ContextItem:
        """Update a saved query's name, SQL, and optional connection metadata.

        Args:
            uid: Context item uid.
            name: Display name for the saved query.
            query: SQL text.
            connection_id: Optional data connection id override.
            path: Optional hierarchical path segments.
            existing: Optional already-fetched item (skips a GET).
            description: Optional item description override.
            user_feedback: Optional feedback label or enum.
            topics: Optional topic tags.

        Returns:
            The updated ``ContextItem``.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> item = mgmt.context.update_saved_query(
            ...     "PLACEHOLDER_UID",
            ...     name="Monthly ARR",
            ...     query="select sum(amount) from arr_monthly",
            ... )
            >>> item.uid
        """
        content = resolve_existing_content(
            self.items, uid, context_type="saved_query", existing=existing
        )
        merged = merge_saved_query_content(
            content,
            name=name,
            query=query,
            connection_id=connection_id,
            path=path,
        )
        return update_with_merged_content(
            self.items,
            uid,
            context_type="saved_query",
            merged_content=merged,
            existing=existing,
            description=description,
            user_feedback=user_feedback,
            topics=topics,
        )

    def create_link(
        self, url: str, *, title: Optional[str] = None,
        is_crawl: Optional[bool] = None, page_limit: Optional[int] = None,
    ) -> CreatedContextItem:
        """Add a URL to the Modus knowledge base.

        Args:
            url:        Link target URL.
            title:      Optional display title.
            is_crawl:   When ``True``, fetch and index page content.
            page_limit: Maximum pages to crawl when ``is_crawl`` is ``True``.

        Returns:
            Created item with its new ``uid``.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> created = mgmt.context.create_link(
            ...     "https://docs.example.com/runbook",
            ...     title="Ops runbook",
            ... )
            >>> created.uid
        """
        body = CreateLinkDto(
            url=url,
            title=title,
            is_crawl=is_crawl,
            page_limit=page_limit,
        )
        return self._create(
            "ContextCreatorsController_createLink",
            body.model_dump(by_alias=True, exclude_none=True),
        )

    def update_link(
        self,
        uid: str,
        *,
        title: Optional[str] = None,
        url: Optional[str] = None,
        existing: ContextItem | None = None,
        description: Optional[str] = None,
        user_feedback: UserFeedback | str | None = None,
        topics: Optional[List[str]] = None,
    ) -> ContextItem:
        """Update link metadata on an existing item.

        Merges ``title`` and/or ``url`` into the stored ``content`` blob.
        Does not re-fetch or re-crawl the URL.

        Args:
            uid: Context item uid.
            title: Optional new display title.
            url: Optional new link URL.
            existing: Optional already-fetched item (skips a GET).
            description: Optional item description override.
            user_feedback: Optional feedback label or enum.
            topics: Optional topic tags.

        Returns:
            The updated ``ContextItem``.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> item = mgmt.context.update_link(
            ...     "PLACEHOLDER_UID",
            ...     title="Ops runbook (2025)",
            ... )
            >>> item.uid
        """
        if title is None and url is None and description is None and user_feedback is None and topics is None:
            raise ValidationError("Provide at least one field to update.")
        if title is None and url is None:
            return self.items.update(
                uid,
                description=description,
                user_feedback=user_feedback,
                topics=topics,
            )
        content = resolve_existing_content(
            self.items, uid, context_type="link", existing=existing
        )
        merged = merge_link_content(content, title=title, url=url)
        return update_with_merged_content(
            self.items,
            uid,
            context_type="link",
            merged_content=merged,
            existing=existing,
            description=description,
            user_feedback=user_feedback,
            topics=topics,
        )


class AsyncContextResource:
    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config
        self.item_actions = AsyncContextItemActionsResource(http, config)
        self.items = AsyncContextItemsResource(http, config)
        self.custom_items = AsyncCustomContextItemsResource(http, config)
        self.files = AsyncContextFilesResource(http, config)
        self.suggestions = AsyncContextSuggestionsResource(http, config)
        self.dashboards = AsyncDashboardsResource(http, config)
        self.artifacts = AsyncContextArtifactsResource(http, config)
        self.artifact_comments = AsyncContextArtifactCommentsResource(http, config)
        self.dashboard_alerts = AsyncContextDashboardAlertsResource(http, config)
        self.graph = AsyncContextGraphResource(http, config)
        self.org_learnings = AsyncContextOrgLearningsResource(http, config)
        self.reporting = AsyncContextReportingResource(http, config)

    async def _create(self, operation_id: str, payload: dict) -> CreatedContextItem:
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http, operation_id, json_body=payload
            ),
            self._config.max_retries,
        )
        return CreatedContextItem.model_validate(data)

    async def create_note(self, title: str, content: str) -> CreatedContextItem:
        """Add a free-form text note to the Modus knowledge base."""
        body = CreateNoteDto(title=title, content=content)
        return await self._create(
            "ContextCreatorsController_createNote",
            body.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_note(
        self,
        uid: str,
        *,
        title: str,
        body: str,
        existing: ContextItem | None = None,
        description: Optional[str] = None,
        user_feedback: UserFeedback | str | None = None,
        topics: Optional[List[str]] = None,
    ) -> ContextItem:
        """Update a note's title and markdown body."""
        content = await async_resolve_existing_content(
            self.items, uid, context_type="note", existing=existing
        )
        merged = merge_note_content(content, title=title, body=body)
        return await async_update_with_merged_content(
            self.items,
            uid,
            context_type="note",
            merged_content=merged,
            existing=existing,
            description=description,
            user_feedback=user_feedback,
            topics=topics,
        )

    async def create_saved_query(
        self, name: str, query: Optional[str] = None, *, connection_id: str,
        description: Optional[str] = None, path: Optional[List[str]] = None,
    ) -> CreatedContextItem:
        """Save a SQL query to the Modus knowledge base. See the sync ``create_saved_query`` for argument details."""
        body = CreateSavedQueryDto(
            name=name,
            query=query,
            connection_id=connection_id,
            description=description,
            path=path,
        )
        return await self._create(
            "ContextCreatorsController_createSavedQuery",
            body.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_saved_query(
        self,
        uid: str,
        *,
        name: str,
        query: str,
        connection_id: Optional[str] = None,
        path: Optional[List[str]] = None,
        existing: ContextItem | None = None,
        description: Optional[str] = None,
        user_feedback: UserFeedback | str | None = None,
        topics: Optional[List[str]] = None,
    ) -> ContextItem:
        """Update a saved query's name, SQL, and optional connection metadata."""
        content = await async_resolve_existing_content(
            self.items, uid, context_type="saved_query", existing=existing
        )
        merged = merge_saved_query_content(
            content,
            name=name,
            query=query,
            connection_id=connection_id,
            path=path,
        )
        return await async_update_with_merged_content(
            self.items,
            uid,
            context_type="saved_query",
            merged_content=merged,
            existing=existing,
            description=description,
            user_feedback=user_feedback,
            topics=topics,
        )

    async def create_link(
        self, url: str, *, title: Optional[str] = None,
        is_crawl: Optional[bool] = None, page_limit: Optional[int] = None,
    ) -> CreatedContextItem:
        """Add a URL to the Modus knowledge base. See the sync ``create_link`` for argument details."""
        body = CreateLinkDto(
            url=url,
            title=title,
            is_crawl=is_crawl,
            page_limit=page_limit,
        )
        return await self._create(
            "ContextCreatorsController_createLink",
            body.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_link(
        self,
        uid: str,
        *,
        title: Optional[str] = None,
        url: Optional[str] = None,
        existing: ContextItem | None = None,
        description: Optional[str] = None,
        user_feedback: UserFeedback | str | None = None,
        topics: Optional[List[str]] = None,
    ) -> ContextItem:
        """Update link metadata on an existing item."""
        if title is None and url is None and description is None and user_feedback is None and topics is None:
            raise ValidationError("Provide at least one field to update.")
        if title is None and url is None:
            return await self.items.update(
                uid,
                description=description,
                user_feedback=user_feedback,
                topics=topics,
            )
        content = await async_resolve_existing_content(
            self.items, uid, context_type="link", existing=existing
        )
        merged = merge_link_content(content, title=title, url=url)
        return await async_update_with_merged_content(
            self.items,
            uid,
            context_type="link",
            merged_content=merged,
            existing=existing,
            description=description,
            user_feedback=user_feedback,
            topics=topics,
        )
