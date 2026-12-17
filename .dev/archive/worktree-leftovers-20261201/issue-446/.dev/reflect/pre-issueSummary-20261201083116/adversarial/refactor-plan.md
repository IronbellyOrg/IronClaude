# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (reviewer-3 card, opus:refactorer) = variant-3-original.md
- Incorporating strengths from: Variant 1 (variant-1-original.md), Variant 2 (variant-2-original.md), the Round 2 debate and the Round 2.5 invariant probe (invariant-probe.md)
- Merged output: merged-cards.md in this directory (one merged review card)
- Output rules (from the caller): keep only findings that survived the debate; grade every finding Blocking (Decision / Missing / Safety), Medium or Note; every finding carries its file:line citation; explicit verdict PASS or FAIL.
- Planned changes: 12
- Risk level: Low overall (text card; every change is additive or a regrade backed by the debate)

Citation keys used below: `plan` = .dev/tasks/to-do/TASK-WF-issueSummary-20261201-082915/TASK-WF-issueSummary-20261201-082915.md; `source.md` = same folder; `contract` = src/superclaude/core/WORKER-CONTRACT.md; `test` = tests/skills/test_worker_contract.py; `tech-ref` = docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md.

## Planned Changes

### Change 1: Header, grade legend and verdict line (base modified)
- **Source**: Base :1-6; caller's output rules; debate-transcript.md Scoring Matrix
- **Target**: Base header (replace)
- **Rationale**: Merged grades after Round 2 (scoring matrix): 2 Blocking, 1 Medium, 5 Notes on the plan. C-003 moved to Note, C-008 dropped, N-001 added.
- **Integration point**: Title "Merged review card (pre-execution audit, issue 446 plan)". One line naming the three source cards. A short grade legend: Blocking (Decision / Missing / Safety), Medium, Note. Verdict line: `Verdict: FAIL (2 blocking, 1 medium, 5 notes)`, with one sentence: FAIL because two Blocking findings stand (B1, B2).
- **Risk**: Low

### Change 2: Blocking finding B1 = C-005 / X-002, fix strengthened (base modified)
- **Source**: Base finding 1; invariant probe INV-001, INV-004; Round 2 (all three advocates recommend reordering)
- **Target**: Base finding 1 (replace fix sentence)
- **Rationale**: Unanimous Blocking (Decision), 100%. INV-001 (MEDIUM): changing plan:28's prose alone is unchecked, because QA checks acceptance criteria.
- **Integration point**: Keep evidence: plan:28 ("directly after"), contract :43 ("stay within the refs the last bullet of this rule allows"), contract :46 (today's last bullet), plan:38 freezes the existing sub-bullets; phrase occurs only at contract :43 outside `.dev/`. New fix text: recommended route = insert the lock sub-bullet before the private-index sub-bullet (plan:28 "directly after" -> "directly before"), add to plan:38 a criterion that the private-index sub-bullet stays the last sub-bullet of WC-9, and apply the M1 carve-out. Alternative route (reword contract :43) also requires amending plan:38. Choosing the route is the decision.
- **Risk**: Low

### Change 3: Blocking finding B2 = C-002 / X-001, merged statement (base modified with Variant 2 content)
- **Source**: Base finding 2; Variant 2 :10; A-001 debate; invariant probe INV-002, INV-003
- **Target**: Base finding 2 (replace)
- **Rationale**: Unanimous Blocking (Missing), 100%. Variant 2's list of four behaviours replaces "ideally" (Variant 3 advocate conceded). INV-002 and INV-003 (MEDIUM) show the base fix is not sufficient alone.
- **Integration point**: Evidence: source.md:11 requires a contract test for re-checking after each wait, continuing as soon as the lock is gone, not raising the bound for long hooks, and adding no environment change to Orca calls; plan:30 and :32 ask for them in prose; plan:37 and the Task 2 pins (plan:47, :50) cover none; `_check_rule` only checks listed phrases (test:897-898), so deleting those sentences leaves every planned check passing. Fix: (a) add all four as exact phrases to Task 1's acceptance list (plan:37) and quote the same wording verbatim in plan:30-32; (b) change "the five phrases" (plan:47) and "the five new phrases" (plan:50) to "every phrase listed in Task 1's acceptance criteria"; (c) use full clauses unique in the contract: "Orca calls" already occurs at contract :5 and "is a hint" at :149, while "checks again", "as soon as", "long hooks" and "environment change" occur nowhere today.
- **Risk**: Low

### Change 4: Medium finding M1 = N-001 (new, from Variant 1's Round 2 rebuttal)
- **Source**: debate-transcript.md, Variant 1 Rebuttal, New evidence 1; graded Medium by Advocates 2 and 3
- **Target**: New finding after B2 (insert)
- **Rationale**: Majority Medium (70%).
- **Integration point**: plan:28 removes the last sentence of the private-index sub-bullet (contract :46), yet plan:38 lists "the private-index refs" sub-bullet as unchanged. A literal QA pass cannot accept Task 1. Fix: carve the removed sentence out of plan:38 in the same plan edit as B1.
- **Risk**: Low

### Change 5: Note N1 = C-003, regraded Medium -> Note (base modified)
- **Source**: Base finding 3; Variant 1 :10
- **Target**: Base finding 3 (regrade)
- **Rationale**: All three advocates graded Note in Round 2 (90%): plan:37 matches source.md:11 and Task 1's own check catches a copy of plan:31.
- **Integration point**: Keep plan:31 vs plan:37 and Task 2 copying exactly (plan:50). Fix: use `age from its modification time` in plan:31 too. Credit Variant 1 as co-finder.
- **Risk**: Low

### Change 6: Note N2 = C-004, add INV-008 detail (base modified)
- **Source**: Base note 4; Variant 1 :11; invariant probe INV-008
- **Target**: Base note 4 (append one sentence)
- **Rationale**: Note, 95%.
- **Integration point**: Keep test:1276-1283 (all phrases stripped at once) and the per-phrase pattern at test:1227-1256. Add: removing the heading phrase alone already fails the check (test:899-902), so `test_rule_check_fails_when_rule_removed[WC-9]` passes whether or not the new pins exist; plan:52 is true of `_check_rule` (test:897-898) but no planned test demonstrates it.
- **Risk**: Low

### Change 7: Note N3 = C-006, merge base notes 6 and 7 with Variant 1's U-002 (base restructured)
- **Source**: Base notes 6, 7; Variant 1 :12; Variant 1 Round 2 new evidence 3
- **Target**: Base notes 6 and 7 (replace with one note)
- **Rationale**: Note, 95%; all advocates agreed the two sources combine.
- **Integration point**: Task 5 (plan:84) cites lines that are already stale before any edit: WC-5 cited `:59` is at contract :61; the lock sentence cited `:45` is at :46 (tech-ref:713); `:46` on tech-ref:712 cites WC-10, which is at contract :47 and is not a WC-9 citation. Executor must re-read the edited contract, not shift by a fixed offset (plan:84, :87 already ask for a re-read). Other stale numbers outside Task 5's scope (tech-ref :292, :325) stay; the plan could say so.
- **Risk**: Low

### Change 8: Note N4 = C-007, keep (base original)
- **Source**: Base note 5; invariant probe INV-009
- **Target**: Base note 5 (keep, light edit)
- **Rationale**: Note, 90%.
- **Integration point**: Task 3 partly repeats Task 2 (plan:58); `_check_rule` searches the whole file (test:897), so "inside WC-9" is tested for one phrase only; the failure companion does not say where to put the old sentence back, and if it is put back outside WC-9 the companion fails for the wrong reason.
- **Risk**: Low

### Change 9: Note N5 = A-001, phrase pins prove wording only (new)
- **Source**: Shared assumption A-001 (all advocates QUALIFY); invariant probe INV-007
- **Target**: New note after N4 (insert)
- **Rationale**: Note, 95%.
- **Integration point**: `RULE_PHRASES` pins are this repo's contract-test form for normative text (test:124, :891-902) and prove that wording exists, not that it sits inside WC-9. Scoping WC-9 pins to the section, with a uniqueness guard like the API-error tests (`body.count(phrase) == 1`, test:1243), would be stronger. Not blocking.
- **Risk**: Low

### Change 10: Drop base note 8 (C-008)
- **Source**: Base note 8
- **Target**: Remove
- **Rationale**: Unanimous Drop after Round 2: Task 3 depending on Task 2 (plan:56) costs nothing.
- **Risk**: Low

### Change 11: Separate section "Note on the audit itself" = C-009 (from Variant 2)
- **Source**: Variant 2 :12-14, narrowed by debate
- **Target**: New section after the findings, outside the plan finding count
- **Rationale**: Note, 90%; all advocates agreed it concerns the reflect coverage matrix, not the plan, and does not affect the verdict. Variant 2 conceded the source.md:27-32 span is too broad.
- **Integration point**: reflection-card.md:22 (INF-008) cites source.md:19 for the WC-5 mapping, which is at source.md:20. The inferred rows also omit the WC-9 git-write restriction (source.md:19) and "age is a hint, not proof" (source.md:26); both are covered by the plan's constraints and wording (plan:21, :31). Graded Note.
- **Risk**: Low

### Change 12: Checked list and caveats (base modified)
- **Source**: Base :20-32; Variant 1 :14-22; Variant 2 :16-23
- **Target**: Base "Checked and found no defect" (merge)
- **Rationale**: Keep only items the debate did not overturn.
- **Integration point**: Keep base items, but qualify "Task 2 needs no new test code" as "for the five planned phrases"; qualify "All 8 inferred requirements map to a task" by pointing to the audit note. Add from Variant 1: heading phrase and `WC-9` share contract :42, so the same-line rule (test:899-902) holds; `RULE_PHRASES["WC-9"]` at test:124; helpers `_contract()` (test:887) and `_patched_copy` (test:1207) exist. Add from Variant 2: the plan keeps the WC-9 git-write restrictions and the WC-5 mapping (plan:21). Keep the base caveat "No commands or tests were run" and add one line naming the INV-006 residual: Task 4's "same four facts" (plan:71, :75) omit the no-raise, no-Orca-environment and age-is-a-hint clauses; source.md:11 asks only to align the repeated rule, so this is not a finding.
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base / Rejecting |
|------------|-------------------|---------------------------|
| C-001 | Variant 1: PASS (with notes) | Variant 1's own advocate conceded in Rounds 1 and 2; two Blocking findings verified |
| C-002 grade | Variant 2: "Drift, labelled MEDIUM, graded Blocking (Missing)" | Mixed scales; Variant 2's advocate conceded; merged card says Blocking (Missing) only |
| C-003 grade | Variant 3: Medium | All advocates moved to Note in Round 2 |
| C-008 | Variant 3 note 8 kept | Unanimous Drop |
| S-001 | Variant 2's separate Deviations / matrix-note sections | Base single graded findings list preferred unanimously; the audit note still gets its own section (Change 11) |
| A-002 | Variant 1's reliance on prose (plan:30-32) to satisfy source.md:11 | Rejected by all advocates: QA checks acceptance criteria |
| INV-006 | Add as a finding | LOW, defensible, not debated; recorded as a residual line only (Change 12) |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Verdict counts mismatch findings | Recount from findings |
| 2, 3 | Low | Fix text overstates what the plan needs | Revert to base fix sentence |
| 4 | Low | Extra Medium the plan author disputes | Remove M1 |
| 5-10 | Low | Note wording | Revert to base note |
| 11 | Low | Audit note mistaken for a plan finding | Keep outside the count |
| 12 | Low | Checked list claims an overturned item | Remove the item |

## Review Status
- [x] Auto-approved (default; --interactive not set)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-01T09:05:00Z
