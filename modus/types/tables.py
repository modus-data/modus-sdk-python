"""Managed-table requests and responses."""

from .._generated.models import (
    CreateManagedTableDto,
    DownloadManagedTableDto,
    ExecuteManagedTableDto,
    ExportManagedTableDto,
    ManagedTableDownloadResponseDto,
    ManagedTableDto,
    ManagedTableExportResponseDto,
    ManagedTableQueryResponseDto,
    ReadManagedTableDto,
)

CreateManagedTable = CreateManagedTableDto
DownloadManagedTable = DownloadManagedTableDto
ExecuteManagedTable = ExecuteManagedTableDto
ExportManagedTable = ExportManagedTableDto
ManagedTable = ManagedTableDto
ManagedTableDownload = ManagedTableDownloadResponseDto
ManagedTableExport = ManagedTableExportResponseDto
ManagedTableQueryResult = ManagedTableQueryResponseDto
ReadManagedTable = ReadManagedTableDto
