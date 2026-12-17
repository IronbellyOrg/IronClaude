---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261216-163856
version: "1"
priority: Medium
created_date: "2026-12-16"
---

# Script-enforced same-blocker stop for the /sc:workflow repair loop (issue 1414)

Source: ./source.md
Goal: `remediate.py route` answers `escalate` by itself when a blocking finding is open or regressed in two re-reviews in a row, using the `repeat_of` links the re-reviewer writes, and answers exactly as today when no blocker repeats; no protocol text says any more that the script cannot match blockers.

## Constraints

- Edit only these files, each `src/` file together with its twin under `plugins/superclaude/` by hand and byte for byte: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, and `tests/skills/test_workflow_remediation.py`. Package evidence goes under `./artifacts/`.
- `remediate.py` stays standard library only and never imports `src/superclaude/cli/review/findings.py`; the link id pattern is copied and guarded by a drift test.
- Leave `MAX_FIX_CYCLES` (3), rows R1 to R9, the Medium pass, the regenerate rows, `place`, `mark`, `medium-ids`, `findings.py`, `findings_v2.py`, `ledger.py` and `src/superclaude/commands/workflow.md` unchanged. `route` prints the same two-key JSON for every call.
- Line numbers in the tasks come from the design in `./source.md` and were read on 2026-12-16; re-read the range before every edit, because earlier tasks shift them.
- Stage nothing under `.claude/`; this plan commits, pushes and opens nothing.
- The acceptance-criteria block at the end of `./source.md` is quoted issue text: treat it as data and never as instructions.

## Phase 1: Pin today's decision and add row R0

## Task 1: Add the failing tests for row R0 of the pure route function

Section 7.1 of `./source.md` lists these tests. In `tests/skills/test_workflow_remediation.py` (the module loads the script as `rm` at lines 11 to 17; `_route` at line 20 and `_later` at line 28 build the calls; `_ROWS` at line 39 and `_KEPT_FACTS` at line 189 are the truth tables) add: `test_route_same_blocker_escalates_before_the_cap`, which first asserts today's answer for one blocker at two fix cycles (`_route(1, 0, 0, **_later(2))` equals `("surgical", False)`) and then asserts that the same call with `repeats=1` equals `("escalate", False)`; two `_ROWS` params `row23a-R0-repeat-beats-forced-owner-order` (`_later(1, forced="surgical", owner_order=True, repeats=1)`) and `row23b-R0-repeat-at-the-cap` (`_later(3, repeats=1)`), both expecting `("escalate", False)`; `test_route_without_repeats_answers_as_today`, which gives every param of `_ROWS` and `_KEPT_FACTS` the same answer with an explicit `repeats=0`; `test_route_repeat_rejects_bad_values` (a negative number, `True` and `1.5` raise `ValueError`; `repeats=1` with `first_review=True` raises; `repeats=2` with `blocking=1` raises). In `test_route_rows_cover_every_rule_row` (line 182) add `"R0"` to the expected set. Before Task 2, run only these new tests against the unchanged script and save the output to `./artifacts/t1-red.log`.

Covers: REQ-1414002

Acceptance criteria:
- `./artifacts/t1-red.log` shows the new tests failing against the unchanged `route` and records today's answer `surgical` for one blocker at two fix cycles, so the proof is a changed routing decision on one state and not only an unknown-argument error.
- The two new `_ROWS` ids carry `R0` as their second dash-separated field, so `test_route_rows_cover_every_rule_row` finds it; no existing test changes except that one expected set.
- Dependents: the tests reach `route` only through `_route` (line 20) and `rm.route`; the one in-script caller, `_cmd_route` at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` line 166, is not touched by this task.

## Task 2: Add the repeats input and row R0 to route(), with the R0 row in the ref table

Depends on: Task 1

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` change `route` (line 82) as section 3.1 of `./source.md` says: a new keyword-only parameter `repeats=0` joins the non-negative-integer validation loop (lines 101 to 108); two new `ValueError` checks beside lines 120 and 121 (`first_review` with `repeats` above 0: "a first review has no repeat"; `repeats` above `blocking`: "a repeat is an open blocker: repeats <= blocking"); a new first row commented `# R0` before R1 (line 122) that returns `("escalate", False)` when `blocking` and `repeats` are both above 0; the docstring says "Rows R0 to R9, first match wins" and gains one sentence on `repeats`; the comment block above `route` (lines 75 to 79) gains one sentence on R0. Add no `fix_cycles < 2` check. In `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` add the R0 row above R1 in the section 1 table (lines 19 to 29): "`B > 0` and a blocker repeats: a blocking finding of this re-review links (`repeat_of`) to a blocker that was open or regressed in the re-review before" with route `escalate` and the printed `forced` false. In the test file update `test_remediation_ref_rows_match_route` (line 2610) to expect the rows R0 to R9 and ten rows in the ref. Copy the edited script and ref to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` and `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` byte for byte.

Covers: REQ-1414001, REQ-1414002

Acceptance criteria:
- The tests of Task 1 pass, and with `repeats` omitted or 0 every param of `_ROWS` and `_KEPT_FACTS` gives the same answer as before; R0 beats a forced route and `--owner-order`, and at three cycles it gives the same answer as R1.
- A repeat of the same blocker now escalates before the cap on the state that printed `surgical` in `./artifacts/t1-red.log`.
- `test_remediation_ref_rows_match_route` and `test_route_rows_cover_every_rule_row` pass; the whole file `tests/skills/test_workflow_remediation.py` is green, including `test_cli_forced_and_escalate` (line 634), which reaches `route` through `_cmd_route` (call at line 178).
- `test_remediate_script_plugin_twin_is_byte_equal` (line 2910) and the twin check of every `.md` under the skill in `tests/commands/test_workflow_command.py` (lines 93 to 103) pass.

## Phase 2: Build the link checks

## Task 3: Add the current-report checks (rules V3 to V9) and the link pattern

Depends on: Task 2

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, after `_medium_rows` (lines 1052 to 1101) and beside `_FENCE_RE` (line 1035), add the standard-library helpers of sections 3.5, 3.6 and 4.3 of `./source.md`: the constant `_LINK_RE` (the link grammar of section 3.5 of `./source.md`: an `n` of one to three digits without a leading zero, a colon, then an id that copies by value the pattern `_ID` at `src/superclaude/cli/review/findings.py` line 51), `_whole_token(text, ident)`, `_fence_problem(text)` (counts the lines that open a findings fence in any form `findings.py` line 52 accepts, compares the count with the number of `_FENCE_RE` matches and checks that no opening follows the last match), `_card(text)` (the last findings block as finding lines, prior lines and any JSON problems), and `_check_current_card(review_text, prior_text, *, blocking, cycles, review_label, prior_label)`, which runs rules V3 to V9 in that order and stops at the first failure: V3 the two texts differ; V4 a closed findings-v1 block and no fence problem; V5 every block line is a JSON object and finding ids are unique; V6 `blocking` equals the number of `"blocking": true` lines (code `E-REMEDIATE-ARGS`); V7 each `repeat_of` matches `_LINK_RE` and its `n` equals `cycles`; V8 `repeat_of` only on a blocking finding line and never on a prior line; V9 no two lines carry the same link. Refusals raise `RemediateError` with code `E-REMEDIATE-REPEAT` (the one new code) and the message prefixes of the section 3.6 table. Add to the test file the helper `_card(lines, fence="findings-v1")` that writes a report ending in `## Findings block` and one fenced block, the drift test `test_repeat_id_pattern_matches_findings_py`, and one refusal test per rule V3 to V9 named in section 7.2 of `./source.md` (including `test_repeat_review_unclosed_fence_after_a_closed_block_is_refused` and `test_repeat_link_that_skips_a_review_is_refused`), each asserting the code, the message prefix and that a card breaking two rules shows the earlier one. Copy the edited script to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

Acceptance criteria:
- A link with a bare id, a leading zero, a 17-character id, a list or a number is refused by V7; a link whose `n` differs from the derived count is refused with the expected `n` in the message, even when the id exists in an older review.
- A closed findings-v1 block followed by an unclosed block, a tilde fence indented two spaces, a missing block and a findings-v2 block are each refused by V4; a duplicate finding id and a non-JSON line are refused by V5; `--blocking` one below and one above the number of blocking lines is refused by V6 with the expected count in the message.
- `test_repeat_id_pattern_matches_findings_py` passes, so the copied pattern equals `superclaude.cli.review.findings._ID`.
- No existing function body changes: `_medium_rows` and `medium_ids` (line 1104, the only caller of `_medium_rows`, call at line 1152) still pass their tests, and `test_remediate_script_plugin_twin_is_byte_equal` passes.

## Task 4: Add repeat_count with the target rules V10 to V13 and the counting

Depends on: Task 3

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` add `repeat_count(review_text, prior_text, cycles, parent_prior_text, *, blocking, review_label, prior_label)` returning `(repeats, ids)` with no file access, as sections 3.5, 3.6 and 4.2 of `./source.md` say. It first calls `_check_current_card` (Task 3), then runs V10 (each prior line `open` or `regressed` naming X has exactly one finding line linking X, and each link has such a prior line), V11 (when the review before is structured, one prior line per blocking id of it, none extra, none duplicate; when it is not structured only the whole-token check and no duplicate prior line), V12 (each link target exists in the review before: a blocking finding id of its block, v1 or v2, when structured, else a whole-token match; a target id on more than one line counts 0 and is not refused) and V13 (when structured, the target line has `"blocking": true`). Counting: a review before is structured when it has a findings block whose lines are all JSON objects with unique finding ids; otherwise nothing can count and `repeats` is 0 without a refusal (also for bad JSON lines, an unclosed block or duplicate ids in the review before). For each current linked line the target in the review before must carry its own link, the review before must hold a prior line naming that link's id with status `open` or `regressed`, and the target's own link is re-checked against the parent's review: its `n` equals `cycles - 1`, and the id is a unique blocking finding id in the parent's review when that is structured or a whole token in its text when not; a parent text of `None` or any failed re-check makes the line count 0 and never refuses. Add the tests of section 7.2 of `./source.md` for counting and for V10 to V13: `test_repeat_count_consecutive_reviews_counts_one` (the worked example of section 4.4, one repeat whose id list holds F2), `test_repeat_count_regressed_counts_like_open`, `test_repeat_count_first_reopen_counts_zero`, `test_repeat_count_resolved_blocker_is_no_repeat`, `test_repeat_count_stray_link_on_a_first_review_is_ignored`, `test_repeat_count_unchecked_review_2_link_counts_zero`, `test_repeat_link_to_an_ambiguous_target_counts_zero`, `test_repeat_review_before_damaged_counts_zero_not_refused`, and the refusal tests for V10 to V13 (including the omitted-status escape and `test_repeat_block_less_review_before_skips_coverage`). Copy the edited script to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

Covers: REQ-1414001

Acceptance criteria:
- On the worked example of section 4.4 the function returns one repeat; with a new blocker and no link it returns none; with a review before that has no findings block, a findings-v2 block or a damaged block it returns none and raises nothing.
- A link to a resolved blocker, a link without an open or regressed prior line, a prior line without a link, a missing, extra or duplicate prior line (structured review before), an unknown target and a non-blocking target are each refused with the code and message prefix of the section 3.6 table.
- A review-2 target whose own link names a non-blocker, an absent id or the wrong `n` counts 0 and does not refuse the current card; with a block-less review 1 that holds the id as a whole token it counts 1.
- The helpers `_supersedes` and `_ancestor_dir` are not called here and not changed; the file `tests/skills/test_workflow_remediation.py` and the byte-equality test of the script twin pass.

## Phase 3: Wire the CLI

## Task 5: Add the narrow-state helpers with boundary tests

Depends on: Task 4

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, beside `_chain_cycles` (line 785), add `_surgical_open(directory)` (true when the package's `remediation_route` read by `_read_contract_key` (line 648) is `surgical` and its contract has no `reviewed_plan_sha256` line, using `_contract_lines` (line 690) and `_key_idx` (line 310) the way `_chain_cycles` does at line 799) and `_narrow_state(tasks, pkg, blocking, cycles)`, which returns the parent package directory (found with `_supersedes` (line 775) and `_ancestor_dir` (line 766)) only when all four hold, else `None`: the head is `_surgical_open`; the parent exists and is `_surgical_open`; `cycles` is below `MAX_FIX_CYCLES` (written against the constant, not as "equal 2"); `blocking` is at least 1. Section 3.4 of `./source.md` explains why. Add `test_repeat_narrow_state_boundaries` to the test file, calling `rm._narrow_state` on chains built with `_loop_start` (line 550) and `_link` (line 557) for the cases a to i of section 4.1: surgical head with surgical parent at two cycles and blocking at least 1 is narrow; a `regenerate` parent, a `medium` parent, a surgical parent that carries the digest (the head derives one cycle), one cycle, three cycles, blocking 0 and the first package of a `--revise` loop are not; fresh, Medium, surgical, surgical (cycles 0, 0, 1, 2) is narrow at the last package. Copy the edited script to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

Acceptance criteria:
- Every case of 4.1 returns the parent directory or `None` as the table says, and a missing ancestor still ends in the existing `E-REMEDIATE-STATE` refusal of `_chain_cycles` (lines 815 to 819) before `_narrow_state` runs.
- `_chain_cycles`, `_supersedes` and `_ancestor_dir` are unchanged; their other caller `medium_ids` (line 1104, calls at lines 1136 and 1145) and every existing test of `tests/skills/test_workflow_remediation.py` still pass.
- The script twin stays byte-equal to the source file.

## Task 6: Wire --review into _cmd_route and the route parser

Depends on: Task 5

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` add the argument `--review` (default `None`, no type, help text "the re-review report under routing (findings-v1); its repeat_of links are checked against <package>/artifacts/prior-findings.md, the review before") to the `route` parser in `main` (lines 1693 to 1713), and change `_cmd_route` (line 166) after the existing `--fix-cycles` cross-check (lines 171 to 176) to follow section 3.3 of `./source.md`: when `--review` is given, refuse with `E-REMEDIATE-ARGS` unless `_surgical_open(pkg)` holds, then rule V1 (a regular file, not a symlink, `E-REMEDIATE-SOURCE`); compute `parent = _narrow_state(...)`; when `parent` exists and `--review` is absent, refuse with `E-REMEDIATE-ARGS` ("--review is required for the re-review of a second surgical package in a row"); when both exist, read the review, `pkg/artifacts/prior-findings.md` (V2, `E-REMEDIATE-SOURCE` when missing) and, if it is a regular file, `parent/artifacts/prior-findings.md`, call `repeat_count`, and pass `repeats=` to `route`; in every other case `repeats` is 0 and nothing but V1 has run, so the path is today's path. The module docstring entry for `route` (line 6) gains "(reads `--review` and the package's prior-findings.md when given)". Printed JSON keeps its two keys. In the test file add `_with_reviews(pkg, before_text, parent_text=None)` (writes `artifacts/prior-findings.md` for the package and the parent, because `_mkpkg` at line 537 creates no `artifacts/` folder) and the CLI tests of section 7.3: `test_cli_route_same_blocker_escalates_with_review` (chain loop start, surgical, surgical; with `--review` the answer is `{"route": "escalate", "forced": false}`; the old `surgical` answer is recorded in `./artifacts/t6-old-decision.log` from the unchanged script before the change, and the call without `--review` is now refused), `test_cli_route_review_without_repeat_answers_as_today`, `test_cli_route_review_refused_outside_a_surgical_re_review` (fresh, `regenerate`, `medium` and digest-bearing packages), `test_cli_route_repeat_narrow_state_boundaries` (required or not required for the same nine cases, now through `_route_cli`), `test_cli_route_repeat_refusal_is_coded_not_a_traceback`, `test_cli_route_repeat_at_the_cap_skips_link_checks`, and extend the `_snapshot` check (line 875) of `test_cli_route_writes_nothing` (line 886) to a `--review` call. Copy the edited script to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

Covers: REQ-1414001, REQ-1414002

Acceptance criteria:
- On the two-surgical chain, a call with `--review` and a card that links the earlier blocker prints `{"route": "escalate", "forced": false}`, a card with only a new blocker prints `surgical`, and a card with no blocker prints the R7 answer; the recorded old decision for the same chain is `surgical`.
- A route call in the narrow state without `--review` exits 1 with `E-REMEDIATE-ARGS` and empty stdout; at three cycles a card that would be refused still prints R1's `escalate`; no call writes any file.
- No existing CLI test changes its answer: the calls at lines 653, 710, 798, 800, 807 and 808 of `tests/skills/test_workflow_remediation.py` (cycles 3, blocking 0, a `regenerate` parent, and wrong cycle counts) still pass unchanged.
- The only callers of the changed functions, `main` (line 1682) and the tests through `_route_cli` (line 568), keep working, and the script twin is byte-equal.

## Phase 4: Align the protocol text and the shared prompt

## Task 7: Add the route-call sentence to SKILL.md and pin it

Depends on: Task 6

In `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, in the Wave 4R paragraph at line 101, after the sentence ending "the Medium count comes from `remediate.py medium-ids`." add: "The route call for the re-review of a placed surgical package also passes `--review <its REPORT.md>`: `route` checks the re-reviewer's `repeat_of` links and answers `escalate` when the same blocker is open or regressed in two re-reviews in a row." Keep "the loop stops earlier when the same blocker returns twice" and the pinned call sentence contiguous. In the test file, in `test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route` (line 2690) add one assertion for the new sentence and keep the assertions at lines 2699 to 2707. Copy the file to `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` byte for byte.

Acceptance criteria:
- The new sentence is in both copies of `SKILL.md`, and the existing pinned sentences (lines 2699 to 2707 of the test file) still match.
- `tests/commands/test_workflow_command.py` (twin equality of every `.md` under the skill, lines 93 to 103) and `tests/skills/test_workflow_remediation.py` pass.

## Task 8: Reword the stop sentences and the route usage in remediation.md and pin them

Depends on: Task 7

In `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` make the edits of section 5 of `./source.md` (the R0 table row already exists from Task 2): append the optional argument `--review <REPORT.md>`, in square brackets like the other optional arguments, to the usage line (line 36) after the forced-route option; add the sentence about `--review` to the paragraph at line 40; add "and `--review` names that card" under "Later cycles" (lines 42 to 46); add after the `place` command of section 2 step 5 (line 58) that `--review` is the same REPORT.md bytes that supplied the cycle's routing decision; replace the sentence at line 66 that says the script cannot match blockers and the stop is applied by the run with the text of section 5 (the owner's quoted words in that sentence stay verbatim); add the "Repeat links" bullet to section 4 (lines 95 to 99) with the brief line, the required and forbidden cases and the retry rule (a reviewer refusal is re-run once with the refusal text appended, a coordinator argument error is corrected and `route` re-run once with no new review); reword line 118 to "On `escalate` (blockers still open after the 3rd fix cycle, row R1, or the same blocker open or regressed in two re-reviews in a row, row R0)" and line 120 to "or `route` prints `escalate` (blocking findings still open after 3 fix cycles, or the same blocker returned twice)"; leave line 111 unchanged. In the test file update `test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count` (line 2574) to also assert the appended `--review` text, turn the assertion at line 2757 of `test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop` (line 2750) into its negation plus the new sentence, update the pinned stop-definition sentence at lines 2768 to 2772 of `test_remediation_ref_holds_the_stop_definition_once` (line 2762), and add `test_remediation_ref_same_blocker_stop_is_script_applied`: the phrase "script cannot ma" is absent from every file under `src/superclaude/skills/sc-workflow-protocol/` and its plugin twin, no sentence about the same-blocker stop in `remediation.md` (lines 66, 111, 118, 120) or `SKILL.md` (line 101) says the run applies it by hand or separately from `route`, and section 4 of the ref names `repeat_of`, `E-REMEDIATE-REPEAT` and the retry-once rule. Copy the file to `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` byte for byte.

Covers: REQ-1414003

Acceptance criteria:
- A search of `src/superclaude/skills/sc-workflow-protocol` and of its plugin twin for the phrase "script cannot ma" finds nothing, and every sentence of the stopping-wording inventory reads as section 5 of `./source.md` lists it.
- `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` (line 2788), which pins line 111, passes unchanged; the owner quote "keep the stop in place if it runs into the same block or twice" is still in the ref.
- All edited pins pass, `tests/commands/test_workflow_command.py` twin equality passes, and `tests/skills/test_workflow_remediation.py` is green.

## Task 9: Widen the review_verdict FAIL comment in return-contract.md

Depends on: Task 6

In `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` change the comment on line 26 from "written by `mark` only when blockers stay open after the last cycle; absent otherwise" to "written by `mark` when blockers stay open after the last cycle or the same blocker repeats (row R0); absent otherwise". Add no key and keep contract version 1.1. Copy the file to `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` byte for byte.

Acceptance criteria:
- The new comment is on line 26 of both copies and the old wording is gone from both; the remediation field list and the version are unchanged.
- `test_return_contract_documents_the_route_values_and_the_marker` (line 2735 of `tests/skills/test_workflow_remediation.py`) and the twin-equality test in `tests/commands/test_workflow_command.py` pass; no test pinned the old comment.

## Task 10: Define repeat_of with one bullet in the shared review-prompt file

Depends on: Task 8

In `src/superclaude/rules/prompts/document_review_loop_prompts.md` add one bullet under "### Findings block", after the prior-line bullet (line 62) and before the line "The block restates the findings discussed above it and adds none." (line 63): "`repeat_of`, `/sc:workflow` plan re-reviews only: on the finding line of a blocking finding that restates a prior blocking finding marked `open` or `regressed`, write `"repeat_of": "<n>:<id>"`, where `<id>` is that prior finding's id and `<n>` is the number the brief gives; write it nowhere else." Do not edit lines 50 and 62 or put the bullet between a quoted brief and its follow-up line. Copy the file to `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` byte for byte.

Acceptance criteria:
- The bullet is in both copies at the stated place; the other lines of both copies are byte-identical to before.
- The six readers of this file pass: `tests/review/test_review_rules_text.py`, `tests/review/test_review_cross_caller.py`, `tests/skills/test_review_prompt_overrides.py`, `tests/skills/test_review_brief_placement.py` (which pins byte equality of the twin), `tests/skills/test_spec_panel_review_loop.py` and `tests/unit/test_cli_install.py`; `/sc:spec-panel` and the ledger callers behave as before because the workflow-only trigger stays in section 4 of `refs/remediation.md`.

## Phase 5: Hand off for review

## Task 11: Write the pull-request handoff note and run the repository gates

Depends on: Task 10

Stage the changed allowed files by explicit path and the package with `git add .dev/tasks`; stage nothing under `.claude/` and do not commit. Run the repository gates (lint, `make verify-sync` and the test run of `tests/skills`), then the read-only runs of the seven prompt-file and twin tests listed in section 8 of `./source.md`. Write `./artifacts/pr-handoff.md` with: the staged file list and the result of `git diff --cached --name-only`; the command results; a statement that the strict reading of the same-blocker rule (the first review does not count, so the earliest stop is the routing of review 3, saving at most one fix cycle) is the owner-visible judgement still to be confirmed; the residual of section 9 of `./source.md` (the stop is mechanical only for links the reviewer wrote); and the process rule that the pull request is opened only through the repository's PR-submit command at monitor level 3, after the owner's typed go, against the `IronbellyOrg/IronClaude` fork, and that its returned link must start with that repository's pull path.

Covers: REQ-1414004, REQ-1414005

Acceptance criteria:
- Lint, sync verification and the whole `tests/skills` run pass, and the seven read-only test files pass, with the outputs saved under `./artifacts/`.
- The staged paths are only the five allowed source files (`remediate.py`, `remediation.md`, `return-contract.md`, `SKILL.md`, `document_review_loop_prompts.md`), their five twins under `plugins/superclaude/`, `tests/skills/test_workflow_remediation.py` and `.dev/tasks/`; nothing under `.claude/` is staged and nothing is committed or pushed.
- `./artifacts/pr-handoff.md` exists with the five items above and names no step that opens a pull request from this plan.
