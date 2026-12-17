# Codegraph grounding: TASK-WF-issueSummary-20261211-024117

## Run state

- index_state: fresh
- checked_at: 2026-12-11T02:41:37Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1053
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1053
- access: mcp (lookup tools listed; `codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed")
- switch: SUPERCLAUDE_CODEGRAPH_PRIMITIVES unset
- degraded: graph:empty (the shell script, Markdown docs and plugin mirrors that this plan edits are not indexed by codegraph; the floor Grep, Glob and Read did the lookups for them)

## Resolved symbols

- tests/skills/test_closeout_protocol.py:4547 `NOT_MERGED_REFUSAL` (variable, resolved by `codegraph_search`); the not_merged section runs from line 4544 to 4711.
- tests/skills/test_closeout_protocol.py:3243 `test_check_knows_every_why_token_of_the_reference` (function, resolved by `codegraph_search`); it parses the escalation table of refs/settle.md and runs `settle.sh check` on each token.
- Not indexed, read directly: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh (`load_pr` 797, `cmd_issue` 814, `cmd_audit` about 895, `cmd_evidence` about 960, `cmd_entry` about 1120, `cmd_task` about 1220, `make_work` 105, `issue_out` 253); refs/settle.md lines 28, 36, 59; SKILL.md lines 63, 90; docs/designs/sc-closeout.md lines 187, 377-384, 411.

## Dependents

- The sentence of the `task_lookup_failed` row is copied in two places: src/superclaude/skills/sc-closeout-protocol/refs/settle.md:59 and docs/designs/sc-closeout.md:411. Its plugin twin is plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md:59.
- `settle.sh check` reads the escalation table of refs/settle.md at run time (`SETTLE_REF` in settle.sh line 45); `test_check_knows_every_why_token_of_the_reference` expects 18 tokens and no em or en dash in any sentence row.
- The phrase "before any other read or write of the step" occurs only in refs/settle.md:36 (and its plugin twin). The wording "Right after that check every step also refuses" is in SKILL.md:63, "Next, every step reads the pull request" in the settle.sh header lines 22-24, and "Right after that check each step reads the pull request once" in docs/designs/sc-closeout.md:187.
- Tests that read these files: tests/skills/test_closeout_protocol.py (31 matches), tests/commands/test_closeout_command.py (byte equality of the plugin tree at lines 135-152), tests/skills/test_worker_contract.py (85 closeout matches; line 4307 pins one `gh pr view` line of settle.sh, which this plan does not change).
- No test pins the old sentence of `task_lookup_failed` or the old ordering sentences (Grep over tests for "set it by hand", "any other read" found nothing).
- Issue 1088 (entry-step removal) was OPEN on 2026-12-11; entry lines stay untouched.

## Pre-check

Run after the gate passed (2026-12-11, read-only; Read and Grep floor for the files codegraph does not index).

- Files named by tasks all exist: refs/settle.md, SKILL.md, scripts/settle.sh, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py, the three plugin twins, src and plugin command files (byte equal to each other).
- Symbols and anchors resolve: `NOT_MERGED_REFUSAL` (4547), `not_merged_world`, `assert_nothing_changed`, `Scratch.gh_calls`, `REPO_ROOT`, `SKILL_MD`, `REFS_DIR` in the test file; `load_pr`, `issue_out`, `make_work`, `cmd_task` and the `tpj=` line in settle.sh; design headings "### 5.4" and "### 5.5".
- Existing coverage already pins: the unmerged refusal of every step on OPEN and CLOSED pull requests, the unreadable-pull-request tokens, the `--match differs` precedence and the early `not_reached` of a title task with no Orca call. New tests add the missing pins (gh call order of evidence, no gh call before the task `not_reached`, wording and sentence equality, section 5.4 order).
- Dependents of the `task_lookup_failed` sentence that no task edits, by design: docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md:225 (a dated test record), and the token (not the sentence) in SKILL.md:66 and refs/result.md:71. They describe the token and stay correct.
- Unnamed dependent worth a recheck at implementation time: tests/skills/test_worker_contract.py reads settle.sh text (line 4307 pins one `gh pr view` code line); Task 3 changes comment lines only, so it is unaffected.
- Counts: 8 tasks checked, 0 missing files, 0 unresolved symbols, 1 informational unnamed dependent.
