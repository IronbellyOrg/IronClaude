
## Round 2: Rebuttals

Not run: depth=quick.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L1 | Variant 2 | 95% | All three advocates: the only variant that argues the owner's limit for both guards. Advocates 1 and 3 conceded. |
| S-002 | L2 | Variant 2 | 97% | All three: the only variant whose exact edits were run (probe3.out line 93: 350 compared, 0 from refused to allowed). Advocates 1 and 3 conceded. |
| C-001 | L3 | Variant 2 | 92% | All three: same results as variant 1 by reading, line 643 untouched, a free name; variant 3 is safe but about nine times larger and unrun. Advocate 3 found no command where the edit differs from its claim. |
| C-002 | L3 | Variants 2 and 3 (same clause) | 97% | All three: the "nothing pending" clause keeps Run 2 rows 1 and 3 refused; variant 1's plain test flips them. Advocate 1 conceded. |
| C-003 | L1 | Variant 2 | 95% | All three: `LL_PN` has no hit in the script; `LL_SI` is a word index already; variant 3 names nothing. Advocate 1 conceded. |
| C-004 | L3 | Variants 1 and 2 (same result) | 95% | All three: the cross-name message stays allowed as today; variant 3's refusal has no safety gain. Advocate 3 conceded. |
| C-005 | L2 | Variant 2 | 95% | All three: four line edits, line 643 and the pattern groups untouched. Advocates 1 and 3 conceded. |
| C-006 | L2 | Variant 2 | 90% | All three: named rows, version pins, a stale-6 case, lookalikes. Two rows must be added (see below). |
| C-007 | L2 | Variants 1 and 2 (same result) | 93% | All three: the raw check runs once. Advocate 3 conceded the unmeasured second pass. |
| X-001 | L3 | Variants 2 and 3 | 98% | All three: variant 1 contradicts the owner's limit by its own Risks and by Run 2. Advocate 1 conceded. |
| X-002 | L3 | Variants 1 and 2 | 95% | All three: allowed is right; nothing is gained by refusing. Advocate 3 conceded. |
| A-001 | L3 | QUALIFY (3 of 3) | 90% | One extra name is the right scope; the merged fix must state in writing that other spellings stay unseen and keep the lookalike row `orca-idex`. |
| A-002 | L2 | ACCEPT (3 of 3) | 90% | The version line is what the claim-time check compares; no advocate opened that file, so this rests on the cited pin `orca_worktree.py:1022` (read by the orchestrator in Wave 3). |
| A-003 | L3 | ACCEPT 1, QUALIFY 2 | 85% | Name-neutral reduction at launch guard line 592 and worktree guard `base()`; path, `sudo`, `env`, `command`, heredoc and subshell forms measured in Run 3; forms outside that list are unmeasured. |

### Points raised by advocates that no variant covers

| Id | Raised by | Statement | Status |
|----|-----------|-----------|--------|
| N-1 | Advocate 1 | `orca-ide worktree create() orca status` stays allowed after the fix (allowed today, Run 2 row 4). No variant lists it as a risk or a test row. | Not a regression. Carry into the merged fix as a named residual and a pinned row. |
| N-2 | Advocate 2 | A harmless pending `orca` collection, an empty `()`, then `orca-ide worktree create` without `--agent` stays allowed with the "nothing pending" clause. Read from lines 117 and 145, not run; validity as shell not confirmed. | Not a regression (allowed today). Carry into the merged fix as a named residual and a pinned row. |
| N-3 | Advocates 2 and 3 | The proof for variant 2's launch guard edit rests on a variable set inside the word loop plus a measurement, not on an untouched block. | Review cost, not a defect. Carry variant 3's "today's text is used whenever a word `orca` is seen" wording into the merged argument. |

## Convergence Assessment
- Points resolved: 14 of 14
- Alignment: 100% (unanimous)
- Threshold: 80%
- Taxonomy coverage: L1 2 points, L2 5 points, L3 7 points, all three levels addressed; no forced round
- Invariant probe gate: not applied (Round 2.5 skipped at depth quick)
- Status: CONVERGED
- Unresolved points: none
