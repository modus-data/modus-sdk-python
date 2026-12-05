import httpx
import respx
from modus.management import ModusManagement
from modus.management.types import AuditEvent

BASE_URL = "https://api.example.test"
EVENT = {
    "id": "ev_1",
    "occurredAt": "2026-11-30T12:00:00Z",
    "action": "scopes.deploy",
    "actor": {"type": "user", "id": "u_1", "name": "Jane"},
    "outcome": "failure",
    "reason": "permission_denied",
    "context": {},
}


def test_list_and_count_send_outcome() -> None:
    with respx.mock() as mock:
        listing = mock.get(BASE_URL + "/api/v1/audit-events").mock(
            return_value=httpx.Response(200, json={"auditEvents": [EVENT]})
        )
        counting = mock.get(BASE_URL + "/api/v1/audit-events/count").mock(
            return_value=httpx.Response(200, json={"count": 1, "exportLimit": 10})
        )
        with ModusManagement(api_key="modus_test_outcome", base_url=BASE_URL) as client:
            page = client.audit_events.list(outcome=["failure"])
            client.audit_events.count(outcome=["failure"], from_="2026-11-30T00:00:00Z", to="2026-12-01T00:00:00Z")
        assert listing.calls[0].request.url.params.get_list("outcome") == ["failure"]
        assert counting.calls[0].request.url.params.get_list("outcome") == ["failure"]
        assert page.items[0].outcome == "failure"
        assert page.items[0].reason == "permission_denied"


def test_audit_event_model_exposes_outcome_and_reason() -> None:
    event = AuditEvent.model_validate(EVENT)
    assert (event.outcome, event.reason) == ("failure", "permission_denied")
