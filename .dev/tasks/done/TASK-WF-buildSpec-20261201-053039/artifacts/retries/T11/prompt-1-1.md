b124e159b6f9c4e55c8cbbd859f1e2f21f8680fa
Review one task for spec compliance.

Task brief: ## Task 11: Add the changelog entry and sync the dev copies

Depends on: Task 3, Task 5, Task 6, Task 8

Add an entry under the Unreleased section of `CHANGELOG.md`, in the style of the existing entries (heading with the issue number, then bullets): `/sc:issue --claim` now writes the issue's acceptance criteria into the claim summary as `REQ-<issue><ddd>` bullets through `issue_criteria.py`; plans from issues cite them on `Covers:` lines and the workflow gate checks it; `/sc:design` steps in the chains write a file and receive the block; reflect is unchanged (contract stays 1.9.0); issue 898 and follow-ups #973, #974 and #975 are separate. Then run `make sync-dev` so the `.claude/` dev copies carry the new script and edited refs; those copies are never staged.

Acceptance criteria:
- `CHANGELOG.md` has the entry and no other section changed.
- `make verify-sync` reports `src/` and `.claude/` in sync, `make lint` passes, and `git status` shows no staged `.claude/` path.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: b124e159b6f9c4e55c8cbbd859f1e2f21f8680fa
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index e0c7421f1..128068f5b 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,13 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### /sc:issue: a claim carries the issue's acceptance criteria into the plan (issue 899)
+
+- `/sc:issue --claim` now writes the issue's acceptance criteria into `issue-summary.md` as one `sc:issue:criteria` block of `REQ-<issue><ddd>` bullets, through the new script `scripts/issue_criteria.py` (`extract`, `append`, `verify`). A failure is one warning line, never a stop.
+- Plans made from an issue cite those IDs on `Covers:` lines (plan template rule) and the workflow schema-min gate checks it. The `/sc:design` steps of the claim chains now write a file (`--output`) and receive the block through `append`, whichever chain `/sc:recommend` picks.
+- `/sc:reflect` is unchanged (contract stays 1.9.0): its existing `ID_REGEX` already reads the new IDs; a doc note and a pin test were added, plus six eval cases.
+- Issue 898 (the depth word on workflow's reflect call) and the follow-up issues #973, #974 and #975 are separate.
+
 ### ccsession: a failed profile lookup is no longer reported as an unknown profile (#879)
 
 - `ccsession --profile` now stops with exit 1 and a "profile lookup failed" message when the lookup helper fails with any exit code other than 0 or 3, instead of printing an unknown-profile error and a profile list. An unknown profile, its text and its exit 2 are unchanged.

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: CHANGELOG.md only in the diff; make sync-dev wrote ignored .claude/ copies (not in the diff); results of make verify-sync ("All components in sync.") and make lint ("All checks passed!") are in the orchestrator extras log.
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
