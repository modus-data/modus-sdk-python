"""Tests for mgmt.context.* (create + items CRUD)."""

import json

import httpx
import pytest
import respx
from modus._exceptions import UnprocessableError, ValidationError
from modus.management import ModusManagement
from modus.management.types.context import (
    ContextItem,
    ContextItemAccessUpdate,
    ContextItemDeletion,
    ContextItemMove,
    CreatedContextItem,
)
from modus.management.types.context_operations import (
    BatchUpdateCustomItems,
    DeleteCustomRelations,
    DeleteCustomUids,
    MoveCustomItem,
    PruneCustomCollection,
)
from tests.fixtures.context_content import (
    LINK_CONTENT,
    NOTE_CONTENT,
    SAVED_QUERY_CONTENT,
)

BASE = "https://api.modus.com"


def _context_item_wire(uid: str, context_type: str, content: dict) -> dict:
    return {
        "uid": uid,
        "orgId": "org-uuid-abc",
        "contextType": context_type,
        "description": "Defines the company fiscal year",
        "content": content,
        "userFeedback": "neutral",
        "topics": [],
        "connectionId": None,
        "dataPath": [],
        "createdAt": "2026-01-01T00:00:00.000Z",
        "updatedAt": "2026-01-01T00:00:00.000Z",
    }


CREATED_RESP = {
    "uid": "uid-abc-123",
    "contextItemId": "uid-abc-123",
    "kind": "note",
    "title": "Fiscal Year",
    "s3Key": "org/notes/uid-abc-123.json",
}


def _client():
    return ModusManagement(api_key="modus_test_key", base_url=BASE)


@respx.mock
def test_context_create_note():
    route = respx.post(f"{BASE}/api/v1/context/notes").mock(
        return_value=httpx.Response(201, json=CREATED_RESP)
    )
    result = _client().context.create_note("Fiscal Year", "Feb 1 – Jan 31.")
    assert isinstance(result, CreatedContextItem)
    assert result.uid == "uid-abc-123"
    assert result.kind == "note"
    body = json.loads(route.calls[0].request.read())
    assert body["title"] == "Fiscal Year"


@respx.mock
def test_context_create_saved_query():
    route = respx.post(f"{BASE}/api/v1/context/saved-queries").mock(
        return_value=httpx.Response(201, json={**CREATED_RESP, "kind": "saved_query"})
    )
    _client().context.create_saved_query(
        "Top Customers",
        "SELECT id FROM customers LIMIT 10",
        connection_id="conn-001",
    )
    body = json.loads(route.calls[0].request.read())
    assert body["name"] == "Top Customers"
    assert body["connectionId"] == "conn-001"


@respx.mock
def test_context_items_list(client, sample_context_item):
    respx.get(f"{BASE}/api/v1/context/items").mock(
        return_value=httpx.Response(
            200, json={"contextItems": [sample_context_item], "nextPageToken": None}
        )
    )
    page = client.context.items.list()
    assert len(page) == 1
    item = page.items[0]
    assert isinstance(item, ContextItem)
    assert item.uid == "7a3f9d2c-1111-4000-a000-000000000abc"


@respx.mock
def test_context_items_get(client, sample_context_item):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    respx.get(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json=sample_context_item)
    )
    item = client.context.items.get(uid)
    assert item.uid == uid
    assert item.context_type == "note"


@respx.mock
def test_context_items_update(client, sample_context_item):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    updated = {**sample_context_item, "description": "Reviewed"}
    patch_route = respx.patch(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid})
    )
    respx.get(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json=updated)
    )
    item = client.context.items.update(
        uid,
        description="Reviewed",
        user_feedback="positive",
        topics=["analytics"],
    )
    assert item.description == "Reviewed"
    # Body must match the API contract — only whitelisted fields, camelCased.
    body = json.loads(patch_route.calls[0].request.read())
    assert body == {
        "description": "Reviewed",
        "userFeedback": "positive",
        "topics": ["analytics"],
    }
    assert "title" not in body and "verificationStatus" not in body


@respx.mock
def test_context_items_update_clears_field_via_mask(client, sample_context_item):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    patch_route = respx.patch(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid})
    )
    respx.get(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json=sample_context_item)
    )
    # Name the field in the mask and leave it unset → server sets it to null.
    client.context.items.update(uid, update_mask="description")
    req = patch_route.calls[0].request
    assert req.url.params["updateMask"] == "description"
    body = json.loads(req.read())
    assert "description" in body and body["description"] is None


@respx.mock
def test_context_items_delete(client):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    respx.delete(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid, "contextType": "note"})
    )
    result = client.context.items.delete(uid)
    assert isinstance(result, ContextItemDeletion)
    assert result.uid == uid


@respx.mock
def test_context_items_move(client):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    route = respx.post(f"{BASE}/api/v1/context/items/{uid}/move").mock(
        return_value=httpx.Response(200, json={"movedItems": 2})
    )
    result = client.context.items.move(uid, destination_folder_uid="folder-uid")
    assert isinstance(result, ContextItemMove)
    assert result.moved_items == 2
    body = json.loads(route.calls[0].request.read())
    assert body == {"destinationFolderUid": "folder-uid"}


@respx.mock
def test_context_items_move_root_sends_json_null(client):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    route = respx.post(f"{BASE}/api/v1/context/items/{uid}/move").mock(
        return_value=httpx.Response(200, json={"movedItems": 0})
    )
    result = client.context.items.move(uid, destination_folder_uid=None)
    assert isinstance(result, ContextItemMove)
    assert result.moved_items == 0
    body = json.loads(route.calls[0].request.read())
    assert body == {"destinationFolderUid": None}


@respx.mock
def test_context_items_move_to_path_sends_only_the_path(client):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    route = respx.post(f"{BASE}/api/v1/context/items/{uid}/move").mock(
        return_value=httpx.Response(200, json={"movedItems": 1})
    )
    client.context.items.move(uid, destination_folder_path="reports/2026")
    body = json.loads(route.calls[0].request.read())
    assert body == {"destinationFolderPath": "reports/2026"}


def test_context_items_move_rejects_both_destinations(client):
    with pytest.raises(ValidationError):
        client.context.items.move("uid", destination_folder_uid="f", destination_folder_path="reports")


@respx.mock
async def test_context_items_move_async(async_client):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    route = respx.post(f"{BASE}/api/v1/context/items/{uid}/move").mock(
        return_value=httpx.Response(200, json={"movedItems": 1})
    )
    result = await async_client.context.items.move(
        uid, destination_folder_uid=None
    )
    assert isinstance(result, ContextItemMove)
    assert result.moved_items == 1
    body = json.loads(route.calls[0].request.read())
    assert body == {"destinationFolderUid": None}


_ACCESS_RESPONSE = {
    "uid": "7a3f9d2c-1111-4000-a000-000000000abc",
    "access": {
        "visibility": "private",
        "groupPermissions": {},
        "sharedWith": [{"email": "ana@example.com", "permission": "use"}],
        "ownerUserId": "user_1",
        "ownerEmail": None,
        "hidesDirectGrants": False,
    },
    "canManage": True,
}


@respx.mock
def test_context_items_update_access(client):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    route = respx.patch(f"{BASE}/api/v1/context/items/{uid}/access").mock(
        return_value=httpx.Response(200, json=_ACCESS_RESPONSE)
    )
    result = client.context.items.update_access(
        uid,
        visibility="private",
        group_permissions={},
        shared_with=[{"email": "ana@example.com", "permission": "use"}],
    )
    assert isinstance(result, ContextItemAccessUpdate)
    assert result.can_manage is True
    assert result.access.owner_user_id == "user_1"
    body = json.loads(route.calls[0].request.read())
    assert body == {
        "visibility": "private",
        "groupPermissions": {},
        "sharedWith": [{"email": "ana@example.com", "permission": "use"}],
    }


@respx.mock
async def test_context_items_update_access_async(async_client):
    uid = "7a3f9d2c-1111-4000-a000-000000000abc"
    route = respx.patch(f"{BASE}/api/v1/context/items/{uid}/access").mock(
        return_value=httpx.Response(200, json=_ACCESS_RESPONSE)
    )
    result = await async_client.context.items.update_access(
        uid,
        visibility="shared",
        group_permissions={"group-1": {"use": True, "manage": False}},
        shared_with=[],
    )
    assert isinstance(result, ContextItemAccessUpdate)
    body = json.loads(route.calls[0].request.read())
    assert body == {
        "visibility": "shared",
        "groupPermissions": {"group-1": {"use": True, "manage": False}},
        "sharedWith": [],
    }


@respx.mock
def test_custom_context_items_create(client):
    route = respx.post(f"{BASE}/api/v1/context/custom-items").mock(
        return_value=httpx.Response(
            201,
            json={
                "contextItemId": "custom-1",
                "contextType": "custom_entity_metadata",
                "dataPath": ["billing-db", "contracts", "contract-123"],
                "title": "Acme renewal",
            },
        )
    )
    result = client.context.custom_items.create(
        kind="entity",
        source_id="billing-db",
        collection_id="contracts",
        external_id="contract-123",
        name="Acme renewal",
    )

    assert result["contextItemId"] == "custom-1"
    body = json.loads(route.calls[0].request.read())
    assert body == {
        "kind": "entity",
        "sourceId": "billing-db",
        "collectionId": "contracts",
        "externalId": "contract-123",
        "name": "Acme renewal",
    }


@respx.mock
def test_custom_context_item_relations_create(client):
    route = respx.post(f"{BASE}/api/v1/context/custom-items/relations/batch").mock(
        return_value=httpx.Response(201, json={"upsertedCount": 1, "relations": []})
    )

    count = client.context.custom_items.create_relations(
        [
            {
                "from_uid": "source-1",
                "to_uid": "target-1",
                "relation_type": "depends_on",
                "edge_properties": {"source": "go.mod", "custom_key": ["a", "b"]},
            }
        ]
    )

    assert count == 1
    assert json.loads(route.calls[0].request.read()) == {
        "relations": [
            {
                "fromUid": "source-1",
                "toUid": "target-1",
                "relationType": "depends_on",
                "edgeProperties": {"source": "go.mod", "custom_key": ["a", "b"]},
            }
        ]
    }


@pytest.mark.asyncio
@respx.mock
async def test_custom_context_item_relations_create_async(async_client):
    respx.post(f"{BASE}/api/v1/context/custom-items/relations/batch").mock(
        return_value=httpx.Response(201, json={"upsertedCount": 1, "relations": []})
    )

    count = await async_client.context.custom_items.create_relations(
        [{"from_uid": "source-1", "to_uid": "target-1", "relation_type": "depends_on"}]
    )

    assert count == 1


@pytest.mark.asyncio
@pytest.mark.parametrize("use_async", [False, True])
@respx.mock
async def test_custom_relation_delete(client, async_client, use_async):
    key = {"fromUid": "a", "toUid": "b", "relationType": "depends_on"}
    route = respx.post(f"{BASE}/api/v1/context/custom-items/relations/delete").respond(
        200, json={"deletedCount": 1, "relations": [{"id": "a:depends_on:b", **key}]}
    )
    body = DeleteCustomRelations.model_validate({"relations": [key]})
    if use_async:
        result = await async_client.context.custom_items.delete_relations(body)
    else:
        result = client.context.custom_items.delete_relations(body)
    assert result.deleted_count == 1
    assert result.relations[0].id == "a:depends_on:b"
    assert json.loads(route.calls[0].request.read()) == {"relations": [key]}


@pytest.mark.asyncio
@pytest.mark.parametrize("use_async", [False, True])
@respx.mock
async def test_custom_collection_cleanup_preview(client, async_client, use_async):
    route = respx.post(f"{BASE}/api/v1/context/custom-items/sources/billing/collections/contracts/prune").respond(
        200, json={
            "validateOnly": True, "contextItems": [{"uid": "stale"}],
            "deletedCount": 0, "truncated": False, "nextCursor": None,
        }
    )
    body = PruneCustomCollection(external_ids_to_keep=["c-1", "c-2"], validate_only=True, cursor="prev")
    if use_async:
        result = await async_client.context.custom_items.prune("billing", "contracts", body)
    else:
        result = client.context.custom_items.prune("billing", "contracts", body)
    assert [item.uid for item in result.context_items] == ["stale"]
    assert result.validate_only is True
    assert json.loads(route.calls[0].request.read()) == {
        "externalIdsToKeep": ["c-1", "c-2"], "validateOnly": True, "cursor": "prev"
    }


@respx.mock
def test_custom_context_items_list(client):
    route = respx.get(f"{BASE}/api/v1/context/custom-items").mock(
        return_value=httpx.Response(
            200, json={"contextItems": [], "nextPageToken": None}
        )
    )
    kinds = ["custom_entity_metadata", "custom_field_metadata"]
    page = client.context.custom_items.list(topics=["billing"], context_types=kinds)

    assert len(page) == 0
    assert route.calls[0].request.url.params["topics"] == "billing"
    assert route.calls[0].request.url.params.get_list("contextTypes") == kinds


@respx.mock
def test_custom_context_items_update_and_delete(client):
    uid = "custom-1"
    patch_route = respx.patch(f"{BASE}/api/v1/context/custom-items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid})
    )
    delete_route = respx.delete(f"{BASE}/api/v1/context/custom-items/{uid}").mock(
        return_value=httpx.Response(
            200, json={"uid": uid, "contextType": "custom_entity_metadata"}
        )
    )

    client.context.custom_items.update(uid, description="Reviewed", topics=["billing"])
    deleted = client.context.custom_items.delete(uid)

    body = json.loads(patch_route.calls[0].request.read())
    assert body == {"description": "Reviewed", "topics": ["billing"]}
    assert delete_route.called
    assert deleted.context_type == "custom_entity_metadata"


@pytest.mark.asyncio
@pytest.mark.parametrize("use_async", [False, True])
@respx.mock
async def test_custom_batch_update(client, async_client, use_async):
    route = respx.post(f"{BASE}/api/v1/context/custom-items/batch-update").respond(
        200, json={"affectedCount": 2, "contextItems": [{"uid": "b"}, {"uid": "a"}]}
    )
    body = BatchUpdateCustomItems.model_validate({"items": [
        {"uid": "b", "patch": {"data_type": "string"}},
        {"uid": "a", "patch": {"topics": []}},
    ]})
    if use_async:
        result = await async_client.context.custom_items.batch_update(body)
    else:
        result = client.context.custom_items.batch_update(body)

    assert result.affected_count == 2
    assert [item.uid for item in result.context_items] == ["b", "a"]
    assert json.loads(route.calls[0].request.read()) == {"items": [
        {"uid": "b", "patch": {"dataType": "string"}},
        {"uid": "a", "patch": {"topics": []}},
    ]}


@pytest.mark.asyncio
@pytest.mark.parametrize("use_async", [False, True])
@pytest.mark.parametrize("validate_only", [True, False])
@respx.mock
async def test_custom_delete_by_uids(client, async_client, use_async, validate_only):
    route = respx.post(f"{BASE}/api/v1/context/custom-items/delete").respond(
        200, json={"validateOnly": validate_only, "contextItems": [{"uid": "parent"}, {"uid": "child"}], "affectedCount": 2}
    )
    body = DeleteCustomUids(uids=["parent"], validate_only=validate_only, cascade=True)
    if use_async:
        result = await async_client.context.custom_items.delete_by_uids(body)
    else:
        result = client.context.custom_items.delete_by_uids(body)

    assert result.validate_only is validate_only
    assert [item.uid for item in result.context_items] == ["parent", "child"]
    assert result.affected_count == 2
    assert json.loads(route.calls[0].request.read()) == {
        "uids": ["parent"], "validateOnly": validate_only, "cascade": True
    }


@pytest.mark.asyncio
@pytest.mark.parametrize("use_async", [False, True])
@respx.mock
async def test_custom_move(client, async_client, use_async):
    uid_map = {"old": "new", "child": "new-child"}
    route = respx.post(f"{BASE}/api/v1/context/custom-items/old/move").respond(
        200, json={"uidMap": uid_map}
    )
    destination = MoveCustomItem(source_id="billing", collection_id="archive", external_id="c1")
    if use_async:
        result = await async_client.context.custom_items.move("old", destination)
    else:
        result = client.context.custom_items.move("old", destination)

    assert result.uid_map == uid_map
    assert json.loads(route.calls[0].request.read()) == {
        "sourceId": "billing", "collectionId": "archive", "externalId": "c1"
    }


@pytest.mark.asyncio
@pytest.mark.parametrize("use_async", [False, True])
@respx.mock
async def test_batch_update_preserves_explicit_null_description(client, async_client, use_async):
    route = respx.post(f"{BASE}/api/v1/context/custom-items/batch-update").respond(
        422, json={"message": "Use an empty string to clear the description"}
    )
    body = BatchUpdateCustomItems.model_validate({"items": [
        {"uid": "a", "patch": {"description": None, "name": None}},
        {"uid": "b", "patch": {"topics": []}},
        {"uid": "c", "patch": {"description": ""}},
    ]})
    with pytest.raises(UnprocessableError, match="Use an empty string"):
        if use_async:
            await async_client.context.custom_items.batch_update(body)
        else:
            client.context.custom_items.batch_update(body)

    assert json.loads(route.calls[0].request.read()) == {"items": [
        {"uid": "a", "patch": {"description": None}},
        {"uid": "b", "patch": {"topics": []}},
        {"uid": "c", "patch": {"description": ""}},
    ]}


@respx.mock
def test_batch_delete_accepts_response_without_preview_fields(client):
    respx.post(f"{BASE}/api/v1/context/custom-items/sources/billing-db/delete").respond(
        200, json={"deletedCount": 1, "truncated": True, "nextCursor": "uid-9"}
    )
    result = client.context.custom_items.batch_delete(source_id="billing-db")
    assert result.deleted_count == 1
    assert result.next_cursor == "uid-9"
    assert result.context_items is None
    assert result.validate_only is None


@respx.mock
def test_custom_context_items_batch_delete(client):
    route = respx.post(f"{BASE}/api/v1/context/custom-items/sources/billing-db/delete").mock(
        return_value=httpx.Response(
            200, json={"deletedCount": 1, "contextItems": [{"uid": "uid-9"}], "validateOnly": False, "truncated": True, "nextCursor": "uid-9"}
        )
    )

    result = client.context.custom_items.batch_delete(
        source_id="billing-db", collection_id="contracts", external_id="c-1", kind="entity_samples"
    )

    assert result.deleted_count == 1
    assert [item.uid for item in result.context_items] == ["uid-9"]
    assert result.truncated is True
    assert result.next_cursor == "uid-9"
    assert json.loads(route.calls[0].request.read()) == {
        "collectionId": "contracts",
        "externalId": "c-1",
        "kind": "entity_samples",
    }


@respx.mock
def test_custom_context_items_list_by_source(client):
    route = respx.get(f"{BASE}/api/v1/context/custom-items").mock(
        return_value=httpx.Response(200, json={"contextItems": [], "nextPageToken": None})
    )

    client.context.custom_items.list(source_id="billing-db", collection_id="contracts")

    params = route.calls[0].request.url.params
    assert params["sourceId"] == "billing-db"
    assert params["collectionId"] == "contracts"


@respx.mock
def test_context_update_note_merges_content(client):
    uid = "note-id-001"
    wire = _context_item_wire(uid, "note", NOTE_CONTENT)
    patch_route = respx.patch(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid})
    )
    respx.get(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json=wire)
    )
    client.context.update_note(uid, title="Updated title", body="New body.")
    body = json.loads(patch_route.calls[0].request.read())
    assert body["contextType"] == "note"
    assert body["content"]["title"] == "Updated title"
    assert body["content"]["content"] == "New body."
    assert body["content"]["noteId"] == NOTE_CONTENT["noteId"]
    assert body["content"]["s3Key"] == NOTE_CONTENT["s3Key"]


@respx.mock
def test_context_update_note_uses_existing_to_skip_get(client):
    uid = "note-id-001"
    wire = _context_item_wire(uid, "note", NOTE_CONTENT)
    existing = ContextItem.model_validate(wire)
    patch_route = respx.patch(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid})
    )
    respx.get(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json=wire)
    )
    client.context.update_note(
        uid,
        title="Updated title",
        body="New body.",
        existing=existing,
    )
    assert len(respx.calls) == 2  # patch + post-update get
    body = json.loads(patch_route.calls[0].request.read())
    assert body["content"]["noteId"] == NOTE_CONTENT["noteId"]


@respx.mock
def test_context_update_link_merges_metadata(client):
    uid = "link-id-001"
    wire = _context_item_wire(uid, "link", LINK_CONTENT)
    patch_route = respx.patch(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid})
    )
    respx.get(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json=wire)
    )
    client.context.update_link(uid, title="Renamed link")
    body = json.loads(patch_route.calls[0].request.read())
    assert body["contextType"] == "link"
    assert body["content"]["title"] == "Renamed link"
    assert body["content"]["linkId"] == LINK_CONTENT["linkId"]


@respx.mock
def test_context_update_saved_query_merges_content(client):
    uid = "query-id-001"
    wire = _context_item_wire(uid, "saved_query", SAVED_QUERY_CONTENT)
    patch_route = respx.patch(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json={"uid": uid})
    )
    respx.get(f"{BASE}/api/v1/context/items/{uid}").mock(
        return_value=httpx.Response(200, json=wire)
    )
    client.context.update_saved_query(
        uid,
        name="Renamed query",
        query="SELECT 1",
        connection_id="conn-002",
    )
    body = json.loads(patch_route.calls[0].request.read())
    assert body["contextType"] == "saved_query"
    assert body["content"]["name"] == "Renamed query"
    assert body["content"]["query"] == "SELECT 1"
    assert body["content"]["connectionId"] == "conn-002"
    assert body["content"]["queryId"] == SAVED_QUERY_CONTENT["queryId"]


@respx.mock
def test_custom_context_items_create_accepts_the_request_model(client):
    from modus.types.context import CreateCustomContextItemDto, CustomContextItemKind

    route = respx.post(f"{BASE}/api/v1/context/custom-items").mock(
        return_value=httpx.Response(
            201,
            json={
                "contextItemId": "custom-1",
                "contextType": "custom_source_metadata",
                "dataPath": ["custom", "billing-db"],
                "title": None,
            },
        )
    )
    item = CreateCustomContextItemDto(kind=CustomContextItemKind.source, source_id="billing-db")

    result = client.context.custom_items.create(item)

    assert result["uid"] == "custom-1"
    assert json.loads(route.calls[0].request.read()) == {"kind": "source", "sourceId": "billing-db"}
