# Merge Log

- Base: Variant 2 (`variant-2-original.md`)
- Other variant: Variant 1 (`variant-1-original.md`)
- Plan: `refactor-plan.md` (7 planned changes)
- Output: `merged-output.md`
- Merge date: 2026-12-08

## Changes Applied

### Change 1: Verdict FAIL (from Variant 1) - APPLIED
- Before: `verdict: PASS`, `self_confidence: 0.80`; `checked` ended "None of the findings changes a named decision ... so the verdict is PASS with these notes."
- After: `verdict: FAIL`, `self_confidence: 0.75`; the PASS sentence is removed (its replacement is Change 5).
- Provenance: `# Source:` comment above `verdict:`.
- Status: applied, no deviation.

### Change 2: C-001 raised to Blocking (merged F1) - APPLIED
- Before (base F1): grade Medium; plan_ref "Task 4 (plan line 75) and Task 5 report contents (plan line 93)"; claim ended "... which is why this is Medium and not Blocking."; fix offered "for example", an A4 test, or reading the tool names from the copied transcript.
- After: grade Blocking; plan_ref "Task 3 (plan line 61); Task 4 (plan lines 75-79); Task 5 report contents (plan line 93)"; base evidence line kept; claim opens "Blocking (Decision):" and the closing sentence is replaced by the plan's R4/`Suite.save` (harness.py:750-771) sentence; fix is the plan's text (the `finally` of `case` before `suite.save`, or Suite.save; free test through the real case context; the transcript-reading option is dropped).
- Status: applied.
- Note: the A4 gloss required by Change 6 is attached to the end of the F1 claim as one added sentence ("This is the failure that A4 (the failure evidence includes the coordinator screen and tool calls) is meant to document."). The plan gives the gloss text but not the sentence that carries it, so the carrier wording is the merge-executor's; it adds no new fact beyond the gloss.

### Change 3: C-002 handoff line (merged F2) - APPLIED
- Before (base F4): claim "It never says who opens the PR required by the spec, or when ...".
- After: claim adds "and provides no handoff. It names no owner for the required pull request and never says when it is opened"; grade Medium, evidence and fix unchanged.
- Status: applied.

### Change 4: C-003 added as a Medium finding (merged F3) - APPLIED
- Before: no finding on the stop wording.
- After: new F3, grade Medium, plan_ref "Task 5, line 91", evidence from Variant 1 F3 (content identical, without the YAML quotes), claim and fix as written in the plan (fix does not ask for a first-failure stop).
- Status: applied.

### Change 5: Statement of what was not checked (from Variant 1) - APPLIED
- Before: `checked` ended with the PASS sentence.
- After: appended "Confirmed the historical AskUserQuestion call and the captured menu footer. No commands were run and no files were changed. Installed flag parsing, test results and paid behavior remain unverified." and the closing "Verdict FAIL because one Blocking finding (F1) stands; the other eight are Medium or Note."
- Status: applied.

### Change 6: Repair slip and undefined labels - APPLIED
- Merged F5 (base F3) claim now opens "Task 5 lists the exact command, the spend, each case result with its relay body, the coordinator_tools list, the C4 push type and receipt, and the title and sweep captures, but never names the first-time gates table ..." (the "V2, V3" wording is gone).
- A4 gloss in F1 (see Change 2 note); INF gloss in F7 ("INF-003 and INF-005 (the matrix rows for R3 and R5)"); A2 gloss in `checked` ("the start_worker check of A2 (launch flags)").
- Merged F6 (base F5) fix rewritten to "Pin the phrase 'only tool' in the brief test and add it to the Task 1 acceptance list." (base weakness L1, from the plan's weakness table).
- Evidence lines untouched.
- Status: applied.

### Change 7: Order, ids and plan_ref - APPLIED
- Order: F1 Blocking (C-001); F2 to F6 Medium (C-002, C-003, C-004, C-005, C-006); F7 to F9 Note (C-007, C-008, C-009). The `checked` text records "Finding ids F1 to F9 are the judge's ids C-001 to C-009 in the same order."
- One consequential edit: the base F6 claim said "The R5 and Constraints gaps are F2 to F4." After renumbering these findings are F4, F5 and F2, so merged F7 says "F2, F4 and F5". No new content.
- Status: applied.

## Provenance
- File header comments: Provenance, Base, Merge date, Plan.
- One `# Source:` comment per finding (F1 to F9) naming the source variant, section and change number; extra `# Source:` comments for the header verdict and for `checked`.

## Validation

| Check | Result |
|-------|--------|
| One card: one `persona:` line, one `verdict:` line | PASS (`verdict: FAIL`) |
| Every finding has id, grade, plan_ref, evidence, claim, fix | PASS (9 ids, 36 field lines = 9 x 4, plus 9 grades) |
| Ids contiguous F1..F9 | PASS |
| Grades: 1 Blocking, 5 Medium, 3 Note | PASS (F1 Blocking; F2-F6 Medium; F7-F9 Note) |
| Verdict follows from grades (Blocking present means FAIL) | PASS |
| Evidence lines character for character | PASS for the eight base evidence lines (matched by exact pattern in both `merged-output.md` and `variant-2-original.md`) and for F3 (Variant 1 text, quotes dropped) |
| F1 claim says R4 stays met through Suite.save (harness.py:750-771); fix names the `finally` of `case` and a test through the real case path; no transcript-reading option | PASS |
| F3 fix does not ask for a first-failure stop | PASS (it says "Do not add a first-failure stop") |
| No finding text says "V2, V3" | PASS (no match in the file) |
| Contradiction re-scan | PASS: the closing PASS sentence is gone; F1 (Blocking) agrees with the FAIL verdict; F1 says R4 is met while the per-case list is not delivered, F7 says the plan covers the R3 clauses and that the R5 gaps are in F2, F4, F5 (no conflict); F3 (no first-failure stop) agrees with the spec's "C0 to C6 once" cited in F3's own fix |
| Heading and reference integrity | PASS: the only cross-reference (F7 to F2, F4, F5) was renumbered and resolves |

## Summary

| Measure | Count |
|---------|-------|
| Planned changes | 7 |
| Applied | 7 |
| Failed | 0 |
| Skipped | 0 |

Deviations to report to the orchestrator: (1) the A4 gloss needed a carrier sentence in F1's claim (merge-executor wording); (2) the cross-reference "F2 to F4" in F7 was renumbered to "F2, F4 and F5" as a result of Change 7. Neither adds a finding, line number or grade beyond the plan. The Blocking grade on F1 rests on the plan's 70% ruling and the non-converged debate (40%), as the plan's risk summary states.
