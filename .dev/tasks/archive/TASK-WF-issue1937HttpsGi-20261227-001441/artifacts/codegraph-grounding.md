# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index; 7115 files)
- checked_at: 2026-12-27T00:15:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- access: mcp
- tokens: none

## Resolved symbols

All in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (Read on 2026-12-27, head 03f90e1431):

- `PLACE_FILES` line 57: the files `place` writes and `release` removes.
- `mark` line 961, its parser at line 2384.
- `place` line 1122, its parser at line 2360; it saves the review report as `artifacts/prior-findings.md` at line 1183.
- `_FENCE_RE` line 1247, `_stated_medium` line 1252, `_medium_rows` line 1264 (reads the last `findings-v1` or `findings-v2` block; `None` without one).
- `_whole_token` line 1327, `_fence_problem` line 1337.
- `medium_ids` line 1712; the no-block branch is lines 1761 to 1765; the duplicate rule is lines 1770 to 1773; its parser at line 2418.

Other files:

- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`: section 1 line 41 (the `medium-ids` output), section 2 step 5 line 59 (`place`), section 2a lines 75 to 77, section 6 lines 119 to 122.
- `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`: the additive fields lines 19 to 29, "The ten remediation fields are additive" line 34.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 346: shadow step 7, which writes `adversarial/merged-verdict.yaml` with `merged_output_path`; the panel engine reuses it (line 367).
- `tests/skills/test_workflow_remediation.py`: the `medium-ids` tests from line 2321; the duplicate test line 2464; the repeated-source test line 2485; the no-block test line 2728; the contract wording test line 2970; the twin folder `_TWIN_DIR` line 4135.
- `plugins/superclaude/skills/sc-workflow-protocol/`: byte-identical twin of the script and the refs (checked with `diff -q` for `scripts/remediate.py`). There is no `plugins/superclaude/skills/sc-reflect-protocol/`.

Recorded cases (read, not copied):

- Case 1: the first review of issue 1667 part 01. Its `REPORT.md` has no findings fence; `adversarial/merged-verdict.yaml` names `merged_output_path: .../adversarial/merged-review.md`, and that file ends with one `findings-v2` block of 18 rows (M8 to M17 are MAJOR, not blocking).
- Case 2: the second review of issue 1666 part 01. Its `REPORT.md` has no findings fence; `adversarial/merged-verdict.yaml` names `.../adversarial/merged-verdict.md`, whose `findings-v2` block has N12 and N16 both with first plan citation line 33, category `other`, no anchor and no quote.

## Dependents

- `_medium_rows`: one caller, `medium_ids` (codegraph_callers, confirmed by Read of line 1760).
- `medium_ids`: one caller, `main` (the `medium-ids` subcommand, line 2419). `route` does not call it; the coordinator passes its `medium` to `route --medium`.
- `place`, `mark`: called only from `main` (parsers at lines 2360 and 2384).
- `PLACE_FILES`: read by `release` (removes only these files).
- Text dependents of the `medium-ids` output shape: `refs/remediation.md` line 41 and section 2a; the tests named above.

## Pre-check

- 5 tasks checked, 0 missing files, 0 unresolved symbols. Every file the tasks name exists at head 03f90e1431 (the script, its twin, the two refs, the two SKILL.md files, the test file); the twin folder has no reflect skill, as the Constraints say.
- Symbols named by the tasks resolve at the lines given under Resolved symbols.
- Dependents no task names: none found. `_merged_card` and `artifacts/prior-findings-card.md` are new names (Grep for both in `src/`, `plugins/` and `tests/`: no hit).
- Not checked here: how `release` walks `PLACE_FILES` when a listed file is absent (Task 3 has an acceptance bullet for it).
