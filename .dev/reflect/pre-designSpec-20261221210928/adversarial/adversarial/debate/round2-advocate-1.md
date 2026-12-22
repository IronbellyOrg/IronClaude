# Round 2 rebuttal, advocate for Variant 1

Cites: plan:N is a line of .dev/tasks/to-do/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md; source:N is source.md beside it. I opened every line cited below in this round.

## D1. C-003 (Task 7): final position Blocking (Decision)

Rule applied: Blocking (Decision) only when correcting the text changes a named decision, required behaviour or acceptance check the plan rests on.

- Steelman of the opponent: source:223 and source:303 forbid only deleting or resetting `watch.json` and `fault.json` to turn health green. So the intent is readable from the source, and plan:161 over-states it. One sentence ("never deleted, never reset") would repair the prose. I concede that.
- Why that is not enough: plan:164 pins `test_failed_tick_never_resets_state_files` on "a failed tick with both files present", and plan:161 defines the property as "leaves both files as they are". I opened the code. A failed tick with `watch.json` present goes to `_health_only` (changes.py:241), which returns `consecutive_unreadable=count` with count = old + 1 (changes.py:150-170). That field is a stored field of `watch.json` (state.py:43, 55, 66). The tick then reaches `deliver(..., save=save, ...)` (pending.py:475-485). I did not open `deliver`'s body, so "the file is rewritten" is read from the call and the state fields, not run. On that reading the test as plan:161 words it fails against today's code. For a `not_seeded` tick, plan:159 writes `fault.json` while plan:161 says the same tick leaves it alone.
- So the fix changes what the pinned test asserts: from "files unchanged" to "files not deleted and not zeroed". That is a change to an acceptance check the plan rests on. An executor who follows plan:161 literally would have to alter `_health_only`, which breaks the health counter. That is required behaviour, so Blocking (Decision) holds. The one-sentence size of the edit does not set the grade; what it changes does.

## D2. C-009 (plan:264 against WORKER-CONTRACT.md:165, :167): Medium

- Line 165 says: "Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude engine status`." Line 167 says the coordinator reads engine status "on every start, wake and wait timeout". Plan:264 adds that it reads `engine status` "once" at each session start or resume, and "This is one read at session start, not a recurring prompt".
- They overlap on the start read and clash on wake and wait timeout: after the edit the contract says both "every wake" and "one read at session start". Source:134 and Q-D5 (source:243) show the new sentence answers "is the start read the retired recurring prompt?" (no). It is not meant to remove the per-wake read. So this is a real wording conflict, not a change of behaviour.
- Plan:262 already edits the change-watcher paragraph that holds line 167, and plan:264 says nothing about 165. The fix is to say the start read is in addition to the wake read, or to drop the per-wake clause. No named decision changes (Q-D5 is answered) and no acceptance check changes (plan:272 only checks wording against Tasks 5 to 7). Grade Medium. I withdraw my Round 1 "unconfirmed" label.

## D3. C-010 (sweep-engine.md:164-165 against Task 14): Medium

- Steelman of Note: the date lines are cosmetic, and Task 14 already adds an assertion that guide and runbook "agree on the dates they state" (plan:282).
- Why Medium: plan:282 names only lines 7 and 9 as the "since 2026-12-15" lines. Lines 164 and 165 of docs/developer-guide/sweep-engine.md say "on the host tick since 2026-12-15" too, and the acceptance list (plan:287-289) has no search for the date. Task 13 does name such a search (plan:265, "search the repository for any other copy ... update each"); Task 14 does not. An executor who follows the plan leaves two false lines in the file the task corrects. No decision changes, so it is not blocking. I move from "close to Note" to Medium.

## D4. C-013: list through C-001 to C-005 only

- The merged verdict should not carry the partly-fixed first-review items as separate findings. Each is already a finding: F1 is C-004, F5 is C-005, F6 is C-002, F10 is C-003, F13 is C-001 (diff-analysis.md, C-013 row). Listing them again counts one defect twice.
- Put them in one status table (first-review id, "partly fixed", pointer to C-00x). C-013 carries no new fact and no grade of its own; I keep it as a Note-level bookkeeping row.

## Changes to my Round 1 grades

- C-003: grade kept, reason replaced (the pinned test as worded cannot pass; `_health_only` changes `watch.json`).
- C-009: Medium kept, "unconfirmed" withdrawn. C-010: Note-leaning moved to Medium. C-013: Note kept, as a table.
- All others unchanged: C-001, C-002, C-005 Blocking (Decision); C-004 Blocking (Missing); C-006 to C-008 Medium; C-011, C-012 Note; X-003 Medium.

Not checked: whether orchestrator-mode.md repeats WORKER-CONTRACT.md:165 and :167; the body of `deliver`.
