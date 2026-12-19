# Diff Analysis: Review-card Comparison (plan-vs-spec audit)

## Metadata
- Generated: 2026-12-18
- Variants compared: 2 (V1 = reviewer-1 card, sonnet class, persona analyzer; V2 = reviewer-2 card, haiku class, persona qa)
- Inputs: variant-1-original.md (8 findings F1-F8), variant-2-original.md (4 findings F1-F4)
- Subject audited by both cards: plan `.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md` against spec `.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md`
- Focus: correctness, coverage, deviation-classification
- Total differences found: 24 diff points (see Summary)
- Categories: structural (3), content (11), contradictions (4), unique (8), shared assumptions (6)
- Notation: V1.Fn = finding n of variant 1; V2.Fn = finding n of variant 2. Citations are as the cards give them; they are checked in the debate, not here.
- Taxonomy tag in brackets: L1 surface, L2 structural, L3 state mechanics (auto-tagged by signal terms; L3 > L2 > L1).

## Structural Differences

| # | Area | V1 (reviewer-1) | V2 (reviewer-2) | Severity |
|---|------|-----------------|-----------------|----------|
| S-001 [L1] | Card layout | `findings_prose` F1-F8 plus findings-v2 block of 8 lines; citations carry `quote` text for most items | `deviations` list of 4 entries (each with Drift category and HIGH/MEDIUM label) plus findings-v2 block of 4 lines; citations are line spans only, no quotes | Low |
| S-002 [L1] | Grade vocabulary | Prose uses `Blocking (Decision)`, `Blocking (Missing)`, `Medium`, `Note`; findings-v2 uses MAJOR/MINOR plus `blocking` flag; F5-F7 are `MAJOR` + `blocking:false` and F8 `MINOR` | Prose uses `Blocking (Missing|Decision|Safety)`, `Medium`; findings-v2 uses MAJOR for all four with `blocking` flag; the only `Safety` grade in either card is V2.F3 | Low |
| S-003 [L1] | Evidence depth and anchoring | Cites 6 repository files outside plan and spec (tests, `common.sh`, `SKILL.md`, `docs/developer-guide/release-pipeline.md`) with quoted lines; says line numbers were checked | States "No commands or tests were run"; cites only plan, spec and the reflect-run artifact `artifacts/coverage-matrix.json` (given without its folder) | Medium |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|-------|-------------|-------------|----------|
| C-001 [L3] | Regression gate (spec section 7 last paragraph, source.md:198): full `uv run pytest`, `make lint`, `make verify-sync`, comparison with a clean `origin/integration` checkout | V1.F4: Blocking (Missing); no task carries lint, the full suite or the comparison | V2.F1: Blocking (Missing); the last task requires only selected tests and copy checks | Low (same defect, same grade; to be confirmed) |
| C-002 [L2] | Task 2 interim `cmd_run` (plan 51-53) versus Task 2 tests that need a `gh` call (plan 53, 55-60) | V1.F1: Blocking (Decision); acceptance cannot pass because the interim body makes no `gh` call | Not raised | High |
| C-003 [L3] | Task 3 version proof applied to every scanned success run (plan 66, 68); fall-through after step 2 undefined; spec test 8 (source.md:183-185) | V1.F2: Blocking (Decision); read literally any recent success for another commit ends the call as uncertain and the script never dispatches | Not raised | High |
| C-004 [L3] | `SKILL.md:100` row `PROMOTED` says "Go to Wave 2" and no task edits it (plan 109) while spec 4.1 puts the build at Wave 1 step (e) | V1.F3: Blocking (Decision); a session that follows the reactions table never starts the build | Not raised | High |
| C-005 [L2] | Acceptance checks of Tasks 5, 6 that need work deferred to Tasks 6, 7 (plan 99, 107-114, 122-126; spec test 3 at source.md:180) | Not raised as an ordering defect (V1.F8 and V1.F5 touch Task 6 acceptance but grade lower) | V2.F2: Blocking (Decision); the stated execution order cannot pass its acceptance checks | High |
| C-006 [L3] | Task 9 plan line 152: "if it does not [copy the file], read `src/superclaude/cli/install_skill.py` and fix only what makes the file reach the installed folder"; spec allowed set source.md:200-202 | Not raised | V2.F3: Blocking (Safety); a conditional edit outside the allowed file set | High |
| C-007 [L2] | Task 6 backticks `CODER_REPO`, `CODER_WORKFLOW`, `CODER_REF`; existing line-word test (`test_release_testing_protocol.py:1012`) checks backticked all-capital words against script output unless in `NOT_OUTPUT` (:81) | V1.F5: Medium (unpassable-check category) | Not raised | Medium |
| C-008 [L2] | Spec tests 3 (script text holds no default strings) and 10 (skill text states none of the bound numbers) versus plan task test lists | V1.F6: Medium; tests appear in no task list except Task 5 catch-all | Not raised (V2.F2 states test 3 is deferred to Task 6, which implies it is present) | Medium |
| C-009 [L2] | `docs/developer-guide/release-pipeline.md:107` "Three scripts ... All three take the role values" becomes false; outside the spec's allowed set | V1.F7: Medium; plan and spec both leave it stale | Not raised | Medium |
| C-010 [L2] | Task 6 acceptance run omits the command test whose parity check (`test_release_testing_command.py:173`) stays red until Task 8 | V1.F8: Note | Not raised | Low |
| C-011 [L2] | Coverage matrix completeness (`artifacts/coverage-matrix.json` of the reflect run) | Not raised | V2.F4: Medium; matrix omits per-test requirements, protocol-test changes, final verification and the allowed-file boundary | Medium |

## Contradictions

| # | Point of Conflict | V1 position | V2 position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 [L3] | Scope fidelity: is an edit outside the spec allowed set a defect of the plan, or is leaving a file out a defect? | V1.F7: plan should have covered `docs/developer-guide/release-pipeline.md`, which is outside the allowed set (source.md:202) | V2.F3: plan must not direct an edit outside the allowed set (installer) and this is Safety-blocking | Medium |
| X-002 [L2] | Is spec test 3 (defaults come from the `SKILL.md` table) present in the plan? | V1.F6: appears in no task's test list (only Task 5 catch-all) | V2.F2: present but deferred to Task 6 (so Task 5 cannot require it) | Medium |
| X-003 [L3] | Consistency of grading for "acceptance check cannot pass" defects | V1.F1 and V1.F2 graded Blocking (Decision) for unpassable or contradictory checks, but V1.F5 (Task 6 test fails until `NOT_OUTPUT` is edited) and V1.F8 (parity test red) graded Medium/Note | V2.F2 grades its unpassable-ordering finding Blocking (Decision) | Medium |
| X-004 [L2] | Whether Task 2 acceptance is passable as written | V1.F1: no, interim `cmd_run` makes no `gh` call | V2 treats Task 2 as sound (raises only Tasks 5 and 6) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | C-002 Task 2 interim body versus required `gh`-dependent tests | High |
| U-002 | V1 | C-003 Task 3 scan semantics (skip-versus-uncertain), tied to spec test 8 | High |
| U-003 | V1 | C-004 `SKILL.md:100` PROMOTED reaction row, tied to spec fact F8 | High |
| U-004 | V1 | C-007 `NOT_OUTPUT` omission with line-level repository evidence | Medium |
| U-005 | V1 | C-009 stale documentation line outside the allowed set | Medium |
| U-006 | V2 | C-005 cross-task ordering of acceptance checks (Tasks 5, 6, 7) | High |
| U-007 | V2 | C-006 conditional installer edit outside the allowed set | Medium |
| U-008 | V2 | C-011 coverage-matrix completeness | Low |

## Shared Assumptions

| A-NNN [level] | Assumption | Source Agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 [L3] | The regression gate sentence of spec section 7 (source.md:198) is a deliverable the plan itself must carry as a task or acceptance check, not only an instruction to the executor | C-001 (both Blocking Missing) | UNSTATED | Yes |
| A-002 [L3] | Each task's acceptance criteria are a hard gate run in task order before the next task starts (so a check that needs later work is unpassable, not merely early) | C-002, C-005 | UNSTATED | Yes |
| A-003 [L2] | The spec allowed file set (source.md:200-202) binds the plan: a plan step may not edit outside it, even conditionally, and even where a stale file results | C-006, C-009, X-001 | CONTRADICTED (V1.F7 wants an out-of-set edit, V2.F3 forbids one) | Yes |
| A-004 [L1] | The quoted plan, spec and repository line numbers in both cards are accurate as cited | all | STATED for V1 (claims checked), UNSTATED for V2 | Yes |
| A-005 [L3] | A defect that an executing agent could resolve by an obvious local adjustment at run time still counts as Blocking when the written text would change a decision or an acceptance check if corrected | C-002, C-004, C-005 | UNSTATED | Yes |
| A-006 [L2] | A weakness in a reflect-run artifact (`coverage-matrix.json`) is a finding about the plan; the matrix is not part of the plan or the spec | C-011 | UNSTATED | Yes |

## Summary
- Total structural differences: 3
- Total content differences: 11
- Total contradictions: 4
- Total unique contributions: 8
- Total shared assumptions surfaced: 6 (UNSTATED: 5, STATED: 0, CONTRADICTED: 1; A-004 is partly STATED)
- Findings matched across cards (same defect): 1 pair (V1.F4 = V2.F1 as C-001). All other findings are unique to one card (V1: F1, F2, F3, F5, F6, F7, F8; V2: F2, F3, F4).
- Taxonomy coverage: L1 = 4 points (S-001, S-002, S-003, A-004), L2 = 11 (C-002, C-005, C-007, C-008, C-009, C-010, C-011, X-002, X-004, A-003, A-006), L3 = 9 (C-001, C-003, C-004, C-006, X-001, X-003, A-001, A-002, A-005). The debate must cover all three levels.
- Highest-severity items: C-002, C-003, C-004, C-005, C-006
- total_diff_points for convergence = S 3 + C 11 + X 4 + A 6 = 24
- Similarity check: differences far exceed 10 percent of comparable items; debate is not skipped.
