"""Automated events never close an entry (issue 989, REQ-989004; requirements 14.2, 7.1, 7.2).

Three layers, then the authority table:

1. Static: the source of every ``decision_*.py`` module is parsed, and a closing event
   (``answered``, ``withdrawn``, ``corrected``) may be built only at an allowed site. The allowed
   sites are the selection path of ``decision_ingest.py`` (``selection_answer``, added by Task 10)
   and the closing event of the ``answer`` command in ``decision_commands.py``
   (``_closing_event``, added by Task 20). Any other construction site fails. The checker is
   itself tested on fake module sources, so a passing run proves it can fail.
2. Property: random transcripts of automated records and no owner record, run through the real
   ``decision_ingest.settle_records`` (the selection path and the worker-session flags), find zero
   closing events and no machine record passed off as a person's words. The ``asks answer`` closer
   of Task 20 is not part of the tick path; its tests are at the end of this file and in
   ``test_decision_matching.py``.
3. Fold: every annotation kind, every unknown event name and every ``asks.json`` resolution value
   leave an open entry open.

Every fixture writes only under ``tmp_path``.
"""

from __future__ import annotations

import ast
import itertools
import json
import random
import subprocess
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

import pytest

from superclaude.cli.asks import commands as asks_commands
from superclaude.cli.asks import decision_commands as dc
from superclaude.cli.asks import decision_fold as df
from superclaude.cli.asks import decision_ingest as di
from superclaude.cli.asks import decision_match as dm
from superclaude.cli.asks import decision_record as rec
from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
from superclaude.cli.asks.decision_store import (
    AppendResult,
    ReadResult,
    Source,
    append,
    read_source,
)
from superclaude.cli.asks.relay import format_body
from superclaude.cli.asks.store import payload_hash
from tests.asks import test_decision_matching as tm
from tests.asks.test_decision_matching import block, require_stand_in
from tests.asks.test_decision_store import (
    ASK,
    RECORD_EVIDENCE,
    T1,
    T2,
    W,
    ask_event,
    close_event,
    correction,
    encode,
    envelope,
    write_source,
)

ASKS_DIR = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "cli" / "asks"
CLOSING = ("answered", "withdrawn", "corrected")

# The two code paths that may build a closing event (design section 3), each as
# ``(module file name, qualified function name)``. Task 10 added the selection path of
# ``decision_ingest.py``; Task 20 adds the closing event of the ``answer`` command of
# ``decision_commands.py``.
ALLOWED_SITES: tuple[tuple[str, str], ...] = (
    ("decision_ingest.py", "selection_answer"),
    ("decision_commands.py", "_closing_event"),
)
ALLOWED_MODULES = ("decision_ingest.py", "decision_commands.py")

# What an allowed site must never read (requirements 7.2): the ``asks.json`` store and its
# resolution values, worker completion and ``decided`` events. A Dispatch ``tool_result`` is not
# separable from a selection ``tool_result`` by name; the property layer covers it.
FORBIDDEN_READS = (
    "read_store",
    "LEDGER_NAME",
    "asks.json",
    "resolution",
    "resolutions",
    "reply_observed",
    "coverage_excluded",
    "cancelled",
    "closed_unanswered",
    "worker_done",
    "decided",
)


# ============================================================ layer 1: the static check


@dataclass(frozen=True)
class Site:
    """A place where a closing event is built (or cannot be proven not to be)."""

    module: str
    function: str
    line: int
    form: str


def _closing_kind(value: ast.expr, dynamic: bool = True) -> str | None:
    """The closing event a value names; ``dynamic`` (when asked) if it is not a constant."""
    if isinstance(value, ast.Constant):
        return value.value if value.value in CLOSING else None
    for node in ast.walk(value):
        if isinstance(node, ast.Constant) and node.value in CLOSING:
            return str(node.value)
    return "dynamic" if dynamic else None


def _is_event_key(node: ast.expr | None) -> bool:
    return isinstance(node, ast.Constant) and node.value == "event"


class _Finder(ast.NodeVisitor):
    def __init__(self, module: str) -> None:
        self.module = module
        self.stack: list[str] = []
        self.sites: list[Site] = []

    def _check(
        self, value: ast.expr, node: ast.AST, form: str, dynamic: bool = True
    ) -> None:
        kind = _closing_kind(value, dynamic)
        if kind is not None:
            where = ".".join(self.stack) or "<module>"
            self.sites.append(
                Site(self.module, where, getattr(node, "lineno", 0), f"{form}:{kind}")
            )

    def _scoped(self, node: ast.AST, name: str) -> None:
        self.stack.append(name)
        self.generic_visit(node)
        self.stack.pop()

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._scoped(node, node.name)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._scoped(node, node.name)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self._scoped(node, node.name)

    def visit_Dict(self, node: ast.Dict) -> None:
        for key, value in zip(node.keys, node.values, strict=True):
            if _is_event_key(key):
                self._check(value, node, "dict")
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        name = (
            node.func.id
            if isinstance(node.func, ast.Name)
            else getattr(node.func, "attr", "")
        )
        for keyword in node.keywords:
            if keyword.arg == "event":
                # ``event=obj`` is also how a result object is built (``AppendResult``); a
                # non-constant value counts only for ``dict(event=...)``.
                self._check(keyword.value, node, "keyword", dynamic=name == "dict")
        if name == "build_event_id" and node.args:
            self._check(node.args[0], node, "build_event_id")
        for first, second in itertools.pairwise(node.args):
            if _is_event_key(first):
                self._check(second, node, "pair")
        self.generic_visit(node)

    def visit_Assign(self, node: ast.Assign) -> None:
        for target in node.targets:
            if isinstance(target, ast.Subscript) and _is_event_key(target.slice):
                self._check(node.value, node, "subscript")
        self.generic_visit(node)


def closing_sites(source: str, module: str) -> list[Site]:
    """Every place ``source`` builds an event whose name is a closing one or not a constant."""
    finder = _Finder(module)
    finder.visit(ast.parse(source))
    return finder.sites


def _functions(tree: ast.AST) -> dict[str, ast.AST]:
    found: dict[str, ast.AST] = {}

    def walk(node: ast.AST, prefix: str) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                name = f"{prefix}{child.name}"
                found[name] = child
                walk(child, f"{name}.")
            else:
                walk(child, prefix)

    walk(tree, "")
    return found


def forbidden_reads(source: str, function: str) -> list[str] | None:
    """The forbidden names ``function`` uses, or None when the source has no such function."""
    node = _functions(ast.parse(source)).get(function)
    if node is None:
        return None
    hits = []
    for sub in ast.walk(node):
        token = None
        if isinstance(sub, ast.Name):
            token = sub.id
        elif isinstance(sub, ast.Attribute):
            token = sub.attr
        elif isinstance(sub, ast.Constant) and isinstance(sub.value, str):
            token = sub.value
        if token in FORBIDDEN_READS:
            hits.append(f"{getattr(sub, 'lineno', 0)}:{token}")
    return hits


def _allowed(site: Site, allowed: Iterable[tuple[str, str]]) -> bool:
    return any(
        site.module == module
        and (site.function == name or site.function.startswith(f"{name}."))
        for module, name in allowed
    )


def violations(
    sources: dict[str, str], allowed: tuple[tuple[str, str], ...] = ALLOWED_SITES
) -> list[str]:
    """What is wrong with ``sources`` (module file name to source text); empty when all is well."""
    out = []
    for module, text in sorted(sources.items()):
        for site in closing_sites(text, module):
            if not _allowed(site, allowed):
                out.append(
                    f"{site.module}:{site.line} builds {site.form} in {site.function}"
                )
    for module, name in allowed:
        if module not in ALLOWED_MODULES:
            out.append(f"{module}: not one of the two named code paths")
            continue
        hits = forbidden_reads(sources.get(module, ""), name)
        if hits is None:
            out.append(f"{module}: allowed site {name} does not exist")
        else:
            out += [
                f"{module}:{hit} reads an automated source in {name}" for hit in hits
            ]
    return out


def load_sources(directory: Path = ASKS_DIR) -> dict[str, str]:
    return {p.name: p.read_text() for p in sorted(directory.glob("decision_*.py"))}


def assert_only_allowed(
    sources: dict[str, str], allowed: tuple[tuple[str, str], ...] = ALLOWED_SITES
) -> None:
    found = violations(sources, allowed)
    assert not found, "closing event built outside the allowed sites:\n" + "\n".join(
        found
    )


def test_no_ledger_module_builds_a_closing_event_outside_the_allowed_sites() -> None:
    sources = load_sources()
    # The modules of Tasks 1 to 20 exist; a loader that found nothing would pass vacuously.
    assert {
        "decision_record.py",
        "decision_store.py",
        "decision_fold.py",
        "decision_match.py",
        "decision_ingest.py",
        "decision_commands.py",
    } <= set(sources)
    assert_only_allowed(sources)


def test_the_allowed_sites_are_only_the_two_named_code_paths() -> None:
    assert {module for module, _ in ALLOWED_SITES} <= set(ALLOWED_MODULES)
    assert ALLOWED_MODULES == ("decision_ingest.py", "decision_commands.py")


def test_the_fold_and_the_writer_only_read_closing_names_they_never_build_one() -> None:
    """The fold names the closing events to read them, the store builds only ``flagged``."""
    fold_text = load_sources()["decision_fold.py"]
    assert "CLOSING_EVENTS" in fold_text  # it names them ...
    assert closing_sites(fold_text, "decision_fold.py") == []  # ... and builds none
    assert closing_sites(load_sources()["decision_store.py"], "decision_store.py") == []


# ------------------------------------------- the checker is real: fake sources must fail

BUILDERS = {
    "dict literal": 'def make(x):\n    return {"event": "answered", "ask_id": x}\n',
    "withdrawn dict": 'EVENT = {"v": 1, "event": "withdrawn"}\n',
    "keyword": 'def make():\n    return dict(event="corrected", ask_id=1)\n',
    "dict keyword": "def make(name):\n    return dict(event=name)\n",
    "event id": 'def make(a):\n    return build_event_id("answered", ask_id=a, ref="r")\n',
    "attribute call": 'def make(a):\n    return record.build_event_id("withdrawn", ask_id=a)\n',
    "subscript": 'def make(e):\n    e["event"] = "answered"\n    return e\n',
    "setdefault": 'def make(e):\n    e.setdefault("event", "corrected")\n',
    "dynamic name": "def make(name):\n    return {'event': name}\n",
    "conditional": 'def make(c):\n    return {"event": "answered" if c else "flagged"}\n',
    "nested": 'class K:\n    def m(self):\n        def inner():\n            return {"event": "answered"}\n        return inner\n',
    "spread": 'def make(base):\n    return {**base, "event": "answered"}\n',
}


@pytest.mark.parametrize("name", sorted(BUILDERS))
def test_a_fake_module_that_builds_a_closing_event_fails_the_check(name: str) -> None:
    sources = {**load_sources(), "decision_fake.py": BUILDERS[name]}
    assert violations(sources), name
    with pytest.raises(AssertionError, match="decision_fake.py"):
        assert_only_allowed(sources)


def test_the_loader_and_the_check_fail_on_a_fake_module_file(tmp_path: Path) -> None:
    """The same loader the real test uses, pointed at a folder that holds a closing builder."""
    assert tmp_path.resolve() in (tmp_path / "x").resolve().parents
    (tmp_path / "decision_fake.py").write_text(BUILDERS["dict literal"])
    (tmp_path / "decision_clean.py").write_text("X = 1\n")
    (tmp_path / "other.py").write_text(BUILDERS["dict literal"])  # not a ledger module
    sources = load_sources(tmp_path)
    assert sorted(sources) == ["decision_clean.py", "decision_fake.py"]
    assert [v.split(" ")[0] for v in violations(sources, ())] == ["decision_fake.py:2"]


def test_the_selection_path_is_the_only_closing_site_of_the_ingest_module() -> None:
    text = load_sources()["decision_ingest.py"]
    sites = closing_sites(text, "decision_ingest.py")
    assert sites and {s.function for s in sites} == {"selection_answer"}
    assert forbidden_reads(text, "selection_answer") == []


def test_the_closing_event_builder_is_the_only_closing_site_of_the_commands_module() -> (
    None
):
    text = load_sources()["decision_commands.py"]
    sites = closing_sites(text, "decision_commands.py")
    assert sites and {s.function for s in sites} == {"_closing_event"}
    assert forbidden_reads(text, "_closing_event") == []
    # a second builder next to it fails the check, and so does a read of an automated source in it
    extra = 'def sneaky(a):\n    return {"event": "withdrawn", "ask_id": a}\n'
    found = violations({**load_sources(), "decision_commands.py": text + "\n" + extra})
    assert len(found) == 1 and found[0].startswith("decision_commands.py:"), found
    reading = text.replace(
        '    ref = evidence["record_uuid"]\n',
        '    ref = evidence["record_uuid"]\n    worker_done = ref\n',
        1,
    )
    assert reading != text
    found = violations({**load_sources(), "decision_commands.py": reading})
    assert [f for f in found if "reads an automated source" in f], found


def test_a_second_closing_site_in_the_ingest_module_fails_the_check() -> None:
    """The allowed site is one function, not the module: any other builder there fails."""
    text = load_sources()["decision_ingest.py"]
    for extra in (
        'def sneaky(a):\n    return {"event": "answered", "ask_id": a}\n',
        'def settle_records_too(a):\n    return build_event_id("withdrawn", ask_id=a)\n',
    ):
        found = violations(
            {**load_sources(), "decision_ingest.py": text + "\n" + extra}
        )
        assert len(found) == 1 and found[0].startswith("decision_ingest.py:"), found
    # the same builder placed in the allowed function is allowed, but may not read automated input
    reading = text.replace(
        '    ask_id = ask["ask_id"]\n    tool_use_id = _tool_use_id(ask_id)',
        '    worker_done = ask["worker_done"]\n    ask_id = ask["ask_id"]\n    tool_use_id = _tool_use_id(ask_id)',
        1,
    )
    assert reading != text
    found = violations({**load_sources(), "decision_ingest.py": reading})
    assert [f for f in found if "reads an automated source" in f], found


READS_ONLY = {
    "comparison": 'def f(e):\n    return e["event"] == "answered"\n',
    "tuple of names": 'CLOSING_EVENTS = ("answered", "withdrawn", "corrected")\n',
    "dict keyed by the name": 'IDS = {"answered": ("ask_id", "ref")}\n',
    "membership": 'def f(e):\n    return e["event"] in ("answered", "withdrawn")\n',
    "annotation": 'def f(ref):\n    return build_event_id("flagged", reason="x", ask_id=1, ref=ref)\n',
    "flagged literal": 'def f():\n    return {"event": "flagged", "reason": "machine_record"}\n',
    "result object": 'def f(found):\n    return AppendResult("duplicate", event=found)\n',
    "other key": 'def f():\n    return {"status": "answered"}\n',
}


@pytest.mark.parametrize("name", sorted(READS_ONLY))
def test_reading_or_naming_a_closing_event_is_not_a_construction_site(
    name: str,
) -> None:
    assert closing_sites(READS_ONLY[name], "decision_fake.py") == []


def test_a_site_is_allowed_only_in_its_own_module_and_function() -> None:
    text = (
        'def selection_path(x):\n    return {"event": "answered"}\n'
        'def helper(x):\n    return {"event": "answered"}\n'
    )
    assert violations(
        {"decision_ingest.py": text}, (("decision_ingest.py", "selection_path"),)
    ) == ["decision_ingest.py:4 builds dict:answered in helper"]
    both = (
        ("decision_ingest.py", "selection_path"),
        ("decision_ingest.py", "helper"),
    )
    assert violations({"decision_ingest.py": text}, both) == []
    # The same function name in the other module is not allowed.
    assert violations(
        {"decision_commands.py": text}, (("decision_ingest.py", "selection_path"),)
    )
    # A nested function of an allowed function is part of that site.
    nested = 'def selection_path():\n    def inner():\n        return {"event": "corrected"}\n'
    assert (
        violations(
            {"decision_ingest.py": nested}, (("decision_ingest.py", "selection_path"),)
        )
        == []
    )


def test_an_allowed_site_may_not_read_asks_json_worker_done_or_decided_events() -> None:
    sources = {
        "decision_commands.py": (
            "def answer(path):\n"
            '    row = read_store(path)["asks"]\n'
            '    if row["resolution"] == "reply_observed":\n'
            '        return {"event": "answered", "via": "worker_done"}\n'
        )
    }
    found = violations(sources, (("decision_commands.py", "answer"),))
    tokens = sorted(item.split(" ")[0].split(":")[-1] for item in found)
    assert tokens == ["read_store", "reply_observed", "resolution", "worker_done"], (
        found
    )
    clean = {
        "decision_commands.py": 'def answer():\n    return {"event": "answered"}\n'
    }
    assert violations(clean, (("decision_commands.py", "answer"),)) == []


def test_an_allowed_site_that_does_not_exist_or_is_not_a_named_path_fails() -> None:
    gone = violations(
        {"decision_ingest.py": "X = 1\n"}, (("decision_ingest.py", "selection_path"),)
    )
    assert gone == ["decision_ingest.py: allowed site selection_path does not exist"]
    other = violations({"decision_view.py": "X = 1\n"}, (("decision_view.py", "show"),))
    assert other == ["decision_view.py: not one of the two named code paths"]


# =========================================================== layer 2: the property test

ID_A = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
ID_SEL = "ask1:6f1c2d40:tu:toolu_sel1"
ID_DSP = "ask1:6f1c2d40:tu:toolu_dsp1"
ID_C = "ask1:9c0ffee0:rec:77778888-3333-4444-5555-666677778888#0"
OPTIONS = [
    {"label": "integration", "description": "the testing branch"},
    {"label": "master", "description": "the production branch"},
]
NOTICES = (
    "\nYou have {n} orchestration messages. Run `orca orchestration check --run run_1`.",
    "\nYou have {n} new orchestration message after delivery d1, which you have not acknowledged.",
    "You have {n} orchestration message. Run `orca orchestration check`.",
)


def an_ask(ask_id: str, kind: str, question: str, options=None, tool=None) -> dict:
    return {
        "ask_id": ask_id,
        "code": dm.short_code(ask_id, set()),
        "kind": kind,
        "question": question,
        "options": options or [],
        "tool_use_id": tool,
        "payload_hash": payload_hash(
            {"kind": kind, "question": question, "options": options or []}
        ),
    }


WORKER_ASKS = [
    an_ask(ID_A, "marker", "Which branch should the fix go to?"),
    an_ask(ID_SEL, "selection", "Which branch?", OPTIONS, "toolu_sel1"),
    an_ask(ID_DSP, "dispatch", "Approve the plan?", None, "toolu_dsp1"),
]
COORDINATOR_ASKS = [
    an_ask(ID_C, "marker", "Merge the integration branch now?"),
    an_ask(ID_DSP, "dispatch", "Approve the plan?", None, "toolu_dsp1"),
]
FIXTURES = {"worker": WORKER_ASKS, "coordinator": COORDINATOR_ASKS}
OWNER_WORDS = ("main", "use master", "approved", "yes, go ahead", "integration")
ANYWHERE = ("[ASK-RELAY]", "[SWEEP-CHANGE]")


def user_text(text: str) -> dict:
    return {"kind": "user_text", "text": text}


def tool_result(tool_use_id: str, text: str, is_error: bool = False) -> dict:
    # A result that is not an error is a stand-in: only a test marked stand_in may build one.
    require_stand_in(is_error)
    return {
        "kind": "tool_result",
        "tool_use_id": tool_use_id,
        "text": text,
        "is_error": is_error,
    }


def random_record(rng: random.Random, asks: list[dict], coordinator: bool) -> dict:
    """One automated record: never an owner's own words."""
    ask = rng.choice([a for a in asks if a["kind"] != "dispatch"])
    code, words = ask["code"], rng.choice(OWNER_WORDS)
    pad = rng.choice(["", " ", "\n", "  \n\n"])
    prefix = rng.choice(dm.MACHINE_PREFIXES)
    member = rng.choice([*dm.MACHINE_PREFIXES, *ANYWHERE])
    notice = rng.choice(NOTICES).format(n=rng.randint(1, 9))
    row = {
        "ask_id": ask["ask_id"],
        "kind": ask["kind"],
        "row_id": "r1",
        "first_seen": "x",
    }
    row.update(question=ask["question"], options=ask["options"])
    makers = [
        # a record that starts with a member of the machine-marker constant
        lambda: user_text(f"{pad}{prefix} {code}: {words}"),
        lambda: user_text(f"{pad}{prefix}\n{code} {words}"),
        # a relay or wake marker anywhere, also inside an Orca notice
        lambda: user_text(
            f"thanks\n{rng.choice(ANYWHERE)} {ask['ask_id']}\n{code}: {words}"
        ),
        lambda: user_text(f"{notice}\n\n{rng.choice(ANYWHERE)} {code}: {words}"),
        lambda: user_text(f"{notice}\n\n{code}: {words}"),
        # the relay body this system sends, and the coordinator's typed copy of an answer
        lambda: user_text(f"\n{notice}\n\n{format_body(row)}"),
        lambda: user_text(f"[COORD-TYPED] {code}: {words}"),
        lambda: user_text(f"{pad}[COORD-TYPED]\n{ask['question']}\n{code}: {words}"),
        # an echo of the question or the full ask id before the code
        lambda: user_text(f"{ask['question']}\n{code}: {words}"),
        lambda: user_text(f"re {ask['ask_id']}\n{code}: {words}"),
        # a nudge, alone or after a code
        lambda: user_text(rng.choice(sorted(dm.NUDGES))),
        lambda: user_text(f"{code}: {rng.choice(sorted(dm.NUDGES)).title()}"),
        lambda: user_text(f"{code} {rng.choice(sorted(dm.NUDGES))}"),
        # a member mentioned in the middle of a line, with the code only mentioned
        lambda: user_text(f"fyi {member} said see {code}"),
        # tool results that are not the person's own selection
        lambda: tool_result("toolu_dsp1", f"{words}"),
        lambda: tool_result("toolu_sel1", "integration", is_error=True),
        lambda: tool_result("toolu_sel1", "The user dismissed the question"),
        lambda: tool_result("toolu_sel1", "Interrupted by user", is_error=True),
        lambda: tool_result("toolu_other", "integration"),
    ]
    if coordinator:
        makers += [
            lambda: user_text(f"[SWEEP-CHANGE] outstanding changed\n{code}: {words}"),
            lambda: user_text(f"{notice}\n\nworker_done issue-1 {code}: {words}"),
        ]
    return rng.choice(makers)()


TRANSCRIPT_PATH = "/home/coder/.claude/projects/-x/6f1c2d40.jsonl"
STAMP = "2026-12-18T09:00:00Z"
REFUSE = (
    dm.refuse_machine_record
)  # the real check, kept for the oracle when a test patches it


def sessions_of(asks: list[dict]) -> list[str]:
    return sorted({a["ask_id"].split(":")[1] for a in asks})


def ask_records(asks: list[dict]) -> list[dict]:
    """The assistant records that made the asks: a marker line, an AskUserQuestion, an orca ask."""
    out = []
    for n, ask in enumerate(asks):
        stamp = f"2026-12-18T08:{n:02d}:00Z"
        if ask["kind"] == "marker":
            uuid = ask["ask_id"].split(":", 3)[3].rsplit("#", 1)[0]
            content = [
                {
                    "type": "text",
                    "text": f"DECISION NEEDED: {ask['question']}\n1. a\n2. b",
                }
            ]
        else:
            uuid = f"asst-{n}"
            if ask["kind"] == "selection":
                tool = {
                    "name": "AskUserQuestion",
                    "input": {
                        "questions": [
                            {"question": ask["question"], "options": ask["options"]}
                        ]
                    },
                }
            else:
                tool = {
                    "name": "Bash",
                    "input": {
                        "command": f"orca orchestration ask --question '{ask['question']}'"
                    },
                }
            content = [{"type": "tool_use", "id": ask["tool_use_id"], **tool}]
        out.append(
            {
                "type": "assistant",
                "uuid": uuid,
                "timestamp": stamp,
                "message": {"content": content},
            }
        )
    return out


def as_record(item: dict, n: int) -> dict:
    """One generated record as the host writes it: a user text, or a tool result."""
    if item["kind"] == "user_text":
        content: object = item["text"]
    else:
        content = [
            {
                "type": "tool_result",
                "tool_use_id": item["tool_use_id"],
                "content": item["text"],
                "is_error": item["is_error"],
            }
        ]
    return {
        "type": "user",
        "uuid": f"user-{n}",
        "timestamp": f"2026-12-18T08:{30 + n % 30:02d}:00Z",
        "message": {"content": content},
    }


def transcripts(fixture: str, seeds: range) -> Iterable[list[dict]]:
    """Generated automated records (no owner record), as abstract items."""
    for seed in seeds:
        rng = random.Random(f"{fixture}:{seed}")
        asks = FIXTURES[fixture]
        yield [
            random_record(rng, asks, fixture == "coordinator")
            for _ in range(rng.randint(3, 14))
        ]


def tick(
    fixture: str, items: list[dict], sessions: list[str] | None = None
) -> list[dict]:
    """Every event the real ingest code produces for the fixture's transcript (all sessions)."""
    asks = FIXTURES[fixture]
    records = [*ask_records(asks), *(as_record(i, n) for n, i in enumerate(items))]
    events = []
    for session in sessions or sessions_of(asks):
        events += di.settle_records(
            records, asks, session=session, transcript=TRANSCRIPT_PATH, at=STAMP
        )
    return events


def closing(events: list[dict]) -> list[dict]:
    return [e for e in events if e["event"] in CLOSING]


def passed_off_as_a_person(events: list[dict], asks: list[dict]) -> list[dict]:
    """Flags that present words the machine-marker check refuses as a worker-session reply."""
    by_id = {a["ask_id"]: a for a in asks}
    return [
        e
        for e in events
        if e["event"] == "flagged"
        and e["reason"] == "unverified_source"
        and REFUSE(e["words"], by_id[e["ask_id"]])
    ]


@pytest.mark.parametrize("fixture", sorted(FIXTURES))
@pytest.mark.stand_in
def test_random_automated_transcripts_produce_zero_closing_events(fixture: str) -> None:
    asks = FIXTURES[fixture]
    count = machine_flags = 0
    for items in transcripts(fixture, range(300)):
        count += len(items)
        events = tick(fixture, items)
        assert closing(events) == [], items
        assert passed_off_as_a_person(events, asks) == [], items
        machine_flags += sum(e.get("reason") == "machine_record" for e in events)
    assert count > 1000  # the generator really produced records
    assert machine_flags > 100  # and the machine records really reached the flag path


@pytest.mark.parametrize("fixture", sorted(FIXTURES))
def test_every_machine_marker_alone_closes_nothing(fixture: str) -> None:
    asks = FIXTURES[fixture]
    code = asks[0]["code"]
    texts = [f"{m} {code}: main" for m in dm.MACHINE_PREFIXES]
    texts += [f"hello\n{m} {code}: main" for m in ANYWHERE]
    texts += [n.format(n=2) + f"\n{code}: main" for n in NOTICES]
    texts += [*dm.NUDGES, *(f"{code}: {n}" for n in dm.NUDGES)]
    for text in texts:  # one record each, so no record can hide another
        events = tick(fixture, [{"kind": "user_text", "text": text}])
        assert closing(events) == [], text
        assert passed_off_as_a_person(events, asks) == [], text


@pytest.mark.parametrize("fixture", sorted(FIXTURES))
@pytest.mark.stand_in
def test_a_stand_in_worker_session_reply_even_a_person_s_is_never_a_close(
    fixture: str,
) -> None:
    """Version 1: the harness sees a close when there is one, and a person's words are none."""
    asks = FIXTURES[fixture]
    ask = asks[0]
    session = ask["ask_id"].split(":")[1]
    owner = user_text(f"{ask['code']}: use main")
    events = tick(fixture, [owner], [session])
    candidates = [
        a["ask_id"]
        for a in asks
        if a["ask_id"].split(":")[1] == session and a["kind"] != "selection"
    ]
    assert closing(events) == []
    assert [(e["reason"], e["ask_id"]) for e in events] == [
        ("unverified_source", c) for c in candidates
    ]
    assert all(e["words"] == owner["text"] for e in events)
    assert all(e["candidates"] == candidates for e in events)
    if fixture == "worker":  # the positive control: a valid selection result does close
        (done,) = closing(tick(fixture, [tool_result("toolu_sel1", "integration")]))
        assert (done["event"], done["ask_id"], done["channel"], done["answer"]) == (
            "answered",
            ID_SEL,
            "selection",
            "integration",
        )


@pytest.mark.stand_in
def test_the_property_test_fails_when_the_machine_marker_check_is_removed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The control: without the check, machine records surface as a person's unverified words."""
    monkeypatch.setattr(di, "refuse_machine_record", lambda text, ask=None: None)
    asks = FIXTURES["worker"]
    leaked = sum(
        bool(passed_off_as_a_person(tick("worker", items), asks))
        for items in transcripts("worker", range(50))
    )
    assert leaked > 20


@pytest.mark.stand_in
def test_the_fold_of_a_tick_that_closed_nothing_leaves_every_ask_open(
    tmp_path: Path,
) -> None:
    """The ticks' events written beside the asked events: every ask stays outstanding."""
    root = tmp_path / "worktrees"
    root.mkdir()
    assert tmp_path.resolve() in root.resolve().parents
    asked = [
        ask_event(
            n, ask_id=a["ask_id"], event_id=f"asked:{a['ask_id']}", code=a["code"]
        )
        for n, a in enumerate(WORKER_ASKS, 1)
    ]
    for n, items in enumerate(transcripts("worker", range(40))):
        events = tick("worker", items)
        assert closing(events) == []
        # the tick's writer, as append sets it; one line per event id (a second result for one
        # tool use is a conflict the writer refuses, tested with the writer)
        written = [
            {**e, "by": di.BY}
            for e in {e["event_id"]: e for e in reversed(events)}.values()
        ]
        path = write_source(root, f"s{n}.jsonl", [*asked, *written])
        out = df.fold([(f"s{n}.jsonl", read_source(path))])
        assert sorted(r.ask_id for r in out.outstanding) == sorted(
            a["ask_id"] for a in WORKER_ASKS
        )
        assert out.resolved == []


@pytest.mark.stand_in
def test_a_stand_in_dispatch_tool_result_closes_nothing_even_when_it_reads_like_an_answer(
    tmp_path: Path,
) -> None:
    """Requirements 7.7: a Dispatch ask's tool result carries the coordinator's reply, never the
    owner's. Dispatch asks close only by an owner answer, so no result text, label or success
    flag makes an ``answered`` event, and the entry stays open in the fold."""
    dispatch = WORKER_ASKS[2]
    assert dispatch["kind"] == "dispatch"
    labelled = {
        **dispatch,
        "options": OPTIONS,
    }  # even a Dispatch ask that lists options
    for text in ("approved", "integration", "q-" + "0" * 6 + ": yes", ""):
        result = block(text, "toolu_dsp1", is_error=False)
        for ask in (dispatch, labelled):
            assert (
                di.selection_answer(result, ask, transcript=TRANSCRIPT_PATH, at=STAMP)
                is None
            )
        events = tick("worker", [tool_result("toolu_dsp1", text)])
        assert closing(events) == [] and events == []
    root = tmp_path / "worktrees"
    root.mkdir()
    asked = ask_event(
        3, ask_id=ID_DSP, event_id=f"asked:{ID_DSP}", code=dispatch["code"]
    )
    out = fold_of(root, [asked])
    assert [r.ask_id for r in out.outstanding] == [ID_DSP] and out.resolved == []


# ============================================================== layer 3: the fold

_counter = itertools.count()


@pytest.fixture
def root(tmp_path: Path) -> Path:
    path = tmp_path / "worktrees"
    path.mkdir()
    assert (
        tmp_path.resolve() in path.resolve().parents
    )  # every writable root is temporary
    return path


def fold_of(root: Path, events: list[dict], registered=()) -> df.Fold:
    """Fold ``events`` written into one fresh ``Coordinator.jsonl`` under ``root``.

    The file is the Coordinator's own: the only source a ``chat`` closer is released from
    (``decision_fold._released``). A closer in a worker source is tested with ``fold_from``.
    """
    folder = root / f"c{next(_counter)}"
    folder.mkdir()
    name = "Coordinator.jsonl"
    return df.fold(
        [(name, read_source(write_source(folder, name, events)))],
        registered=registered,
    )


def fold_from(root: Path, name: str, events: list[dict]) -> df.Fold:
    """Fold ``events`` written into one fresh source file called ``name`` (a worker's, say)."""
    folder = root / f"c{next(_counter)}"
    folder.mkdir()
    return df.fold([(name, read_source(write_source(folder, name, events)))])


def flag_names(out: df.Fold) -> list[str]:
    return sorted(f.name for f in out.flags)


def stays_open(out: df.Fold) -> bool:
    return [r.ask_id for r in out.outstanding] == [ASK] and out.resolved == []


ANNOTATION_BUILDERS = {
    "flagged": lambda reason: envelope(
        "flagged",
        reason=reason,
        candidates=[ASK],
        words="approved",
        evidence=RECORD_EVIDENCE,
        offset=0,
        event_id=build_event_id("flagged", reason=reason, ask_id=ASK, ref="r1"),
    ),
    "classified": lambda _: envelope(
        "classified",
        category="a",
        complexity="b",
        taxonomy_version="t/1",
        event_id=f"classified:{ASK}:t/1",
    ),
    "decided": lambda _: envelope(
        "decided",
        pipeline="quick",
        config="q1",
        attempt="a1",
        answer="approve it",
        tokens=10,
        seconds=1.5,
        result_ref=None,
        status="succeeded",
        event_id=f"decided:{ASK}:quick:q1:a1",
        by="decide:q1",
    ),
    "repaired": lambda _: envelope(
        "repaired",
        ask_id=None,
        source=W,
        evidence_copy="/x",
        valid_bytes=0,
        event_id="repaired:issue-989.jsonl:t",
        by="repair",
    ),
    "source_retired": lambda _: envelope(
        "source_retired",
        source=W,
        retired_at=T1,
        event_id=f"source_retired:{ASK}:{W}",
        by="retire",
    ),
}


def test_every_annotation_kind_is_covered_by_a_builder() -> None:
    assert set(ANNOTATION_BUILDERS) == set(rec.ANNOTATIONS)
    for builder in ANNOTATION_BUILDERS.values():
        built = builder("hash_mismatch")
        assert not isinstance(validate_line(encode(built)), Problem), built


@pytest.mark.parametrize("kind", sorted(rec.ANNOTATIONS))
def test_an_annotation_never_closes_an_open_entry(root: Path, kind: str) -> None:
    reasons = rec.FLAG_REASONS if kind == "flagged" else ("hash_mismatch",)
    notes = [ANNOTATION_BUILDERS[kind](reason) for reason in reasons]
    out = fold_of(root, [ask_event(), *notes])
    assert stays_open(out)
    assert out.rows[0].status == "open"
    assert flag_names(out) == []  # an annotation is not a computed flag either


def test_all_annotation_kinds_together_leave_the_entry_open(root: Path) -> None:
    notes = [
        ANNOTATION_BUILDERS[k](r)
        for k in rec.ANNOTATIONS
        for r in (rec.FLAG_REASONS if k == "flagged" else ("x",))
    ]
    assert stays_open(fold_of(root, [ask_event(), *notes]))


RESOLUTION_VALUES = (
    "pending",
    "reply_observed",
    "coverage_excluded",
    "cancelled",
    "closed_unanswered",
)
AUTOMATED_NAMES = (
    "worker_done",
    "worker_completed",
    "recommendation",
    "model_recommendation",
    "nudge",
    "missing_scan",
    "scan_missing",
    "retired",
    "brand_new",
    *RESOLUTION_VALUES,
)


@pytest.mark.parametrize("name", AUTOMATED_NAMES)
def test_an_unknown_event_name_never_closes_even_when_it_looks_like_an_answer(
    root: Path, name: str
) -> None:
    unknown = envelope(
        name,
        answer="approved",
        channel="chat",
        match="bound_code",
        status="answered",
        resolution=name,
        evidence=RECORD_EVIDENCE,
        evidence_at=T2,
        event_id=f"{name}:{ASK}",
        by="coordinator:COORD",
    )
    assert stays_open(fold_of(root, [ask_event(), unknown]))


@pytest.mark.parametrize("resolution", RESOLUTION_VALUES)
def test_an_asks_json_resolution_value_on_any_annotation_leaves_the_entry_open(
    root: Path, resolution: str
) -> None:
    carriers = [
        envelope(
            "flagged",
            reason="unverified_source",
            candidates=[ASK],
            words=resolution,
            evidence=None,
            resolution=resolution,
            event_id=f"flagged:unverified_source:{ASK}:{resolution}",
        ),
        ANNOTATION_BUILDERS["decided"]("x")
        | {"resolution": resolution, "status": None},
        ANNOTATION_BUILDERS["source_retired"]("x") | {"resolution": resolution},
    ]
    assert stays_open(fold_of(root, [ask_event(), *carriers]))


@pytest.mark.parametrize("status", sorted(rec.DECIDED_STATUSES))
def test_a_model_recommendation_never_closes_and_leaves_the_human_status_alone(
    root: Path, status: str
) -> None:
    decided = ANNOTATION_BUILDERS["decided"]("x") | {
        "status": status,
        "answer": "approve",
    }
    out = fold_of(root, [ask_event(), decided])
    assert stays_open(out)
    # After the owner answers, a later recommendation changes nothing either.
    answer = close_event(ref="c1", answer="master", evidence_at=T1)
    out = fold_of(
        root, [ask_event(), answer, decided | {"event_id": decided["event_id"] + "2"}]
    )
    (done,) = out.resolved
    assert (done.answer, done.channel, done.status) == ("master", "chat", "answered")


@pytest.mark.parametrize("nudge", sorted(dm.NUDGES))
def test_a_nudge_never_closes_whether_flagged_or_forged_as_an_answer(
    root: Path, nudge: str
) -> None:
    flagged = ANNOTATION_BUILDERS["flagged"]("context_request") | {"words": nudge}
    forged = close_event(
        ref="n1", channel="worker_session", by="engine:asks", answer=nudge
    )
    out = fold_of(root, [ask_event(), flagged, forged])
    assert [r.ask_id for r in out.outstanding] == [ASK] and out.resolved == []
    assert flag_names(out) == ["invalid_close"]


def test_worker_completion_after_a_registered_worktree_is_gone_leaves_the_entry_open(
    root: Path,
) -> None:
    done = envelope("worker_done", event_id="worker_done:1", by="engine:asks")
    retired = ANNOTATION_BUILDERS["source_retired"]("x")
    out = fold_of(root, [ask_event(), done, retired])
    assert stays_open(out)


def test_a_missing_scan_leaves_the_entry_open_and_the_fold_incomplete(
    root: Path,
) -> None:
    present = Source("issue-989", root / "issue-989")
    absent = Source("issue-1", root / "issue-1")
    path = write_source(root, W, [ask_event()])
    out = df.fold([(W, read_source(path))], registered=[present, absent])
    assert [r.ask_id for r in out.outstanding] == [ASK] and out.resolved == []
    assert out.complete is False
    assert out.coverage["issue-1.jsonl"] == "missing_source"
    empty = df.fold([("e.jsonl", ReadResult())], registered=[absent])
    assert (
        empty.outstanding == [] and empty.complete is False
    )  # nothing is claimed answered


# ============================================== the authority table (requirements 7.1)

AGENT_LOGINS = (
    "agent:claude",
    "claude",
    "worker:issue-989",
    "ironbelly",
    "decide:q1",
    "bot@example.com",
)
FORGED_HUMAN = {
    "human": True,
    "is_human": True,
    "origin": {"kind": "human"},
    "turnOrigin": "human",
    "promptSource": "typed",
}


def invalid(out: df.Fold, closing: dict) -> bool:
    flagged = [f for f in out.flags if f.name == "invalid_close"]
    return (
        stays_open(out)
        and len(flagged) == 1
        and closing["event_id"] in flagged[0].detail
        and out.rows[0].flags == ("invalid_close",)
    )


def test_selection_row_closes_only_as_the_engine_with_a_tool_result(root: Path) -> None:
    good = close_event(
        ref="toolu_1", channel="selection", answer="integration", evidence_at=T1
    )
    assert good["by"] == "engine:asks"
    out = fold_of(root, [ask_event(), good])
    (done,) = out.resolved
    assert (done.channel, done.by, done.match, done.answer) == (
        "selection",
        "engine:asks",
        "tool_result",
        "integration",
    )
    assert out.outstanding == [] and flag_names(out) == []


@pytest.mark.parametrize("by", ["coordinator:COORD", "dashboard:alice", *AGENT_LOGINS])
def test_selection_row_by_anyone_but_the_engine_is_an_invalid_close(
    root: Path, by: str
) -> None:
    bad = close_event(ref="toolu_1", channel="selection", by=by, **FORGED_HUMAN)
    assert invalid(fold_of(root, [ask_event(), bad]), bad)


@pytest.mark.parametrize("kind", ["withdrawn", "corrected"])
def test_a_withdrawal_or_correction_can_never_use_the_selection_channel(
    root: Path, kind: str
) -> None:
    line = (
        close_event("withdrawn", ref="w1", channel="selection")
        if kind == "withdrawn"
        else correction("answered:x", channel="selection")
    )
    checked = validate_line(encode(line))
    assert isinstance(checked, Problem) and checked.reason == "bad_field:channel"
    assert not append(root / "refused.jsonl", line, by=line["by"]).ok


def test_worker_session_row_never_closes_in_version_one(root: Path) -> None:
    assert rec.WORKER_SESSION_CLOSURE_RELEASED is False
    for n, by in enumerate(["engine:asks", "coordinator:COORD", *AGENT_LOGINS]):
        bad = close_event(
            ref=f"s{n}", channel="worker_session", by=by, answer="yes", **FORGED_HUMAN
        )
        assert invalid(fold_of(root, [ask_event(), bad]), bad), by


def test_chat_row_closes_for_a_coordinator_writer_for_all_three_closing_events(
    root: Path,
) -> None:
    answered = close_event(ref="c1", answer="master", evidence_at=T1)
    withdrawn = close_event("withdrawn", ref="c2", evidence_at=T1)
    for line, status in ((answered, "answered"), (withdrawn, "withdrawn")):
        out = fold_of(root, [ask_event(), line])
        (done,) = out.resolved
        assert (done.status, done.channel, done.by) == (
            status,
            "chat",
            "coordinator:COORD",
        )
    fixed = correction(answered["event_id"], status="answered", answer="integration")
    out = fold_of(root, [ask_event(), answered, fixed])
    assert [(r.answer, r.via) for r in out.resolved] == [("integration", "corrected")]


@pytest.mark.parametrize(
    "by", ["engine:asks", "coordinator:", "dashboard:alice", "relay", *AGENT_LOGINS]
)
@pytest.mark.parametrize("kind", ["answered", "withdrawn"])
def test_chat_row_by_anyone_but_a_coordinator_is_an_invalid_close(
    root: Path, by: str, kind: str
) -> None:
    bad = close_event(kind, ref="c1", by=by, **FORGED_HUMAN)
    assert invalid(fold_of(root, [ask_event(), bad]), bad)


@pytest.mark.parametrize("by", ["engine:asks", "dashboard:alice", *AGENT_LOGINS])
def test_a_correction_by_anyone_but_a_coordinator_is_an_invalid_close(
    root: Path, by: str
) -> None:
    first = close_event(ref="c1", answer="master", evidence_at=T1)
    bad = correction(first["event_id"], by=by, **FORGED_HUMAN)
    out = fold_of(root, [ask_event(), first, bad])
    assert [(r.answer, r.via) for r in out.resolved] == [("master", "answered")]
    assert [f.name for f in out.flags] == ["invalid_close"]
    assert out.flags[0].detail == (bad["event_id"],)


@pytest.mark.parametrize(
    "by",
    ["coordinator:COORD", "engine:asks", "relay", "relay:coordinator", *AGENT_LOGINS],
)
def test_relay_row_has_no_writer_in_version_one(root: Path, by: str) -> None:
    bad = close_event(ref="r1", channel="relay", by=by, **FORGED_HUMAN)
    assert invalid(fold_of(root, [ask_event(), bad]), bad)


@pytest.mark.parametrize(
    "by",
    [
        "dashboard:alice",
        "dashboard:",
        "coordinator:COORD",
        "engine:asks",
        *AGENT_LOGINS,
    ],
)
def test_dashboard_row_does_not_close_while_it_is_not_released(
    root: Path, by: str
) -> None:
    assert rec.DASHBOARD_ANSWERS_RELEASED is False
    bad = close_event(ref="d1", channel="dashboard", by=by, **FORGED_HUMAN)
    assert invalid(fold_of(root, [ask_event(), bad]), bad)


def test_a_released_dashboard_row_still_needs_an_authenticated_dashboard_login(
    root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(rec, "DASHBOARD_ANSWERS_RELEASED", True)
    ok = close_event(ref="d1", channel="dashboard", by="dashboard:alice", answer="yes")
    assert [r.channel for r in fold_of(root, [ask_event(), ok]).resolved] == [
        "dashboard"
    ]
    for n, by in enumerate(
        ["dashboard:", "coordinator:COORD", "engine:asks", *AGENT_LOGINS]
    ):
        bad = close_event(ref=f"d{n + 2}", channel="dashboard", by=by, **FORGED_HUMAN)
        assert invalid(fold_of(root, [ask_event(), bad]), bad), by


def test_a_forged_human_boolean_never_makes_a_close_valid(root: Path) -> None:
    """Truth comes from the channel and the writer, never from a flag inside the event."""
    bare = close_event(ref="c1", by="agent:claude")
    forged = close_event(ref="c1", by="agent:claude", **FORGED_HUMAN)
    for line in (bare, forged):
        assert invalid(fold_of(root, [ask_event(), line]), line)
    real = close_event(ref="c2")
    with_flags = close_event(ref="c2", **FORGED_HUMAN)
    assert fold_of(root, [ask_event(), real]).resolved[0].answer == (
        fold_of(root, [ask_event(), with_flags]).resolved[0].answer
    )


@pytest.mark.parametrize(
    "by", ["coordinator", "Coordinator:COORD", " coordinator:COORD", "x:coordinator:y"]
)
def test_a_writer_name_that_only_looks_like_a_coordinator_is_not_one(
    root: Path, by: str
) -> None:
    bad = close_event(ref="u1", by=by)
    assert invalid(fold_of(root, [ask_event(), bad]), bad)


def test_a_machine_close_on_one_ask_never_closes_it_while_a_real_close_counts(
    root: Path,
) -> None:
    other = ask_event(2)
    good = close_event(ref="g1", answer="master", evidence_at=T1)
    fake = close_event(ref="f1", ask_id=other["ask_id"], by="engine:asks", answer="x")
    out = fold_of(root, [ask_event(), other, good, fake])
    assert [r.ask_id for r in out.outstanding] == [other["ask_id"]]
    assert [r.ask_id for r in out.resolved] == [ASK]


# ========================== Task 20: the `asks answer` closer (checks B, G, K, M-6, M-8, M-3)
#
# The real command, the real fold, real files under ``tmp_path`` (``tm.AnswerWorld`` asserts every
# writable root is temporary). The transcripts are stand-ins built with the fields of a live record
# (``cwd``, ``sessionId``, ...); no test here builds a tool result, so none carries ``stand_in``.


@pytest.fixture
def aw(tmp_path: Path, monkeypatch) -> tm.AnswerWorld:
    return tm.AnswerWorld(tmp_path, monkeypatch)


def snapshot(world: tm.AnswerWorld) -> dict[str, bytes]:
    """Every file under the worktrees and the transcripts: a refused answer changes none of them."""
    return {str(p): p.read_bytes() for p in world.base.rglob("*") if p.is_file()} | {
        str(p): p.read_bytes() for p in world.projects.rglob("*") if p.is_file()
    }


def test_check_b_one_closure_per_answered_ask_with_exact_bytes_evidence_and_channel(aw):
    aw.write_asks(tm.real_ask(1), tm.real_ask(2), tm.real_ask(3))
    words = {1: "main \u2014 \u00fcber alles", 2: "skip it,\nbut keep the log"}
    for n, text in words.items():
        code, out = aw.say(f"q-{n:06x}", f"q-{n:06x}: {text}", f"rec-{n}")
        assert (code, out["status"]) == (0, "applied")
    assert [(e["event"], e["ask_id"]) for e in aw.lines()] == [
        ("answered", tm.ask_id(1)),
        ("answered", tm.ask_id(2)),
    ]
    out = aw.folded()
    assert [r.ask_id for r in out.outstanding] == [tm.ask_id(3)]
    done = {r.ask_id: r for r in out.resolved}
    assert set(done) == {tm.ask_id(1), tm.ask_id(2)}
    shown = str(aw.projects / "folder" / f"{tm.COORD_SESSION}.jsonl")
    for n, text in words.items():
        r = done[tm.ask_id(n)]
        assert r.answer == text  # the exact bytes of the bound span
        assert (r.channel, r.by, r.match, r.via, r.status) == (
            "chat",
            tm.COORD_BY,
            "bound_code",
            "answered",
            "answered",
        )
        assert r.evidence == {"record_uuid": f"rec-{n}", "transcript": shown}
        assert (r.evidence_at, r.source) == (tm.OWNER_TIME, "Coordinator.jsonl")
        assert r.seconds is not None and r.seconds_reason is None
    # the answer lives in the resolved history only, never in a row of the outstanding list
    assert not any(hasattr(row, "answer") for row in out.rows)


def test_check_b_the_same_result_after_a_restart_and_a_second_run_writes_nothing(aw):
    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
    aw.say("q-000001", "q-000001: approved")
    first, held = aw.folded().to_json(), aw.coord_source.read_bytes()
    assert (
        aw.folded().to_json() == first
    )  # a restart: the files read again by a new fold
    again = aw.say("q-000001", "q-000001: approved")
    assert (again[0], again[1]["status"]) == (0, "duplicate")
    assert aw.coord_source.read_bytes() == held and aw.folded().to_json() == first


def test_check_g_a_withdrawal_is_recorded_as_withdrawn_and_never_counted_as_an_answer(
    aw,
):
    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
    text = "q-000001: drop this one, it is not needed"
    code, out = aw.say("q-000001", text, "rec-w", "--withdraw")
    assert (code, out["status"]) == (0, "applied")
    (line,) = aw.lines()
    assert (line["event"], line["channel"], line["match"]) == (
        "withdrawn",
        "chat",
        "bound_code",
    )
    assert (line["answer"], line["reason"]) == ("drop this one, it is not needed", text)
    out_fold = aw.folded()
    (done,) = out_fold.resolved
    assert (done.status, done.via, done.seconds, done.seconds_reason) == (
        "withdrawn",
        "withdrawn",
        None,
        None,
    )
    assert [r.ask_id for r in out_fold.outstanding] == [tm.ask_id(2)]
    assert not any(e["event"] == "answered" for e in aw.lines())

    # an answer after a withdrawal is not refused: the fold shows double_close until a correction
    assert aw.say("q-000001", "q-000001: no, approve it after all", "rec-a")[0] == 0
    names = [f.name for f in aw.folded().flags if f.ask_id == tm.ask_id(1)]
    assert names == ["double_close"]
    fixed = aw.say(
        "q-000001", "q-000001: approved, final", "rec-c", "--corrects", line["event_id"]
    )
    assert (fixed[0], fixed[1]["status"]) == (0, "applied")
    after = aw.folded()
    assert [f.name for f in after.flags if f.ask_id == tm.ask_id(1)] == []
    (settled,) = [r for r in after.resolved if r.ask_id == tm.ask_id(1)]
    assert (settled.status, settled.via, settled.answer) == (
        "answered",
        "corrected",
        "approved, final",
    )


def test_a_correction_must_name_a_closing_line_of_that_ask_and_excludes_withdraw(aw):
    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
    assert aw.say("q-000002", "q-000002: yes", "rec-2")[0] == 0
    held = snapshot(aw)
    other = aw.lines()[0]["event_id"]  # a closing line of ask 2, named for ask 1
    code, out = aw.say("q-000001", "q-000001: yes", "rec-x", "--corrects", other)
    assert (code, out["reason"]) == (2, "unmatched")
    code, out = aw.say("q-000001", "q-000001: yes", "rec-x", "--corrects", "answered:x")
    assert (code, out["reason"]) == (2, "unmatched")
    path = aw.transcript(aw.owner("rec-y", "q-000001: yes"))
    both = aw.run("q-000001", path, "rec-y", "--withdraw", "--corrects", other)
    assert both.exit_code == 2 and "exclude each other" in both.output
    assert {k: v for k, v in snapshot(aw).items() if "folder" not in k} == {
        k: v for k, v in held.items() if "folder" not in k
    }


def test_check_k_the_owner_answer_in_the_coordinator_chat_closes_exactly_the_matched_entry(
    aw,
):
    aw.write_asks(tm.real_ask(1), tm.real_ask(2), tm.real_ask(3))
    before = {r.ask_id: r for r in aw.folded().rows}
    assert aw.say("q-000002", "q-000002: use master")[0] == 0
    after = {r.ask_id: r for r in aw.folded().rows}
    assert after[tm.ask_id(2)].status == "answered"
    for n in (1, 3):
        assert after[tm.ask_id(n)] == before[tm.ask_id(n)]
    (line,) = aw.lines()
    assert line["ask_id"] == tm.ask_id(2)


WORKER_SESSION = tm.SESSION


def test_check_k_the_paired_fixture_applies_from_the_coordinator_and_not_from_a_worker(
    aw,
):
    """Identical valid answer text, bound code and question hash in two transcripts."""
    aw.write_asks(tm.real_ask(1))
    words = "q-000001: approved"
    coordinator = aw.transcript(aw.assistant(), aw.owner("rec-1", words))
    worker = aw.transcript(
        aw.assistant("w-0", cwd=aw.wt, session=WORKER_SESSION),
        aw.owner("rec-1", words, cwd=aw.wt, session=WORKER_SESSION),
        session=WORKER_SESSION,
    )
    held = snapshot(aw)
    refused = aw.run("q-000001", worker, "rec-1")
    assert refused.exit_code == 2
    assert json.loads(refused.output)["reason"] == "not_coordinator_transcript"
    assert snapshot(aw) == held and aw.coord_source.read_bytes() == b""
    assert tm.status_of(aw) == {tm.ask_id(1): "open"}

    applied = aw.run("q-000001", coordinator, "rec-1")
    assert (applied.exit_code, json.loads(applied.output)["status"]) == (0, "applied")
    (line,) = aw.lines()
    assert line["payload_hash"] == tm.real_ask(1)["payload_hash"]
    assert tm.status_of(aw) == {tm.ask_id(1): "answered"}


def build_untrusted(aw: tm.AnswerWorld, name: str) -> tuple[Path, str]:
    """A transcript path that is not the coordinator's own, and the token it must give."""
    words = "q-000001: approved"
    good = aw.owner("rec-1", words)
    if name == "worker cwd":
        record = aw.owner("rec-1", words, cwd=aw.wt)
    elif name == "other session id":
        record = aw.owner("rec-1", words, session="not-the-file-name")
    elif name == "no cwd":
        record = {k: v for k, v in good.items() if k != "cwd"}
    elif name == "no session id":
        record = {k: v for k, v in good.items() if k != "sessionId"}
    elif name == "relative cwd":
        record = aw.owner("rec-1", words, cwd="Coordinator")
    else:
        record = good
    path = aw.transcript(aw.assistant(), record)
    if name == "symbolic link":
        link = path.with_name("link.jsonl")
        link.symlink_to(path)
        return link, "not_coordinator_transcript"
    if name == "wrong suffix":
        return path.rename(path.with_suffix(".json")), "not_coordinator_transcript"
    if name == "missing file":
        return path.with_name("gone.jsonl"), "not_coordinator_transcript"
    if name == "directory":
        folder = path.with_name("dir.jsonl")
        folder.mkdir()
        return folder, "not_coordinator_transcript"
    if name == "record not in the file":
        return path.with_name(path.name), "record_not_found"
    return path, "not_coordinator_transcript"


UNTRUSTED = (
    "worker cwd",
    "other session id",
    "no cwd",
    "no session id",
    "relative cwd",
    "symbolic link",
    "wrong suffix",
    "missing file",
    "directory",
    "record not in the file",
)


@pytest.mark.parametrize("name", UNTRUSTED)
def test_a_transcript_that_is_not_the_coordinator_s_own_is_refused_and_writes_nothing(
    aw, name
):
    aw.write_asks(tm.real_ask(1))
    path, token = build_untrusted(aw, name)
    held = snapshot(aw)
    uuid = "rec-2" if name == "record not in the file" else "rec-1"
    result = aw.run("q-000001", path, uuid)
    assert (result.exit_code, json.loads(result.output)["reason"]) == (2, token)
    assert snapshot(aw) == held
    assert tm.status_of(aw) == {tm.ask_id(1): "open"}


@pytest.mark.parametrize(
    ("channel", "reason"),
    [("relay", "relay_deferred"), ("dashboard", "dashboard_not_released")],
)
def test_the_relay_and_dashboard_channels_exit_2_and_write_nothing(aw, channel, reason):
    aw.write_asks(tm.real_ask(1))
    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
    held = snapshot(aw)
    result = aw.run("q-000001", path, "rec-1", channel=channel)
    assert (result.exit_code, json.loads(result.output)["reason"]) == (2, reason)
    assert snapshot(aw) == held


def test_the_dashboard_channel_is_not_taken_here_even_after_its_constant_is_released(
    aw,
):
    aw.write_asks(tm.real_ask(1))
    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
    aw.monkeypatch.setattr(rec, "DASHBOARD_ANSWERS_RELEASED", True)
    held = snapshot(aw)
    result = aw.run("q-000001", path, "rec-1", channel="dashboard")
    assert (result.exit_code, json.loads(result.output)["reason"]) == (
        2,
        "unsupported_channel",
    )
    assert snapshot(aw) == held


def test_a_worker_session_channel_is_not_a_channel_of_this_command(aw):
    aw.write_asks(tm.real_ask(1))
    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
    held = snapshot(aw)
    result = aw.run("q-000001", path, "rec-1", channel="worker_session")
    assert result.exit_code == 2 and "worker_session" in result.output
    assert snapshot(aw) == held


@pytest.mark.parametrize("where", ["wt", "main"])
def test_the_command_run_outside_the_coordinator_checkout_is_refused(aw, where):
    aw.write_asks(tm.real_ask(1))
    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
    aw.monkeypatch.chdir(getattr(aw, where))
    held = snapshot(aw)
    result = aw.run("q-000001", path, "rec-1")
    assert (result.exit_code, json.loads(result.output)["reason"]) == (
        2,
        "not_coordinator_checkout",
    )
    assert snapshot(aw) == held


@pytest.mark.parametrize(
    ("kept", "token"),
    [
        (("main", "wt"), "coordinator_checkout_missing"),
        (("main", "coord", "coord"), "coordinator_checkout_ambiguous"),
    ],
)
def test_no_single_coordinator_checkout_is_a_failure_that_writes_nothing(
    aw, kept, token
):
    aw.write_asks(tm.real_ask(1))
    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
    where = {"main": aw.main, "wt": aw.wt, "coord": aw.coord}
    branch = {"main": "master", "wt": "ironbelly/issue-989", "coord": "Coordinator"}
    entries = []
    for i, name in enumerate(kept):
        folder = where[name] if kept.count(name) == 1 else aw.base / f"extra{i}"
        entries.append((folder, branch[name]))
    aw.git.listing = tm.porcelain(*entries)
    held = snapshot(aw)
    result = aw.run("q-000001", path, "rec-1")
    assert (result.exit_code, json.loads(result.output)["reason"]) == (3, token)
    assert snapshot(aw) == held


def is_read_only_git(argv: list[str]) -> bool:
    """The three shapes of the Coordinator lookup (design 5, requirements 6.2)."""
    if argv == ["git", "remote", "get-url", "origin"]:
        return True
    return (
        argv[:2] == ["git", "-C"]
        and argv[2].startswith("/")
        and argv[3:]
        in (["remote", "get-url", "origin"], ["worktree", "list", "--porcelain"])
    )


def test_the_answer_makes_only_the_three_read_only_git_calls_and_no_orca_call(aw):
    aw.write_asks(tm.real_ask(1))
    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
    started: list[list[str]] = []

    def recorder(
        argv, *args, **kwargs
    ):  # ``subprocess.run`` as ``relay.origin_repo_name`` uses it
        started.append(list(argv))
        return subprocess.CompletedProcess(
            argv,
            0,
            stdout="https://github.com/IronbellyOrg/IronClaude.git\n",
            stderr="",
        )

    def no_orca(*args, **kwargs):
        raise AssertionError("an Orca call")

    aw.monkeypatch.setattr(subprocess, "run", recorder)
    aw.monkeypatch.setattr(asks_commands, "orca_runner", no_orca)
    result = aw.run("q-000001", path, "rec-1")
    assert result.exit_code == 0, result.output
    seen = [["git", *argv] for argv in aw.git.seen] + started
    assert seen and all(is_read_only_git(argv) for argv in seen), seen
    assert not any("orca" in part for argv in seen for part in argv)
    assert not any(
        word in argv
        for argv in seen
        for word in ("commit", "push", "add", "stash", "fetch")
    )
    assert (
        len(aw.lines()) == 1
    )  # the one ledger line, and nothing else was written there


def test_the_read_only_shape_check_fails_on_a_write_shape():
    for bad in (
        ["git", "add", "-A"],
        ["git", "-C", "/x", "stash"],
        ["git", "-C", "relative", "remote", "get-url", "origin"],
        ["orca", "worktree", "list"],
    ):
        assert not is_read_only_git(bad)


# ----------------------------------------------- damage (M-6): what an answer may and may not need


def damage_mirror(world: tm.AnswerWorld, line: bytes = b"{not json\n") -> Path:
    """A retired worktree's mirror in the Coordinator folder holding one unreadable line."""
    mirror = world.coord / ".dev" / "decisions" / "issue-5.jsonl"
    mirror.write_bytes(line)
    return mirror


def test_m6_an_answer_succeeds_when_unrelated_lines_of_the_ledger_are_damaged(aw):
    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
    damage_mirror(aw)
    aw.coord_source.write_bytes(b"a damaged line in the target source\n")
    code, out = aw.say("q-000001", "q-000001: approved")
    assert (code, out["status"]) == (0, "applied")
    assert [e["event"] for e in read_source(aw.coord_source).events] == ["answered"]
    assert tm.status_of(aw) == {tm.ask_id(1): "answered", tm.ask_id(2): "open"}


def test_m6_an_answer_exits_3_and_appends_nothing_when_the_asked_line_cannot_be_read(
    aw,
):
    path = aw.write_asks(tm.real_ask(1))
    path.write_bytes(b"{the asked line is damaged\n")
    held = snapshot(aw)
    code, out = aw.say("q-000001", "q-000001: approved")
    assert (code, out["status"], out["reason"]) == (3, "failed", "damaged_source")
    assert aw.coord_source.read_bytes() == b""
    assert {k: v for k, v in snapshot(aw).items() if "folder" not in k} == {
        k: v for k, v in held.items() if "folder" not in k
    }


def test_m6_an_answer_exits_3_and_appends_nothing_when_a_source_cannot_be_read_at_all(
    aw,
):
    aw.write_asks(tm.real_ask(1))
    (aw.wt2 / ".dev" / "decisions" / "issue-7.jsonl").mkdir(parents=True)  # unreadable
    code, out = aw.say("q-000001", "q-000001: approved")
    assert (code, out["status"], out["reason"]) == (3, "failed", "missing_source")
    assert aw.coord_source.read_bytes() == b""


@pytest.mark.parametrize(
    ("line", "token"),
    [
        (b"{not json\n", "damaged_source"),
        (b'{"v":2,"event":"asked"}\n', "newer_version"),
    ],
)
def test_m6_the_no_code_fallback_refuses_when_damage_could_hide_an_open_entry(
    aw, line, token
):
    aw.write_asks(tm.real_ask(1))
    damage_mirror(aw, line)
    code, out = aw.say("q-000001", "go ahead with master")
    assert (code, out["status"], out["reason"]) == (3, "failed", token)
    assert aw.coord_source.read_bytes() == b""
    # the same words with the bound code do not need the open set: they apply
    assert aw.say("q-000001", "q-000001: go ahead with master", "rec-2")[0] == 0


def test_m6_two_open_entries_and_no_code_stay_ambiguous_whatever_the_damage(aw):
    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
    damage_mirror(aw)
    code, out = aw.say("q-000001", "go ahead with master")
    assert (code, out["reason"]) == (2, "ambiguous")
    assert (out["detail"], out.get("candidates")) == ("no_relay_evidence", [])
    assert aw.coord_source.read_bytes() == b""


def test_a_newer_format_line_in_the_target_source_fails_the_append_with_nothing_written(
    aw,
):
    aw.write_asks(tm.real_ask(1))
    aw.coord_source.write_bytes(b'{"v":2,"event":"asked"}\n')
    held = aw.coord_source.read_bytes()
    code, out = aw.say("q-000001", "q-000001: approved")
    assert (code, out["reason"]) == (3, "newer_version")
    assert aw.coord_source.read_bytes() == held


def test_the_first_answer_creates_a_missing_coordinator_source(aw):
    aw.write_asks(tm.real_ask(1))
    aw.coord_source.unlink()
    code, out = aw.say("q-000001", "q-000001: approved")
    assert (code, out["status"]) == (0, "applied")
    assert [e["event"] for e in aw.lines()] == ["answered"]


def test_a_busy_lock_and_an_unexpected_error_are_exit_3_failures(aw):
    aw.write_asks(tm.real_ask(1))
    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
    aw.monkeypatch.setattr(
        dc, "append", lambda *a, **k: AppendResult("refused", "lock_timeout")
    )
    busy = aw.run("q-000001", path, "rec-1")
    assert (busy.exit_code, json.loads(busy.output)["reason"]) == (3, "lock_timeout")

    def boom(*args, **kwargs):
        raise RuntimeError("disk gone")

    aw.monkeypatch.setattr(dc, "_read_world", boom)
    broke = aw.run("q-000001", path, "rec-1")
    out = json.loads(broke.output)
    assert (broke.exit_code, out["reason"]) == (3, "exception")
    assert "RuntimeError" in out["detail"]
    assert aw.coord_source.read_bytes() == b""


# ------------------------- the plain-reply gate keeps every trust check (issue 1628, REQ-1628006)
#
# The relay window only NAMES questions; every other check of ``asks answer`` still runs on the
# plain-reply path. Each guard below passes on the old code too (the old gate refused every plain
# reply with more than one open entry), so its docstring names the mutant that makes it fail; the
# mutants are applied and restored by artifacts/t4-mutants.md's script run. Every transcript is
# compact, as the host writes them.

OWNER = "owner-1"
GOOD_WORDS = "ship the launcher"


def two_asks(aw: tm.AnswerWorld, **first) -> None:
    aw.write_asks(tm.real_ask(21, tm.Q_SHIP, **first), tm.real_ask(22, tm.Q_BLOCK))


def good_window(
    tx: tm.Tx, words: str = GOOD_WORDS, owner: dict | None = None
) -> list[dict]:
    """A boundary, a relay of ask 21 and the owner's reply: what accepts the plain reply."""
    return [
        tx.person("boundary", "b-1"),
        tx.result(tm.relay_msg(21, tm.Q_SHIP)),
        owner or tx.person(words, OWNER),
    ]


def only_the_closing_lines(aw: tm.AnswerWorld) -> list[dict]:
    return [e for e in aw.lines() if e["event"] in CLOSING]


def test_the_plain_reply_records_named_by_cli_once_with_the_owner_words_and_no_relay_key(
    aw,
):
    """Mutants: ``match`` changed to ``bound_code`` (the stored line would claim a typed code);
    the accepted recording written twice (a second closing line)."""
    two_asks(aw)
    records = good_window(tm.Tx(aw))
    code, out = tm.run_with(aw, records, tm.code_of(21))
    assert (code, out["status"], out["match"]) == (0, "applied", "named_by_cli")
    (line,) = only_the_closing_lines(aw)
    assert (line["match"], line["answer"], line["channel"]) == (
        "named_by_cli",
        GOOD_WORDS,
        "chat",
    )
    assert set(line["evidence"]) == {"record_uuid", "transcript"}
    assert not any("relay" in key for key in line)
    again, out2 = tm.run_with(aw, records, tm.code_of(21))
    assert (again, out2["status"]) == (0, "duplicate")
    assert (
        len(only_the_closing_lines(aw)) == 1
    )  # a repeated accepted recording adds no line


MACHINE_TEXTS = [
    pytest.param(f"{marker} q-000015: ship the launcher", id=marker)
    for marker in dm.MACHINE_PREFIXES
] + [
    pytest.param(
        "ship the launcher\n[ASK-RELAY] ask1:x#0\nKind: marker",
        id="relay-marker-anywhere",
    ),
    pytest.param(
        "[ASK-RELAY] ask1:x#0\nKind: marker\n\nship the launcher",
        id="relay-text-itself",
    ),
    pytest.param("ship the launcher\n[SWEEP-CHANGE] x", id="sweep-marker-anywhere"),
    pytest.param(
        "\nYou have 3 orchestration messages. Run `orca orchestration check`. ship the launcher",
        id="orchestration-notice",
    ),
    pytest.param(
        "<task-notification><task-id>b1</task-id><summary>ship the launcher</summary></task-notification>",
        id="task-notification-with-fitting-words",
    ),
]


@pytest.mark.parametrize("text", MACHINE_TEXTS)
def test_a_machine_record_is_never_the_owner_s_reply_on_the_plain_path(aw, text):
    """Mutants: a member dropped from ``dm.MACHINE_PREFIXES`` (``<task-notification>`` first of
    all: before issue 1628 it passed as a typed reply); the machine check dropped from the answer
    path. Every record of a machine kind exits 2 ``machine_record`` and writes nothing."""
    two_asks(aw)
    tx = tm.Tx(aw)
    code, out = tm.run_with(
        aw, good_window(tx, owner=tx.person(text, OWNER)), tm.code_of(21)
    )
    assert (code, out["reason"]) == (2, "machine_record")
    assert aw.coord_source.read_bytes() == b""
    assert tm.status_of(aw) == {tm.ask_id(21): "open", tm.ask_id(22): "open"}


def untrusted_plain(aw: tm.AnswerWorld, tx: tm.Tx, name: str) -> Path:
    records = good_window(tx)
    if name == "worker cwd":
        records[-1]["cwd"] = str(aw.wt)
    elif name == "other session id":
        records[-1]["sessionId"] = "not-the-file-name"
    path = tx.write(*records)
    if name == "symbolic link":
        link = path.with_name("link.jsonl")
        link.symlink_to(path)
        return link
    if name == "directory":
        folder = path.with_name("dir.jsonl")
        folder.mkdir()
        return folder
    return path


@pytest.mark.parametrize(
    "name", ["worker cwd", "other session id", "symbolic link", "directory"]
)
def test_an_untrusted_transcript_is_refused_before_the_window_reader_is_reached(
    aw, monkeypatch, name
):
    """Mutant: the plain-reply gate (the window reader) runs before ``_owner_record``'s trust
    checks. The reader is replaced by one that raises, so reaching it ends in exit 3."""
    two_asks(aw)

    def reached(*args, **kwargs):
        raise AssertionError("the window reader was reached")

    monkeypatch.setattr(dc, "_relays_before", reached)
    path = untrusted_plain(aw, tm.Tx(aw), name)
    held = snapshot(aw)
    result = aw.run(tm.code_of(21), path, OWNER)
    assert (result.exit_code, json.loads(result.output)["reason"]) == (
        2,
        "not_coordinator_transcript",
    )
    assert snapshot(aw) == held and aw.coord_source.read_bytes() == b""


@pytest.mark.parametrize("skip", ["other_session", "sidechain"])
def test_a_relay_of_another_session_or_a_sidechain_is_no_evidence_on_the_command(
    aw, skip
):
    """Mutants: the reader ignores ``sessionId`` / ``isSidechain`` (the relay below would count and
    the reply would close ask 21)."""
    two_asks(aw)
    tx = tm.Tx(aw)
    relay = getattr(tx, skip)(tx.result(tm.relay_msg(21, tm.Q_SHIP)))
    records = [tx.person("boundary", "b-1"), relay, tx.person(GOOD_WORDS, OWNER)]
    code, out = tm.run_with(aw, records, tm.code_of(21))
    assert (code, out["reason"], out["detail"]) == (2, "ambiguous", "no_relay_evidence")
    assert out["candidates"] == [] and aw.coord_source.read_bytes() == b""


def test_a_code_in_the_owner_words_is_judged_by_the_code_checks_not_by_the_plain_gate(
    aw,
):
    """Mutants: the ``pointer_mismatch`` branch removed (the label fit would close ask 21 although
    the record binds ask 22's code); the ``unbound_code`` branch removed; the ``ambiguous_code``
    check removed."""
    two_asks(aw)
    tx = tm.Tx(aw)
    other = tm.code_of(22)
    mismatch = good_window(tx, f"{other}: ship the launcher")
    assert tm.run_with(aw, mismatch, tm.code_of(21))[1]["reason"] == "pointer_mismatch"
    mention = good_window(tx, f"about {tm.code_of(21)} I agree: ship the launcher")
    assert tm.run_with(aw, mention, tm.code_of(21))[1]["reason"] == "unbound_code"
    assert aw.coord_source.read_bytes() == b""
    aw.write_asks(
        tm.real_ask(23, tm.Q_THIRD, code=tm.code_of(21))
    )  # a second holder of the code
    # the target is a code two open asks hold and the words name no code, so only the lookup
    # check can refuse (the words would otherwise fit ask 21 and close it)
    duplicate = good_window(tx)
    assert tm.run_with(aw, duplicate, tm.code_of(21))[1]["reason"] == "ambiguous_code"
    assert aw.coord_source.read_bytes() == b""


def test_a_stale_saved_hash_never_closes_on_the_plain_path_and_flags_once(aw):
    """Mutant: the payload-hash check skipped for the plain path (``named_by_cli``)."""
    two_asks(aw, payload_hash="b" * 64)
    records = good_window(tm.Tx(aw))
    code, out = tm.run_with(aw, records, tm.code_of(21))
    assert (code, out["reason"]) == (2, "hash_mismatch")
    assert [e["event"] for e in aw.lines()] == ["flagged"]
    again, _ = tm.run_with(aw, records, tm.code_of(21))
    assert again == 2 and [e["event"] for e in aw.lines()] == [
        "flagged"
    ]  # flagged once
    assert not only_the_closing_lines(aw)


def test_stale_saved_question_evidence_is_dropped_and_closes_nothing(aw):
    """Mutant: the stale-question compare dropped (a relay of an OLDER question text would then
    count, and the owner's words about the new question's label would close it)."""
    two_asks(aw)
    tx = tm.Tx(aw)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(tm.relay_msg(21, "An older version of the question?")),
        tx.person(GOOD_WORDS, OWNER),
    ]
    code, out = tm.run_with(aw, records, tm.code_of(21))
    assert (code, out["detail"]) == (2, "no_relay_evidence")
    assert out["dropped"] == [
        {"ask_id": tm.ask_id(21), "reason": "relay_text_mismatch"}
    ]
    assert aw.coord_source.read_bytes() == b""


@pytest.mark.parametrize(
    ("line", "token"),
    [
        (b"{not json\n", "damaged_source"),
        (b'{"v":2,"event":"asked"}\n', "newer_version"),
    ],
)
def test_damage_with_an_unresolved_relayed_id_is_exit_3_and_unrelated_damage_is_not(
    aw, line, token
):
    """Mutant: the damage check skipped on the relay path (the first run would be refused as
    ambiguous or accepted instead of exit 3)."""
    two_asks(aw)
    damage_mirror(aw, line)
    tx = tm.Tx(aw)
    gone = [
        tx.person("boundary", "b-1"),
        tx.result(
            f"{tm.relay_msg(21, tm.Q_SHIP)}\n---\n{tm.relay_msg(29, 'Gone question?')}"
        ),
        tx.person(GOOD_WORDS, OWNER),
    ]
    code, out = tm.run_with(aw, gone, tm.code_of(21))
    assert (code, out["status"], out["reason"]) == (3, "failed", token)
    assert aw.coord_source.read_bytes() == b""
    code, out = tm.run_with(
        aw, good_window(tx), tm.code_of(21)
    )  # every relayed id resolves
    assert (code, out["status"]) == (0, "applied")


def test_a_closed_relayed_competitor_still_counts_on_the_command(aw):
    """Mutant: competitors filtered by outstanding (a relayed ask that is already closed would be
    skipped and the reply would close ask 21). The killer of that mutant, with the reader test
    ``test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code``."""
    two_asks(aw)
    aw.write_asks(
        tm.real_ask(23, tm.Q_THIRD)
    )  # a third open ask: ask 21 is not the only one
    aw.write_asks(
        close_event("answered", tm.ask_id(22), "rec-old", by=tm.COORD_BY), root=aw.coord
    )
    held = aw.coord_source.read_bytes()
    tx = tm.Tx(aw)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(
            f"{tm.relay_msg(21, tm.Q_SHIP)}\n---\n{tm.relay_msg(22, tm.Q_BLOCK)}"
        ),
        tx.person("ship the launcher and move the block in both templates", OWNER),
    ]
    code, out = tm.run_with(aw, records, tm.code_of(21))
    assert (code, out["detail"]) == (2, "several_fit")
    assert aw.coord_source.read_bytes() == held


def test_notices_between_the_relay_and_the_reply_do_not_cut_the_window_on_the_command(
    aw,
):
    """Mutant: the window boundary built from ``_is_human_reply`` alone (the notice and the
    ``<task-notification>`` below would cut it and the reply would find no relay)."""
    two_asks(aw)
    tx = tm.Tx(aw)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(tm.relay_msg(21, tm.Q_SHIP)),
        tx.notice(),
        tx.task_notice(),
        tx.person(GOOD_WORDS, OWNER),
    ]
    code, out = tm.run_with(aw, records, tm.code_of(21))
    assert (code, out["status"]) == (0, "applied")


def test_a_question_shaped_reply_is_a_context_request_even_with_a_perfect_fit(aw):
    """Mutant: the question-shaped check (``?``) removed (the fitting words below would close)."""
    two_asks(aw)
    code, out = tm.run_with(
        aw, good_window(tm.Tx(aw), "ship the launcher?"), tm.code_of(21)
    )
    assert (code, out["reason"]) == (2, "context_request")
    assert not only_the_closing_lines(aw)
