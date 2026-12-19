# Calibration Report (Tier 1 card, UC-1)

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/reflect/pre-ownerDecisionC-20261130204644/t1-card.md
**Rubric**: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (five reflection dimensions, arithmetic mean)
**Card tier**: 1
**Mode**: pre (UC-1)
**Timestamp**: 2026-11-30T20:53:30Z
**Calibrator class**: sonnet slot (claude-gw-tier1b), disjoint from the two reviewers (opus slot, haiku slot); equals the executor class, so the three-way partition is degraded (see tier_decision.yaml).
Persisted by the orchestrator on receipt, 2026-11-30T20:56Z. The calibrator read the corrected `worktrees` plan path after a typo in its brief.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.92 | About 30 distinct file:line ranges re-read; every one matched, including all nine section 6 checks (a to i) and the plan citations for G1 to G4, D1, D5 and D7. Load-bearing inferences (G4, R1, R2, R4, R8, D6, D7) are tagged [INFERRED]. |
| Coverage completeness | 0.80 | All 15 inferred rows get a task-level judgement and the gaps are registered. Quantitative figures are degraded (`parsed_count` 0, `coverage_pct` null, mechanical union 0.60, S_dev_density 0.40). Judged picture: 13 "yes", 2 "partly" (INF-007, INF-014). Fits the 0.60-0.84 band at its upper end. |
| Deviation-classification clarity | 0.72 | Each row gets one grade (yes or partly) and the wrong-task matches (INF-005, INF-008) are attributed clearly. The graded vocabulary is thin: G1 to G4 and D1 to D8 carry no severity, D2 to D4 are "none found" entries filed under "Defects". |
| Risk surface coverage | 0.90 | R1 to R8 cover blast radius (R3), regression candidates (R2), untested invariants (G4, D6, R8), cross-plan overlap (R1) and normative-text risk (R6). Missed one point: Task 6's test for a copy failure and a settings refusal happening together is reachable only through the partial-copy note path, because the copy-error path returns before the writer runs (plan:68 against plan:128, `orca_worktree.py:566-570`). |
| Recommendation actionability | 0.90 | Nine recommendations, each with a plan line, a target and a success criterion. A few offer alternatives instead of one action (Task 4 reword or move; Task 2 replace or drop). |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(5) | 0.848 | (0.92 + 0.80 + 0.72 + 0.90 + 0.90) / 5 |
| cap applied | none | UC-1 has no implementor sub-term to apply (no code in a plan); FR-4 is null-safe (nothing was run). S_dev_density ESCALATE is a routing signal, not a cap on C. |
| **calibrated C** | **0.85** | The unrounded value sits just under the 0.85 floor. |
| structural_flags | skipped | No `assertions_path` was given (the C/A rules belong to sc:troubleshoot). |

## Spot-check record

- Section 6 claims (a) to (i): all hold. (a) `finish` at `orca_worktree.py:538`, calls at `:652`, `:676`, `:737`; `cmd_worktree` at `:636`. (b) `WARNING_ORDER` at `:230`; `as_dict` uses `min(..., key=WARNING_ORDER.index)` at `:279`. (c) `:1045-1049` loops over both settings names and calls `read_settings`. (d) `test_issue_protocol.py:449-460`; `SKILL.md:152` is `## Error handling`, row at `:161`. (e) `.gitignore:127` is `.claude/*`, `:128` is `!.claude/settings.json`. (f) `WORKER-CONTRACT.md:316`. (g) `launch_scene` `:1345`, `run_launch` `:1383`, `launch_calls` `:1401`, "effect" documented `:33-39`, run `:62-63`. (h) `atomic_write_text` `:183`, `chmod 0o644` `:197`, `os.replace` `:198`. (i) `first_symlink` `:435`, `relative_to` `:443`.
- Defects: D1 holds (`claim.md:109` ends with a colon introducing the table at `:111`); D2 partly holds (regex at `test_worker_contract.py:903-908` does not match `.claude/settings.local.json`); D5 holds against plan:70; D6 holds (docstring `:186-190` protects only the final component); D7 holds against plan:127.
- Advisory judgement column consistent with the plan text: INF-007 "partly" (plan:20 and plan:70; plan:70 cannot be checked with `git diff`); INF-014 "partly" (only plan:19); INF-006, 012, 013, 015 "yes" (plan:26, plan:23 and :34, plan:24 and :155, plan:25); INF-005 and INF-008 correctly flagged as wrong-task matches.
- Other plan citations: G3 (plan:91 states "normally shows no grey suggestion", settled later by Task 7); Task 4 has no `Depends on` line; plan:134 runs two test files; plan:144 uses `./artifacts/...`; plan:106 and plan:115 match; R2 imports `test_issue_l2_install.py:25` and `test_launch_level_pre_push.py:31` bind `ORCA` to the script path.

## Confidence

- Card's implied confidence: no C stated; `best_practice_grade: 4/5` (0.80).
- **Calibrated C: 0.85.** Delta +0.05 against the 0.80 grade: grounding is better than the grade suggests (every re-read check held); classification clarity and the degraded coverage figures keep it from going higher.

## Escalation recommendation (informational)

- Verdict: ESCALATE (the rubric's decision, not a Tier 1 STOP). Reason `multi_domain`: S_domains 3 (code, tests, docs), automatic ESCALATE under rule 4; S_dev_density 0.40 mechanical (above the 0.20 rule-5 line), about 2/15 = 0.13 after judgement (still above the 0.10 rule-2 limit).
- The calibrator's own view: on C alone (0.85, right at the floor) it would not say STOP either. The card is sound, so Tier 2 should mostly confirm it.

## Notes

- Dimension 3 for a pre-execution plan review was graded as how clearly each finding is graded and attributed. The card does not use Aligned, Refinement, Drift or Regression, and that was not penalised on its own.
- The card's own gaps: it names D8 (nothing was run) and gives no severity ranking for G1 to G4. A Tier 2 reviewer should add the Task 6 combined-failure point.

## Citations the calibrator could not verify

- `orca_worktree.py`: `:1743`, `:805`, `:1662`, `:1674`, `:1683`, `:425-432`, and the `W-ENFORCEMENT-ABSENT` code name near `:1047-1048` (only the `read_settings` call and the append to `failures` were confirmed).
- `tests/skills/test_issue_orca_worktree.py`: `:127-128`, `:760-775`, `:853-886`, `:905`, `:2278-2290`, and the count of 118 tests.
- `tests/skills/test_issue_protocol.py`: `:262-276`, `:486-516`.
- `tests/skills/test_worker_contract.py`: `:3617-3620`, `:3787`, `:4001`, and the pinned lines `:241`, `:370`, `:531`, `:3916`, `:4007`.
- `tests/skills/test_issue_l2_install.py:585`, `tests/hooks/test_launch_level_guard_worker.py:347`.
- `WORKER-CONTRACT.md` `:141`, `:124`, `:132`; the `git check-ignore -v` output; capture `D1-idle-empty.raw.json`; the plan's reference to `orca_worktree.py:1826-1829`.

About a third of the card's citations were not re-read. The 0.85 sits right at the rubric's floor, so a small change to any dimension moves it across that line.
