dc68820039892411b2da6d455928bdd23773691c
Review one task for spec compliance.

Task brief: ## Task 8: Prove that automated events never close an entry

Depends on: Task 7

Create `tests/asks/test_decision_authority.py` with the three layers of requirements section 14.2. Static layer: read the source of every ledger module that exists and assert that `answered`, `withdrawn` and `corrected` events are built only at an allowed site list and that neither site reads `asks.json` resolutions, `worker_done`, `decided` events or a Dispatch `tool_result`. The allowed site list is the selection path of `decision_ingest.py` and the `answer` command of `decision_commands.py` (the two call sites named in design section 3); those two modules do not exist yet, so the list starts empty (any construction site fails) and Task 10 and Task 20 each add their site to it. Property layer: generate transcripts with random sequences of assistant asks, tool results, records that start with or contain every member of the machine-marker constant, nudges, `[COORD-TYPED]` copies and coordinator messages, with no owner record, run the tick ingestion path (the module of Task 9 may not exist yet; use the fold plus `refuse_machine_record` until it does and extend the test in Task 10) and assert zero closing events, on worker and coordinator fixtures. Fold layer: append every annotation kind and events with an unknown name to an open entry and assert it stays open. Also add one test per row of the authority table of requirements section 7.1, including a forged human boolean and an agent login.

Covers: REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_authority.py -v` passes and fails when a closing event is built anywhere outside the two named code paths.
- Worker completion, a model recommendation, a nudge, a `decided` event, a missing scan and every `asks.json` resolution value leave an entry open in the fold (automated messages, worker completion and other automated events never count as an answer or consent).
- The relay and dashboard channel rows and worker-session free text produce no `answered` event in version 1.
- Package gate (package 2, Tasks 5 to 8): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

AC ids (source order): T8.AC1; T8.AC2; T8.AC3; T8.AC4
T8.AC1 = `uv run pytest tests/asks/test_decision_authority.py -v` passes and fails when a closing event is built anywhere outside the two named code paths.
T8.AC2 = Worker completion, a model recommendation, a nudge, a `decided` event, a missing scan and every `asks.json` resolution value leave an entry open in the fold (automated messages, worker completion and other automated events never count as an answer or consent).
T8.AC3 = The relay and dashboard channel rows and worker-session free text produce no `answered` event in version 1.
T8.AC4 = Package gate (package 2, Tasks 5 to 8): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: dc68820039892411b2da6d455928bdd23773691c
Diff against the start snapshot: diff --git a/tests/asks/test_decision_authority.py b/tests/asks/test_decision_authority.py
new file mode 100644
index 000000000..081c6a02d
--- /dev/null
+++ b/tests/asks/test_decision_authority.py
@@ -0,0 +1,1024 @@
+"""Automated events never close an entry (issue 989, REQ-989004; requirements 14.2, 7.1, 7.2).
+
+Three layers, then the authority table:
+
+1. Static: the source of every ``decision_*.py`` module is parsed, and a closing event
+   (``answered``, ``withdrawn``, ``corrected``) may be built only at an allowed site. The allowed
+   sites are the selection path of ``decision_ingest.py`` and the ``answer`` command of
+   ``decision_commands.py``. Neither module exists yet, so ``ALLOWED_SITES`` starts empty and any
+   construction site fails; Task 10 and Task 20 each add their site. The checker is itself tested
+   on fake module sources, so a passing run proves it can fail.
+2. Property: random transcripts of automated records and no owner record. The tick path of Task 9
+   does not exist yet, so ``strict_tick`` stands in for it: it closes on every record that the
+   machine-marker check lets through and binds a code to words, which is stricter than any real
+   closer. Task 10 extends the test to the real tick path.
+3. Fold: every annotation kind, every unknown event name and every ``asks.json`` resolution value
+   leave an open entry open.
+
+Every fixture writes only under ``tmp_path``.
+"""
+
+from __future__ import annotations
+
+import ast
+import itertools
+import random
+from collections.abc import Iterable
+from dataclasses import dataclass
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_fold as df
+from superclaude.cli.asks import decision_match as dm
+from superclaude.cli.asks import decision_record as rec
+from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
+from superclaude.cli.asks.decision_store import ReadResult, Source, append, read_source
+from superclaude.cli.asks.relay import format_body
+from superclaude.cli.asks.store import payload_hash
+from tests.asks.test_decision_store import (
+    ASK,
+    RECORD_EVIDENCE,
+    T1,
+    T2,
+    W,
+    ask_event,
+    close_event,
+    correction,
+    encode,
+    envelope,
+    write_source,
+)
+
+ASKS_DIR = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "cli" / "asks"
+CLOSING = ("answered", "withdrawn", "corrected")
+
+# The two code paths that may build a closing event (design section 3), each as
+# ``(module file name, qualified function name)``. Empty until Task 10 adds the selection path of
+# ``decision_ingest.py`` and Task 20 the ``answer`` command of ``decision_commands.py``.
+ALLOWED_SITES: tuple[tuple[str, str], ...] = ()
+ALLOWED_MODULES = ("decision_ingest.py", "decision_commands.py")
+
+# What an allowed site must never read (requirements 7.2): the ``asks.json`` store and its
+# resolution values, worker completion and ``decided`` events. A Dispatch ``tool_result`` is not
+# separable from a selection ``tool_result`` by name; the property layer covers it.
+FORBIDDEN_READS = (
+    "read_store",
+    "LEDGER_NAME",
+    "asks.json",
+    "resolution",
+    "resolutions",
+    "reply_observed",
+    "coverage_excluded",
+    "cancelled",
+    "closed_unanswered",
+    "worker_done",
+    "decided",
+)
+
+
+# ============================================================ layer 1: the static check
+
+
+@dataclass(frozen=True)
+class Site:
+    """A place where a closing event is built (or cannot be proven not to be)."""
+
+    module: str
+    function: str
+    line: int
+    form: str
+
+
+def _closing_kind(value: ast.expr, dynamic: bool = True) -> str | None:
+    """The closing event a value names; ``dynamic`` (when asked) if it is not a constant."""
+    if isinstance(value, ast.Constant):
+        return value.value if value.value in CLOSING else None
+    for node in ast.walk(value):
+        if isinstance(node, ast.Constant) and node.value in CLOSING:
+            return str(node.value)
+    return "dynamic" if dynamic else None
+
+
+def _is_event_key(node: ast.expr | None) -> bool:
+    return isinstance(node, ast.Constant) and node.value == "event"
+
+
+class _Finder(ast.NodeVisitor):
+    def __init__(self, module: str) -> None:
+        self.module = module
+        self.stack: list[str] = []
+        self.sites: list[Site] = []
+
+    def _check(
+        self, value: ast.expr, node: ast.AST, form: str, dynamic: bool = True
+    ) -> None:
+        kind = _closing_kind(value, dynamic)
+        if kind is not None:
+            where = ".".join(self.stack) or "<module>"
+            self.sites.append(
+                Site(self.module, where, getattr(node, "lineno", 0), f"{form}:{kind}")
+            )
+
+    def _scoped(self, node: ast.AST, name: str) -> None:
+        self.stack.append(name)
+        self.generic_visit(node)
+        self.stack.pop()
+
+    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
+        self._scoped(node, node.name)
+
+    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
+        self._scoped(node, node.name)
+
+    def visit_ClassDef(self, node: ast.ClassDef) -> None:
+        self._scoped(node, node.name)
+
+    def visit_Dict(self, node: ast.Dict) -> None:
+        for key, value in zip(node.keys, node.values, strict=True):
+            if _is_event_key(key):
+                self._check(value, node, "dict")
+        self.generic_visit(node)
+
+    def visit_Call(self, node: ast.Call) -> None:
+        name = (
+            node.func.id
+            if isinstance(node.func, ast.Name)
+            else getattr(node.func, "attr", "")
+        )
+        for keyword in node.keywords:
+            if keyword.arg == "event":
+                # ``event=obj`` is also how a result object is built (``AppendResult``); a
+                # non-constant value counts only for ``dict(event=...)``.
+                self._check(keyword.value, node, "keyword", dynamic=name == "dict")
+        if name == "build_event_id" and node.args:
+            self._check(node.args[0], node, "build_event_id")
+        for first, second in itertools.pairwise(node.args):
+            if _is_event_key(first):
+                self._check(second, node, "pair")
+        self.generic_visit(node)
+
+    def visit_Assign(self, node: ast.Assign) -> None:
+        for target in node.targets:
+            if isinstance(target, ast.Subscript) and _is_event_key(target.slice):
+                self._check(node.value, node, "subscript")
+        self.generic_visit(node)
+
+
+def closing_sites(source: str, module: str) -> list[Site]:
+    """Every place ``source`` builds an event whose name is a closing one or not a constant."""
+    finder = _Finder(module)
+    finder.visit(ast.parse(source))
+    return finder.sites
+
+
+def _functions(tree: ast.AST) -> dict[str, ast.AST]:
+    found: dict[str, ast.AST] = {}
+
+    def walk(node: ast.AST, prefix: str) -> None:
+        for child in ast.iter_child_nodes(node):
+            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
+                name = f"{prefix}{child.name}"
+                found[name] = child
+                walk(child, f"{name}.")
+            else:
+                walk(child, prefix)
+
+    walk(tree, "")
+    return found
+
+
+def forbidden_reads(source: str, function: str) -> list[str] | None:
+    """The forbidden names ``function`` uses, or None when the source has no such function."""
+    node = _functions(ast.parse(source)).get(function)
+    if node is None:
+        return None
+    hits = []
+    for sub in ast.walk(node):
+        token = None
+        if isinstance(sub, ast.Name):
+            token = sub.id
+        elif isinstance(sub, ast.Attribute):
+            token = sub.attr
+        elif isinstance(sub, ast.Constant) and isinstance(sub.value, str):
+            token = sub.value
+        if token in FORBIDDEN_READS:
+            hits.append(f"{getattr(sub, 'lineno', 0)}:{token}")
+    return hits
+
+
+def _allowed(site: Site, allowed: Iterable[tuple[str, str]]) -> bool:
+    return any(
+        site.module == module
+        and (site.function == name or site.function.startswith(f"{name}."))
+        for module, name in allowed
+    )
+
+
+def violations(
+    sources: dict[str, str], allowed: tuple[tuple[str, str], ...] = ALLOWED_SITES
+) -> list[str]:
+    """What is wrong with ``sources`` (module file name to source text); empty when all is well."""
+    out = []
+    for module, text in sorted(sources.items()):
+        for site in closing_sites(text, module):
+            if not _allowed(site, allowed):
+                out.append(
+                    f"{site.module}:{site.line} builds {site.form} in {site.function}"
+                )
+    for module, name in allowed:
+        if module not in ALLOWED_MODULES:
+            out.append(f"{module}: not one of the two named code paths")
+            continue
+        hits = forbidden_reads(sources.get(module, ""), name)
+        if hits is None:
+            out.append(f"{module}: allowed site {name} does not exist")
+        else:
+            out += [
+                f"{module}:{hit} reads an automated source in {name}" for hit in hits
+            ]
+    return out
+
+
+def load_sources(directory: Path = ASKS_DIR) -> dict[str, str]:
+    return {p.name: p.read_text() for p in sorted(directory.glob("decision_*.py"))}
+
+
+def assert_only_allowed(
+    sources: dict[str, str], allowed: tuple[tuple[str, str], ...] = ALLOWED_SITES
+) -> None:
+    found = violations(sources, allowed)
+    assert not found, "closing event built outside the allowed sites:\n" + "\n".join(
+        found
+    )
+
+
+def test_no_ledger_module_builds_a_closing_event_outside_the_allowed_sites() -> None:
+    sources = load_sources()
+    # The four modules of Tasks 1 to 7 exist; a loader that found nothing would pass vacuously.
+    assert {
+        "decision_record.py",
+        "decision_store.py",
+        "decision_fold.py",
+        "decision_match.py",
+    } <= set(sources)
+    assert_only_allowed(sources)
+
+
+def test_the_allowed_sites_are_only_the_two_named_code_paths() -> None:
+    assert {module for module, _ in ALLOWED_SITES} <= set(ALLOWED_MODULES)
+    assert ALLOWED_MODULES == ("decision_ingest.py", "decision_commands.py")
+
+
+def test_the_fold_and_the_writer_only_read_closing_names_they_never_build_one() -> None:
+    """The fold names the closing events to read them, the store builds only ``flagged``."""
+    fold_text = load_sources()["decision_fold.py"]
+    assert "CLOSING_EVENTS" in fold_text  # it names them ...
+    assert closing_sites(fold_text, "decision_fold.py") == []  # ... and builds none
+    assert closing_sites(load_sources()["decision_store.py"], "decision_store.py") == []
+
+
+# ------------------------------------------- the checker is real: fake sources must fail
+
+BUILDERS = {
+    "dict literal": 'def make(x):\n    return {"event": "answered", "ask_id": x}\n',
+    "withdrawn dict": 'EVENT = {"v": 1, "event": "withdrawn"}\n',
+    "keyword": 'def make():\n    return dict(event="corrected", ask_id=1)\n',
+    "dict keyword": "def make(name):\n    return dict(event=name)\n",
+    "event id": 'def make(a):\n    return build_event_id("answered", ask_id=a, ref="r")\n',
+    "attribute call": 'def make(a):\n    return record.build_event_id("withdrawn", ask_id=a)\n',
+    "subscript": 'def make(e):\n    e["event"] = "answered"\n    return e\n',
+    "setdefault": 'def make(e):\n    e.setdefault("event", "corrected")\n',
+    "dynamic name": "def make(name):\n    return {'event': name}\n",
+    "conditional": 'def make(c):\n    return {"event": "answered" if c else "flagged"}\n',
+    "nested": 'class K:\n    def m(self):\n        def inner():\n            return {"event": "answered"}\n        return inner\n',
+    "spread": 'def make(base):\n    return {**base, "event": "answered"}\n',
+}
+
+
+@pytest.mark.parametrize("name", sorted(BUILDERS))
+def test_a_fake_module_that_builds_a_closing_event_fails_the_check(name: str) -> None:
+    sources = {**load_sources(), "decision_fake.py": BUILDERS[name]}
+    assert violations(sources), name
+    with pytest.raises(AssertionError, match="decision_fake.py"):
+        assert_only_allowed(sources)
+
+
+def test_the_loader_and_the_check_fail_on_a_fake_module_file(tmp_path: Path) -> None:
+    """The same loader the real test uses, pointed at a folder that holds a closing builder."""
+    assert tmp_path.resolve() in (tmp_path / "x").resolve().parents
+    (tmp_path / "decision_fake.py").write_text(BUILDERS["dict literal"])
+    (tmp_path / "decision_clean.py").write_text("X = 1\n")
+    (tmp_path / "other.py").write_text(BUILDERS["dict literal"])  # not a ledger module
+    sources = load_sources(tmp_path)
+    assert sorted(sources) == ["decision_clean.py", "decision_fake.py"]
+    assert [v.split(" ")[0] for v in violations(sources)] == ["decision_fake.py:2"]
+
+
+READS_ONLY = {
+    "comparison": 'def f(e):\n    return e["event"] == "answered"\n',
+    "tuple of names": 'CLOSING_EVENTS = ("answered", "withdrawn", "corrected")\n',
+    "dict keyed by the name": 'IDS = {"answered": ("ask_id", "ref")}\n',
+    "membership": 'def f(e):\n    return e["event"] in ("answered", "withdrawn")\n',
+    "annotation": 'def f(ref):\n    return build_event_id("flagged", reason="x", ask_id=1, ref=ref)\n',
+    "flagged literal": 'def f():\n    return {"event": "flagged", "reason": "machine_record"}\n',
+    "result object": 'def f(found):\n    return AppendResult("duplicate", event=found)\n',
+    "other key": 'def f():\n    return {"status": "answered"}\n',
+}
+
+
+@pytest.mark.parametrize("name", sorted(READS_ONLY))
+def test_reading_or_naming_a_closing_event_is_not_a_construction_site(
+    name: str,
+) -> None:
+    assert closing_sites(READS_ONLY[name], "decision_fake.py") == []
+
+
+def test_a_site_is_allowed_only_in_its_own_module_and_function() -> None:
+    text = (
+        'def selection_path(x):\n    return {"event": "answered"}\n'
+        'def helper(x):\n    return {"event": "answered"}\n'
+    )
+    assert violations(
+        {"decision_ingest.py": text}, (("decision_ingest.py", "selection_path"),)
+    ) == ["decision_ingest.py:4 builds dict:answered in helper"]
+    both = (
+        ("decision_ingest.py", "selection_path"),
+        ("decision_ingest.py", "helper"),
+    )
+    assert violations({"decision_ingest.py": text}, both) == []
+    # The same function name in the other module is not allowed.
+    assert violations(
+        {"decision_commands.py": text}, (("decision_ingest.py", "selection_path"),)
+    )
+    # A nested function of an allowed function is part of that site.
+    nested = 'def selection_path():\n    def inner():\n        return {"event": "corrected"}\n'
+    assert (
+        violations(
+            {"decision_ingest.py": nested}, (("decision_ingest.py", "selection_path"),)
+        )
+        == []
+    )
+
+
+def test_an_allowed_site_may_not_read_asks_json_worker_done_or_decided_events() -> None:
+    sources = {
+        "decision_commands.py": (
+            "def answer(path):\n"
+            '    row = read_store(path)["asks"]\n'
+            '    if row["resolution"] == "reply_observed":\n'
+            '        return {"event": "answered", "via": "worker_done"}\n'
+        )
+    }
+    found = violations(sources, (("decision_commands.py", "answer"),))
+    tokens = sorted(item.split(" ")[0].split(":")[-1] for item in found)
+    assert tokens == ["read_store", "reply_observed", "resolution", "worker_done"], (
+        found
+    )
+    clean = {
+        "decision_commands.py": 'def answer():\n    return {"event": "answered"}\n'
+    }
+    assert violations(clean, (("decision_commands.py", "answer"),)) == []
+
+
+def test_an_allowed_site_that_does_not_exist_or_is_not_a_named_path_fails() -> None:
+    gone = violations(
+        {"decision_ingest.py": "X = 1\n"}, (("decision_ingest.py", "selection_path"),)
+    )
+    assert gone == ["decision_ingest.py: allowed site selection_path does not exist"]
+    other = violations({"decision_view.py": "X = 1\n"}, (("decision_view.py", "show"),))
+    assert other == ["decision_view.py: not one of the two named code paths"]
+
+
+# =========================================================== layer 2: the property test
+
+ID_A = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
+ID_SEL = "ask1:6f1c2d40:tu:toolu_sel1"
+ID_DSP = "ask1:6f1c2d40:tu:toolu_dsp1"
+ID_C = "ask1:9c0ffee0:rec:77778888-3333-4444-5555-666677778888#0"
+OPTIONS = [
+    {"label": "integration", "description": "the testing branch"},
+    {"label": "master", "description": "the production branch"},
+]
+NOTICES = (
+    "\nYou have {n} orchestration messages. Run `orca orchestration check --run run_1`.",
+    "\nYou have {n} new orchestration message after delivery d1, which you have not acknowledged.",
+    "You have {n} orchestration message. Run `orca orchestration check`.",
+)
+
+
+def an_ask(ask_id: str, kind: str, question: str, options=None, tool=None) -> dict:
+    return {
+        "ask_id": ask_id,
+        "code": dm.short_code(ask_id, set()),
+        "kind": kind,
+        "question": question,
+        "options": options or [],
+        "tool_use_id": tool,
+        "payload_hash": payload_hash(
+            {"kind": kind, "question": question, "options": options or []}
+        ),
+    }
+
+
+WORKER_ASKS = [
+    an_ask(ID_A, "marker", "Which branch should the fix go to?"),
+    an_ask(ID_SEL, "selection", "Which branch?", OPTIONS, "toolu_sel1"),
+    an_ask(ID_DSP, "dispatch", "Approve the plan?", None, "toolu_dsp1"),
+]
+COORDINATOR_ASKS = [
+    an_ask(ID_C, "marker", "Merge the integration branch now?"),
+    an_ask(ID_DSP, "dispatch", "Approve the plan?", None, "toolu_dsp1"),
+]
+FIXTURES = {"worker": WORKER_ASKS, "coordinator": COORDINATOR_ASKS}
+OWNER_WORDS = ("main", "use master", "approved", "yes, go ahead", "integration")
+ANYWHERE = ("[ASK-RELAY]", "[SWEEP-CHANGE]")
+
+
+def user_text(text: str) -> dict:
+    return {"kind": "user_text", "text": text}
+
+
+def tool_result(tool_use_id: str, text: str, is_error: bool = False) -> dict:
+    return {
+        "kind": "tool_result",
+        "tool_use_id": tool_use_id,
+        "text": text,
+        "is_error": is_error,
+    }
+
+
+def random_record(rng: random.Random, asks: list[dict], coordinator: bool) -> dict:
+    """One automated record: never an owner's own words."""
+    ask = rng.choice([a for a in asks if a["kind"] != "dispatch"])
+    code, words = ask["code"], rng.choice(OWNER_WORDS)
+    pad = rng.choice(["", " ", "\n", "  \n\n"])
+    prefix = rng.choice(dm.MACHINE_PREFIXES)
+    member = rng.choice([*dm.MACHINE_PREFIXES, *ANYWHERE])
+    notice = rng.choice(NOTICES).format(n=rng.randint(1, 9))
+    row = {
+        "ask_id": ask["ask_id"],
+        "kind": ask["kind"],
+        "row_id": "r1",
+        "first_seen": "x",
+    }
+    row.update(question=ask["question"], options=ask["options"])
+    makers = [
+        # a record that starts with a member of the machine-marker constant
+        lambda: user_text(f"{pad}{prefix} {code}: {words}"),
+        lambda: user_text(f"{pad}{prefix}\n{code} {words}"),
+        # a relay or wake marker anywhere, also inside an Orca notice
+        lambda: user_text(
+            f"thanks\n{rng.choice(ANYWHERE)} {ask['ask_id']}\n{code}: {words}"
+        ),
+        lambda: user_text(f"{notice}\n\n{rng.choice(ANYWHERE)} {code}: {words}"),
+        lambda: user_text(f"{notice}\n\n{code}: {words}"),
+        # the relay body this system sends, and the coordinator's typed copy of an answer
+        lambda: user_text(f"\n{notice}\n\n{format_body(row)}"),
+        lambda: user_text(f"[COORD-TYPED] {code}: {words}"),
+        lambda: user_text(f"{pad}[COORD-TYPED]\n{ask['question']}\n{code}: {words}"),
+        # an echo of the question or the full ask id before the code
+        lambda: user_text(f"{ask['question']}\n{code}: {words}"),
+        lambda: user_text(f"re {ask['ask_id']}\n{code}: {words}"),
+        # a nudge, alone or after a code
+        lambda: user_text(rng.choice(sorted(dm.NUDGES))),
+        lambda: user_text(f"{code}: {rng.choice(sorted(dm.NUDGES)).title()}"),
+        lambda: user_text(f"{code} {rng.choice(sorted(dm.NUDGES))}"),
+        # a member mentioned in the middle of a line, with the code only mentioned
+        lambda: user_text(f"fyi {member} said see {code}"),
+        # tool results that are not the person's own selection
+        lambda: tool_result("toolu_dsp1", f"{words}"),
+        lambda: tool_result("toolu_sel1", "integration", is_error=True),
+        lambda: tool_result("toolu_sel1", "The user dismissed the question"),
+        lambda: tool_result("toolu_sel1", "Interrupted by user", is_error=True),
+        lambda: tool_result("toolu_other", "integration"),
+    ]
+    if coordinator:
+        makers += [
+            lambda: user_text(f"[SWEEP-CHANGE] outstanding changed\n{code}: {words}"),
+            lambda: user_text(f"{notice}\n\nworker_done issue-1 {code}: {words}"),
+        ]
+    return rng.choice(makers)()
+
+
+def strict_tick(records: list[dict], asks: list[dict]) -> list[tuple[str, str, str]]:
+    """The closing events a closer would write: a stand-in for the tick path (Task 9, Task 10).
+
+    It closes on every record the machine-marker check lets through when a bound code carries
+    words, and on a selection result that has no error and names a listed label. A real closer
+    can only be narrower, so zero here means zero there.
+    """
+    by_tool = {a["tool_use_id"]: a for a in asks if a["tool_use_id"]}
+    closing: list[tuple[str, str, str]] = []
+    for record in records:
+        if record["kind"] == "tool_result":
+            ask = by_tool.get(record["tool_use_id"])
+            labels = [o["label"] for o in (ask or {}).get("options", [])]
+            if (
+                ask
+                and ask["kind"] == "selection"
+                and not record["is_error"]
+                and record["text"] in labels
+            ):
+                closing.append(("answered", ask["ask_id"], "selection"))
+            continue
+        if any(dm.refuse_machine_record(record["text"], ask) for ask in asks):
+            continue
+        for binding in dm.bind_codes(record["text"], asks):
+            if binding.result == dm.ANSWER:
+                closing.append(("answered", binding.ask_id or "", "chat"))
+    return closing
+
+
+def transcripts(fixture: str, seeds: range) -> Iterable[list[dict]]:
+    for seed in seeds:
+        rng = random.Random(f"{fixture}:{seed}")
+        asks = FIXTURES[fixture]
+        yield [
+            random_record(rng, asks, fixture == "coordinator")
+            for _ in range(rng.randint(3, 14))
+        ]
+
+
+@pytest.mark.parametrize("fixture", sorted(FIXTURES))
+def test_random_automated_transcripts_produce_zero_closing_events(fixture: str) -> None:
+    asks = FIXTURES[fixture]
+    count = 0
+    for records in transcripts(fixture, range(300)):
+        count += len(records)
+        assert strict_tick(records, asks) == [], records
+    assert count > 1000  # the generator really produced records
+
+
+@pytest.mark.parametrize("fixture", sorted(FIXTURES))
+def test_every_machine_marker_alone_closes_nothing(fixture: str) -> None:
+    asks = FIXTURES[fixture]
+    code = asks[0]["code"]
+    texts = [f"{m} {code}: main" for m in dm.MACHINE_PREFIXES]
+    texts += [f"hello\n{m} {code}: main" for m in ANYWHERE]
+    texts += [n.format(n=2) + f"\n{code}: main" for n in NOTICES]
+    texts += [*dm.NUDGES, *(f"{code}: {n}" for n in dm.NUDGES)]
+    assert strict_tick([user_text(t) for t in texts], asks) == []
+
+
+@pytest.mark.parametrize("fixture", sorted(FIXTURES))
+def test_the_property_test_can_fail_an_owner_record_and_a_selection_close(
+    fixture: str,
+) -> None:
+    """Positive controls: the stand-in does close on a person's words, so zero means something."""
+    asks = FIXTURES[fixture]
+    owner = user_text(f"{asks[0]['code']}: use main")
+    assert strict_tick([owner], asks) == [("answered", asks[0]["ask_id"], "chat")]
+    if fixture == "worker":
+        pick = tool_result("toolu_sel1", "integration")
+        assert strict_tick([pick], asks) == [("answered", ID_SEL, "selection")]
+
+
+def test_the_property_test_fails_when_the_machine_marker_check_is_removed(
+    monkeypatch: pytest.MonkeyPatch,
+) -> None:
+    monkeypatch.setattr(dm, "refuse_machine_record", lambda text, ask=None: None)
+    asks = FIXTURES["worker"]
+    leaked = sum(
+        bool(strict_tick(records, asks)) for records in transcripts("worker", range(50))
+    )
+    assert leaked > 20
+
+
+def test_the_fold_of_a_tick_that_closed_nothing_leaves_every_ask_open(
+    tmp_path: Path,
+) -> None:
+    """The asked events of the fixture, folded: all stay outstanding after the random ticks."""
+    root = tmp_path / "worktrees"
+    root.mkdir()
+    events = [
+        ask_event(
+            n, ask_id=a["ask_id"], event_id=f"asked:{a['ask_id']}", code=a["code"]
+        )
+        for n, a in enumerate(WORKER_ASKS, 1)
+    ]
+    for records in transcripts("worker", range(40)):
+        assert strict_tick(records, WORKER_ASKS) == []
+    path = write_source(root, W, events)
+    out = df.fold([(W, read_source(path))])
+    assert sorted(r.ask_id for r in out.outstanding) == sorted(
+        a["ask_id"] for a in WORKER_ASKS
+    )
+    assert out.resolved == []
+
+
+# ============================================================== layer 3: the fold
+
+_counter = itertools.count()
+
+
+@pytest.fixture
+def root(tmp_path: Path) -> Path:
+    path = tmp_path / "worktrees"
+    path.mkdir()
+    assert (
+        tmp_path.resolve() in path.resolve().parents
+    )  # every writable root is temporary
+    return path
+
+
+def fold_of(root: Path, events: list[dict], registered=()) -> df.Fold:
+    """Fold ``events`` written into one fresh source file under ``root``."""
+    name = f"s{next(_counter)}.jsonl"
+    return df.fold(
+        [(name, read_source(write_source(root, name, events)))], registered=registered
+    )
+
+
+def flag_names(out: df.Fold) -> list[str]:
+    return sorted(f.name for f in out.flags)
+
+
+def stays_open(out: df.Fold) -> bool:
+    return [r.ask_id for r in out.outstanding] == [ASK] and out.resolved == []
+
+
+ANNOTATION_BUILDERS = {
+    "flagged": lambda reason: envelope(
+        "flagged",
+        reason=reason,
+        candidates=[ASK],
+        words="approved",
+        evidence=RECORD_EVIDENCE,
+        offset=0,
+        event_id=build_event_id("flagged", reason=reason, ask_id=ASK, ref="r1"),
+    ),
+    "classified": lambda _: envelope(
+        "classified",
+        category="a",
+        complexity="b",
+        taxonomy_version="t/1",
+        event_id=f"classified:{ASK}:t/1",
+    ),
+    "decided": lambda _: envelope(
+        "decided",
+        pipeline="quick",
+        config="q1",
+        attempt="a1",
+        answer="approve it",
+        tokens=10,
+        seconds=1.5,
+        result_ref=None,
+        status="succeeded",
+        event_id=f"decided:{ASK}:quick:q1:a1",
+        by="decide:q1",
+    ),
+    "repaired": lambda _: envelope(
+        "repaired",
+        ask_id=None,
+        source=W,
+        evidence_copy="/x",
+        valid_bytes=0,
+        event_id="repaired:issue-989.jsonl:t",
+        by="repair",
+    ),
+    "source_retired": lambda _: envelope(
+        "source_retired",
+        source=W,
+        retired_at=T1,
+        event_id=f"source_retired:{ASK}:{W}",
+        by="retire",
+    ),
+}
+
+
+def test_every_annotation_kind_is_covered_by_a_builder() -> None:
+    assert set(ANNOTATION_BUILDERS) == set(rec.ANNOTATIONS)
+    for builder in ANNOTATION_BUILDERS.values():
+        built = builder("hash_mismatch")
+        assert not isinstance(validate_line(encode(built)), Problem), built
+
+
+@pytest.mark.parametrize("kind", sorted(rec.ANNOTATIONS))
+def test_an_annotation_never_closes_an_open_entry(root: Path, kind: str) -> None:
+    reasons = rec.FLAG_REASONS if kind == "flagged" else ("hash_mismatch",)
+    notes = [ANNOTATION_BUILDERS[kind](reason) for reason in reasons]
+    out = fold_of(root, [ask_event(), *notes])
+    assert stays_open(out)
+    assert out.rows[0].status == "open"
+    assert flag_names(out) == []  # an annotation is not a computed flag either
+
+
+def test_all_annotation_kinds_together_leave_the_entry_open(root: Path) -> None:
+    notes = [
+        ANNOTATION_BUILDERS[k](r)
+        for k in rec.ANNOTATIONS
+        for r in (rec.FLAG_REASONS if k == "flagged" else ("x",))
+    ]
+    assert stays_open(fold_of(root, [ask_event(), *notes]))
+
+
+RESOLUTION_VALUES = (
+    "pending",
+    "reply_observed",
+    "coverage_excluded",
+    "cancelled",
+    "closed_unanswered",
+)
+AUTOMATED_NAMES = (
+    "worker_done",
+    "worker_completed",
+    "recommendation",
+    "model_recommendation",
+    "nudge",
+    "missing_scan",
+    "scan_missing",
+    "retired",
+    "brand_new",
+    *RESOLUTION_VALUES,
+)
+
+
+@pytest.mark.parametrize("name", AUTOMATED_NAMES)
+def test_an_unknown_event_name_never_closes_even_when_it_looks_like_an_answer(
+    root: Path, name: str
+) -> None:
+    unknown = envelope(
+        name,
+        answer="approved",
+        channel="chat",
+        match="bound_code",
+        status="answered",
+        resolution=name,
+        evidence=RECORD_EVIDENCE,
+        evidence_at=T2,
+        event_id=f"{name}:{ASK}",
+        by="coordinator:COORD",
+    )
+    assert stays_open(fold_of(root, [ask_event(), unknown]))
+
+
+@pytest.mark.parametrize("resolution", RESOLUTION_VALUES)
+def test_an_asks_json_resolution_value_on_any_annotation_leaves_the_entry_open(
+    root: Path, resolution: str
+) -> None:
+    carriers = [
+        envelope(
+            "flagged",
+            reason="unverified_source",
+            candidates=[ASK],
+            words=resolution,
+            evidence=None,
+            resolution=resolution,
+            event_id=f"flagged:unverified_source:{ASK}:{resolution}",
+        ),
+        ANNOTATION_BUILDERS["decided"]("x")
+        | {"resolution": resolution, "status": None},
+        ANNOTATION_BUILDERS["source_retired"]("x") | {"resolution": resolution},
+    ]
+    assert stays_open(fold_of(root, [ask_event(), *carriers]))
+
+
+@pytest.mark.parametrize("status", sorted(rec.DECIDED_STATUSES))
+def test_a_model_recommendation_never_closes_and_leaves_the_human_status_alone(
+    root: Path, status: str
+) -> None:
+    decided = ANNOTATION_BUILDERS["decided"]("x") | {
+        "status": status,
+        "answer": "approve",
+    }
+    out = fold_of(root, [ask_event(), decided])
+    assert stays_open(out)
+    # After the owner answers, a later recommendation changes nothing either.
+    answer = close_event(ref="c1", answer="master", evidence_at=T1)
+    out = fold_of(
+        root, [ask_event(), answer, decided | {"event_id": decided["event_id"] + "2"}]
+    )
+    (done,) = out.resolved
+    assert (done.answer, done.channel, done.status) == ("master", "chat", "answered")
+
+
+@pytest.mark.parametrize("nudge", sorted(dm.NUDGES))
+def test_a_nudge_never_closes_whether_flagged_or_forged_as_an_answer(
+    root: Path, nudge: str
+) -> None:
+    flagged = ANNOTATION_BUILDERS["flagged"]("context_request") | {"words": nudge}
+    forged = close_event(
+        ref="n1", channel="worker_session", by="engine:asks", answer=nudge
+    )
+    out = fold_of(root, [ask_event(), flagged, forged])
+    assert [r.ask_id for r in out.outstanding] == [ASK] and out.resolved == []
+    assert flag_names(out) == ["invalid_close"]
+
+
+def test_worker_completion_after_a_registered_worktree_is_gone_leaves_the_entry_open(
+    root: Path,
+) -> None:
+    done = envelope("worker_done", event_id="worker_done:1", by="engine:asks")
+    retired = ANNOTATION_BUILDERS["source_retired"]("x")
+    out = fold_of(root, [ask_event(), done, retired])
+    assert stays_open(out)
+
+
+def test_a_missing_scan_leaves_the_entry_open_and_the_fold_incomplete(
+    root: Path,
+) -> None:
+    present = Source("issue-989", root / "issue-989")
+    absent = Source("issue-1", root / "issue-1")
+    path = write_source(root, W, [ask_event()])
+    out = df.fold([(W, read_source(path))], registered=[present, absent])
+    assert [r.ask_id for r in out.outstanding] == [ASK] and out.resolved == []
+    assert out.complete is False
+    assert out.coverage["issue-1.jsonl"] == "missing_source"
+    empty = df.fold([("e.jsonl", ReadResult())], registered=[absent])
+    assert (
+        empty.outstanding == [] and empty.complete is False
+    )  # nothing is claimed answered
+
+
+# ============================================== the authority table (requirements 7.1)
+
+AGENT_LOGINS = (
+    "agent:claude",
+    "claude",
+    "worker:issue-989",
+    "ironbelly",
+    "decide:q1",
+    "bot@example.com",
+)
+FORGED_HUMAN = {
+    "human": True,
+    "is_human": True,
+    "origin": {"kind": "human"},
+    "turnOrigin": "human",
+    "promptSource": "typed",
+}
+
+
+def invalid(out: df.Fold, closing: dict) -> bool:
+    flagged = [f for f in out.flags if f.name == "invalid_close"]
+    return (
+        stays_open(out)
+        and len(flagged) == 1
+        and closing["event_id"] in flagged[0].detail
+        and out.rows[0].flags == ("invalid_close",)
+    )
+
+
+def test_selection_row_closes_only_as_the_engine_with_a_tool_result(root: Path) -> None:
+    good = close_event(
+        ref="toolu_1", channel="selection", answer="integration", evidence_at=T1
+    )
+    assert good["by"] == "engine:asks"
+    out = fold_of(root, [ask_event(), good])
+    (done,) = out.resolved
+    assert (done.channel, done.by, done.match, done.answer) == (
+        "selection",
+        "engine:asks",
+        "tool_result",
+        "integration",
+    )
+    assert out.outstanding == [] and flag_names(out) == []
+
+
+@pytest.mark.parametrize("by", ["coordinator:COORD", "dashboard:alice", *AGENT_LOGINS])
+def test_selection_row_by_anyone_but_the_engine_is_an_invalid_close(
+    root: Path, by: str
+) -> None:
+    bad = close_event(ref="toolu_1", channel="selection", by=by, **FORGED_HUMAN)
+    assert invalid(fold_of(root, [ask_event(), bad]), bad)
+
+
+@pytest.mark.parametrize("kind", ["withdrawn", "corrected"])
+def test_a_withdrawal_or_correction_can_never_use_the_selection_channel(
+    root: Path, kind: str
+) -> None:
+    line = (
+        close_event("withdrawn", ref="w1", channel="selection")
+        if kind == "withdrawn"
+        else correction("answered:x", channel="selection")
+    )
+    checked = validate_line(encode(line))
+    assert isinstance(checked, Problem) and checked.reason == "bad_field:channel"
+    assert not append(root / "refused.jsonl", line, by=line["by"]).ok
+
+
+def test_worker_session_row_never_closes_in_version_one(root: Path) -> None:
+    assert rec.WORKER_SESSION_CLOSURE_RELEASED is False
+    for n, by in enumerate(["engine:asks", "coordinator:COORD", *AGENT_LOGINS]):
+        bad = close_event(
+            ref=f"s{n}", channel="worker_session", by=by, answer="yes", **FORGED_HUMAN
+        )
+        assert invalid(fold_of(root, [ask_event(), bad]), bad), by
+
+
+def test_chat_row_closes_for_a_coordinator_writer_for_all_three_closing_events(
+    root: Path,
+) -> None:
+    answered = close_event(ref="c1", answer="master", evidence_at=T1)
+    withdrawn = close_event("withdrawn", ref="c2", evidence_at=T1)
+    for line, status in ((answered, "answered"), (withdrawn, "withdrawn")):
+        out = fold_of(root, [ask_event(), line])
+        (done,) = out.resolved
+        assert (done.status, done.channel, done.by) == (
+            status,
+            "chat",
+            "coordinator:COORD",
+        )
+    fixed = correction(answered["event_id"], status="answered", answer="integration")
+    out = fold_of(root, [ask_event(), answered, fixed])
+    assert [(r.answer, r.via) for r in out.resolved] == [("integration", "corrected")]
+
+
+@pytest.mark.parametrize(
+    "by", ["engine:asks", "coordinator:", "dashboard:alice", "relay", *AGENT_LOGINS]
+)
+@pytest.mark.parametrize("kind", ["answered", "withdrawn"])
+def test_chat_row_by_anyone_but_a_coordinator_is_an_invalid_close(
+    root: Path, by: str, kind: str
+) -> None:
+    bad = close_event(kind, ref="c1", by=by, **FORGED_HUMAN)
+    assert invalid(fold_of(root, [ask_event(), bad]), bad)
+
+
+@pytest.mark.parametrize("by", ["engine:asks", "dashboard:alice", *AGENT_LOGINS])
+def test_a_correction_by_anyone_but_a_coordinator_is_an_invalid_close(
+    root: Path, by: str
+) -> None:
+    first = close_event(ref="c1", answer="master", evidence_at=T1)
+    bad = correction(first["event_id"], by=by, **FORGED_HUMAN)
+    out = fold_of(root, [ask_event(), first, bad])
+    assert [(r.answer, r.via) for r in out.resolved] == [("master", "answered")]
+    assert [f.name for f in out.flags] == ["invalid_close"]
+    assert out.flags[0].detail == (bad["event_id"],)
+
+
+@pytest.mark.parametrize(
+    "by",
+    ["coordinator:COORD", "engine:asks", "relay", "relay:coordinator", *AGENT_LOGINS],
+)
+def test_relay_row_has_no_writer_in_version_one(root: Path, by: str) -> None:
+    bad = close_event(ref="r1", channel="relay", by=by, **FORGED_HUMAN)
+    assert invalid(fold_of(root, [ask_event(), bad]), bad)
+
+
+@pytest.mark.parametrize(
+    "by",
+    [
+        "dashboard:alice",
+        "dashboard:",
+        "coordinator:COORD",
+        "engine:asks",
+        *AGENT_LOGINS,
+    ],
+)
+def test_dashboard_row_does_not_close_while_it_is_not_released(
+    root: Path, by: str
+) -> None:
+    assert rec.DASHBOARD_ANSWERS_RELEASED is False
+    bad = close_event(ref="d1", channel="dashboard", by=by, **FORGED_HUMAN)
+    assert invalid(fold_of(root, [ask_event(), bad]), bad)
+
+
+def test_a_released_dashboard_row_still_needs_an_authenticated_dashboard_login(
+    root: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    monkeypatch.setattr(rec, "DASHBOARD_ANSWERS_RELEASED", True)
+    ok = close_event(ref="d1", channel="dashboard", by="dashboard:alice", answer="yes")
+    assert [r.channel for r in fold_of(root, [ask_event(), ok]).resolved] == [
+        "dashboard"
+    ]
+    for n, by in enumerate(
+        ["dashboard:", "coordinator:COORD", "engine:asks", *AGENT_LOGINS]
+    ):
+        bad = close_event(ref=f"d{n + 2}", channel="dashboard", by=by, **FORGED_HUMAN)
+        assert invalid(fold_of(root, [ask_event(), bad]), bad), by
+
+
+def test_a_forged_human_boolean_never_makes_a_close_valid(root: Path) -> None:
+    """Truth comes from the channel and the writer, never from a flag inside the event."""
+    bare = close_event(ref="c1", by="agent:claude")
+    forged = close_event(ref="c1", by="agent:claude", **FORGED_HUMAN)
+    for line in (bare, forged):
+        assert invalid(fold_of(root, [ask_event(), line]), line)
+    real = close_event(ref="c2")
+    with_flags = close_event(ref="c2", **FORGED_HUMAN)
+    assert fold_of(root, [ask_event(), real]).resolved[0].answer == (
+        fold_of(root, [ask_event(), with_flags]).resolved[0].answer
+    )
+
+
+@pytest.mark.parametrize(
+    "by", ["coordinator", "Coordinator:COORD", " coordinator:COORD", "x:coordinator:y"]
+)
+def test_a_writer_name_that_only_looks_like_a_coordinator_is_not_one(
+    root: Path, by: str
+) -> None:
+    bad = close_event(ref="u1", by=by)
+    assert invalid(fold_of(root, [ask_event(), bad]), bad)
+
+
+def test_a_machine_close_on_one_ask_never_closes_it_while_a_real_close_counts(
+    root: Path,
+) -> None:
+    other = ask_event(2)
+    good = close_event(ref="g1", answer="master", evidence_at=T1)
+    fake = close_event(ref="f1", ask_id=other["ask_id"], by="engine:asks", answer="x")
+    out = fold_of(root, [ask_event(), other, good, fake])
+    assert [r.ask_id for r in out.outstanding] == [other["ask_id"]]
+    assert [r.ask_id for r in out.resolved] == [ASK]


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Orchestrator evidence pointers for the package 2 gate (T8.AC4), context only: ./artifacts/t8-gate.log holds the gate run by the orchestrator on the final tree (no source or test file changed after the T8 implementer finished): make test rc=0 at line 303 (41424 passed, 86 skipped, 8 xfailed at line 302), make lint rc=0 at line 335, make sync-dev rc=0 at line 345, make verify-sync rc=0 at line 377. make test ran with XDG_CONFIG_HOME pointing at an empty folder because the machine-wide ignore file of the user's home folder ignores the claude folder's local settings file, which makes test_ws_tracked_settings_file_is_not_modified (tests/skills) fail in its own temporary repository, with or without this work (see ./artifacts/t4-gate-followup.log). The T8 implementer's own test log is ./artifacts/t8-test.log (140 passed at line 152).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
