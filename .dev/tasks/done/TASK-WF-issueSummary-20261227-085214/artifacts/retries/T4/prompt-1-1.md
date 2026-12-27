698ebce0336ad9619b267ab4770c4c9b75801e61
Review one task for spec compliance.

Task brief: ## Task 4: Write the changelog line and the pull request text

Depends on: Task 3

Covers: REQ-1787001, REQ-1787005, REQ-1787006

Add one entry under `## [Unreleased]` in `CHANGELOG.md` saying the root copies and root plugin file were removed and that loading the repository root as a plugin no longer works. `CHANGELOG.md` is outside the issue's allowed file list; record it as an exception. Write `./artifacts/pr-body.md`: a short summary; one line per C-number (all 89 in `./artifacts/issue-body.md`, section Findings) marked fixed or not a defect, with the file and line that shows it; a link to the reference search; the file exceptions; and known notes. The known notes cover at least: the dead command names in `src/superclaude/agents/socratic-mentor.md`, the tool-less job of `src/superclaude/agents/repo-index.md` (both named in the audit text, both outside this issue's scope), the moved line numbers of the issue's second re-check command, and whether anyone loads the root as a plugin (not checked). Read each statement's file before marking it: a statement that is not true of the old file is marked not a defect. Leave one placeholder for the commit id, filled at submit time.

Acceptance criteria:
- `./artifacts/pr-body.md` holds exactly 89 distinct C-numbers, each on one outcome line; none says it was moved to an issue.
- It names issue 1787 on exactly one line.
- `make lint` and `make sync-dev && make verify-sync` pass, and the full suite `uv run pytest -q`, run once a slot is granted, shows no failure that `./artifacts/baseline-tests.md` does not name (F3).
- Every change since the starting commit 5d9e873733 is an allowed file or a recorded exception (`scripts/gen_retired_install_data.py`, `CHANGELOG.md`, `tests/cli/test_install_skill_safety.py` (F2)), plus the retirement test. List them with `git diff --name-only --no-renames 5d9e873733 -- . ':!.dev/tasks'` (committed and uncommitted) and `git ls-files --others --exclude-standard -- . ':!.dev/tasks' ':!.dev/decisions' ':!.dev/issues/1787' ':!.dev/reflect'` (untracked). Repeat at submit; after a rebase, compare with the new base commit (F1).
- The file is ready to hand to `/sc:pr-submit --monitor 3`; that later submit step, not this task, opens the pull request and checks its address.

AC ids: T4.AC1.. are the Acceptance criteria bullets in order.
Global constraints: - Question D1 is answered "retire" (the repository root is no longer meant to load as a Claude Code plugin): the coordinator's reply of 2026-12-27, from decision run 20261227T084256Z-1787-top-folders made on the owner's order. No file outside `.dev/` is changed until the plan is approved.
- Do not change anything under `plugins/superclaude/`. Do not change `src/superclaude/` except the two root-folder fallbacks in `src/superclaude/cli/install_skill.py`.
- File no follow-up issue (owner's standing order, 2026-12-27). Anything left open is written as a known note in the pull request text; no audit statement gets the outcome "moved to an issue".
- Dated records (`docs/releases/`, `docs/designs/spec-panel-review-loop.md`, `docs/testing/`, `tests/skills/fixtures/review_severity_sweep_edits.yaml` and its twin `.dev/review-severity-rule/sweep-edits.yaml`) stay as written.
- Use `uv run` for every Python command. A full suite run (`uv run pytest -q` or `make test`) needs a slot from the coordinator first: ask before starting it.
- Ledger note: the full-suite runs written in Task 1 and Task 4 are replaced by targeted tests, lint, verify-sync and tests/cli/test_verify_sync_hooks.py (coordinator approval of 2026-12-27). Baseline and after-change results are summaries under ./artifacts/.
- After task 3: docs/developer-guide/review-severity-rule.md is a further recorded exception to the allowed files (it named the removed folders); listed in pr-body.md. The staged .dev/tasks records are the package itself.
Start sha: 698ebce0336ad9619b267ab4770c4c9b75801e61
Diff against the start snapshot: 
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 0378cc3613..77d4797b13 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,11 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Removed: the old top-level `agents/`, `commands/` and `skills/` folders (issue 1787)
+
+- The repository root no longer holds its old copies of agents, commands and skills, or the root `.claude-plugin/plugin.json`. Loading the repository root itself as a Claude Code plugin no longer works; the maintained files are under `src/superclaude/`.
+- `superclaude install-skill` no longer looks in a source checkout's root `skills/` folder.
+
 ### Changed: Understand-Anything is no longer installed by default (issue 1766, part 13)
 
 - The settings defaults no longer switch the Understand-Anything plugin on, so a fresh install neither writes its `enabledPlugins` entry nor installs it.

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
