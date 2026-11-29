
## Scoring Matrix

Winner and agreement come from the mechanical Round 2 tally (scoring/convergence-round2.md). Confidence follows the protocol's winner-determination rule (unanimous: 90%; majority: 70%; 100% never assigned; concession boost not applied). The advocates' own mean stated confidence (Round 2) is shown beside it, because unanimity on a winner token is not proof of truth (lead rule 1) and the advocates' stated confidence is moderate. Grade is the agreed grade token. "plan" = `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md`.

| Diff Point | Winner | Grade | Confidence | Advocates' mean | Evidence Summary |
|------------|--------|-------|------------|-----------------|-----------------|
| S-001 | V3 | n/a | 90% | 62% | Only Variant 3's header breaks the total down by grade (`variant-3-original.md:9`); the merged header follows it. |
| S-002 | V1+V3 | n/a | 90% | 68% | A consequence column forces the named affected action the grading rules need (`variant-1-original.md:13`, `variant-3-original.md:13`). |
| S-003 | V2 | n/a | 90% | 77% | Only Variant 2 has a Required correction section with a success condition (`variant-2-original.md:27-29`). |
| S-004 | V2 | n/a | 90% | 77% | Variant 2 spells the location as a full repository path (`variant-2-original.md:15`). |
| S-005 | V2 | n/a | 90% | 75% | Every Variant 2 citation resolves; Variant 1's never-stage rule has no line and Variant 3's "story572" names none. |
| S-006 | V2+V3 | n/a | 90% | 75% | Their header counts match their rows; Variant 1's summary corrects a header count its header lacks. |
| S-007 | V2 | n/a | 90% | 62% | Variant 2 lists its audit units including `source.md:24`; the merge extends the frame to story rows 29-42 and plan-step conflicts. |
| S-008 | V1+V2+V3 | n/a | 90% | 60% | All three put "LABEL; Grade" in one cell; the merged card shows label and grade as separate fields. |
| S-009 | V2 | n/a | 70% | 58% | One bullet per disposition (`variant-2-original.md:23-25`). Majority 2/3: Advocate 1 omitted the row. |
| S-010 | NONE | n/a | 90% | 62% | Merged mix 4 Blocking, 2 Medium, 2 Note, 2 rejected; no card has it. |
| C-001 | V1 | Blocking-Decision | 90% | 77% | Plan :29 keeps scratch project agents and plan :60 runs `make verify-sync`, which fails on any `.claude/agents/*.md` with no `src` twin (`Makefile:126-130`, `:218-226`, `:348-353`). Deduplicated with V3 F2; location restored to plan :29, :55, :60 (INV-017). |
| C-002 | V1 | Medium | 90% | 58% | Plan :42 names no source or order for "maintained" IDs, an unnamed input rather than an unsupported reason; nothing named rests on it. Variant 3's Blocking grade was withdrawn in Round 2. |
| C-003 | V3 | Blocking-Decision | 90% | 62% | Plan :42's stated reason ("the reserved shipped location") is unsupported: story :41 marks it UNVERIFIED and names a check the plan never ran; plan :46 and :55 rest on it. V3's "contradicted by cli/lab" basis is rejected. |
| C-004 | V2 | Blocking-Missing | 90% | 68% | `source.md:24` leaves the no-allowed-tier gateway question to the probe; plan Task 1 (:29-34) never asks it, and the proxy forwards such models unchanged so smoke calls cannot answer it by accident. |
| C-005 | V3 | Blocking-Missing | 90% | 72% | Story :38 requires a D6 exception line in the policy test, worded by agent name; plan :42-47 has none. D6 only; the D7 part is dropped. |
| C-006 | V2 | Not-a-defect | 90% | 75% | The shared-file gate is start-only (`source.md:21`, story :15) and the lead already checked it (story :50). Variant 1 withdrew F3. |
| C-007 | V2 | Not-a-defect | 90% | 67% | The route reaches the PR through committed docs and staged artifacts; the PR body is story step 10's job (story :59). Variant 1 withdrew F2. |
| C-008 | V3 | Medium | 90% | 65% | Adding `fable` has no source or story line and widens the frontmatter and reflect-default guards; nothing named rests on it. |
| C-009 | V3 | Note | 90% | 63% | The packaged-tier hash occurs three times; the planned tests catch a miss, so this is wording only. |
| C-010 | V1 | Note | 90% | 67% | Plan :29 names no harmless prompt for the pinned issue workers, whose own rules bound their writes. |
| C-011 | NONE | n/a | 90% | 67% | FAIL rests on C-001, C-003, C-004 and C-005; no card's blocking set matches. |
| X-001 | V1 | Blocking-Decision | 90% | 75% | No line names a scratch-cleanup deliverable, so Missing does not fit; the fix changes the plan :60 check outcome (Decision). |
| X-002 | V1 | Medium | 90% | 58% | Same as C-002. |
| X-003 | NONE | Blocking-Decision | 90% | 62% | Neither card states C-003's consequence correctly: "harmless" (V1) and "could fail future lab slot maps" (V3, SPECULATIVE) are both rejected. |
| X-004 | V3 | Blocking-Missing | 90% | 72% | Same as C-005; Variant 2's implicit coverage read the values, not the named line. |
| X-005 | V2 | Not-a-defect | 90% | 75% | Same as C-006. |
| X-006 | V2 | Not-a-defect | 90% | 67% | Same as C-007. |
| X-007 | V3 | Note | 90% | 63% | Same as C-009. |
| X-008 | V2+V3 | n/a | 90% | 75% | Variant 1's dangling "three Medium" sentence is dropped; merged header matches its rows. |
| X-009 | V2 | Not-a-defect | 90% | 75% | Variant 1 F3 claimed more than its own cited start-only requirement. |
| X-010 | V1 | n/a | 90% | 62% | Variant 3's own caveat was right; the layout it asked for is the spec's `.dev/evals/<campaign>/` storage that Variant 1 cited. |
| A-009 | V1+V2+V3 | QUALIFY | 90% | 70% | Holds on current files; the scan does not recurse and misses a lowercase `skill.md` (none exists). Precondition, not a finding. |
| A-010 | V1+V2+V3 | QUALIFY | 90% | 68% | Drift fits every upheld finding; C-003 is not a Necessary deviation and C-008 is not an Authorized expansion. |
| A-011 | V1+V2+V3 | QUALIFY | 90% | 67% | `source.md` lines that assign work carry weight; `source.md:24` is enough for Missing, below a Decided-block line. |
| A-012 | V1+V2+V3 | ACCEPT | 90% | 75% | The pin-first branch keeps the three pins exact. |
| A-013 | V1+V2+V3 | ACCEPT | 90% | 77% | The review-data entry moves with the file if #520/#549 move it. |
| A-014 | V1+V2+V3 | QUALIFY | 90% | 60% | #915 writes only its own route and allow-list facts on the alias page and builds on #922's failover facts. |
| A-015 | V1+V2+V3 | ACCEPT | 90% | 75% | D9 is recorded policy here, not existing eval code. |

## Convergence Assessment
- Points resolved: 38 of 38 (Round 1: 37 of 38, A-011 split; Round 2: 38 of 38)
- Alignment: 100%
- Threshold: 80%
- Taxonomy gate: PASS after Round 1 and after Round 2 (points addressed per level: L1 8, L2 13, L3 17); no forced round needed
- Invariant gate: BLOCKED after Round 2.5 (INV-017 HIGH UNADDRESSED); after the resolution round and independent re-check, HIGH + UNADDRESSED = 0 -> gate PASS. Remaining warning: INV-021 (MEDIUM, UNADDRESSED). Recorded dissent: INV-019 (Advocate 2 would allow only the plan's existing smoke IDs).
- Status: CONVERGED
- Unresolved points: none
- Caveat: winner-token unanimity coexists with moderate per-advocate confidence (58% to 77%). Agreement among advocates is not proof; every merged finding still goes through the reflect Wave 5 evidence validator.
