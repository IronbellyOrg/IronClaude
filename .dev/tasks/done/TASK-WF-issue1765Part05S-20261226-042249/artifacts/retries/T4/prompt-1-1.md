05ebc2f14d0c6f3016df106b964ef2ed9fa11a4f
Review one task for spec compliance.

Task brief: 
## Task 4: Pass start, finish and elapsed time to every result-writing call

Depends on: Task 3

In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 item 3; Reference 2 section D5, design decision item 5; finding C-0466. `reduce_wave3` (`src/superclaude/cli/swarm/reduce.py` line 536) already accepts `started`, `finished` and `elapsed_ms` and is not changed.

- Import `_utc_now_iso` from `superclaude.cli.swarm.state` at module level (`state.py` line 127; it imports only `models`, so there is no import cycle) and add a module-level name `_monotonic = time.monotonic`. Only the code of this task uses the two names, so a test can replace them without touching the dispatch clock.
- One helper, `_attempt_times(started, started_clock)`, returns the three values: `started` unchanged, `finished` from `_utc_now_iso()` (never earlier than `started`: when the wall clock went back it is set to `started`), and `elapsed_ms` as a whole number of milliseconds from `_monotonic()`, never below 0.
- New run: the start values are recorded in `run_cmd` right after the folder is claimed (line 2046) and before the first checks run, so the two failed-start endings and the normal ending share them. The `reduce_wave3` call at line 2556 gets the three values. `_finish_failed_start` takes the start values and passes the three values to its `reduce_wave3` call (line 914); both of its call sites (lines 2098 and 2261) pass them.
- Resume: the start values are recorded as the first statement of `_run_resume_branch` (line 2820) and the `reduce_wave3` call at line 3326 gets the three values. They describe the resumed attempt only; the first attempt's times are not reused.
- The launching process of a background run records nothing: its child runs `run_cmd` again and records its own times.

Write the tests first, in `tests/swarm/test_contract_emission.py`, with `commands._utc_now_iso` and `commands._monotonic` replaced by fixed sequences (for example start `2026-01-01T00:00:00Z` at clock 100.0, finish `2026-01-01T00:00:03Z` at clock 102.5).

- A new run (stub transport): the result file holds exactly those start and finish values and `elapsed_ms` 2500.
- A resumed run: the first run is made with one pair of values and the resume with another; the result file after the resume holds the resume's values.
- A failed start, in both forms (the transport cannot be built; the model list is empty): the result file holds the patched values.
- With the real clock (nothing replaced), a new run's result file has non-empty `started` and `finished`, `finished` is not before `started`, and `elapsed_ms` is a whole number of 0 or more.
- All of these fail today (`started` and `finished` are empty strings).

Acceptance criteria:
- [T4.AC1] The new tests fail before the change (`./artifacts/t4-fail.md`) and pass after it (`./artifacts/t4-pass.md`).
- [T4.AC2] After the change these files pass: `tests/swarm/test_contract_emission.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_resume_crash_recovery.py`, `tests/swarm/test_bare_review_parity.py` and `tests/swarm/test_bare_review_golden_regen.py` (the frozen expected output is compared without being re-recorded; if a comparison there reads the three time fields, the test is named in `./artifacts/pr-notes.md` and the comparison is not loosened without that note).
- [T4.AC3] All three production calls of `reduce_wave3` in `commands.py` (lines 914, 2556, 3326) pass `started`, `finished` and `elapsed_ms`.
- [T4.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1768

Global constraints: 
## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing cases (review finding F6). Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

Start sha: 05ebc2f14d0c6f3016df106b964ef2ed9fa11a4f
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index a7f59eb96..bebde5348 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -64,6 +64,7 @@ from superclaude.cli.swarm.schema import (
     SchemaValidationFailure,
     validate,
 )
+from superclaude.cli.swarm.state import _utc_now_iso
 
 if TYPE_CHECKING:
     from superclaude.cli.swarm.logging_ import Logger
@@ -887,6 +888,24 @@ def _finish_run(
         )
 
 
+# Issue 1765, part 05 -- the steady clock behind ``elapsed_ms``. Only
+# ``_attempt_times`` and the two places that record a start read it and
+# ``_utc_now_iso``, so a test can replace both without touching dispatch.
+_monotonic = time.monotonic
+
+
+def _attempt_times(started: str, started_clock: float) -> tuple[str, str, int]:
+    """``(started, finished, elapsed_ms)`` of the attempt that ends now.
+
+    ``finished`` is never earlier than ``started`` (a wall clock that went
+    back gives ``started``) and ``elapsed_ms`` is whole milliseconds of the
+    steady clock, never below 0.
+    """
+    finished = max(started, _utc_now_iso())  # same fixed-width UTC text form
+    elapsed_ms = max(0, int((_monotonic() - started_clock) * 1000))
+    return started, finished, elapsed_ms
+
+
 def _exit_run(contract: Any, output_dir: Path) -> None:
     """Exit ``swarm run`` with the code of its status (issue 1765, part 05).
 
@@ -922,6 +941,8 @@ def _finish_failed_start(
     caller_metadata: Any,
     on_completion: Any,
     run_files: list[Path],
+    started: str,
+    started_clock: float,
     extra: Optional[Mapping[str, Any]] = None,
 ) -> Any:
     """End a run that was accepted but can call no model (issue 1765, part 04).
@@ -943,6 +964,7 @@ def _finish_failed_start(
         "execution-log.jsonl": "event_log_jsonl",
         "execution-log.md": "event_log_md",
     }
+    started, finished, elapsed_ms = _attempt_times(started, started_clock)
     contract = reduce_wave3(
         [
             WorkerResult(index=index, status="proxy_error", attempts=0)
@@ -963,6 +985,9 @@ def _finish_failed_start(
         ),
         recommended_next_command_template="",
         resume=False,
+        started=started,
+        finished=finished,
+        elapsed_ms=elapsed_ms,
     )
     if extra:
         import yaml
@@ -2077,6 +2102,9 @@ def run_cmd(
     # Acquire before preflight can create a manifest or failure contract. Click's
     # resource stack releases on every exit, after the TUI worker is joined.
     click.get_current_context().with_resource(_claim_active_output(run_output_dir))
+    # Issue 1765, part 05 -- the start of this attempt, shared by the normal
+    # ending and the two failed-start endings.
+    run_started, run_started_clock = _utc_now_iso(), _monotonic()
     # An older done.json that is a folder can never be retired below, and by
     # then the checks have replaced the older job record or result file: so
     # refuse here, before anything in the folder is written.
@@ -2152,6 +2180,8 @@ def run_cmd(
                 # Raised before the job record and the logs exist: only the
                 # state file is this run's, so no older job's file is named.
                 run_files=[ended_dir / SWARM_STATE_FILENAME],
+                started=run_started,
+                started_clock=run_started_clock,
                 extra={
                     "reason": ENV_MISSING_REASON,
                     "preflight_failures": [
@@ -2309,6 +2339,8 @@ def run_cmd(
                     Path(preflight_result.manifest_path),
                     state_output_dir / SWARM_STATE_FILENAME,
                 ],
+                started=run_started,
+                started_clock=run_started_clock,
                 # The printed line is gone with a background session: keep
                 # the cause (already free of job-chosen names) in the result.
                 extra={"reason": "transport-unavailable", "detail": str(shown)},
@@ -2590,6 +2622,7 @@ def run_cmd(
             else:
                 # An invalid suggestion must not change status or discard reports.
                 next_cmd_template = ""
+        started, finished, elapsed_ms = _attempt_times(run_started, run_started_clock)
         result_contract = reduce_wave3(
             normalized_workers,
             mode=inline_job.amalgamation_mode,
@@ -2605,6 +2638,9 @@ def run_cmd(
             recommended_next_command_template=next_cmd_template,
             recommended_next_command_substitutions=next_cmd_subs,
             resume=False,
+            started=started,
+            finished=finished,
+            elapsed_ms=elapsed_ms,
         )
 
     # F-P3-3 -- flip ``terminal`` AFTER the reduce wave (the stub flipped it
@@ -2912,6 +2948,9 @@ def _run_resume_branch(
             lens body is re-resolved. Surfaces an EXIT_USAGE error
             when the lens name is no longer registered.
     """
+    # Issue 1765, part 05 -- the start of the resumed attempt only; the first
+    # attempt's times are not reused.
+    resume_started, resume_started_clock = _utc_now_iso(), _monotonic()
     from superclaude.cli.swarm.dispatch import dispatch_wave1
     from superclaude.cli.swarm.models import (
         Manifest as _Manifest,
@@ -3361,6 +3400,7 @@ def _run_resume_branch(
     next_cmd_subs.setdefault(
         "compare_files", ",".join(["<existing-review>", *succeeded_final_paths])
     )
+    started, finished, elapsed_ms = _attempt_times(resume_started, resume_started_clock)
     result_contract = reduce_wave3(
         combined,
         mode=amalgamation_mode,
@@ -3376,6 +3416,9 @@ def _run_resume_branch(
         recommended_next_command_template=next_template,
         recommended_next_command_substitutions=next_cmd_subs,
         resume=True,
+        started=started,
+        finished=finished,
+        elapsed_ms=elapsed_ms,
     )
 
     # F-P3-3 -- resume reached its terminal wave; persist the terminal state
diff --git a/tests/swarm/test_contract_emission.py b/tests/swarm/test_contract_emission.py
index 6008d49bd..2cd1d6aba 100644
--- a/tests/swarm/test_contract_emission.py
+++ b/tests/swarm/test_contract_emission.py
@@ -677,3 +677,131 @@ def test_status_policy_default_does_not_affect_emit(tmp_path: Path) -> None:
     _ = StatusPolicy()  # noqa: F841
     _ = AmalgamationMode  # noqa: F841
     _ = ResultStatus  # noqa: F841
+
+
+# ---------------------------------------------------------------------------
+# Issue 1765, part 05 -- the result file of ``swarm run`` holds real times.
+# ---------------------------------------------------------------------------
+
+_T0, _T1 = "2026-01-01T00:00:00Z", "2026-01-01T00:00:03Z"
+_T2, _T3 = "2026-02-02T10:00:00Z", "2026-02-02T10:00:07Z"
+
+
+def _fixed_clock(monkeypatch, started: str, finished: str, begin: float, end: float):
+    """Replace the two clock names of ``commands``: the first reading is the
+    start, every later reading is the finish."""
+    import superclaude.cli.swarm.commands as commands
+
+    stamps, clocks = [started, finished], [begin, end]
+    # raising=False: before part 05 the two names do not exist yet.
+    monkeypatch.setattr(
+        commands,
+        "_utc_now_iso",
+        lambda: stamps.pop(0) if len(stamps) > 1 else stamps[0],
+        raising=False,
+    )
+    monkeypatch.setattr(
+        commands,
+        "_monotonic",
+        lambda: clocks.pop(0) if len(clocks) > 1 else clocks[0],
+        raising=False,
+    )
+
+
+def _times(out: Path) -> tuple:
+    saved = yaml.safe_load((out / "return-contract.yaml").read_text())
+    return saved["started"], saved["finished"], saved["elapsed_ms"]
+
+
+def test_new_run_result_holds_the_start_finish_and_elapsed_time(
+    tmp_path: Path, monkeypatch
+) -> None:
+    from .test_done_sentinel import _start, _start_job
+
+    spec, out = _start_job(tmp_path, monkeypatch)
+    _fixed_clock(monkeypatch, _T0, _T1, 100.0, 102.5)
+    result = _start(tmp_path, spec)
+    assert result.exit_code == 0, result.output
+    assert _times(out) == (_T0, _T1, 2500)
+
+
+def test_resumed_run_result_holds_the_times_of_the_resume(
+    tmp_path: Path, monkeypatch
+) -> None:
+    import json
+
+    from click.testing import CliRunner
+
+    from superclaude.cli.swarm import swarm_group
+
+    from .test_done_sentinel import _start, _start_job
+
+    spec, out = _start_job(tmp_path, monkeypatch)
+    _fixed_clock(monkeypatch, _T0, _T1, 100.0, 102.5)
+    assert _start(tmp_path, spec).exit_code == 0
+    meta = sorted(out.glob("*.meta.json"))[0]
+    data = json.loads(meta.read_text())
+    data["status"] = "timeout"
+    meta.write_text(json.dumps(data))
+
+    _fixed_clock(monkeypatch, _T2, _T3, 500.0, 507.0)
+    result = CliRunner().invoke(
+        swarm_group, ["run", "--resume", "failed-start", "--output", str(out)]
+    )
+    assert result.exit_code == 0, result.output
+    assert "redispatched=1" in result.output
+    assert _times(out) == (_T2, _T3, 7000)
+
+
+@pytest.mark.parametrize("form", ["transport", "empty-model-list"])
+def test_failed_start_result_holds_the_times(
+    tmp_path: Path, monkeypatch, form: str
+) -> None:
+    import superclaude.cli.swarm.commands as commands
+    from superclaude.cli.swarm.transports.openai_compat import TransportEnvError
+
+    from .test_done_sentinel import _no_dispatch, _start, _start_job
+
+    spec, out = _start_job(tmp_path, monkeypatch)
+    if form == "transport":
+
+        def fail(*args, **kwargs):
+            raise TransportEnvError(("T2ProxyUrl",))
+
+        monkeypatch.setattr(commands, "_resolve_run_transport_factory", fail)
+    else:
+        spec["workers"]["models"] = []
+    called = _no_dispatch(monkeypatch)
+    _fixed_clock(monkeypatch, _T0, _T1, 100.0, 102.5)
+    result = _start(tmp_path, spec)
+    assert result.exit_code == 1, result.output
+    assert called == []
+    assert _times(out) == (_T0, _T1, 2500)
+
+
+def test_new_run_with_the_real_clock_records_ordered_times(
+    tmp_path: Path, monkeypatch
+) -> None:
+    from .test_done_sentinel import _start, _start_job
+
+    spec, out = _start_job(tmp_path, monkeypatch)
+    result = _start(tmp_path, spec)
+    assert result.exit_code == 0, result.output
+    started, finished, elapsed_ms = _times(out)
+    assert started and finished
+    assert finished >= started  # same fixed-width UTC form, so text order is time order
+    assert type(elapsed_ms) is int and elapsed_ms >= 0
+
+
+def test_attempt_times_never_go_backwards(monkeypatch) -> None:
+    import superclaude.cli.swarm.commands as commands
+
+    # The wall clock and the steady clock both read earlier than the start.
+    _fixed_clock(
+        monkeypatch, "2025-12-31T23:59:59Z", "2025-12-31T23:59:59Z", 90.0, 90.0
+    )
+    assert commands._attempt_times(_T0, 100.0) == (_T0, _T0, 0)
+    _fixed_clock(monkeypatch, _T1, _T1, 100.0004, 100.0004)
+    assert commands._attempt_times(_T0, 100.0) == (_T0, _T1, 0)
+    _fixed_clock(monkeypatch, _T1, _T1, 102.5, 102.5)
+    assert commands._attempt_times(_T0, 100.0) == (_T0, _T1, 2500)

Codegraph context
index_state: fresh
checked_at: 2026-12-26T04:32:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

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
