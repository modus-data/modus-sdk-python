"""Manage sensitivity classifications and access."""
from modus._generated.resources.management.security import (
    _AsyncSecurityResourceBase,
    _SecurityResourceBase,
)


class SecurityResource(_SecurityResourceBase):
    """Manage sensitivity classifications and access."""

class AsyncSecurityResource(_AsyncSecurityResourceBase):
    """Manage sensitivity classifications and access asynchronously."""
