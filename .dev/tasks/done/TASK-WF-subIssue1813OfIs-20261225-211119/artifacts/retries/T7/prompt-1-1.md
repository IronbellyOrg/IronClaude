59a4cf526865a787494e8b273705dd977ad5c61d
Review one task for spec compliance.

Task brief: 
## Task 7: The empty model list ends the same way

Depends on: Task 6

Today an empty model list is refused by the first checks (`check_empty_pool`, rule `inv007.env_missing`), and `emit_env_missing_contract` (`src/superclaude/cli/swarm/preflight.py` line 1006) writes a result file by hand with `workers_failed: 0`, no final state and no completion file. Change: in `run_cmd`, the `except PreflightError` block (lines 1949 to 1954) ends the run through the helper of Task 6 when all of these hold: the empty-pool rule is the only failed rule in the error (finding M8), and the output folder could be created (`err.env_missing_contract_path` is set). The run then has one `proxy_error` record with 0 attempts per requested worker (`workers.count` of the job), a result with status `failed` whose counts say so, the `terminal` state, and `done.json` when the job allows it. The exit code stays 1 and the rule block on stderr stays. Source: section D4, design decision item 7; sub-issue item 6, last sentence.

When the error holds the empty-pool rule together with any other rule (for example a bad recipe), the run stays a plain refusal as today: the hand-written file, no state file, no `done.json` (finding M8; `preflight.py` line 1952 writes that file whenever the empty-pool rule is among the failures, and this is not changed).

The result file keeps the two keys other code and documents read today, `reason: env-missing` and `preflight_failures` (read by `tests/swarm/test_inv007_empty_pool.py`, `tests/swarm/test_inv_suite.py`, `tests/swarm/test_e2e_user_guide.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_preflight.py`, `tests/swarm/test_imm6_atomic_write.py`, `tests/swarm/test_output_confinement.py` and `src/superclaude/skills/sc-bare-review/SKILL.md`). How the values reach `run_cmd`: the `except` block has no first-check result, so `PreflightError` (`preflight.py` line 228) gains one optional attribute that holds the checked job (`JobSpec`), set by `run_preflight` only where it sets `env_missing_contract_path`. `run_cmd` builds the helper's plain values from that job the way the hand-written file does today (`preflight.py` lines 1100 to 1125: job id, caller, lens, lens source, target with an empty checksum) and passes `reason` and `preflight_failures` as the extra keys; the helper writes them before `_finish_run`, so the completion file never points to a file without them.

Two more rules for this ending, from the review:

- Finding M5: the first checks raise this refusal (`preflight.py` lines 1945 to 1958) before the job record is written (lines 2012 to 2014), and no log file is written. The file list given to the helper therefore names the state file only, which `_finish_run` writes directly after; it names no job record and no log file, so an older job's files in a reused folder are not named.
- Finding M4: this ending is an accepted ending in the sense of Task 8. Before it writes the result file, the `except` block removes an older `done.json` in the folder (a missing file is fine); on any other `OSError` it prints one message that names the file and the error and exits 1 without writing a state or completion file (Review 2 finding F5).

`emit_env_missing_contract` itself is not changed apart from Task 2's blank test, so a call of `run_preflight` outside `run_cmd` (the background parent's check with an empty folder, direct test calls) behaves as today; in `run_cmd` the helper's file replaces the hand-written one.

Write the tests first, in `tests/swarm/test_inv007_empty_pool.py` (implementer's choice in the source), each through `run_cmd` with an empty model list and an output folder.

- The result file says `failed`, counts one failed worker per requested worker, numbers the records from 0, holds `reason: env-missing` and `preflight_failures`; the state file says `terminal`; `done.json` exists and points to the result file; `dispatch_wave1` was not called. Fails today.
- Finding M4, in a folder that holds an older `done.json` with a marker text: with the completion file switched off no `done.json` remains; with it switched on the new `done.json` says `failed` and does not hold the marker. Both fail today (the older file stays).
- Finding M5, in a folder that holds an older job's `manifest.json` and `execution-log.jsonl` with a marker text: the new result file names neither. Its `artifacts.state_path` names this run's state file (Review 2 finding F1). That assertion fails first, because the path is empty today; the two older files are not named today either, and the fail log says so.
- Finding M8, an empty model list together with an unregistered recipe, in two cases (Review 2 finding F2). Both: exit 1, both rule names in the error, the hand-written result file as today, no state file. In an unused folder there is no `done.json`; in a folder that holds an older `done.json` with a marker text, that file is unchanged byte for byte. The state-file and `done.json` checks pass today; the test as a whole depends on Task 4 and is named so in the fail log.

The assertion `workers_failed == 0` at line 244 of this file tests the unchanged `emit_env_missing_contract` and is not edited; only an assertion on the file written by `run_cmd` would be an old pin, named in `./artifacts/pr-notes.md` (rule R4, Review 2 finding F9).

Acceptance criteria:
- [T7.AC1] `./artifacts/t7-fail.log` and `./artifacts/t7-pass.log` hold the new tests before and after the change.
- [T7.AC2] The seven test files named above pass; each changed assertion is listed in `./artifacts/pr-notes.md`.
- [T7.AC3] Any other first-check refusal (for example a target that is too small) still leaves no state file and no `done.json`: the `preflight` case of `test_completion_not_fabricated_without_terminal_reduction` passes unchanged.
- [T7.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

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

Start sha: 59a4cf526865a787494e8b273705dd977ad5c61d
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 0f42da40a..1f29d14d1 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -2055,6 +2055,70 @@ def run_cmd(
             list(err.failures),
             env_missing_contract_path=err.env_missing_contract_path,
         )
+        from superclaude.cli.swarm.preflight import ENV_MISSING_REASON, RULE_EMPTY_POOL
+
+        empty_job = err.env_missing_job
+        if (
+            empty_job is not None
+            and err.env_missing_contract_path
+            and all(f.rule == RULE_EMPTY_POOL for f in err.failures)
+        ):
+            # Issue 1765, part 04 -- an empty model list alone is an accepted
+            # ending: a failed result that counts every requested worker, the
+            # final state and the completion file replace the hand-written
+            # file. With any other failed rule the plain refusal above stays.
+            from superclaude.cli.swarm.models import CallerMetadata, ContractTarget
+
+            ended_dir = Path(err.env_missing_contract_path).parent
+            try:
+                (ended_dir / DONE_SENTINEL_FILENAME).unlink()
+            except FileNotFoundError:
+                pass
+            except OSError as exc:
+                click.echo(
+                    f"swarm run: cannot remove {ended_dir / DONE_SENTINEL_FILENAME}: "
+                    f"{exc}",
+                    err=True,
+                )
+                raise click.exceptions.Exit(EXIT_INVALID)
+            lens_name = empty_job.lens or ""
+            _finish_failed_start(
+                workers_requested=int(empty_job.workers.count or 0),
+                mode=empty_job.amalgamation_mode,
+                status_policy=empty_job.status_policy,
+                output_dir=ended_dir,
+                job_id=empty_job.job_id,
+                lens=lens_name,
+                lens_source=(
+                    ("custom" if lens_name == "custom" else "registry")
+                    if lens_name
+                    else ""
+                ),
+                caller=empty_job.caller,
+                target=ContractTarget(
+                    path=empty_job.target.path,
+                    checksum="",
+                    truncated=False,
+                    truncation_line_cap=empty_job.target.truncation.line_cap,
+                ),
+                caller_metadata=CallerMetadata(),
+                on_completion=empty_job.runtime.on_completion,
+                # Raised before the job record and the logs exist: only the
+                # state file is this run's, so no older job's file is named.
+                run_files=[ended_dir / SWARM_STATE_FILENAME],
+                extra={
+                    "reason": ENV_MISSING_REASON,
+                    "preflight_failures": [
+                        {
+                            "rule": f.rule,
+                            "path": f.path,
+                            "message": f.message,
+                            "reason": f.reason,
+                        }
+                        for f in err.failures
+                    ],
+                },
+            )
         raise click.exceptions.Exit(EXIT_INVALID)
     except OSError as err:
         # output.dir of a job file can name an existing file (--output cannot).
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 8f4f11c70..8151feb7f 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -255,11 +255,15 @@ class PreflightError(Exception):
         failures: list[PreflightFailure],
         *,
         env_missing_contract_path: Optional[str] = None,
+        env_missing_job: Optional[JobSpec] = None,
     ) -> None:
         if not failures:
             raise ValueError("PreflightError requires at least one failure")
         self.failures: list[PreflightFailure] = list(failures)
         self.env_missing_contract_path: Optional[str] = env_missing_contract_path
+        # The checked job, set together with the path above: ``swarm run``
+        # ends an empty-model-list run from it (issue 1765, part 04).
+        self.env_missing_job: Optional[JobSpec] = env_missing_job
         rules = ", ".join(f.rule for f in failures)
         super().__init__(f"Preflight failed {len(failures)} rule(s): {rules}")
 
@@ -2200,7 +2204,9 @@ def run_preflight(
                 job, failures=failures
             )
         raise PreflightError(
-            failures, env_missing_contract_path=env_missing_contract_path
+            failures,
+            env_missing_contract_path=env_missing_contract_path,
+            env_missing_job=job if env_missing_contract_path else None,
         )
 
     # ----- Phase 4: Manifest emit + SwarmState init ----------------------
diff --git a/tests/swarm/test_inv007_empty_pool.py b/tests/swarm/test_inv007_empty_pool.py
index 8c40cbce6..5ed1f0cca 100644
--- a/tests/swarm/test_inv007_empty_pool.py
+++ b/tests/swarm/test_inv007_empty_pool.py
@@ -456,3 +456,154 @@ def test_preflight_error_accepts_explicit_contract_path(
     contract_path = str(tmp_path / "return-contract.yaml")
     err = PreflightError([failure], env_missing_contract_path=contract_path)
     assert err.env_missing_contract_path == contract_path
+
+
+# ---------------------------------------------------------------------------
+# ``swarm run`` -- an empty model list alone ends the run (issue 1765, part
+# 04): a failed result, the final state and the completion file. Together
+# with any other failed rule it stays a plain refusal.
+# ---------------------------------------------------------------------------
+
+_MARKER = "older-job-marker"
+
+
+def _empty_list_job(tmp_path: Path, monkeypatch, *, done: bool = True):
+    """A practice job with no model, its output folder and the dispatch log."""
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+
+    home = tmp_path / "home"
+    home.mkdir()
+    monkeypatch.setenv("HOME", str(home))
+    spec = _build_spec_from_lens("bare-review")
+    spec["job_id"] = "empty-list"
+    target = tmp_path / "target.txt"
+    target.write_text("Review this practice target for an empty model list.\n" * 10)
+    spec["target"]["path"] = str(target)
+    out = tmp_path / "out"
+    spec["output"]["dir"] = str(out)
+    spec["transport"]["kind"] = "stub"
+    spec["workers"]["models"] = []
+    spec["runtime"]["on_completion"]["write_done_sentinel"] = done
+    called: list = []
+
+    def forbidden(*args, **kwargs):
+        called.append(True)
+        return []
+
+    monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", forbidden)
+    return spec, out, called
+
+
+def _swarm_run(tmp_path: Path, spec: dict[str, Any]):
+    import json
+
+    from click.testing import CliRunner
+
+    from superclaude.cli.swarm import swarm_group
+
+    path = tmp_path / "job.json"
+    path.write_text(json.dumps(spec))
+    result = CliRunner().invoke(swarm_group, ["run", str(path)])
+    if result.exception and not isinstance(result.exception, SystemExit):
+        raise result.exception
+    return result
+
+
+def _run_result(out: Path) -> dict[str, Any]:
+    return yaml.safe_load((out / ENV_MISSING_CONTRACT_FILENAME).read_text())
+
+
+def test_run_with_an_empty_model_list_ends_with_a_failed_result(
+    tmp_path: Path, monkeypatch
+) -> None:
+    import json
+
+    spec, out, called = _empty_list_job(tmp_path, monkeypatch)
+    count = spec["workers"]["count"]
+    result = _swarm_run(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert RULE_EMPTY_POOL in result.output
+    assert called == []
+    payload = _run_result(out)
+    assert payload["status"] == "failed"
+    assert payload["workers_requested"] == count
+    assert payload["workers_failed"] == count
+    assert payload["workers_succeeded"] == 0
+    records = payload["output_files"]
+    assert [record["index"] for record in records] == list(range(count))
+    assert {record["status"] for record in records} == {"proxy_error"}
+    assert {record["attempts"] for record in records} == {0}
+    assert payload["reason"] == ENV_MISSING_REASON
+    assert [f["rule"] for f in payload["preflight_failures"]] == [RULE_EMPTY_POOL]
+    assert json.loads((out / ".swarm-state.json").read_text())["state"] == "terminal"
+    marker = json.loads((out / "done.json").read_text())
+    assert marker["terminal_status"] == "failed"
+    assert (
+        Path(marker["contract_path"]) == (out / ENV_MISSING_CONTRACT_FILENAME).resolve()
+    )
+
+
+@pytest.mark.parametrize("done", [True, False])
+def test_run_with_an_empty_model_list_retires_an_older_completion_file(
+    tmp_path: Path, monkeypatch, done: bool
+) -> None:
+    spec, out, called = _empty_list_job(tmp_path, monkeypatch, done=done)
+    out.mkdir()
+    (out / "done.json").write_text(_MARKER)
+    result = _swarm_run(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert called == []
+    assert (out / "done.json").exists() is done
+    if done:
+        text = (out / "done.json").read_text()
+        assert _MARKER not in text
+        assert '"failed"' in text
+
+
+def test_run_with_an_empty_model_list_names_no_file_of_an_older_job(
+    tmp_path: Path, monkeypatch
+) -> None:
+    spec, out, called = _empty_list_job(tmp_path, monkeypatch)
+    out.mkdir()
+    for name in ("manifest.json", "execution-log.jsonl"):
+        (out / name).write_text(_MARKER)
+    result = _swarm_run(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert called == []
+    text = (out / ENV_MISSING_CONTRACT_FILENAME).read_text()
+    assert "manifest.json" not in text
+    assert "execution-log" not in text
+    assert _run_result(out)["artifacts"]["state_path"] == str(
+        (out / ".swarm-state.json").resolve()
+    )
+
+
+@pytest.mark.parametrize("older", [False, True])
+def test_run_with_an_empty_model_list_and_a_bad_recipe_stays_a_refusal(
+    tmp_path: Path, monkeypatch, older: bool
+) -> None:
+    from superclaude.cli.swarm.preflight import RULE_RECIPE
+
+    spec, out, called = _empty_list_job(tmp_path, monkeypatch)
+    spec["normalization"]["recipe"] = "no-such-recipe"
+    if older:
+        out.mkdir()
+        (out / "done.json").write_text(_MARKER)
+    result = _swarm_run(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert RULE_EMPTY_POOL in result.output
+    assert RULE_RECIPE in result.output
+    assert called == []
+    payload = _run_result(out)
+    # The file written by hand, as before: no worker is counted as failed.
+    assert payload["status"] == "failed"
+    assert payload["workers_failed"] == 0
+    assert payload["output_files"] == []
+    assert not (out / ".swarm-state.json").exists()
+    assert (out / "done.json").exists() is older
+    if older:
+        assert (out / "done.json").read_bytes() == _MARKER.encode()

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
