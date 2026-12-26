958c6e3c32c94462d6c551a24df555caa0c67078
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/TASK-WF-plan01SafeSkillR-20261225-070211.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 4: Keep command-served copies, report links, and return failure when nothing was installed

Depends on: Task 3

In `install_all_skills` of `src/superclaude/cli/install_skills.py`:

- Stale copies (lines 92-97): remove the `shutil.rmtree` and its import. When a folder, file or link is present at `target_path / skill_name` for a command-served skill, add this line to the message instead: `An older copy of <name> is still installed at <path>. Remove it yourself with: rm -r <path quoted with shlex.quote>`. The skill is still listed as served by its command, and this alone does not make the result a failure.
- Link test (line 102): call `is_symlink()` before `exists()`. A dangling link is not skipped: it goes to `install_skill_command`, whose refusal puts the skill in the failed list. A live link without `force` is skipped as today. With `force`, a linked skill is refused by `install_skill_command` and the loop goes on to the other skills.
- Empty shipped list (lines 80-81): return `(False, ...)` with a message that contains `no skills found in the package`.
- Every skill failed (lines 144-145): add `and not failed` to the condition, as `src/superclaude/cli/install_agents.py:102` has, so the failed list is printed and the result is `False`.

Callers that must keep working: `src/superclaude/cli/main.py:217` (`install`, through `_run_step`) and `:413` (`update`), `tests/unit/test_cli_install.py:689`, `:722`, `:793` and `:970` (forced installs into an empty folder, which expect success and expect no folder for a command-served skill), `tests/unit/test_cli_doctor.py:78`, `tests/troubleshoot/test_diagnostic_worker_contract.py:419`.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_skill_safety.py -q` passes in full, including `test_forced_run_continues_past_a_linked_skill`, `test_every_skill_failing_is_a_failure`, `test_empty_shipped_list_is_a_failure`, `test_skill_served_by_a_command_is_kept_and_named` and the `install_all_skills` cases of `test_dangling_skill_link_is_refused`. The output is saved in `./artifacts/t4-passing.log`.
- `uv run pytest tests/unit/test_cli_install.py tests/unit/test_cli_doctor.py tests/cli/test_update_command.py tests/troubleshoot/test_diagnostic_worker_contract.py -q` passes.
- `grep -n "rmtree" src/superclaude/cli/install_skills.py` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:217

AC ids:
T4.AC1 = `uv run pytest tests/cli/test_install_skill_safety.py -q` passes in full, including `test_forced_run_continues_past_a_linked_skill`, `test_every_skill_failing_is_a_failure`, `test_empty_shipped_list_is_a_failure`, `test_skill_served_by_a_command_is_kept_and_named` and the `install_all_skills` cases of `test_dangling_skill_link_is_refused`. The output is saved in `./artifacts/t4-passing.log`.
T4.AC2 = `uv run pytest tests/unit/test_cli_install.py tests/unit/test_cli_doctor.py tests/cli/test_update_command.py tests/troubleshoot/test_diagnostic_worker_contract.py -q` passes.
T4.AC3 = `grep -n "rmtree" src/superclaude/cli/install_skills.py` prints nothing.
T4.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:217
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
Start sha: 958c6e3c32c94462d6c551a24df555caa0c67078
Diff against the start snapshot: diff --git a/src/superclaude/cli/install_skills.py b/src/superclaude/cli/install_skills.py
index eb2fda333..d9daf97ea 100644
--- a/src/superclaude/cli/install_skills.py
+++ b/src/superclaude/cli/install_skills.py
@@ -22,6 +22,7 @@ the regression guard that locks this behavior.
 """
 
 import re
+import shlex
 from pathlib import Path
 from typing import List, Tuple
 
@@ -78,28 +79,30 @@ def install_all_skills(
     available = list_available_skills()
 
     if not available:
-        return True, "No skills available to install"
+        return False, "Nothing installed: no skills found in the package"
 
     installed = []
     skipped = []
     failed = []
     served_by_command = []
+    older_copies = {}
 
     for skill_name in available:
+        skill_target = target_path / skill_name
+        # is_symlink() comes first because exists() is False for a dangling link.
+        is_link = skill_target.is_symlink()
+        present = skill_target.exists()
+
         # Skip sc-* skills that have a corresponding /sc: command
         if _has_corresponding_command(skill_name):
             served_by_command.append(skill_name)
-            # Remove stale install if present
-            stale = target_path / skill_name
-            if stale.exists():
-                import shutil
-
-                shutil.rmtree(stale)
+            # An older installed copy is the user's to remove: it is named, never deleted.
+            if is_link or present:
+                older_copies[skill_name] = skill_target
             continue
 
-        skill_target = target_path / skill_name
-
-        if skill_target.exists() and not force:
+        # A dangling link is not skipped: install_skill_command refuses it by name.
+        if present and not force:
             skipped.append(skill_name)
             continue
 
@@ -128,6 +131,12 @@ def install_all_skills(
         for name in served_by_command:
             cmd_name = name[3:]  # strip "sc-" prefix
             messages.append(f"   - {name} → /sc:{cmd_name}")
+            if name in older_copies:
+                path = older_copies[name]
+                messages.append(
+                    f"     An older copy of {name} is still installed at {path}. "
+                    f"Remove it yourself with: rm -r {shlex.quote(str(path))}"
+                )
 
     if skipped:
         messages.append(
@@ -141,7 +150,7 @@ def install_all_skills(
         for fail in failed:
             messages.append(f"   - {fail}")
 
-    if not installed and not skipped and not served_by_command:
+    if not installed and not skipped and not served_by_command and not failed:
         return True, "No skills to install"
 
     messages.append(f"\n📁 Installation directory: {target_path}")

The task also added two untracked evidence files; Read each in full from the repository root:
- .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/artifacts/t4-passing.log (the saved output of the full run of tests/cli/test_install_skill_safety.py; cite it as ./artifacts/t4-passing.log:<line>)
- .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/artifacts/t4-tests.log (the saved output of the second test command and of the grep of the acceptance criteria; cite it as ./artifacts/t4-tests.log:<line>)
The test file tests/cli/test_install_skill_safety.py was added by Task 1 and is unchanged by this task. src/superclaude/cli/install_skill.py was changed by Tasks 2 and 3 and is unchanged by this task (read-only context: its install_skill_command refuses a link or a plain file).

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:09:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: the callers of install_all_skills named by the task, to be confirmed by Grep and Read: src/superclaude/cli/main.py (the install command through _run_step, and the update command), tests/unit/test_cli_install.py, tests/unit/test_cli_doctor.py, tests/troubleshoot/test_diagnostic_worker_contract.py.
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
