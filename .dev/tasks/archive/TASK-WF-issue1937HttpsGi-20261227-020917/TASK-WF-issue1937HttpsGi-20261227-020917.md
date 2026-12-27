---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1937HttpsGi-20261227-020917
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Make the Medium findings of a full-panel plan review reach the Medium repair pass, and record the ones that cannot be read (issue 1937)

Source: ./source.md
Goal: A full-panel review report carries its findings in a block that `remediate.py medium-ids` already reads, `medium-ids` keeps two different findings that share a plan location and category and counts every finding and every report once, and the package contract records how many Medium findings could not be read.

## Constraints

- Edit only these files: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, their byte-identical twins under `plugins/superclaude/skills/sc-workflow-protocol/`, `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (the reflect skill has no twin), and `tests/skills/test_workflow_remediation.py`. Never edit a file under `.claude/` by hand: `make sync-dev` makes those copies.
- Design choice (the source allows two ways): the review report itself carries the findings block. The merged output of the debate step is not looked up, no `merged_output_path:` line is read, no copy of a card is saved with a package and no folder layout of a review is assumed. This removes findings N2, N3, N4 and N5 of the first review at their cause.
- `remediate.py` stays standard library only (no YAML parser).
- The routing rule is not changed: the function `route`, the cap of 3 fix cycles, the rule that Note findings are never repaired and the test for a blocking finding stay as they are. No task edits them. `test_issue_1454_keeps_blocking_categories_and_cap` and `test_route_r0_and_mark_fail_unchanged_after_issue_1454` pass with no edit.
- `medium-ids` still never prints a row of severity MINOR or a row with `blocking` true, and its output keeps exactly the four keys `medium`, `ids`, `stale` and `unreadable`.
- No text of an installed skill, ref or script tells an agent to read a `src/superclaude/` path.
- Tests come first. A test this plan calls "red first" is shown failing against the unchanged code before the code or text is changed. A test this plan calls a "pin" already passes and is added to hold existing behaviour; it is not shown failing.
- Test fixtures are made up in the test file. No file of a recorded review under `.dev/` is copied into `tests/`.
- The full test suite (`make test`) is not run by this plan: it needs the coordinator's word. Each task runs `uv run pytest tests/skills/test_workflow_remediation.py`.
- Words used below. "Report": a file named by `--review`, or a package's `artifacts/prior-findings.md`. "Source": one report in the list `medium_ids` builds (the `--review` files, then the package's file, then each ancestor's). "Findings block": a fenced block labelled `findings-v1` or `findings-v2`. "Key": what `_medium_rows` computes for a row (the anchor, else the plan citation's quote, else its path and first line). "Stated count": the `medium` value of `finding_counts` in the contract beside a report. "Full-panel review": a `/sc:reflect` run that reached Tier 2 under the `shadow` or `panel` engine (`panel` is the default engine).
- Known limits, accepted:
  - A finding that a later review reports again with a reworded claim counts as a second finding. At a first review there is only one source, so the route cannot change; later the Medium brief holds one more id, which the reviser repairs or rejects.
  - No program checks that a report carries its block. A full-panel report without one is counted by its stated count as today, and that count is now recorded in the contract (Task 3).
  - A Tier 1 report and a Tier 2 report of the `legacy` engine have no `findings-v2` lines and stay as today.
  - On the regenerate route the count for the review of the replaced plan is not recorded: that plan is archived and the new plan gets its own review.
  - (N2) After a Medium pass, an unreadable finding that two reviews both report is counted twice: nothing identifies it.

## Phase 1: Count each Medium finding once

## Task 1: Keep different findings, and read a repeated finding or report once

In `tests/skills/test_workflow_remediation.py` add and change tests, then change `_medium_rows` (line 1264) and the loop of `medium_ids` (lines 1759 to 1776) in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, and copy the script byte for byte to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

Today a row is dropped whenever its key and category were already kept (lines 1770 to 1773), so two different findings that cite the same first plan line lose one (recorded case: N16 dropped as a duplicate of N12). And a report given twice adds its unreadable count twice.

New rules:

- `_medium_rows` also returns the claim of each row: the `claim` value when it is a string, with every run of whitespace turned into one space and the ends stripped, otherwise the empty string. `medium_ids` is its only caller.
- Two rows are the same finding when their key, their category and their claim are equal. A row that is the same finding as a row already kept, from this source or an earlier one, is skipped. Every other Medium row is kept. This one definition is used inside a source and across sources; the position of a row plays no part.
- A row that is not skipped but whose id was already kept from the same source is not printed (so `ids` never holds one string twice) and counts as one line of that source that could not be read.
- A source whose bytes equal those of an earlier source in the list is skipped whole: it adds no row, no stated count and nothing to `unreadable`. It keeps its number `k`, so the numbers of the other sources do not change.

Existing tests: `test_medium_ids_findings_v2_keys_on_the_citation_when_it_has_no_quote` (line 2672, two rows that differ only by id and have the same claim count once) and `test_medium_ids_a_repeated_source_row_counts_once` (line 2485) pass with no edit. `test_medium_ids_same_anchor_and_category_collapse_different_categories_stay` (line 2464) is edited openly, because its older row and its latest row have different claims: the helper `_v1_line` (line 2324) gains an optional `claim` argument whose default is today's text, the older row of that test is given the claim of the latest row, and its expected output stays `["R1:F1", "R1:F2"]`.

Acceptance criteria:
- Red first: a new test builds a made-up full-panel report (findings in prose, then a last section `## Findings block` with one `findings-v2` block of 2 blocking rows, 10 MAJOR rows that are not blocking and 1 MINOR row; two of the Medium rows have different ids and claims, no anchor, no quote, the same plan path and first line and the same category) with a contract beside it that states 10 Medium findings. `medium-ids` prints the 10 Medium ids as `R1:<id>` in block order, `medium` 10 and `unreadable` 0. Before the change it prints 9 ids (evidence `./artifacts/t1-red.md`); after it the test passes (`./artifacts/t1-green.md`).
- Red first: the same report is saved by `place` (route `surgical`) as the new package's `artifacts/prior-findings.md`, and `medium-ids` for that package with a re-review report that has no open finding prints the same 10 ids as `R2:<id>`.
- Red first: two `findings-v1` rows with one shared anchor and category and different claims are both printed.
- Red first: an older source holds a row with the same key and category as a row of the latest report but a different claim: both are printed, the older one with its own `R<k>`.
- Red first: one block holds the same id on two rows with different keys: the id is printed once and, with no stated count, `unreadable` is 1.
- Red first: a report with no findings block whose contract states 2 Medium findings is passed twice: `unreadable` is 2 and `medium` is 2 (today 4).
- Red first: a package's `artifacts/prior-findings.md` has the same bytes as the `--review` report, neither has a findings block and both contracts state 2 Medium findings: `unreadable` is 2 (today 4).
- The edited test at line 2464 and the two unedited tests named above pass.
- `uv run pytest tests/skills/test_workflow_remediation.py` passes, including the test that compares the script with its twin (line 3155).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2417

## Task 2: Count what cannot be read without counting it twice

Depends on: Task 1

In `tests/skills/test_workflow_remediation.py` add tests beside `test_medium_ids_a_gap_between_the_stated_count_and_the_rows_is_unreadable` (line 2609), then change `_stated_medium` (line 1252) and lines 1766 to 1769 of `medium_ids` in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, and copy the script byte for byte to its twin.

Today a source with a findings block adds its unreadable lines and also the gap between its stated count and its rows, so one malformed Medium row is counted twice (9 stated, 8 readable and 1 malformed give 10). A line that is not JSON is counted although its severity is unknown. And `_stated_medium` reads the count only when the whole `finding_counts` mapping is on one line.

New rules, for a source that has a findings block:

- When its stated count is known, it adds the stated count minus the number of different ids among its readable Medium rows, never less than 0. Its lines that could not be read are not added on top: the stated count already covers a Medium row among them, and a malformed row of another grade is not a Medium finding.
- When no stated count is known, it adds the number of its lines that could not be read (the repeated ids of Task 1 included), as today.
- A source with no findings block is counted as today (its stated count, else 1).

`_stated_medium` also reads the block form: a line that is exactly `finding_counts:` followed by indented lines, one of which is `medium: <number>`; the search ends at the first line that is not indented. A contract with neither form gives no stated count, as today.

Acceptance criteria:
- Red first: a report states 9 Medium findings and its block holds 8 readable Medium rows and 1 line that is not JSON: `unreadable` is 1 and `medium` is 9 (today 2 and 10). Evidence `./artifacts/t2-red.md` and `./artifacts/t2-green.md`.
- Red first: a report states 2 Medium findings and its block holds those 2 rows and 1 line that is not JSON: `unreadable` is 0.
- Red first: a contract in the block form states 3 Medium findings and the block holds 2 rows: `unreadable` is 1 (today 0).
- Pin: a report with no contract beside it holds 2 readable rows and 1 line that is not JSON: `unreadable` is 1.
- Pin: a contract in the block form with no `medium` line gives the same output as no contract.
- `test_medium_ids_a_gap_between_the_stated_count_and_the_rows_is_unreadable`, `test_medium_ids_a_tier_1_report_without_a_block_reads_its_count_from_the_contract` (the single-reviewer case), `test_medium_ids_a_rewritten_anchor_is_stale_and_stays_in_ids` (the stale-anchor case) and `test_medium_ids_a_placed_package_without_prior_findings_is_unreadable_never_zero` pass with no edit.
- `uv run pytest tests/skills/test_workflow_remediation.py` passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2417

## Phase 2: Record what could not be read

## Task 3: Let mark write the count of unreadable Medium findings into the contract

Depends on: Task 2

Tests first in `tests/skills/test_workflow_remediation.py`, then `mark` (line 961 of `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, its options at lines 2383 to 2412) and the twin.

Add the option `--medium-unreadable <n>` to the `mark` subcommand, with the same argument type as `--fix-cycles` (`_count`, line 163), and a matching optional last argument `medium_unreadable=None` to the function `mark`, so the direct calls in the tests keep working.

- It writes the contract line `medium_unreadable: <n>` the way `mark` writes its other keys: the line of an existing key is replaced, otherwise the line is appended once. A value of 0 is written as 0.
- When `n` is 1 or more it also adds one item to the top-level `unresolved` list, through the existing `item` argument of `_contract_edit` (line 593): `Medium findings could not be read and were not repaired; their count is the value of medium_unreadable`. The item is not added when a line of the contract already holds that sentence. Every `unresolved` item that was there before stays, byte for byte. A value of 0 adds no item and removes none.
- The option may be the only option of a call and may be combined with every other form of the `mark` call. When the package has no contract yet, `mark` creates the minimal contract as today and then writes the key and the item.
- `place` is not changed: it writes a new contract without the key (lines 1195 to 1207), and each final package gets the key from the final `mark` call of its run.
- (N2) `medium-ids` gets the flag `--reviews-only` (`medium_ids(..., reviews_only=False)`): the sources are the `--review` reports alone, without any `artifacts/prior-findings.md`, and the output keeps its four keys. It counts the reviews made after a Medium pass, because the saved report of a placed package states the count given to `place`, which can be the combined count of several reports.

Acceptance criteria:
- Red first: `mark --package <dir> --review-digest --medium-unreadable 3` writes `medium_unreadable: 3` and the `unresolved` item into `return-contract.yaml`; a second call with 1 leaves exactly one `medium_unreadable` line, with the value 1, and the item once. Evidence `./artifacts/t3-red.md` and `./artifacts/t3-green.md`.
- Red first (N2), two reviews in sequence: the review before the pass gives `unreadable` 0; `place --route medium` saves it with a stated count higher than its readable Medium rows; the final review holds a line that is not JSON and has no stated count; `medium-ids --reviews-only --review <final review>` prints `unreadable` 1; `mark --medium-unreadable 1` (0 plus 1) records `medium_unreadable: 1` and the `unresolved` item.
- Red first, the case where nothing is readable: a report with no findings block states 2 Medium findings, `medium-ids` prints no id and `unreadable` 2, and `mark --review-digest --medium-unreadable 2` on a contract that already holds two `unresolved` items records `medium_unreadable: 2`, keeps both older items unchanged and adds the new item.
- Red first, one test per shape of a report that cannot be read in full, each passing the `unreadable` that `medium-ids` printed to `mark` and reading that number back from the contract: a report with no findings block; a report whose findings fence is never closed; a report whose block holds a line that is not JSON and no stated count.
- Red first: the item is added to a contract with no `unresolved` key, with `unresolved: []` and with an `unresolved:` block list, and each result holds the key `unresolved` once.
- Red first: `mark --package <dir> --medium-unreadable 2` alone is accepted and writes no `reviewed_plan_sha256`; `mark --review-fail --open-blockers F1 --fix-cycles 3 --review-digest --medium-unreadable 1` writes each of its keys once.
- Red first: `--medium-unreadable 0` writes `medium_unreadable: 0` and no item; a negative value and a value that is not a number are refused with exit code 2 and the contract is unchanged, byte for byte.
- Red first: on a package with no contract, `mark --medium-unreadable 2 --review-digest` creates the minimal contract with the key and the item.
- Pin: a `mark` call without the option writes no `medium_unreadable` line and leaves an existing one unchanged; `place` on top of a package whose contract holds `medium_unreadable: 2` writes a new contract without that line.
- `uv run pytest tests/skills/test_workflow_remediation.py` passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2383

## Phase 3: Make the full-panel report carry its findings

## Task 4: Require the findings block in the report of a full-panel review

Tests first in `tests/skills/test_workflow_remediation.py`, then `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` and step 5.1 of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (line 380).

Today the report template has no section for a findings block, so a full-panel report lists its findings in prose only and `medium-ids` counts all of its Medium findings as unreadable (recorded case: M8 to M17). The reader itself already reads a `findings-v2` block inside a report and inside the copy that `place` saves, so the gap is on the side that writes the report.

`refs/report-template.md`: add a section after the Recommendations section, and name it in the overview paragraph (line 5) as a section with a condition. The section says:

- When: every report of a run that reached Tier 2 under the `shadow` or `panel` engine, also when the report lists no finding (the block is then empty). A Tier 1 report and a report of the `legacy` engine carry no such block.
- Where: the last section of the report, under the exact heading `## Findings block`, holding exactly one fence labelled `findings-v2`. The report holds no other fence labelled `findings-v1` or `findings-v2`.
- What: one JSON line per finding the report lists after the drops of the evidence validator, and no other line. `id` is the id the report uses for that finding. The grade of the report decides two fields: a blocking finding has `blocking` true; a Medium finding has severity `MAJOR` and `blocking` false; a Note has severity `MINOR` and `blocking` false. The other fields (`category`, `lens`, `claim`, `refs`, `citations`) follow the line format of `refs/reviewer-spec.md` of the same skill. Every Medium line has a one-line `claim` and at least one citation with role `plan`, with the plan text copied as `quote` when the finding names a plan text.
- From where: when the merged output of the debate step holds a findings block, its lines are the starting point, changed to the ids and grades of the report; otherwise the lines are written from the findings of the report.
- Check: counted by the rule of `refs/reviewer-spec.md`, the lines of the block give the `finding_counts` of the run's `return-contract.yaml`.
- Why, in one sentence: the plan remediation of `/sc:workflow` reads the Medium findings from the last findings block of the report.
- One example fence labelled `findings-v2`, not nested inside another fence, with one blocking line, one Medium line and one Note line.

`SKILL.md` step 5.1: add one sentence. For a Tier 2 run under the `shadow` or `panel` engine, after the evidence validator has returned and before the publish step, the orchestrator writes the `## Findings block` section of `refs/report-template.md` as the last section of the draft. The sentence names no `src/superclaude/` path.

No check is added to the publish step (the source says "possibly ... the reflect report checks"): that step does not read the content of the draft today, and a report without the block is still counted and, with Task 3, recorded.

Acceptance criteria:
- Red first: a new test reads `refs/report-template.md` of the reflect skill and finds the section, its heading line `## Findings block`, the label `findings-v2`, the words that fix its place as the last section, and the three grade rules. Evidence `./artifacts/t4-red.md` and `./artifacts/t4-green.md`.
- Red first: a new test takes the example fence of that section from the template, puts it at the end of a made-up report and passes the report to `medium-ids`: exactly the id of the Medium line is printed, `unreadable` is 0.
- Red first: a new test finds `## Findings block` and `refs/report-template.md` in the step 5.1 paragraph of `src/superclaude/skills/sc-reflect-protocol/SKILL.md`.
- `grep -n 'src/superclaude' src/superclaude/skills/sc-reflect-protocol/refs/report-template.md src/superclaude/skills/sc-reflect-protocol/SKILL.md` shows no hit that this task added (compared with the commit before the task, evidence `./artifacts/t4-paths.md`) (N1).
- `uv run pytest tests/skills/test_workflow_remediation.py tests/cli/reflect tests/review/test_reflect_consumer_inventory.py tests/commands/test_plain_language_rule.py tests/unit/test_cli_install.py` passes (`./artifacts/t4-tests.md`).

## Phase 4: Say it in the workflow texts

## Task 5: Update the workflow texts, their twins and the count of contract fields

Depends on: Task 2, Task 3, Task 4

Tests first in `tests/skills/test_workflow_remediation.py`: add wording tests beside `test_remediation_ref_medium_route_and_briefs` (line 2870), each reading the skill folder and the twin folder (`_TWIN_DIR`, line 4135), and change `test_return_contract_documents_the_route_values_and_the_marker` for the new count of fields. Then edit the texts. Each edited file under `src/superclaude/skills/sc-workflow-protocol/` is copied byte for byte to `plugins/superclaude/skills/sc-workflow-protocol/`. Run `make sync-dev` afterwards.

`src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`:

- Section 1, the paragraph that describes `medium-ids` (line 41): add the rules of Task 1 and Task 2 in plain sentences (what the same finding is; a source with the same bytes as an earlier one is skipped and keeps its number; how a source with a stated count and one without are counted), and one sentence that the report of a full-panel review carries its own findings block and that a report without one is counted by its stated count.
- Section 2, line 69: the quoted sentence becomes "The eleven remediation fields are additive", so the quote matches `refs/return-contract.md`. No other word of that paragraph changes.
- Section 2a, step 3: replace "add one `unresolved` line per unreadable id" (an unreadable finding has no id to list) by a clause that the count of unreadable findings is recorded by the final `mark` call of section 6. Step 2 keeps its `unresolved` line that names the report.
- Section 4, the bullet on an incomplete final review (line 105): name the call for that stop, `REM mark --package <placed package dir> --medium-unreadable <n>`, without `--review-digest`.
- Section 6: add `medium_unreadable` to the keys `mark` writes and say what the option does (the key, and the `unresolved` item when the count is 1 or more). Add `--medium-unreadable <n>` to every form of the final `mark` call (the clean re-review, the call after a Medium pass, route `none`, and `escalate`). Say how `<n>` is found (N2):
  - No Medium pass was placed: the `unreadable` of `REM medium-ids --package <package under review> --review <the REPORT.md of its last review>`, run before the final `mark`, also when the run has not called `medium-ids` before.
  - A Medium pass was placed: the `unreadable` of the output that gave the pass its ids, plus the `unreadable` of one `REM medium-ids --package <dir> --reviews-only --review <report> [--review <report> ...]` call that names every complete review made after the pass (the final review and any later one). With no such review, the first number alone.
  - Only reviews and outputs of the current plan count, never those of a plan that was regenerated.

`src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`: add the line `medium_unreadable: <n>` with its writer and meaning after the `reviewed_plan_sha256` line (line 29), and change "The ten remediation fields are additive" (line 34) to eleven.

`src/superclaude/skills/sc-workflow-protocol/SKILL.md`: in Wave 4R, the sentence on the final `mark` call also names `--medium-unreadable <n>`, with `<n>` found as section 6 of `refs/remediation.md` says (N2). In Wave 5, add `medium_unreadable` to the contract lines that Wave 5 keeps, and say that Wave 5 keeps the `unresolved` item that `mark` added.

Acceptance criteria:
- Red first: the new wording tests find, in the skill folder and in the twin folder: in section 1 of `refs/remediation.md` the definition of the same finding and the skipped source; in section 2a no "per unreadable id"; in the incomplete final review bullet and in section 6 `--medium-unreadable`; in section 6 `--reviews-only` (N2). Evidence `./artifacts/t5-red.md` and `./artifacts/t5-green.md`.
- Red first: `test_return_contract_documents_the_route_values_and_the_marker` asserts "The eleven remediation fields are additive" and the `medium_unreadable` line in `refs/return-contract.md`, and a new assertion finds "The eleven remediation fields are additive" in `refs/remediation.md` and finds "ten remediation" in neither file.
- Red first: a new test finds `medium_unreadable` in the Wave 5 section and `--medium-unreadable` in the Wave 4R section of `src/superclaude/skills/sc-workflow-protocol/SKILL.md`.
- `git diff` shows no changed line in the routing table of section 1 (rows R0 to R9), in the fix cycle paragraph of section 2 or in line 3 of `refs/remediation.md` (evidence `./artifacts/t5-unchanged.md`).
- `diff -q` reports no difference between each edited file of the skill folder and its twin.
- `grep -rn 'src/superclaude' src/superclaude/skills/sc-workflow-protocol` shows no hit that this task added (compared with the commit before the task; evidence `./artifacts/t5-paths.md`).
- `uv run pytest tests/skills/test_workflow_remediation.py` passes (`./artifacts/t5-tests.md`).
- `make lint` and `make verify-sync` pass after `make sync-dev` (`./artifacts/t5-lint-sync.md`).

## After merge

- Task 4: the report of the first full-panel plan review run after the merged reflect skill is installed ends with the findings block, and `medium-ids` reads its Medium findings; why after merge: a session reads the reflect skill from the installed skill folder, which changes only when the merged branch is installed; runs: coordinator; check: `REM medium-ids --package <package dir> --review <that REPORT.md>`; expected: `unreadable` 0 and one id for each Medium finding the report lists
