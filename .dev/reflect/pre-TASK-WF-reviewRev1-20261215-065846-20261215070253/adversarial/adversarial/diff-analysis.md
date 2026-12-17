# Diff Analysis: reviewer-card Comparison

## Metadata
- Generated: 2026-12-15T07:32:00Z
- Variants compared: 2
  - Variant 1 (V1) = `variant-1-original.md`, copy of `reviewer-cards/reviewer-1-card.yaml` (reviewer-1, sonnet, analyzer; card calibration C 0.80; per-finding F1 0.80, F2 0.60, F3 0.90, F4 0.75, F5 0.70, F6 0.85, F7 0.80 from `panel/cards/reviewer-1.md`)
  - Variant 2 (V2) = `variant-2-original.md`, copy of `reviewer-cards/reviewer-2-card.yaml` (reviewer-2, haiku, qa; card calibration C 0.73; per-finding F1 0.88, F2 0.45, F3 0.85 from `panel/cards/reviewer-2.md`)
- Subject under review: plan `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md` against its spec `source.md` (same folder)
- Input type warning: both inputs are YAML cards (`.yaml`), not markdown; copied as `.md` per Mode A naming and processed as text.
- Total differences found: 14 debated points (2 structural, 9 content, 1 contradiction, 2 shared assumptions) plus 6 unique contributions (which map onto content points C-003 to C-008)
- Categories: structural (2), content (9), contradictions (1), unique (6), shared assumptions (2)
- Focus areas: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Card layout | Gaps first (7 numbered gaps with bullets), then findings-v2 block, Verdict, What I checked, Not checked, calibration | Verdict first, then What I checked, Not checked, Gaps (3), findings-v2 block, calibration | Low |
| S-002 | Finding granularity | 7 findings: 2 blocking (F1, F2), 4 MAJOR non-blocking (F3 to F6), 1 MINOR (F7) | 3 findings: 2 blocking (F1, F2), 1 MAJOR non-blocking (F3) | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Task 5 preservation cases cannot pass in the before-run | F1 (blocking): the missing-job FAIL case, the new PASS text of the equal-set case and the second half of the moved cut-from case fail before the fix, because the unchanged `ci_checks` reads only `commits/<sha>/check-runs`; its findings-v2 claim also lists the "extra-name" case among the preservation cases. Fix: drive both answers, or list them as defect cases | F1 (blocking, Decision): the equal-set case's new PASS text fails before the fix; gap text adds "Keep old-endpoint answers compatible during the before-run when moving existing test cases to job answers" | Low (same conclusion; V1 broader scope, V2 narrower) |
| C-002 | P2 evidence row: its read command still prints all check-runs | F5, MAJOR not blocking: acceptance (plan line 126) checks only sentence and PASS text | F2, Blocking (Decision): Task 5 does not require replacing the command; require matching reads for P2 and keep P3's read | High (grade differs) |
| C-003 | Task 9 parenthetical "(`gh pr create --head` pushes nothing)" on the Will Not line `SKILL.md:376` and the write-verb audit | F2 (blocking): `WRITE_VERB_RE` matches `gh pr`; no registry row; Task 9 acceptance "test_worker_contract.py passes" fails | Not raised (V2 says it checked shared-file ordering) | High |
| C-004 | Task 13 names the wrong rows of `commands/pr-submit.md` for the retype removal | F3, MAJOR not blocking: text is in the `--frozen-head` Options row (:58), not the `--resume` row (:62) or the Activation line (:117); `commands.md` has a paragraph (:635), not a row | Not raised | Medium |
| C-005 | Tracked copy of the release-testing design (D19.2) in this checkout | F4, MAJOR not blocking: `docs/designs/sc-release-testing.md:540` holds D19.2; CR-10 design half is OWNER-GATED and hand-off text is checked only against the other branch; spec defers the edit (`source.md:202`, `:231`) | Not raised | Medium |
| C-006 | Task 18 "Depends on" chain | F6, MAJOR not blocking: Task 18 depends only on Task 17, whose chain never reaches Tasks 1-7 or 14, while its ledger acceptance needs their files, tests and the Task 14 issue number | Not raised | Medium |
| C-007 | Scope of `test_tn50_core_pure_no_gh_git_tokens` and the "adds no new state" pin | F7, MINOR: the token test also covers `loop-guard.md`, `auggie-fallback.md`, `fsm.py`, `ci.py`; Task 13 names only `state-machine.md`; the rewrite must keep "adds no new state" (`test_static_grep.py:958`) | Not raised | Low |
| C-008 | Coverage matrix omits the Revision 1 requirements | Not raised; V1 states B1 to B4 and M5 to M9 are repaired in the tasks that carry them (except B4 for Task 5) | F3, MAJOR non-blocking: the 28-row matrix (`artifacts/coverage-matrix.yaml`) covers only original findings and recommended changes | Medium |
| C-009 | Citation accuracy and evidence depth | Many file:line citations; one wrong line cite (`tests/identity/test_staging_parity.py:589-590`; that file has 217 lines) and one misclassified case ("extra-name" called preservation) | Fewer citations; cites plan, script and source lines for each gap | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Grade of the P2 read-command finding (same defect as C-002) | Real defect, not blocking: the acceptance check can pass while the command contradicts it (F5, MAJOR, `blocking: false`) | Blocking (Decision): the proof evidence command is not required to match the corrected comparison (F2, `blocking: true`) | High (changes the blocking count; the verdict is FAIL either way because of C-001) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | F2: Task 9's parenthetical trips the write-verb audit and makes Task 9's own acceptance fail (C-003) | High |
| U-002 | V1 | F3: Task 13 misdirects the retype removal to rows that hold none of it (C-004) | Medium |
| U-003 | V1 | F4: the release-testing design has a tracked copy in this checkout that the plan never names (C-005) | Medium |
| U-004 | V1 | F6: Task 18's dependency chain is incomplete (C-006) | Medium |
| U-005 | V1 | F7: the token test covers more files than Task 13 names, and a phrase pin constrains the rewrite (C-007) | Low |
| U-006 | V2 | F3: the coverage matrix omits the Revision 1 requirements (C-008) | Low (a review-tool artifact, not part of the plan; to be decided in debate) |

## Shared Assumptions

Agreement points scanned: (1) both say Task 5 has a preservation case that cannot pass before the fix; (2) both say the P2 read command is a defect; (3) both treat Constraint 26 (plan line 26) as binding on Task 5; (4) both accept that the Revision 1 repairs B1-B3 and M5-M9 are present.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| - | (1) | The before-run uses the unmodified `ci_checks`, which reads only check-runs, and the healthy fake keeps one check-runs answer for every sha (`tests/identity/conftest.py:155-156`) | STATED (V1 gap 1) | No |
| - | (3) | Constraint 26 requires the saved before-run to show preservation cases passing | STATED (plan line 26; V1 and V2 cite it) | No |
| A-001 | (2) | The P2 "How it is read" command mismatch is a defect the plan must repair: that the spec or Task 5's own acceptance requires the command to change, and that the mismatch is not already present in today's runbook | UNSTATED | Yes |
| A-002 | (1) | The four Task 5 cases the plan labels defect cases (extra name, empty reference, empty proof set, unreadable job answers) do fail before the fix, so only the preservation list is mislabelled | UNSTATED | Yes |

Promoted points:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | P2 command change is required and the mismatch is new | Agreement (2), C-002, X-001 | High: decides whether C-002 is Blocking, Medium or Note | Open for debate |
| A-002 | Task 5's defect-case list is correctly classed | Agreement (1), C-001 | Medium: if false, more of Task 5's acceptance breaks | Open for debate |

## Summary
- Total structural differences: 2
- Total content differences: 9
- Total contradictions: 1
- Total unique contributions: 6
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, X-001
- Similarity check: 14 debated points across 2 cards; well above the 10% threshold, so the debate runs.
- Taxonomy tags (AD-5): L1 surface: S-001, C-009. L2 structural: S-002, C-004, C-005, C-006, C-008. L3 state mechanics (guards, validation rules, test gates): C-001, C-002, C-003, C-007, X-001, A-001, A-002. All three levels have points.
