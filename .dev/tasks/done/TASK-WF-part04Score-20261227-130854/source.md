Issue 1671, part 04, second of two, one change request: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, build the result writer `ftd/result.py` and the scorer command `ftd/score.py`, with the B-today numbers, the find-only numbers and a byte-identical result file, with no model call. The first piece (merged, pull request 2009) built `ftd/catch.py`, `ftd/passrule.py` and `ftd/robustness.py`. Scope and acceptance: item 6 and the acceptance checks of @.dev/issues/1671/sub-issues/04-scorer-pass-rule-result.md ; rules: FR-21, FR-29, FR-30, FR-37 and NFR-05 and NFR-07 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md and the record formats of its section 4 ; layout: sections 2 to 5 of @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md ; known limits: the last two sections of the folder's LEFT-OUT-RULES.md.

## Scope of this plan

- In this plan: `ftd/result.py` (pure: records in, text out), `ftd/score.py` (the only module that reads and writes files), their tests with a made-up sample study, the missing-label stop for a finding only B-today counts, README and LEFT-OUT-RULES lines, the checks of the whole change.
- Not in this plan: any model call, the runner (part 10), freeze code (part 05), the label sheet, real cases, any change to the live review files.
- Reuse the merged modules; do not compute a count twice.
- Every place where SPEC.md, DESIGN.md and the part's text differ or leave a choice open is named as a plan decision for the coordinator to approve. SPEC.md wins over DESIGN.md. Open points seen so far: the result file takes the freeze file's study name and root hash before part 05 has defined that file; markers are read although part 05 writes them; which findings the find-only score grades; what "protection escape", "did not block" and the lowest and highest count mean on the saved records; tokens in and out from the four counters; what the file holds after a failed check record.
- No model name in code or tests. No network. Under 1,500 counted changed lines, without `.dev/tasks`.
- A part is named "issue 1671, part NN". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 04)" and uses no closing word.
- Checks: the experiment folder's tests, `make lint`, `make verify-sync`, ruff on the folder. `make test` is not run locally: the coordinator said the hosted checks are the full gate (msg_ecaebc9d578e).
- Nothing under `.claude/` and nothing under `.dev/issues/` is ever staged. The plan makes no commit, push or pull request.

## Findings of the first plan review to fix (the new plan must not repeat these)

### Blocking

**B1. Blocking (Decision): after a failed integrity check, the command would probably write no FAIL.**
- Plan:86 has the scorer read all its record files. Plan:91 makes a missing input file exit 2 with nothing written. P8 (plan:37) only says no row is used.
- SPEC.md:184 and :250 require a FAIL with the reason "integrity". A study that stops mid-run has no label file and may have partial rows, so the command exits 2. An older PASS file would also stay in place.
- The test at plan:92 passes anyway if it uses a complete study.
- **Fix:** `score.py` reads the freeze file, check records and markers first. If any check failed, it writes the integrity result without opening cases, rows or labels. Test with no rows file and no labels file.

**B2. Blocking (Decision): one acceptance check expects a wrong value.**
- Plan:65 says the today-rules re-score of the two-step replies (B-today) and the find-only score both differ from the two-step result "where one finding is disproved".
- A disproved finding blocks in neither the two-step result nor B-today (`ftd/catch.py:19-22`, SPEC.md:169). Only find-only counts it.
- To make this check pass, someone could count disproved findings in B-today, which gives wrong B-today numbers.
- **Fix:** B-today differs from the two-step result on an unproven blocking finding. Find-only differs from B-today on a disproved one.

**B3. Blocking (Decision): the B-today and find-only numbers are not defined enough to be right.**
- P3 and P4 (plan:32-33) only say which findings count. They do not say which cases are counted, whether 2 of 3 applies, or what a failed or outside-fault run is worth.
- SPEC.md:194 and :264 make an arm's own failure "not caught" or "blocked", and drop cases with outside faults.
- A failed two-step row stores no result (`ftd/formats.py:241-244`) but can still hold findings. Counting from findings alone can show fewer false blocks than the two-step review, only because runs failed. The test at plan:63 would not catch this.
- **Fix:** state that B-today, find-only and the place-only counts use the same counted cases, the same 2-of-3 rule and the same failed-run values as the main counts. Test with one own failure and one left-out case.

**B4. Blocking (Missing): failed runs lost to an outside fault are not listed per method with their reason.**
- Plan:72 lists own-failure repeats, then only left-out cases with their reasons.
- SPEC.md:202 and item 6 (`.dev/issues/1671/sub-issues/04-scorer-pass-rule-result.md:26`) require every failed or left-out run with its reason, per method.
- The left-out list holds bare reason texts with no method or repeat (`ftd/robustness.py:51`, `:126`).
- **Fix:** list every failed row as case, method, repeat, fault class and reason. Test one outside fault in each method.

**B5. Blocking (Missing): two statements the specification requires in the result have no task.**
- SPEC.md:303 (also :447): when today's review catches 13 or more, the result says the three-more-catches route (line 1a) could not be met.
- SPEC.md:306: when today's review catches a security defect 3 of 3 and the two-step review 2 of 3, the weaker agreement is reported.
- SPEC.md:374 requires a test for every such edge-case row the scorer can decide. Plan:72 has neither statement.
- **Fix:** add both lines and their tests to Task 3.

### Medium

**M1. The writer lacks data for the confirmed-dismissal list.** Task 1 (plan:46) keeps only what B-today needs. The case summary holds just a yes/no for dismissals (`ftd/robustness.py:149-150`, `:167-171`), so `result.py` would have to repeat the label lookup, against plan:24. **Fix:** Task 1 also keeps the confirmed dismissed findings.

**M2. A mistyped markers or results folder silently hides earlier studies.** Plan:31 and :86 pass folders, and only missing files are tested (plan:91). The result would show "none" or "no result", against SPEC.md:186. **Fix:** a missing folder exits 2, with a test.

**M3. A token ratio can divide by zero.** Plan:38-39 makes ratios by whole-number division. The first token total is 0 when every case is left out, which must still produce a FAIL file (`ftd/passrule.py:33`). **Fix:** write "cannot be computed" and test it.

**M4. Changed pass-rule numbers are accepted without any sign.** Plan:86 checks only the key names and that values are whole numbers, so a looser limit could turn a FAIL into a PASS. SPEC.md:420 puts the equality check in part 11. **Fix:** print the rule numbers in the result, or require them to equal `passrule.RULE`. Reject true and false as numbers.

**M5. The tables leave failed runs and totals open.** Plan:34 and :60 do not say what a failed row shows for blocked and caught. They also do not say whether totals include left-out cases and stand-ins, or whether a "miss" is per run or per case. **Fix:** state each, so the tables cannot disagree with the pass-rule counts.

**M6. P9 does not name its source field.** Plan:38 should name `invalid_attempt_tokens` (`ftd/formats.py:279`, SPEC.md:243), and say the known sum is still shown when one count is unknown (SPEC.md:207).


## Revision 1

- Replaces package: TASK-WF-part04Score-20261227-130129 (archived under .dev/tasks/archive/TASK-WF-part04Score-20261227-130129/)
- Review report: .dev/reflect/pre-part04Score-20261227125900/rereview-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part04Score-20261227-130337 (archived under .dev/tasks/archive/TASK-WF-part04Score-20261227-130337/)
- Review report: .dev/reflect/coordinator-part04Score-20261227130800/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
