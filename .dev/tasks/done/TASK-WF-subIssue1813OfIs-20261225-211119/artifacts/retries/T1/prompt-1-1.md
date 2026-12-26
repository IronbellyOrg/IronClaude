a2f35e4774e6e54083bde4e687c2198d355399c0
Review one task for spec compliance.

Task brief: 
## Task 1: Add `_finish_run` and use it for new and resumed runs (pure move)

In `src/superclaude/cli/swarm/commands.py` add `_finish_run(contract, output_dir, job_id, on_completion)`: it writes the `terminal` state with `_write_swarm_state` and then, when `on_completion.write_done_sentinel` is true, calls `emit_done_sentinel(contract.status, (output_dir / RESULT_CONTRACT_FILENAME).resolve())` (`src/superclaude/cli/swarm/reduce.py` line 383). Use it at the two endings that hold this code today: the new run (`run_cmd`, lines 2343 to 2365) and the resume (`_run_resume_branch`, lines 3157 to 3168). Source: section D4, design decision item 5; sub-issue item 5.

The new run has two cases the move must keep exactly: with no output folder nothing is written, and with a folder but no result (`result_contract is None`) the `terminal` state is written and no completion file. Task 2 and Task 4 later make both cases unreachable for an accepted run; this task only moves code. No test is added.

Acceptance criteria:
- [T1.AC1] `./artifacts/t1-move-swarm.log` holds one run of `uv run pytest tests/swarm` made after the move and before Task 2 starts, with no failure (rule R8).
- [T1.AC2] `emit_done_sentinel(` is called at one place in `commands.py` (inside `_finish_run`); `_emit_killed_done_sentinel` (line 4095) is not touched.
- [T1.AC3] `tests/swarm/test_done_sentinel.py` and `tests/swarm/test_commands_run.py` pass unchanged.
- [T1.AC4] Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675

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

Start sha: a2f35e4774e6e54083bde4e687c2198d355399c0
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index fc069f376..84d5ca4a2 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -854,6 +854,29 @@ def _write_swarm_state(
     )
 
 
+def _finish_run(
+    contract: Any,
+    output_dir: Path,
+    job_id: str,
+    on_completion: Any,
+) -> None:
+    """The one ending of a run: write the ``terminal`` state, then ``done.json``.
+
+    The completion file is written only after the state is durable, only when
+    the job's ``on_completion.write_done_sentinel`` is true, and only when
+    there is a result (``contract`` is not ``None``): a run without a result
+    must not manufacture completion.
+    """
+    _write_swarm_state(output_dir, "terminal", job_id)
+    if contract is not None and on_completion.write_done_sentinel:
+        from superclaude.cli.swarm.reduce import emit_done_sentinel
+
+        emit_done_sentinel(
+            contract.status,
+            (output_dir / RESULT_CONTRACT_FILENAME).resolve(),
+        )
+
+
 def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
     """Expand a ``--lens NAME`` shortcut into a full JobSpec dict (FR-020).
 
@@ -2343,25 +2366,15 @@ def run_cmd(
     # F-P3-3 -- flip ``terminal`` AFTER the reduce wave (the stub flipped it
     # immediately after dispatch). ``swarm status`` / ``swarm kill`` see
     # completion only once the contract + normalized bodies are on disk.
+    # ``done.json`` is published only after both the result and the terminal
+    # state are durable; the no-reduction path has no contract and must not
+    # manufacture completion (``_finish_run`` keeps both rules).
     if state_output_dir is not None:
-        _write_swarm_state(
+        _finish_run(
+            result_contract,
             state_output_dir,
-            "terminal",
             preflight_result.manifest.job_id,
-        )
-
-    # Publish only after both the result and terminal state are durable. The
-    # no-reduction path has no contract and must not manufacture completion.
-    if (
-        result_contract is not None
-        and state_output_dir is not None
-        and inline_job.runtime.on_completion.write_done_sentinel
-    ):
-        from superclaude.cli.swarm.reduce import emit_done_sentinel
-
-        emit_done_sentinel(
-            result_contract.status,
-            (state_output_dir / RESULT_CONTRACT_FILENAME).resolve(),
+            inline_job.runtime.on_completion,
         )
 
     # Single grep-friendly success line -- preserved verbatim so the documented
@@ -3157,15 +3170,12 @@ def _run_resume_branch(
     # F-P3-3 -- resume reached its terminal wave; persist the terminal state
     # so ``swarm status`` on the resumed job reports completion (confined to
     # the ``--output`` root via the same atomic writer the inline path uses).
-    _write_swarm_state(output_path, "terminal", manifest_obj.job_id)
-
-    if rehydrated_spec.runtime.on_completion.write_done_sentinel:
-        from superclaude.cli.swarm.reduce import emit_done_sentinel
-
-        emit_done_sentinel(
-            result_contract.status,
-            (output_path / RESULT_CONTRACT_FILENAME).resolve(),
-        )
+    _finish_run(
+        result_contract,
+        output_path,
+        manifest_obj.job_id,
+        rehydrated_spec.runtime.on_completion,
+    )
 
     click.echo(
         f"swarm run --resume: job_id={manifest_obj.job_id} "

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t1-move-swarm.log (57 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t1-move-swarm.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm
.....................................................s.................. [  2%]
........................................................................ [  4%]
..................................................s..................... [  6%]
........................................................................ [  8%]
........................................................................ [ 10%]
..................................................................ssssss [ 12%]
ssssssss................................................................ [ 14%]
........................................................................ [ 16%]
........................................................................ [ 18%]
........................................................................ [ 20%]
........................................................................ [ 22%]
........................................................................ [ 25%]
........................................................................ [ 27%]
........................................................................ [ 29%]
........................................................................ [ 31%]
........................................................................ [ 33%]
........................................................................ [ 35%]
........................................................................ [ 37%]
........................................................................ [ 39%]
..........................................................s............. [ 41%]
........................................................................ [ 43%]
........................................................................ [ 45%]
........................................................................ [ 47%]
........................................................................ [ 50%]
........................................................................ [ 52%]
........................................................................ [ 54%]
........................................................................ [ 56%]
........................................................................ [ 58%]
........................................................................ [ 60%]
........................................................................ [ 62%]
........................................................................ [ 64%]
........................................................................ [ 66%]
........................................................................ [ 68%]
........................................................................ [ 70%]
........................................................................ [ 72%]
........................................................................ [ 75%]
........................................................................ [ 77%]
........................................................................ [ 79%]
........................................................................ [ 81%]
...............ss..ss................................................... [ 83%]
........................................................................ [ 85%]
........................................................................ [ 87%]
........................................................................ [ 89%]
........................................................................ [ 91%]
..............................................................ss........ [ 93%]
........................................................................ [ 95%]
........................................................................ [ 97%]
.......................................................................  [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
3432 passed, 23 skipped, 1 warning in 69.23s (0:01:09)
rc=0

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
