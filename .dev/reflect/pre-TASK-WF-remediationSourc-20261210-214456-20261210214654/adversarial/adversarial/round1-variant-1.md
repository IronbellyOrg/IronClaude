# Round 1: Variant 1 Advocate (analyzer persona, default model)

<!-- Persisted by the orchestrator, 2026-12-10T22:07Z; content as returned -->

### Position summary

Variant 1 is the better card to build the merged result from. It finds the same blocking problem as Variant 2 (F1), gives the owner a fix they can act on, and finds five more problems confirmed in the plan and code. Variant 2 says every task covers its acceptance items (V2:33) and counts 63 of 66 units adherent (V2:31); that misses the Task 1 test that cannot catch a bad contract edit (V1 F2) and the gap between the contract sentence and the design (V1 F8). Variant 2 is better on three points: why the production join leaves Orca worker tails unjoined (the handle evidence), where the conflict comes from, and the rollout limit the plan leaves out. The merged card should take those three from Variant 2.

### Steelman of Variant 2

- **The mechanism.** Orca stores a terminal handle, `assigneeHandle`, in `session_join`, not a Claude session id (probes.py:581). So path A (classify.py:816) does not find Orca workers in practice; they fall to path B, which leaves a cut tail unjoined (classify.py:768-777). Better evidence than Variant 1's appeal to `JOIN_PATH`.
- **Where the conflict comes from.** The source asks for the `and not stale` formula (source.md:19), states the outcome as sessions "that Orca does not track" (source.md:3) and says "Orca-joined rows stay strict" (source.md:11); in the join-code sense that last claim is literally true (merged-output.md:63 "(:1057)"). "A scope decision is needed" is fairer than "the claim is false".
- **Calibration and traceability.** Variant 2 says it did not check the two live transcripts (V2:38), and catches the missing rollout limit (source.md:13 vs plan:15).

### Strengths claimed (numbered, with evidence)

1. **Actionable fix for F1** (V1:25): keep Orca workers strict (exclude only when stale and not in `joins.left`, with a path-B test), or accept the reach and widen the Task 1 sentence; check the live ids first. Feasible: the unjoined loop skips only `joins.taken` (classify.py:1069) and `j.left` is keyed by the same `idx` (:776, :798, :801, :824). Variant 2 names no option (V2:27).
2. **Shows the planned test proves nothing in production** (plan:57 passes only for path A :816-825 or a forced flag; probes.py:949; :768-777), and explains why.
3. **F2:** plan:34 claims the two sweep tests "read the contract"; they name it only in comments (test_asks.py:1, test_report.py:562); real checks are under `tests/skills/` (X-002).
4. **F8:** merged-output.md:63 says "the contract sentence names it"; plan:29 does not (risk only in a code comment, plan:54).
5. **F4-F7 concrete and correct:** wrapped phrase at report.py:24-25 (plan:70); relay.py:77-80 makes non-dict `ask_coverage` unknown (plan:93); `TranscriptTail` field never set (plan:54); unrelated `"resolution"` hits.
6. **Record of what was checked** (V1:12-21), spot-checked and held.
7. **One consistent severity scale** (V1:25, V1:50) vs V2's HIGH (V2:18) / MAJOR (V2:43).

### Weaknesses identified in Variant 2 (numbered, with evidence)

1. Adherence summary too high: "Tasks 1-6 each cover their acceptance items" (V2:33) is false for Task 1 (plan:34; X-002).
2. Misses the design vs contract-sentence gap (merged-output.md:63 vs plan:29; X-003).
3. F1 has no remedy (V2:43).
4. Severity disagrees with itself (V2:18 vs V2:43).
5. No residual risks (file-name vs session-id match, probes.py:935; shorter `--window`).
6. Misses the wrapped Grep phrase (F4).
7. Findings block cites only source.md for a claim about code (V2:43).

### Concessions

1. **C-001:** `JOIN_PATH` (classify.py:42) is read only at :894; path A runs regardless. My stated reason was wrong; V2's `assigneeHandle` evidence (probes.py:581) is correct.
2. **C-013 / A-002:** "False in production" (V1:25) is overstated; in the join-code sense the Constraint is literally true. The defect is that this sense does not deliver "sessions Orca does not track" (source.md:3).
3. **Lost asks:** "never relayed again" is partly wrong; plan:81 reopens a `coverage_excluded` row seen again.
4. **F1 severity:** CRITICAL may be a grade too high if the owner accepts the reach; blocking still right.
5. **C-010:** missed the rollout limit at source.md:13.
6. **Live ids:** recommended but not checked; orchestrator note says neither live row has a `j.left` note.

### Shared assumptions

- **A-001: QUALIFY.** `session_join` is `assigneeHandle` (probes.py:581); handle and session id are different kinds of value, so path A almost certainly never fires, but nothing makes it impossible. Keep the path-B test.
- **A-002: QUALIFY.** Join-code sense makes the plan's claim true (merged-output.md:63); the source outcome (source.md:3) needs the Dispatch sense. The mismatch is the owner decision.
- **A-003: QUALIFY.** The design's reason (ask normally in the last turn) applies to Orca workers too, but a worker has a supervising Dispatch whose ask the owner expects covered; added risk real but small, must be stated.

### Per-point positions

| ID | Better | Reason |
|---|---|---|
| S-001 | EQUAL | Style. |
| S-002 | V1 | Auditable list vs a wrong aggregate count. |
| S-003 | V1 | Residual risks belong in a pre-execution review. |
| S-004 | V1 | One scale. |
| S-005 | EQUAL | Block categories are what gets parsed. |
| S-006 | EQUAL | Both honest. |
| S-007 | V1 | Block cites code for a code claim. |
| C-001 | V2 | `assigneeHandle` is the real mechanism. |
| C-002 | V1 | Concrete options plus a deciding check. |
| C-003 | V1 | Task 1 test cannot catch a bad edit. |
| C-004 | V1 | Minor but real ambiguity. |
| C-005 | V1 | Wrapped phrase defeats the Grep. |
| C-006 | V1 | Exact assertions. |
| C-007 | V1 | Field never set. |
| C-008 | V1 | Needs a recorded judgment. |
| C-009 | V1 | Design says the sentence names the risk. |
| C-010 | V2 | Rollout limit missing. |
| C-011 | V1 | Residual risks valuable; correct "never relayed again" (plan:81). |
| C-012 | EQUAL | Merged card needs both. |
| C-013 | V2 | More accurate framing. |
| X-001 | V1 | High grade fits; MAJOR minimum. |
| X-002 | V1 | Confirmed. |
| X-003 | V1 | Confirmed. |
| A-001 | EQUAL | V2 better evidence. |
| A-002 | V2 | Closer to stating it. |
| A-003 | EQUAL | Neither argues it. |

(Advocate ran no tests and did not check the live ids.)
