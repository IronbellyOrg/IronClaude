| Status | Result |
|---|---|
| DONE | Read the three Round 1 statements, the diff analysis, the plan, probe_before.txt and qa.md. Re-checked WORKER-CONTRACT.md:355 and :362, and Makefile:47-50. |
| NEXT | Lead merges the final grades below. |

## 1. Response to criticisms of Variant 1

- **Conceded (all three advocates raised these):**
  - Line 12 of probe_before.txt is the blocked no-code control, not a None case.
  - My "spec fully covered" claim missed source.md:32.
  - "Required and present" for Task 5 skipped D2's contract path (plan:92).
  - R1-F2 used UC-2 deviation vocabulary, which does not apply in a pre-execution review.
  - I missed the near-miss test.
- **Newly conceded, from E2:** my own fix for C-001, "reword to rely on probe_before.txt", is wrong. A citation into `.dev/troubleshoot/` makes the QA verdict `cannot-verify` (qa.md:350). R3-1 option 1 has the same defect.
- **Countered:** V3 said my Blocking grade "sits oddly" beside "unnecessary to run". It doesn't. "Unnecessary" meant the spec does not require a before-fix run. The plan wrote that check into its own acceptance bullet (plan:68), and the bullet is what cannot run.
- **Countered:** V2 labelled qa-1 "Missing". The spec asks for no before-fix evidence, so the plan's own check is the defect (see C-001).

## 2. Updated view of V2 and V3

- **V2:** qa-2 is the only card that finds the type-check gap, and it is correct. qa-3 is a defect in the review's own matrix, not in the plan. V2's `checked` list is thin.
- **V3:** R3-2 and R3-3 stand. "All nine" frozen in the probe is wrong, because the probe covers six. Of its two fix options for R3-1, reordering the tasks survives E2 and wording around the probe does not. It still needs the failing run saved in the package.

## 3. New evidence, read myself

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

## 4. Final positions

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

## 5. Changes to my Round 1 stance table

- **C-001:** grade and reason stay Blocking, Decision. The fix changes: no probe_before.txt citation; add a pre-edit probe run saved into the package.
- **C-002:** grade stays. I add the log-under-`./artifacts/` requirement.
- **C-003:** stays Medium, now argued against Note by substance versus form.
- **X-004:** stays "six of nine". I now require the corrected text to say so.
- **A-001:** still ACCEPT. A-002 and A-005 stay QUALIFY.
- **C-004 to C-007, X-001, X-002, X-003:** unchanged.
- **C-008, S-001 to S-003:** unchanged.

I did not run the tests, mypy or the fix.
