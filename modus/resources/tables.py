"""Save and query managed tables with Context item access."""

from .._generated.resources.consumption.tables import (
    _AsyncTablesResourceBase,
    _TablesResourceBase,
)


class TablesResource(_TablesResourceBase):
    """Create, find, query and export managed tables."""


class AsyncTablesResource(_AsyncTablesResourceBase):
    """Create, find, query and export managed tables asynchronously."""
