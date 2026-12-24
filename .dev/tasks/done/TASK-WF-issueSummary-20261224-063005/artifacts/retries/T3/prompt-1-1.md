6e7e9ac3a35a1874c997300e8fa238bcc3976bc4
Review one task for spec compliance.

Task brief: ## Task 3: Take the median of each test over several runs

Depends on: Task 1

In `scripts/ci_selection.py`, let `timings --from` take one folder per run, several times or several folders after one flag (`nargs="+"`, `action="extend"`). Each folder is read on its own with the reader of Task 1, so duplicates are judged within one run only.

For each test, the recorded seconds are the median of its per-run totals, over the runs that have the test. A file's seconds are the sum of those medians over its tests. A `slow_items` entry is a test whose median total is at least one second; it stores the median of each phase. With one run the result equals today's.

When `--commit` is not given, read the commit from the first folder's `record.json`, or from the first `record.json` in its sub-folders in sorted order. The printed line also says from how many runs the record was built. Keep the `ci-timings/1` shape.

Acceptance criteria:
- `timings --from A B C` and `timings --from A --from B --from C` write the same record.
- With three synthetic runs where one holds an outlier for a test, the record holds that test's median, not its mean or sum, and the file's seconds are the sum of the per-test medians.
- A test missing from one run takes the median of the runs that have it.
- One folder gives the same record as before; the existing tests pass, and new tests in `tests/ci_support/test_selection_partition.py` cover the cases above. Run `uv run pytest tests/ci_support/test_selection_partition.py`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:548

AC ids: the bullets under 'Acceptance criteria:' are T3.AC1, T3.AC2, ... in order.
Global constraints: ## Constraints

- The new report is advice only. It never adds to the list of problems of a check and never changes an exit code. Every existing failure of the summary check stays as it is.
- Change only `scripts/ci_selection.py`, `tests/ci_support/test_selection_check.py`, `tests/ci_support/test_selection_partition.py` and `docs/developer-guide/test-suite-and-ci.md`. In the script, touch only the timing-record code and the summary phase of `check`. Do not touch `check_compare` (another change edits it at the same time) or any file under `.github/`.
- Do not rewrite `tests/ci_support/timings.json`.
- Spreading long test cases of one file over several processes (the optional item of the source) is out of scope.
- Use `uv run` for every Python command. Add no dependency.
Start sha: 6e7e9ac3a35a1874c997300e8fa238bcc3976bc4
Diff against the start snapshot: (repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1713)
diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 62f5908b4..2e241e253 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -553,26 +553,45 @@ def run_item_times(folder: str | Path) -> dict[str, tuple[float, float, float]]:
 
 
 def build_timings(
-    folder: str | Path, source_run: str | None = None, commit: str | None = None
+    folders: str | Path | list[str],
+    source_run: str | None = None,
+    commit: str | None = None,
 ) -> dict:
-    """The ``ci-timings/1`` record built from the ``timing-*.json`` files the recorder wrote into ``folder``."""
+    """The ``ci-timings/1`` record built from one folder of timing files per run.
+
+    Each test gets the median of its per-run totals, over the runs that have it."""
+    if isinstance(folders, (str, Path)):
+        folders = [folders]
+    runs = [run_item_times(folder) for folder in folders]
     files: dict[str, dict] = {}
     slow: dict[str, dict] = {}
-    for nodeid, phases in run_item_times(folder).items():
-        total = _total(phases)
+    for nodeid in dict.fromkeys(nodeid for run in runs for nodeid in run):
+        readings = [run[nodeid] for run in runs if nodeid in run]
+        total = statistics.median([_total(phases) for phases in readings])
         file_entry = files.setdefault(
             nodeid.split("::", 1)[0], {"seconds": 0.0, "items": 0}
         )
         file_entry["seconds"] += total
         file_entry["items"] += 1
         if total >= SLOW_ITEM_SECONDS:
-            slow[nodeid] = {k: round(x, 3) for k, x in zip(PHASES, phases, strict=True)}
+            slow[nodeid] = {
+                k: round(statistics.median(seconds), 3)
+                for k, seconds in zip(PHASES, zip(*readings, strict=True), strict=True)
+            }
     for entry in files.values():
         entry["seconds"] = round(entry["seconds"], 3)
     if commit is None:
-        record = Path(folder) / "record.json"
-        if record.is_file():
-            commit = json.loads(record.read_text(encoding="utf-8")).get("commit")
+        first = Path(folders[0])
+        for record in [first / "record.json", *sorted(first.glob("*/record.json"))]:
+            if not record.is_file():
+                continue
+            try:
+                commit = json.loads(record.read_text(encoding="utf-8")).get("commit")
+            except Exception as exc:  # a bad file is an input error, never a traceback
+                raise InputError(
+                    f"cannot read {record}: {type(exc).__name__}: {exc}"
+                ) from exc
+            break
     return {
         "schema": TIMINGS_SCHEMA,
         "source_run": source_run,
@@ -586,8 +605,10 @@ def _cmd_timings(args: argparse.Namespace) -> int:
     body = build_timings(args.source, args.source_run, args.commit)
     out = Path(args.out) if args.out else TIMINGS_PATH
     out.write_text(json.dumps(body, indent=1, sort_keys=True) + "\n", encoding="utf-8")
+    runs = len(args.source)
     print(
-        f"wrote {out}: {len(body['files'])} files, {len(body['slow_items'])} slow items"
+        f"wrote {out}: {len(body['files'])} files, {len(body['slow_items'])} slow items, "
+        f"from {runs} run{'' if runs == 1 else 's'}"
     )
     return EXIT_OK
 
@@ -2066,8 +2087,10 @@ def build_parser() -> argparse.ArgumentParser:
         "--from",
         dest="source",
         required=True,
+        nargs="+",
+        action="extend",
         metavar="DIR",
-        help="folder with timing-*.json files",
+        help="one folder per run, with timing-*.json files or one sub-folder per lane that holds them",
     )
     p_tim.add_argument(
         "--out",
@@ -2075,12 +2098,14 @@ def build_parser() -> argparse.ArgumentParser:
         help="file to write (default tests/ci_support/timings.json)",
     )
     p_tim.add_argument(
-        "--source-run", default=None, help="link of the run the files came from"
+        "--source-run",
+        default=None,
+        help="link of the run, or of the runs, the files came from",
     )
     p_tim.add_argument(
         "--commit",
         default=None,
-        help="commit of that run (default: read from record.json)",
+        help="commit of the runs (default: read from a record.json of the first folder)",
     )
     p_tim.set_defaults(func=_cmd_timings)
 
diff --git a/tests/ci_support/test_selection_partition.py b/tests/ci_support/test_selection_partition.py
index 7d68075fa..6d50c2c21 100644
--- a/tests/ci_support/test_selection_partition.py
+++ b/tests/ci_support/test_selection_partition.py
@@ -373,6 +373,49 @@ def test_one_folder_per_lane_is_read_and_a_test_two_lanes_ran_counts_once(
     assert body["slow_items"]["t.py::a"]["call"] == 5.0
 
 
+def test_several_runs_give_each_test_its_median_and_a_file_their_sum(
+    cli, tmp_path, capsys
+):
+    runs = []
+    for number, items in enumerate(
+        (
+            {"t.py::a": _item(call=2.0), "t.py::b": _item(call=1.0)},
+            {"t.py::a": _item(call=30.0), "t.py::b": _item(call=5.0)},
+            {"t.py::a": _item(call=3.0)},
+        ),
+        start=1,
+    ):
+        lane = tmp_path / f"run-{number}" / "ci-record-shard-0"
+        lane.mkdir(parents=True)
+        _timing_folder(lane, items)
+        (lane / "record.json").write_text(f'{{"commit": "sha{number}"}}', "utf-8")
+        runs.append(str(tmp_path / f"run-{number}"))
+    later_lane = tmp_path / "run-1" / "ci-record-shard-1"
+    later_lane.mkdir()
+    (later_lane / "record.json").write_text('{"commit": "other"}', "utf-8")
+    once, repeated = tmp_path / "once.json", tmp_path / "repeated.json"
+
+    assert cli.main(["timings", "--from", *runs, "--out", str(once)]) == 0
+    assert "from 3 runs" in capsys.readouterr().out
+    flags = [arg for run in runs for arg in ("--from", run)]
+    assert cli.main(["timings", *flags, "--out", str(repeated)]) == 0
+
+    assert once.read_bytes() == repeated.read_bytes()
+    body = json.loads(once.read_text(encoding="utf-8"))
+    assert body["files"]["t.py"] == {"seconds": 6.0, "items": 2}
+    assert body["slow_items"]["t.py::a"]["call"] == 3.0
+    assert body["commit"] == "sha1"
+
+
+def test_a_malformed_run_record_is_an_input_error_that_names_it(cli, tmp_path, capsys):
+    _timing_folder(tmp_path, {"t.py::a": _item()})
+    (tmp_path / "record.json").write_text("not json", "utf-8")
+    out = tmp_path / "x.json"
+    assert cli.main(["timings", "--from", str(tmp_path), "--out", str(out)]) == 2
+    assert "record.json" in capsys.readouterr().err
+    assert not out.exists()
+
+
 def test_a_test_in_two_timing_files_of_one_lane_folder_is_refused(cli, tmp_path):
     lane = tmp_path / "ci-record-shard-0"
     lane.mkdir()

Dependents outside the touched files (grep floor): none call build_timings; docs/developer-guide/test-suite-and-ci.md:91 names the timings command (Task 4 covers it).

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
