"""Tests for management context suggestions."""

import httpx
import respx

BASE = "https://api.modus.com/api/v1/context/suggestions"


@respx.mock
def test_list_preserves_extended_options_on_next_page(client) -> None:
    route = respx.get(BASE).mock(
        side_effect=[
            httpx.Response(200, json={"suggestions": [], "nextPageToken": "next"}),
            httpx.Response(200, json={"suggestions": [], "nextPageToken": None}),
        ]
    )

    page = client.context.suggestions.list(
        page_size=10, include_extended_options=True
    )
    page.get_next_page()

    assert route.call_count == 2
    assert all(
        call.request.url.params["includeExtendedOptions"] == "true"
        for call in route.calls
    )
    assert route.calls[1].request.url.params["pageToken"] == "next"


@respx.mock
async def test_async_list_preserves_extended_options_on_next_page(async_client) -> None:
    route = respx.get(BASE).mock(
        side_effect=[
            httpx.Response(200, json={"suggestions": [], "nextPageToken": "next"}),
            httpx.Response(200, json={"suggestions": [], "nextPageToken": None}),
        ]
    )

    page = await async_client.context.suggestions.list(
        page_size=10, include_extended_options=True
    )
    await page.get_next_page()

    assert route.call_count == 2
    assert all(
        call.request.url.params["includeExtendedOptions"] == "true"
        for call in route.calls
    )
    assert route.calls[1].request.url.params["pageToken"] == "next"
