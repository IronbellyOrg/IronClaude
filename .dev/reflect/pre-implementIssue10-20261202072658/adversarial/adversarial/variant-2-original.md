# Reviewer 2 card (UC-1 plan review)

**persona**: qa
**reviewer_model_self_report**: Exact model identifier unavailable to this reviewer.
**model_class**: haiku
**Verdict: FAIL**

**F1. Blocking (Decision).** The round-trip acceptance check compares counts that exclude frozen priors with rows that include them, so a correct mapping fails.
- Plan task: Task 6, plan lines 110-115.
- The required unresolved prior adds an open blocking row, but stoprule's `confirmed` count excludes unresolved priors. Both scaffolded priors also become MAJOR rows under Task 5, while `m0_label_cm` counts only new claims. The plan must distinguish these populations before its round-trip gate can be satisfied.
- Evidence read: plan lines 96-97; `stoprule.py:1165-1196` (separate confirmed groups and open priors); `stoprule.py:1233-1257` (new-claim-only label count).
- Severity label: HIGH

**F2. Blocking (Missing).** The plan does not preserve citations in ledger rows, so later merged reports cannot display the required citation for a carried citation-only finding.
- Plan task: Task 2, plan lines 49-53.
- Changing anchor lookups to `.get` only avoids the missing-key error. Current-round findings retain their citations temporarily, but saved rows and member records do not. When a blocking finding is absent from the next report, rendering uses that stored row, which has neither an anchor nor its citation. The planned single-round test misses this path.
- Evidence read: `ledger.py:172-202` (row and member construction omit citations); `ledger.py:442-465` (rendering falls back to the stored row for carried findings).
- Severity label: MEDIUM

**F3. Blocking (Missing).** The negative-test plan narrows "each case stoprule refuses" to cases the proposed mapper already refuses, leaving required refusal cases untested.
- Plan tasks: Tasks 5 and 6, plan lines 98-116.
- Concrete omissions include changed script-written records with a broken chain and final/verdict records inconsistent with their source records. Recomputing the outer digest after such an edit does not repair either defect, and the reviewer seal alone does not check them. These are required refusal-coverage cases.
- Evidence read: RP-4's broader requirement (brief reviewer-2.md line 35); chain refusals `stoprule.py:1608-1616`; final/verdict consistency refusal `stoprule.py:1705-1718`.
- Severity label: HIGH

**F4. Blocking (Missing).** The required monitored PR-submission step has neither a plan instruction nor an acceptance check.
- Plan task: Task 7 and the coverage matrix, plan lines 127-141.
- Task 7 ends with local checks and material for the PR body; it never requires `/sc:pr-submit --monitor 3`. The coverage matrix also omits this explicit Done-when requirement, so its broad "covered by Tasks 1-7" row does not establish complete coverage.
- Evidence read: explicit submission requirement (brief reviewer-2.md line 57); the matrix contains only four broad inferred rows (brief lines 62-67).
- Severity label: MEDIUM

**Adherence summary.** Seven plan tasks audited; fully adherent within supplied evidence: Tasks 1 and 3; findings touch Tasks 2, 5, 6 and 7; Task 4 not fully verifiable (RP-4 C1-C3 text was not quoted in full). This is a plan review, not a claim that these defects have been implemented. No files changed and no commands run. The full branch-only RP-4 plan was unavailable through the permitted read-only tools; review used the supplied quotations.

**self_confidence:** 0.95
