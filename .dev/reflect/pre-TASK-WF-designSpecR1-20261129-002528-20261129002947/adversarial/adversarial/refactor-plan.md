# Refactoring Plan (second review)

Base: `variant-2-original.md` (reviewer 2 card, opus class, qa persona). Target: one merged review card, `../merged-output.md`, with the debated grades and every invariant finding. Keys: P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = its `source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. Sources of grades: `consensus-after-round2.md` (final grades), `invariant-probe.md` (13 rows). Keep every `path:line "quote"` citation exactly as the source card wrote it.

## A. Grade changes to the base (apply to the base rows)

| Base row | Consensus point | Change |
|---|---|---|
| V2 row 1 | C-003 | Blocking (Decision) becomes **Medium**. Reason: an interface gap; the first snapshot survives and the scan runs once (P:109, P:155). Keep the fix text. |
| V2 row 2 | C-002 | Stays **Blocking (Missing)**. Add from V1 row 2: the check must also cover repository naming for the acquisition module (P:75 checks write forms and GET only). Add INV-009: the test must cover every `tools/*.py` by glob and check the argument lists at run time through the recorded-response harness; `gh search issues` and `gh repo list` are not `gh api repos/...` calls. |
| V2 row 3 | C-005 | Stays **Blocking (Decision)**. Add INV-011: the same requirement is in Constraint P:26, so P:26 and P:40 must both be corrected. |
| V2 row 4 | C-004 | Stays **Blocking (Missing)**. Add INV-010: a saved policy hash needs a re-freeze rule (new hash, new snapshot, reason recorded), else the fix blocks any correction or invites a quiet re-save. |
| V2 row 5 | C-006 | Stays **Blocking (Decision)**. Replace "Most folders are `issue-<N>-<words>`" by the verified count: 35 plain `issue-<N>` and 18 worded folders of 53 under `~/.claude/projects` on this host (11 of the 18 are issue 655). Add INV-012: the fix must keep the number boundary (`issue-72` must not match `issue-721`) and the tests need a worded folder and a prefix collision. |
| V2 row 6 | C-007 | Stays **Medium**. Add INV-003 (HIGH): the survey and acquisition read at different times; store the read time or re-run the count at acquisition. |
| V2 row 7 | X-001 | Medium becomes **Blocking (Decision)**. Take the wording of V1 row 1: the negative test contradicts the classifier, which lists every unmatched path as `unmapped:`, so the planted-path test cannot fail (S:260 permits unmapped listings). Add INV-013: check that mapped plus ignored plus unmapped equals the acquired paths per pull request, and handle `files_truncated`. |
| V2 row 8 | C-008 | Medium becomes **Note**. Reason: S:260 says to read the flag from the raw labels and the plan follows it. |
| V2 row 9 | C-009 | **Drop** (not a defect): Task 4 writes the query text and Task 6 completes the manifest. List under "Dropped". |
| V2 rows 10, 11, 12 | C-010, C-011, C-012 | Stay **Medium**. |
| V2 row 13 | C-013 | **Drop** (not a defect): S:252 asks for the throwaway file and P:198 removes it. |
| V2 row 14 | C-014 | Stays **Note** (review artifact, not the plan). |

## B. Additions from the non-base card

| Source | Item | Target |
|---|---|---|
| V1 row 3 and G1 | C-001: the scope baseline holds no tracked-file baseline (P:37, P:192); a tracked edit made before Task 1 is blamed on this work. Grade **Medium**, a false-failure risk. | new Medium row |
| V1 G4 and V2 row 10 | C-010 wording: name the snapshot identifier beside every reused figure. | merge into the C-010 row |
| V1 closing line | One overall verdict line. Final line of the merged card: **FAIL, 5 Blocking** (C-002, C-004, C-005, C-006, X-001). | new closing section |

## C. Invariant probe section

Add a section "Invariant probe (Round 2.5)" with all 13 rows of `invariant-probe.md` as a table (ID, category, assumption in one sentence, status, severity), then the counts: 12 unaddressed (3 HIGH: INV-003, INV-010, INV-011; 9 MEDIUM), 1 addressed (INV-008). State that the HIGH items refine the fixes of C-007, C-004 and C-005 and do not change the five Blocking grades.

## D. Sections to keep from the base unchanged

Coverage verdict (add one line: INF-065 is delivered but its negative check cannot fail as written, see X-001); Confirmed T1 findings (replace by the final results: G1 confirmed Medium as C-001; G2 not a defect; G3 not a defect; G4 confirmed as Medium C-010; G5 not a defect); Notes (keep both UNVERIFIED items; add that the INV-001 question, which pending folders `finalize` moves, is open); Calibration block of the base.

## E. Dropped or not carried

C-009, C-013, X-002 (G2), X-003 (G3), S-001, S-002 as findings. Do not invent any other finding.

## F. Changes not made

Variant 1's overall FAIL line is kept as written in B; Variant 1's rows 1 and 2 are folded into the base rows, not copied twice.

## G. Final counts the merged card must state

Blocking 5 (C-002, C-004, C-005, C-006, X-001), Medium 6 (C-001, C-003, C-007, C-010, C-011, C-012), Note 2 (C-008, C-014). Invariant probe: 3 HIGH unaddressed, 9 MEDIUM unaddressed.
