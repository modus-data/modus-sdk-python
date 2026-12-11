"""Installs the fast leg's spend guard at the transport. The rule lives in fast_leg_guard."""

from __future__ import annotations

import os

import pytest
from fast_leg_guard import GUARD_ENV, install


@pytest.fixture(autouse=True)
def _no_model_calls(monkeypatch: pytest.MonkeyPatch) -> None:
    if os.getenv(GUARD_ENV) == "1":
        install(monkeypatch)
