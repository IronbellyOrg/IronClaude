cea7fc4d31ed945624ce94194d9f321e64482ac6
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/TASK-WF-plan01SafeSkillR-20261225-070211.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 3: Refuse links and files, and replace a skill by copy then swap

Depends on: Task 2

In `install_skill_command` of `src/superclaude/cli/install_skill.py`, replace the existence checks and the delete-then-copy (lines 39-60) with these rules.

Link and file rule, tested before anything is created or deleted, with `is_symlink()` called before `exists()`:

- The target is a dangling link (with or without `force`), or it is a live link or a plain file and `force` is set: return failure with `Skill '<name>' at <path> is a link or a file, not a folder; left untouched. Remove it yourself to install the shipped copy.`
- The target is a live link or a plain file and `force` is not set: return today's "already installed (use --force to reinstall)" failure.
- The target is a folder and `force` is not set: today's "already installed" failure, unchanged.

Replace rule (the pattern of `src/superclaude/cli/install_codegraph.py:310` and `:350`):

- Create the temporary folder with `tempfile.mkdtemp(prefix=".install-", dir=target_path)` after `target_path` exists.
- Copy the shipped skill to `<temp>/new` with today's ignore patterns (`__pycache__`, `*.pyc`). On any error, delete the temporary folder and return today's `Failed to install skill: <error>`; the installed copy has not been touched.
- If an installed folder exists, rename it to `<temp>/old`; then rename `<temp>/new` to the target.
- After the temporary folder exists, any exception at either rename or between them (an ordinary error or `KeyboardInterrupt`) is handled by what is on disk: if `<temp>/old` exists and the target does not, rename `<temp>/old` back to the target. An interrupt is raised again, any other error becomes a failure result. (B3)
- Delete the temporary folder when both renames succeeded with no exception, or when `<temp>/old` does not exist. Otherwise keep it and give `The previous copy is at <temp>/old`: at the end of the failure result for an ordinary error, on standard error before an interrupt is raised again. (B3) Every delete of the temporary folder uses `ignore_errors=True`, so a failed delete never raises or changes the result (M2).
- A failure to create the temporary folder (for example a read-only target) is a failure result, not an exception.

The success message and the docstring example (`tests/cli/test_help_examples.py:50` reads it) stay as they are.

Acceptance criteria:
- These tests in `tests/cli/test_install_skill_safety.py` pass: `test_failed_copy_keeps_the_installed_skill`, `test_failed_swap_puts_the_old_skill_back`, `test_failed_put_back_keeps_and_names_the_old_copy`, `test_interrupted_swap_keeps_the_old_skill` (B3), `test_linked_skill_is_refused_and_its_target_untouched`, `test_plain_file_at_the_skill_place_is_refused`, and the `install_skill_command` cases of `test_dangling_skill_link_is_refused`.
- `test_skill_install_does_not_copy_bytecode_caches` in `tests/unit/test_cli_install.py` still passes (two forced installs of a stubbed source, no `.pyc` copied), and `uv run pytest tests/unit/test_cli_install.py tests/cli/test_help_examples.py -q` passes.
- By-hand check with the throwaway home of the source: `HOME="$T" uv run superclaude install-skill confidence-check` succeeds, the same command with `--force` succeeds, and no entry named `.install-*` is left in `$T/.claude/skills`. The commands and their output are saved in `./artifacts/t3-by-hand.log`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:487

AC ids:
T3.AC1 = These tests in `tests/cli/test_install_skill_safety.py` pass: `test_failed_copy_keeps_the_installed_skill`, `test_failed_swap_puts_the_old_skill_back`, `test_failed_put_back_keeps_and_names_the_old_copy`, `test_interrupted_swap_keeps_the_old_skill` (B3), `test_linked_skill_is_refused_and_its_target_untouched`, `test_plain_file_at_the_skill_place_is_refused`, and the `install_skill_command` cases of `test_dangling_skill_link_is_refused`.
T3.AC2 = `test_skill_install_does_not_copy_bytecode_caches` in `tests/unit/test_cli_install.py` still passes (two forced installs of a stubbed source, no `.pyc` copied), and `uv run pytest tests/unit/test_cli_install.py tests/cli/test_help_examples.py -q` passes.
T3.AC3 = By-hand check with the throwaway home of the source: `HOME="$T" uv run superclaude install-skill confidence-check` succeeds, the same command with `--force` succeeds, and no entry named `.install-*` is left in `$T/.claude/skills`. The commands and their output are saved in `./artifacts/t3-by-hand.log`.
T3.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:487
Global constraints: - Scope is three delivery files plus the changelog: `src/superclaude/cli/install_skill.py`, `src/superclaude/cli/install_skills.py`, new `tests/cli/test_install_skill_safety.py`, and `CHANGELOG.md`. `tests/unit/test_cli_install.py` is not edited (other open issues name it). `src/superclaude/cli/main.py` is not edited.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Never run `superclaude install` on this machine at all. Every test and every by-hand run passes a target under a temporary folder and sets `HOME` (and `CLAUDE_CONFIG_DIR`) to a temporary folder first.
- No test uses the network, Docker or the real `claude` program.
- The by-hand command with the name `..` and `--force` is run only on the fixed code (after Task 2) and only with the throwaway home of the source's "Acceptance checks" section.
- Lines 91-95 of `src/superclaude/cli/install_skill.py` (the fallback to a `skills/` folder at the repository root) belong to issue 1787 and stay as they are.
- No lasting backup of a skill folder is kept, and files a user added inside a shipped skill folder are still lost on `--force`, as documented today (`docs/user-guide/flags.md:358`, `docs/getting-started/upgrading.md:68`).
- While building, run only the affected test files. The full test run happens once, before the commit, and belongs to the executor's regression gate, not to a task.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change.
- For whoever commits this work (B2): fetch and merge `origin/integration` before each commit, between tasks and never while a task is open. If git refuses the merge because of uncommitted changes, commit first and merge at once; never use `git stash`. The regression gate's full test run is made on the merged tree. The Task 5 changelog entry is committed last, and after the merge it is checked to be still one entry under `## [Unreleased]` with no conflict marker.
- For whoever opens the pull request (M3): paste the failing lines of `./artifacts/t1-failing.log` into it, and close sub-issue 1799 with those lines, the passing run (`./artifacts/t4-passing.log`) and the by-hand results (`./artifacts/t2-by-hand.log`, `./artifacts/t3-by-hand.log`).
Start sha: cea7fc4d31ed945624ce94194d9f321e64482ac6
Diff against the start snapshot: diff --git a/src/superclaude/cli/install_skill.py b/src/superclaude/cli/install_skill.py
index d7d677139..9c6e31425 100644
--- a/src/superclaude/cli/install_skill.py
+++ b/src/superclaude/cli/install_skill.py
@@ -4,7 +4,10 @@ Skill Installation Command
 Installs SuperClaude skills to ~/.claude/skills/ directory.
 """
 
+import os
 import shutil
+import sys
+import tempfile
 from pathlib import Path
 from typing import List, Optional, Tuple
 
@@ -32,32 +35,71 @@ def install_skill_command(
     if not skill_source.exists():
         return False, f"Skill source directory not found: {skill_source}"
 
-    # Create target directory
     skill_target = target_path / skill_name
-    target_path.mkdir(parents=True, exist_ok=True)
+
+    # A link or a plain file at the skill's place is the user's own: it is never followed and
+    # never replaced. is_symlink() comes first because exists() is False for a dangling link.
+    is_link = skill_target.is_symlink()
+    present = skill_target.exists()
+    if (is_link and not present) or (
+        present and force and (is_link or not skill_target.is_dir())
+    ):
+        return (
+            False,
+            f"Skill '{skill_name}' at {skill_target} is a link or a file, not a folder; "
+            "left untouched. Remove it yourself to install the shipped copy.",
+        )
 
     # Check if skill already installed
-    if skill_target.exists() and not force:
+    if present and not force:
         return (
             False,
             f"Skill '{skill_name}' already installed (use --force to reinstall)",
         )
 
-    # Remove existing if force
-    if skill_target.exists() and force:
-        shutil.rmtree(skill_target)
+    # Create target directory
+    target_path.mkdir(parents=True, exist_ok=True)
+
+    # Copy next to the target, then swap by rename, so a failed copy or swap leaves the
+    # installed skill in place (the pattern of install_codegraph.py).
+    try:
+        temp = Path(tempfile.mkdtemp(prefix=".install-", dir=target_path))
+    except OSError as e:
+        return False, f"Failed to install skill: {e}"
+    new, old = temp / "new", temp / "old"
 
-    # Copy skill files. The installed package ships compiled caches whose bytes change on
-    # every package reinstall; copying them made a second update change ~/.claude (issue 1535).
     try:
+        # The installed package ships compiled caches whose bytes change on every package
+        # reinstall; copying them made a second update change ~/.claude (issue 1535).
         shutil.copytree(
             skill_source,
-            skill_target,
+            new,
             ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
         )
-        return True, f"Skill '{skill_name}' installed successfully to {skill_target}"
-    except Exception as e:
-        return False, f"Failed to install skill: {e}"
+        if skill_target.exists():
+            os.rename(skill_target, old)
+        os.rename(new, skill_target)
+    except BaseException as e:
+        # Decide by what is on disk: the old copy goes back when the swap did not finish.
+        if old.exists() and not skill_target.exists():
+            try:
+                os.rename(old, skill_target)
+            except OSError:
+                pass
+        kept = ""
+        if old.exists():
+            kept = f"The previous copy is at {old}"
+        else:
+            shutil.rmtree(temp, ignore_errors=True)
+        # Ctrl-C and the like: report, then let it through
+        if not isinstance(e, Exception):
+            if kept:
+                print(kept, file=sys.stderr)
+            raise
+        return False, f"Failed to install skill: {e}" + (f". {kept}" if kept else "")
+
+    shutil.rmtree(temp, ignore_errors=True)
+    return True, f"Skill '{skill_name}' installed successfully to {skill_target}"
 
 
 def _get_skill_source(skill_name: str) -> Optional[Path]:

The task also added two untracked evidence files; Read each in full from the repository root:
- .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/artifacts/t3-by-hand.log (the by-hand check in a throwaway home; cite it as ./artifacts/t3-by-hand.log:<line>)
- .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/artifacts/t3-tests.log (the saved output of the test commands of the acceptance criteria; cite it as ./artifacts/t3-tests.log:<line>)
The test file tests/cli/test_install_skill_safety.py was added by Task 1 and is unchanged by this task (read-only context). The tests of install_all_skills in that file belong to Task 4 and are expected to fail until Task 4 is done.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:09:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: the callers of install_skill_command, confirmed by Grep: src/superclaude/cli/main.py:487 (the install-skill command, prints the message and exits 1 on failure) and install_all_skills in src/superclaude/cli/install_skills.py (calls it with keyword arguments and lists a failure message). Tests that call it: tests/unit/test_cli_install.py, tests/cli/test_install_skill_safety.py.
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
