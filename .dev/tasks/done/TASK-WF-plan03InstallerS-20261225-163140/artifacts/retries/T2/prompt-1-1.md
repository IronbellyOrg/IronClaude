14ca21c7c7b708897ab03ba6fb5a2ddb81cd43d2
Review one task for spec compliance.

Task brief: 
## Task 2: Give every backup of `write_settings` a free name

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/retention.py`, function `write_settings` (lines 160-177): replace the fixed backup name of lines 164-166 with a name that is free. Start with `<name>.bak.<stamp>`; while that path exists use `<name>.bak.<stamp>-2`, then `-3`, and so on. Copy the few lines of `_backup_target` from `src/superclaude/cli/install_keep.py` lines 32-39 into `retention.py` (as a small helper or inline); do not import them, because the skill is installed without the package. Keep the stamp format `%Y%m%dT%H%M%SZ` and keep taking the time through the module's `time` so the test can fix the clock. `write_settings` returns the path of the backup it wrote, or `None` when there was no file to back up, so a caller can print the name; its one caller `ensure` (line 233) keeps ignoring the result. Update the docstring sentence at line 28 to name both forms (`settings.json.bak.<UTC stamp>`, with `-2`, `-3` added when that name is taken).

Acceptance criteria:
- `test_two_backups_in_one_second_are_both_kept` passes: two calls in one second leave two backups and the first equals the original bytes.
- The guard tests (F2) of Task 1 and the existing tests `test_retention_ensure_raises_a_low_value_and_keeps_a_high_one` (one backup equal to the original after one `ensure`) and `test_retention_ensure_leaves_a_file_it_cannot_judge_untouched` still pass.
- `retention.py` imports nothing from the `superclaude` package.
- Output of the test run saved to `./artifacts/t2-test.log`.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/retention.py:241

AC ids: the bullets under 'Acceptance criteria:' are T2.AC1, T2.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-163140

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/install.sh`, `src/superclaude/skills/ccsession-tag/retention.py` and `tests/unit/test_ccsession_tag.py`. `tests/unit/test_install_ccsession.py` is not touched (issue 1766 is changing it). The packaged installer under `src/superclaude/cli/` is not changed; `src/superclaude/cli/install_keep.py` is only read.
- Out of scope: a lock against another program that writes the settings file between the read and the replace.
- Every test runs the installer or `retention.py` with a temporary home folder under pytest's `tmp_path` (`HOME` set to it, environment from the existing `_allowed_env()` helper). No test and no hand check runs either installer against the real home folder, and nothing under the real `~/.claude/` is read or written.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- `write_settings` keeps what it does today: a linked settings file stays a link and its target is updated, the file mode is kept, the new content is written to a temporary file in the same folder and moved into place with one `os.replace`, and the temporary file is removed when anything fails. The time format `%Y%m%dT%H%M%SZ` stays.
- The hook step never falls back to writing the settings file in place. A settings file that is not valid JSON, or whose top level or `hooks` value has the wrong type, is left untouched with the warnings printed today and exit 0 of that step.
- The retention step of `install.sh` (lines 176-180) keeps its rule: warn and continue.
- No existing test in `tests/unit/test_ccsession_tag.py` is removed or weakened.
- While building, run only `tests/unit/test_ccsession_tag.py` (the named tests, then the whole file). A failure in that file counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset, because the file reads the running session's settings. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: 14ca21c7c7b708897ab03ba6fb5a2ddb81cd43d2
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/ccsession-tag/retention.py b/src/superclaude/skills/ccsession-tag/retention.py
index 5c6c1e9b0..eebd631f5 100644
--- a/src/superclaude/skills/ccsession-tag/retention.py
+++ b/src/superclaude/skills/ccsession-tag/retention.py
@@ -25,7 +25,8 @@ directory.
         lower. A larger value the user chose is never lowered. Nothing is
         written when managed settings already set the key (they win), when the
         file is not valid JSON, or when the value is not a whole number. A copy
-        of an existing file is saved first as settings.json.bak.<UTC stamp>.
+        of an existing file is saved first as settings.json.bak.<UTC stamp>
+        (with -2, -3 added when that name is taken).
     retention.py check [<settings.json>]
         Print one line, and only when the value Claude Code will use is below
         MIN_DAYS, saying what it is, who set it and what to do. Prints nothing
@@ -157,13 +158,22 @@ def check(settings: Path) -> str:
     )
 
 
-def write_settings(target: Path, data: dict) -> None:
+def write_settings(target: Path, data: dict):
+    """Replace target in one step; return the backup written first, or None."""
     target = Path(os.path.realpath(target))  # a symlinked settings file stays a link
     mode = None
+    backup = None
     if target.exists():
         mode = stat.S_IMODE(target.stat().st_mode)
         stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
-        shutil.copy2(target, target.with_name(target.name + ".bak." + stamp))
+        # Same naming as the packaged installer (cli/install_keep.py): a second
+        # backup in the same second gets -2, -3, so no earlier backup is overwritten.
+        backup = target.with_name(target.name + ".bak." + stamp)
+        n = 1
+        while backup.exists():
+            n += 1
+            backup = target.with_name("%s.bak.%s-%d" % (target.name, stamp, n))
+        shutil.copy2(target, backup)
     target.parent.mkdir(parents=True, exist_ok=True)
     fd, staged = tempfile.mkstemp(dir=str(target.parent), prefix=".settings-")
     try:
@@ -175,6 +185,7 @@ def write_settings(target: Path, data: dict) -> None:
     finally:
         if os.path.exists(staged):
             os.unlink(staged)
+    return backup
 
 
 def ensure(settings: Path):

--- new untracked file .dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-163140/artifacts/t2-test.log (full contents) ---
removed variables: 43
...............                                                          [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_raises_a_low_value_and_keeps_a_high_one[before0-90]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_raises_a_low_value_and_keeps_a_high_one[before1-90]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_raises_a_low_value_and_keeps_a_high_one[before2-90]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_raises_a_low_value_and_keeps_a_high_one[before3-90]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_raises_a_low_value_and_keeps_a_high_one[before4-365]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_raises_a_low_value_and_keeps_a_high_one[before5-3650]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_leaves_a_file_it_cannot_judge_untouched[{ not json]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_leaves_a_file_it_cannot_judge_untouched[[1, 2]]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_leaves_a_file_it_cannot_judge_untouched[content2]
PASSED tests/unit/test_ccsession_tag.py::test_retention_ensure_leaves_a_file_it_cannot_judge_untouched[content3]
PASSED tests/unit/test_ccsession_tag.py::test_two_backups_in_one_second_are_both_kept
PASSED tests/unit/test_ccsession_tag.py::test_write_settings_keeps_a_linked_settings_file_a_link
PASSED tests/unit/test_ccsession_tag.py::test_write_settings_keeps_the_file_mode
PASSED tests/unit/test_ccsession_tag.py::test_write_settings_leaves_the_original_when_the_replace_fails
PASSED tests/unit/test_ccsession_tag.py::test_install_sh_second_run_changes_nothing
15 passed, 554 deselected, 1 warning in 3.02s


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
