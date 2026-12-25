576665988d6fcb7a4fa255b454a7f630c9ad4f55
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-070211/TASK-WF-plan01SafeSkillR-20261225-070211.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 5: Add the changelog entry

Depends on: Task 4

Add one entry under `## [Unreleased]` in `CHANGELOG.md`, in the style of the entries already there (a `###` heading that names the issue, then bullets). It states the changes a user will see: `install-skill` accepts only the names of shipped skills; an installed skill that is a link or a plain file is refused with a message when `--force` is given, and a dangling link is always refused; a failed reinstall leaves the old skill in place; an older copy of a skill whose job a command has taken over is no longer deleted, and the removal command is printed; a run in which every skill failed, or the package holds no skills, now ends as a failure. It also states the accepted limit: a process killed between the two renames leaves the old copy in an `.install-*` folder inside the skills folder. The heading names sub-issue 1799 and issue 1766.

Acceptance criteria:
- `CHANGELOG.md` has one new entry under `## [Unreleased]` that names issue 1799 and states each of the five visible changes and the accepted limit; no other entry is changed.
- The entry makes no claim that goes beyond what Tasks 2 to 4 changed (it does not say a backup is kept, and does not mention settings, hooks or the gateway).

AC ids:
T5.AC1 = `CHANGELOG.md` has one new entry under `## [Unreleased]` that names issue 1799 and states each of the five visible changes and the accepted limit; no other entry is changed.
T5.AC2 = The entry makes no claim that goes beyond what Tasks 2 to 4 changed (it does not say a backup is kept, and does not mention settings, hooks or the gateway).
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
Start sha: 576665988d6fcb7a4fa255b454a7f630c9ad4f55
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index e65ad7bef..c96d17fb4 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,15 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: reinstalling a skill no longer deletes first (sub-issue 1799 of issue 1766)
+
+- `superclaude install-skill` accepts only the name of a skill the package ships. A name such as `..`, `.`, an empty name, a name with a slash or a full path is answered with `Skill '<name>' not found` and nothing is changed.
+- An installed skill that is a link or a plain file is refused with a message when `--force` is given, and a dangling link is always refused. The link, the file and the folder a link points to are left as they are; remove the entry yourself to install the shipped copy.
+- A reinstall with `--force` copies the shipped skill next to the installed one and then swaps the two by rename, so a reinstall that fails leaves the old skill in place. If the old skill cannot be put back, the message names the folder that holds it.
+- An older installed copy of a skill whose job a `/sc:` command has taken over is no longer deleted. The run names the copy and prints the command that removes it (`rm -r <path>`).
+- A run in which every skill failed to install, or in which the package holds no skills, now ends as a failure instead of reporting success.
+- Accepted limit: a process that is killed between the two renames leaves the old copy in a folder named `.install-*` inside the skills folder.
+
 ### Anthropic's skill-creator plugin installed by default (issue 1739)
 
 - `skill-creator@claude-plugins-official` is now on in the settings defaults, so the next `superclaude install` or `superclaude update` installs it. Set `"skill-creator@claude-plugins-official": false` under `enabledPlugins` in `~/.claude/settings.json` to keep it off; a `false` you already set is kept.

The task changed only CHANGELOG.md. Read-only context for checking the claims of the entry: src/superclaude/cli/install_skill.py and src/superclaude/cli/install_skills.py (changed by Tasks 2 to 4 of this plan; compare with HEAD by reading git diff HEAD for those two files if needed).

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:09:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none (the task changes no symbol; it only adds a changelog entry).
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
