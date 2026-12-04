# Pass 2 (reverse order): C, then B, then A

Repo claims were checked against WORKER-CONTRACT.md lines 420-457, classify.py lines 570-600 and the worker_stop README lines 1-26. Claims about files I was told not to open (closeout SKILL.md line 66, test_worker_contract.py line ranges, closeout.md line 76, contract lines 305-318) could not be checked and were not counted against any variant.

| Code | Variant | Verdict | Evidence |
|---|---|---|---|
| CO1 | C | M | Q1-Q5 each answered with a recommendation; sections 1-5 (decisions, FRs, boundaries, tests, risks) all present. |
| CO2 | C | M | FR-5 (error, timeout, missing row), FR-7 (interruption, repeat wake), shared-terminal and failed-worker cases. |
| CO3 | C | M | FR-1 needs a complete closeout; FR-2 needs Orca runId/dispatchId; release syntax must be verified first. |
| CO4 | C | M | FR-5 settled only when terminalState reads released; FR-8 every finished worker accounted. |
| CO5 | C | M | Section 3 lists what is not rebuilt, no watcher, no CLI, no stop or abandon, no other Runs. |
| CR1 | C | M | Cites for classify.py 572-588, contract lines 439, 440, 446 and README line 26 and 15-22 all match the source. |
| CR2 | C | N | Q5 demands a recorded handle and a handed-off handoff; by closeout the handoff has moved on (lines 427, 435) and level none has none, so release is always blocked and cleanup stays blocked too. |
| CR3 | C | M | Run, Dispatch, terminalState, retained, released used consistently; Closure safeguards match the clause at line 439. |
| CR4 | C | M | Q2 (settle before cleanup) agrees with the rule that cleanup waits for unresolved settlement; no conflicting statements found. |
| CR5 | C | M | Each recommendation carries a reason, for example the classify.py result for the reclaimable/release pair. |
| ST1 | C | M | Decisions, requirements, boundaries, tests, risks in a sensible order. |
| ST2 | C | M | Q headings at one level, FRs at one level, sections numbered 1-5. |
| ST3 | C | M | Decisions, requirements, non-goals, tests and risks each kept in their own section. |
| ST4 | C | M | Q1-Q5, FR-1..FR-9 and named test ideas, with cross references such as FR-3 to Q1. |
| ST5 | C | M | FRs written as "shall" statements with numbered IDs. |
| CL1 | C | N | "meaningful retainedReason", "conservatively", "relevant finished worker" and "unsafe" have no test in the text. |
| CL2 | C | M | FR-5 names the operation, the reread and the exact state to see; nine named test ideas. |
| CL3 | C | M | Each of the five sections has a stated purpose. |
| CL4 | C | M | Post-merge finish, Closure clause, terminalState and nextAction anchored to lines or fields on first use. |
| CL5 | C | M | Q1 options with a default until the owner answers; verify syntax at implementation time. |
| RK1 | C | M | Shared-terminal ambiguity blocks release, failed workers make filters insufficient, unverified retention blocks automatic settlement. |
| RK2 | C | M | Each risk has a response: block on ambiguity, verify syntax, treat failure as unresolved. |
| RK3 | C | M | FR-5 unresolved reporting and FR-7 read current state before any retry. |
| RK4 | C | M | Orca read failures and timeouts cannot give an all-accounted result (FR-5, FR-8). |
| RK5 | C | M | Readback after release (FR-5) and per-wake Run accounting (FR-8). |
| IV1 | C | M | FR-8 reads every page; incomplete pagination cannot produce all-accounted. |
| IV2 | C | M | FR-1 completed Task with remaining work; FR-3 rereads state between closeout, hand-back and Orca. |
| IV3 | C | M | FR-2 blocks on missing identity; FR-3 freshness; unverified retention write is named as an unguarded assumption. |
| IV4 | C | M | Nine handles with several rows, and pages read must cover all rows before declaring all accounted. |
| IV5 | C | M | Cleanup_independence test and rule that cleanup cannot run while settlement is unresolved or retention needs the worktree. |
| CO1 | B | M | Q1-Q5 and sections 1-5 present with FR-1..FR-12. |
| CO2 | B | M | FR-4 zero or several rows, FR-6 failed release, unowned rows, FR-7 no fallback. |
| CO3 | B | M | FR-2 trigger on closeout result; FR-5 verified help read needed; Run id and recorded Dispatch id required. |
| CO4 | B | M | FR-5 success is a reported release or row already released; FR-8 terminal-settled mark. |
| CO5 | B | M | Section 3: no closeout change, no new watcher or CLI, no other Runs, release.py unrelated. |
| CR1 | B | N | Cites README line 17 for reclaimable counts (that is the dispatched row, counts are on lines 18 and 20), states 149 retained (the table gives 175), and says sweep treats the pair as releasable while classify.py returns "could not determine". |
| CR2 | B | M | Uses the release operation on a matched Dispatch row, needs no terminal handle, so it is workable under the contract. |
| CR3 | B | M | Release, retained row, Run check used consistently; retained rows are kept distinct from Orca's retained state. |
| CR4 | B | M | Recommends same yes and openly lists its cost in risks; FRs agree with the decisions. |
| CR5 | B | M | Q1 rests on line 446 and the Cleanup text at line 451, both correct as read. |
| ST1 | B | M | Same logical five-section order. |
| ST2 | B | M | Consistent heading depth, FRs as flat list. |
| ST3 | B | M | Sections have distinct roles. |
| ST4 | B | M | Q1-Q5, FR-1..FR-12, named tests, line number cross references. |
| ST5 | B | M | Numbered FRs with trigger, action, failure and scope clauses. |
| CL1 | B | M | Closed reason list and exact outcomes (zero or several rows means release nothing, tell once). |
| CL2 | B | M | Named reasons, named mark, named test with its mutation. |
| CL3 | B | M | Each section has a clear role. |
| CL4 | B | M | Releasable row and retained row defined in Q3 and Q4 with line anchors. |
| CL5 | B | M | Q1 three answers with effects; verified help read before FR-5. |
| RK1 | B | M | Backlog not cleared, unowned rows left reclaimable, same-yes can strand a terminal, syntax unverified. |
| RK2 | B | M | Report unowned rows, verified help read, owner can pick separate yes; backlog gets its own decision. |
| RK3 | B | N | FR-6 reports a failed release once and never retries, but gives no recovery path. |
| RK4 | B | M | Orca release failure or unreadable result (FR-6); orca guard and unverified syntax named. |
| RK5 | B | M | Run check reports one line per retained row and flags unexplained reclaimable rows. |
| IV1 | B | M | FR-4 zero or several matching rows means release nothing. |
| IV2 | B | M | Q4 matches runId, dispatchId across handoff.execution, adoption row and worker list. |
| IV3 | B | M | Unowned rows never released; unverified helper names and Orca write rights flagged. |
| IV4 | B | M | Expects exactly one matching row per Dispatch; zero or several stops. |
| IV5 | B | M | Same-yes tied to cleanup can strand a terminal; the order release, archive, retire is stated. |
| CO1 | A | M | Q1-Q5 and sections 1-5 present with FR-1..FR-13. |
| CO2 | A | M | FR-7 failed release or row still reclaimable, FR-4 other Run, FR-9 repeat wake, FR-2 open hand-back. |
| CO3 | A | M | FR-2 trigger, FR-4 Orca ids, FR-6 syntax from a verified read. |
| CO4 | A | M | FR-10 unaccounted must be zero after a finished Run is settled; FR-6 terminal-released mark. |
| CO5 | A | M | Section 3 lists closeout, CLI, state machine, stop or abandon and other Runs as out of scope. |
| CR1 | A | M | README lines 18, 19, 20, 26 and classify.py line 584 and contract lines 439-451, 457 all match the source. |
| CR2 | A | M | Uses Orca's reclaimable/release pair and a Dispatch release, avoiding the Closure clause handle rules. |
| CR3 | A | M | Releasable row defined once and reused; marks and reasons named consistently. |
| CR4 | A | N | FR-10 marks pre-closeout rows `no-closeout`, and FR-9 says any settlement mark stops the question, so those rows are never asked after closeout. |
| CR5 | A | M | Reasons given from lines 446 and 442, and the fixture counts. |
| ST1 | A | M | Same logical order. |
| ST2 | A | M | Consistent heading depth. |
| ST3 | A | M | Decisions, requirements, non-goals, tests, risks separated. |
| ST4 | A | M | Q1-Q5, FR-1..FR-13, named tests, line cross references. |
| ST5 | A | M | Numbered FRs with placement, trigger, scope and failure clauses. |
| CL1 | A | M | Fixed question text and closed reason set; no untested qualifiers found. |
| CL2 | A | M | Exact question wording, named marks, named tests with mutations. |
| CL3 | A | M | Each section has a clear role. |
| CL4 | A | M | "Releasable row" defined once in FR-3 and anchored to the classifier pair. |
| CL5 | A | M | Q1 effects of each answer; FR-13 seam for an exemption later. |
| RK1 | A | M | Extra ask per merged PR, unsupervised rows stay unsettled, shared handles can mismatch, release after retire uncertain. |
| RK2 | A | M | Match by dispatchId, order release first, FR-13 seam, report unsupervised rows. |
| RK3 | A | M | FR-7 report once, never retry in a loop, new release needs a new yes. |
| RK4 | A | M | Refused or failed release read from releaseError; guard blocked Orca so syntax is UNVERIFIED. |
| RK5 | A | M | Read back after release and wake report counts (FR-6, FR-10). |
| IV1 | A | N | One worker-list read with no handling of empty, single or paged (max size) results. |
| IV2 | A | M | Matches runId, dispatchId, dispatchStatus and worktreeId across Orca, handoff and run note. |
| IV3 | A | M | dispatched rows never touched, unsupervised rows excluded, unverified retain write named. |
| IV4 | A | M | FR-10 released, retained, unaccounted counts must reconcile; nine handles share rows. |
| IV5 | A | M | Release before cleanup so a missing cleanup yes leaves no unaccounted terminal; questions independent. |

## Subtotals

| Dimension | C | B | A |
|---|---|---|---|
| CO (5) | 5 | 5 | 5 |
| CR (5) | 4 | 4 | 4 |
| ST (5) | 5 | 5 | 5 |
| CL (5) | 4 | 5 | 5 |
| RK (5) | 5 | 4 | 5 |
| IV (5) | 5 | 5 | 4 |

## Totals (out of 30)

- Variant C: 28
- Variant B: 28
- Variant A: 28
