"""Audit event types."""

from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

_CONFIG = ConfigDict(alias_generator=to_camel, populate_by_name=True, extra="ignore")


class AuditActor(BaseModel):
    """Who performed an action."""

    model_config = _CONFIG

    type: Literal["user", "service_account"]
    id: str
    name: str


class AuditContext(BaseModel):
    """Where and how an action happened; every field is present only when known."""

    model_config = _CONFIG

    ip: Optional[str] = None
    user_agent: Optional[str] = None
    request_id: Optional[str] = None
    client: Optional[str] = None
    route: Optional[str] = None


class AuditEvent(BaseModel):
    """One recorded action in your organization."""

    model_config = _CONFIG

    id: str
    occurred_at: str
    action: str
    resource: Optional[str] = None
    actor: AuditActor
    outcome: Literal["success", "failure"]
    reason: Optional[Literal["permission_denied", "credential_expired", "credential_revoked"]] = None
    context: AuditContext


AuditEventOrder = Literal["occurredAt asc", "occurredAt desc"]
