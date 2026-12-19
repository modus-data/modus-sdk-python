"""Evaluation runs deserialize across a page walk: the token is forwarded, skillId is an int.

These were two staging journeys (J8), which only ever asserted what the client makes of a
response. A served page answers that, so they ran against a deployed staging behind an Actions
variable nobody had set, and skipped silently for it.
"""

from __future__ import annotations

from typing import Any, Dict, List

import httpx
import pytest
import respx

from .test_generated_wiring import BASE, _await_if, _client

RUNS_PATH = "/api/v1/scopes/42/evaluations/runs"


def _run(day: int, **overrides: Any) -> Dict[str, Any]:
    return {
        "id": f"run-{day}",
        "skillId": 42,
        "trigger": "manual",
        "status": "completed",
        "startedAt": f"2026-01-0{day}T09:00:00Z",
        "finishedAt": f"2026-01-0{day}T09:04:00Z",
        "totalCases": 2,
        "passedCases": 2,
        "failedCases": 0,
        "avgScore": 91.5,
        "isRegression": False,
        **overrides,
    }


# Newest first, one run per page, as the endpoint orders them. The middle page carries the
# nullable branches: a run still going has no finishedAt and no avgScore yet.
PAGES = [
    {"runs": [_run(3)], "nextPageToken": "page-2"},
    {"runs": [_run(2, finishedAt=None, avgScore=None, status="running")], "nextPageToken": "page-3"},
    {"runs": [_run(1)], "nextPageToken": None},
]

RUN_DETAIL = {
    **_run(3),
    "results": [
        {"id": "res-1", "caseId": "case-1", "task": "Summarise", "expectedOutput": "a", "score": 88.0},
        {"id": "res-2", "caseId": "case-2", "task": "Summarise", "expectedOutput": "b", "score": None},
    ],
}


@pytest.mark.parametrize("is_async", [False, True])
async def test_eval_run_page_walk_parses_ids_dates_and_scores(is_async: bool) -> None:
    async with _client("management", is_async) as client:
        evals = client.scopes.evaluations(42)
        with respx.mock(base_url=BASE) as router:
            router.get(RUNS_PATH).mock(
                side_effect=[httpx.Response(200, json=page) for page in PAGES],
            )
            pages: List[Any] = [await _await_if(evals.list_runs(page_size=1), is_async)]
            while pages[-1].next_page_token and len(pages) < 3:
                pages.append(
                    await _await_if(
                        evals.list_runs(page_size=1, page_token=pages[-1].next_page_token),
                        is_async,
                    ),
                )
            # Inside the mock block, where the calls are still recorded: the walk forwarded
            # each page's token, so page N+1 really was requested with it. Without this the
            # mock serves the pages in order whatever the client sends, and the checks below
            # would hold on a client that dropped the token entirely.
            assert [call.request.url.params.get("pageToken") for call in router.calls] == [
                None, "page-2", "page-3",
            ]

    runs = [run for page in pages for run in page.items]
    assert len(runs) == 3
    # The tz-aware, numeric and ordering properties the J8 journey asserted are not re-checked
    # here: `AwareDatetime` and `float | None` in the generated model raise before an assert
    # could see them, and this fixture is hand-built unique and DESC, so those assertions could
    # not fail. What the wire can still get wrong is the id type.
    for run in runs:
        # skillId is int32 in the spec, so the client parses it as an int, not the float the
        # journey asserted for G2-5.
        assert isinstance(run.skill_id, int)


@pytest.mark.parametrize("is_async", [False, True])
async def test_eval_run_detail_parses_dates_and_per_case_scores(is_async: bool) -> None:
    async with _client("management", is_async) as client:
        with respx.mock(base_url=BASE) as router:
            router.get(f"{RUNS_PATH}/run-3").mock(return_value=httpx.Response(200, json=RUN_DETAIL))
            detail = await _await_if(client.scopes.evaluations(42).get_run("run-3"), is_async)

    assert detail.id == "run-3" and detail.started_at.tzinfo is not None
    assert [result.score for result in detail.results] == [88.0, None]
    for result in detail.results:
        assert result.score is None or isinstance(result.score, (int, float))
