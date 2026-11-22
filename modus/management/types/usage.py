"""Usage reporting types (re-exported from ListUsageResponseDto)."""

from modus._generated.models import (
    ListUsageResponseDto,
    ListUsageUsersResponseDto,
    UsageBucketDto,
    UsageEntityDto,
    UsageEntityStatus,
    UsageTotalsDto,
    UsageUserDto,
)

UsageBucket = UsageBucketDto
UsageEntity = UsageEntityDto
UsageTotals = UsageTotalsDto
UsageReport = ListUsageResponseDto
UsageUser = UsageUserDto
UsageUsersReport = ListUsageUsersResponseDto

__all__ = [
    "UsageBucket",
    "UsageEntity",
    "UsageEntityStatus",
    "UsageTotals",
    "UsageReport",
    "UsageUser",
    "UsageUsersReport",
]
