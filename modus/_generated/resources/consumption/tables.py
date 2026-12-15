# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Union

from modus._config import ModusConfig
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.types.pagination import AsyncPage, Page
from modus.types.tables import (
    CreateManagedTable,
    DownloadManagedTable,
    ExecuteManagedTable,
    ExportManagedTable,
    ManagedTable,
    ManagedTableDownload,
    ManagedTableExport,
    ManagedTableQueryResult,
    ReadManagedTable,
)


class _TablesResourceBase:
    """Generated base for the consumption ``tables`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    def list(
        self,
        *,
        page_size: int = 30,
        page_token: Optional[str] = None,
        scope_id: Optional[int] = None,
    ) -> Page[ManagedTable]:
        """
        List managed tables.

        Lists managed tables you can view. A supplied scope must allow the list action.

        **Requires:** ``context:read``

        Args:
            page_size: Items per page. Defaults to 30.
            page_token: Opaque next-page token from the previous response.
            scope_id: Numeric ID of the published scope whose tool settings apply.

        Returns:
            A page of tables.

        Example:
            page = client.tables.list(scope_id=21, page_size=20)
            print(page.items)
        """
        validate_page_size(page_size, max_page_size=100)
        return self._list_page(page_size, page_token, scope_id)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        scope_id: Optional[int],
    ) -> Page[ManagedTable]:
        params = aip_list_params(page_size, page_token)
        if scope_id is not None:
            params["scopeId"] = scope_id
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                "ManagedTablesController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "tables",
            ManagedTable.model_validate,
            lambda cur: self._list_page(page_size, cur, scope_id),
        )

    def create(self, input: CreateManagedTable) -> ManagedTable:
        """
        Create a managed table.

        Creates an empty managed table owned by the caller with Context item access. The scope must
        allow creation.

        **Requires:** ``context:write``, ``scopes:invoke``

        Args:
            input: Request body; see :class:`CreateManagedTable`.

        Example:
            >>> from modus.types.tables import CreateManagedTable
            >>> result = client.tables.create(CreateManagedTable.model_validate({"scopeId": 21, "name": "Renewals", "sql": "CREATE TABLE renewals (customer VARCHAR NOT NULL, renewal DATE)"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ManagedTablesController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTable.model_validate(raw)

    def read(self, table_id: Union[int, str], input: ReadManagedTable) -> ManagedTableQueryResult:
        """
        Read a managed table.

        Runs a read-only SELECT against a managed table and any named join inputs the caller can
        read. Returns bounded results and the committed revisions queried.

        **Requires:** one of ``context:read``

        Args:
            table_id: The table ID returned by create or list.
            input: Request body; see :class:`ReadManagedTable`.

        Example:
            >>> from modus.types.tables import ReadManagedTable
            >>> result = client.tables.read("23f43a5b-3836-4e9b-aa71-64ea501b6523", ReadManagedTable.model_validate({"scopeId": 21, "sql": "SELECT customer, renewal FROM renewals LIMIT 20"}))
        """
        validate_id(table_id, name="table_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ManagedTablesController_read",
                path_params={"tableId": table_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableQueryResult.model_validate(raw)

    def execute(
        self,
        table_id: Union[int, str],
        input: ExecuteManagedTable,
    ) -> ManagedTableQueryResult:
        """
        Execute SQL on a managed table.

        Runs an atomic SQL batch on one table with Manage access. Supply the revision and operation
        ID for row or schema edits, and read the latest revision before retrying an HTTP 409
        conflict.

        **Requires:** ``scopes:invoke`` and one of ``context:write``

        Args:
            table_id: The table ID returned by create or list.
            input: Request body; see :class:`ExecuteManagedTable`.

        Example:
            >>> from modus.types.tables import ExecuteManagedTable
            >>> result = client.tables.execute("23f43a5b-3836-4e9b-aa71-64ea501b6523", ExecuteManagedTable.model_validate({"scopeId": 21, "sql": "INSERT INTO renewals VALUES ('acme', '2027-01-15')", "operationId": "renewals-load", "expectedRevision": 1}))
        """
        validate_id(table_id, name="table_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ManagedTablesController_execute",
                path_params={"tableId": table_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableQueryResult.model_validate(raw)

    def prepare_export(self, input: ExportManagedTable) -> ManagedTableExport:
        """
        Prepare a managed table CSV export.

        Pins the current readable revision and returns an opaque handle. Redeem it at the table’s
        download endpoint with the same scope and caller.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`ExportManagedTable`.

        Example:
            >>> from modus.types.tables import ExportManagedTable
            >>> result = client.tables.prepare_export(ExportManagedTable.model_validate({"scopeId": 21, "tableId": "23f43a5b-3836-4e9b-aa71-64ea501b6523"}))
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ManagedTablesController_export",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableExport.model_validate(raw)

    def redeem_download(
        self,
        table_id: Union[int, str],
        input: DownloadManagedTable,
    ) -> ManagedTableDownload:
        """
        Download a managed table export.

        Redeems an unexpired handle using the same access as the export. Returns inline CSV or a
        short-lived download URL for a file-backed revision.

        **Requires:** one of ``context:read``

        Args:
            table_id: The table ID returned by create or list.
            input: Request body; see :class:`DownloadManagedTable`.

        Example:
            >>> from modus.types.tables import DownloadManagedTable
            >>> result = client.tables.redeem_download("23f43a5b-3836-4e9b-aa71-64ea501b6523", DownloadManagedTable.model_validate({"scopeId": 21, "handle": "export-handle"}))
        """
        validate_id(table_id, name="table_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "ManagedTablesController_download",
                path_params={"tableId": table_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableDownload.model_validate(raw)


class _AsyncTablesResourceBase:
    """Generated base for the consumption ``tables`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig) -> None:
        self._http = http
        self._config = config

    async def list(
        self,
        *,
        page_size: int = 30,
        page_token: Optional[str] = None,
        scope_id: Optional[int] = None,
    ) -> AsyncPage[ManagedTable]:
        """
        List managed tables.

        Lists managed tables you can view. A supplied scope must allow the list action.

        **Requires:** ``context:read``

        Args:
            page_size: Items per page. Defaults to 30.
            page_token: Opaque next-page token from the previous response.
            scope_id: Numeric ID of the published scope whose tool settings apply.

        Returns:
            A page of tables.
        """
        validate_page_size(page_size, max_page_size=100)
        return await self._list_page(page_size, page_token, scope_id)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        scope_id: Optional[int],
    ) -> AsyncPage[ManagedTable]:
        params = aip_list_params(page_size, page_token)
        if scope_id is not None:
            params["scopeId"] = scope_id
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ManagedTablesController_list",
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "tables",
            ManagedTable.model_validate,
            lambda cur: self._list_page(page_size, cur, scope_id),
        )

    async def create(self, input: CreateManagedTable) -> ManagedTable:
        """
        Create a managed table.

        Creates an empty managed table owned by the caller with Context item access. The scope must
        allow creation.

        **Requires:** ``context:write``, ``scopes:invoke``

        Args:
            input: Request body; see :class:`CreateManagedTable`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ManagedTablesController_create",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTable.model_validate(raw)

    async def read(
        self,
        table_id: Union[int, str],
        input: ReadManagedTable,
    ) -> ManagedTableQueryResult:
        """
        Read a managed table.

        Runs a read-only SELECT against a managed table and any named join inputs the caller can
        read. Returns bounded results and the committed revisions queried.

        **Requires:** one of ``context:read``

        Args:
            table_id: The table ID returned by create or list.
            input: Request body; see :class:`ReadManagedTable`.
        """
        validate_id(table_id, name="table_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ManagedTablesController_read",
                path_params={"tableId": table_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableQueryResult.model_validate(raw)

    async def execute(
        self,
        table_id: Union[int, str],
        input: ExecuteManagedTable,
    ) -> ManagedTableQueryResult:
        """
        Execute SQL on a managed table.

        Runs an atomic SQL batch on one table with Manage access. Supply the revision and operation
        ID for row or schema edits, and read the latest revision before retrying an HTTP 409
        conflict.

        **Requires:** ``scopes:invoke`` and one of ``context:write``

        Args:
            table_id: The table ID returned by create or list.
            input: Request body; see :class:`ExecuteManagedTable`.
        """
        validate_id(table_id, name="table_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ManagedTablesController_execute",
                path_params={"tableId": table_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableQueryResult.model_validate(raw)

    async def prepare_export(self, input: ExportManagedTable) -> ManagedTableExport:
        """
        Prepare a managed table CSV export.

        Pins the current readable revision and returns an opaque handle. Redeem it at the table’s
        download endpoint with the same scope and caller.

        **Requires:** ``context:read``

        Args:
            input: Request body; see :class:`ExportManagedTable`.
        """
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ManagedTablesController_export",
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableExport.model_validate(raw)

    async def redeem_download(
        self,
        table_id: Union[int, str],
        input: DownloadManagedTable,
    ) -> ManagedTableDownload:
        """
        Download a managed table export.

        Redeems an unexpired handle using the same access as the export. Returns inline CSV or a
        short-lived download URL for a file-backed revision.

        **Requires:** one of ``context:read``

        Args:
            table_id: The table ID returned by create or list.
            input: Request body; see :class:`DownloadManagedTable`.
        """
        validate_id(table_id, name="table_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "ManagedTablesController_download",
                path_params={"tableId": table_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ManagedTableDownload.model_validate(raw)
