# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id
from modus.management.types.context_operations import (
    CreateOrgLearning,
    ListOrgLearningsResponse,
    OrgLearningUidResponse,
    UpdateOrgLearning,
)


class _ContextOrgLearningsResourceBase:
    """Generated base for the management ``context.orgLearnings`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> ListOrgLearningsResponse:
        """
        List organization learnings.

        **Requires:** ``context:read``

        Args:
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            page_size: Max items per page. Defaults to 25. Must be between 1 and 200.

        Example:
            >>> mgmt.context.org_learnings.list()
        """
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrgLearningsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListOrgLearningsResponse.model_validate(raw)

    def create(self, input: CreateOrgLearning) -> OrgLearningUidResponse:
        """
        Create an organization learning.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`CreateOrgLearning`.

        Example:
            >>> from modus.management.types.context_operations import CreateOrgLearning

        Example:
            >>> mgmt.context.org_learnings.create(CreateOrgLearning.model_validate({"learningType": "glossary", "text": "text"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrgLearningsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return OrgLearningUidResponse.model_validate(raw)

    def update(self, uid: str, input: UpdateOrgLearning) -> OrgLearningUidResponse:
        """
        Update an organization learning.

        **Requires:** ``context:write``

        Args:
            uid: Organization learning ID.
            input: Request body; see :class:`UpdateOrgLearning`.

        Example:
            >>> from modus.management.types.context_operations import UpdateOrgLearning

        Example:
            >>> mgmt.context.org_learnings.update("UID", UpdateOrgLearning.model_validate({}))
        """
        validate_id(uid, name="uid")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrgLearningsController_update",
                path_params={"uid": uid},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return OrgLearningUidResponse.model_validate(raw)

    def delete(self, uid: str) -> OrgLearningUidResponse:
        """
        Delete an organization learning.

        **Requires:** ``context:write``

        Args:
            uid: Organization learning ID.

        Example:
            >>> mgmt.context.org_learnings.delete("UID")
        """
        validate_id(uid, name="uid")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "OrgLearningsController_retire",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return OrgLearningUidResponse.model_validate(raw)


class _AsyncContextOrgLearningsResourceBase:
    """Generated base for the management ``context.orgLearnings`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> ListOrgLearningsResponse:
        """
        List organization learnings.

        **Requires:** ``context:read``

        Args:
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            page_size: Max items per page. Defaults to 25. Must be between 1 and 200.
        """
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrgLearningsController_list",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListOrgLearningsResponse.model_validate(raw)

    async def create(self, input: CreateOrgLearning) -> OrgLearningUidResponse:
        """
        Create an organization learning.

        **Requires:** ``context:write``

        Args:
            input: Request body; see :class:`CreateOrgLearning`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrgLearningsController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return OrgLearningUidResponse.model_validate(raw)

    async def update(self, uid: str, input: UpdateOrgLearning) -> OrgLearningUidResponse:
        """
        Update an organization learning.

        **Requires:** ``context:write``

        Args:
            uid: Organization learning ID.
            input: Request body; see :class:`UpdateOrgLearning`.
        """
        validate_id(uid, name="uid")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrgLearningsController_update",
                path_params={"uid": uid},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return OrgLearningUidResponse.model_validate(raw)

    async def delete(self, uid: str) -> OrgLearningUidResponse:
        """
        Delete an organization learning.

        **Requires:** ``context:write``

        Args:
            uid: Organization learning ID.
        """
        validate_id(uid, name="uid")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "OrgLearningsController_retire",
                path_params={"uid": uid},
            ),
            self._config.max_retries,
        )
        return OrgLearningUidResponse.model_validate(raw)
