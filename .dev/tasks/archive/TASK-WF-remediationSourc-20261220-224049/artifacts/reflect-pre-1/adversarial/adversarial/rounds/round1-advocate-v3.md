## Position summary
Variant 3 is the most accurate card. Its one Blocking finding (R3-1) stands, and its two Mediums (R3-2, R3-3) are real. Its two real gaps are the missing type-check finding (qa-2, which is right) and the stale contract sentence (R1-F2, which is right). Reviewer 3 also overstated how much of the None set the probe covers.

## Steelman of Variant 1 and Variant 2
**Variant 1.** It has the best consumer and trace work. It traces both rule 4 and `policy_of` to the single `_freeze_codes` filter (`classify.py:189-190`, `:533-539`). It is the only card that spotted the stale `WORKER-CONTRACT.md:362` sentence, which reads "it still reads the exempt rows above as frozen". After Tasks 1 and 2 that sentence is false for the sweep. It also correctly says its Blocking finding is unnecessary to run, because the probe already shows the pre-fix result.

**Variant 2.** It is the only card to notice that `source.md:32` ("No new lint or type errors") has no gate. `Makefile:47-50` runs `lint-architecture` and `ruff check .`. Plan lines 96-97 add only pytest, `make lint` and `ruff format --check`. Its brief `checked` section is thin, but its two Blocking calls are the least contestable in the set.

## Strengths claimed
1. R3-1 states the cause exactly: Task 3 "Depends on: Task 2" (plan:62) while its bullet says "before Tasks 1 and 2" (plan:68). It correctly says the expected result is true and only the observability is broken. It offers two fixes and names the affected action (the Task 3 compliance check).
2. R3-2 is a real gap. `_contract_for` joins by `--report-dir` folder or named path (`classify.py:723-734`). The worktree fallback needs exactly one row in the worktree (`:739`). Task 5's second test has two rows in `/w1`, so a misplaced D2 contract gives `policy None`. Plan:92 gives D1's contract path but not D2's.
3. R3-3 is real. Plan:20 forbids substring matching, and `_REFUSAL_CODES` is a tuple, so `in` means element equality. A string constant would silently make `in` a substring test. No planned case would catch that: every case is an exact exempt code or a code that shares nothing with them.
4. Its `checked` section explains why a derivation from `_freeze_codes` alone fails. An empty result cannot tell "no code" from "only `E-RESUME-NEEDED`", and `_freeze_codes` drops `E-RESUME-NEEDED` (`:190`). The plan pins the blocked `E-RESUME-NEEDED` case as frozen (plan:64). That justifies the separate `refused` term in Task 2 (plan:47).
5. Its count check is right: 9 None cases and 8 frozen cases (plan:64).

## Weaknesses identified in Variants 1 and 2
1. V1 says spec coverage maps to Tasks 3-5 with "no Drift". That misses `source.md:32`, which the coverage matrix itself lists as INF-009 with no task (`coverage-matrix.md:15`, `:29`, ratio 0.4).
2. V1 grades its own finding Blocking but argues it is unnecessary to run. Both can hold, but its fix text then sits oddly with the grade.
3. V1's claim that Task 5's folders are "required and present" is true for `--report-dir`. It leaves out that D2's contract path is not stated.
4. V2 labels qa-1 "Missing". The spec does not require a before-fix failure run; the plan invented that bullet. "Decision" (a named acceptance check changes) fits better.
5. V2's qa-3 is a defect in a review artifact, not in the plan. Matrix row INF-004 already quotes the line-17 span. The unquoted tail ("prints unknown, never not frozen") describes existing `report.py` behaviour, not an edit. The line-9 point is a contract property that Task 5's second test already pins (plan:92, "never lifts a freeze that another row proves").
6. V2 has no code traces, so it cannot say whether the type-check gap could actually matter.

## Concessions
- R3-1's phrase "probe_before.txt shows all nine of those rows as frozen" is wrong. The probe has six None-case rows (lines 1-6). Blocked `E-SOURCE-MISSING`, blocked `E-LEGACY` and the `blocked_question` case are not probed.
- The Blocking grade on R3-1 is contestable. The spec does not require a before-fix run, and the evidence already exists. I hold it at about 65% Blocking.
- V3 missed qa-2 and R1-F2. Both are correct.
- R3-3 is low risk, because the plan text already prescribes tuple equality.
- The brief's own `checked` note that the `make lint` baseline is unknown was never turned into a finding.

## Shared assumptions
- **A-001: ACCEPT.** Plan:62 gives the dependency, and the "before Tasks 1 and 2" wording (plan:68) presumes a capability the plan never provides.
- **A-002: QUALIFY.** Probe lines 1-6 cover six of the nine None cases. The other three are frozen before the fix by code reading alone. `_stop_codes` reads reason plus `blocked_question` (`classify.py:184-186`). `_freeze_codes` drops only `E-RESUME-NEEDED` (`:190`). So `other_codes` is true for all nine (`:533`). The assumption holds by code, not by the probe.
- **A-003: ACCEPT.** `_STOP_CODE` has `\b` anchors (`classify.py:109`), and `findall` yields whole tokens (`:186`). Equality on a tuple is whole-token.
- **A-005: QUALIFY.** `make lint` runs `ruff check .` repo-wide (`Makefile:50`). A pre-existing error anywhere would fail Task 5's "make lint passes" (plan:97). For mypy there is no gate, so no baseline can be compared. The baseline is unverified in both cases. Nobody ran either tool.

## Per-point stance table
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

## The six facts
1. **Task 3 bullet unobservable in task order: Blocking (Decision).** Task 3 depends on Task 2 (plan:62), so `classify.py` is already fixed when the bullet says to run it "before Tasks 1 and 2" (plan:68). No step restores the old code. The only ways to observe it are a revert, a stash or a temp copy, and a stash is shared across worktrees in this environment. Correcting it changes a named acceptance check. The counter-argument for Medium is that the spec requires no before-fix run and the probe already gives the evidence. I think the rule still reaches Blocking, narrowly.
2. **"No new type errors" (`source.md:32`) not delivered: Blocking (Missing).** Task 5 runs pytest, `make lint` and `ruff format --check` only (plan:96-97). `make lint` is `lint-architecture` plus `ruff check .` (`Makefile:48-50`). mypy is a dev dependency (`pyproject.toml:55`) with a config section (`:210`). I grepped the Makefile, pyproject, pre-commit config and workflows, and none of them run it. The spec item is half absent. The risk of an actual type error is small, but the rule asks whether the required step exists, and it does not.
3. **D2 contract path in Task 5: Medium.** Plan:92 gives D1's path but only says D2's contract is "failed with reason E-QA-FAIL". `_contract_for` needs a match on the `--report-dir` folder (`classify.py:728-734`). The fallback is closed because `/w1` has two rows (`:739`). A competent executor would put it at `/w1/.dev/reports/run2/return-contract.yaml`, and the first test run would fail loudly otherwise. It is a real gap, but nothing named rests on it.
4. **No test pins the whole-token rule: Medium.** The constraint is at plan:20 and the planned code is tuple equality (plan:47). A near-miss case, such as a failed record with `E-NO-SOURCES`, should stay frozen, and the regex yields it as one token (`classify.py:109`). The risk is only an implementer deviating from the plan text, so Medium rather than higher.
5. **`WORKER-CONTRACT.md:362` goes stale: Medium, as a follow-up candidate outside this plan.** After the fix the sweep no longer reads exempt rows as frozen, so the sentence is false. The spec and plan forbid the edit (plan:19, `source.md:31`). The plan should list a follow-up. Nothing in the plan's tasks or checks changes, and no data or safety boundary is at risk.
6. **Coverage-matrix omissions (qa-3): Note.** The matrix is a review artifact, not the plan. The line-17 span is present in INF-004. The unquoted tail and the line-9 contract fact describe existing behaviour, and Task 5's second test already pins the line-9 property. The matrix does correctly flag INF-008 and INF-009 as unmapped (`coverage-matrix.md:14-15`). INF-008 is covered by the Constraints and Task 5 acceptance (plan:19, :98). INF-009 is the real gap (fact 2).

Not checked: `tests/sweep/test_classify.py` (helper defaults and the line numbers the plan cites) and `report.py:652`. I relied on the plan and spec text for those, and I ran neither lint nor mypy.
