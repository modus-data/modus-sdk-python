"""What the per-deploy fast leg refuses, and why.

`MODUS_SMOKE_NO_MODEL=1` is set by `test-staging-smoke-fast`, the leg deploy-staging.yml
dispatches after every staging deploy. The marker selection (`-m "not model"`) is what is
*supposed* to keep model runs out of it; this guard is what makes that true when a marker is
missing, which is the one mistake that would put real LLM spend on every deploy.

Starting a run and composing are the two calls that reach a model: POST to a path ending in
`/runs` (run creation) and POST to one ending in `/context` (compose). Resuming spends too,
but needs a run that creation already refused. Run control — cancel, interrupt, queue-edit,
events, stream — reaches no model and stays allowed, because the journeys assert its
envelopes.
"""

from __future__ import annotations

import httpx

GUARD_ENV = "MODUS_SMOKE_NO_MODEL"


class ModelCallInFastLeg(AssertionError):
    """A journey tried to start a model run in the leg that runs on every deploy."""


def spends(request: httpx.Request) -> bool:
    if request.method != "POST":
        return False
    path = request.url.path.rstrip("/")
    return path.endswith("/runs") or path.endswith("/context")


def refuse(request: httpx.Request) -> None:
    raise ModelCallInFastLeg(
        f"{request.method} {request.url.path} starts a model run, and this leg runs after "
        "every staging deploy. Mark the journey with @pytest.mark.model so the 6-hourly run "
        "owns it instead."
    )


def install(monkeypatch: "pytest.MonkeyPatch") -> None:  # noqa: F821
    """Refuse a spending request at the transport, for the duration of the test.

    Patching httpx rather than the SDK is deliberate: a journey calling `httpx.post` directly
    is caught the same way one going through a client is.
    """
    sync_send, async_send = httpx.Client.send, httpx.AsyncClient.send

    def guarded_send(self: httpx.Client, request: httpx.Request, **kwargs: object) -> httpx.Response:
        if spends(request):
            refuse(request)
        return sync_send(self, request, **kwargs)  # type: ignore[arg-type]

    async def guarded_asend(self: httpx.AsyncClient, request: httpx.Request, **kwargs: object) -> httpx.Response:
        if spends(request):
            refuse(request)
        return await async_send(self, request, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(httpx.Client, "send", guarded_send)
    monkeypatch.setattr(httpx.AsyncClient, "send", guarded_asend)
