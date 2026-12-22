persona: qa
model_class: haiku
model: claude-gw-tier2[1m]
card: |
  # Reflect Reviewer - Deviation Findings

  **Reviewer persona**: qa, requirement coverage and acceptance checks
  **Grounding root**: `/home/coder/workspaces/worktrees/IronClaude/issue-1479`
  **Diff scope**: none, pre-execution review of the regenerated plan against its source, design and existing scripts
  **Timestamp**: 2026-12-20
  **Total deviations**: 5 (4 blocking, 1 note)
  **Verdict**: FAIL

  Plan = `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md`; Source = its `source.md`; Design = `.dev/issues/1479/design.md`.

  ## Deviations

  | # | Category | Location | What diverged | Evidence (file:line) | Severity |
  |---|----------|----------|---------------|----------------------|----------|
  | 1 | Drift | Plan:64 | **Blocking (Missing):** Task 4 requires the new script to use the existing shared argument reader and refusal printer, but includes no work to make those helpers support its interface. The argument reader rejects options such as `--workspace`, `--environment` and `--terminal`; the refusal printer emits `REFUSE`, not the required `LIVE refuse`. Following the reuse instruction makes Task 4's own tests and final-status check fail. Affected actions: starting, preparing and driving live sessions. | Plan:64-75; `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:86-108` (argument reader), `:77-80` (refusal printer); Design:43-52 | HIGH |
  | 2 | Drift | Plan:101 | **Blocking (Missing):** The workspace method omits running the reused setup blocks that `run-test.sh` does not run. Task 12 says the clone-and-run block makes the G01 fixtures (`/tmp/d05`), but G01 Step 5 (the fixture step) holds only a `reuse:` line pointing at D05 Step 5; the runner reports such an entry as having no executable block. After a workspace restart empties `/tmp`, the proof has no step that creates the folders G01 Step 8 and Steps 9 to 11 need. Affected action: Task 12's G01 proof. | Plan:87, :101, :181-182; Design:103; `docs/testing/release/G01-routing-help.md:99-107` (fixture step), `:152-166` (its live consumers); `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh:44-59` | HIGH |
  | 3 | Drift | Plan:181 | **Blocking (Decision):** Task 12 picks "the newest staging commit that has" a template version instead of the staging head. If the build lags, the proof tests an older commit and passes because the installed commit matches that older version; the required check is that the installed commit equals the live staging head. | Source:25; Design:102, :121; Plan:181, :190 | MEDIUM |
  | 4 | Drift | Plan:190 | **Blocking (Decision):** Task 12 requires `LIVE idle` after every `send`, while also requiring G01 Step 8 to end `LIVE exited`. Step 8 types `/exit`, and with the launch line ending `; exit` that last `send` ends the terminal and must report `LIVE exited`. A correct run cannot meet both acceptance conditions. | Plan:105, :182, :190; `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md:173-175`; Design:50-56 | MEDIUM |
  | 5 | Drift | reviewer-briefs/reviewer-2.md:83-122 | **Note:** The coverage matrix omits the source's positive instruction naming the four shape models (closeout, workflow, implement, release); it captures only the prohibition on the two iteration skills. A coverage-record omission, not evidence that the plan follows a forbidden model. | Source:1 | LOW |

  ## Adherence summary

  - Spec units audited: 45 (38 coverage rows, the omitted shape-model instruction, the design's 6 acceptance rows). Fully adherent: 33. Not independently verified: 1 (the issue-and-comments read).
  - Authorized expansion: 0 | Necessary deviation: 0 | Drift: 11 units | Regression: 0.

  ## Coverage of the first review's corrections (summary of the card's table)

  - Covered: D-001, D-002, D-003, D-005, D-006 (order and destination), D-011, D-012, D-013, D-014, D-016, D-017, D-018, D-019, D-021.
  - Incomplete: D-004 (reused setup execution missing, finding 2); D-007 (conflicting acceptance, finding 4); D-008 (version selection allows an older commit, finding 3).
  - D-015 covered apart from finding 4; D-020 covered for `send` and `ready`, with no separate `close` refusal test named.

  ## Notes

  - Findings 1, 2 and 4 are plan choices that make the plan's own checks fail or be impossible.
  - The unchanged waiver rules and the all-human-row rule are preserved by the source and design (Design:111); not findings.
  - No raw copy of the issue comments was in the inspected folder; the design's account of them is secondary evidence.
  - No commands, tests or live sessions were run; no files written.
calibration:
  calibrator_model_class: opus
  citation_grounding: 0.90
  coverage_completeness: 0.85
  deviation_classification_clarity: 0.75
  risk_surface_coverage: 0.80
  recommendation_actionability: 0.55
  C: 0.77
  rows: {"1": holds, "2": holds, "3": holds, "4": holds, "5": holds}
  notes: "All five rows hold. Row 1: parse_flags rejects any flag outside its fixed list (common.sh:92-93) before the caller's allowed flags (:96-99), and refuse always prints REFUSE (common.sh:77-80), while design.md:48,51 require 'LIVE refuse'. Row 2: G01 Step 5 holds only a reuse line (G01-routing-help.md:101-103), which run-test.sh:51,75 reports as no runnable block, so nothing creates /tmp/d05 for Step 8 and Steps 9 to 11. Missed: --shell takes no value, which common.sh:106 also rejects. Card gives no explicit fixes; rows 3 and 4 are graded Blocking but labelled MEDIUM."
