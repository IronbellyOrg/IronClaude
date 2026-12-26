78325d9cca50eac7c3920e3f5cafc8a70aa172a8
Review one task for spec compliance.

Task brief: 
## Task 3: Hand the merge an empty path for a reviewer that did not succeed

In `src/superclaude/cli/swarm/reduce.py`. Source: Section 1, "Merged report (C-0468)" and the acceptance check "after a run in a reused folder where one reviewer times out, `merged.md` has that reviewer's heading and none of the old text; the result file still holds the original path"; Section 2, "Merged report".

The fault: in a reused output folder the file a reviewer wrote in an older run is still on disk. When that reviewer fails in this run, its `final_path` still names the old file, and the merge copies the old text into `merged.md`.

- In `_reducer_normalize_merge` (lines 247 to 265) the list handed to the merge function (line 265) holds, for each worker whose `status` is not `success`, a copy made with `dataclasses.replace(worker, final_path="")`, and the worker itself for a successful one. The order is unchanged. The objects in the caller's list are not changed, so the result file, which is built from the caller's list (`output_files=list(worker_results)`, line 709), still holds the original path.
- `mechanical_merge` (`src/superclaude/cli/swarm/merge.py` lines 50 to 57) already prints the heading and an empty body for an empty path; it is not changed. The rule applies to an injected merge function as well as the default one.
- One line of comment says why: a failed worker's file may be from an older run.
- A stated effect, not a fault: a worker with status `parse_error` can have text written in this run; that text leaves `merged.md` and stays in the worker's own file. This matches the count, which treats that worker as failed.

Write the tests first, in `tests/swarm/test_reduce.py`, with real files under `tmp_path` and the default merge (no injected function) through `reduce_wave3(..., mode="normalize+merge", output_dir=tmp_path)`.

- Reused folder: workers 0 and 2 have status `success` and files that hold "fresh-0" and "fresh-2"; worker 1 has status `timeout` and its `final_path` names a file that holds "OLD-REVIEW-TEXT". `merged.md` has three lines that start `## From`, holds "fresh-0" and "fresh-2", and does not hold "OLD-REVIEW-TEXT". The returned result has the original path as `output_files[1].final_path`, and the text of `return-contract.yaml` holds that path. Fails today (the old text is in `merged.md`).
- The same with status `parse_error` and with status `proxy_error` for worker 1 (one parametrized test with the case above).
- Injected merge function: with the file's `_capturing_merge` (line 89), the list the function receives holds an empty `final_path` for the worker that did not succeed and the unchanged path for the others, in slot order, and after the call the caller's worker object still has its original `final_path`. Fails today.

Acceptance criteria:
- [T3.AC1] The new tests fail before the change (`./artifacts/t3-fail.md`) and pass after it (`./artifacts/t3-pass.md`).
- [T3.AC2] After the change these pass: `tests/swarm/test_reduce.py`, `tests/swarm/test_amalgamation_modes.py`, `tests/swarm/test_resume_regenerates_merge.py`, `tests/swarm/test_merge_mechanical_only.py`, `tests/swarm/test_merge_no_transforms.py`, `tests/swarm/test_merge_loc_ceiling.py`, and `tests/cli/reflect` (the reflect command calls `reduce_wave3` with `mode="normalize+merge"`, `src/superclaude/cli/reflect/ensemble.py` line 405).
- [T3.AC3] `git diff --stat -- src/superclaude/cli/swarm/merge.py` is empty, and no code of this task deletes or rewrites a worker's file.
- [T3.AC4] A run in which every worker succeeded gives a `merged.md` equal, byte for byte, to the one the code before the change gives (`test_normalize_merge_invokes_merge_and_writes_merged_file`, `tests/swarm/test_reduce.py` line 206, and `tests/swarm/test_merge_mechanical_only.py` pass unchanged).

Global constraints: 
## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word; the text also includes from `./artifacts/pr-notes.md` the three limits that Section 2 of the source, "Standing limits for this part", names (review finding F3). No GitHub issue is created.

Start sha: 78325d9cca50eac7c3920e3f5cafc8a70aa172a8
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/reduce.py b/src/superclaude/cli/swarm/reduce.py
index 6d7f063c7..5d2654568 100644
--- a/src/superclaude/cli/swarm/reduce.py
+++ b/src/superclaude/cli/swarm/reduce.py
@@ -98,6 +98,7 @@ threads the full context through.
 
 from __future__ import annotations
 
+import dataclasses
 import json
 from collections.abc import Callable, Mapping
 from pathlib import Path
@@ -262,7 +263,15 @@ def _reducer_normalize_merge(
     if workers_succeeded < policy.floor:
         return None
     callable_ = merge_callable if merge_callable is not None else _default_merge
-    return callable_(list(worker_results))
+    # A failed worker's file may be from an older run in a reused folder.
+    return callable_(
+        [
+            worker
+            if worker.status == "success"
+            else dataclasses.replace(worker, final_path="")
+            for worker in worker_results
+        ]
+    )
 
 
 _MODE_DISPATCH: dict[AmalgamationMode, Callable[..., Optional[str]]] = {
diff --git a/tests/swarm/test_reduce.py b/tests/swarm/test_reduce.py
index cdcd1bb5f..ad5e38bab 100644
--- a/tests/swarm/test_reduce.py
+++ b/tests/swarm/test_reduce.py
@@ -35,6 +35,7 @@ emission gate fails immediately.
 
 from __future__ import annotations
 
+import dataclasses
 from pathlib import Path
 from typing import Callable
 
@@ -591,3 +592,61 @@ def test_shared_reference_capture_is_opt_in(tmp_path, monkeypatch, kind):
         assert contract.artifacts == Artifacts()
         assert not (tmp_path / CONTRACT_FILENAME).exists()
     assert not (tmp_path / MERGED_FILENAME).exists()
+
+
+# ---------------------------------------------------------------------------
+# Reused output folder -- a worker that did not succeed in this run brings no
+# text into merged.md (issue 1765).
+# ---------------------------------------------------------------------------
+
+
+def _file_worker(tmp_path: Path, index: int, text: str, status: str = "success"):
+    """A worker whose ``final_path`` names a real file that holds ``text``."""
+    final = tmp_path / f"worker-{index:02d}.final.md"
+    final.write_text(text + "\n", encoding="utf-8")
+    return dataclasses.replace(_worker(index, status=status), final_path=str(final))
+
+
+@pytest.mark.parametrize("failed_status", ["timeout", "parse_error", "proxy_error"])
+def test_merged_file_leaves_out_text_of_worker_that_did_not_succeed(
+    tmp_path: Path, failed_status: str
+) -> None:
+    """The failed worker keeps its heading; its file on disk is not copied."""
+    workers = [
+        _file_worker(tmp_path, 0, "fresh-0"),
+        _file_worker(tmp_path, 1, "OLD-REVIEW-TEXT", status=failed_status),
+        _file_worker(tmp_path, 2, "fresh-2"),
+    ]
+    old_path = workers[1].final_path
+
+    contract = reduce_wave3(workers, mode="normalize+merge", output_dir=tmp_path)
+
+    merged = (tmp_path / MERGED_FILENAME).read_text(encoding="utf-8")
+    headings = [line for line in merged.splitlines() if line.startswith("## From")]
+    assert len(headings) == 3
+    assert "fresh-0" in merged and "fresh-2" in merged
+    assert "OLD-REVIEW-TEXT" not in merged
+    # The result still names the worker's own file.
+    assert contract.output_files[1].final_path == old_path
+    assert old_path in (tmp_path / CONTRACT_FILENAME).read_text(encoding="utf-8")
+
+
+def test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed(
+    tmp_path: Path,
+) -> None:
+    """The rule holds for an injected merge function; the caller's list is kept."""
+    workers = [_worker(0), _worker(1, status="timeout"), _worker(2)]
+    calls, merge = _capturing_merge()
+
+    reduce_wave3(
+        workers, mode="normalize+merge", output_dir=tmp_path, merge_callable=merge
+    )
+
+    assert len(calls) == 1
+    assert [w.index for w in calls[0]] == [0, 1, 2]
+    assert [w.final_path for w in calls[0]] == [
+        "worker-00.final.md",
+        "",
+        "worker-02.final.md",
+    ]
+    assert workers[1].final_path == "worker-01.final.md"

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t3-fail.md (61 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t3-fail.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_reduce.py -k did_not_succeed
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=53 of=60 truncated=no
... (middle left out; read the file for all of it) ...
    assert "OLD-REVIEW-TEXT" not in merged
E   AssertionError: assert 'OLD-REVIEW-TEXT' not in '## From stu...n\nfresh-2\n'
E     
E     'OLD-REVIEW-TEXT' is contained here:
E        (100ms)
E       
E       OLD-REVIEW-TEXT
E       
E       ## From stub-model (100ms)
E       
E       fresh-2
_____ test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed ______
tests/swarm/test_reduce.py:647: in test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
    assert [w.final_path for w in calls[0]] == [
E   AssertionError: assert ['worker-00.f...-02.final.md'] == ['worker-00.f...-02.final.md']
E     
E     At index 1 diff: 'worker-01.final.md' != ''
E     Use -v to get more diff
@@ raw 55-60 sha256=dd9ffed42397bf09429340aebb2375e01e5035f6363a9f9a3fbaa7afeb02664a
=========================== short test summary info ============================
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[timeout]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[parse_error]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[proxy_error]
FAILED tests/swarm/test_reduce.py::test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
4 failed, 69 deselected, 1 warning in 1.68s

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t3-fail-first-try.md (46 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t3-fail-first-try.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_reduce.py -k did_not_succeed
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=38 of=45 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t3-fail-20261226T095226Z-4cdc080b.log sha256=4cdc080b230018d028f601f5d3308cb8bc0137633d1c72b9fc49324edd79a0ad bytes=3119 lines=45 redactions=0
@@ raw 2-33 sha256=d182235eb9c728693a26a780e374463830b9cc40efba67609e27132becf7b9ad
=================================== FAILURES ===================================
___ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[timeout] ___
tests/swarm/test_reduce.py:615: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    _file_worker(tmp_path, 0, "fresh-0"),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_reduce.py:606: in _file_worker
    return dataclasses.replace(_worker(index, status=status), final_path=str(final))
           ^^^^^^^^^^^
E   NameError: name 'dataclasses' is not defined
_ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[parse_error] _
tests/swarm/test_reduce.py:615: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    _file_worker(tmp_path, 0, "fresh-0"),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_reduce.py:606: in _file_worker
    return dataclasses.replace(_worker(index, status=status), final_path=str(final))
           ^^^^^^^^^^^
E   NameError: name 'dataclasses' is not defined
_ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[proxy_error] _
tests/swarm/test_reduce.py:615: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    _file_worker(tmp_path, 0, "fresh-0"),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_reduce.py:606: in _file_worker
    return dataclasses.replace(_worker(index, status=status), final_path=str(final))
           ^^^^^^^^^^^
E   NameError: name 'dataclasses' is not defined
_____ test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed ______
tests/swarm/test_reduce.py:646: in test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
    assert [w.final_path for w in calls[0]] == [
E   AssertionError: assert ['worker-00.f...-02.final.md'] == ['worker-00.f...-02.final.md']
E     
E     At index 1 diff: 'worker-01.final.md' != ''
E     Use -v to get more diff
@@ raw 40-45 sha256=adfb831e1e89147dd4167b302ff4ecf451df1f551410a59bc5bbd01c0519ca59
=========================== short test summary info ============================
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[timeout]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[parse_error]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[proxy_error]
FAILED tests/swarm/test_reduce.py::test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
4 failed, 69 deselected, 1 warning in 1.89s

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t3-pass.md (610 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t3-pass.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_reduce.py tests/swarm/test_amalgamation_modes.py tests/swarm/test_resume_regenerates_merge.py tests/swarm/test_merge_mechanical_only.py tests/swarm/test_merge_no_transforms.py tests/swarm/test_merge_loc_ceiling.py tests/cli/reflect
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=603 of=683 truncated=no
... (middle left out; read the file for all of it) ...
PASSED tests/cli/reflect/test_verdict_mapping.py::test_fx7_vacuous_no_verify_stays_exempt_but_visible
PASSED tests/cli/reflect/test_verdict_mapping.py::test_1_9_0_contract_with_finding_counts_parses_and_passes
PASSED tests/cli/reflect/test_verdict_mapping.py::test_graph_tokens_do_not_halt
PASSED tests/cli/reflect/test_verdict_mapping.py::test_both_pointers_keep_the_plan_pointer_and_drop_the_retired_attribute
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_self_replay_reports_zero_differences
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_replaying_the_legacy_runs_as_the_shadow_set_is_also_clean
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_synthetic_shadow_with_a_new_degraded_reason_exits_nonzero
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_shadow_with_a_reason_the_legacy_set_already_has_is_not_new
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_paired_run_whose_reason_changed_is_listed_and_flagged
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_legacy_set_skips_shadow_runs_other_versions_and_bad_files
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_unusable_shadow_directory_is_skipped_not_fatal
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_derive_arguments_are_the_documented_ones
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_a_reason_hidden_behind_single_vendor_is_found_by_the_lenient_replay
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_self_replay_runs_derive_verdict_again
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_missing_runs_root_is_a_usage_error
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_script_writes_nothing
PASSED tests/cli/reflect/test_verdict_replay_script.py::test_recorded_runs_replay_against_themselves
PASSED tests/cli/reflect/test_verify_denylist_git_mutations.py::test_denylist_enumerates_all_read_but_forbidden_git_verbs
PASSED tests/cli/reflect/test_verify_denylist_git_mutations.py::test_denylist_retains_preexisting_entries
PASSED tests/cli/reflect/test_verify_denylist_git_mutations.py::test_denylist_framed_as_defense_in_depth
PASSED tests/cli/reflect/test_writeback.py::test_writeback_success_preserves_body
PASSED tests/cli/reflect/test_writeback.py::test_writeback_compare_mismatch_bails_and_sidecars
PASSED tests/cli/reflect/test_writeback.py::test_crlf_tasklist_writeback_round_trip
PASSED tests/cli/reflect/test_writeback.py::test_fx7_writeback_includes_verified_visibility_keys
601 passed, 6 warnings in 54.68s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T09:46:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Note on the new file t3-fail-first-try.md: it is the summary of a first failing run in which three of the four new tests failed for a wrong reason (the test file lacked `import dataclasses`). The import was added and the failing run was repeated before the code change; t3-fail.md is that second run. The first summary was kept, not deleted.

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
