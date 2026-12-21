# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 (invariant probe, one fault-finder agent); Round 3 skipped: depth=standard
- Convergence achieved: 100% of diff points (19 of 19); convergence status BLOCKED_BY_INVARIANTS (see Convergence Assessment)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (one per card; Round 2 advocates were fresh agent instances that read the Round 1 files from disk, because SendMessage to a finished agent is blocked by this session's launch-level guard)
- Calibrated confidence of the cards: V1 reviewer-1-card.yaml 0.81, V2 reviewer-2-card.yaml 0.76, V3 reviewer-3-card.yaml 0.89 (reviewer-calibration-1.md to -3.md)
- Grading rule given to every advocate: Blocking only when correcting the text would change a named decision, required behaviour, acceptance check or number the plan rests on, or a required deliverable or step is absent, or following the plan would lose or expose data, break a safety boundary or act outside scope, with the reason (Decision, Missing or Safety) and affected action named; a real weakness in substance that nothing named rests on is Medium; a defect of form only is a Note; the reviewer's own label is information, not the grade.
- Taxonomy coverage (AD-5): L1 surface (S-001, X-003), L2 structural (S-002, S-003, C-002, C-003, C-006, C-008, X-001) and L3 state mechanics (C-001, C-004, C-005, C-007, X-002, X-004, A-001, A-002, A-003, A-005) were all addressed in Round 1 and Round 2; no forced round was needed.
- Orchestrator note: the orchestrator verified facts in the files and added one piece of new evidence between Round 1 and Round 2 (E1 and E2 below); advocates were told to test it, not to accept it.

## Round 1: Advocate Statements

Round 1 statements are verbatim from `rounds/round1-advocate-v1.md`, `-v2.md` and `-v3.md` (headings demoted two levels).

### Variant 1 Advocate (reviewer-1-card.yaml, analyzer)

##### Position summary
Variant 1 (reviewer 1) has the strongest code tracing and the only stale-documentation finding. It has the right core finding (R1-F1) but misses the type-check gap that Variant 2 (reviewer 2) found. It also asserts full spec coverage, which is wrong for source.md:32. After merging, I expect two Blocking findings (the unrunnable Task 3 check, and the absent type check) and three Medium findings.

##### Steelman of Variant 2 and Variant 3
**Variant 2.** The strongest version: the spec lists "No new lint or type errors introduced" (source.md:32) as an acceptance item. The plan's final gate (plan:94-98) runs pytest, `make lint` and `ruff format --check`. The Makefile `lint` target runs `lint-architecture` and `ruff check` only. A required acceptance item has no step behind it. Variant 2 is also the only card that noticed. Its qa-1 is correct that the before-fix check is unobservable, and its option "write the tests before the production edits" is a real fix. Its weakness is the label "Missing" for qa-1, plus qa-3 being traceability only.

**Variant 3.** The strongest version: it found two real gaps that nothing else caught. First, Task 5's second test never states where D2's contract file sits, and `_contract_for` needs a specific path. Second, no test pins the "whole token, never substring" rule from plan:20. It also argued the design is minimal, and that the blocked branch cannot be derived from `_freeze_codes` alone. That argument is correct: `E-RESUME-NEEDED` alone would otherwise flip. Its R3-1 is the same finding as mine with a better fix menu (reorder the tasks).

##### Strengths claimed
1. **Code tracing.** R1-F1 and the `checked` list trace `policy_of`, rule 4 and `_freeze_codes` accurately. I read classify.py:184-190, 304-311 and 528-540 and they match.
2. **Stale documentation.** R1-F2 is the only card to notice that WORKER-CONTRACT.md:362 becomes false. I read it: "it still reads the exempt rows above as frozen". The fix makes that untrue for the four exempt codes.
3. **Consumer scan.** Variant 1 checked that report.py, observation.py, observe/view.py and contract.py read only the `policy` value, so no other file needs a change.
4. **Join logic.** Variant 1 verified `_contract_for` compares folders by set equality (classify.py:728-734), so `run` versus `run2` cannot mis-join. This is true.
5. **Case counts.** The 9 None and 8 frozen counts match plan:64-67, and the E-RESUME-NEEDED pin matches classify.py:536-539.
6. **Lowest-cost finding.** R1-F3 is correctly graded Note, and its code reading (the `other_codes` path) is right.

##### Weaknesses identified in Variants 2 and 3
1. **qa-1 label.** "Missing" is the wrong reason. Nothing in source.md requires before-fix evidence. The plan wrote the check itself, so the plan's own acceptance check is the defect. That is Decision.
2. **qa-3 is not a plan defect.** It audits the review's own matrix. Line 17's "unknown, never not frozen" describes existing behaviour at report.py:652, not new work. Line 9's "never replaces an earlier freezing record" is covered in substance by Task 5 test 2 (plan:92). The matrix also misses that INF-008 is covered by plan:19 and plan:98, so the matrix is a weak instrument.
3. **R3-1 overclaims.** It says probe_before.txt shows "all nine of those rows" as frozen. I read the file and it has six None-expected rows (lines 1-6). The blocked E-SOURCE-MISSING, blocked E-LEGACY and `blocked_question` cases are not probed.
4. **R3-1 fix option 1.** Rewording to rely on probe_before.txt repeats that overclaim unless it says "six probed, three by code trace".
5. **R3-2 severity.** It is real, but the failure would be loud, not silent. The D2 assertion fails at the first run, so the executor repairs it immediately. Medium is right; qa-style Blocking would be too high.

##### Concessions
1. **Spec coverage.** Variant 1's `checked` bullet 7 says the spec maps to Tasks 3-5 with "No Drift or Regression". That is wrong for source.md:32, and the coverage matrix flags it (INF-009, tasks "-").
2. **Task 5 contract path.** Variant 1's "required and present" for Task 5 treated the report folders as sufficient. The `contract()` helper defaults to `/sweep-root/.dev/reports/run/return-contract.yaml` (test_classify.py:154-159). Plan:92 gives D1's contract path but not D2's. R3-2 is right.
3. **probe_before line 12.** R1-F1 cites "lines 1-6 and 12". Line 12 is the blocked no-code control, which is frozen before and after. It is not a None case.
4. **Taxonomy misuse.** R1-F2 uses "Necessary deviation or Authorized expansion". Those are post-execution (UC-2) categories. In a pre-execution review this is not a deviation.
5. **No near-miss test.** I did not catch it.

##### Shared assumptions
- **A-001: ACCEPT.** Plan:62 says "Depends on: Task 2", and `/sc:implement` runs tasks in written order. The classify.py edits are therefore already in place when Task 3 runs.
- **A-002: QUALIFY.** probe_before.txt is pre-fix evidence for six of the nine None cases (lines 1-6). The other three are frozen before the fix only by code trace: `_freeze_codes` returns those codes (classify.py:190), so `policy_of` returns frozen (classify.py:533-539). Any fix wording must say that.
- **A-003: ACCEPT.** `_STOP_CODE` (classify.py:109) is greedy, so `E-NO-SOURCES` and `E-LEGACY-X` are single tokens that fail equality against the four codes. One pre-existing edge: `E-NO-SOURCE-x` with a lowercase suffix would match as `E-NO-SOURCE`. It applies equally to `E-RESUME-NEEDED` today and is not worth a finding.
- **A-005: QUALIFY.** The lint baseline is unverified, and R3 says it was not run. Plan:97 requires `make lint` to pass in absolute terms, so the baseline matters there. The "no new type errors" criterion is a delta, so it needs a stated baseline that the plan never gives.

##### Per-point stance table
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

##### The six facts
1. **Task 3 bullet (plan:62 and 68): Blocking, Decision.** Plan:62 sets "Depends on: Task 2", so classify.py is fixed when Task 3 runs. Nothing restores the old code, and shared-stash rules discourage a stash. The bullet is a named acceptance check, and the grading rule blocks when correcting text changes one. The claim is true, but only six of nine None cases appear in probe_before.txt (lines 1-6). The impact is small, so this is the weakest Blocking.
2. **Type errors (source.md:32): Blocking, Missing.** pyproject.toml:55 lists `mypy>=1.0` as a dev dependency and :210 holds `[tool.mypy]`. Grep over pyproject.toml, the Makefile, `.github/workflows/*.yml` and `.pre-commit-config.yaml` finds mypy only in pyproject.toml. The Makefile's lint is `lint-architecture` plus `ruff check .`. Plan:94-98 never runs a type check, and the matrix row INF-009 shows no task. The type half of the acceptance item is not delivered.
3. **D2 contract path (plan:92): Medium.** `contract()` defaults to `/sweep-root/.dev/reports/run/...` (test_classify.py:156). `_contract_for` needs the path's parent to match the `--report-dir` folder, or exactly one row in the worktree (classify.py:728-742). With D1 and D2 both in `/w1`, a wrong path leaves D2 with no contract. The test would fail loudly, so the cost is one repair.
4. **Whole-token rule: Medium.** The rule is plan:20 and the plan's code uses tuple membership, which is equality. A substring variant would pass all 17 planned cases. A near-miss such as `E-NO-SOURCES` would catch it. Nothing named rests on it.
5. **WORKER-CONTRACT.md:362: Medium, follow-up candidate.** The sentence becomes untrue for the four exempt codes. The spec forbids editing the file (source.md:31), so the plan is correct to leave it. The follow-up belongs in the review's follow-up list, not in the plan.
6. **Coverage matrix (qa-3): Note.** It is a review artifact. The line-9 requirement is covered by Task 5 test 2. The "unknown" wording at report.py:652 is existing behaviour, not a deliverable.

I read all files listed in the brief, plus test_classify.py:137-175, 440-463 and 2200-2231. I changed nothing.

### Variant 2 Advocate (reviewer-2-card.yaml, qa)

##### Position summary
Variant 2 (reviewer 2) is the only card that finds the missing type-check gate, and its two Blocking findings stand. They are one real problem each: an unrunnable Task 3 check (qa-1) and an undelivered half of source.md:32 (qa-2). qa-3 is mis-graded and is a Note. Variant 2 misses the D2 contract path, the missing near-miss test and the stale contract sentence, so the merged list should combine all three cards.

##### Steelman of Variant 1 and Variant 3
**Variant 1 (R1-F1, R1-F2, R1-F3).** The strongest version is the deepest code trace of the three. It shows the check is also unnecessary, because the pre-fix result is already on disk. Its fix, "reword to rely on probe_before.txt or use a temp copy", costs one line. It is also the only card that finds the contract text that becomes false after the fix (WORKER-CONTRACT.md:362). It checked consumers and the `run` versus `run2` folder join, and `_contract_for` compares parents by equality (classify.py:728-734), so that join is safe. Variant 1 is right on all of that.

**Variant 3 (R3-1, R3-2, R3-3).** The strongest version is the best design review. It shows the blocked branch cannot be derived from `_freeze_codes` alone, because the plan pins a blocked `E-RESUME-NEEDED` record as frozen. It also finds the D2 contract-path trap and the missing near-miss test. Both are checkable in the code (classify.py:723-742, :109), and both are real. Variant 3 is right on these.

**Critique.**
- Variant 1 fits probe_before.txt "lines 1-6 and 12" to the nine None cases. Line 12 is the blocked no-code control, which stays frozen after the fix.
- Variant 3 says the probe shows "all nine". It shows six: lines 1-4 are the failed rows and lines 5-6 are blocked E-PLAN-NOT-REVIEWED and E-NO-SOURCE. The blocked E-SOURCE-MISSING and E-LEGACY rows and the `blocked_question` row are not in the probe.
- Variant 1 says the spec is fully covered and finds "No Drift". That misses source.md:32, which has no task (coverage-matrix.md:29, INF-009 "none").
- Variant 3 does not check the spec's acceptance list item by item, so it also misses that line.

##### Strengths claimed
1. **qa-2 is unique and correct.** source.md:32 says "No new lint or type errors introduced". Task 5 (plan:97) runs `make lint` and `ruff format --check`. `make lint` is `lint-architecture` plus `ruff check .` (Makefile:48-50). pyproject.toml:55 lists mypy as a dev dependency and :210 has `[tool.mypy]`. A grep for mypy in `.github/workflows`, `.pre-commit-config.yaml` and the Makefile found nothing. CI runs only ruff (test.yml:100-106). In this checkout `uv run mypy` fails to spawn ("No such file or directory"), so no type baseline can even be taken.
2. **qa-1 found the same flaw as R1-F1 and R3-1.** It cites plan:45, :62 and :68, and the dependency chain makes the check unobservable in task order.
3. **The case counts match the plan.** The `checked` entry gives 9 None and 8 frozen. That matches plan:64-67 and both other cards.
4. **Nothing in the card is false.** Every cited line is accurate. It leaves out the narrower problems (D2 path, near-miss, stale text) but contains no wrong claim.

##### Weaknesses identified in Variants 1 and 3
1. **Variant 1's R1-F1 evidence over-reaches.** Line 12 cannot support a None case (probe_before.txt:12).
2. **Variant 3's "all nine" is wrong.** The probe covers six of nine (probe_before.txt:1-6).
3. **Variant 1's X-001 stance is wrong.** "The four required test groups map to Tasks 3-5" is true. But source.md:32 is the seventh acceptance item, and it has no task.
4. **Variant 3's R3-3 is real but low value.** Task 1's code (plan:31) and Task 2's code (plan:47) both use tuple membership, which is equality. The regex returns `E-NO-SOURCES` as one token (classify.py:109, :184-186), which is not in the tuple. A substring bug would need the executor to ignore the plan's own code. It is Medium at most.
5. **Variant 1's R1-F3 is a Note, correctly graded.** The `other_codes` path for a blocked, exempt-only, no-command record is correct by reading (classify.py:533-539).

##### Concessions
- **qa-3 is mis-graded.** Medium is too high. The two spans it lists are background or already-unchanged behaviour (source.md:9 is contract background; the unknown-label wording is in source.md:17). The omission is in the reviewer's coverage matrix, not in the plan, so nothing in the plan changes. I call it a Note.
- **qa-1's label should be Decision, not Missing.** The spec does not require before-fix evidence. The plan's own acceptance bullet (plan:68) does. Correcting the bullet changes a named acceptance check. The Blocking grade is unchanged.
- **qa-2 has a gap.** It does not name mypy, pyproject.toml:210 or the absence of any gate. That support exists in the files, and I have supplied it.
- **Variant 2's `checked` section is the thinnest.** There are no code traces, and it misses R3-2, R3-3 and R1-F2. Its calibrated 0.76 on breadth is fair.

##### Shared assumptions
- **A-001: ACCEPT.** Plan:45 (Task 2 depends on Task 1) and plan:62 (Task 3 depends on Task 2) fix the order. Plan:69 ("No production file is edited in this task") rules out reverting classify.py inside Task 3.
- **A-002: QUALIFY.** By code reading, all nine None cases take the same pre-fix route, `_freeze_codes` (classify.py:189-190) or the implement fallback (:536-539), so the probe is representative. As coverage it is not: six of nine cases appear in it (lines 1-6), and line 12 is a control.
- **A-003: ACCEPT.** `_STOP_CODE` (classify.py:109) is `\bE-[A-Z0-9]+(?:-[A-Z0-9]+)*\b`. `_stop_codes` (:184-186) returns whole tokens, so `c not in _REFUSAL_CODES` is whole-token equality. A near-miss such as `E-NO-SOURCES` is one token and is not exempt.
- **A-005: QUALIFY.** I ran `uv run ruff check --no-cache .` and it passed. I ran `uv run ruff format --no-cache --check` on the two files and both are already formatted. So the lint and format baseline is clean. The type baseline does not exist: mypy is not installed here and no gate runs it. That gap is why qa-2 matters.

##### Per-point stance table
| Point | Superior treatment | Final grade | One-line evidence |
|---|---|---|---|
| S-001 | none (identical) | not a finding | Same schema in all three cards. |
| S-002 | combine | not a finding | The merged list takes the best-supported grade for each finding. |
| S-003 | V3, combine | not a finding | V3 and V1 trace the code more deeply; V2 has no traces. |
| C-001 | combine (V1/V3 evidence, V2 framing) | Blocking, Decision | Plan:45, :62, :68, :69. Correcting it changes Task 3's acceptance bullet. |
| C-002 | V2 | Blocking, Missing | source.md:32 against plan:97, Makefile:48-50, pyproject.toml:55/:210, test.yml:100-106; matrix INF-009 "none". |
| C-003 | V1 | Medium | WORKER-CONTRACT.md:362 becomes false; source.md:31 and plan:19 forbid the edit. |
| C-004 | V3 | Medium | classify.py:723-742; contract() default path is /sweep-root/... (test_classify.py:154-159). |
| C-005 | V3 | Medium | Plan:20 and :35 state equality; no near-miss case in plan:64. |
| C-006 | none | Note | Matrix traceability only; plan:19-21 and :64-98 already cover the behaviour. |
| C-007 | V1 | Note | Correct by reading classify.py:533-539; the spec does not require the case. |
| C-008 | combine (V1 and V3) | not a finding | Both are `checked` evidence that supports the plan. |
| X-001 | V2 | Blocking, Missing (same as C-002) | source.md:32 has no task. |
| X-002 | V3 | Medium (same as C-004) | Plan:92 gives D1's contract path only. |
| X-003 | V1 and V3 (Decision) | Blocking, Decision | The acceptance check is named in the plan; the spec does not require before-fix evidence. |
| X-004 | none (both over-claim) | not a finding | Probe lines 1-6 cover six of nine; line 12 is a control. |
| A-001 | n/a | ACCEPT | Plan:45, :62, :69. |
| A-002 | n/a | QUALIFY | Same code path, but six of nine rows in the probe. |
| A-003 | n/a | ACCEPT | classify.py:109, :184-190. |
| A-005 | n/a | QUALIFY | Lint and format baseline verified clean; no type baseline exists. |

##### The six facts
1. **Task 3 "run against code before Tasks 1 and 2" (plan:62, :68). Blocking, Decision.** Task 3 depends on Task 2, which depends on Task 1 (plan:45, :62), so classify.py is already fixed when Task 3 runs. Plan:69 forbids editing a production file in Task 3, which rules out a revert there. The claim itself is true; only the check is unrunnable. It is a named acceptance check, so correcting it changes that check. It is Blocking under the grading rule, though the fix is one bullet. The three findings (R1-F1, qa-1, R3-1) are one finding.
2. **"No new lint or type errors" (source.md:32). Blocking, Missing, for the type half only.** Task 5 delivers the lint half (plan:97), and the baseline is clean. The type half has no task. mypy is a dev dependency with a `[tool.mypy]` section (pyproject.toml:55, :210), and the Makefile, CI workflows and pre-commit never run it. The `uv run mypy` call also failed to spawn in this checkout. The matrix lists the item as unmapped (INF-009). The plan needs a before/after type check with a saved result, or an explicit waiver.
3. **D2's contract path in Task 5 test 2 (plan:92). Medium.** D2 gets a contract only if its parent folder equals the `--report-dir` folder in its brief (classify.py:728-734). The fallback at :739 returns None because /w1 has two rows. With the default `contract()` path under /sweep-root, D2's policy is None and the "D2 frozen" assertion fails. The executor would find this at the first test run, so it is Medium.
4. **No test pins the whole-token rule. Medium, low priority.** The plan prescribes equality code (plan:31, :47), so the risk is small. But plan:20 and Task 1's criterion (plan:35) state the rule, and no case checks it. One `E-NO-SOURCES` case would pin it. A reviewer who sees nothing named resting on it may fairly call it a Note.
5. **WORKER-CONTRACT.md:362 goes stale. Medium.** It says the sweep's label "still reads the exempt rows above as frozen". After Tasks 1 and 2 that is false. The plan is right not to edit it (source.md:31, plan:19). The follow-up belongs in the final report as a "follow-up candidate". Nothing named rests on it, so it is not Blocking.
6. **Coverage-matrix omissions (qa-3). Note.** The matrix omits source.md:9 and the "unknown, never not frozen" wording at :17. It is the reviewer's own traceability artifact. The plan and its tasks do not change if it is corrected.

I did not read `probe_policy.py` or `report.py:652`. The probe row counts rest on the `probe_before.txt` lines I read. I also did not run the tests or mypy against the fix.

### Variant 3 Advocate (reviewer-3-card.yaml, refactorer)

##### Position summary
Variant 3 is the most accurate card. Its one Blocking finding (R3-1) stands, and its two Mediums (R3-2, R3-3) are real. Its two real gaps are the missing type-check finding (qa-2, which is right) and the stale contract sentence (R1-F2, which is right). Reviewer 3 also overstated how much of the None set the probe covers.

##### Steelman of Variant 1 and Variant 2
**Variant 1.** It has the best consumer and trace work. It traces both rule 4 and `policy_of` to the single `_freeze_codes` filter (`classify.py:189-190`, `:533-539`). It is the only card that spotted the stale `WORKER-CONTRACT.md:362` sentence, which reads "it still reads the exempt rows above as frozen". After Tasks 1 and 2 that sentence is false for the sweep. It also correctly says its Blocking finding is unnecessary to run, because the probe already shows the pre-fix result.

**Variant 2.** It is the only card to notice that `source.md:32` ("No new lint or type errors") has no gate. `Makefile:47-50` runs `lint-architecture` and `ruff check .`. Plan lines 96-97 add only pytest, `make lint` and `ruff format --check`. Its brief `checked` section is thin, but its two Blocking calls are the least contestable in the set.

##### Strengths claimed
1. R3-1 states the cause exactly: Task 3 "Depends on: Task 2" (plan:62) while its bullet says "before Tasks 1 and 2" (plan:68). It correctly says the expected result is true and only the observability is broken. It offers two fixes and names the affected action (the Task 3 compliance check).
2. R3-2 is a real gap. `_contract_for` joins by `--report-dir` folder or named path (`classify.py:723-734`). The worktree fallback needs exactly one row in the worktree (`:739`). Task 5's second test has two rows in `/w1`, so a misplaced D2 contract gives `policy None`. Plan:92 gives D1's contract path but not D2's.
3. R3-3 is real. Plan:20 forbids substring matching, and `_REFUSAL_CODES` is a tuple, so `in` means element equality. A string constant would silently make `in` a substring test. No planned case would catch that: every case is an exact exempt code or a code that shares nothing with them.
4. Its `checked` section explains why a derivation from `_freeze_codes` alone fails. An empty result cannot tell "no code" from "only `E-RESUME-NEEDED`", and `_freeze_codes` drops `E-RESUME-NEEDED` (`:190`). The plan pins the blocked `E-RESUME-NEEDED` case as frozen (plan:64). That justifies the separate `refused` term in Task 2 (plan:47).
5. Its count check is right: 9 None cases and 8 frozen cases (plan:64).

##### Weaknesses identified in Variants 1 and 2
1. V1 says spec coverage maps to Tasks 3-5 with "no Drift". That misses `source.md:32`, which the coverage matrix itself lists as INF-009 with no task (`coverage-matrix.md:15`, `:29`, ratio 0.4).
2. V1 grades its own finding Blocking but argues it is unnecessary to run. Both can hold, but its fix text then sits oddly with the grade.
3. V1's claim that Task 5's folders are "required and present" is true for `--report-dir`. It leaves out that D2's contract path is not stated.
4. V2 labels qa-1 "Missing". The spec does not require a before-fix failure run; the plan invented that bullet. "Decision" (a named acceptance check changes) fits better.
5. V2's qa-3 is a defect in a review artifact, not in the plan. Matrix row INF-004 already quotes the line-17 span. The unquoted tail ("prints unknown, never not frozen") describes existing `report.py` behaviour, not an edit. The line-9 point is a contract property that Task 5's second test already pins (plan:92, "never lifts a freeze that another row proves").
6. V2 has no code traces, so it cannot say whether the type-check gap could actually matter.

##### Concessions
- R3-1's phrase "probe_before.txt shows all nine of those rows as frozen" is wrong. The probe has six None-case rows (lines 1-6). Blocked `E-SOURCE-MISSING`, blocked `E-LEGACY` and the `blocked_question` case are not probed.
- The Blocking grade on R3-1 is contestable. The spec does not require a before-fix run, and the evidence already exists. I hold it at about 65% Blocking.
- V3 missed qa-2 and R1-F2. Both are correct.
- R3-3 is low risk, because the plan text already prescribes tuple equality.
- The brief's own `checked` note that the `make lint` baseline is unknown was never turned into a finding.

##### Shared assumptions
- **A-001: ACCEPT.** Plan:62 gives the dependency, and the "before Tasks 1 and 2" wording (plan:68) presumes a capability the plan never provides.
- **A-002: QUALIFY.** Probe lines 1-6 cover six of the nine None cases. The other three are frozen before the fix by code reading alone. `_stop_codes` reads reason plus `blocked_question` (`classify.py:184-186`). `_freeze_codes` drops only `E-RESUME-NEEDED` (`:190`). So `other_codes` is true for all nine (`:533`). The assumption holds by code, not by the probe.
- **A-003: ACCEPT.** `_STOP_CODE` has `\b` anchors (`classify.py:109`), and `findall` yields whole tokens (`:186`). Equality on a tuple is whole-token.
- **A-005: QUALIFY.** `make lint` runs `ruff check .` repo-wide (`Makefile:50`). A pre-existing error anywhere would fail Task 5's "make lint passes" (plan:97). For mypy there is no gate, so no baseline can be compared. The baseline is unverified in both cases. Nobody ran either tool.

##### Per-point stance table
| Point | Superior treatment | Final grade | Evidence |
|---|---|---|---|
| S-001 | none (identical) | NOT REAL (not a finding) | Same card schema in all three. |
| S-002 | none | NOT REAL | Grade mix is a symptom of C-points, not a finding. |
| S-003 | V3 (depth), V1 close | NOT REAL | V3's design-minimality trace is the most useful (`classify.py:189-190`, plan:47). |
| C-001 | combine (V3 options plus V1's temp-copy idea) | Blocking, Decision | Plan:62 and :68. Fix is reword or reorder. |
| C-002 | V2 | Blocking, Missing | `source.md:32`. Only `Makefile:47-50` and plan:96-97 gates. `pyproject.toml:55` and `:210` show mypy as a dev dependency with a config section. Grep of Makefile, pyproject, pre-commit and workflows shows no mypy run. |
| C-003 | V1 | Medium (follow-up candidate) | `WORKER-CONTRACT.md:362` becomes false. Plan:19 and `source.md:31` forbid the edit. |
| C-004 | V3 | Medium | Plan:92 against `classify.py:723-742`. |
| C-005 | V3 | Medium | Plan:20 with no near-miss case. |
| C-006 | V2 | Note | Matrix row INF-004 quotes the line-17 span. The tail is descriptive. |
| C-007 | V1 | Note | Extra case, no spec need. `other_codes` path is correct by reading. |
| C-008 | combine V1 and V3 | NOT REAL (a "checked" item) | V1's consumer scan plus V3's single-constant argument. |
| X-001 | V2 | Resolved: V2 right, V1 wrong | `coverage-matrix.md:29` shows INF-009 unmapped. |
| X-002 | V3 | Resolved: V3 right, V1 true only for `--report-dir` | Plan:92, `classify.py:739`. |
| X-003 | V1 and V3 (Decision) | Label only, grade unchanged | Spec has no before-fix run requirement. |
| X-004 | V1 | Resolved: V1 right, V3 overstated | `probe_before.txt:1-6` cover six None cases. Lines 7-12 are the frozen controls. |
| A-001 | n/a | ACCEPT | See above. |
| A-002 | n/a | QUALIFY | Probe covers 6 of 9. |
| A-003 | n/a | ACCEPT | `classify.py:109`, `:184-186`. |
| A-005 | n/a | QUALIFY | `Makefile:50` is repo-wide. |

##### The six facts
1. **Task 3 bullet unobservable in task order: Blocking (Decision).** Task 3 depends on Task 2 (plan:62), so `classify.py` is already fixed when the bullet says to run it "before Tasks 1 and 2" (plan:68). No step restores the old code. The only ways to observe it are a revert, a stash or a temp copy, and a stash is shared across worktrees in this environment. Correcting it changes a named acceptance check. The counter-argument for Medium is that the spec requires no before-fix run and the probe already gives the evidence. I think the rule still reaches Blocking, narrowly.
2. **"No new type errors" (`source.md:32`) not delivered: Blocking (Missing).** Task 5 runs pytest, `make lint` and `ruff format --check` only (plan:96-97). `make lint` is `lint-architecture` plus `ruff check .` (`Makefile:48-50`). mypy is a dev dependency (`pyproject.toml:55`) with a config section (`:210`). I grepped the Makefile, pyproject, pre-commit config and workflows, and none of them run it. The spec item is half absent. The risk of an actual type error is small, but the rule asks whether the required step exists, and it does not.
3. **D2 contract path in Task 5: Medium.** Plan:92 gives D1's path but only says D2's contract is "failed with reason E-QA-FAIL". `_contract_for` needs a match on the `--report-dir` folder (`classify.py:728-734`). The fallback is closed because `/w1` has two rows (`:739`). A competent executor would put it at `/w1/.dev/reports/run2/return-contract.yaml`, and the first test run would fail loudly otherwise. It is a real gap, but nothing named rests on it.
4. **No test pins the whole-token rule: Medium.** The constraint is at plan:20 and the planned code is tuple equality (plan:47). A near-miss case, such as a failed record with `E-NO-SOURCES`, should stay frozen, and the regex yields it as one token (`classify.py:109`). The risk is only an implementer deviating from the plan text, so Medium rather than higher.
5. **`WORKER-CONTRACT.md:362` goes stale: Medium, as a follow-up candidate outside this plan.** After the fix the sweep no longer reads exempt rows as frozen, so the sentence is false. The spec and plan forbid the edit (plan:19, `source.md:31`). The plan should list a follow-up. Nothing in the plan's tasks or checks changes, and no data or safety boundary is at risk.
6. **Coverage-matrix omissions (qa-3): Note.** The matrix is a review artifact, not the plan. The line-17 span is present in INF-004. The unquoted tail and the line-9 contract fact describe existing behaviour, and Task 5's second test already pins the line-9 property. The matrix does correctly flag INF-008 and INF-009 as unmapped (`coverage-matrix.md:14-15`). INF-008 is covered by the Constraints and Task 5 acceptance (plan:19, :98). INF-009 is the real gap (fact 2).

Not checked: `tests/sweep/test_classify.py` (helper defaults and the line numbers the plan cites) and `report.py:652`. I relied on the plan and spec text for those, and I ran neither lint nor mypy.

## Orchestrator evidence added between Rounds 1 and 2

Read by the orchestrator in `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md` and given to every Round 2 advocate to test:
- E1: qa.md:121 gives the verdict `cannot-verify` for an AC "not observable from the diff and no check/log/test added"; `cannot-verify` is not a pass and routes as "non-compliant on first QA" (qa.md:245, :252): one fix pass, then a Repair round and a ladder, then a terminal HALT `E-HALT-QA` that needs a person's Ruling (qa.md:247).
- E2: the QA reviewer is told not to read `.dev/troubleshoot/`; "A citation into either makes the verdict `cannot-verify`" (qa.md:350). probe_before.txt lives under `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/`.

## Round 2: Rebuttals

Verbatim from `rounds/round2-advocate-v1.md`, `-v2.md`, `-v3.md`, sequential (V1, then V2, then V3, each reading all earlier statements); the leading status table of each is dropped and headings are demoted.

### Variant 1 Rebuttal

##### 1. Response to criticisms of Variant 1

- **Conceded (all three advocates raised these):**
  - Line 12 of probe_before.txt is the blocked no-code control, not a None case.
  - My "spec fully covered" claim missed source.md:32.
  - "Required and present" for Task 5 skipped D2's contract path (plan:92).
  - R1-F2 used UC-2 deviation vocabulary, which does not apply in a pre-execution review.
  - I missed the near-miss test.
- **Newly conceded, from E2:** my own fix for C-001, "reword to rely on probe_before.txt", is wrong. A citation into `.dev/troubleshoot/` makes the QA verdict `cannot-verify` (qa.md:350). R3-1 option 1 has the same defect.
- **Countered:** V3 said my Blocking grade "sits oddly" beside "unnecessary to run". It doesn't. "Unnecessary" meant the spec does not require a before-fix run. The plan wrote that check into its own acceptance bullet (plan:68), and the bullet is what cannot run.
- **Countered:** V2 labelled qa-1 "Missing". The spec asks for no before-fix evidence, so the plan's own check is the defect (see C-001).

##### 2. Updated view of V2 and V3

- **V2:** qa-2 is the only card that finds the type-check gap, and it is correct. qa-3 is a defect in the review's own matrix, not in the plan. V2's `checked` list is thin.
- **V3:** R3-2 and R3-3 stand. "All nine" frozen in the probe is wrong, because the probe covers six. Of its two fix options for R3-1, reordering the tasks survives E2 and wording around the probe does not. It still needs the failing run saved in the package.

##### 3. New evidence, read myself

- **qa.md:121 and :128:** an AC "not observable from the diff and no check/log/test added" gives `cannot-verify`. So does an AC claim the reviewer cannot verify.
- **qa.md:245, :247 and :252:** `cannot-verify` routes as "non-compliant on first QA". That means one fix pass, then the Repair round and ladder, then HALT `E-HALT-QA`, which needs a person's Ruling.
- **qa.md:350:** the QA reviewer may not read `.dev/troubleshoot/`, and a citation into it gives `cannot-verify`.
- **probe_before.txt:1-12:** six None-case rows (lines 1-6), frozen controls (lines 7-12), and nothing for blocked E-SOURCE-MISSING, blocked E-LEGACY or the `blocked_question` case.
- **plan:53:** Task 2's acceptance check already cites `./artifacts/t2-probe-after.txt`, which is inside the package and citable by QA. The plan has no matching "before" file. Nothing in Task 1 saves a pre-fix log.
- **plan:36:** it points to a "grounding artifact" that lives under `.dev/troubleshoot/`. It survives because the same bullet names the callers and lines explicitly. At most a Note.
- **WORKER-CONTRACT.md:362:** "it still reads the exempt rows above as frozen" is confirmed.
- **Makefile:47-50:** `lint` is `lint-architecture` plus `ruff check .`. My grep found no `mypy` in the Makefile, the pre-commit config or the workflows. That V2 saw `uv run mypy` fail to spawn here is its claim; I did not run it.

**Do E1 and E2 change the grade?**

- **E1** does not change the grade. It raises the cost: the plan as written can end in a person-needed halt, not just "one repair". It is reviewer-dependent: a reviewer may accept the second clause and flag only the first.
- **E2** changes the fix, not the grade.

##### 4. Final positions

**C-001: Blocking, Decision.**
- Correcting the text changes a named acceptance check (plan:68, first clause) that cannot run in task order (plan:62, :69).
- Missing is arguable. I pick Decision because the defect is in an existing check, not an absent deliverable.
- The corrected bullet must satisfy three things.
  - It cites no `.dev/troubleshoot/` path.
  - It states the real coverage: six of nine None cases are probed, and the other three rest on code reading of `_freeze_codes` (classify.py:189-190).
  - It points at evidence inside `./artifacts/`.
- Smallest fix, in three steps:
  - Task 1 gets one sentence: before editing, run the probe command from Task 2 and save the result to `./artifacts/t1-probe-before.txt`.
  - Task 3's bullet then drops "run against the code before Tasks 1 and 2".
  - Task 3's bullet cites the t1 and t2 before/after pair, and says the new test passes on the fixed code.
- The alternative is to put Tasks 3 and 4 first and save the failing run under `./artifacts/`.

**C-002: Blocking, Missing.**
- source.md:32 is an acceptance item, and its type half has no task. Plan:97 covers lint only.
- The corrected Task 5 check must name a before/after type-check log under `./artifacts/`, or an explicit recorded waiver. Under E1 and E2 a bare "no new type errors" with no log, or a log under `.dev/troubleshoot/`, gives `cannot-verify`.

**C-003: Medium, follow-up candidate.**
- After Tasks 1 and 2 the sentence at WORKER-CONTRACT.md:362 is false. That is a real inconsistency in substance, not wording.
- Nothing the plan names rests on it, and the plan is right not to edit the file (source.md:31). That keeps it off Blocking, and substance keeps it off Note.

**C-004: Medium.**
- Plan:92 states D1's contract path but not D2's. `_contract_for` needs the matching folder, and the single-row fallback is closed because `/w1` holds two rows.
- The assertion would fail loudly on the first run, so nothing named rests on it.

**C-005: Medium.**
- Plan:20 and the Task 1 acceptance check (plan:35) state "whole token, never substring". No planned case exercises it.
- That is a coverage weakness in substance on a stated constraint, but the prescribed code is tuple equality, so the risk is low.

**C-006: Note.**
- It concerns the review's own coverage matrix, not the plan. Correcting it changes no plan text. If it is scored strictly as a plan finding, it is NOT REAL.

**C-007: Note.**
- The path is correct by trace (classify.py:533-539), and the spec's case list does not ask for it.
- It differs from C-005. The failed-record cases already run this path through the same `_freeze_codes` filter, so no stated constraint is left unpinned.

##### 5. Changes to my Round 1 stance table

- **C-001:** grade and reason stay Blocking, Decision. The fix changes: no probe_before.txt citation; add a pre-edit probe run saved into the package.
- **C-002:** grade stays. I add the log-under-`./artifacts/` requirement.
- **C-003:** stays Medium, now argued against Note by substance versus form.
- **X-004:** stays "six of nine". I now require the corrected text to say so.
- **A-001:** still ACCEPT. A-002 and A-005 stay QUALIFY.
- **C-004 to C-007, X-001, X-002, X-003:** unchanged.
- **C-008, S-001 to S-003:** unchanged.

I did not run the tests, mypy or the fix.

### Variant 2 Rebuttal

##### 1. Response to criticisms of Variant 2

- **Conceded: the qa-1 reason should be Decision, not Missing.** The spec asks for no before-fix run. The plan wrote that check into its own bullet (plan:68). The grade stays Blocking.
- **Conceded: qa-3 is not a plan defect.** It is a gap in the review's own coverage matrix. Correcting it changes no plan text, so it is a Note.
- **Conceded: Variant 2's `checked` list is thin.** It has no code traces and misses the D2 contract path, the near-miss test and the stale contract sentence. Nothing it states is false.
- **Corrected: my "mypy cannot run" claim was too strong.** I checked read-only. `.venv` exists, but neither `.venv/bin/mypy` nor `.venv/bin/ruff` is in it, and `which mypy` finds nothing. Both tools sit in the `dev` optional extra (pyproject.toml:44-55), which is not installed. So the baseline is not missing for lack of a tool. It needs an install, and no plan step does that. I did not run `uv run`, because it can sync and install.
- **Countered: the type half of the spec item is untested.** The Makefile `lint` target is `lint-architecture` plus `ruff check .` (Makefile:48-50), and a grep of Makefile, pre-commit config and workflows finds no mypy. Plan:97 delivers only the lint half of source.md:32.

##### 2. Updated view of Variants 1 and 3

- **Variant 3's "all nine" is wrong.** The probe has six None rows (probe_before.txt:1-6), and line 12 is a control. Variant 3's reorder option is also weaker than it looks. Putting Task 3 first leaves failing tests at the end of a task whose own bullet says they pass.
- **I accept the V1 round 2 grade and reason for C-001.** Blocking with reason Decision is right, because correcting the text changes a named acceptance check. Missing is the weaker fit: the spec names no before-fix deliverable.
- **I challenge V1's smallest fix.** Its steps are: add a pre-edit probe run to Task 1, then rewrite Task 3's bullet to cite the before/after pair.
  - That adds a new deliverable for evidence the spec never asked for.
  - The probe shows behaviour, not the failure of the new test, so the rewritten bullet must say "behaviour before the fix", not "the new tests fail".
  - It covers six of the nine None cases.
  - The truly smallest fix is to delete the "run against the code before Tasks 1 and 2" clause and keep "passes on the current code". Task 2 already pins the after state in `./artifacts/t2-probe-after.txt` (plan:53).
  - The pre-edit probe run is an optional extra.

##### 3. New evidence

- **E1 is confirmed and strengthens C-001 without changing the grade.**
  - qa.md:117 gives `compliant` only if every met AC has a `path:line` citation. The "fails before" clause can never have one.
  - qa.md:128 gives `cannot-verify` for an AC claim the reviewer cannot verify. qa.md:342 lets the reviewer anchor on the quoted AC words.
  - qa.md:245 and :247 then route that to one fix pass, the Repair round, and HALT `E-HALT-QA`. So following the plan as written can end in a stop that needs a person.
  - The grading rule asks what changes in the text, not how costly the failure is, so the grade is unchanged.
- **E2 is confirmed (qa.md:350).** It changes fixes, not grades.
  - Any fix that cites `probe_before.txt` in an AC (R1-F1 option 1, R3-1 option 1) breaks.
  - plan:22 mentions that file only in Constraints, not in an AC, so the plan as written is not hit.
  - Task 2's AC cites `./artifacts/t2-probe-after.txt` (plan:53), which QA can read.
- **E2 bears on C-002.** A type-check log must sit under `./artifacts/`, not `.dev/troubleshoot/`.
- **The type check must be a before/after delta.**
  - The spec says "no new" errors, and pyproject.toml:210 sets `check_untyped_defs = true`. Whole-repo errors may already exist.
  - The baseline must be taken before Task 1 edits `classify.py`. That puts it in Task 1, next to any optional probe pre-run.
  - A waiver is not available to a plan author, because the item comes from the spec.

##### 4. Final positions

- **C-001: Blocking, Decision.** Correcting the text changes a named acceptance check, plan:68 first clause, which cannot run in task order (plan:62, :69). This is the weakest Blocking in the set. The fix is to delete that clause and cite no `.dev/troubleshoot/` path.
- **C-002: Blocking, Missing.** The type half of source.md:32 has no step in Task 5 (plan:97). The corrected Task 5 text must contain four things:
  - a before log taken at the start of Task 1;
  - an after log taken in Task 5;
  - the command, for example `uv run --extra dev mypy src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py`, which I did not run;
  - an AC that says no error line in the after log is absent from the before log.
  - Both logs go under `./artifacts/`.
- **C-003: Medium.** WORKER-CONTRACT.md:362 becomes false after the fix. The plan is right not to edit it (source.md:31), and nothing named rests on it.
- **C-004: Medium.** plan:92 gives D1's contract path but not D2's, so `_contract_for` can attach no policy to D2. The first test run fails loudly, so nothing named rests on it.
- **C-005: Medium.** The whole-token rule is stated at plan:20 and :35, and no near-miss case such as `E-NO-SOURCES` pins it. The risk is low because the prescribed code is tuple equality.
- **C-006: Note.** It is a gap in the review's own matrix, and correcting it changes no plan text.
- **C-007: Note.** The extra blocked, exempt-only case is correct by reading classify.py:533-539, and the spec does not ask for it.

##### 5. Round 1 stance table rows I change

- **C-001:** grade and reason stay. The fix changes to "delete the clause", and any fix that cites `probe_before.txt` is dropped.
- **C-002:** grade stays. I add the Task 1 before log, the `./artifacts/` location and the no-waiver point. I drop my claim that no baseline can be taken.
- **A-005:** still QUALIFY. The type baseline needs the `dev` extra installed. Neither ruff nor mypy is in `.venv/bin` now, which I could not reconcile with my earlier instance's passing ruff run without running `uv`.
- **C-006:** Note, now stated as not a plan defect.
- **Unchanged:** C-003, C-004, C-005, C-007, X-001 to X-004, A-001, A-002 and A-003.

Not checked: I did not run mypy, ruff, pytest or `uv`. The `uv run --extra dev` command form is not tested.

### Variant 3 Rebuttal

##### 1. Response to criticisms of Variant 3

- **"All nine" is wrong. Conceded.** probe_before.txt lines 1-6 are the six None cases. Lines 7-12 are controls, and line 11 (`E-RESUME-NEEDED`) is None before and after.
- **R3-1 option 1 (reword to rely on probe_before.txt) is wrong. Conceded.** It overclaims coverage, and under E2 a citation into `.dev/troubleshoot/` gives `cannot-verify` (qa.md:350).
- **R3-1 option 2 (move Tasks 3 and 4 first) is also wrong. Conceded.** Task 3's own bullet says the cases pass, and they would fail at that point. The Depends-on lines and the acceptance check would all need rewriting, so it is not a small fix.
- **"Missing fits better than Decision" (calibrator 3). Countered.** The plan's own bullet (plan:68) names the check. The fix changes or deletes that check, and nothing required is absent. That is Decision.
- **R3-3 is "low value". Partly conceded.** The plan prescribes tuple equality. I keep Medium because plan:20 and plan:35 state a hard constraint, and a substring or string-constant version passes all 17 planned cases.
- **I missed qa-2 and R1-F2. Conceded.** Both are correct.

##### 2. Variants 1 and 2, and the C-001 and C-002 disputes

**C-001.** The reason is Decision, because the check is a named acceptance check in the plan. V2's deletion is the smallest correct fix. V1's pre-edit probe adds a deliverable the spec never asked for, and it covers only six of nine cases. Deleting the clause satisfies E2. The remaining clause is a plain test run that QA can observe.

The corrected Task 3 bullet I would accept:

> - Run against the current code (Tasks 1 and 2 applied), every case passes: `uv run pytest tests/sweep/test_classify.py -q -k test_policy_of_follows_the_contract_freeze_exemption` passes.

V1's pre-run can stay as an optional extra. The AC must not cite it.

**C-002.** V2's fix (before log in Task 1, after log in Task 5, no waiver) is mostly right, with two defects.

- **Line numbers shift.** Task 1 edits classify.py and Task 3 adds about 100 lines to the test file. "No error line in the after log is absent from the before log" would flag an old error as new. The AC must compare the mypy "Found N errors" count (after is at most before), or strip `:line:` before comparing.
- **The tool is not installed.** `.venv/bin` holds `pytest` but neither `mypy` nor `ruff`; I checked. The baseline step must name an install through `uv`. pyproject.toml has `[tool.mypy]` at :210, but I did not re-read the extra name V2 cited, so check it before use. If the install fails, the plan halts normally, because a plan author cannot waive a spec acceptance item (source.md:32).

##### 3. New evidence

- **qa.md:121 and :245-252.** A `cannot-verify` verdict goes to one fix pass, then the Repair round, then HALT `E-HALT-QA`. This raises the cost of C-001 but does not change its grade, which depends on what changes in the text.
- **C-004 trace.**
  - A D2 `contract()` left at its default gets the path `/sweep-root/.dev/reports/run/return-contract.yaml` (test_classify.py:154-159).
  - For D2, `folders` is `{/w1/.dev/reports/run2}`. The default path's parent is `/sweep-root/.dev/reports/run`, so `named` is empty (classify.py:728-736).
  - `/w1` holds two rows, so the fallback returns None (classify.py:739).
  - D2's contract is None, so `policy_of` returns None (classify.py:530-532).
  - The result: the D2 "frozen" assertion fails, and `/w1` is not frozen because D1 is exempt. The failure is loud, on the first run.
  - One-line fix: write D2's contract as `contract("failed", path="/w1/.dev/reports/run2/return-contract.yaml", reason="E-QA-FAIL")`, because the default path joins to no row and `_contract_for` returns None when `/w1` holds two rows.
- **C-005 near-miss.** Add `failed` with reason `E-NO-SOURCES`, expecting `"frozen"`.
  - The regex `\bE-[A-Z0-9]+(?:-[A-Z0-9]+)*\b` (classify.py:109) takes `SOURCES` greedily, so the token is one `E-NO-SOURCES`.
  - It is not in the tuple, so the row stays frozen. A substring check would wrongly exempt it, which is why the case discriminates.
  - Plan:67 then changes from "eight" to "nine" frozen cases.

##### 4. Final positions

- **C-001: Blocking, Decision.** Correcting the text changes a named acceptance check (plan:68) that cannot run in task order (plan:62, :69). The fix is the deletion above.
- **C-002: Blocking, Missing.** The type half of source.md:32 has no step in Task 5 (plan:97), and no Makefile target runs mypy. The fix needs before and after logs under `./artifacts/` with a count comparison.
- **C-003: Medium.** WORKER-CONTRACT.md:362 becomes false after the fix. The plan correctly does not edit it, and nothing the plan names rests on it.
- **C-004: Medium.** Plan:92 omits D2's contract path. The first run fails loudly, so nothing named rests on it.
- **C-005: Medium.** The whole-token constraint at plan:20 and :35 has no test, and a substring bug would pass all 17 planned cases.
- **C-006: Note.** The gap is in the review's own coverage matrix, and correcting it changes no plan text.
- **C-007: Note.** The blocked, exempt-only, no-command case runs through the same `_freeze_codes` filter as the failed cases, so no stated constraint is left unpinned.

##### 5. Changes to my Round 1 stance table

- **C-001:** grade and reason stay. Both of my fix options are dropped in favour of deleting the clause.
- **C-002:** grade stays. I add a count-based comparison, logs under `./artifacts/`, the Task 1 baseline and no waiver.
- **A-005:** still QUALIFY. mypy is also absent from `.venv/bin`, so the baseline needs an install.
- **C-005:** now has the exact `E-NO-SOURCES` case and the count update.
- **X-004:** I now accept V1's reading, six of nine.
- **X-003:** the label stays Decision. The calibrator's Missing is not adopted.
- **Unchanged:** C-003, C-004, C-006, C-007, X-001, X-002, A-001, A-002, A-003.

Not checked: I did not run mypy, ruff or pytest. The extra name for mypy and `report_folders` (my grep found no definition in classify.py) were not re-read.

## Round 2.5: Invariant Probe

One independent fault-finder agent probed the emerging consensus. Its findings are in `invariant-probe.md` (14 findings; 2 HIGH and UNADDRESSED: INV-001, INV-003). The raw output is in `rounds/round2.5-fault-finder.md`.

## Round 3: Final Arguments

Skipped: depth=standard (Round 3 runs only at depth=deep).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | none (identical schema) | 95% | All three advocates: same card schema; no difference to resolve. |
| S-002 | none (resolved by the merge) | 85% | The grade mix is a symptom of the C-points; merged list takes the best-supported grade per finding. |
| S-003 | V3 | 80% | V3's design-minimality trace and V1's consumer scan are the deepest `checked` work; form only. |
| C-001 | V3 for the finding; fix by majority (V2 and V3 delete the clause; V1 prefers a pre-edit probe log) | 78% | All three advocates: Blocking (Decision), plan:62, :68, :69 against the task order; E1 and E2 raise the cost; both original fixes citing probe_before.txt are dropped. Calibrators rated it Medium or borderline: the orchestrator's adjudication is in refactor-plan.md. |
| C-002 | V2 | 93% | Unanimous Blocking (Missing): source.md:32 has no gate; Makefile:48-50, pyproject.toml:55 and :210, .github/workflows/test.yml has ruff only. Calibrator 2 judged it justified. |
| C-003 | V1 | 85% | Unanimous Medium: WORKER-CONTRACT.md:362 becomes false; the plan is right not to edit it (source.md:31). |
| C-004 | V3 | 90% | Unanimous Medium: with the default contract() path D2 gets policy None (classify.py:728-742, :739). |
| C-005 | V3 | 82% | Unanimous Medium: plan:20 and :35 state the rule, no case pins it; `E-NO-SOURCES` tokenises as one token (classify.py:109). |
| C-006 | V2, graded Note | 88% | Unanimous Note: the omission is in the review's own matrix, not in the plan. |
| C-007 | V1, graded Note | 82% | Unanimous Note (the fault-finder's INV-012 argues Medium; not adopted). |
| C-008 | none (supporting `checked` content, not a finding) | 92% | Unanimous. |
| X-001 | V2 | 92% | source.md:32 has no task; V1's "spec covered" is wrong. |
| X-002 | V3 | 90% | plan:92 gives D1's contract path only. |
| X-003 | V1 and V3 (Decision) over V2 (Missing) | 75% | Unanimous among advocates; calibrator 3 said Missing fits R3-1 better. The consensus fix deletes a clause, which changes a named acceptance check, so Decision. |
| X-004 | none (V1 and V3 both overstate; six of nine) | 92% | probe_before.txt:1-6 are the six None cases; line 12 is a control. |
| A-001 | ACCEPT | 95% | plan:62 and :69. |
| A-002 | QUALIFY | 90% | Six of nine None cases are probed; all nine hold by code reading (classify.py:189-190, :533-539). |
| A-003 | ACCEPT | 90% | classify.py:109 and :184-186. |
| A-005 | QUALIFY | 88% | No type baseline exists; mypy is not in .venv/bin. |

## Convergence Assessment
- Points resolved: 19 of 19 (unanimous 18; majority 1: the C-001 fix choice, two of three advocates)
- Alignment: 100%
- Threshold: 80%
- Status: BLOCKED_BY_INVARIANTS. Diff-point agreement is 100% (at or above the threshold) and all three taxonomy levels are covered, but the invariant probe left 2 HIGH-severity UNADDRESSED items (INV-001: comparability of mypy runs across tasks; INV-003: whether the Task 5 reviewer can see the baseline). Round 3 does not run at depth standard, so they were not re-debated. They concern the corrected text of C-002; the orchestrator folds both into the C-002 fix in refactor-plan.md (Change 3) and lists them in the return contract.
- Unresolved points: none among the 19 diff points. Residual divergence: the advocates' unanimous Blocking grade for C-001 differs from the calibrators' Medium or borderline opinion; adjudicated by the orchestrator in refactor-plan.md, not by the advocates.
