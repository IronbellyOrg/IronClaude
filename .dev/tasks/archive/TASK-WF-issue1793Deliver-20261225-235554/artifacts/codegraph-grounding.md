# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-25T23:56Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
- access: mcp (`codegraph_status`)
- tokens: none

The files this plan changes are Markdown instruction texts, which codegraph does not index, plus one string constant in a test file. Grep and Read are therefore the evidence for every row below. This package replaces `TASK-WF-issue1793Deliver-20261225-231314` (regenerated after its first review).

## Resolved symbols

| Named in the source | Resolved to | How |
|---|---|---|
| command file | `src/superclaude/commands/auggie-review.md` (175 lines) | Read in full (earlier in this run), lines 68-71 and the `--focus` lines again |
| skill file | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (534 lines) | Read lines 44-52, 92-95, 166-177, 198-201; Grep for `--focus`, `30 files`, `Base ↔ Head`, `Content source` |
| warning block | skill lines 47-51 (heading line, blank, two bullets, blank), `## Output Contract` at line 52 | Read |
| Wave 1 warning line | skill line 176, "Emit `WARN` to the audit log when more than 30 files changed." | Read |
| header line that shows the base branch | skill line 304, `**Base ↔ Head**: <baseRef> ↔ <headRef>` | Grep |
| `FLOOR_SENTENCE` | `tests/commands/test_auggie_review_engine.py:1387`, used at line 1429 | Grep (first package) |
| ponytail review record | `.dev/issues/1793/ponytail-review-d3.md` | written by this session |
| requirements FR-3.1 to FR-3.5 | `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:452-470` | Read lines 462-466 again |
| FR-1.44 target | pull request 1723, head `bd5b3b0001359db7719bb613768b9965a6198d96` | `.dev/tasks/done/TASK-WF-designSpecR2-20261225-071622/artifacts/t16-live-run.md` |
| project copies | `.claude/commands/sc/auggie-review.md` and `.claude/skills/sc-auggie-review-protocol/SKILL.md`, sha256 equal to their sources at 23:55Z | `sha256sum` |

## Dependents

Test files under `tests/` that mention the command, the skill or the agent (Grep for `auggie-review`, `auggie_review`, `sc-auggie-review-protocol`): `tests/commands/test_auggie_review_engine.py`, `test_auggie_review_revagent.py`, `test_auggie_review_remediation_chain.py`, `test_impact_command.py`, `tests/skills/test_worker_contract.py`, `test_codegraph_adoption.py`, `test_model_alias_policy.py`, `tests/pr_submit/` (seven test files), `tests/identity/test_no_typed_names.py`, `tests/agents/` (two files), `tests/unit/test_cli_install.py`, `tests/core/test_how_we_work_routing_table.py`, `tests/cli/reflect/test_remediation_source_template.py`. The baseline command of the plan names all of them. Trial run at 23:54Z on the uncut texts: 5655 passed, 3 skipped, 6 xfailed, 0 failed, 101 s.

Trial cuts of the first package (`.dev/issues/1793/d3-probe.jsonl`, each cut alone, tests unedited): the command's `## MCP Integration`, `**Will:**`, `**Will Not:**` and `## Related Commands`, and the skill's warning block, each passed every test. No test file holds the words "more than 30", "30 files" or "WARN (proceed)" (Grep over `tests/`, only an unrelated fixture of another command matched nothing of these), so the changed Wave 1 line is pinned by no test. Not trialled: the Wave 1 line with the added words; Task 4 runs the baseline on it.

## Pre-check

Advisory check at 2026-12-26T00:03Z, by Grep and Read (the changed files are Markdown and one string constant; no new readiness check).

- Files: every file the plan names exists (16 input files resolved by the review snapshot, among them the two project copies, the requirements file, the ponytail record and the earlier live-run record).
- Tests: all 36 test names in Task 1 are defined (31 in `tests/commands/test_auggie_review_engine.py`, 2 in `test_auggie_review_remediation_chain.py`, 2 in `test_auggie_review_revagent.py`, 1 in `tests/skills/test_worker_contract.py`).
- Text the tasks change, in the source files: command headings `## MCP Integration` (line 77), `**Will:**` (149), `**Will Not:**` (159), `## Related Commands` (169) and the sentence `See "Boundaries → Will Not" below.` (line 20); skill lines 47 (`**WARN (proceed)** if:`), 94 ("Auggie call"), 176 (the Wave 1 warning line), 200 (the "Wave 3 uses the local floor" sentence) and 304 (`**Base ↔ Head**`); `FLOOR_SENTENCE` at `tests/commands/test_auggie_review_engine.py:1387`, used at 1429.
- Options the mode checks use exist in the command file: `--diff <base>...HEAD` (line 27), `--snapshot <path>` (28), `--report-dir` with `--unattended` (59, 139). `.dev/evidence/` is ignored by git (`.gitignore:94`).
- Dependents no task names: none found. The baseline command names every test file that reads the command, the skill or the agent.
- One fact for the local diff check of Task 7: `origin/integration` (44eb82f19) is now ahead of `HEAD` (44c4b70c1), so the branch point is `HEAD` and the diff holds the working tree changes only.

Count: 16 files, 36 tests and 12 text places checked; 0 missing.
