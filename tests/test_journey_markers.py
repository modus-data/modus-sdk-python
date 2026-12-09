"""Every staging journey that calls a model carries the ``model`` mark.

The per-deploy fast leg selects ``-m 'integration and not model'``, so the mark is what keeps
real chats, streams and compositions off every staging deploy — the cost #13084 removed the
per-deploy run to avoid.

The rule has no exemptions on purpose. An earlier version skipped any journey that also
asserted a local refusal, which let a journey holding both a refused call and a real one go
unmarked. Four refusal journeys call ``chat`` without sending anything; marking them costs
the fast leg nothing it is not already covered for, and buys a rule with no hole in it.

Matching is on the call graph, not on source text: ``chat ("hi")`` and a call split across
lines are the same call, and a substring check for ``".chat("`` sees neither.

``tests/integration/fast_leg_guard.py`` enforces the same thing at the transport, where a
missing mark raises instead of spending. This check is the pre-merge half: it fails in the
author's own PR rather than on the next deploy.
"""

from __future__ import annotations

import ast
from pathlib import Path

JOURNEYS = Path(__file__).parent / "integration" / "test_staging_journeys.py"

# Method names that reach a model on the server. `create` only counts on a runs collection,
# since creating a scope or a workflow does not.
MODEL_METHODS = frozenset({"chat", "stream", "get_context"})
RUN_START = ("runs.create", "runs.create_modus")


def _module_functions(tree: ast.Module) -> dict[str, ast.AST]:
    return {
        node.name: node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }


def _calls_a_model(
    node: ast.AST,
    helpers: dict[str, ast.AST] | None = None,
    seen: frozenset[str] = frozenset(),
) -> bool:
    """Whether this node reaches a model call, following module-level helpers it calls.

    Following them matters: a journey calling a helper that chats is still a journey that
    chats, and stopping at the call would let it into the per-deploy leg. `seen` keeps a
    helper that calls itself, directly or in a cycle, from recursing forever.
    """
    helpers = helpers or {}
    for call in ast.walk(node):
        if not isinstance(call, ast.Call):
            continue
        func = call.func
        if isinstance(func, ast.Attribute):
            if func.attr in MODEL_METHODS:
                return True
            rendered = ast.unparse(func)
            if any(rendered.endswith(suffix) for suffix in RUN_START):
                return True
        name = func.id if isinstance(func, ast.Name) else None
        if name is not None and name in helpers and name not in seen:
            if _calls_a_model(helpers[name], helpers, seen | {name}):
                return True
    return False


def _marks(node: ast.FunctionDef | ast.AsyncFunctionDef) -> set[str]:
    names = set()
    for decorator in node.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        names.add(ast.unparse(target))
    return names


def test_model_calling_journeys_are_marked() -> None:
    tree = ast.parse(JOURNEYS.read_text())
    helpers = _module_functions(tree)
    unmarked = [
        node.name
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test_")
        and _calls_a_model(node, helpers)
        and "pytest.mark.model" not in _marks(node)
    ]

    assert not unmarked, (
        "these journeys call a model without @pytest.mark.model, so the per-deploy fast leg "
        f"would select them: {unmarked}"
    )


def test_the_check_sees_a_call_the_old_substring_match_missed() -> None:
    # `client.modus.chat ("hi")` contains no `.chat(`, and neither does a call split over
    # lines. Both used to pass the check and then fail in the fast leg, after deployment.
    for spelling in ('client.modus.chat ("hi")', "client.modus.chat(\n    'hi'\n)"):
        assert _calls_a_model(ast.parse(spelling)), spelling
    assert not _calls_a_model(ast.parse("mgmt.scopes.create('x')"))
    assert _calls_a_model(ast.parse("client.workflows.runs.create(x)"))


def test_the_check_follows_a_helper_that_chats() -> None:
    # A journey calling a helper that chats is a journey that chats. Stopping at the call
    # would let it into the per-deploy leg, where the transport guard catches it only after
    # the deploy — too late to be the pre-merge half of the rule.
    tree = ast.parse(
        "def start(c):\n    return c.modus.chat('hi')\n"
        "def make(c):\n    return c.scopes.create('x')\n"
        "def loops(c):\n    return loops(c)\n"
        "def test_a(c):\n    start(c)\n"
        "def test_b(c):\n    make(c)\n"
        "def test_c(c):\n    loops(c)\n"
    )
    helpers = _module_functions(tree)
    reaches = {n.name: _calls_a_model(n, helpers) for n in tree.body if n.name.startswith("test_")}
    assert reaches == {"test_a": True, "test_b": False, "test_c": False}
