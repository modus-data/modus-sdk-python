"""The fast leg's transport guard refuses a run start and leaves run control alone.

Not marked ``integration``: the guard raises before any socket is opened, so this runs in the
ordinary suite. It is the check that the guard still works — without it, a wrong path pattern
would quietly allow model spend on every staging deploy, or break the envelope journeys.
"""

from __future__ import annotations

import httpx
import pytest
from fast_leg_guard import ModelCallInFastLeg, install

UNROUTABLE = "http://127.0.0.1:1"


@pytest.fixture(autouse=True)
def _enable_guard(monkeypatch: pytest.MonkeyPatch) -> None:
    # Installed directly rather than through the env var the conftest reads: a conftest autouse
    # fixture runs before a module-level one, so setting the var here would be too late.
    install(monkeypatch)


@pytest.mark.parametrize("path", ["/agent/v1/modus/runs", "/agent/v1/scopes/7/runs", "/agent/v1/modus/context"])
def test_starting_a_run_or_composing_is_refused(path: str) -> None:
    with pytest.raises(ModelCallInFastLeg):
        httpx.post(f"{UNROUTABLE}{path}", json={})


@pytest.mark.parametrize("path", ["/agent/v1/runs/abc/interrupt", "/agent/v1/runs/abc/cancel", "/agent/v1/runs/abc/queue-edit"])
def test_run_control_still_reaches_the_transport(path: str) -> None:
    # The envelope journeys assert these, so the guard must not stand in their way. Nothing is
    # listening on port 1, so reaching the transport shows up as a connect error.
    with pytest.raises(httpx.ConnectError):
        httpx.post(f"{UNROUTABLE}{path}", json={})


def test_a_read_is_untouched() -> None:
    with pytest.raises(httpx.ConnectError):
        httpx.get(f"{UNROUTABLE}/v1/scopes")
