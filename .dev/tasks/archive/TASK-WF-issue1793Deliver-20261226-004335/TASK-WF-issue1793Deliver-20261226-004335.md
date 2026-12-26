---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1793Deliver-20261226-004335
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Simplify the instruction texts of /sc:auggie-review without changing behaviour (issue 1793, deliverable 3)

Source: ./source.md
Goal: The command file and the skill of `/sc:auggie-review` are shorter by items 1 to 5 of the ponytail review record `.dev/issues/1793/ponytail-review-d3.md` (item 4 in part, finding N1: a test forbids `--focus` in the size step), one sentence about codegraph names both readers (item 6), every test of deliverables 1 and 2 still passes, and a record shows that reviews before and after the cuts behave the same.

## Constraints

- Only three delivery files change: `src/superclaude/commands/auggie-review.md`, `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, and (Task 5 only) `tests/commands/test_auggie_review_engine.py`.
- No change to `src/superclaude/agents/auggie-reviewer.md`, to `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md`, `refs/severity-rubric.md` or `refs/remediation-handoff.md`, or to the `## Unattended mode` section of the command file.
- Items 7 to 23 of the review record are rejected and their text stays byte for byte.
- Item 4 is applied in part (finding N1): only the base-branch bullet is deleted, because `test_wave1_size_rules` forbids `--focus` in the size step. This departs from line 15 of `./source.md` (the Wave 1 line does not gain the words) and from item 4 as marked. The request for the coordinator's approval of this plan names the departure, and the plan is not carried out before the coordinator has accepted it.
- The baseline command, used unchanged wherever a task says "the baseline command": `uv run pytest tests/commands/test_auggie_review_engine.py tests/commands/test_auggie_review_revagent.py tests/commands/test_auggie_review_remediation_chain.py tests/commands/test_impact_command.py tests/skills/test_worker_contract.py tests/skills/test_codegraph_adoption.py tests/skills/test_model_alias_policy.py tests/pr_submit tests/identity/test_no_typed_names.py tests/agents tests/unit/test_cli_install.py tests/core/test_how_we_work_routing_table.py tests/cli/reflect/test_remediation_source_template.py -q`. It is the quick check and covers the tests that name the command, the skill or the agent (finding N4).
- The full run (finding N4): `uv run pytest -q`, once in Task 4 on items 1 to 5 before any test edit and once in Task 5 on the final text; the second is also the full run before the commit. The coordinator decided this on 2026-12-26 (message msg_469ff0cb9748), replacing its line "one full test run" for this deliverable only, with three conditions: the two runs go one after the other, never at the same time, and the coordinator is told before each one starts; between the two runs only the changes this plan names are made; if the first run fails on anything but the nine accepted tests, the worker stops and sends the failures to the coordinator before editing any test. A run takes about 76 minutes, so it runs in the background with its output in a log file under `.dev/issues/1793/`, kept out of git; the task record holds the summary line, the names of the failed tests and the sha256 of the log. A run passes when the log ends with the pytest summary line, that line shows no error, at least 53,000 tests passed, and every failed test is one of the nine. Any other failed test is rerun alone once, both results are recorded, and in every case the task stops and reports to the coordinator before any test file is edited.
- The nine accepted tests are session-settings tests that the owner accepted for all open work, until their repair merges ("Accept all open work", chat, 2026-12-25 21:43 UTC) (finding N4): `tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases`; in `tests/unit/test_ccsession_tiers.py`, `test_native_picker_uses_current_curated_rows` (six cases: ordinary, show-all, member-models, restricted, compact-override, individual), `test_colliding_tier_model_names_get_the_shims_suffixed_ids` and `test_show_all_window_map_names_the_ids_the_picker_shows`.
- No test file is edited by Tasks 1 to 4. The only test edit is the constant `FLOOR_SENTENCE` in Task 5.
- No task makes a commit, a push or a post. The worker commits after the run, in two commits. The first holds items 1 to 5 and must equal `./artifacts/t4-items-1-5.patch` (the state the baseline command and the full run passed on in Task 4, finding N4). From the repository root, naming that patch by its full path under the package folder, the worker puts the two old strings of `./artifacts/t5-note.md` back by exact replacement, confirms that `git diff -- src tests` is byte for byte that patch, stages the two delivery files by name and commits. Then the worker puts the two new strings back, confirms the three sha256 values of that note, and stages and makes the second commit, which holds item 6 with its test constant and states the reason (a test that pins only wording) (finding N3).
- A file under `./artifacts/` always means the `artifacts` folder of this plan's package, and a command that names one is run from the repository root with that full path (finding N3).
- A check that the delivery files are untouched is always `git status --short -- src tests` printing nothing. The plan folder under `.dev/tasks/` is staged by a standing rule and is never part of such a check.
- The project-copy rule, for every live review of Tasks 2, 6 and 7. The installed copies of the command and the skill under the home folder are older texts and are not the texts under test. Each run is started by its `/sc:auggie-review` line; the session then reads `.claude/commands/sc/auggie-review.md` and `.claude/skills/sc-auggie-review-protocol/SKILL.md` with the Read tool (and a file under that skill's `refs/` when the skill names one) and follows those texts only. No step of the installed copies that the project copies lack is carried out. The run's record holds the sha256 of both project files, the sha256 of their sources under `src/superclaude/` (the two pairs must be equal), and one quoted line with its line number that only that version of the text has.
- A line that holds `gh pr` or `gh api` stays byte for byte, and no new sentence uses those word pairs.
- No path under `src/superclaude/` is written into the command file or the skill as a place an agent must read.
- The auggie program is never installed, called or looked for. `superclaude install` is never run.
- No test calls a model. The live reviews of Tasks 2, 6 and 7 are the only model work; none uses a GLM model, and the second reviewer of the two deep runs is `sonnet` (`--revagent sonnet`), never the agent file's default `opus`.
- Every live review runs with `--no-post-pr` and `--no-remediation-offer` (or `--unattended`, which implies both).
- Generated records over 1000 lines stay out of git: review output stays under `.dev/reviews/` and `.dev/evidence/`, and the package holds only short records that name those paths.
- A task that cannot meet one of its acceptance criteria stops and reports to the coordinator. It never weakens the criterion and never edits a test to make it pass.

## Phase 1: Write down the boundary before any cut

## Task 1: Record the frozen behaviours, the sizes and the test baseline

Write `./artifacts/t1-frozen-behaviours.md` before any delivery file is changed. It holds four parts.

Part one, start state: the output of `git status --short -- src tests` (expected: nothing), then `make sync-dev` and `make verify-sync` (output saved as `./artifacts/t1-sync.log`), then the sha256 of `src/superclaude/commands/auggie-review.md`, `.claude/commands/sc/auggie-review.md`, `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and `.claude/skills/sc-auggie-review-protocol/SKILL.md`.

Part two, sizes before: the line counts of `src/superclaude/commands/auggie-review.md`, `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, `src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md` and `src/superclaude/agents/auggie-reviewer.md` (expected 175, 534, 89 and 91).

Part three, the frozen behaviours: the 17 behaviours of requirement FR-3.3 point 2 (`.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md` line 463) and, as an eighteenth row, evidence (from point 5 of `./source.md`). One row each, with at least one named test. Open each named test and confirm that it checks the behaviour of its row; when it does not, name another existing test that does. The starting list, all in `tests/commands/test_auggie_review_engine.py` unless another file is named:

- the four targets: `test_skill_required_input_and_output_contract`, `test_wave1_one_diff_command_per_mode`, `test_skill_local_diff_guards`, `test_skill_snapshot_guards`, `test_skill_head_gh_pr_commands_pass_repo`
- every stop message: `test_error_table_rows`, `test_wave1_size_rules`, and `test_error_handling_rows` in `tests/commands/test_auggie_review_revagent.py`
- content source per mode: `test_wave2_pull_request_content_from_numbered_copies_only`, `test_skill_pinned_commits`
- sizes and chunks: `test_wave1_size_bounds`, `test_wave1_chunks`
- the data rule in three places: `test_skill_data_rule_and_command_rules_before_wave0`, `test_prompts_data_rule_and_masking`, `test_agent_data_rule_and_reading_rule_for_numbered_copies`
- no reviewed text in shell commands: `test_wave2_searched_name_never_in_command_text`, `test_posting_path_rule`
- secrets: `test_wave3_secrets_check_audit_forms_and_lowering`
- the order of lead and agent, and an agent that never sees the lead's findings: `test_wave2_order_two_sources_and_no_lead_finding`
- checking of cited lines: `test_wave3_match_rule_and_step_name`, `test_wave3_pull_request_lines_checked_in_numbered_copies`
- the added header lines and the output contract fields: `test_wave3_report_header`, `test_skill_required_input_and_output_contract`
- missing search and codegraph fallbacks: `test_wave2_depth_rows_and_search_rules`, `test_codegraph_fallback_covers_every_state`, `test_codegraph_two_conditions_in_skill_and_agent`
- the outcome table: `test_wave3_outcome_table`
- posting limits: `test_posting_step`
- worker mode: `test_command_unattended_section_keeps_every_line`, and `test_unattended_section_content` for `auggie-review` in `tests/skills/test_worker_contract.py`
- the repair chain: `test_chain_order` and `test_dispatch_literals` in `tests/commands/test_auggie_review_remediation_chain.py`
- `--revagent`: `test_skill_revagent_step_first_and_messages_unchanged`, and `test_validation_precedes_env_check_and_is_depth_independent` in `tests/commands/test_auggie_review_revagent.py`
- the grading tables: `test_rubric_keeps_its_line_count_and_every_table_row`
- evidence (eighteenth row): `test_skill_evidence_folder`, `test_copy_block_writes_flat_numbered_copies`

Part four, the baseline: run the baseline command of the Constraints and save the output as `./artifacts/t1-baseline-test.log`.

Acceptance criteria:
- `./artifacts/t1-frozen-behaviours.md` exists and was written before any change to a delivery file: it holds the output of `git status --short -- src tests`, which is empty.
- `make sync-dev` and `make verify-sync` exited 0 (`./artifacts/t1-sync.log`), and the record shows that the sha256 of each project copy equals the sha256 of its source file.
- The record holds the four line counts.
- The record has 18 rows: the 17 behaviours of FR-3.3 point 2 and the evidence row. Every row names at least one test that exists and passes in `./artifacts/t1-baseline-test.log`. A row for which no passing test can be named is not accepted: the task stops there, no delivery file is changed, and the row is reported to the coordinator.
- `./artifacts/t1-baseline-test.log` ends with zero failed tests.

## Task 2: Run the review before the cuts

Depends on: Task 1

Run one live review of the target of requirement FR-1.44, pull request 1723 of `IronbellyOrg/IronClaude` (merged; head `bd5b3b0001359db7719bb613768b9965a6198d96`; 2,051 counted lines in 11 files, 2 chunks in the run of deliverable 1), with the texts as they are before the cuts.

First write the estimate into `./artifacts/t2-before-run.md`: target, expected chunk count 2, and expected size taken from the measured run of deliverable 1 (`.dev/tasks/done/TASK-WF-designSpecR2-20261225-071622/artifacts/t16-live-run.md`: two reviewer runs, about 375,000 input tokens read new, about 14 minutes). Say beside the figure that it was measured with second reviewers served by an Opus model, while this run uses `sonnet`.

Then run `/sc:auggie-review 1723 --depth deep --revagent sonnet --no-post-pr --no-remediation-offer` once, under the project-copy rule of the Constraints. The marker lines for this run, quoted with their line numbers from the project copies: line 79 of `.claude/commands/sc/auggie-review.md` (the bullet that starts `- **litellm (Augment code search)**`) and line 200 of `.claude/skills/sc-auggie-review-protocol/SKILL.md`, the sentence "Any state other than `fresh` only means Wave 3 uses the local floor of Grep, Glob and Read." (finding N2).

Record in the same file: the output folder under `.dev/reviews/`, the status, the header lines of `REVIEW.md` word for word (the line that starts `**Base ↔ Head**` included), the finding counts by severity, the number of dropped findings, each Critical and High finding with its file and line, and whether every cited line matched its numbered copy.

Acceptance criteria:
- `./artifacts/t2-before-run.md` holds the estimate written before the run (with the note on the reviewer model), the command as run, the path of the output folder, the header lines, the counts and the Critical and High list. When there is no Critical and no High finding, the record says "none" in plain words.
- Project copies followed: the record holds the output of `git status --short -- src tests` taken just before the run (empty), the four sha256 values (each project copy equal to its source, and equal to the values of Task 1), and the two marker lines with their line numbers.
- The record states which model served the second reviewer, read from the run's saved agent conversation, and it is not an Opus model.
- Nothing was posted to the pull request: the output contract's `pr_review_url` is empty.

## Phase 2: Shorten the command file

## Task 3: Remove the three repeated parts of the command file

Depends on: Task 2

Edit `src/superclaude/commands/auggie-review.md` only (items 1, 2 and 3 of `.dev/issues/1793/ponytail-review-d3.md`).

- Delete the section `## MCP Integration` (its heading, three bullets and blank lines). The section `## Tool Coordination` stays byte for byte.
- Under the heading `## Boundaries`, which stays, replace the `**Will:**` list and the `**Will Not:**` list (14 bullets) with one sentence: the limits of this command are the `## Will Do` and `## Will Not Do` lists of the `sc:auggie-review-protocol` skill, and the command never activates from conversational keywords.
- In the paragraph under `## Triggers` that starts "The trigger discipline exists because", delete only the last sentence `See "Boundaries → Will Not" below.`
- Delete the section `## Related Commands` (heading and five bullets).

Write the deletion inventory rows for these cuts into `./artifacts/t3-inventory.md`: for each deleted part, the text that stays and covers it, with file and section. Starting rows: `## MCP Integration` is covered by the command's `## Tool Coordination` and by Wave 1 step 8 and Wave 2 step 2 of the skill; the Will and Will Not lists by the skill's `## Will Do` and `## Will Not Do`, by Wave 0 step 3 of the skill (git working tree and `gh` login) and by the `--no-post-pr` row of `## Options`; `## Related Commands` by the `--remediation-offer` row of `## Options` and the `### Remediation chain` example. Read each covering text before writing its row; a deleted bullet that no remaining text covers is not deleted, and the row says so.

Acceptance criteria:
- `git status --short -- src tests` shows only `src/superclaude/commands/auggie-review.md` changed; its diff has deletions and at most two added lines; the headings `## Tool Coordination`, `## Examples`, `### Remediation chain`, `## Unattended mode` and `## Boundaries` are still present, and the `## Unattended mode` section is byte for byte the same (`git diff` shows no hunk inside it).
- `./artifacts/t3-inventory.md` has one row per deleted part, and each covering text it names is found by Grep in the named file after the edit.
- The baseline command passes with no test file edited; output saved as `./artifacts/t3-test.log`.
- Start state: none, launch path unchanged: src/superclaude/commands/auggie-review.md:70

## Phase 3: Shorten the skill

## Task 4: Remove the base-branch warning (item 4 in part, finding N1) and the stale word in the skill, and save the tested state of items 1 to 5

Depends on: Task 3

Edit `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` only (items 4, in part, and 5 of `.dev/issues/1793/ponytail-review-d3.md`). Two places change.

- In `## Required Input (STOP if missing)`, delete one line only: the bullet "The PR base branch is not the repo's default branch (mention in report header)". The line `**WARN (proceed)** if:`, the 30-files bullet with its `--focus` advice, the blank lines around them and the Wave 1 warning line stay byte for byte (finding N1).
- In Wave 0 step 1, change the words "Auggie call" to "search call". Nothing else in that step changes.

Write the rows into `./artifacts/t4-inventory.md`:
- The 30-file warning: not deleted (finding N1); the bullet and the Wave 1 line stay.
- The base-branch warning: covered by the header template of Wave 3, whose line `**Base ↔ Head**: <baseRef> ↔ <headRef>` writes the base branch into every report, whatever the branch is. The deleted bullet asked for no other header text, and the header lines have fixed forms.
- The word "Auggie call": a wording change, no rule deleted.

Then run `make sync-dev` and `make verify-sync`, run the baseline command and then the full run (finding N4), and save the tested state: `git diff -- src/superclaude/commands/auggie-review.md src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` written to `./artifacts/t4-items-1-5.patch`.

Acceptance criteria:
- `git diff` of `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` shows exactly two hunks: the removed base-branch bullet and the one changed word (finding N1).
- `./artifacts/t4-inventory.md` has the three rows, and Grep finds, in the skill after the edit, the line that starts `**Base ↔ Head**` and the unchanged Wave 1 line "Emit `WARN` to the audit log when more than 30 files changed." (finding N1).
- The baseline command passes; output saved as `./artifacts/t4-test.log`. `git status --short -- tests` prints nothing at that moment, so every test passed unedited on items 1 to 5. If a test fails, on the changed word or on anything else, the task stops and reports to the coordinator; no test is edited and no old word is put back on the worker's own decision.
- `make sync-dev` and `make verify-sync` exit 0; output saved as `./artifacts/t4-sync.log`.
- The full run passes on items 1 to 5 before any test file is edited; `./artifacts/t4-full-run.md` holds the summary line, the failed test names and the sha256 of the log (finding N4).
- `./artifacts/t4-items-1-5.patch` exists, was written after the baseline command and the full run passed (finding N4) and before any further edit, and `git diff -- src tests` at that moment is byte for byte the same as the file.
- Start state: none, launch path unchanged: src/superclaude/commands/auggie-review.md:70

## Phase 4: Make the codegraph sentence name both readers

## Task 5: Change the fallback sentence of Wave 1 step 8 and the test constant that pins it

Depends on: Task 4

This is item 6 of `.dev/issues/1793/ponytail-review-d3.md`, the wording follow-up of deliverable 2. In Wave 1 step 8 of `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, the sentence "Any state other than `fresh` only means Wave 3 uses the local floor of Grep, Glob and Read." becomes "Any state other than `fresh` only means the lead and the agent use the local floor of Grep, Glob and Read." The reason: the reviewer agent of Wave 2 also uses codegraph only when the state is `fresh` (`src/superclaude/agents/auggie-reviewer.md`, the Codegraph bullet of `## Reading rules`), and the `checkout_is_reviewed` paragraph of the skill already says "every codegraph use by the lead and the agent". In `tests/commands/test_auggie_review_engine.py`, change the constant `FLOOR_SENTENCE` to the new sentence and nothing else. The next sentence of the skill, about an empty answer never being reported as "no callers", stays byte for byte. Then run `make sync-dev` and `make verify-sync`. Write `./artifacts/t5-note.md` with the exact old and new string of each of the two edits (the skill sentence and the test constant), the reason for the message of the second commit, and the sha256 of the three delivery files on the final text (finding N3).

Acceptance criteria:
- `git diff tests/commands/test_auggie_review_engine.py` shows only the lines of the `FLOOR_SENTENCE` constant changed; no assertion is added, removed or weakened, and no other test file is changed (`git status --short -- tests` shows that one file).
- The new sentence appears exactly once in the skill and the old one no longer appears; Wave 2 and Wave 3 of the skill and the agent file are unchanged.
- The baseline command passes on the final text; output saved as `./artifacts/t5-test.log`.
- The full run passes on the final text; `./artifacts/t5-full-run.md` holds the summary line, the failed test names and the sha256 of the log (finding N4).
- `make sync-dev`, `make verify-sync` and `make lint` exit 0; output saved as `./artifacts/t5-sync.log`.
- `./artifacts/t5-note.md` holds the old and new strings of both edits and the three sha256 values, each equal to its file at that moment (finding N3).
- Start state: none, launch path unchanged: src/superclaude/commands/auggie-review.md:70

## Phase 5: Show that behaviour is the same after the cuts

## Task 6: Run the review after the cuts and compare the two runs

Depends on: Task 5

With the cut texts synced to `.claude/`, run the same command as Task 2 once more: `/sc:auggie-review 1723 --depth deep --revagent sonnet --no-post-pr --no-remediation-offer`, under the project-copy rule of the Constraints. The marker lines for this run, quoted with their line numbers from the project copies: the new sentence under `## Boundaries` of `.claude/commands/sc/auggie-review.md` and the sentence "Any state other than `fresh` only means the lead and the agent use the local floor of Grep, Glob and Read." of `.claude/skills/sc-auggie-review-protocol/SKILL.md`. Grep must find neither `## MCP Integration` in that command file nor "The PR base branch is not the repo's default branch" in that skill file (finding N1).

Record in `./artifacts/t6-after-run.md` the same facts as Task 2 recorded in `./artifacts/t2-before-run.md`, then a comparison table: header lines (same lines present, in the same order; values such as times and call counts may differ), the line that starts `**Base ↔ Head**` in both reports, status, chunk count, file count, findings by severity, dropped findings, and each Critical or High finding of the first run with whether it is present in the second. For a Critical or High finding that is in the first run and not in the second, write the reason (for example: the second run graded the same line Medium, with both texts quoted).

The record also says three things in plain words. Two reviews by a model never give the same list, so no equality of the Medium, Low or Nit lists is claimed. Both runs were led by the same session, so the lead of the second run had seen the first run and the uncut text; only the second reviewer was a fresh agent each time. And when the first run has no Critical and no High finding, the lost-finding check has nothing to compare, and the comparison rests on the header lines, the status, the counts and the cited lines.

Acceptance criteria:
- `./artifacts/t6-after-run.md` holds the command as run, the output folder, the header lines, the counts, the comparison table against `./artifacts/t2-before-run.md`, and the three plain statements above.
- Project copies followed: the record holds the four sha256 values (each project copy equal to its source; the command and skill values differ from those of Task 1), the two marker lines with their line numbers, and the two Grep results with no match.
- The same header line names appear in both reports; any difference is named and explained. The line that starts `**Base ↔ Head**` names the same base branch in both.
- In neither run is a kept finding cited at a line that does not match the reviewed commit; a dropped finding is recorded as dropped.
- Every Critical or High finding of the first run is either present in the second or has a written reason; with none in the first run, the record says so.
- The record states which model served the second reviewer, read from the run's saved agent conversation; it is not an Opus model and is the same model as in Task 2, or the difference is named as a second difference between the runs.
- Both runs reviewed the same pull request and head commit, read from both `audit.log` files.
- Nothing was posted: `pr_review_url` is empty in the second run too.

## Task 7: Check the URL target, the local diff target, the snapshot target and worker mode after the cuts

Depends on: Task 6

Before the first run, save the output of `git status --short` as `./artifacts/t7-status-before.txt`. Then three small live reviews with the cut texts, each under the project-copy rule of the Constraints (the same marker lines and Grep results as Task 6), none with a second reviewer.

- URL: `/sc:auggie-review https://github.com/IronbellyOrg/IronClaude/pull/1723 --depth quick --no-post-pr --no-remediation-offer`.
- Local diff: `/sc:auggie-review --diff origin/integration...HEAD --depth quick --no-post-pr --no-remediation-offer`. The skill reviews everything that differs from the branch point, staged files included. So the diff holds the three delivery files and also whatever is staged under `.dev/tasks/` (the plan folders and their records). The record lists the files of the saved diff. If the diff is over the size limit, the skill leaves `.dev/**` out and ends `partial`; the record says so.
- Snapshot in worker mode: make a fixture folder `.dev/evidence/d3-fixture/` (ignored by git) with one Python file of about 15 lines that holds one plain fault (a division by a length that can be zero). Copy the fixture text with line numbers into the record. Run `/sc:auggie-review --snapshot .dev/evidence/d3-fixture/ --depth quick --unattended --report-dir .dev/reviews/d3-worker-snapshot/`. Remove the fixture folder afterwards.

Record in `./artifacts/t7-modes.md`, for each run: the command, the output folder, the status, the `**Content source**` header line, the path of `audit.log`, the values of `degraded` and of the codegraph header line (which fallback was used, if any), and the project-copy facts. For the URL run: the pull request number and head commit read from `audit.log`. For the local diff run: the path of the saved diff in the evidence folder and its file list. For the worker run: the fields `worker_status`, `report_path`, `pr_review_url` and `remediation_offered` of `return-contract.yaml`.

Acceptance criteria:
- Every run wrote an `audit.log` that exists at the recorded path. A run without one fails this task.
- The URL run resolved to pull request 1723 and head commit `bd5b3b0001359db7719bb613768b9965a6198d96`, the same as the two runs by number, and its `pr_review_url` is empty.
- The local diff run ends with status `success` or `partial` with the reason; its evidence folder holds the saved diff; its report names the working tree against the branch point as content source. Its findings on the three delivery files (if any) cite lines that exist in those files; findings on files under `.dev/tasks/` are listed apart and are not part of this check.
- The snapshot run writes `.dev/reviews/d3-worker-snapshot/return-contract.yaml` with a `worker_status`, an empty `pr_review_url` and `remediation_offered: false`, and reports the planted fault at the line the fixture copy in the record shows.
- `./artifacts/t7-modes.md` holds every recorded fact above for the three runs and says plainly: all four target modes were run live after the cuts (number in Task 6; URL, local diff and snapshot here); the missing-search fallback was checked by the tests of Task 1 only, unless a run met it; and the codegraph fallback, the text that Task 5 changed, was checked by the tests of Task 1 and Task 5 only, unless a run met it (then the record names the run and the state).
- The fixture folder is gone. `git status --short` is saved as `./artifacts/t7-status-after.txt`, and every line that is in it and not in `./artifacts/t7-status-before.txt` lies under `.dev/reviews/`, `.dev/issues/1793/` or this package.

## Task 8: Write the deletion inventory, the sizes and the pull request text

Depends on: Task 7

Write `./artifacts/pr-body.md`, the text of the pull request, from the records of Tasks 1 to 7. It holds, in this order: what changed in plain words; the ponytail list with every item marked apply or reject and its one reason (all 23 items of `.dev/issues/1793/ponytail-review-d3.md`, the two pairs of requirement FR-3.2 named as such: the Will lists against the command's Boundaries, and the `--revagent` messages in the step and in the error table); the frozen behaviours with their tests (from `./artifacts/t1-frozen-behaviours.md`); the deletion inventory (from `./artifacts/t3-inventory.md` and `./artifacts/t4-inventory.md`), with the note that item 4 is applied in part, because a test forbids `--focus` in the size step, so the 30-file warning stays (finding N1); the test results of Tasks 1, 3, 4 and 5, the full runs included (finding N4); the comparison of the two runs (from `./artifacts/t6-after-run.md`) and the mode checks (from `./artifacts/t7-modes.md`); the line counts before and after for the four texts, taken with `wc -l`; the single line `Refs IronbellyOrg/IronClaude#1793`; and the closing line for Claude Code. The text states that the agent file and the prompts file are unchanged, that the first commit equals the tested state saved in `./artifacts/t4-items-1-5.patch`, and that the second commit changes one pinned sentence and its test constant, with the reason.

Acceptance criteria:
- `./artifacts/pr-body.md` exists and holds every part listed above; the line counts after the cuts equal `wc -l` of the four files at that moment, and the agent file and prompts file counts equal those of Task 1.
- Exactly one line names the issue, in the form `Refs IronbellyOrg/IronClaude#1793`; none of the words close, fix or resolve, in any form, stands next to the issue number.
- Every one of the 23 items has a mark and a reason, and every deletion has an inventory row.
- The text claims no result that the records of Tasks 1 to 7 do not hold: where a run ended `partial` or a check was not run, it says so.
