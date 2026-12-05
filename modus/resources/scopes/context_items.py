"""Read and change context through a scope's enabled context actions."""

from modus._generated.resources.consumption.scopes.context_items import (
    _AsyncScopesContextItemsResourceBase,
    _ScopesContextItemsResourceBase,
)


class ScopeContextItemsResource(_ScopesContextItemsResourceBase):
    """Context item operations enabled by a scope and authorized for the caller."""


class AsyncScopeContextItemsResource(_AsyncScopesContextItemsResourceBase):
    """Context item operations authorized for the caller (async)."""
