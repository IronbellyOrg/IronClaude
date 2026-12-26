5429a981afa0339aed85afa4834153893f10035b
Review one task for spec compliance.

Task brief: 
## Task 3: Print the size of what was deleted

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/session_keep.py`:

- Add the field `deleted_size: int = 0` to `Pruned` (line 524), next to `deleted`.
- In `apply_plan`, raise it by the candidate's `size` beside `result.deleted += 1` (line 853).
- `print_prune` (line 997) prints `human_size(result.deleted_size)` when `apply` is true and keeps `human_size(result.total_size)` for the preview.
- `print_done` (line 1215) prints `human_size(result.deleted_size)`.
- `confirm_delete` (line 1077) is not changed: the question before deletion keeps the planned total.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` passes `test_the_size_after_apply_counts_only_deleted_sessions`; the only failures left are the two hook tests. Save the run to `./artifacts/t3-test.log`.
- The existing tests that check "Deleted 2 agent sessions" and "Deleted 0 agent sessions" in `tests/unit/test_session_keep.py` pass unchanged.
- The `prune` tests of `tests/unit/test_ccsession_tag.py` (`-k prune`), run with every environment variable whose name starts with `CCSESSION`, `ANTHROPIC` or `CLAUDE` unset, pass; the result is in `./artifacts/t3-test.log`.
- The word "freed" does not appear in the changed lines.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/session_keep.py:1188

AC ids: the bullets under 'Acceptance criteria:' are T3.AC1, T3.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/session_keep.py`, `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`, `src/superclaude/skills/ccsession-tag/README.md`, `tests/unit/test_session_keep.py` and (R1:F1) line 1569 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. `tests/unit/test_install_ccsession.py` is shared with other work and is not touched.
- Out of scope: following linked folders; detecting a real folder that is empty because its disk is not mounted; the `classify` command and the `lists` function of the same file, which also skip linked lists.
- Every test uses a temporary home folder (under pytest's `tmp_path`) and made-up data. No test and no hand check runs the cleanup, the launcher or the hook against the real home folder or the real saved session names.
- The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, `HOME` (the temporary home) and `CLAUDE_ENV_FILE` (a temporary file) only, never the inherited one.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- Links are never followed. For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller: no existing test in `tests/unit/test_session_keep.py` is changed or removed.
- The words "could not be read" stay in the incomplete-inventory message. The word "freed" is not used for the size.
- While building, run only `tests/unit/test_session_keep.py`, plus the `prune` tests of `tests/unit/test_ccsession_tag.py` where a task says so. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: 5429a981afa0339aed85afa4834153893f10035b
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/ccsession-tag/session_keep.py b/src/superclaude/skills/ccsession-tag/session_keep.py
index 8cdf478d5..ed5602cb4 100644
--- a/src/superclaude/skills/ccsession-tag/session_keep.py
+++ b/src/superclaude/skills/ccsession-tag/session_keep.py
@@ -552,6 +552,7 @@ class Pruned:
     stale_tabs: list[Path] = field(default_factory=list)
     stale_tab_sessions: dict[Path, str] = field(default_factory=dict)  # as planned
     deleted: int = 0  # agent sessions removed (apply only)
+    deleted_size: int = 0  # bytes of the sessions removed (apply only)
     removed_stale: int = 0  # stale names, markers and tab records removed
 
     @property
@@ -867,6 +868,7 @@ def apply_plan(
         if removed:
             remove_tabs(cand.tabs, cand.session, orca_dir, result)
             result.deleted += 1
+            result.deleted_size += cand.size
     # Stale names, markers and tab records, each checked again under the lock: the
     # name still holds the id and no conversation has appeared for it (looked for
     # again at that moment, with the lock held, not from the plan's inventory).
@@ -1010,7 +1012,7 @@ def print_prune(result: Pruned, apply: bool, asking: bool = False) -> None:
                 verb,
                 count,
                 "" if count == 1 else "s",
-                human_size(result.total_size),
+                human_size(result.deleted_size if apply else result.total_size),
             )
         )
     for line in result.kept:
@@ -1231,7 +1233,7 @@ def print_done(result: Pruned) -> None:
         % (
             result.deleted,
             "" if result.deleted == 1 else "s",
-            human_size(result.total_size),
+            human_size(result.deleted_size),
             result.removed_stale,
             "y" if result.removed_stale == 1 else "ies",
         )

--- new untracked file .dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042/artifacts/t3-test.log (full contents) ---
$ uv run pytest tests/unit/test_session_keep.py -q
........................................................................ [ 58%]
..................................................FF                     [100%]
=================================== FAILURES ===================================
_____________________ test_the_hook_exports_the_session_id _____________________
tests/unit/test_session_keep.py:1475: in test_the_hook_exports_the_session_id
    assert hook_session_id(tmp_path, sid(7)) == sid(7)
E   AssertionError: assert '' == '00000007-000...-000000000000'
E     
E     - 00000007-0000-0000-0000-000000000000
_____________________ test_the_hook_quotes_the_session_id ______________________
tests/unit/test_session_keep.py:1480: in test_the_hook_quotes_the_session_id
    assert hook_session_id(tmp_path, risky) == risky
E   AssertionError: assert '' == 'x$(touch MARK)'
E     
E     - x$(touch MARK)
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_session_keep.py::test_the_hook_exports_the_session_id
FAILED tests/unit/test_session_keep.py::test_the_hook_quotes_the_session_id
2 failed, 122 passed, 1 warning in 1.58s

$ prune tests of the launcher test file (-k prune), with the launcher, Anthropic and Claude environment variables removed
removed variables: 43
.................                                                        [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
17 passed, 543 deselected, 1 warning in 2.55s

$ changed lines that hold the word freed (none expected)
none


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
