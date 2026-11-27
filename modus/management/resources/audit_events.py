"""Audit events resource: who did what and when in your organization."""

from __future__ import annotations

from modus._generated.resources.management.audit_events import (
    _AsyncAuditEventsResourceBase,
    _AuditEventsResourceBase,
)


class AuditEventsResource(_AuditEventsResourceBase):
    """Read the audit log. Requires an owner or admin API key."""


class AsyncAuditEventsResource(_AsyncAuditEventsResourceBase):
    """Read the audit log (async). Requires an owner or admin API key."""
