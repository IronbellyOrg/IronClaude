37c94467ca7cc0f03291546a593ee678b6b6f051
Review one task for spec compliance.

Task brief: 
Create `TD/test_lib_isolation.py`, edit `TD/loader.py` (45 lines today: `_prepare`, `load_api`, `load_iterclick`) and add the empty file `SB/scripts/lib/__init__.py`. The problem, to reproduce first with `E0 uv run pytest tests/skills/iteration_clickup tests/skills/iteration_plan -q`: the planning skill's `PLANSKILL/scripts/lib/` is a regular package named `lib` and `tests/skills/iteration_plan/conftest.py` (lines 22 and 23) puts the planning scripts first on `sys.path` and runs `from lib import config, gh` at collection time; the C-0 tests call `load_api()` at module level (`test_probe_read.py` line 25, `test_api_facts.py` line 513), which imports `lib.clickup_api`; this skill's `lib` has no `__init__.py`; so with both folders in one pytest process one `lib` shadows the other and collection fails with `No module named 'lib.clickup_api'` (C-0 and I-1 each passed alone and were never run together; the merged tree, and later `integration`, would fail the whole suite). The fix is on this skill's side only (no planning file is edited): every load of this skill's modules runs inside a context manager that saves `sys.path` and every `sys.modules` entry named `lib` or starting `lib.`, removes them, puts `SB/scripts` first, imports, then restores the saved entries and path, so the planning conftest's `lib` is the same object before and after; the loader gains `load_lib(name)` returning the module `lib.<name>` loaded the same way; `load_api` and `load_iterclick` use it. Because the context manager restores `sys.modules` after loading, no module of this skill may import a sibling inside a function (a call-time `from lib import x` would find the wrong `lib`): `iterclick.py` and every `SB/scripts/lib/*.py` import their siblings at module top; a static test in `TD/test_lib_isolation.py` parses `SB/scripts` with `ast` and fails on any `import` or `from lib` statement nested in a function (check the C-0 files first and move any such import to the top).

Acceptance criteria:
T1.AC1: `E0 uv run pytest tests/skills/iteration_clickup tests/skills/iteration_plan -q` and the same with the folders in the other order both collect and pass (apart from failures also present on the base commit, named in `./artifacts/deviations.md`); before the change the first command fails at collection.
T1.AC2: `TD/test_lib_isolation.py` loads this skill's `lib.clickup_api` and the planning skill's `lib.config` in one process in both orders and asserts each module's `__file__` lies under its own skill folder and that the `lib` entries of `sys.modules` are the same objects after the load as before it.
T1.AC3: The static test fails on a temporary copy of `iterclick.py` that has a function-level `from lib import x` and passes on the real file.
T1.AC4: The 273 C-0 tests still pass (`E0 uv run pytest TD -q`) and pinned ruff is clean on the changed files.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: 37c94467ca7cc0f03291546a593ee678b6b6f051
Diff against the start snapshot: # diff against the start snapshot 37c94467ca7cc0f03291546a593ee678b6b6f051 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index e17e91e7b..3498af9a1 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -37,6 +37,13 @@ import subprocess
 import sys
 from pathlib import Path
 
+# this file's folder goes first on sys.path so the script runs from any working directory
+# (and under ``python -I``); every ``lib`` import of this skill sits here, never in a function
+_HERE = str(Path(__file__).resolve().parent)
+if sys.path[:1] != [_HERE]:
+    sys.path.insert(0, _HERE)
+from lib import clickup_api  # noqa: E402
+
 CONFIG_LIMIT_BYTES = 64 * 1024
 GH_TIMEOUT_SECONDS = 30
 _ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
@@ -264,13 +271,7 @@ def read_config(path):
 
 
 def _api():
-    """Import ``lib.clickup_api`` with this file's folder first on ``sys.path``, so the
-    script runs from any working directory (and under ``python -I``)."""
-    here = str(Path(__file__).resolve().parent)
-    if sys.path[:1] != [here]:
-        sys.path.insert(0, here)
-    from lib import clickup_api
-
+    """The module ``lib.clickup_api``, imported at the top of this file."""
     return clickup_api
 
 
diff --git a/tests/skills/iteration_clickup/loader.py b/tests/skills/iteration_clickup/loader.py
index b56360195..889318b1d 100644
--- a/tests/skills/iteration_clickup/loader.py
+++ b/tests/skills/iteration_clickup/loader.py
@@ -7,6 +7,7 @@ patches ``urllib`` and none depends on where pytest was started.
 
 import importlib
 import sys
+from contextlib import contextmanager
 from pathlib import Path
 
 REPO = Path(__file__).resolve().parents[3]
@@ -17,29 +18,54 @@ FIXTURES = Path(__file__).resolve().parent / "fixtures"
 RECORDED = FIXTURES / "recorded"
 
 
-def _prepare():
-    folder = str(SCRIPTS)
-    if folder in sys.path:
-        sys.path.remove(folder)
-    sys.path.insert(0, folder)
-    # a different top-level package named "lib" imported earlier by another test must not win
-    for name in [n for n in sys.modules if n == "lib" or n.startswith("lib.")]:
-        paths = [str(p) for p in getattr(sys.modules[name], "__path__", [])]
-        origin = str(getattr(sys.modules[name], "__file__", "") or "")
-        if not any(p.startswith(folder) for p in paths) and not origin.startswith(
-            folder
-        ):
-            del sys.modules[name]
+def _is_lib(name):
+    return name == "lib" or name.startswith("lib.")
+
+
+# This skill's own ``lib`` modules, kept so every load returns the same objects (a test
+# that patches ``lib.clickup_api`` must patch the module the driver really uses).
+_OWN = {}
+
+
+@contextmanager
+def isolated():
+    """Run an import with this skill's ``scripts/`` first on ``sys.path`` and no foreign ``lib``.
+
+    The planning skill has a package named ``lib`` too. On entry every ``lib`` entry of
+    ``sys.modules`` and the whole of ``sys.path`` are saved and the ``lib`` entries
+    removed; this skill's own ``lib`` modules are put back; on exit they are taken out
+    again and the saved entries and path are restored, so the planning tests see the same
+    ``lib`` objects before and after.
+    """
+    saved_path = list(sys.path)
+    saved_modules = {n: m for n, m in sys.modules.items() if _is_lib(n)}
+    for name in saved_modules:
+        del sys.modules[name]
+    sys.modules.update(_OWN)
+    sys.path[:] = [str(SCRIPTS)] + [p for p in saved_path if p != str(SCRIPTS)]
     importlib.invalidate_caches()
+    try:
+        yield
+    finally:
+        for name in [n for n in sys.modules if _is_lib(n)]:
+            _OWN[name] = sys.modules.pop(name)
+        sys.modules.update(saved_modules)
+        sys.path[:] = saved_path
+        importlib.invalidate_caches()
+
+
+def load_lib(name):
+    """Return the module ``lib.<name>`` of this skill."""
+    with isolated():
+        return importlib.import_module(f"lib.{name}")
 
 
 def load_api():
     """Return the module ``lib.clickup_api``."""
-    _prepare()
-    return importlib.import_module("lib.clickup_api")
+    return load_lib("clickup_api")
 
 
 def load_iterclick():
     """Return the module ``iterclick`` (the driver)."""
-    _prepare()
-    return importlib.import_module("iterclick")
+    with isolated():
+        return importlib.import_module("iterclick")

# untracked, non-ignored files created since the start (full contents)
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
```
```
## FILE tests/skills/iteration_clickup/test_lib_isolation.py
```
"""This skill's ``lib`` package and the planning skill's ``lib`` package must not shadow each other.

Both skills name their helper package ``lib``. The planning tests put their ``lib`` into
``sys.modules`` at collection time; this skill's loader must load its own modules without
disturbing that, whichever of the two is imported first. A static test also forbids a
``lib`` import inside a function, because a call-time import would find whichever ``lib``
is in ``sys.modules`` at that moment.
"""

import ast
import importlib
import sys
from pathlib import Path

import pytest

from .loader import REPO, SCRIPTS, SKILL, load_api, load_iterclick, load_lib

PLAN_SKILL = REPO / "src/superclaude/skills/sc-iteration-plan-protocol"
PLAN_SCRIPTS = PLAN_SKILL / "scripts"


def _lib_entries():
    return {n: m for n, m in sys.modules.items() if n == "lib" or n.startswith("lib.")}


def _inside(module, folder):
    return Path(module.__file__).resolve().is_relative_to(folder.resolve())


@pytest.fixture
def clean_lib():
    """Run a test with no ``lib`` in ``sys.modules``; put everything back afterwards."""
    saved_modules = _lib_entries()
    saved_path = list(sys.path)
    for name in saved_modules:
        del sys.modules[name]
    try:
        yield
    finally:
        for name in _lib_entries():
            del sys.modules[name]
        sys.modules.update(saved_modules)
        sys.path[:] = saved_path


def _import_planning_config():
    """What the planning conftest does: its scripts first on the path, then ``from lib import``."""
    sys.path.insert(0, str(PLAN_SCRIPTS))
    importlib.invalidate_caches()
    return importlib.import_module("lib.config")


def test_planning_lib_loaded_first_is_left_alone(clean_lib):
    plan_config = _import_planning_config()
    before = _lib_entries()
    path_before = list(sys.path)

    api = load_api()
    driver = load_iterclick()

    assert _inside(api, SKILL)
    assert _inside(driver, SKILL)
    assert _inside(plan_config, PLAN_SKILL)
    after = _lib_entries()
    assert set(after) == set(before)
    assert all(after[n] is before[n] for n in before)
    assert sys.path == path_before
    assert _inside(after["lib.config"], PLAN_SKILL)


def test_this_skill_loaded_first_then_planning_lib(clean_lib):
    api = load_api()
    assert _lib_entries() == {}  # nothing of this skill's stays in sys.modules

    plan_config = _import_planning_config()
    before = _lib_entries()

    again = load_api()
    assert again is api  # the same module object on every load
    assert _inside(api, SKILL)
    assert _inside(plan_config, PLAN_SKILL)
    after = _lib_entries()
    assert set(after) == set(before)
    assert all(after[n] is before[n] for n in before)


def test_load_lib_returns_the_named_module_of_this_skill(clean_lib):
    api = load_lib("clickup_api")
    assert api.__name__ == "lib.clickup_api"
    assert _inside(api, SKILL)


def test_this_skills_lib_is_a_regular_package():
    assert (SCRIPTS / "lib" / "__init__.py").is_file()


# --- the static rule: no lib import inside a function --------------------------------------


def nested_lib_imports(source):
    """Line numbers of imports of ``lib`` (or relative imports) inside a function or lambda."""
    found = []
    for func in ast.walk(ast.parse(source)):
        if not isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for node in ast.walk(func):
            if isinstance(node, ast.ImportFrom):
                module = node.module or ""
                if node.level or module == "lib" or module.startswith("lib."):
                    found.append(node.lineno)
            elif isinstance(node, ast.Import):
                if any(
                    a.name == "lib" or a.name.startswith("lib.") for a in node.names
                ):
                    found.append(node.lineno)
    return sorted(set(found))


def test_no_function_level_lib_import_in_the_scripts():
    files = sorted(SCRIPTS.rglob("*.py"))
    assert files, "no script found"
    bad = {
        str(f.relative_to(SCRIPTS)): nested_lib_imports(f.read_text(encoding="utf-8"))
        for f in files
    }
    assert {k: v for k, v in bad.items() if v} == {}


def test_the_static_rule_fails_on_a_function_level_import(tmp_path):
    source = (SCRIPTS / "iterclick.py").read_text(encoding="utf-8")
    copy = tmp_path / "iterclick.py"
    copy.write_text(
        source + "\n\ndef _late():\n    from lib import x\n    return x\n",
        encoding="utf-8",
    )
    assert nested_lib_imports(source) == []
    assert nested_lib_imports(copy.read_text(encoding="utf-8")) != []
    # the plain ``import lib.x`` and a relative import inside a function are caught too
    assert nested_lib_imports("def f():\n    import lib.x\n") == [2]
    assert nested_lib_imports("def f():\n    from . import x\n") == [2]
    assert nested_lib_imports("from lib import x\ndef f():\n    return x\n") == []
```

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff (floor, Grep): the changed symbol `_api` in scripts/iterclick.py is called only inside iterclick.py itself (`grep -n "_api(" scripts/iterclick.py`); `load_api` and `load_iterclick` in tests/skills/iteration_clickup/loader.py are imported by every C-0 test module (test_probe_read.py, test_api_facts.py, test_clickup_api.py, test_request_parity.py, test_guard.py, test_live_smoke.py); these modules are not in the diff and are context only.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
