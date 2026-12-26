## In plain words

Background: this is the third and last part of the rework of `/sc:auggie-review` (the review command that reads a pull request, a local diff or a folder and reports findings with checked line numbers). The owner's words, as the coordinator passed them on (chat, 2026-12-25): "and finally have ponytail review auggie-review and simplify it as much as possible." This change removes repeated text from the command file and one warning line from the skill. The rules of the command stay, with one visible difference: on a pull request whose base branch is not the default branch, the report's `**Base ↔ Head**` line no longer carries a bracket note that says so; it still names the base branch.

What each answer does: Merge: the shorter texts go to the development branch. Do not merge: the texts stay as they are after part two, and nothing else changes.

Risks: the texts are instructions read by a model, so a cut can only be proven safe by tests of the text and by live runs. Both were done and are listed below, with what they do not cover.

## What changed

- `src/superclaude/commands/auggie-review.md` is 32 lines shorter (175 to 143). Three repeated parts are gone: the section `## MCP Integration` (the same tool facts stand in `## Tool Coordination` and in the skill), the two lists under `## Boundaries` (replaced by one sentence that points to the skill's `## Will Do` and `## Will Not Do` lists), and the section `## Related Commands` (the repair chain is already in the options table and in an example).
- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` is 1 line shorter (534 to 533). One warning line is gone: a pull request whose base is not the default branch was to be "mentioned in the report header". No step of the skill's waves spelled that out and the header template has no place for it, but the live run before the cuts did add a bracket note to the header for it, and the run after the cuts did not (see the comparison below). The header still shows the base branch in every report. One leftover word of the old tool is replaced ("Auggie call" is now "search call").
- One sentence of the skill about codegraph (the code index) now names both readers: "Any state other than `fresh` only means the lead and the agent use the local floor of Grep, Glob and Read." It named Wave 3 only. This is the wording follow-up of part two.
- `tests/commands/test_auggie_review_engine.py`: the constant `FLOOR_SENTENCE` holds the new wording of that sentence. No assertion is added, removed or weakened.
- Not changed: the agent file `src/superclaude/agents/auggie-reviewer.md`, the prompts file `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md`, `refs/severity-rubric.md`, `refs/remediation-handoff.md`, and the `## Unattended mode` section of the command file.

Two commits. The first holds items 1 to 5 of the Ponytail list and equals the tested state saved in `artifacts/t4-items-1-5.patch` of the plan package (the state the full test runs of Task 4 ran on, with no test file edited; the third of them, on the same bytes, had no failed test, and the first two had one failed test each, see "Not covered"). The second changes the one pinned sentence and its test constant. Reason for the second commit: the test pins only the wording of that sentence, so the sentence and the constant must change together; the behaviour the test checks (the sentence stands in Wave 1 step 8) is the same.

Records named below as `artifacts/<file>` are in the `artifacts` folder of the plan package of this change under `.dev/tasks/`. The Ponytail review record itself (`ponytail-review-d3.md`) is in the worker's issue folder and is not in git; its 23 items are listed here in full.

## The Ponytail list (23 items)

COMMAND is the command file, SKILL the skill file, PROMPTS the prompts file, AGENT the agent file. Line numbers in this table are those before the cuts.

| No | Item | Mark | Reason |
|---|---|---|---|
| 1 | COMMAND `## MCP Integration` tells the tool story a second time | apply | The same three facts stand in COMMAND `## Tool Coordination` and in SKILL Wave 1 and Wave 2 |
| 2 | COMMAND Will and Will Not lists repeat the SKILL lists (first pair of requirement FR-3.2: the Will lists against the command's Boundaries) | apply | Fourteen bullets say the same as the skill's lists and the options table; one pointer sentence replaces them; the heading `## Boundaries` stays because a test cuts the text at it |
| 3 | COMMAND `## Related Commands` repeats the repair chain | apply | The chain is in the `--remediation-offer` row and in the `### Remediation chain` example; the other two lines only say that two other commands exist |
| 4 | SKILL `**WARN (proceed)** if:` holds two warnings; the review record called the base-branch one a warning that no wave carries out | apply in part | Only the base-branch bullet is deleted. The 30-file bullet stays where it is, because the test `test_wave1_size_rules` forbids the `--focus` words in the size step, so the bullet cannot be folded into Wave 1. This is the one item applied in part (accepted by the coordinator, a coordinator decision: `artifacts/coordinator-decisions.md`, section 2). The record's claim was too strong: the live run before the cuts did act on the bullet (see the comparison below) |
| 5 | SKILL Wave 0 step 1 says "Auggie call" | apply | There is no such call since part one, only a search call |
| 6 | SKILL codegraph sentence names Wave 3 only | apply, in its own commit with its test | The reviewer agent of Wave 2 uses codegraph under the same condition; the test constant pins the old words |
| 7 | `--revagent` messages in three places: STOP list, Wave 0 step 1, error table (second pair of FR-3.2: the `--revagent` messages in the step and in the error table) | reject | `test_error_handling_rows` and `test_error_table_rows` fail without the table rows; step 1 is where the check runs; `--revagent` is a frozen behaviour |
| 8 | SKILL `## Will Do` and `## Will Not Do` | reject | Pinned by `test_will_lists_name_no_program` and `test_classification_table_has_no_stale_entries`; item 2 removes the other copy |
| 9 | SKILL `## Error Handling` table as a whole | reject | The one place with every stop message and fallback side by side; the test file cannot be loaded without it |
| 10 | SKILL `**STOP** if:` list | reject | Pinned by `test_skill_required_input_and_output_contract`; stop messages are frozen |
| 11 | SKILL Wave 4 step 4, Phases A to E, against `refs/remediation-handoff.md` | reject | Pinned by `test_chain_order[skill step 4]` and `test_dispatch_literals`; the repair chain is frozen |
| 12 | SKILL extended metadata comment | reject | Three tests read its `mcp-servers` line |
| 13 | SKILL `## Token Cost Profile`, the two "not measured" rows | reject | A test counts them, and they say honestly what was not measured |
| 14 | COMMAND `## Tool Coordination` | reject | Two tests pin it; it is the copy that stays in item 1 |
| 15 | COMMAND three plain examples | reject | Pinned by `test_command_examples_and_flow` |
| 16 | COMMAND `### Remediation chain` example | reject | Pinned by the chain tests; the repair chain is frozen |
| 17 | COMMAND `## Behavioral Flow` | reject | Pinned by two tests, among them the order "validate `--revagent` before the environment checks" |
| 18 | COMMAND `--revagent` options row | reject | The revagent test reads the row; `--revagent` is frozen |
| 19 | COMMAND cost sentence under Triggers | reject the deletion | It is the one line that says why the command is explicit only; only its pointer to the deleted list goes, with item 2 |
| 20 | The data rule in three places (SKILL, PROMPTS, AGENT) | reject | Frozen behaviour "the data rule in three places"; the agent never sees the skill text |
| 21 | AGENT `## Tools`, `## Does NOT` and `## Boundaries` overlap | reject | A change to the agent text needs the owner's yes again and breaks the fingerprint test; the saving would be about 6 lines |
| 22 | PROMPTS as a whole | reject, no finding | Each section is used once by Wave 2 and is not repeated in SKILL beyond the data rule of item 20 |
| 23 | COMMAND `argument-hint` lists five `--focus` values, the options row eight | reject for this change | A real mismatch, but the cure adds text and is not a simplification; it is on the follow-up list below |

## Frozen behaviours and their tests

Written down before the first cut (`artifacts/t1-frozen-behaviours.md`): the 17 behaviours of requirement FR-3.3 point 2 and, as row 18, evidence. Test files: E = `tests/commands/test_auggie_review_engine.py`, R = `tests/commands/test_auggie_review_revagent.py`, C = `tests/commands/test_auggie_review_remediation_chain.py`, W = `tests/skills/test_worker_contract.py`.

| No | Behaviour | Named tests |
|---|---|---|
| 1 | the four targets | E: `test_skill_required_input_and_output_contract`, `test_wave1_one_diff_command_per_mode`, `test_skill_local_diff_guards`, `test_skill_snapshot_guards`, `test_skill_head_gh_pr_commands_pass_repo` |
| 2 | every stop message | E: `test_error_table_rows`, `test_wave1_size_rules`, `test_skill_head_gh_pr_commands_pass_repo`, `test_skill_pinned_commits`, `test_wave1_one_diff_command_per_mode`, `test_skill_local_diff_guards`, `test_skill_revagent_step_first_and_messages_unchanged`, `test_wave1_file_count_rows_and_empty_diff`, `test_wave3_outcome_table`, `test_command_examples_and_flow`, `test_command_unattended_section_keeps_every_line`; R: `test_error_handling_rows`, `test_validation_precedes_env_check_and_is_depth_independent`; W: `test_classification_table_has_no_stale_entries`, `test_unattended_section_content` |
| 3 | content source per mode | E: `test_wave2_pull_request_content_from_numbered_copies_only`, `test_skill_pinned_commits`, `test_wave1_one_diff_command_per_mode`, `test_wave3_report_header` |
| 4 | sizes and chunks | E: `test_wave1_size_bounds`, `test_wave1_chunks` |
| 5 | the data rule in three places | E: `test_skill_data_rule_and_command_rules_before_wave0`, `test_prompts_data_rule_and_masking`, `test_agent_data_rule_and_reading_rule_for_numbered_copies` |
| 6 | no reviewed text in shell commands | E: `test_wave2_searched_name_never_in_command_text`, `test_posting_path_rule` |
| 7 | secrets | E: `test_wave3_secrets_check_audit_forms_and_lowering` |
| 8 | the order of lead and agent, and an agent that never sees the lead's findings | E: `test_wave2_order_two_sources_and_no_lead_finding` |
| 9 | checking of cited lines | E: `test_wave3_match_rule_and_step_name`, `test_wave3_pull_request_lines_checked_in_numbered_copies` |
| 10 | the added header lines and the output contract fields | E: `test_wave3_report_header`, `test_skill_required_input_and_output_contract` |
| 11 | missing search and codegraph fallbacks | E: `test_wave2_depth_rows_and_search_rules`, `test_codegraph_fallback_covers_every_state`, `test_codegraph_two_conditions_in_skill_and_agent` |
| 12 | the outcome table | E: `test_wave3_outcome_table` |
| 13 | posting limits | E: `test_posting_step` |
| 14 | worker mode | E: `test_command_unattended_section_keeps_every_line`; W: `test_unattended_section_content` |
| 15 | the repair chain | C: `test_chain_order`, `test_dispatch_literals` |
| 16 | `--revagent` | E: `test_skill_revagent_step_first_and_messages_unchanged`; R: `test_validation_precedes_env_check_and_is_depth_independent` |
| 17 | the grading tables | E: `test_rubric_keeps_its_line_count_and_every_table_row` |
| 18 | evidence | E: `test_skill_evidence_folder`, `test_copy_block_writes_flat_numbered_copies` |

These named tests, run by node id before any cut: 45 passed, none failed or skipped.

## Deletion inventory

From `artifacts/t3-inventory.md` (command file) and `artifacts/t4-inventory.md` (skill). Each covering text was read before its row was written. Line numbers are those after the cuts; skill parts are named by step and quoted words where the inventory was written before the skill lost its one line.

Command file, item 1: the section `## MCP Integration` (heading and three bullets).

| Deleted part | Text that stays and covers it |
|---|---|
| Bullet on Augment code search: background about pushed code; a result is a lead, never proof; a missing or failing search does not stop the review | COMMAND `## Tool Coordination` line 82; SKILL Wave 2 step 2 ("Tool not listed: record `search:absent` and make no call." and "A result is a lead about pushed code and never proof about the changed code.") |
| Bullet on codegraph: caller and definition cross-check of cited lines, only when the index is fresh and the checkout holds the reviewed version | COMMAND `## Tool Coordination` line 81; SKILL Wave 1 step 8 (the readiness check and the `checkout_is_reviewed` paragraph) |
| Bullet on the Read and Grep floor | COMMAND `## Tool Coordination` line 80; SKILL Wave 1 step 8 (the sentence on the local floor of Grep, Glob and Read) |

Command file, item 2: the `**Will:**` and `**Will Not:**` lists under `## Boundaries` (14 bullets, replaced by one sentence, line 143), and the pointer sentence in `## Triggers`.

| Deleted bullet | Text that stays and covers it |
|---|---|
| Will 1: a deep, evidence-based review by the session's own model | SKILL `## Will Do` ("Review with the session's own model") |
| Will 2: catch narrow bugs and architectural risks | SKILL `## Will Do` ("Catch narrow bugs **and** architectural/anti-pattern risks") |
| Will 3: auto-post the report to the pull request | SKILL `## Will Do` ("Post the markdown report to the PR automatically"); COMMAND `--post-pr` row |
| Will 4: inline comments for Critical and High findings | SKILL `## Will Do` ("Attach inline comments for Critical/High findings"); COMMAND `--post-pr` row |
| Will 5: validate every file:line citation | SKILL `## Will Do` ("Validate every finding's file:line before including it in the report") |
| Will 6: offer the repair chain, gated on the user's confirmation | SKILL `## Will Do` ("Offer a deterministic remediation chain"); COMMAND `--remediation-offer` row |
| Will 7: write the report, the findings files and the audit log; keep the raw diff and the copies in `.dev/evidence/` | COMMAND `--output-dir` row; SKILL `## Will Do` ("Persist the full audit") |
| Will Not 1: activate on conversational keywords | COMMAND `## Triggers` line 15 and the new sentence at line 143; SKILL `## Will Not Do` ("Activate from conversational keywords") |
| Will Not 2: modify code under review | SKILL `## Will Not Do` ("Modify code under review (advisory only)") |
| Will Not 3: approve, request changes or merge the pull request | SKILL `## Will Not Do` (strictly `--comment`); SKILL Wave 4 step 1 ("The human merges; the skill advises."), named in the new sentence |
| Will Not 4: run outside a git working tree or, for a pull request, without a logged-in `gh` | SKILL Wave 0 step 3 (both checks, each with its STOP); COMMAND `## Behavioral Flow` |
| Will Not 5: bypass the file:line validation step | SKILL `## Will Not Do` ("Include findings whose file:line cannot be validated against a real file") |
| Will Not 6: auto-trigger the repair chain | SKILL `## Will Not Do` ("Auto-trigger the remediation chain") |
| Will Not 7: post to a pull request when `--no-post-pr` is given | COMMAND `--no-post-pr` row ("Generate the report only; do not touch GitHub") |
| The sentence `See "Boundaries → Will Not" below.` in `## Triggers` | It pointed at the deleted list; the keyword rule it pointed to stays in the same section (line 15) |

Command file, item 3: the section `## Related Commands` (heading and five bullets).

| Deleted bullet | Text that stays and covers it |
|---|---|
| `/sc:design` (first step of the repair chain) | COMMAND `--remediation-offer` row; the `### Remediation chain` example |
| `/sc:reflect` (the two gates of the chain) | The same row and example |
| `/sc:workflow` and `/sc:implement` (the middle of the chain) | The same row and example |
| `/sc:adversarial` ("Complementary") | No text of the command or the skill covers this pointer. It states no behaviour of this command; the routing guide `HOW-WE-WORK.md` describes that command. The pointer is lost |
| `/sc:cleanup-audit` ("Complementary") | As the row above: a pointer only; the routing guide describes that command. The pointer is lost |

Skill, items 4 and 5.

| Part | What was done | Text that stays and covers it |
|---|---|---|
| The 30-file warning (item 4, first half) | Not deleted: the test `test_wave1_size_rules` forbids the `--focus` words in the size step, so the bullet cannot be folded into Wave 1 (finding N1 of the plan review) | The bullet stays byte for byte (SKILL line 49), and so does the Wave 1 line (SKILL line 175) |
| The base-branch warning (item 4, second half): "The PR base branch is not the repo's default branch (mention in report header)" | Deleted (one line) | The Wave 3 header template, `**Base ↔ Head**: <baseRef> ↔ <headRef>`, writes the base branch into every report, whatever the branch is |
| The words "Auggie call" in Wave 0 step 1 (item 5) | Changed to "search call" | A wording change; no rule is deleted |

## Test results

The baseline command is the quick check of the plan: thirteen test files and folders that name the command, the skill or the agent.

| When | What ran | Result |
|---|---|---|
| Task 1, before any cut | the baseline command | 5655 passed, exit 0 |
| Task 1, before any cut | the tests named in the frozen-behaviours table, by node id | 45 passed, exit 0 |
| Task 3, after the command file cuts | the baseline command | 5655 passed, exit 0 |
| Task 4, after the skill cuts (items 1 to 5) | the baseline command | 5655 passed, exit 0 |
| Task 4, items 1 to 5, no test file edited | three full runs of `uv run pytest -q` on the same bytes (the saved patch) | first: `1 failed, 54706 passed, 93 skipped, 10 xfailed`, exit 1; second, made after the final review: `1 failed, 54706 passed, 93 skipped, 10 xfailed`, exit 1, a different test; third: `54707 passed, 93 skipped, 10 xfailed`, exit 0, no failed test (see "Not covered") |
| Task 5, final text | the baseline command; `make sync-dev`, `make verify-sync`, `make lint` | 5655 passed; all exit 0 |
| Task 5, final text | full run, `uv run pytest -q` (the run before the commit) | `54707 passed, 93 skipped, 10 xfailed`, exit 0, no failed test |

The four full runs went one after the other, never at the same time, on a tree that holds the repair of the nine session-settings tests (commit 704c96b49); none of those nine failed in any run. The first Task 4 run and the Task 5 run came first; between them only the sentence of item 6 and its test constant changed. For the second and third Task 4 runs the two old strings were put back, the working changes were compared byte for byte with the saved patch before and after each run, and the final text was restored afterwards with the same three sha256 values. The logs of the full runs are kept out of git; their sha256 values are in `artifacts/t4-full-run.md` and `artifacts/t5-full-run.md`.

## Two live reviews, before and after the cuts

The same command was run on the same merged pull request (number 1723 of this repository, head commit `bd5b3b0001359db7719bb613768b9965a6198d96`) with the uncut texts and with the cut texts: deep review, second reviewer on `sonnet`, nothing posted (`artifacts/t2-before-run.md`, `artifacts/t6-after-run.md`).

| Fact | Before the cuts | After the cuts |
|---|---|---|
| Header line names, in order | eleven lines | the same eleven, in the same order |
| The line that starts `**Base ↔ Head**` | `integration ↔ clayphi/issue-1631 (the base branch is not the repository's default branch, master)` | `integration ↔ clayphi/issue-1631` |
| Status | `success` | `success` |
| Chunks, files, counted lines | 2, 11, 2051 | 2, 11, 2051 |
| Findings by severity | Critical 0, High 0, Medium 1, Low 13, Nit 1 | Critical 0, High 0, Medium 2, Low 12, Nit 2 |
| Dropped findings | 0 | 0 |
| Kept findings cited at a line that does not match | none (18 of 18) | none (21 of 21) |
| Second reviewer model | `claude-sonnet-5-6` | `claude-sonnet-5-6` |
| `pr_review_url` | empty | empty |

The one change of report text that follows from the cuts is the bracket note on the `**Base ↔ Head**` line: the deleted warning asked for it, and both lines name the same base branch. This is a small change of what the command prints, not only of its instruction text.

The check of cited lines was done in part during the run after the cuts: for 8 of the 21 raw findings (those on the test file of the reviewed change) the lead did not read the numbered copy again at the line-check step and relied on its earlier read of that copy. The check for those 8 was made up after the run (one search that printed the cited lines, the first two lines of a nine-line excerpt among them; the two reviewers of that task record confirmed the rest), and every excerpt matches. The row "none (21 of 21)" rests on that. The run before the cuts lists 21 departures of its own in `artifacts/t2-before-run.md`, the run after 14 in `artifacts/t6-after-run.md`. Three plain statements from the record: two reviews by a model never give the same list, so no equality of the Medium, Low or Nit lists is claimed (they differ); both runs were led by the same session, so only the second reviewer was a fresh agent each time; and the first run has no Critical and no High finding, so the lost-finding check had nothing to compare, and the comparison rests on the header lines, the status, the counts and the cited lines.

## Mode checks after the cuts

Three small live reviews with the cut texts, quick depth, no second reviewer, nothing posted (`artifacts/t7-modes.md`).

| Target | Result |
|---|---|
| Pull request by URL | Status `success`; resolved to pull request 1723 and the same head commit as the two runs by number; `audit.log` written; `pr_review_url` empty |
| Local diff (`--diff origin/integration...HEAD`) | Status `partial`, with the reason: the change is 7950 counted lines, over 5000, so the size step left `.dev/**` out (106 files) and reviewed the 45 lines of the three delivery files. The report names the working tree as content source; the saved diff is in the evidence folder; `audit.log` written. One Low finding, on the command file, at a line that exists (see the follow-up list) |
| Snapshot in worker mode (`--unattended --report-dir`) | Status `success`; `return-contract.yaml` written with `worker_status: succeeded`, an empty `pr_review_url` and `remediation_offered: false`; the planted fault of the fixture (a division by a length that can be zero) is reported at its line. The fixture folder was removed afterwards |

All four target modes were run live after the cuts: the pull request number in the deep run above, and the URL, the local diff and the snapshot here.

Steps of these three runs that were shortened or done late, from the record's list of 12 departures: the dependents step of the URL run and the local diff run looked up only the YAML files among the first 30 changed files; each `audit.log` was written once at the end of its run, not opened at the start; and the worker-mode rules file was read to line 171 of 571.

## Line counts

`wc -l` of the four texts, before (Task 1) and after:

| File | Before | After |
|---|---|---|
| `src/superclaude/commands/auggie-review.md` | 175 | 143 |
| `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` | 534 | 533 |
| `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md` | 89 | 89 |
| `src/superclaude/agents/auggie-reviewer.md` | 91 | 91 |
| Total | 889 | 856 |

The Ponytail record estimated 33 lines; the result is 33 (32 in the command file, 1 in the skill).

## Not covered

- The first full run had one failed test, `tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[heredoc-git-words-64KB]` (slowest run 4.963 s against a limit of 3.5 s). It is a timing test of a hook and reads neither delivery file. Run alone right after, it passed (`1 passed`, with the machine's load average at 22). The coordinator accepted it as a load failure (a coordinator decision, not a ruling of the owner). It passed in every later full run. The final review of the plan package did not take that acceptance as meeting the criterion, so the full run was repeated on the same bytes. The second Task 4 run had one other failed test, `tests/hooks/test_launch_job_identity.py::test_the_relative_home_test_leaves_the_repository_root_clean`: the nested `uv run pytest` it starts did not end within its limit of 120 seconds, in the run and in one rerun alone right after; minutes later the same test passed alone twice in about 1 second, in the worker's session and in the coordinator's. Its file does not name this command. The third Task 4 run had no failed test. Why the nested start was slow at that moment was not found.
- The missing-search fallback and the codegraph fallback were checked by tests only (the tests of Task 1, and for the codegraph sentence the changed constant of Task 5). No live run met either: the search tool answered every call, and the index was `fresh` in every run of the mode checks.
- The same session led every live run and wrote the records, so the lead passes are not an independent check of the cut texts. Each record lists its own departures from the skill text (14 for the deep run after the cuts, 12 for the three mode checks). In the deep run after the cuts, the check of cited lines for 8 of the 21 raw findings was not done at its step and was made up after the run (see the comparison above).
- For the mode checks, the two searches that show the deleted texts are absent from the project copies were made after the three runs, not before the first; the file hashes were the same before and after.
- Tests hold the stop messages by wording in many places, not in all. The frozen-behaviours record (`artifacts/t1-frozen-behaviours.md`, part three, row 2) lists per stop which wordings a test holds and which not. The stop when `sc:workflow` is unavailable has no named test. For the worker-mode refusal, `test_command_unattended_section_keeps_every_line` holds the wording byte for byte, through a sha256 of the whole `## Unattended mode` section of the command file; that record's row lists it under "not held" only because a text search did not find the phrases in the tests. For other stops (target cannot be resolved, not in a git working tree, `gh` not logged in, another repository, a commit that cannot be fetched, a right-hand side other than `HEAD`, the size stop, `--revagent`) some wordings are held and others are not. Of the stop wordings without a test, this change deleted one: the command's Will Not bullet on running outside a git working tree or without a logged-in `gh`; the skill's Wave 0 step 3 still holds both checks.
- Of the nine output contract fields, the tests named for row 10 hold `status` and `degraded` by name; the other seven field names are not in those tests. The table was not changed.
- The plan review: reviewers and calibrators ran on Sonnet 5.6 and one seat on gpt-6.1-sol. The check that the plan reviser touched only its own copy did not cover submodules, because the worker's launch guard refuses that command. The second review report got its findings block appended after publication, so the hash stored in that review's manifest is of the earlier text. These three facts are the worker's own report to the coordinator before the plan was approved (`artifacts/coordinator-decisions.md`, sections 2 and 3); no task checked them again.

## Follow-up list (not part of this change)

- Item 23: the command's `argument-hint` lists five `--focus` values, the options row eight.
- From the local diff run: the command file now points to the skill's `## Will Not Do` list, and one line of that list ("Run on diffs > 5000 lines without `--force`") no longer matches the size step of Wave 1, which leaves `.dev/**` out and reviews the rest. That line belongs to rejected item 8 and was not changed.

Refs IronbellyOrg/IronClaude#1793 (deliverable 3)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
