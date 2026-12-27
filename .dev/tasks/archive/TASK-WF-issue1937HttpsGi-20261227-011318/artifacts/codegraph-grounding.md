# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; 7115 files)
- checked_at: 2026-12-27T00:15:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- access: mcp
- tokens: none
- note: this package is the regeneration of TASK-WF-issue1937HttpsGi-20261227-001441 inside the same run. The one readiness check of the run is the one above; it was not run again. Every line cited below was read again with Read and Grep on 2026-12-27 at head 03f90e1431 (no tracked file changed since the check).

## Resolved symbols

All in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`:

- `_count` line 163: the argument type of `--fix-cycles` (a non-negative integer).
- `_add_unresolved` line 479: appends one JSON-quoted item to the top-level `unresolved` list (block form, flow form, or a missing key).
- `_contract_edit` line 593: `_contract_edit(text, key_values, item=None)`; calls `_add_unresolved` when `item` is given, then sets each key.
- `mark` line 961; it ends with `_contract_edit(base, kvs)` and refuses a call with nothing to write. Its parser is at lines 2383 to 2412 (`--fix-cycles` at line 2404).
- `place` line 1122: writes a new contract with `supersedes`, `remediation_route`, `finding_counts`, and the carried `regenerations` and `medium_pass` only (lines 1195 to 1207). No other key is carried forward.
- `_FENCE_RE` line 1247: a fence labelled `findings-v1` or `findings-v2`, opened and closed at the start of a line.
- `_stated_medium` line 1252: reads `medium` only from a `finding_counts:` line that holds the whole mapping on that line.
- `_medium_rows` line 1264: reads the last such block of a text; returns `(rows, bad)` with rows `(id, key, category, textual)`; `None` rows when the text has no block. A line that is not JSON adds to `bad` before its severity is known (line 1285).
- `medium_ids` line 1712: the source list is built at lines 1724 to 1756; the counting loop is lines 1759 to 1776 (no block: lines 1761 to 1765; `bad` and the count gap: lines 1766 to 1769; the duplicate rule: lines 1770 to 1773). Its parser is at line 2417.

Other files:

- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`: section 1 line 41 (the `medium-ids` output), section 2 line 69 (quotes "The ten remediation fields are additive"), section 2a lines 75 to 77, section 4 line 105 (an incomplete final review), section 6 lines 119 to 122.
- `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`: the additive fields lines 19 to 29, "The ten remediation fields are additive" line 34.
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md`: Wave 4R and Wave 5 (line 109 lists the contract lines Wave 5 keeps).
- `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md`: the overview line 5, the header section line 9, the last section "Recommendations section" line 213. It has no section for a findings block.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 380: step 5.1 (write the report draft, validator, publish).
- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` line 39: the format of a `findings-v2` line (id, severity, blocking, category, lens, claim, refs, citations); line 82: how the lines map to `finding_counts`.
- `tests/skills/test_workflow_remediation.py`: helpers `_v1_line` line 2324, `_v2_line` line 2338, `_report` line 2363, `_mids` line 2403; the `medium-ids` tests from line 2436; the same-anchor test line 2464; the repeated-source test line 2485; the count-gap test line 2609; the no-quote twin test line 2672; the no-block test line 2728; the Medium route wording test line 2870; the contract wording test (asserts "The ten remediation fields are additive", line 2981); the script twin test line 3155; `_TWIN_DIR` line 4135.
- `plugins/superclaude/skills/sc-workflow-protocol/`: byte-identical twin of the script and the refs. There is no `plugins/superclaude/skills/sc-reflect-protocol/`.

Recorded cases (read, not copied):

- Case 1: the first review of issue 1667 part 01. Its `REPORT.md` has no findings fence; the merged output of its debate step ends with one `findings-v2` block of 18 rows (M8 to M17 are MAJOR, not blocking).
- Case 2: the second review of issue 1666 part 01. Its `REPORT.md` has no findings fence; in the merged output, N12 and N16 both have their first plan citation at line 33 and the category `other`, no anchor and no quote, with different claims.
- An earlier panel report whose own text carried a `findings-v2` block is the shape the test at line 2629 was written from, so the reader already reads a block inside a report.

## Dependents

- `_medium_rows`: one caller, `medium_ids` (line 1760).
- `_stated_medium`: called only by `medium_ids` (lines 1729 and 1741).
- `medium_ids`: one caller, `main` (the `medium-ids` subcommand). `route` does not call it; the coordinator passes its `medium` to `route --medium`.
- `mark`: called from `main` and directly by tests (`rm.mark(pkg, review_fail=True, open_blockers="F1")`, test line 4088), so a new argument must be optional and last.
- `_add_unresolved`, `_contract_edit`: used by `archive` and its undo; `mark` passes no item today.
- Text dependents of the count of remediation fields: `refs/return-contract.md` line 34, `refs/remediation.md` line 69, the test at line 2981, and the twins of both refs.
- Readers of `report-template.md` in tests: `tests/commands/test_plain_language_rule.py` line 46, `tests/review/test_reflect_consumer_inventory.py` line 74, `tests/unit/test_cli_install.py` line 256 (file list only).

## Pre-check

- 5 tasks checked, 0 missing files, 0 unresolved symbols. Every file the tasks name exists at head 03f90e1431: the script and its twin, the two workflow refs and their twins, the two `SKILL.md` files, `refs/report-template.md` and `refs/reviewer-spec.md` of the reflect skill, and the test file. The twin folder has no reflect skill, as the Constraints say.
- Symbols and test names the tasks cite resolve at the lines given under Resolved symbols (Grep and Read, 2026-12-27).
- Dependents no task names: none found. `medium_unreadable` and `--medium-unreadable` are new names (Grep in `src/`, `plugins/` and `tests/`: no hit). "ten remediation" occurs only in the two refs, their twins and the test at line 2981, all named by Task 5.
- Not checked here: whether `place` accepts a made-up full-panel report with a `findings-v2` block as `--review` without another refusal (Task 1 has an acceptance bullet that runs it), and whether a test outside the ones Task 4 runs pins the text of step 5.1 of the reflect skill.
