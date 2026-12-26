178b76a756db6715be114db43c2eca0851e82150
Review one task for spec compliance.

Task brief: 
## Task 1: Make `SuiteLoader.load` in `src/superclaude/cli/eval/loader.py` raise `SchemaError` for a repeated id, before the capability checks and again after expansion

Audit finding C-0427. `SuiteLoader.load` checks the form of every written id (the loop over `raw_evals` that calls `validate_eval_id`), then calls `_check_capabilities` for every entry, then expands entries that have `parameterize` rows into `<id>.1`, `<id>.2` and so on with `_expand_entry`. Nothing compares the ids with each other, so a suite with the same id twice loads, both evaluations write to the same folder and `--eval <id>` picks only one.

First add two tests to `tests/cli/eval/test_suite_loader.py`, run the file and save the output. The file already has the stub `_RecordingResolver` (it records every `resolve` call in `.calls`) and the pattern of replacing `superclaude.cli.eval.loader._validate_manifest_dict` with `unittest.mock.patch` so that `SuiteLoader(...).load("/dev/null")` reads a dictionary written in the test (see `test_load_rejects_unsafe_id_before_capability_resolver_runs`).

- `test_load_rejects_duplicate_ids`, one test with five cases (F6) through `pytest.mark.parametrize`. Each case is a list of `evals` entries, the id or ids (F6) the message must name, and whether the written ids themselves repeat. Every entry has `"requires": ["cap.x"]` so a capability check would be recorded if it ran. The cases: (a) two entries with id `E1`, names `E1`, written ids repeat; (b) an entry `E2` without rows beside an entry `E2` with two `parameterize` rows, names `E2`, written ids repeat; (c) an entry with the written id `E2.1` beside an entry `E2` with two `parameterize` rows, names `E2.1`, written ids do not repeat; (d) two entries `E2`, each with `parameterize` rows, names `E2`, written ids repeat; (e) (F6) entries with the ids `E3`, `E1`, `E1`, `E3` in that order, names `E3` then `E1`, written ids repeat. The test asserts that `load` raises `SchemaError`, that the exception's `violations` hold exactly one pair whose path is `$.evals` and whose message contains each expected id in quotes as `repr` writes it (for example `'E2.1'`), in the order the case names them (F6), and, for the cases whose written ids repeat, that the resolver's `.calls` list is empty.
- `test_every_shipped_suite_loads`: for every `*.yaml` file in the folder of the package `superclaude.cli.eval.suites` (take the folder from `SCHEMA_PATH.parent`, imported from `superclaude.cli.eval.suites`), `SuiteLoader().load(path)` returns without an exception and the expanded ids of the result are all different. It asserts that the folder holds at least one such file, so the test cannot pass on an empty list.

Then change `load`: right after the loop that calls `validate_eval_id` on the written ids and before the loop that calls `_check_capabilities`, collect the ids that occur more than once among the written ids; if there are any, raise `SchemaError(manifest_path, ...)` with one `_Violation` whose `path` is `$.evals` and whose message names every repeated id (each written with `repr`, in the order of first appearance, separated by commas) and says that the id is written more than once. After the expansion loop and before the `ParsedSuite` is built, do the same over the ids of the expanded `EvalSpec` list, with a message that says the ids are equal after expansion. Use one small private helper in the module for "ids that occur more than once, in order of first appearance" so the two checks share it. Update the numbered gate list in the `SuiteLoader` class docstring, the comments in `load` and the `Raises:` entry for `SchemaError` in the `load` docstring so they describe the two new checks. `_expand_entry`, `_check_capabilities`, `validate_manifest` and `validate_eval_id` are not edited.

Acceptance criteria:
- `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_suite_loader.py -q` taken after adding the two tests and before changing `load`; it shows the five cases (F6) of `test_load_rejects_duplicate_ids` failing and `test_every_shipped_suite_loads` passing.
- `./artifacts/t1-green.log` holds the output of the same command after the change, with every test in the file passing.
- A suite whose written ids repeat is refused before any call to the capability resolver; a suite whose ids are equal only after expansion (case c) is refused after expansion. Both refusals are a `SchemaError` with the path `$.evals` and a message that names every repeated id.
- `SchemaError` stays a member of the tuple `SuiteLoaderError`, which `src/superclaude/cli/eval/commands.py` already turns into exit code 2 in `eval run`, `eval list` and `eval describe`; `commands.py` is not edited and the existing test `test_schema_error_maps_to_exit_code_two` passes without an edit.
- `./artifacts/t1-callers.log` holds the output of `uv run pytest tests/cli/eval/test_schema_id_rejection.py tests/cli/eval/test_path_traversal.py -q`, the two other test files that call `SuiteLoader.load`, with every test passing.
- Start state: none, launch path unchanged: src/superclaude/cli/eval/commands.py:1780
(AC ids: T1.AC1..T1.ACk, the bullets under 'Acceptance criteria:' in order.)

Global constraints: 
## Constraints

- Only these files change: `src/superclaude/cli/eval/loader.py`, `src/superclaude/cli/eval/run_report.py`, `tests/cli/eval/test_suite_loader.py`, `tests/cli/eval/test_run_report.py`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/coverage.py`, `src/superclaude/cli/eval/reporter.py`, `src/superclaude/cli/eval/models.py` and every file under `src/superclaude/cli/eval/suites/` are not edited.
- The refusal uses the existing `SchemaError` class of `src/superclaude/cli/eval/loader.py`; no new exception class and no new exit code.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Use `uv` for every Python command.

Start sha: 178b76a756db6715be114db43c2eca0851e82150
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/eval/loader.py b/src/superclaude/cli/eval/loader.py
index 4d7051e95..57037f07a 100644
--- a/src/superclaude/cli/eval/loader.py
+++ b/src/superclaude/cli/eval/loader.py
@@ -31,6 +31,7 @@ What this module is **not** responsible for:
 
 from __future__ import annotations
 
+from collections import Counter
 from dataclasses import dataclass, field
 from pathlib import Path
 from typing import Any, Iterable, Mapping, Protocol, runtime_checkable
@@ -428,6 +429,24 @@ class PermissiveCapabilityResolver:
         return ()
 
 
+def _refuse_repeated_ids(manifest_path: Path, ids: Iterable[str], how: str) -> None:
+    """Raise :class:`SchemaError` naming every id that occurs more than once.
+
+    The ids are named in order of first appearance; ``how`` says at which
+    stage they collide (as written, or after parameterize expansion).
+    """
+
+    counts = Counter(ids)  # a Counter keeps its keys in first-appearance order
+    repeated = [eval_id for eval_id, count in counts.items() if count > 1]
+    if not repeated:
+        return
+    named = ", ".join(repr(eval_id) for eval_id in repeated)
+    raise SchemaError(
+        manifest_path,
+        (_Violation(path="$.evals", message=f"eval ids {how}: {named}"),),
+    )
+
+
 @dataclass(frozen=True)
 class ParsedSuite:
     """Schema-validated, capability-checked, parameterize-expanded suite.
@@ -463,13 +482,18 @@ class SuiteLoader:
        FR-SCH2 / NFR-SEC1. Runs BEFORE capability resolution so a
        traversal-pattern id cannot trigger ``shutil.which`` calls or
        network MCP-reachability probes.
+       Right after it, **written ids must be unique**: a repeated
+       ``evals[].id`` is a ``SchemaError`` at ``$.evals``, also raised
+       BEFORE capability resolution.
     3. **Capability resolution** (the injected :class:`CapabilityResolver`)
        — COMP-009 contract surface.
     4. **Parameterize expansion** — generate ``E2.1, E2.2, ...`` from
        ``parameterize:`` rows, base-id suffixed by ``.{index}``.
     5. **Expanded-id regex re-check** (``validate_eval_id`` again) —
        the load-bearing FR-SCH2 application that closes the
-       expansion-time path-traversal surface.
+       expansion-time path-traversal surface. Then **expanded ids must
+       be unique**: a written ``E2.1`` beside an ``E2`` with rows is a
+       ``SchemaError`` at ``$.evals``.
 
     Every typed error (``SchemaError``, ``InvalidEvalId``,
     ``UnresolvedCapability``) is allowed to propagate as-is so CLI
@@ -507,7 +531,10 @@ class SuiteLoader:
 
         Raises:
             SchemaError: Manifest read / YAML decode / jsonschema
-                violation. Exit-mapped via
+                violation, or an eval id that occurs more than once
+                (as written, checked before capability resolution, or
+                after parameterize expansion); the message names every
+                repeated id. Exit-mapped via
                 :data:`SCHEMA_ERROR_EXIT_CODE`.
             InvalidEvalId: A static or post-expansion eval id failed
                 :func:`validate_eval_id`. Exit-mapped via
@@ -533,6 +560,14 @@ class SuiteLoader:
         for entry in raw_evals:
             validate_eval_id(entry.get("id"))
 
+        # Written ids must be unique, also BEFORE the capability resolver:
+        # two evaluations with one id would write to the same folder.
+        _refuse_repeated_ids(
+            manifest_path,
+            [entry["id"] for entry in raw_evals],
+            "written more than once",
+        )
+
         # Stage 4: capability resolution. Each eval's ``requires`` list
         # is funnelled through the injected resolver; the first eval
         # with unresolved capabilities short-circuits the load.
@@ -546,6 +581,13 @@ class SuiteLoader:
         for entry in raw_evals:
             expanded.extend(self._expand_entry(entry))
 
+        # A written ``E2.1`` beside an ``E2`` with rows repeats only here.
+        _refuse_repeated_ids(
+            manifest_path,
+            [spec.id for spec in expanded],
+            "equal after parameterize expansion",
+        )
+
         return ParsedSuite(
             name=manifest["name"],
             version=manifest["version"],
diff --git a/tests/cli/eval/test_suite_loader.py b/tests/cli/eval/test_suite_loader.py
index a98260ed6..4bc8223bc 100644
--- a/tests/cli/eval/test_suite_loader.py
+++ b/tests/cli/eval/test_suite_loader.py
@@ -274,6 +274,88 @@ def test_load_rejects_post_expansion_unsafe_id() -> None:
             loader.load("/dev/null")
 
 
+# --- error path: a repeated id -> SchemaError ------------------------------
+
+
+def _entry(eval_id: str, *, rows: int = 0) -> dict:
+    entry: dict = {"id": eval_id, "title": f"{eval_id} title", "requires": ["cap.x"]}
+    if rows:
+        entry["parameterize"] = [{"key": f"v{i}"} for i in range(rows)]
+    return entry
+
+
+@pytest.mark.parametrize(
+    ("evals", "named_ids", "written_ids_repeat"),
+    [
+        pytest.param([_entry("E1"), _entry("E1")], ["E1"], True, id="a-same-id-twice"),
+        pytest.param(
+            [_entry("E2"), _entry("E2", rows=2)], ["E2"], True, id="b-plain-and-rows"
+        ),
+        pytest.param(
+            [_entry("E2.1"), _entry("E2", rows=2)],
+            ["E2.1"],
+            False,
+            id="c-equal-only-after-expansion",
+        ),
+        pytest.param(
+            [_entry("E2", rows=2), _entry("E2", rows=2)],
+            ["E2"],
+            True,
+            id="d-both-with-rows",
+        ),
+        pytest.param(
+            [_entry("E3"), _entry("E1"), _entry("E1"), _entry("E3")],
+            ["E3", "E1"],
+            True,
+            id="e-two-ids-in-first-appearance-order",
+        ),
+    ],
+)
+def test_load_rejects_duplicate_ids(
+    evals: list[dict], named_ids: list[str], written_ids_repeat: bool
+) -> None:
+    """Two evaluations with one id would share a folder: the suite is refused."""
+
+    manifest = {
+        "name": "fake",
+        "version": "1.0",
+        "description": "",
+        "defaults": {},
+        "required_binaries": [],
+        "optional_capabilities": [],
+        "evals": evals,
+    }
+    resolver = _RecordingResolver()
+    loader = SuiteLoader(capability_resolver=resolver)
+    with patch(
+        "superclaude.cli.eval.loader._validate_manifest_dict",
+        return_value=manifest,
+    ):
+        with pytest.raises(SchemaError) as excinfo:
+            loader.load("/dev/null")
+
+    assert len(excinfo.value.violations) == 1
+    path, message = excinfo.value.violations[0]
+    assert path == "$.evals"
+    positions = [message.find(repr(eval_id)) for eval_id in named_ids]
+    assert -1 not in positions, message
+    assert positions == sorted(positions), message
+    if written_ids_repeat:
+        assert resolver.calls == [], "resolver MUST NOT run when written ids repeat"
+
+
+def test_every_shipped_suite_loads() -> None:
+    """No suite file shipped in the package repeats an id."""
+
+    from superclaude.cli.eval.suites import SCHEMA_PATH
+
+    suite_files = sorted(SCHEMA_PATH.parent.glob("*.yaml"))
+    assert suite_files, "no shipped suite file found"
+    for suite_file in suite_files:
+        ids = [spec.id for spec in SuiteLoader().load(suite_file).evals]
+        assert len(ids) == len(set(ids)), suite_file.name
+
+
 # --- error path 3: UnresolvedCapability -> exit 2 --------------------------
 
 

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t1-red.log ---
............FFFFF..............                                          [100%]
=================================== FAILURES ===================================
_______________ test_load_rejects_duplicate_ids[a-same-id-twice] _______________
tests/cli/eval/test_suite_loader.py:334: in test_load_rejects_duplicate_ids
    with pytest.raises(SchemaError) as excinfo:
E   Failed: DID NOT RAISE SchemaError
______________ test_load_rejects_duplicate_ids[b-plain-and-rows] _______________
tests/cli/eval/test_suite_loader.py:334: in test_load_rejects_duplicate_ids
    with pytest.raises(SchemaError) as excinfo:
E   Failed: DID NOT RAISE SchemaError
________ test_load_rejects_duplicate_ids[c-equal-only-after-expansion] _________
tests/cli/eval/test_suite_loader.py:334: in test_load_rejects_duplicate_ids
    with pytest.raises(SchemaError) as excinfo:
E   Failed: DID NOT RAISE SchemaError
______________ test_load_rejects_duplicate_ids[d-both-with-rows] _______________
tests/cli/eval/test_suite_loader.py:334: in test_load_rejects_duplicate_ids
    with pytest.raises(SchemaError) as excinfo:
E   Failed: DID NOT RAISE SchemaError
_____ test_load_rejects_duplicate_ids[e-two-ids-in-first-appearance-order] _____
tests/cli/eval/test_suite_loader.py:334: in test_load_rejects_duplicate_ids
    with pytest.raises(SchemaError) as excinfo:
E   Failed: DID NOT RAISE SchemaError
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_suite_loader.py::test_load_rejects_duplicate_ids[a-same-id-twice]
FAILED tests/cli/eval/test_suite_loader.py::test_load_rejects_duplicate_ids[b-plain-and-rows]
FAILED tests/cli/eval/test_suite_loader.py::test_load_rejects_duplicate_ids[c-equal-only-after-expansion]
FAILED tests/cli/eval/test_suite_loader.py::test_load_rejects_duplicate_ids[d-both-with-rows]
FAILED tests/cli/eval/test_suite_loader.py::test_load_rejects_duplicate_ids[e-two-ids-in-first-appearance-order]
5 failed, 26 passed, 1 warning in 2.51s
rc=1

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t1-green.log ---
...............................                                          [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
31 passed, 1 warning in 2.81s
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-155325/artifacts/t1-callers.log ---
...................................                                      [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
35 passed, 1 warning in 2.23s
rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:59Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
call codegraph only when index_state: fresh, never to widen scope
Dependents of SuiteLoader.load not in the diff (confirmed by Read of the call site): src/superclaude/cli/eval/commands.py:1091 (resolve_suite_manifest), src/superclaude/cli/eval/commands.py:1130 (describe_suite), src/superclaude/cli/eval/commands.py:1779 (eval_run); tests/cli/eval/test_schema_id_rejection.py, tests/cli/eval/test_path_traversal.py, tests/cli/eval/test_describe.py:83, tests/cli/eval/test_handoff_suite.py:28, tests/cli/eval/test_no_pty_exclusion.py:154.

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
