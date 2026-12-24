857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c
Review one task for spec compliance.

Task brief: ## Task 1: Add one reader for the timing files of a run

In `scripts/ci_selection.py`, add one function that returns the `setup`, `call` and `teardown` seconds of every test of one run, and make `build_timings` use it instead of its own reading loop.

The folder it takes holds either `timing-*.json` files (the layout `tests/ci_support/record.py` writes) or one sub-folder per lane artifact that holds them (the layout of a run's downloaded `ci-record-*` artifacts, as the `test-summary` job of `.github/workflows/test.yml` sees them). Read both: the folder itself and its direct sub-folders.

Two lanes of one run can run the same test (the swarm lanes and the shard lanes do). Count such a test once, taking the reading with the larger total. A test id in two files of one folder stays an input error, as today.

A timing file that cannot be read or parsed, or an entry without numeric `setup`, `call` and `teardown`, raises `InputError` naming the file. Negative or non-finite numbers are refused the same way. No timing file at all stays the input error it is today.

Acceptance criteria:
- `timings --from DIR` on a flat folder writes the same `files` and `slow_items` as before this change.
- `timings --from DIR` also works on a folder of per-artifact sub-folders, and a test present in two sub-folders is counted once with its larger total.
- A test id in two timing files of the same folder still exits 2.
- A malformed timing file or entry exits 2 with a message that names the file, not a traceback.
- The existing tests in `tests/ci_support/test_selection_partition.py`, including the two direct calls of `build_timings`, pass; new tests there cover the sub-folder layout, the two-lane case and a malformed entry. Run `uv run pytest tests/ci_support/test_selection_partition.py`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:548

AC ids: the bullets under 'Acceptance criteria:' are T1.AC1, T1.AC2, ... in order.
Global constraints: ## Constraints

- The new report is advice only. It never adds to the list of problems of a check and never changes an exit code. Every existing failure of the summary check stays as it is.
- Change only `scripts/ci_selection.py`, `tests/ci_support/test_selection_check.py`, `tests/ci_support/test_selection_partition.py` and `docs/developer-guide/test-suite-and-ci.md`. In the script, touch only the timing-record code and the summary phase of `check`. Do not touch `check_compare` (another change edits it at the same time) or any file under `.github/`.
- Do not rewrite `tests/ci_support/timings.json`.
- Spreading long test cases of one file over several processes (the optional item of the source) is out of scope.
- Use `uv run` for every Python command. Add no dependency.
Start sha: 857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c
Diff against the start snapshot: (repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1713)
diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index f4df45193..87261736f 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -32,6 +32,7 @@ import ast
 import fnmatch
 import hashlib
 import json
+import math
 import os
 import re
 import shlex
@@ -332,6 +333,7 @@ TIMINGS_PATH = REPO_ROOT / "tests" / "ci_support" / "timings.json"
 TIMINGS_SCHEMA = "ci-timings/1"
 DEFAULT_SECONDS = 1.0
 SLOW_ITEM_SECONDS = 1.0
+PHASES = ("setup", "call", "teardown")
 
 
 def load_timings(path: str | Path | None = None) -> dict:
@@ -497,39 +499,73 @@ def _cmd_partition(args: argparse.Namespace) -> int:
     return EXIT_OK
 
 
-def build_timings(
-    folder: str | Path, source_run: str | None = None, commit: str | None = None
-) -> dict:
-    """The ``ci-timings/1`` record built from the ``timing-*.json`` files the recorder wrote into ``folder``."""
-    files: dict[str, dict] = {}
-    slow: dict[str, dict] = {}
-    seen: dict[str, str] = {}
-    paths = sorted(Path(folder).glob("timing-*.json"))
+def _total(phases: tuple[float, float, float]) -> float:
+    # Plain "+": sum() rounds differently from Python 3.12 on, which would move the slow-item boundary.
+    setup, call, teardown = phases
+    return setup + call + teardown
+
+
+def _timing_entries(path: Path) -> dict[str, tuple[float, float, float]]:
+    """(setup, call, teardown) seconds per test id of one timing file; any bad content raises."""
+    body = json.loads(path.read_text(encoding="utf-8"))
+    entries: dict[str, tuple[float, float, float]] = {}
+    for nodeid, entry in body.get("items", {}).items():
+        values = [entry[k] for k in PHASES]
+        if not all(type(x) in (int, float) for x in values):  # bool is refused
+            raise ValueError(f"non-numeric seconds for {nodeid}")
+        phases = tuple(float(x) for x in values)
+        if not (all(x >= 0 for x in phases) and math.isfinite(_total(phases))):
+            raise ValueError(f"negative or non-finite seconds for {nodeid}")
+        entries[nodeid] = phases
+    return entries
+
+
+def run_item_times(folder: str | Path) -> dict[str, tuple[float, float, float]]:
+    """(setup, call, teardown) seconds of every test of one run.
+
+    ``folder`` holds ``timing-*.json`` files, or one sub-folder per lane artifact that does. An id in two files
+    of one folder is refused; an id that two lanes ran counts once, with its larger total."""
+    root = Path(folder)
+    paths = sorted([*root.glob("timing-*.json"), *root.glob("*/timing-*.json")])
     if not paths:
         raise InputError(f"no timing-*.json file in {folder}")
+    times: dict[str, tuple[float, float, float]] = {}
+    seen: dict[tuple[Path, str], str] = {}
     for path in paths:
         try:
-            body = json.loads(path.read_text(encoding="utf-8"))
-        except (OSError, ValueError) as exc:
-            raise InputError(f"cannot read {path}: {exc}") from exc
-        for nodeid, entry in body.get("items", {}).items():
-            if nodeid in seen:
+            entries = _timing_entries(path)
+        except (
+            Exception
+        ) as exc:  # whatever a bad file provokes is an input error, never a traceback
+            raise InputError(
+                f"cannot read {path}: {type(exc).__name__}: {exc}"
+            ) from exc
+        for nodeid, phases in entries.items():
+            if (path.parent, nodeid) in seen:
                 raise InputError(
-                    f"{nodeid} has timing entries in both {seen[nodeid]} and {path.name}"
+                    f"{nodeid} has timing entries in both {seen[path.parent, nodeid]} and {path.name}"
                 )
-            seen[nodeid] = path.name
-            total = (
-                float(entry["setup"]) + float(entry["call"]) + float(entry["teardown"])
-            )
-            file_entry = files.setdefault(
-                nodeid.split("::", 1)[0], {"seconds": 0.0, "items": 0}
-            )
-            file_entry["seconds"] += total
-            file_entry["items"] += 1
-            if total >= SLOW_ITEM_SECONDS:
-                slow[nodeid] = {
-                    k: round(float(entry[k]), 3) for k in ("setup", "call", "teardown")
-                }
+            seen[path.parent, nodeid] = path.name
+            if nodeid not in times or _total(phases) > _total(times[nodeid]):
+                times[nodeid] = phases
+    return times
+
+
+def build_timings(
+    folder: str | Path, source_run: str | None = None, commit: str | None = None
+) -> dict:
+    """The ``ci-timings/1`` record built from the ``timing-*.json`` files the recorder wrote into ``folder``."""
+    files: dict[str, dict] = {}
+    slow: dict[str, dict] = {}
+    for nodeid, phases in run_item_times(folder).items():
+        total = _total(phases)
+        file_entry = files.setdefault(
+            nodeid.split("::", 1)[0], {"seconds": 0.0, "items": 0}
+        )
+        file_entry["seconds"] += total
+        file_entry["items"] += 1
+        if total >= SLOW_ITEM_SECONDS:
+            slow[nodeid] = {k: round(x, 3) for k, x in zip(PHASES, phases, strict=True)}
     for entry in files.values():
         entry["seconds"] = round(entry["seconds"], 3)
     if commit is None:
diff --git a/tests/ci_support/test_selection_partition.py b/tests/ci_support/test_selection_partition.py
index 607a43309..7d68075fa 100644
--- a/tests/ci_support/test_selection_partition.py
+++ b/tests/ci_support/test_selection_partition.py
@@ -355,6 +355,79 @@ def test_timings_refuses_a_folder_without_timing_files_and_a_duplicate_id(tmp_pa
     )
 
 
+def _item(setup=0.0, call=0.0, teardown=0.0) -> dict:
+    return {"setup": setup, "call": call, "teardown": teardown, "outcome": "passed"}
+
+
+def test_one_folder_per_lane_is_read_and_a_test_two_lanes_ran_counts_once(
+    cli, tmp_path
+):
+    for name, items in (
+        ("ci-record-shard-0", {"t.py::a": _item(call=2.0), "t.py::b": _item(call=1.0)}),
+        ("ci-record-swarm-imm", {"t.py::a": _item(call=5.0)}),
+    ):
+        (tmp_path / name).mkdir()
+        _timing_folder(tmp_path / name, items)
+    body = cli.build_timings(tmp_path)
+    assert body["files"]["t.py"] == {"seconds": 6.0, "items": 2}
+    assert body["slow_items"]["t.py::a"]["call"] == 5.0
+
+
+def test_a_test_in_two_timing_files_of_one_lane_folder_is_refused(cli, tmp_path):
+    lane = tmp_path / "ci-record-shard-0"
+    lane.mkdir()
+    for name in ("timing-gw0.json", "timing-gw1.json"):
+        (lane / name).write_text(
+            json.dumps({"items": {"t.py::a": _item()}}), encoding="utf-8"
+        )
+    with pytest.raises(cli.InputError, match="has timing entries in both"):
+        cli.run_item_times(tmp_path)
+
+
+def _bad_call(value: str) -> str:
+    return '{"items": {"t.py::a": {"setup": 0, "call": %s, "teardown": 0}}}' % value
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "not json",
+        "[1]",
+        '{"items": {"t.py::a": {"setup": 0, "call": 1}}}',
+        '{"items": {"t.py::a": 3}}',
+        _bad_call('"x"'),
+        _bad_call('"5"'),
+        _bad_call("true"),
+        _bad_call("-1"),
+        _bad_call("NaN"),
+        pytest.param(_bad_call("1" + "0" * 400), id="integer-too-large"),
+        pytest.param("[" * 100_000, id="nested-too-deeply"),
+        pytest.param(
+            '{"items": {"t.py::a": {"setup": 1e308, "call": 1e308, "teardown": 1e308}}}',
+            id="infinite-total",
+        ),
+    ],
+)
+def test_a_malformed_timing_file_is_an_input_error_that_names_it(
+    cli, tmp_path, capsys, text
+):
+    (tmp_path / "timing-main.json").write_text(text, encoding="utf-8")
+    out = tmp_path / "x.json"
+    assert cli.main(["timings", "--from", str(tmp_path), "--out", str(out)]) == 2
+    assert "timing-main.json" in capsys.readouterr().err
+    assert not out.exists()
+
+
+def test_the_slow_item_boundary_adds_the_phases_the_same_way_on_every_python(
+    cli, tmp_path
+):
+    """0.7 + 0.2 + 0.1 is 0.9999999999999999, so the test stays below the 1 s boundary."""
+    body = cli.build_timings(
+        _timing_folder(tmp_path, {"t.py::a": _item(0.7, 0.2, 0.1)})
+    )
+    assert body["slow_items"] == {}
+
+
 def test_items_at_or_above_one_second_become_slow_items(cli, tmp_path):
     items = {
         "t.py::quick": {

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 1425d81a4..87261736f 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -505,6 +505,21 @@ def _total(phases: tuple[float, float, float]) -> float:
     return setup + call + teardown
 
 
+def _timing_entries(path: Path) -> dict[str, tuple[float, float, float]]:
+    """(setup, call, teardown) seconds per test id of one timing file; any bad content raises."""
+    body = json.loads(path.read_text(encoding="utf-8"))
+    entries: dict[str, tuple[float, float, float]] = {}
+    for nodeid, entry in body.get("items", {}).items():
+        values = [entry[k] for k in PHASES]
+        if not all(type(x) in (int, float) for x in values):  # bool is refused
+            raise ValueError(f"non-numeric seconds for {nodeid}")
+        phases = tuple(float(x) for x in values)
+        if not (all(x >= 0 for x in phases) and math.isfinite(_total(phases))):
+            raise ValueError(f"negative or non-finite seconds for {nodeid}")
+        entries[nodeid] = phases
+    return entries
+
+
 def run_item_times(folder: str | Path) -> dict[str, tuple[float, float, float]]:
     """(setup, call, teardown) seconds of every test of one run.
 
@@ -518,30 +533,21 @@ def run_item_times(folder: str | Path) -> dict[str, tuple[float, float, float]]:
     seen: dict[tuple[Path, str], str] = {}
     for path in paths:
         try:
-            body = json.loads(path.read_text(encoding="utf-8"))
-            for nodeid, entry in body.get("items", {}).items():
-                if (path.parent, nodeid) in seen:
-                    raise InputError(
-                        f"{nodeid} has timing entries in both {seen[path.parent, nodeid]} and {path.name}"
-                    )
-                seen[path.parent, nodeid] = path.name
-                values = [entry[k] for k in PHASES]
-                if not all(type(x) in (int, float) for x in values):  # bool is refused
-                    raise ValueError(f"non-numeric seconds for {nodeid}")
-                phases = tuple(float(x) for x in values)
-                if not all(math.isfinite(x) and x >= 0 for x in phases):
-                    raise ValueError(f"negative or non-finite seconds for {nodeid}")
-                if nodeid not in times or _total(phases) > _total(times[nodeid]):
-                    times[nodeid] = phases
+            entries = _timing_entries(path)
         except (
-            OSError,
-            ValueError,
-            KeyError,
-            TypeError,
-            AttributeError,
-            OverflowError,
-        ) as exc:
-            raise InputError(f"cannot read {path}: {exc}") from exc
+            Exception
+        ) as exc:  # whatever a bad file provokes is an input error, never a traceback
+            raise InputError(
+                f"cannot read {path}: {type(exc).__name__}: {exc}"
+            ) from exc
+        for nodeid, phases in entries.items():
+            if (path.parent, nodeid) in seen:
+                raise InputError(
+                    f"{nodeid} has timing entries in both {seen[path.parent, nodeid]} and {path.name}"
+                )
+            seen[path.parent, nodeid] = path.name
+            if nodeid not in times or _total(phases) > _total(times[nodeid]):
+                times[nodeid] = phases
     return times
 
 
diff --git a/tests/ci_support/test_selection_partition.py b/tests/ci_support/test_selection_partition.py
index 5b73d2862..7d68075fa 100644
--- a/tests/ci_support/test_selection_partition.py
+++ b/tests/ci_support/test_selection_partition.py
@@ -384,28 +384,38 @@ def test_a_test_in_two_timing_files_of_one_lane_folder_is_refused(cli, tmp_path)
         cli.run_item_times(tmp_path)
 
 
+def _bad_call(value: str) -> str:
+    return '{"items": {"t.py::a": {"setup": 0, "call": %s, "teardown": 0}}}' % value
+
+
 @pytest.mark.parametrize(
     "text",
     [
         "not json",
         "[1]",
         '{"items": {"t.py::a": {"setup": 0, "call": 1}}}',
-        '{"items": {"t.py::a": {"setup": 0, "call": "x", "teardown": 0}}}',
-        '{"items": {"t.py::a": {"setup": 0, "call": -1, "teardown": 0}}}',
-        '{"items": {"t.py::a": {"setup": 0, "call": NaN, "teardown": 0}}}',
         '{"items": {"t.py::a": 3}}',
-        '{"items": {"t.py::a": {"setup": 0, "call": "5", "teardown": 0}}}',
-        '{"items": {"t.py::a": {"setup": 0, "call": true, "teardown": 0}}}',
-        '{"items": {"t.py::a": {"setup": 0, "call": 1%s, "teardown": 0}}}'
-        % ("0" * 400),
+        _bad_call('"x"'),
+        _bad_call('"5"'),
+        _bad_call("true"),
+        _bad_call("-1"),
+        _bad_call("NaN"),
+        pytest.param(_bad_call("1" + "0" * 400), id="integer-too-large"),
+        pytest.param("[" * 100_000, id="nested-too-deeply"),
+        pytest.param(
+            '{"items": {"t.py::a": {"setup": 1e308, "call": 1e308, "teardown": 1e308}}}',
+            id="infinite-total",
+        ),
     ],
 )
-def test_a_malformed_timing_file_is_an_input_error_that_names_it(cli, tmp_path, text):
+def test_a_malformed_timing_file_is_an_input_error_that_names_it(
+    cli, tmp_path, capsys, text
+):
     (tmp_path / "timing-main.json").write_text(text, encoding="utf-8")
-    with pytest.raises(cli.InputError, match="timing-main.json"):
-        cli.run_item_times(tmp_path)
-    out = str(tmp_path / "x.json")
-    assert cli.main(["timings", "--from", str(tmp_path), "--out", out]) == 2
+    out = tmp_path / "x.json"
+    assert cli.main(["timings", "--from", str(tmp_path), "--out", str(out)]) == 2
+    assert "timing-main.json" in capsys.readouterr().err
+    assert not out.exists()
 
 
 def test_the_slow_item_boundary_adds_the_phases_the_same_way_on_every_python(

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=scripts/ci_selection.py:539 anchor="writes the same `files` and `slow_items` as before this change" chk=y,n,n,n family=float-total fix=add the three values with plain `+` (`phases[0] + phases[1] + phases[2]`), both here and in the larger-total comparison at line 524 first=A1 origin=new: On Python 3.12 and later, `sum()` adds decimals more precisely than the old `a + b + c`. For setup 0.7, call 0.2 and teardown 0.1 the old code gets 0.9999999999999999, so the test is not listed as slow, and `sum()` gives 1.0.
F1.2 sev=blocking trigger=B1 ac=T1.AC4 at=scripts/ci_selection.py:522 anchor="A malformed timing file or entry exits 2 with a message that names the file" chk=y,n,n,n family=entry-validation fix=reject any value that is not an int or float, including true/false, before converting it, and add test cases first=A1 origin=new: `float()` accepts text and true/false, so `"call": "5"` is read as 5.0 seconds and `"call": true` as 1.0, with no error.
F1.3 sev=blocking trigger=B1 ac=T1.AC4 at=scripts/ci_selection.py:527 anchor="not a traceback" chk=y,n,n,n family=entry-validation fix=add `OverflowError` to the caught errors first=A1 origin=new: A very large whole number makes `float()` raise `OverflowError`, which is not caught.
F2.1 sev=blocking trigger=B1 ac=T1.AC4 at=scripts/ci_selection.py:536 anchor="A malformed timing file or entry exits 2 with a message that names the file, not a traceback" chk=y,n,n,n family=entry-validation fix=add `RecursionError` to the caught errors and add `"[" * 100000` to the malformed-file test cases first=A2 origin=fix-induced: A timing file with very deeply nested brackets makes `json.loads` raise `RecursionError`, which is not caught. `timings --from` on 100,000 opening brackets gave a traceback instead of exit 2.

Saved-probe re-check hit locations (may be empty): scripts/ci_selection.py:367
scripts/ci_selection.py:1034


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
