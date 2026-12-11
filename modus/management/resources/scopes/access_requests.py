"""Request scope access and review requests as the scope owner."""

from modus._generated.resources.management.scopes.access_requests import (
    _AsyncScopesAccessRequestsResourceBase,
    _ScopesAccessRequestsResourceBase,
)


class ScopeAccessRequestsResource(_ScopesAccessRequestsResourceBase):
    """Synchronous access requests for one scope."""


class AsyncScopeAccessRequestsResource(_AsyncScopesAccessRequestsResourceBase):
    """Asynchronous access requests for one scope.

    Example:
        >>> from modus.management import AsyncModusManagement
        >>> from modus.management.types import CreateScopeAccessRequest, ResolveScopeAccessRequest
        >>> async with AsyncModusManagement() as mgmt:
        ...     requests = mgmt.scopes.access_requests(42)
        ...     submitted = await requests.create(CreateScopeAccessRequest(permission="use"))
        ...     state = await requests.get()
        ...     print(state.request.status)

    The current owner can review and resolve requests using their own client:

    Example:
        >>> requests = owner_mgmt.scopes.access_requests(42)
        >>> page = await requests.list()
        >>> for request in page.items:
        ...     if request.status == "pending":
        ...         await requests.resolve(str(request.id), ResolveScopeAccessRequest(status="granted", permission="use"))

    Granting immediately adds individual access on any scope and preserves existing group access.
    """
