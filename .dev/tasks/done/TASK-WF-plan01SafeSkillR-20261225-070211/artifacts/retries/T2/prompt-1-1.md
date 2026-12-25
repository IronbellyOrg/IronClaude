cd1b43bdc01272599dce52efc0317e7f36fc1bd5
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/TASK-WF-plan01SafeSkillR-20261225-070211.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 2: Accept only shipped skill names in `_get_skill_source`

Depends on: Task 1

In `src/superclaude/cli/install_skill.py`, make `_get_skill_source` return `None` at once unless `skill_name` is in `list_available_skills()` (defined in the same file). The rest of the function, including lines 91-95, stays as it is. `install_skill_command` already turns `None` into `(False, f"Skill '{skill_name}' not found")` before it creates or deletes anything, so no other change is needed for the name rule. The check goes in `_get_skill_source` and not in `install_skill_command`, because `tests/unit/test_cli_install.py:1104` replaces `_get_skill_source` to install a made-up skill and must keep working.

Dependents that must keep working: `tests/unit/test_cli_install.py:911` (calls `_get_skill_source("sc-recommend")` directly), and every caller that installs a shipped name: `tests/unit/test_ccsession_tag.py:1328`, `tests/commands/test_workflow_command.py:86`, `tests/skills/test_task_workspace_smoke.py:51`, `tests/skills/test_release_testing_e2e_install.py:846`, `tests/adversarial/test_scoring_contract_376.py:694`.

Acceptance criteria:
- `test_force_with_an_unsafe_name_changes_nothing` and `test_install_skill_command_line_refuses_dot_dot` in `tests/cli/test_install_skill_safety.py` pass.
- `uv run pytest tests/unit/test_cli_install.py tests/unit/test_ccsession_tag.py tests/commands/test_workflow_command.py tests/skills/test_task_workspace_smoke.py -q` passes (for `tests/unit/test_ccsession_tag.py`, a failure that depends on this session's settings is rerun with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset before it counts).
- By-hand check on the fixed code with the throwaway home of the source: `HOME="$T" uv run superclaude install-skill .. --force` prints `Skill '..' not found` and exits 1, and `settings.json` and `hooks/mine.sh` under `$T/.claude` are still there; the same for `.`, the empty name, `../hooks` and the full path of a scratch folder holding a `SKILL.md`. The commands and their output are saved in `./artifacts/t2-by-hand.log`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:487

AC ids:
T2.AC1 = `test_force_with_an_unsafe_name_changes_nothing` and `test_install_skill_command_line_refuses_dot_dot` in `tests/cli/test_install_skill_safety.py` pass.
T2.AC2 = `uv run pytest tests/unit/test_cli_install.py tests/unit/test_ccsession_tag.py tests/commands/test_workflow_command.py tests/skills/test_task_workspace_smoke.py -q` passes (for `tests/unit/test_ccsession_tag.py`, a failure that depends on this session's settings is rerun with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset before it counts).
T2.AC3 = By-hand check on the fixed code with the throwaway home of the source: `HOME="$T" uv run superclaude install-skill .. --force` prints `Skill '..' not found` and exits 1, and `settings.json` and `hooks/mine.sh` under `$T/.claude` are still there; the same for `.`, the empty name, `../hooks` and the full path of a scratch folder holding a `SKILL.md`. The commands and their output are saved in `./artifacts/t2-by-hand.log`.
T2.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:487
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
Start sha: cd1b43bdc01272599dce52efc0317e7f36fc1bd5
Diff against the start snapshot: diff --git a/src/superclaude/cli/install_skill.py b/src/superclaude/cli/install_skill.py
index c2799abda..d7d677139 100644
--- a/src/superclaude/cli/install_skill.py
+++ b/src/superclaude/cli/install_skill.py
@@ -73,6 +73,11 @@ def _get_skill_source(skill_name: str) -> Optional[Path]:
     Returns:
         Path to skill source directory
     """
+    # Only the name of a shipped skill is accepted: "..", ".", an empty name, a full path
+    # or a name with a slash would aim the delete of --force outside the skill's own folder.
+    if skill_name not in list_available_skills():
+        return None
+
     package_root = Path(__file__).resolve().parent.parent
     skill_dirs: List[Path] = []
 

The task also added two untracked evidence files; Read each in full from the repository root:
- .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/artifacts/t2-by-hand.log (the by-hand check in a throwaway home; cite it as ./artifacts/t2-by-hand.log:<line>)
- .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/artifacts/t2-tests.log (the saved output of the two test commands of the acceptance criteria; cite it as ./artifacts/t2-tests.log:<line>)
The test file tests/cli/test_install_skill_safety.py was added by Task 1 and is unchanged by this task (read-only context).

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:09:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: install_skill_command in src/superclaude/cli/install_skill.py (the one caller of _get_skill_source; unchanged), reached from src/superclaude/cli/main.py:487 and from install_all_skills in src/superclaude/cli/install_skills.py.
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
