---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-113032
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Issue 1665: three small corrections (rule 3 wording, region byte cap, stale test description)

Source: ./source.md
Goal: The workflow repair guide records that the repeated-blocker stop stays and that the handoff of issue 1454 rule 3 is dropped; a relay question region of exactly 262,144 bytes with no closing `---` line is accepted and one byte more is refused; the description at the top of the adapter test file matches its standard-input probe.

## Constraints

- The behaviour of `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` does not change: a repeated blocker still stops the loop (row R0 answers `escalate`) and a failed review still writes `review_verdict: FAIL`. That file is not edited.
- The tests that protect the stop stay and keep passing unchanged: `test_route_r0_and_mark_fail_unchanged_after_issue_1454`, `test_issue_1454_keeps_blocking_categories_and_cap` and `test_repeat_handoff_preconditions_hold` in `tests/skills/test_workflow_remediation.py`.
- The owner's words are quoted only as the closing comment on issue 1454 records them (https://github.com/IronbellyOrg/IronClaude/issues/1454#issuecomment-7978162261), and the guide says that the coordinator wrote that record. The owner's original chat was not read.
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` and `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` stay byte-identical.
- `MAX_RELAY_REGION_BYTES` keeps its value (256 * 1024) and a region over the limit is still reported as cut, so the caller still refuses the whole window.
- Nothing under `.claude/` is staged. `make sync-dev` may refresh the local development copy.
- Full test runs (`make test`) are not part of any task; each task runs only the focused tests it names.

## Phase 1: The guide records the decision to keep the stop

## Task 1: Replace the open-decision paragraph in both copies of remediation.md and update the tests that pin its wording

Covers: REQ-1665001, REQ-1665003

In `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, section 2, replace the one-line paragraph that starts `**Open owner decision (issue 1454, rule 3).**` (line 69 today) with this one-line paragraph, and make the identical edit in `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. No other line of either file changes and no line is added or removed, so the line digests pinned in `tests/skills/test_issue_worker_agents.py` stay valid.

New paragraph (one line):

`**Owner decision (issue 1454, rule 3): the stop stays.** Issue 1454 asked that the same class of blocker in two consecutive rounds hand the plan to implementation with the open items listed, which would have replaced the stop quoted above. That handoff was dropped and is not built. The record is the closing comment on issue 1454, written by the coordinator and not by the owner. It quotes the owner's chat words of 2026-12-23, "everything approved except 10 - hold until 80%", says that item 6 of the list he answered recommended keeping the stop, and states that the owner's order of 2026-12-14 stays: "keep the stop in place if it runs into the same block or twice". Row R0 therefore escalates and `mark --review-fail` writes `review_verdict: FAIL`, and "The ten remediation fields are additive" in `return-contract.md` stays true.`

In `tests/skills/test_workflow_remediation.py`, replace `test_remediation_ref_records_rule_3_as_an_open_owner_decision` (and the section comment above it) with `test_remediation_ref_records_the_owner_decision_to_keep_the_stop`, which reads section 2 of the guide with the existing `_between(_ref(), "## 2. ", "## 2a.")` helper and asserts: the new bold heading is present; both quoted sentences are present; the text "written by the coordinator and not by the owner" is present; "That handoff was dropped and is not built." is present; and neither "Open owner decision" nor "Until the owner answers" appears anywhere in the guide.

In `tests/skills/test_turn_end_marker.py`, remove the `EXEMPT` entry whose key path is `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`: the new paragraph matches no pause pattern, and an entry that matches no hit fails that test.

Run `make sync-dev` so the local development copy follows the source.

Acceptance criteria:
- Both copies of `remediation.md` hold the new paragraph and `cmp` reports them identical; `git diff --stat` shows exactly one changed line in each.
- The guide states the owner's decision with his words of 2026-12-14 and 2026-12-23 as the closing comment on issue 1454 records them, and says the coordinator wrote that record.
- `uv run pytest tests/skills/test_workflow_remediation.py tests/skills/test_turn_end_marker.py tests/skills/test_issue_worker_agents.py tests/commands/test_workflow_command.py -q` passes; summary in `./artifacts/t1-tests.md`.
- `make verify-sync` passes; summary in `./artifacts/t1-verify-sync.md`.
- `test_route_r0_and_mark_fail_unchanged_after_issue_1454` and `test_issue_1454_keeps_blocking_categories_and_cap` are unchanged in the diff.

## Phase 2: No test expects the dropped handoff

## Task 2: Remove the strict expected-failure test for the rule 3 handoff

Depends on: Task 1

Covers: REQ-1665001

In `tests/skills/test_workflow_remediation.py`, delete `test_repeat_handoff_option_is_recorded_not_built` together with its `@pytest.mark.xfail(strict=True, ...)` decorator (lines 4121-4128 today). It expects a `handoff` route that the owner's decision dropped. Keep `_repeat_route` and `test_repeat_handoff_preconditions_hold`, which assert that the repeat still answers `escalate` and that `remediate.py` has no `REPEAT_OUTCOME` switch.

Acceptance criteria:
- No test in `tests/skills/test_workflow_remediation.py` expects rule 3 to be built: a Grep of that file for `D-1 open` and for `"handoff"` as an expected route finds nothing, and `REPEAT_OUTCOME` appears only in the `not hasattr` assertion of `test_repeat_handoff_preconditions_hold`.
- `uv run pytest tests/skills/test_workflow_remediation.py -q` passes with no expected-failure result for this test; summary in `./artifacts/t2-tests.md`.
- `scripts/ruff.sh check tests/skills/test_workflow_remediation.py` reports no unused import.

## Phase 3: The region byte count matches the bytes that exist

## Task 3: Add a failing boundary test, then stop `_relay_lines` counting a newline that is not there

Covers: REQ-1665002, REQ-1665003

First add `test_a_region_of_exactly_the_cap_with_no_closing_line_is_accepted_and_one_byte_more_is_cut` to `tests/asks/test_decision_matching.py`, next to `test_a_question_region_is_cut_at_its_byte_cap_and_a_cut_refuses_the_window`. It uses the real `dc.MAX_RELAY_REGION_BYTES` (no monkeypatch) and the same relay head as that test (`[ASK-RELAY] <ask id>`, a `Kind:` line, a blank line). It asserts, for text that ends with no closing `---` line and no final newline: a one-line region of exactly the cap in bytes gives `cut is False` and the whole region back; one byte more gives `cut is True`; a two-line region (`"Short?\n"` plus a last line sized so the region is exactly the cap) gives `cut is False`, and one byte more gives `cut is True`. Run it before the fix and keep the failing summary as `./artifacts/t3-red.md`.

Then, in `_relay_lines` in `src/superclaude/cli/asks/decision_commands.py` (the count at line 591 today), add the newline byte only for a line that is followed by a newline in the text, that is, not for the last element of `lines`. The limit, the `cut` flag and the returned region stay as they are. `_relay_lines` has one production caller, in the same file (line 699 today), which refuses the window when `cut` is true; it needs no change.

Acceptance criteria:
- `./artifacts/t3-red.md` shows the new test failing on the code before the fix (the exact-cap region reported as cut).
- After the fix the new test passes: exactly 262,144 bytes is accepted and 262,145 bytes is refused as cut, for the one-line and the two-line region.
- The existing assertions of `test_a_question_region_is_cut_at_its_byte_cap_and_a_cut_refuses_the_window` and `test_a_text_with_more_relay_lines_than_the_cap_is_cut_and_refuses_the_window` are unchanged and pass.
- `uv run pytest tests/asks/test_decision_matching.py -q` passes; summary in `./artifacts/t3-tests.md`.

## Phase 4: The adapter test description matches its probe

## Task 4: Correct the module description of test_claude_process_adapter.py and run the closing checks

Depends on: Task 1, Task 2, Task 3

Covers: REQ-1665004, REQ-1665003

In `tests/cli/eval/test_claude_process_adapter.py`, rewrite item 2 of the module description (lines 9-13 today), which says the check works by writing a throwaway probe module under `cli/eval/` and removing it. The test `test_ruff_flags_synthetic_anthropic_import_under_cli_eval` in the same file sends the probe text to `scripts/ruff.sh check` on standard input with `--stdin-filename` naming a file under `cli/eval/`, and writes no file. The new item 2 says that. No code in the file changes.

Acceptance criteria:
- The module description says the probe text goes to ruff on standard input under a `cli/eval/` file name and that no file is written; a Grep of the file for "throwaway probe" and "removed before the test returns" finds nothing.
- `git diff` of the file shows changes only inside the module description.
- `uv run pytest tests/cli/eval/test_claude_process_adapter.py -q` passes; summary in `./artifacts/t4-tests.md`.
- With the changes of Tasks 1 to 3 in place, `make verify-sync` and `make lint` both pass; summaries in `./artifacts/t4-verify-sync.md` and `./artifacts/t4-lint.md`.
