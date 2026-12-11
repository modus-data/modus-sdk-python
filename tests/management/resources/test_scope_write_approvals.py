"""The saved permission body and response survive both Python client surfaces."""
import json

import httpx
import pytest
import respx
from modus.management import AsyncModusManagement, ModusManagement
from modus.types.scopes import ScopeWriteApprovalActionDto, SetScopeWriteApprovalDto

BASE = "https://api.getmodus.com"


@pytest.mark.parametrize("asynchronous", [False, True])
@respx.mock
@pytest.mark.asyncio
async def test_scope_tool_grant_read_revoke(asynchronous):
    action = {"toolName": "manage_connection", "operation": "rename"}
    grant = respx.post(f"{BASE}/api/v1/scopes/42/set-write-approval").mock(
        side_effect=[httpx.Response(200, json={"actions": [action]}), httpx.Response(200, json={"actions": []})]
    )
    respx.get(f"{BASE}/api/v1/scopes/42/write-approvals").mock(return_value=httpx.Response(200, json={"actions": [action]}))
    client = (AsyncModusManagement if asynchronous else ModusManagement)(api_key="modus_test_key", base_url=BASE)
    request = SetScopeWriteApprovalDto(tool=ScopeWriteApprovalActionDto(tool_name="manage_connection", operation="rename"), allowed=True)
    if asynchronous:
        saved = await client.scopes.set_write_approval(42, request)
        loaded = await client.scopes.write_approvals(42)
        revoked = await client.scopes.set_write_approval(42, request.model_copy(update={"allowed": False}))
    else:
        saved = client.scopes.set_write_approval(42, request)
        loaded = client.scopes.write_approvals(42)
        revoked = client.scopes.set_write_approval(42, request.model_copy(update={"allowed": False}))
    assert saved.actions[0].tool_name == loaded.actions[0].tool_name == "manage_connection"
    assert loaded.actions[0].operation == "rename"
    assert revoked.actions == []
    assert [json.loads(call.request.read()) for call in grant.calls] == [
        {"tool": action, "allowed": True}, {"tool": action, "allowed": False},
    ]
