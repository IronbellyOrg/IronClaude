# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-25T23:12Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
- access: mcp (`codegraph_status`)
- tokens: none

The files this plan changes are Markdown instruction texts, which codegraph does not index, plus one string constant in a test file. Grep and Read are therefore the evidence for every row below.

## Resolved symbols

| Named in the source | Resolved to | How |
|---|---|---|
| command file | `src/superclaude/commands/auggie-review.md` (175 lines) | Read in full |
| skill file | `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (534 lines) | Read lines 1-104, 196-209, 440-534 |
| `FLOOR_SENTENCE` | `tests/commands/test_auggie_review_engine.py:1387`, used at line 1429 | Grep |
| ponytail review record | `.dev/issues/1793/ponytail-review-d3.md` | written by this session |
| requirements FR-3.1 to FR-3.5 | `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:452-470` | Read |
| FR-1.44 target | pull request 1723, head `bd5b3b0001359db7719bb613768b9965a6198d96` | `.dev/tasks/done/TASK-WF-designSpecR2-20261225-071622/artifacts/t16-live-run.md` |

## Dependents

Tests that read the two changed texts (trial run `.dev/issues/1793/d3-probe.jsonl`, each cut alone, tests unedited):

| Cut | Tests that fail without the text | Result |
|---|---|---|
| command `## MCP Integration` | none | allowed |
| command `**Will:**` list | none | allowed |
| command `**Will Not:**` list | none | allowed |
| command `## Related Commands` | none | allowed |
| skill `**WARN (proceed)** if:` block | none | allowed |
| skill `## Will Do`, `## Will Not Do`, error table, STOP list, Phase bullets, metadata comment, cost table; command `## Tool Coordination`, examples, `## Behavioral Flow` | one to eight tests each | not cut |

Other readers of the two files: `tests/skills/test_worker_contract.py` (rows keyed by file and text, not by line number: the 4-line cut passed), `tests/skills/test_codegraph_adoption.py`, `tests/pr_submit/test_static_grep.py`, `tests/identity/test_no_typed_names.py`, `tests/agents/`. All pass at the baseline.

## Pre-check

Done 2026-12-25 about 23:20Z, by Grep and Read (the changed files are Markdown; no new readiness check).

- Files named by the 8 tasks: all exist (`src/superclaude/commands/auggie-review.md`, `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, `tests/commands/test_auggie_review_engine.py`, the two other review test files, `tests/skills/test_worker_contract.py`, `.dev/issues/1793/ponytail-review-d3.md`, the record of deliverable 1's live run). 0 missing.
- Test names in Task 1: all are present in the listing of the three review test files taken at 23:12Z, except `test_unattended_section_content`, which was seen as a failing test id of `tests/skills/test_worker_contract.py` in the trial run. Whether each test checks the behaviour of its row is confirmed by Task 1 itself.
- Text named for deletion: each heading and sentence was read at commit `44c4b70c1` (command lines 20, 77-81, 149-167, 169-175; skill lines 47-50, 94, 200).
- Dependents no task names: none found. The trial run removed each of the five cut parts alone and the listed test files passed unedited.
- Not checked here: the two list cuts of Task 3 together with the new sentence; Task 3's own test run covers it.
