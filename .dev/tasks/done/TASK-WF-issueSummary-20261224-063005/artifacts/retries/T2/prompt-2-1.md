a173542d983b76213095620fad1a5418346dc08a
Review one task for spec compliance.

Task brief: ## Task 2: Name unrecorded test files and warn for the slow ones

Depends on: Task 1

Covers: REQ-1713001, REQ-1713002, REQ-1713003

In `scripts/ci_selection.py`, extend the summary phase of `check` (`_cmd_check`, the branch that calls `check_summary`). Read the run's per-test seconds from the `--records` folder with the reader of Task 1, total them per test file (the part of the test id before the first `::`), and keep the files that have no usable entry in the timing record. "No usable entry" is the same condition `file_seconds` uses: the path is not under `files`, or its entry has no `seconds`. The record is read with `load_timings(args.timings)`; update the help text of `--timings` to say the summary phase uses it too.

Output, only for those files, slowest first, all of them (no cap):
- in the notes the command already prints: one count line, then one line per file with its seconds;
- for each file over 60.0 seconds, a GitHub warning line that starts at the beginning of the line (`::warning file=<path>,title=...::<message>`), naming the file, its seconds and the developer guide;
- when the environment variable `GITHUB_STEP_SUMMARY` is set, a Markdown table of the same files and seconds appended to that file, with a mark on the files over 60 seconds, so they are named on the run's summary page.

When every file that ran is recorded, print one note saying so and write nothing to the step summary.

Test paths come from the pull request under test, so treat them as untrusted: escape `%`, carriage return and line feed in every printed path (and `:` and `,` inside the `file=` property), and use the script's `_cell` helper for table cells.

Anything that goes wrong while building or writing this report (no timing files, a malformed timing file, an unreadable timing record, a step summary that cannot be written) becomes one note that says the report was skipped and why. It never changes the result of the check. `--baseline` returns early as today and prints no report.

Acceptance criteria:
- A test file that ran and has no entry in the timing record is named with its total seconds in the command output and in the step summary file.
- A file over 60 seconds without an entry prints one `::warning` line and the command still exits 0 when nothing else is wrong. A file of exactly 60 seconds, a shorter unrecorded file and a slow recorded file print no warning.
- Seconds of one file that ran on two workers or two shards are added up; a test run by two lanes is counted once.
- A run with a failing check (for example a missing lane record) still exits 1, and a malformed timing file does not turn a passing run red.
- New tests in `tests/ci_support/test_selection_check.py` call the command through `cli.main` with small synthetic lane records (built with `_records` / `_write_lane` plus timing files) and a temporary timing record, and cover: a short unrecorded file listed without a warning, a slow one with a warning and exit 0, the 60-second boundary, a recorded slow file, an escaped hostile path, and the skipped-report note. Every such test sets or removes `GITHUB_STEP_SUMMARY` itself, so a test run in CI never writes to the real summary page.
- The existing tests of that file pass. Run `uv run pytest tests/ci_support/test_selection_check.py`.
- Start state: none, launch path unchanged: .github/workflows/test.yml:421

AC ids: the bullets under 'Acceptance criteria:' are T2.AC1, T2.AC2, ... in order.
Global constraints: ## Constraints

- The new report is advice only. It never adds to the list of problems of a check and never changes an exit code. Every existing failure of the summary check stays as it is.
- Change only `scripts/ci_selection.py`, `tests/ci_support/test_selection_check.py`, `tests/ci_support/test_selection_partition.py` and `docs/developer-guide/test-suite-and-ci.md`. In the script, touch only the timing-record code and the summary phase of `check`. Do not touch `check_compare` (another change edits it at the same time) or any file under `.github/`.
- Do not rewrite `tests/ci_support/timings.json`.
- Spreading long test cases of one file over several processes (the optional item of the source) is out of scope.
- Use `uv run` for every Python command. Add no dependency.
Start sha: a173542d983b76213095620fad1a5418346dc08a
Diff against the start snapshot: (repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1713)
diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 87261736f..62f5908b4 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -333,6 +333,7 @@ TIMINGS_PATH = REPO_ROOT / "tests" / "ci_support" / "timings.json"
 TIMINGS_SCHEMA = "ci-timings/1"
 DEFAULT_SECONDS = 1.0
 SLOW_ITEM_SECONDS = 1.0
+SLOW_FILE_SECONDS = 60.0  # the summary check warns about an unrecorded file above this
 PHASES = ("setup", "call", "teardown")
 
 
@@ -1184,6 +1185,68 @@ def _need(args: argparse.Namespace, *names: str) -> None:
         raise InputError(f"check --phase {args.phase} needs {', '.join(missing)}")
 
 
+def _escape(text: str, in_property: bool = False) -> str:
+    """Escape text for a GitHub workflow command; test paths come from the pull request under test."""
+    # A file name that is not UTF-8 holds lone surrogates, which printing and writing would refuse.
+    text = text.encode("utf-8", "backslashreplace").decode("utf-8")
+    text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
+    if in_property:
+        text = text.replace(":", "%3A").replace(",", "%2C")
+    return text
+
+
+def unrecorded_files(
+    times: dict[str, tuple[float, float, float]], timings: dict
+) -> list[tuple[str, float]]:
+    """(file, seconds) of every file that ran and has no entry with seconds in the timing record, slowest first."""
+    totals: dict[str, float] = {}
+    for nodeid, phases in times.items():
+        path = nodeid.split("::", 1)[0]
+        totals[path] = totals.get(path, 0.0) + _total(phases)
+    missing = []
+    for path, total in totals.items():
+        entry = timings.get("files", {}).get(path)
+        if not (isinstance(entry, dict) and "seconds" in entry):
+            missing.append((path, round(total, 3)))
+    return sorted(missing, key=lambda item: (-item[1], item[0]))
+
+
+def report_unrecorded(records: Path, timings_path: str | None) -> list[str]:
+    """Notes on the test files that ran without a timing entry. Advice only: it never fails the check."""
+    try:
+        missing = unrecorded_files(run_item_times(records), load_timings(timings_path))
+        if not missing:
+            return ["every test file that ran is in the timing record"]
+        notes = [
+            f"test files that ran without an entry in the timing record: {len(missing)}"
+        ]
+        notes += [f"  {took:.1f} s  {_escape(path)}" for path, took in missing]
+        notes += [
+            f"::warning file={_escape(path, True)},title=Slow test file is not in the timing record"
+            f"::{_escape(path)} took {took:.1f} s and has no entry in tests/ci_support/timings.json; "
+            "rebuild the record, see docs/developer-guide/test-suite-and-ci.md"
+            for path, took in missing
+            if took > SLOW_FILE_SECONDS
+        ]
+        summary = os.environ.get("GITHUB_STEP_SUMMARY")
+        if summary:
+            rows = [
+                f"| {took:.1f} | {_cell(_escape(path))} | "
+                f"{f'over {SLOW_FILE_SECONDS:.0f} s' if took > SLOW_FILE_SECONDS else ''} |"
+                for path, took in missing
+            ]
+            with open(summary, "a", encoding="utf-8") as handle:
+                handle.write(
+                    "### Test files that are not in the timing record\n\n"
+                    "| seconds | file | |\n|---|---|---|\n" + "\n".join(rows) + "\n"
+                )
+        return notes
+    except (
+        Exception
+    ) as exc:  # advice only: nothing here may change the result of the check
+        return [f"timing report skipped: {_escape(str(exc))}"]
+
+
 def _cmd_check(args: argparse.Namespace) -> int:
     started = time.monotonic()
     if args.baseline and args.phase in ("job", "summary"):
@@ -1240,6 +1303,7 @@ def _cmd_check(args: argparse.Namespace) -> int:
             needs,
         )
         notes.extend(found)
+        notes.extend(report_unrecorded(Path(args.records), args.timings))
     else:
         _need(args, "baseline_records", "candidate_records")
         problems, found = check_compare(
@@ -2089,7 +2153,8 @@ def build_parser() -> argparse.ArgumentParser:
     p_chk.add_argument(
         "--timings",
         default=None,
-        help="plan and job: timing record that weighs the files of the shard lanes (default tests/ci_support/timings.json)",
+        help="plan and job: timing record that weighs the files of the shard lanes; summary: the record whose "
+        "missing files are reported (default tests/ci_support/timings.json)",
     )
     p_chk.set_defaults(func=_cmd_check)
 
diff --git a/tests/ci_support/test_selection_check.py b/tests/ci_support/test_selection_check.py
index 7a4521ce7..2a1a19449 100644
--- a/tests/ci_support/test_selection_check.py
+++ b/tests/ci_support/test_selection_check.py
@@ -1257,6 +1257,152 @@ def test_a_pending_keep_row_is_printed_as_pending(cli, capsys, tmp_path):
     assert "pending: 1 keep row(s) still wait for their approver" in out
 
 
+# ----- the report of test files that are not in the timing record (issue 1713) -----
+RECORDED = {"tests/a/test_a.py": {"seconds": 1.0, "items": 2}}
+
+
+@pytest.fixture
+def summary_run(cli, table, tmp_path, monkeypatch, capsys):
+    """Run ``check --phase summary`` on small lane records: ``times`` is {lane: {test id: seconds}}."""
+    monkeypatch.setattr(cli.lanes, "load_lanes", lambda path=None: table)
+    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
+    (tmp_path / "ledger.yaml").write_text(
+        json.dumps([KEEP_IMM, KEEP_INV]), encoding="utf-8"
+    )
+    (tmp_path / "timings.json").write_text(
+        json.dumps({"files": RECORDED}), encoding="utf-8"
+    )
+
+    def run(times, step_summary=None, **records):
+        root = _records(tmp_path, **records)
+        for lane, items in times.items():
+            folder = root / LANE_ARTIFACT.get(lane, f"ci-record-{lane}")
+            folder.mkdir(exist_ok=True)
+            body = {
+                "items": {
+                    nodeid: {"setup": 0.0, "call": seconds, "teardown": 0.0}
+                    for nodeid, seconds in items.items()
+                }
+            }
+            (folder / "timing-gw0.json").write_text(json.dumps(body), encoding="utf-8")
+        if step_summary is not None:
+            monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(step_summary))
+        code = cli.main(
+            [
+                *"check --phase summary --commit c0ffee --run-id 77 --attempt 1".split(),
+                *["--event", "push", "--needs-json", "{}", "--records", str(root)],
+                *["--ledger", str(tmp_path / "ledger.yaml")],
+                *["--timings", str(tmp_path / "timings.json")],
+            ]
+        )
+        return code, capsys.readouterr().out
+
+    return run
+
+
+def _warnings(out):
+    return [line for line in out.splitlines() if line.startswith("::")]
+
+
+def test_a_short_unrecorded_file_is_listed_without_a_warning(summary_run, tmp_path):
+    page = tmp_path / "page.md"
+    page.write_text("earlier step\n", encoding="utf-8")
+    code, out = summary_run({"big": {"tests/new/test_n.py::test_x": 2.5}}, page)
+    assert code == 0 and _warnings(out) == []
+    assert "without an entry in the timing record: 1" in out
+    assert "  2.5 s  tests/new/test_n.py" in out
+    text = page.read_text(encoding="utf-8")
+    assert text.startswith("earlier step\n")
+    assert "| 2.5 | tests/new/test_n.py |  |" in text
+
+
+def test_a_slow_unrecorded_file_warns_and_does_not_fail_the_check(
+    summary_run, tmp_path
+):
+    """Seconds of one file on two shards add up; a test that two lanes ran counts once."""
+    page = tmp_path / "page.md"
+    code, out = summary_run(
+        {
+            "big": {"tests/new/test_n.py::test_x": 40.0},
+            "shard-9": {"tests/new/test_n.py::test_y": 25.0},
+            "swarm-imm": {"tests/new/test_n.py::test_x": 39.0},
+            "swarm-inv": {"tests/new/test_m.py::test_z": 1.0},
+        },
+        page,
+    )
+    assert code == 0 and "check summary: ok" in out
+    (warning,) = _warnings(out)
+    assert warning.startswith("::warning file=tests/new/test_n.py,title=")
+    assert "tests/new/test_n.py took 65.0 s" in warning
+    assert "docs/developer-guide/test-suite-and-ci.md" in warning
+    assert out.index("65.0 s  tests/new/test_n.py") < out.index(
+        "1.0 s  tests/new/test_m.py"
+    )
+    assert "| 65.0 | tests/new/test_n.py | over 60 s |" in page.read_text("utf-8")
+
+
+def test_exactly_sixty_seconds_and_a_slow_recorded_file_do_not_warn(summary_run):
+    code, out = summary_run(
+        {
+            "big": {
+                "tests/new/test_n.py::test_x": 30.0,
+                "tests/new/test_n.py::test_y": 30.0,
+                "tests/a/test_a.py::test_a1": 500.0,
+            }
+        }
+    )
+    assert code == 0 and _warnings(out) == []
+    assert "60.0 s  tests/new/test_n.py" in out and "  500.0 s" not in out
+
+
+def test_when_every_file_is_recorded_nothing_goes_to_the_step_summary(
+    summary_run, tmp_path
+):
+    page = tmp_path / "page.md"
+    code, out = summary_run({"big": {"tests/a/test_a.py::test_a1": 5.0}}, page)
+    assert code == 0 and "every test file that ran is in the timing record" in out
+    assert not page.exists()
+
+
+def test_a_hostile_path_cannot_forge_a_workflow_command(summary_run):
+    code, out = summary_run({"big": {"tests/x\ny:error,%\r.py::test_x": 61.0}})
+    assert code == 0 and not any(line.startswith("y:") for line in out.splitlines())
+    (warning,) = _warnings(out)
+    assert "file=tests/x%0Ay%3Aerror%2C%25%0D.py," in warning
+    assert "61.0 s  tests/x%0Ay:error,%25%0D.py" in out
+
+
+def test_a_path_that_is_not_utf8_is_still_reported(summary_run, tmp_path):
+    page = tmp_path / "page.md"
+    code, out = summary_run({"big": {"tests/new/test_\udcff.py::test_x": 61.0}}, page)
+    assert code == 0 and "report skipped" not in out
+    assert out.encode("utf-8")  # a lone surrogate would raise here, as on a real stdout
+    assert len(_warnings(out)) == 1
+    assert "tests/new/test_\\udcff.py" in page.read_text(encoding="utf-8")
+
+
+def test_a_bad_timing_file_skips_the_report_and_keeps_the_check_green(summary_run):
+    code, out = summary_run({"big": {"t.py::a\n::error::no": -1.0}})
+    assert code == 0 and _warnings(out) == [] and "check summary: ok" in out
+    (note,) = [line for line in out.splitlines() if "report skipped" in line]
+    assert "timing-gw0.json" in note and "a%0A::error::no" in note
+
+
+def test_a_failing_check_still_fails_and_still_reports(summary_run):
+    code, out = summary_run(
+        {"big": {"tests/new/test_n.py::test_x": 61.0}}, **{"swarm-inv": None}
+    )
+    assert code == 1 and "FAIL:" in out
+    assert len(_warnings(out)) == 1
+
+
+def test_a_step_summary_that_cannot_be_written_only_skips_the_report(
+    summary_run, tmp_path
+):
+    code, out = summary_run({"big": {"tests/new/test_n.py::test_x": 2.0}}, tmp_path)
+    assert code == 0 and "timing report skipped: " in out
+
+
 def test_the_shipped_ledger_holds_one_keep_row_per_double_collected_swarm_id(cli):
     rows = cli.load_ledger()
     keep = [r for r in rows if r["action"] == "keep"]

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/scripts/ci_selection.py b/scripts/ci_selection.py
index 86055fca0..62f5908b4 100644
--- a/scripts/ci_selection.py
+++ b/scripts/ci_selection.py
@@ -1187,6 +1187,8 @@ def _need(args: argparse.Namespace, *names: str) -> None:
 
 def _escape(text: str, in_property: bool = False) -> str:
     """Escape text for a GitHub workflow command; test paths come from the pull request under test."""
+    # A file name that is not UTF-8 holds lone surrogates, which printing and writing would refuse.
+    text = text.encode("utf-8", "backslashreplace").decode("utf-8")
     text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
     if in_property:
         text = text.replace(":", "%3A").replace(",", "%2C")
diff --git a/tests/ci_support/test_selection_check.py b/tests/ci_support/test_selection_check.py
index ba411e7f9..2a1a19449 100644
--- a/tests/ci_support/test_selection_check.py
+++ b/tests/ci_support/test_selection_check.py
@@ -1372,6 +1372,15 @@ def test_a_hostile_path_cannot_forge_a_workflow_command(summary_run):
     assert "61.0 s  tests/x%0Ay:error,%25%0D.py" in out
 
 
+def test_a_path_that_is_not_utf8_is_still_reported(summary_run, tmp_path):
+    page = tmp_path / "page.md"
+    code, out = summary_run({"big": {"tests/new/test_\udcff.py::test_x": 61.0}}, page)
+    assert code == 0 and "report skipped" not in out
+    assert out.encode("utf-8")  # a lone surrogate would raise here, as on a real stdout
+    assert len(_warnings(out)) == 1
+    assert "tests/new/test_\\udcff.py" in page.read_text(encoding="utf-8")
+
+
 def test_a_bad_timing_file_skips_the_report_and_keeps_the_check_green(summary_run):
     code, out = summary_run({"big": {"t.py::a\n::error::no": -1.0}})
     assert code == 0 and _warnings(out) == [] and "check summary: ok" in out

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=scripts/ci_selection.py:1333 anchor="It never adds to the list of problems of a check and never changes an exit code." chk=n,y,n,y family=undecodable-test-path fix=make `_escape` turn undecodable characters into printable text first, `text = text.encode("utf-8", "backslashreplace").decode("utf-8")`, and add a test with a `\udcff` path covers="never changes an exit code" first=A1 origin=new: A test file whose name is not valid UTF-8 can make a passing summary check crash. The report lines are printed outside the report's `try`; with such a path `print(note)` raised `UnicodeEncodeError` under `en_US.UTF-8`, and writing the summary file would replace the whole report by the skipped note.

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
