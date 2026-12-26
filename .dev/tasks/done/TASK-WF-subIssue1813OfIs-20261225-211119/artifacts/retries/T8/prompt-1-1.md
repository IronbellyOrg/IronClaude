b5e6a37335fb459b9943c0bcaa4a50ab289d4910
Review one task for spec compliance.

Task brief: 
## Task 8: An accepted new run removes an older completion file

Depends on: Task 7

In `run_cmd`, directly after the first checks have accepted the job (after the `except PreflightError` block, line 1954) and before the first state write (line 1992) and the transport build (line 2023): remove an existing `done.json` in the output folder, the way resume does (lines 2986 to 2995: a missing file is fine, any other `OSError` is a refusal with exit 1 before any state is written; the new job record is already written by then, and the notes say so). The failed-start path of Task 6 runs after this point, so its new `done.json` replaces the old one, and with the completion file switched off no older `done.json` stays beside a failed result. The empty-model-list ending removes the older file itself (Task 7). A run refused by the first checks, by the folder check or by the active-run claim leaves the older file as it was. Source: section D4, design decision item 8; sub-issue item 7.

Write the tests first (implementer's choice of file; `tests/swarm/test_done_sentinel.py` fits): in a folder that holds an older `done.json` with a marker text, an accepted stub run has no older `done.json` at the moment `dispatch_wave1` is called (the replaced dispatch function reads the folder) and ends with a new one (fails today: the older file is still there during dispatch); a failed start with the completion file switched off leaves no `done.json` at all (fails today); a run refused by the first checks (a target that is too small) leaves the older file byte for byte unchanged (passes today; its own test, named as passing in the fail log).

Existing pin that changes (rule R4), finding M2: `tests/swarm/test_resume_crash_recovery.py`, the test at lines 1290 to 1320. Its replaced dispatch records at line 1298 whether `done.json` exists during dispatch, and for the mode `fresh` line 1319 requires that the older file is still there. After this task no mode has an older `done.json` during dispatch: the assertion for `fresh` becomes the same as for the resume modes. Named in `./artifacts/pr-notes.md`.

Acceptance criteria:
- [T8.AC1] `./artifacts/t8-fail.log` and `./artifacts/t8-pass.log` hold the new tests before and after the change.
- [T8.AC2] `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` pass.
- [T8.AC3] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

Global constraints: 
## Constraints

- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- This plan replaces a first plan that failed its review. Reference 3 of the source lists that review's findings; each one is built into the task it belongs to and is named there by its id (B1 to B4, M1 to M10, N1, N2).
- Order: deliverables 01, 02 and 03 are merged, so nothing waits. This work may run beside deliverable 06 only.
- Line numbers in this plan were read at commit `34bcf5b39`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only.
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, a patched `dispatch_wave1`, or the real transport builder with the proxy variables unset or set to dummy values and the send step replaced (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. A case that passes today is its own test. The failing output and the passing output are saved under `./artifacts/`.
- "Pass" for a test file or a test command means no failure and only the skips the test files themselves declare (`tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` skip some cases on every machine).
- Moves first (rule R8): Task 1 and the first half of Task 3 are pure moves. After each, one run of `uv run pytest tests/swarm` is saved before behaviour changes.
- Apart from those runs, only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the transport call path changes) and `make lint` are the executor's gate before the single commit (rule R3).
- Lesson 1 of the last pull request: the code that builds the model pool has a first-run form (`run_cmd`) and a resume form (`_run_resume_branch`). Task 6 tests both with the real builder `_resolve_run_transport_factory`, not only with a replaced one.
- Lesson 2 of the last pull request: a generated record of more than 1000 lines is not committed. Task 10 lists each such file with its sha256 in `./artifacts/raw-records.md` and the list is checked before the commit.
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6), one rule: under `docs/swarm` only the passages the sub-issue lists are corrected, each at its current line number and only when the code change makes it wrong (Task 9). A passage outside that list is never edited, also when the change makes it wrong; Task 10 names each such passage in `./artifacts/pr-notes.md` as a follow-up for the coordinator.
- Left alone on purpose and said so in `./artifacts/pr-notes.md`: after a crash or Ctrl-C the state stays `dispatching` (resume works from it); a resume refused before it starts keeps the earlier files; a failure while writing the result file still produces no completion file.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: b5e6a37335fb459b9943c0bcaa4a50ab289d4910
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 1f29d14d1..7c3d18b80 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -2128,6 +2128,21 @@ def run_cmd(
         )
         raise click.exceptions.Exit(EXIT_INVALID)
 
+    # Issue 1765, part 04 -- the job is accepted: an older done.json in the
+    # folder is retired before any state is written, as resume does. The new
+    # job record is already written by then. A refused run never gets here.
+    if preflight_result.manifest_path:
+        older_done = (
+            Path(preflight_result.manifest_path).parent / DONE_SENTINEL_FILENAME
+        )
+        try:
+            older_done.unlink()
+        except FileNotFoundError:
+            pass
+        except OSError as exc:
+            click.echo(f"swarm run: cannot remove {older_done}: {exc}", err=True)
+            raise click.exceptions.Exit(EXIT_INVALID)
+
     # Wave 1 -- dispatch. The transport selector is the resolved
     # JobSpec ``transport.kind``; T03.05 / T03.07 land the concrete
     # implementations. The T03.01 wiring path passes ``transport=None``
diff --git a/tests/swarm/test_done_sentinel.py b/tests/swarm/test_done_sentinel.py
index 3e5127f2f..5cf807988 100644
--- a/tests/swarm/test_done_sentinel.py
+++ b/tests/swarm/test_done_sentinel.py
@@ -399,3 +399,73 @@ def test_failed_start_for_too_few_models_writes_no_key_and_no_address(
         text = (out / name).read_text()
         assert "marker-address" not in text, name
         assert "marker-key-value" not in text, name
+
+
+# Issue 1765, part 04 -- an accepted new run removes an older completion file.
+
+
+def _older_done(out: Path) -> Path:
+    out.mkdir()
+    older = out / DONE_SENTINEL_FILENAME
+    older.write_text("older-job-marker")
+    return older
+
+
+def test_accepted_run_removes_an_older_completion_file_before_dispatch(
+    tmp_path: Path, monkeypatch
+) -> None:
+    import superclaude.cli.swarm.dispatch as dispatch
+
+    spec, out = _start_job(tmp_path, monkeypatch)
+    older = _older_done(out)
+    real = dispatch.dispatch_wave1
+    seen: list = []
+
+    def observe(*args, **kwargs):
+        seen.append(older.exists())
+        return real(*args, **kwargs)
+
+    monkeypatch.setattr(dispatch, "dispatch_wave1", observe)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 0, result.output
+    assert seen == [False]
+    assert "older-job-marker" not in older.read_text()
+    assert json.loads(older.read_text())["contract_path"]
+
+
+def test_failed_start_without_completion_file_removes_an_older_one(
+    tmp_path: Path, monkeypatch
+) -> None:
+    import superclaude.cli.swarm.commands as commands
+    from superclaude.cli.swarm.transports.openai_compat import TransportEnvError
+
+    spec, out = _start_job(tmp_path, monkeypatch, done=False)
+    older = _older_done(out)
+
+    def fail(*args, **kwargs):
+        raise TransportEnvError(("T2ProxyUrl",))
+
+    monkeypatch.setattr(commands, "_resolve_run_transport_factory", fail)
+    called = _no_dispatch(monkeypatch)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert called == []
+    assert _result_file(out)["status"] == "failed"
+    assert not older.exists()
+
+
+def test_refused_run_keeps_an_older_completion_file(
+    tmp_path: Path, monkeypatch
+) -> None:
+    spec, out = _start_job(tmp_path, monkeypatch)
+    older = _older_done(out)
+    Path(spec["target"]["path"]).write_text("x")  # too small: refused
+    called = _no_dispatch(monkeypatch)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert called == []
+    assert older.read_bytes() == b"older-job-marker"
+    assert not (out / ".swarm-state.json").exists()
diff --git a/tests/swarm/test_resume_crash_recovery.py b/tests/swarm/test_resume_crash_recovery.py
index 7b58ec1b9..422fcadc3 100644
--- a/tests/swarm/test_resume_crash_recovery.py
+++ b/tests/swarm/test_resume_crash_recovery.py
@@ -1316,7 +1316,8 @@ def test_resume_overlap_preservation_at_each_boundary(
         ]
     result = CliRunner().invoke(run_cmd, args)
     assert result.exit_code == EXIT_OK, result.output
-    assert observed == [mode == "fresh"]
+    # No mode has an older done.json during the call: a new run removes it too.
+    assert observed == [False]
     assert not commands._ACTIVE_OUTPUTS
 
 

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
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
