# Round 1: Variant 2 Advocate (qa persona, default model)

<!-- Persisted by the orchestrator, 2026-12-10T22:07Z; content as returned -->

### Position summary

V2 is the narrower card and V1 beats it on breadth, but V2 gets three things right the merged card needs: (1) the mechanism of F1 the code actually shows: Orca's join field is `assigneeHandle`, a terminal handle (probes.py:581), and a cut tail on path B goes to `j.left` and returns (classify.py:768-777), while V1 leans on `JOIN_PATH` (classify.py:42), read only by `_origin_unknown` (:894); (2) the conflict traced to the source document (source.md:3 vs :19/:28, V2:27); (3) the rollout boundary (source.md:13 vs plan:15). V2's MAJOR grade fits better than V1's CRITICAL: plan:81 reopens a `coverage_excluded` row seen again.

### Steelman of Variant 1

V1 is the card an executor needs: it records which line numbers held (V1:12-21); its F2 is a true acceptance hole (test_asks.py:1, test_report.py:562 comments only; real pins tests/skills/test_worker_contract.py:289-316; plan:34 cannot catch a bad edit); its F1 fix (`stale and idx not in joins.left` plus a path-B test) is cheap and sound (`j.left` holds exactly the Orca-matched unjoined tails, :776, :798, :801, :824); F4-F8 hold (report.py:24-25; relay.py:77-80; unset field; unrelated hits; merged-output.md:63 vs plan:29); it points at the live data, and the orchestrator note says neither live id has a `j.left` note, so V1's guard would not block the live fix.

### Strengths claimed (numbered, with evidence)

1. **Right reason for F1:** `session_join = _get(show, "dispatch", "assigneeHandle")` (probes.py:581), so path A (`r.session_join == sid`, classify.py:816) does not match in production; every Orca-worker tail goes through path B, where an incomplete tail goes to `j.left[idx]` and returns (:768-777). V1's constant does not explain this (C-001 Held for V2, Partly held for V1).
2. **Conflict traced to its source** (V2:27): source.md:19 and merged-output.md:63 say "Orca-joined rows (:1057) stay strict" in the join-code sense; plan:21 and :54 are literally true; the gap is with source.md:3. Tells the owner the design needs fixing, not just a sentence.
3. **Honest limit on the claim** (V2:38); orchestrator note confirms neither live row has a `j.left` note: reachable in principle, absent in the live data.
4. **Rollout boundary** (source.md:13 vs plan:15; no coverage.yaml row); records it "not as an added release task" (V2:44).
5. **Why the planned test proves nothing** (plan:57; probes.py:949).
6. **Extra evidence:** an Orca row with no joined tail gets `ask_coverage_unknown=False` (classify.py:1057-1059); today the unjoined loop (:1090) is the only coverage signal for a cut-tail Orca worker, so Task 3's `and not stale` leaves it with none.
7. **More accurate severity:** plan:81 reopens a row seen again; merged-output.md:63 narrows the risk; MAJOR and blocking fits better than CRITICAL.

### Weaknesses identified in Variant 1 (numbered, with evidence)

1. Wrong cause for F1: `JOIN_PATH` read only at :894; setting it to "A" would not route cut tails differently.
2. Ask loss overstated (V1:44 vs plan:81), inflating CRITICAL (V1:50).
3. "False" too strong (join-code sense true; :1056-1059 untouched).
4. Unproven "only ever" (depends on A-001).
5. Code cited under role `spec` (V1:50).
6. No deviation classes (S-005).

### Concessions

1. Missed F2 (X-002); "Tasks 1-6 each cover their acceptance items" (V2:33) wrong; 63/66 (V2:31) too high.
2. Missed F8 (X-003).
3. No fix for F1 (C-002); V1's guard and alternative are better.
4. Severity disagrees with itself (V2:18-19 vs V2:43-44).
5. No checked-and-correct record or open-risk list (S-002, S-003); missed F4-F7.
6. Model line unverified (V2:47).

### Shared assumptions

- **A-001: QUALIFY.** `assigneeHandle` is a handle by design, but nothing forbids equality; V1's guard is right either way because path A's several-rows case also writes `j.left` (classify.py:824). Add a path-B test.
- **A-002: QUALIFY.** Join-code sense makes plan:21/:54 true (merged-output.md:63); source.md:3 states intent in the Dispatch sense; F1 is a scope decision for the owner.
- **A-003: QUALIFY.** The tail argument applies to Orca workers too, but an excluded worker loses its only coverage signal (classify.py:1057-1059) and a supervisor may wait on its Dispatch: higher cost even at the same probability.

### Per-point positions

- S-001 EQUAL; S-002 V1; S-003 V1; S-004 V1; S-005 V2 (uses the deviation categories the role asks for); S-006 EQUAL; S-007 EQUAL (V1 wrong role, V2 code only in table).
- C-001 V2; C-002 V1; C-003 V1; C-004 V1; C-005 V1; C-006 V1; C-007 V1; C-008 V1; C-009 V1; C-010 V2; C-011 V1 (but "never relayed again" contradicted by plan:81); C-012 V1 (checking the live ids is actionable); C-013 V2.
- X-001 V2 (MAJOR and blocking); X-002 V1; X-003 V1.
- A-001 EQUAL; A-002 V2; A-003 EQUAL.

(Advocate ran no tests; live-id status from the orchestrator note.)
