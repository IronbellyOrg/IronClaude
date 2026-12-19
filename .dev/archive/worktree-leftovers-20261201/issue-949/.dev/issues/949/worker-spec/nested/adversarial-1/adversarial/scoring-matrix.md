## Scoring Matrix

Basis: total diff points = 10 S + 18 C + 8 X + 11 A = 47 (U- points are not scored). Final position is each advocate's round-2 table. For A- points the ACCEPT/REJECT/QUALIFY responses decide; the round-2 files restate no responses, so the round-1 responses stand. Confidence: unanimous starts at 90 (95 if the advocates' mean round-2 confidence is 85 or more), majority at the two majority advocates' mean confidence clamped to 60-89, unresolved at 50. Add 10 when a losing variant's advocate conceded in text, including a stated position change. Unanimous results cap at 99 because no point has all three explicit concessions. Majority results cap at 89.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L1 | A | 99 | All three name A in round 2 (C and B moved to A); B conceded. Sequence and roles make the actors traceable. |
| S-002 | L2 | B | 95 | Unanimous B. The root-cause opening grounds the design before it prescribes. |
| S-003 | L2 | A | 99 | Unanimous A; C conceded its bundled FRs. One-line FRs map to single tests. |
| S-004 | L1 | A | 90 | Unanimous A. Stubbed and snapshot ACs are executable. |
| S-005 | L2 | A | 99 | Unanimous A; B conceded. Only A has a roles table and sequence. |
| S-006 | L2 | A | 90 | Unanimous A in round 2 (C moved from B). A's named risks R-1 to R-5 are actionable. |
| S-007 | L3 | C | 99 | Unanimous C; A moved to C in round 2. Named transitions that keep the last committed state on error. |
| S-008 | L2 | B | 99 | Unanimous B; C conceded. B is the only variant that weighs alternatives. |
| S-009 | L1 | A | 99 | Unanimous A; C conceded. Explicit non-goals constrain scope. |
| S-010 | L1 | C | 60 | B and C pick C; A dissents (relative paths). Absolute paths identify sources without ambiguity. |
| C-001 | L2 | Unresolved | 50 | A (keep a bounded setup agent), B (no agent needed) and C (keep it) all differ in round 2, at confidence 55 each. |
| C-002 | L2 | A | 80 | A and C pick A; B dissents. C conceded that A gives the concrete start command. |
| C-003 | L2 | A | 99 | Unanimous A in round 2; C conceded its two-file split. One versioned handoff file beats duplicated state. |
| C-004 | L2 | B | 90 | Unanimous B. B alone weighs the three channels. |
| C-005 | L3 | Unresolved | 50 | A (recorded-handle retire), B (nothing to retire) and C (prove stopped) all differ. |
| C-006 | L3 | C | 89 | A and C pick C; B dissents; A conceded that R-1 automates a person's step. Escalation beats automating release. |
| C-007 | L3 | C | 90 | Unanimous C. Persisting the execution nonce survives retries. |
| C-008 | L3 | C | 99 | Unanimous C; B conceded it has no write-integrity rules. Revision checks plus fsync are stronger. |
| C-009 | L3 | C | 99 | Unanimous C; A conceded that re-running the claim is unsafe after a timeout. Ambiguous startup blocks another attempt. |
| C-010 | L3 | C | 90 | Unanimous C. Lost-reply reconciliation through `worker-list` is explicit. |
| C-011 | L3 | C | 62 | A and C pick C; B dissents in round 2. The contract says nothing starts while the coordinator is down. |
| C-012 | L2 | A | 75 | A and C pick A; B dissents. A gives a concrete level, row and nonce contract for `brief.build`. |
| C-013 | L2 | A | 70 | A and C pick A (C moved to A and conceded); B dissents. A's single `--role` flag is the smallest seam. |
| C-014 | L2 | B | 99 | Unanimous B; A conceded. B corrects the issue's wrong premises. |
| C-015 | L3 | C | 99 | Unanimous C; A and B conceded. Only C rechecks approval on ownership transfer. |
| C-016 | L2 | B | 60 | B and C pick B; A dissents. B names who writes `continue.md`. |
| C-017 | L2 | C | 99 | Unanimous C in round 2; B moved to C. Crash-injection and concurrency tests cover real gaps. |
| C-018 | L1 | B | 80 | B and C pick B; A dissents. B has the smallest file list. |
| X-001 | L2 | Unresolved | 50 | A (initial agent exists), B (not needed) and C (retain it) all differ at confidence 55 to 60. |
| X-002 | L3 | B | 60 | B and C pick B (C moved from A); A holds A. Submit is a prompt flag tied to level `full`, so a caller change does not change who opens the PR. |
| X-003 | L2 | A | 80 | A and C pick A (C moved and conceded); B dissents but partly conceded the Run-binding gap. One supervised `worker-start` path. |
| X-004 | L3 | Unresolved | 50 | A (required recorded-only closure), B (optional) and C (prove stopped) all differ. |
| X-005 | L3 | C | 99 | Unanimous C; A conceded. A timeout may mean the agent started, so no blind retry. |
| X-006 | L3 | C | 99 | Unanimous C; B conceded. The launch check precedes the entry write. |
| X-007 | L3 | C | 99 | Unanimous C; A conceded. Release of the dead session stays a person's step. |
| X-008 | L2 | A | 72 | A and C pick A; B dissents. One adoption path needs a level-aware brief. |
| A-001 | L3 | QUALIFY | 90 | All three QUALIFY. Coordinator identity and wake discovery must be specified. |
| A-002 | L3 | QUALIFY | 90 | All three QUALIFY. Atomic replace plus fsync and invalid-record blocking are needed. |
| A-003 | L3 | QUALIFY | 90 | All three QUALIFY. The adoption store must serialize concurrent callers. |
| A-004 | L3 | REJECT | 80 | A and C REJECT, B QUALIFY; B conceded the check-then-write gap. A start-intent entry must be written before launch. |
| A-005 | L2 | ACCEPT | 70 | A and B ACCEPT, C QUALIFY. The watcher argv stays unchanged and tests pin it. |
| A-006 | L2 | ACCEPT | 90 | All three ACCEPT. Level `none` is protected by byte-identical regression tests. |
| A-007 | L3 | ACCEPT | 70 | A and B ACCEPT, C QUALIFY (observe real binding before rollout). All three flag the OB-H1 gap. |
| A-008 | L2 | ACCEPT | 90 | All three ACCEPT. Handoff fields are data, never executable text. |
| A-009 | L3 | QUALIFY | 70 | A and B QUALIFY, C REJECT. A reused worktree must be checked for leftover records or agents. |
| A-010 | L3 | REJECT | 80 | A and C REJECT, B QUALIFY; B conceded the approval recheck. Eligibility must be rechecked at launch. |
| A-011 | L3 | QUALIFY | 90 | All three QUALIFY. Ending a turn does not stop a resumed session. |

## Convergence Assessment

- Points resolved: 43 of 47 (agreed = unanimous or majority; unresolved = no majority).
- Round 1 alignment: 40 / 47 = 0.851. Unresolved in round 1: C-001, C-002, C-005, C-013, X-001, X-003, X-004 (7).
- Round 2 alignment: 43 / 47 = 0.915. Round 2 resolved C-002, C-013 and X-003 (C moved to A on each).
- Threshold: 0.75.
- Status: CONVERGED (diff-point score only).
- Unresolved point IDs (4): C-001, C-005, X-001, X-004.
- All four turn on one disputed question: whether an initial agent exists and how earlier sessions are closed.

## Taxonomy Coverage

A point counts as addressed when at least two advocates gave a round-2 position. All three advocates gave a round-2 position on every point, so every point is addressed.

| Level | Points | Addressed | Agreed | Unresolved |
|---|---|---|---|---|
| L1 | 5 | 5 | 5 | 0 |
| L2 | 20 | 20 | 18 | 2 (C-001, X-001) |
| L3 | 22 | 22 | 20 | 2 (C-005, X-004) |
| Total | 47 | 47 | 43 | 4 |

L1 points: S-001, S-004, S-009, S-010, C-018.

Gate: PASS. Each of L1, L2 and L3 has at least one addressed point.

## Points Won

S, C and X points (36), final matrix:

| Variant | S | C | X | Total |
|---|---|---|---|---|
| A | 6 | 4 | 2 | 12 |
| B | 2 | 4 | 1 | 7 |
| C | 2 | 8 | 3 | 13 |
| Unresolved | 0 | 2 | 2 | 4 |

A- shared-assumption points (11), by response: ACCEPT 4 (A-005, A-006, A-007, A-008), REJECT 2 (A-004, A-010), QUALIFY 5 (A-001, A-002, A-003, A-009, A-011). All 11 agreed; none unresolved.

Overall unresolved: 4 of 47.
