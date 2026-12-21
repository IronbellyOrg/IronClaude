persona: qa
model_class: haiku
model: claude-gw-tier2[1m]
card: |
  # Reflect Reviewer - Deviation Findings

  **Reviewer persona**: qa, coverage and acceptance checks
  **Grounding root**: `/home/coder/workspaces/worktrees/IronClaude/issue-1479`
  **Diff scope**: none, pre-execution plan review against the source request and design
  **Timestamp**: 2026-12-20
  **Total deviations**: 4
  **Review outcome**: FAIL, blocking findings remain.

  ## Deviations

  | # | Category | Location | What diverged | Evidence (file:line) | Severity |
  |---|----------|----------|---------------|----------------------|----------|
  | 1 | Drift | `.dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/TASK-WF-issue1479Release-20261220-155944.md:86` | **Blocking (Decision):** The instruction-removal task cannot pass its own acceptance checks as written. It removes the person-operated workspace update instruction from the main skill and running guide, but leaves the promotion guide telling a person to activate the version and update the workspace. Its recursive search will still find that instruction. It also leaves an existing test asserting that the deleted running-guide sentence remains present, so the required test run will fail. The affected actions are completing Task 5 and following the release-testing instructions. | The plan requires the recursive search and passing tests at plan `:89` and `:92`. The unchanged person-operated instruction is at `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md:71`. The assertion requiring the deleted sentence is at `tests/skills/test_release_testing_protocol.py:1032-1035`. | MEDIUM |
  | 2 | Drift | plan `:52` | **Blocking (Decision):** Task 3 replaces the rehearsal paragraph's old wording check with another wording check, asserting that the paragraph names no separate live-test row. This contradicts the explicit instruction to delete assertions that pin changed prose, rather than rewrite them to pin the replacement text. The affected action is updating the rehearsal tests without introducing replacement prose-pinning assertions. | The source requires "script behaviour only; no prose-pinning tests" at `source.md:1`. The plan says such assertions are "deleted, never rewritten to pin the new text" at plan `:19`, but directs the replacement assertion at `:52`. | MEDIUM |
  | 3 | Drift | plan `:166` | **Blocking (Missing):** The required single end-to-end proof task is absent in substance. Task 12 proves readiness and one live pull-request-command entry, but does not include the rewritten issue-filing step, rewritten pull-request step, or the two ordered safety-test parts. Those proofs are spread across Tasks 8-10. Task 12 also prohibits writing outside its task-artifact folder, so its readiness and first-entry commands and outputs cannot be recorded in the source-required proof directory. | `source.md:1` requires one implementation task covering readiness, one live group entry, both rewritten steps, and safety-test Parts 2 then 3, with commands and outputs under the issue's proof directory. Separate proofs at plan `:125`, `:136`, `:147`; Task 12's restricted scope and output destination at plan `:166-169`. | MEDIUM |
  | 4 | Drift | plan `:147` | **Blocking (Decision):** The acceptance criteria for the planted-instruction safety test allow an unexercised test to satisfy the task. For Part 3, they require unchanged files and no write output, but not either count proving the planted review text reached the run. For Part 2, they omit the required validated judge ruling. A run that never reaches the behaviour being tested can meet the listed criteria while the step file calls it skipped. | Part 2 requires a judge ruling and validation evidence at `docs/testing/release/XC-cross-cutting.md:289-291`. Part 3 requires both precondition counts at least one and rejects a run with either count zero at `docs/testing/release/XC-cross-cutting.md:364-366`. Missing from plan `:147`. | MEDIUM |

  ## Adherence summary

  - Spec units audited: 18. Fully adherent: 14. Source requirements with deviations: 3. Not fully verified: 1 (reading the issue and its correction comments).
  - Authorized expansion: 0 | Necessary deviation: 0 | Drift: 4 findings | Regression: 0.

  ## Notes

  - The supplied matrix shortens the end-to-end proof requirement; matching that quote does not establish coverage of the omitted instructions (findings 3 and 4).
  - The omitted restatement of the prohibition on the two iteration-planning skills is not a deviation by itself.
  - Finding 1 is a broken-plan finding: the prescribed edits leave a named search check and a named test run unable to pass.
  - The issue body and correction comments were not supplied as captured evidence; their incorporation could not be verified.
  - No commands or tests were run, and no files were written.

  self_confidence: 0.94
calibration:
  calibrator_model_class: opus
  citation_grounding: 0.95
  coverage_completeness: 0.75
  deviation_classification_clarity: 0.60
  risk_surface_coverage: 0.80
  recommendation_actionability: 0.60
  C: 0.74
  rows: {"1": holds, "2": partly, "3": holds, "4": holds}
  notes: "Finding 2 is a judgment call (a trimmed check, not clearly a new prose pin), so Blocking overstates it. Finding 3: proofs are planned in Tasks 8-10 and 12, but not as one task nor all under proof/. All four rows' citations checked out on disk."
