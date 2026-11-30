import json

import httpx
import pytest
import respx
from modus._generated.models import ExportAuditEventsDto
from modus.management import AsyncModusManagement, ModusManagement


@pytest.mark.asyncio
@pytest.mark.parametrize("format_,content", [("csv", 'action,actor\r\nedit,"Jane, Editor"\r\n'), ("json", '[ {"action":"edit"} ]\n')])
async def test_export_preserves_file_and_aliases(format_: str, content: str) -> None:
    base_url = "https://api.example.test"
    body = {"from": "2026-01-01T00:00:00Z", "to": "2026-01-02T00:00:00Z", "format": format_}
    export = ExportAuditEventsDto.model_validate(body)
    with respx.mock() as mock:
        route = mock.post(base_url + "/api/v1/audit-events/export").mock(
            return_value=httpx.Response(200, content=content.encode(), headers={"Content-Type": "text/csv" if format_ == "csv" else "application/json"})
        )
        with ModusManagement(api_key="modus_test_export", base_url=base_url) as client:
            assert client.audit_events.export_file(export) == content
        async with AsyncModusManagement(api_key="modus_test_export", base_url=base_url) as async_client:
            assert await async_client.audit_events.export_file(export) == content
        assert [json.loads(call.request.content) for call in route.calls] == [body, body]
