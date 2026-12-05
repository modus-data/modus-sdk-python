"""Configure directory sync and manage its synced groups."""
from modus._generated.resources.management.directory_sync import (
    _AsyncDirectorySyncResourceBase,
    _DirectorySyncResourceBase,
)


class DirectorySyncResource(_DirectorySyncResourceBase):
    """Configure directory sync and manage its synced groups."""

class AsyncDirectorySyncResource(_AsyncDirectorySyncResourceBase):
    """Configure directory sync and manage its synced groups asynchronously."""
