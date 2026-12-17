# Codegraph grounding: TASK-WF-design-20261204-055333

## Run state

- index_state: fresh
- checked_at: 2026-12-04T05:54:53Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-773
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-773
- access: mcp (codegraph_status listed; lookup tools listed)
- tokens: none (the index lists 0 added, 0 modified, 0 removed; markdown and `.dev/` text are not indexed, so every Markdown target is read with Read and Grep)

## Resolved symbols

Existing symbols the plan reads and does not change (each located with `codegraph_search` or `codegraph_node` with `symbolsOnly:true`, then confirmed with Read of the range; rows are leads, the cited lines were read):

| Symbol | File:line | Used by the plan as |
|---|---|---|
| `MOVE_MUTATION` | `src/superclaude/cli/issue_pipeline/complete.py:162` | the exact mutation text the helper must send (drift test) |
| `ITEMS_QUERY`, `_items`, `_select`, `_REPO`, `_NODE_ID`, `PAGE_SIZE`, `PAGE_CAP`, `TIMEOUT_S` | `complete.py:139`, `:271`, `:307`, `:131`, `:133`, `:51`, `:52`, `:50` | the item query, paging, selection and id validation the helper repeats in stdlib form |
| `PROJECT_ITEMS_QUERY`, `REREAD_JQ`, `argv_reread` | `src/superclaude/cli/issue_watch/github.py:111`, `:82`, `:429` | the watcher's own Status and Pipeline field names and its approval projection |
| `APPROVAL_FIELD_NAME`, `APPROVAL_FIELD_VALUE`, `live_item` | `src/superclaude/cli/issue_watch/predicates.py:20`, `:23`, `:547` | the `Approved` and `Yes` words and the one-live-item rule |
| `PIPELINE_ARGS`, `STAGE_OF_STATUS`, `READY_STATUS`, `PROMPT_PATTERN`, `NO_STAGE_PROMPT_PATTERN`, `prompt_allowed`, `build_claim_prompt`, `MAX_ISSUE_NUMBER` | `src/superclaude/cli/issue_watch/launch.py:82`, `:55`, `:64`, `:33`, `:40`, `:48`, `:176`, `:30` | the level and Status words and the closed watcher prompt |
| `Defaults`, `load_defaults`, `BUILTIN_TRIGGER_LABEL`, `_MAX_BYTES`, `_NAME_MAX` | `src/superclaude/cli/issue_watch/defaults.py:50`, `:114`, `:29`, `:42`, `:46` | the defaults file shape (`projects`, `trigger_label`) the helper reads defensively |
| `PROJECTS_QUERY`, `_projects`, `SUBDIR`, `ensure_config` | `src/superclaude/cli/issue_watch/generate.py:49`, `:143`, `:43`, `:174` | the Project-resolution rule and the per-repo config location and keys |
| `argv_label_list`, `LABEL_LIMIT`, `ensure_trigger_label` | `src/superclaude/cli/issue_watch/repo_init.py:58`, `:29`, `:108` | the label list call and the 500-row rule |
| `main`, `parse_args`, `request` | `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:262`, `:245`, `:104` | the sibling script pattern (stdlib only, `main(argv) -> int`) |

New files have no symbols yet: `scripts/issue_prepare.py`, `refs/prepare.md`, `tests/skills/test_issue_prepare.py`.

## Dependents

The changed files are Markdown and tests, which the code graph does not index, so dependents come from Grep and Read (floor, normal evidence). Each row names a real dependent that a task must update or keep green.

| Changed file | Dependent that pins or mirrors it | What breaks if the task ignores it |
|---|---|---|
| `src/superclaude/commands/issue.md` | `tests/commands/test_issue_command.py`: `test_st3_version_is_1_1_0` (`:82`), `test_st1_options_table_lists_exactly_the_eight_flags` (`:86`), `test_frontmatter_fields` (`:69`), `test_stop_rules_come_before_activation` (`:191`), `test_st2_pipeline_and_submit_stop_rules_come_after_the_old_ones` (`:202`), `test_st3_will_not_names_what_the_command_never_runs_itself` (`:217`) | version bump and three new Options rows fail the version and "exactly the eight flags" tests until they are updated |
| `src/superclaude/commands/issue.md` | `tests/skills/test_issue_protocol.py:740` `test_st11_no_source_tree_path_in_the_command_file` | the command text must not contain `src/superclaude/` |
| `src/superclaude/commands/issue.md`, `SKILL.md` | `tests/skills/test_issue_protocol.py:1273-1293` (the `Write any issue field other than Complexity.` pins) and `:744` `test_skill_will_and_will_not_match_the_command_file` | the old Will Not line must stay word for word in both files |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md` | `tests/skills/test_issue_protocol.py:698` `test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones` (asserts exactly 3 yaml blocks and their keys in `## Return contract`) | the two new fields need a fourth block and an updated assertion |
| `SKILL.md`, `refs/claim.md`, `refs/create.md`, `refs/labels.md`, new `refs/prepare.md` | `tests/skills/test_worker_contract.py`: `WRITE_VERB_CLASSIFICATION` (rows at `:4008-4179` for these files), `test_every_write_verb_hit_is_classified` (`:4295`), `test_classification_table_has_no_stale_entries` (`:4299`); the audit roots are the skills, commands and agents folders (`:2801`) | a new or reworded line that names `gh api` or `gh pr` is unclassified or leaves a stale key |
| new `scripts/issue_prepare.py` | the same audit scans every file under the skills folder (`:2845-2862`) | a literal `gh api` or `gh pr` text in the script fails the audit; use argument lists |
| `src/superclaude/cli/**` (unchanged) | `tests/issue_watch/test_security_invariants.py:1133-1150` (`_WRITER_MODULES`) | stays green because the helper lives outside `cli/` |
| `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md` | `tests/docs/test_watcher_docs_wording.py:9-22` | neither file may contain the text "watcher always passes `--pipeline none`" |
| `docs/user-guide/commands.md` | the `/sc:issue` section at `:307-357` (syntax block, options table, examples) | the user guide would omit the new flags (found by Grep; the design's file table did not list it) |

## Pre-check

Advisory, read only, run after the gate and before the reflect call. Result: 17 tasks checked, 0 file or symbol failures, 2 dependents added to the plan that the design did not list.

- Files named by tasks all exist or are new by design: `complete.py`, `launch.py`, `github.py`, `predicates.py`, `generate.py`, `defaults.py`, `repo_init.py`, `scripts/clickup_claim.py`, `commands/issue.md`, `SKILL.md`, `refs/claim.md`, `refs/create.md`, `refs/labels.md`, `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py`, `tests/skills/test_worker_contract.py`, `tests/docs/test_watcher_docs_wording.py`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md`. New: `scripts/issue_prepare.py`, `refs/prepare.md`, `tests/skills/test_issue_prepare.py`.
- Line numbers cited in task bodies were read in this run: `complete.py:131,133,139-160,162-166,271-304,307-350,487-508`; `launch.py:30,48,55,82,176`; `github.py:82-87,111-129,429-439`; `predicates.py:20,23,547-550`; `generate.py:49-56`; `defaults.py:66-76`; `repo_init.py:100-103`; the test lines in the Dependents table.
- Dependents added beyond the design: `tests/commands/test_issue_command.py` pins (`version` 1.1.0 and "exactly the eight flags") in Task 8; the three-yaml-block return-contract pin in Task 14; `docs/user-guide/commands.md` in Task 17. The write-verb registry and `tests/docs/test_watcher_docs_wording.py` were in the design and have tasks (15, 16, 17).
- Checked and not affected: `tests/issue_watch/test_origin_parity.py` (reads `origin_repo.py` only), `tests/issue_pipeline/test_stage_steps.py` (names the scripts path in a command string), `tests/issue_watch/test_security_invariants.py:1133-1150` (scans `cli/` only), `src/superclaude/core/HOW-WE-WORK.md` (names `/sc:issue` without flags), the plugin mirror (no copy of the issue command or skill found), the `Makefile` (no issue-specific rule).
- Not covered by any task, on purpose: the live trial of design section 9.1 (needs the owner's separate go; Task 16 documents the procedure).
