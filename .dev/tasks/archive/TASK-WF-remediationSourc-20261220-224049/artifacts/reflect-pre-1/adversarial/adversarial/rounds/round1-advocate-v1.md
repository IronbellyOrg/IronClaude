## Position summary
Variant 1 (reviewer 1) has the strongest code tracing and the only stale-documentation finding. It has the right core finding (R1-F1) but misses the type-check gap that Variant 2 (reviewer 2) found. It also asserts full spec coverage, which is wrong for source.md:32. After merging, I expect two Blocking findings (the unrunnable Task 3 check, and the absent type check) and three Medium findings.

## Steelman of Variant 2 and Variant 3
**Variant 2.** The strongest version: the spec lists "No new lint or type errors introduced" (source.md:32) as an acceptance item. The plan's final gate (plan:94-98) runs pytest, `make lint` and `ruff format --check`. The Makefile `lint` target runs `lint-architecture` and `ruff check` only. A required acceptance item has no step behind it. Variant 2 is also the only card that noticed. Its qa-1 is correct that the before-fix check is unobservable, and its option "write the tests before the production edits" is a real fix. Its weakness is the label "Missing" for qa-1, plus qa-3 being traceability only.

**Variant 3.** The strongest version: it found two real gaps that nothing else caught. First, Task 5's second test never states where D2's contract file sits, and `_contract_for` needs a specific path. Second, no test pins the "whole token, never substring" rule from plan:20. It also argued the design is minimal, and that the blocked branch cannot be derived from `_freeze_codes` alone. That argument is correct: `E-RESUME-NEEDED` alone would otherwise flip. Its R3-1 is the same finding as mine with a better fix menu (reorder the tasks).

## Strengths claimed
1. **Code tracing.** R1-F1 and the `checked` list trace `policy_of`, rule 4 and `_freeze_codes` accurately. I read classify.py:184-190, 304-311 and 528-540 and they match.
2. **Stale documentation.** R1-F2 is the only card to notice that WORKER-CONTRACT.md:362 becomes false. I read it: "it still reads the exempt rows above as frozen". The fix makes that untrue for the four exempt codes.
3. **Consumer scan.** Variant 1 checked that report.py, observation.py, observe/view.py and contract.py read only the `policy` value, so no other file needs a change.
4. **Join logic.** Variant 1 verified `_contract_for` compares folders by set equality (classify.py:728-734), so `run` versus `run2` cannot mis-join. This is true.
5. **Case counts.** The 9 None and 8 frozen counts match plan:64-67, and the E-RESUME-NEEDED pin matches classify.py:536-539.
6. **Lowest-cost finding.** R1-F3 is correctly graded Note, and its code reading (the `other_codes` path) is right.

## Weaknesses identified in Variants 2 and 3
1. **qa-1 label.** "Missing" is the wrong reason. Nothing in source.md requires before-fix evidence. The plan wrote the check itself, so the plan's own acceptance check is the defect. That is Decision.
2. **qa-3 is not a plan defect.** It audits the review's own matrix. Line 17's "unknown, never not frozen" describes existing behaviour at report.py:652, not new work. Line 9's "never replaces an earlier freezing record" is covered in substance by Task 5 test 2 (plan:92). The matrix also misses that INF-008 is covered by plan:19 and plan:98, so the matrix is a weak instrument.
3. **R3-1 overclaims.** It says probe_before.txt shows "all nine of those rows" as frozen. I read the file and it has six None-expected rows (lines 1-6). The blocked E-SOURCE-MISSING, blocked E-LEGACY and `blocked_question` cases are not probed.
4. **R3-1 fix option 1.** Rewording to rely on probe_before.txt repeats that overclaim unless it says "six probed, three by code trace".
5. **R3-2 severity.** It is real, but the failure would be loud, not silent. The D2 assertion fails at the first run, so the executor repairs it immediately. Medium is right; qa-style Blocking would be too high.

## Concessions
1. **Spec coverage.** Variant 1's `checked` bullet 7 says the spec maps to Tasks 3-5 with "No Drift or Regression". That is wrong for source.md:32, and the coverage matrix flags it (INF-009, tasks "-").
2. **Task 5 contract path.** Variant 1's "required and present" for Task 5 treated the report folders as sufficient. The `contract()` helper defaults to `/sweep-root/.dev/reports/run/return-contract.yaml` (test_classify.py:154-159). Plan:92 gives D1's contract path but not D2's. R3-2 is right.
3. **probe_before line 12.** R1-F1 cites "lines 1-6 and 12". Line 12 is the blocked no-code control, which is frozen before and after. It is not a None case.
4. **Taxonomy misuse.** R1-F2 uses "Necessary deviation or Authorized expansion". Those are post-execution (UC-2) categories. In a pre-execution review this is not a deviation.
5. **No near-miss test.** I did not catch it.

## Shared assumptions
- **A-001: ACCEPT.** Plan:62 says "Depends on: Task 2", and `/sc:implement` runs tasks in written order. The classify.py edits are therefore already in place when Task 3 runs.
- **A-002: QUALIFY.** probe_before.txt is pre-fix evidence for six of the nine None cases (lines 1-6). The other three are frozen before the fix only by code trace: `_freeze_codes` returns those codes (classify.py:190), so `policy_of` returns frozen (classify.py:533-539). Any fix wording must say that.
- **A-003: ACCEPT.** `_STOP_CODE` (classify.py:109) is greedy, so `E-NO-SOURCES` and `E-LEGACY-X` are single tokens that fail equality against the four codes. One pre-existing edge: `E-NO-SOURCE-x` with a lowercase suffix would match as `E-NO-SOURCE`. It applies equally to `E-RESUME-NEEDED` today and is not worth a finding.
- **A-005: QUALIFY.** The lint baseline is unverified, and R3 says it was not run. Plan:97 requires `make lint` to pass in absolute terms, so the baseline matters there. The "no new type errors" criterion is a delta, so it needs a stated baseline that the plan never gives.

## Per-point stance table
| Point | Superior treatment | Final grade | One-line evidence |
|---|---|---|---|
| S-001 | none (identical) | NOT REAL | Same card schema in all three. |
| S-002 | combine | NOT REAL | The grade mix is what the merge resolves. |
| S-003 | V3 (depth), V1 (consumer scan) | NOT REAL | Form only. |
| C-001 | combine: V1/V3 fix, V3's reorder option | Blocking (Decision) | Plan:62 and 68 name an acceptance check that cannot be observed in task order. Correcting it changes that check. |
| C-002 | V2 | Blocking (Missing) | source.md:32 has no task. pyproject.toml:55 and :210 have mypy, but no Makefile, CI or pre-commit step runs it. Plan:94-98 omits it. |
| C-003 | V1 | Medium (follow-up) | WORKER-CONTRACT.md:362 goes stale. The edit is out of scope (source.md:31). |
| C-004 | V3 | Medium | The helper default path differs, `_contract_for` needs the folder (classify.py:728-742), and plan:92 gives no D2 path. |
| C-005 | V3 | Medium | Plan:20 requires whole tokens. Every case in plan:64 uses exact codes, and no near-miss pins the rule. |
| C-006 | V2 (weakly) | Note | Traceability of the review matrix, not a plan defect. |
| C-007 | V1 | Note | Behaviour is correct by trace (classify.py:533-536). The spec does not require the case. |
| C-008 | combine | NOT REAL | Both `checked` lists are accurate, and no finding. |
| X-001 | V2 | resolved for V2 | source.md:32 has no task, so Variant 1's "spec covered" is wrong. |
| X-002 | V3 | resolved for V3 | Plan:92 gives no D2 contract path. |
| X-003 | Decision (V1, V3) | resolved: Decision | The spec does not require before-fix evidence. The plan wrote its own check. |
| X-004 | neither | resolved: six of nine | probe_before.txt lines 1-6. Line 12 is a control. |
| A-001 | n/a | accept | Plan:62 "Depends on: Task 2". |
| A-002 | n/a | qualify | Six of nine probed. |
| A-003 | n/a | accept | classify.py:109 greedy token. |
| A-005 | n/a | qualify | Baseline unverified. |

## The six facts
1. **Task 3 bullet (plan:62 and 68): Blocking, Decision.** Plan:62 sets "Depends on: Task 2", so classify.py is fixed when Task 3 runs. Nothing restores the old code, and shared-stash rules discourage a stash. The bullet is a named acceptance check, and the grading rule blocks when correcting text changes one. The claim is true, but only six of nine None cases appear in probe_before.txt (lines 1-6). The impact is small, so this is the weakest Blocking.
2. **Type errors (source.md:32): Blocking, Missing.** pyproject.toml:55 lists `mypy>=1.0` as a dev dependency and :210 holds `[tool.mypy]`. Grep over pyproject.toml, the Makefile, `.github/workflows/*.yml` and `.pre-commit-config.yaml` finds mypy only in pyproject.toml. The Makefile's lint is `lint-architecture` plus `ruff check .`. Plan:94-98 never runs a type check, and the matrix row INF-009 shows no task. The type half of the acceptance item is not delivered.
3. **D2 contract path (plan:92): Medium.** `contract()` defaults to `/sweep-root/.dev/reports/run/...` (test_classify.py:156). `_contract_for` needs the path's parent to match the `--report-dir` folder, or exactly one row in the worktree (classify.py:728-742). With D1 and D2 both in `/w1`, a wrong path leaves D2 with no contract. The test would fail loudly, so the cost is one repair.
4. **Whole-token rule: Medium.** The rule is plan:20 and the plan's code uses tuple membership, which is equality. A substring variant would pass all 17 planned cases. A near-miss such as `E-NO-SOURCES` would catch it. Nothing named rests on it.
5. **WORKER-CONTRACT.md:362: Medium, follow-up candidate.** The sentence becomes untrue for the four exempt codes. The spec forbids editing the file (source.md:31), so the plan is correct to leave it. The follow-up belongs in the review's follow-up list, not in the plan.
6. **Coverage matrix (qa-3): Note.** It is a review artifact. The line-9 requirement is covered by Task 5 test 2. The "unknown" wording at report.py:652 is existing behaviour, not a deliverable.

I read all files listed in the brief, plus test_classify.py:137-175, 440-463 and 2200-2231. I changed nothing.
