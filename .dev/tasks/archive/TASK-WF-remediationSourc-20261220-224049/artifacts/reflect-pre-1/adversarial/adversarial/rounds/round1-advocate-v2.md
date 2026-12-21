## Position summary
Variant 2 (reviewer 2) is the only card that finds the missing type-check gate, and its two Blocking findings stand. They are one real problem each: an unrunnable Task 3 check (qa-1) and an undelivered half of source.md:32 (qa-2). qa-3 is mis-graded and is a Note. Variant 2 misses the D2 contract path, the missing near-miss test and the stale contract sentence, so the merged list should combine all three cards.

## Steelman of Variant 1 and Variant 3
**Variant 1 (R1-F1, R1-F2, R1-F3).** The strongest version is the deepest code trace of the three. It shows the check is also unnecessary, because the pre-fix result is already on disk. Its fix, "reword to rely on probe_before.txt or use a temp copy", costs one line. It is also the only card that finds the contract text that becomes false after the fix (WORKER-CONTRACT.md:362). It checked consumers and the `run` versus `run2` folder join, and `_contract_for` compares parents by equality (classify.py:728-734), so that join is safe. Variant 1 is right on all of that.

**Variant 3 (R3-1, R3-2, R3-3).** The strongest version is the best design review. It shows the blocked branch cannot be derived from `_freeze_codes` alone, because the plan pins a blocked `E-RESUME-NEEDED` record as frozen. It also finds the D2 contract-path trap and the missing near-miss test. Both are checkable in the code (classify.py:723-742, :109), and both are real. Variant 3 is right on these.

**Critique.**
- Variant 1 fits probe_before.txt "lines 1-6 and 12" to the nine None cases. Line 12 is the blocked no-code control, which stays frozen after the fix.
- Variant 3 says the probe shows "all nine". It shows six: lines 1-4 are the failed rows and lines 5-6 are blocked E-PLAN-NOT-REVIEWED and E-NO-SOURCE. The blocked E-SOURCE-MISSING and E-LEGACY rows and the `blocked_question` row are not in the probe.
- Variant 1 says the spec is fully covered and finds "No Drift". That misses source.md:32, which has no task (coverage-matrix.md:29, INF-009 "none").
- Variant 3 does not check the spec's acceptance list item by item, so it also misses that line.

## Strengths claimed
1. **qa-2 is unique and correct.** source.md:32 says "No new lint or type errors introduced". Task 5 (plan:97) runs `make lint` and `ruff format --check`. `make lint` is `lint-architecture` plus `ruff check .` (Makefile:48-50). pyproject.toml:55 lists mypy as a dev dependency and :210 has `[tool.mypy]`. A grep for mypy in `.github/workflows`, `.pre-commit-config.yaml` and the Makefile found nothing. CI runs only ruff (test.yml:100-106). In this checkout `uv run mypy` fails to spawn ("No such file or directory"), so no type baseline can even be taken.
2. **qa-1 found the same flaw as R1-F1 and R3-1.** It cites plan:45, :62 and :68, and the dependency chain makes the check unobservable in task order.
3. **The case counts match the plan.** The `checked` entry gives 9 None and 8 frozen. That matches plan:64-67 and both other cards.
4. **Nothing in the card is false.** Every cited line is accurate. It leaves out the narrower problems (D2 path, near-miss, stale text) but contains no wrong claim.

## Weaknesses identified in Variants 1 and 3
1. **Variant 1's R1-F1 evidence over-reaches.** Line 12 cannot support a None case (probe_before.txt:12).
2. **Variant 3's "all nine" is wrong.** The probe covers six of nine (probe_before.txt:1-6).
3. **Variant 1's X-001 stance is wrong.** "The four required test groups map to Tasks 3-5" is true. But source.md:32 is the seventh acceptance item, and it has no task.
4. **Variant 3's R3-3 is real but low value.** Task 1's code (plan:31) and Task 2's code (plan:47) both use tuple membership, which is equality. The regex returns `E-NO-SOURCES` as one token (classify.py:109, :184-186), which is not in the tuple. A substring bug would need the executor to ignore the plan's own code. It is Medium at most.
5. **Variant 1's R1-F3 is a Note, correctly graded.** The `other_codes` path for a blocked, exempt-only, no-command record is correct by reading (classify.py:533-539).

## Concessions
- **qa-3 is mis-graded.** Medium is too high. The two spans it lists are background or already-unchanged behaviour (source.md:9 is contract background; the unknown-label wording is in source.md:17). The omission is in the reviewer's coverage matrix, not in the plan, so nothing in the plan changes. I call it a Note.
- **qa-1's label should be Decision, not Missing.** The spec does not require before-fix evidence. The plan's own acceptance bullet (plan:68) does. Correcting the bullet changes a named acceptance check. The Blocking grade is unchanged.
- **qa-2 has a gap.** It does not name mypy, pyproject.toml:210 or the absence of any gate. That support exists in the files, and I have supplied it.
- **Variant 2's `checked` section is the thinnest.** There are no code traces, and it misses R3-2, R3-3 and R1-F2. Its calibrated 0.76 on breadth is fair.

## Shared assumptions
- **A-001: ACCEPT.** Plan:45 (Task 2 depends on Task 1) and plan:62 (Task 3 depends on Task 2) fix the order. Plan:69 ("No production file is edited in this task") rules out reverting classify.py inside Task 3.
- **A-002: QUALIFY.** By code reading, all nine None cases take the same pre-fix route, `_freeze_codes` (classify.py:189-190) or the implement fallback (:536-539), so the probe is representative. As coverage it is not: six of nine cases appear in it (lines 1-6), and line 12 is a control.
- **A-003: ACCEPT.** `_STOP_CODE` (classify.py:109) is `\bE-[A-Z0-9]+(?:-[A-Z0-9]+)*\b`. `_stop_codes` (:184-186) returns whole tokens, so `c not in _REFUSAL_CODES` is whole-token equality. A near-miss such as `E-NO-SOURCES` is one token and is not exempt.
- **A-005: QUALIFY.** I ran `uv run ruff check --no-cache .` and it passed. I ran `uv run ruff format --no-cache --check` on the two files and both are already formatted. So the lint and format baseline is clean. The type baseline does not exist: mypy is not installed here and no gate runs it. That gap is why qa-2 matters.

## Per-point stance table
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

## The six facts
1. **Task 3 "run against code before Tasks 1 and 2" (plan:62, :68). Blocking, Decision.** Task 3 depends on Task 2, which depends on Task 1 (plan:45, :62), so classify.py is already fixed when Task 3 runs. Plan:69 forbids editing a production file in Task 3, which rules out a revert there. The claim itself is true; only the check is unrunnable. It is a named acceptance check, so correcting it changes that check. It is Blocking under the grading rule, though the fix is one bullet. The three findings (R1-F1, qa-1, R3-1) are one finding.
2. **"No new lint or type errors" (source.md:32). Blocking, Missing, for the type half only.** Task 5 delivers the lint half (plan:97), and the baseline is clean. The type half has no task. mypy is a dev dependency with a `[tool.mypy]` section (pyproject.toml:55, :210), and the Makefile, CI workflows and pre-commit never run it. The `uv run mypy` call also failed to spawn in this checkout. The matrix lists the item as unmapped (INF-009). The plan needs a before/after type check with a saved result, or an explicit waiver.
3. **D2's contract path in Task 5 test 2 (plan:92). Medium.** D2 gets a contract only if its parent folder equals the `--report-dir` folder in its brief (classify.py:728-734). The fallback at :739 returns None because /w1 has two rows. With the default `contract()` path under /sweep-root, D2's policy is None and the "D2 frozen" assertion fails. The executor would find this at the first test run, so it is Medium.
4. **No test pins the whole-token rule. Medium, low priority.** The plan prescribes equality code (plan:31, :47), so the risk is small. But plan:20 and Task 1's criterion (plan:35) state the rule, and no case checks it. One `E-NO-SOURCES` case would pin it. A reviewer who sees nothing named resting on it may fairly call it a Note.
5. **WORKER-CONTRACT.md:362 goes stale. Medium.** It says the sweep's label "still reads the exempt rows above as frozen". After Tasks 1 and 2 that is false. The plan is right not to edit it (source.md:31, plan:19). The follow-up belongs in the final report as a "follow-up candidate". Nothing named rests on it, so it is not Blocking.
6. **Coverage-matrix omissions (qa-3). Note.** The matrix omits source.md:9 and the "unknown, never not frozen" wording at :17. It is the reviewer's own traceability artifact. The plan and its tasks do not change if it is corrected.

I did not read `probe_policy.py` or `report.py:652`. The probe row counts rest on the `probe_before.txt` lines I read. I also did not run the tests or mypy against the fix.
