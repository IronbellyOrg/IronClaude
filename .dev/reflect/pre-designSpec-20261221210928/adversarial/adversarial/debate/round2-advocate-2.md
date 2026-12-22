# Round 2 rebuttal, advocate for Variant 2

Cites: plan:N is a line of .dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md. Code paths are repo-relative. I opened every line cited below in this round.

## E1. C-003 (Task 7): final position Medium

Steelman of Blocking (Decision). The opponent is right on the facts, and I concede them in full. A failed tick with `watch.json` present goes `detect` to `_health_only` (changes.py:241), which returns `consecutive_unreadable = state.consecutive_unreadable + 1` (changes.py:152, 166) and can flip `degraded` at HEALTH_LIMIT (changes.py:155-158). `deliver` then sees no changes, finds `s != before`, and calls `save` (pending.py:408-410). So `watch.json` is rewritten and plan:161 "leaves both files as they are" is false against today's code. Plan:159 also writes `fault.json` on a `not_seeded` tick, which plan:161 says is left alone. A test that asserts byte equality, as plan:161 words it, cannot pass, and an executor who forces it would stop the health counter and the degraded flag. I withdraw my Round 1 reason ("a failing test exposes it") as too weak: it understates that the sentence as written is unsatisfiable.

Why I still say Medium. The rule asks whether correcting the text changes a named decision, required behaviour or acceptance check. It does not:
- The named invariant is I5, second half. Its source wording forbids only deleting or resetting to turn health green (source S:223, S:303). Correcting plan:161 to "never deletes, never zeroes" restores I5; it does not change it.
- The acceptance check at plan:164 is named `test_failed_tick_never_resets_state_files` and its pass condition is that name. Only the gloss at plan:161 over-reaches. The corrected gloss matches the check's own name.
- Required behaviour is the same: the counter in `watch.json` must keep moving (pending.py:408-410 is the existing, tested path) and `fault.json` must be written (plan:159, the purpose of REQ-1347002). No one has to choose between two behaviours; the source already chose.
- Only one repair exists, so no decision. Contrast C-005 and C-002, where two repairs exist.
Grade: Medium, but top of the Medium band: the executor must be told, in the plan, the corrected sentence ("never deleted, never reset to a clean value; the unreadable counter and the fault count may rise"). Not run, read only.

## E2. C-009 and C-010: agree, Medium for both

- C-009. WORKER-CONTRACT.md:165 says "Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`." Line 167 says the coordinator reads engine status "on every start, wake and wait timeout". Plan:264 adds "reads `superclaude engine status` once" at session start or resume, "one read at session start, not a recurring prompt". After the edit the contract says both "every wake" and "once at start". Plan:262 edits the line-167 paragraph but names neither clause; plan:264 names neither line. No named decision changes (the start-read question is answered at source Q-D5) and plan:272 checks only wording against Tasks 5 to 7. The fix is a clause: say the start read is in addition to the per-wake read, or drop the per-wake clause. Medium.
- C-010. docs/developer-guide/sweep-engine.md lines 164 and 165 both say "on the host tick since 2026-12-15" (line 136 gives the dated install). Plan:282 names only lines 7 and 9, and the criteria at plan:287-289 do not search for the date. Task 13 searches for other copies (plan:265); Task 14 does not. Cosmetic fix, no decision. Medium (not Note, because the task exists to remove this error).

## E3. C-013: status table only

No extra findings. Each first-review item maps to one union finding: F1 to C-004, F5 to C-005, F6 to C-002, F10 to C-003, F13 to C-001. I list them in one table with "partly fixed" and the pointer, no grade of their own, and I do not count C-013 in the totals.

## E4. Regrades and verdict

- Dropped: none. Regraded: C-003 stays Medium (the one point where I differ from the opponent).
- Wording fixes, not grades: C-002 says "the record is lost on the accepted-resend path (pending.py:175, 349-358) and the row is held again with a new start time", not "lost silently"; C-001 names the empty-baseline case (changes.py:195-216) as the real one.
- Verdict: FAIL. With my grades the blocking findings are C-001, C-002, C-004, C-005. The verdict does not depend on C-003; with it, the opponent's list C-001 to C-005 gives the same FAIL.

Final grade list (C-001 to C-012):
- Blocking, 4: C-001 (Decision), C-002 (Decision), C-004 (Missing), C-005 (Decision). Opponent's count is 5 because he adds C-003.
- Medium, 6: C-003, C-006, C-007, C-008, C-009, C-010.
- Note, 2: C-011, C-012.
- C-013: status table, ungraded.
Not checked: whether orchestrator-mode.md repeats WORKER-CONTRACT.md:165 and :167; C-011 and the other two C-012 slips.
