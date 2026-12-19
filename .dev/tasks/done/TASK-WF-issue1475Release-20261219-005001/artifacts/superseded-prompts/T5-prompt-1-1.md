7aa1b0777fe42fc527ed7d4f538bd95a6cdaeb2a
Review one task for spec compliance.

Task brief:
## Task 5: Add the changelog line

Edit `CHANGELOG.md`: under `## [Unreleased]` (line 5, currently empty), add one entry: a `### New: ...` heading (the label `New:` is required by Clay's order; the older entries use `Added:`, which this entry does not copy) followed by one bullet that says in plain English that `/sc:release-testing` has a runner script that prints and runs the scripted steps of a test row and captures the evidence, and that `e2e-install.sh` has an install only scenario. Name issue 1475.

Acceptance criteria:
- T5.AC1: The new heading under `[Unreleased]` starts with `New:` and holds no em or en dash.
- T5.AC2: `uv run pytest tests/release_prep -q` passes (it reads the changelog).

Depends on: Task 3


Global constraints:

- Clay's "Build small" order of 18 Dec binds this plan: reuse what exists (`step_entries`, `load_steps`, `catalogue_rows`, `origin_repo`, `make_work`, `parse_flags`, the evidence form `record.sh result` checks, and `e2e-install.sh`), copy no stage logic, and add no framework, option, configuration file, module or test the issue does not ask for.
- Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Tests cover script behaviour only: one small test per behaviour the issue names, added to an existing test file where one fits. No test pins prose, no test per error code, no broken copy tests, no edge case matrix.
- Prose says what the session does; rules live in the script. No new rules and no new rules file about how skills are designed.
- Plain English, plain ASCII punctuation (no em or en dashes) in every changed text. A script types no branch name and no version tag (`tests/skills/test_release_testing_e2e_install.py` checks the install script for both).
- The new `CHANGELOG.md` heading under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit under `src/superclaude/` and `docs/` only, never under `.claude/`; run `make sync-dev` and `make verify-sync` afterwards.
- Only the sub-issue 7 work: the runner does not run Tier C, `GnnC` rows, row `R1` or any `[PERSON]` step, and it decides no verdict.


Start sha: 7aa1b0777fe42fc527ed7d4f538bd95a6cdaeb2a

Diff against the start snapshot (produced by: git diff <start tree> <current tree>, untracked files included, the package folder .dev/tasks and .dev/issues left out; the repository root is the current directory):
```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index b1f2a65b9..8cd007e30 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,10 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### New: a test runner script for `/sc:release-testing` (issue 1475)
+
+- `scripts/run-test.sh` of the skill prints (`plan`) and runs (`run`) the scripted steps of one test row from the step file, captures each command's output and exit code, and writes the evidence file for `record.sh result` with the verdict left for the session. A group row runs in a throwaway HOME with the candidate installed; `docs/testing/release/e2e-install.sh` has a new `INSTALL` scenario for that install.
+
 ## [6.5.0] - 2026-12-18
 
 Minor release. Read the [6.5.0 release notes](docs/releases/v6.5.0.md).
```
Codegraph context: index_state: absent; checked_at: 2026-12-19T00:53:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1475. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no dependents outside the touched files were found by the orchestrator beyond the ones named in the task.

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
