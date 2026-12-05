"""
Coverage guard: every OpenAPI GET with pageSize is in the SDK registry or excluded list.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Set

from .list_operations import SDK_AIP_LIST_OPERATION_IDS, SDK_LIST_OPS_EXCLUDED


def _openapi_page_size_get_queries(openapi: dict) -> dict[str, set[str]]:
    queries: dict[str, set[str]] = {}
    for path_item in openapi.get("paths", {}).values():
        for method, op in path_item.items():
            if method != "get" or not isinstance(op, dict):
                continue
            operation_id = op.get("operationId")
            if not operation_id:
                continue
            query_names = {
                p.get("name")
                for p in op.get("parameters", [])
                if p.get("in") == "query" and "name" in p
            }
            if "pageSize" in query_names:
                queries[operation_id] = query_names
    return queries


def _covered_generated_lists(queries: dict[str, set[str]]) -> Set[str]:
    # The generated wiring suite exercises both clients' explicit pagination
    # arguments and validates their typed response envelopes.
    surface = Path(__file__).resolve().parents[4] / "sdk-surface.json"
    covered: Set[str] = set()
    for operation_id, operation in json.loads(surface.read_text())["operations"].items():
        if operation["mode"] != "generated" or operation_id not in queries:
            continue
        pagination = queries[operation_id] & {"cursor", "pageToken", "pageSize"}
        for exposure in operation["exposures"]:
            sdk_query = {entry if isinstance(entry, str) else entry["name"] for entry in exposure.get("query", [])}
            if exposure.get("returns") and (operation.get("pagination") or pagination <= sdk_query):
                covered.add(operation_id)
    return covered


def test_every_openapi_page_size_list_is_covered_or_excluded(openapi: dict) -> None:
    queries = _openapi_page_size_get_queries(openapi)
    openapi_ops = set(queries)
    covered_or_excluded = SDK_AIP_LIST_OPERATION_IDS | _covered_generated_lists(queries) | SDK_LIST_OPS_EXCLUDED
    missing = openapi_ops - covered_or_excluded
    assert not missing, (
        "OpenAPI list operations with pageSize missing from SDK contract registry "
        f"(add to SDK_AIP_LIST_OPERATIONS or SDK_LIST_OPS_EXCLUDED): {sorted(missing)}"
    )
    unknown_excluded = SDK_LIST_OPS_EXCLUDED - openapi_ops
    assert not unknown_excluded, (
        f"SDK_LIST_OPS_EXCLUDED references unknown operationIds: {sorted(unknown_excluded)}"
    )
