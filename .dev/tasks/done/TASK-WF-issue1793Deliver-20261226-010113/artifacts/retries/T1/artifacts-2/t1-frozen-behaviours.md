# Task 1: frozen behaviours, sizes and test baseline

Written on 2026-12-26 before any delivery file was changed. Head commit: `44c4b70c117275dcc4ac6f04061d1376a604f3ca`.

## Part one: start state

Output of `git status --short -- src tests` (taken at the start of this task, before anything else):

```text
```

It printed nothing: no delivery file is changed.

`make sync-dev` and `make verify-sync` both exited 0. Their output is `./artifacts/t1-sync.log` (line 10 `rc=0` for the sync, line 260 `rc=0` for the check, line 258 "All components in sync.").

| File | sha256 |
|---|---|
| `src/superclaude/commands/auggie-review.md` | `eeea934cc71566011b23bcc86d467f8d9560f1124bfdc8a46a1c577b27f22fa0` |
| `.claude/commands/sc/auggie-review.md` | `eeea934cc71566011b23bcc86d467f8d9560f1124bfdc8a46a1c577b27f22fa0` |
| `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` | `84d8b87891a88db606f9b16922dce72e47af29539d4328d6b4f2ea99341c635f` |
| `.claude/skills/sc-auggie-review-protocol/SKILL.md` | `84d8b87891a88db606f9b16922dce72e47af29539d4328d6b4f2ea99341c635f` |

Each project copy equals its source file.

## Part two: sizes before

| File | Lines (`wc -l`) |
|---|---|
| `src/superclaude/commands/auggie-review.md` | 175 |
| `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` | 534 |
| `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md` | 89 |
| `src/superclaude/agents/auggie-reviewer.md` | 91 |

## Part three: the frozen behaviours

Rows 1 to 17 are the behaviours of requirement FR-3.3 point 2 (`.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md` line 463). Row 18 is evidence, from point 5 of `./source.md`. I opened every named test and read what it asserts; the last column says what the test checks. Tests are in `tests/commands/test_auggie_review_engine.py` unless another file is named; the number after a test name is the line of its `def`.

| No | Behaviour | Named tests | What the tests check |
|---|---|---|---|
| 1 | The four targets (pull request number, pull request URL, local diff, snapshot) | `test_skill_required_input_and_output_contract` (283), `test_wave1_one_diff_command_per_mode` (300), `test_skill_local_diff_guards` (248), `test_skill_snapshot_guards` (256), `test_skill_head_gh_pr_commands_pass_repo` (201) | One diff command for a pull request and one for a local diff; the local diff guards (right-hand side must be `HEAD`, untracked files excluded); the snapshot guards (one file or one folder, no symbolic link out); in the part of the skill before Wave 1, every `gh pr <verb> <...>` command line passes `--repo` (the posting lines of Wave 4 are not read by this test), and the stop message for a pull request URL of another repository is in Wave 0. The URL target has no test of its own: it shares the pull request path and is covered by the repository-mismatch message of test 201. |
| 2 | Every stop message | `test_error_table_rows` (1104), `test_wave1_size_rules` (372), `test_error_handling_rows` (102 in `tests/commands/test_auggie_review_revagent.py`), `test_skill_head_gh_pr_commands_pass_repo` (201), `test_skill_pinned_commits` (211), `test_wave1_one_diff_command_per_mode` (300), `test_skill_local_diff_guards` (248), `test_skill_revagent_step_first_and_messages_unchanged` (191) | Seven named rows of the 15 rows of the error table and the size row with the "Diff too large" text (1104, 372); the two `--revagent` stop rows with their messages (102, 191); the other-repository message (201); the stop with status `failed` when a commit cannot be fetched (211) and when the head moves twice (300); for a local diff with a right-hand side other than `HEAD`, the lead-in words and `STOP:` (248). Not pinned by any test: the wording of that last stop message itself (the text after `STOP:` on line 113 of the skill) and the wording of the stops "not inside a git working tree" and "`gh` not logged in" (test 191 checks only that the two environment checks exist). No cut of this plan touches those lines. |
| 3 | Content source per mode | `test_wave2_pull_request_content_from_numbered_copies_only` (749), `test_skill_pinned_commits` (211), `test_wave1_one_diff_command_per_mode` (300), `test_wave3_report_header` (879) | A pull request is read from the numbered copies only, never from the checkout; the head and base commits are fetched by id and no checkout is made (749, 211). A local diff is read from the working tree (300, its line 310). The four fixed forms of the `**Content source**` header line, for a pull request, a working tree with and without uncommitted changes, and a snapshot (879, through the forms listed at line 787). |
| 4 | Sizes and chunks | `test_wave1_size_bounds` (368), `test_wave1_chunks` (388) | The size rows at each bound; chunk limits of 1500 counted lines, 256 KiB or 15 files, and that `--force` bypasses none of them. |
| 5 | The data rule in three places | `test_skill_data_rule_and_command_rules_before_wave0` (269), `test_prompts_data_rule_and_masking` (128), `test_agent_data_rule_and_reading_rule_for_numbered_copies` (1350) | The same data rule sentence in the skill (before Wave 0), in the prompts file and in the agent file. |
| 6 | No reviewed text in shell commands | `test_wave2_searched_name_never_in_command_text` (743), `test_posting_path_rule` (1008) | A searched name is never typed into command text; a path enters a command only when it matches the path pattern, in single quotes. |
| 7 | Secrets | `test_wave3_secrets_check_audit_forms_and_lowering` (928) | The token shapes, masking with `[REDACTED]`, and no posting with status `partial` when a secret shape remains. |
| 8 | The order of lead and agent, and an agent that never sees the lead's findings | `test_wave2_order_two_sources_and_no_lead_finding` (687) | The lead saves all its findings before the agent runs start, and the spawn passes no lead finding. |
| 9 | Checking of cited lines | `test_wave3_match_rule_and_step_name` (851), `test_wave3_pull_request_lines_checked_in_numbered_copies` (844) | The match rule, one logged correction, a drop on a tie or no match; pull request lines are checked in the numbered copy. |
| 10 | The added header lines and the output contract fields | `test_wave3_report_header` (879), `test_skill_required_input_and_output_contract` (283) | The eleven header labels in order (`**Base ↔ Head**` among them) with their fixed forms; the `degraded` and `status` rows of the output contract. |
| 11 | Missing search and codegraph fallbacks | `test_wave2_depth_rows_and_search_rules` (664), `test_codegraph_fallback_covers_every_state` (1474), `test_codegraph_two_conditions_in_skill_and_agent` (1470) | `search:absent` and `search:failed` with their retry rules; the codegraph fallback for every state, and the two codegraph conditions in the skill and the agent. |
| 12 | The outcome table | `test_wave3_outcome_table` (910) | One outcome table; each reason sits in exactly one status row. |
| 13 | Posting limits | `test_posting_step` (986) | The head is compared before both post commands; inline comments only for findings in the diff; a moved head posts only the summary. |
| 14 | Worker mode | `test_command_unattended_section_keeps_every_line` (1185), `test_unattended_section_content` for `auggie-review` (1822 in `tests/skills/test_worker_contract.py`) | The `## Unattended mode` section of the command by its checksum and its required content. |
| 15 | The repair chain | `test_chain_order` (70) and `test_dispatch_literals` (79), both in `tests/commands/test_auggie_review_remediation_chain.py` | The order of the chain steps on each surface and the literal dispatch texts of step 4. |
| 16 | `--revagent` | `test_skill_revagent_step_first_and_messages_unchanged` (191), `test_validation_precedes_env_check_and_is_depth_independent` (92 in `tests/commands/test_auggie_review_revagent.py`) | Validation is the first step, before the environment check, at every depth, with both messages. |
| 17 | The grading tables | `test_rubric_keeps_its_line_count_and_every_table_row` (1264) | The rubric file's line count and every table row. |
| 18 | Evidence | `test_skill_evidence_folder` (233), `test_copy_block_writes_flat_numbered_copies` (505) | The evidence folder under `.dev/evidence/` with its ignore file; the copy block writes flat numbered copies (run on a real temporary repository). |

## Part four: the baseline

The baseline command of the plan's Constraints was run exactly as written there, with nothing added. Output: `./artifacts/t1-baseline-test.log`. Its line 86 reads `5655 passed, 3 skipped, 6 xfailed, 1 warning in 254.91s (0:04:14)` and line 87 reads `rc=0`: zero failed tests.

The run was quiet (`-q`), so the log names no single passing test. Every test named in part three lies in a file the command ran in full, and the run had no failure and no error, so each named test passed.

`git status --short -- src tests` printed nothing after the run as well.
