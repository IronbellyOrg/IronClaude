### Variant 3 rebuttal (opus class)

Concedes: C-007 is a Note (the scanner at tests/skills/test_turn_end_marker.py checks whatever files exist; only the wording "with the new skill and command present", Plan:337, is premature); C-009 is a Note (unbuilt verbs are not registered and exit 2, Plan:25, Plan:101, so the refusal clause is empty); C-013 Medium (Plan:287 wrong pointer; Design:886 correct); C-014 / X-002 Note (made-up match data for a configured pattern, Plan:119, Plan:123; suggests building the string from the fixture config's pattern); its Round 1 over-grading (7 of 15 rows Blocking); misses of C-010, C-012, C-013.

Settles:
- X-001 / C-004: source.md:1 lists "the approver's move ruling stays" (a design decision) and separately lists "move ruling" under "Do NOT build ... I-3" (a build order); Design:927 puts "the `move` ruling and its addendum" in I-3; Design:662 defines the effect as an iteration row plus an addendum; Plan:276 splits the two with no basis in the design. What stays in I-1: the `move` kind as a recorded ruling (Plan:26, Plan:85) and the `moved` selection reason (Plan:223). What goes: the move-row clause in Plan:276 and the move clause in Plan:279. Verdict Blocking (Decision) for those two clauses only; a person's ruling can keep the row in I-1.
- C-006: Design:547 requires the key/count/name refusal; Plan:332's list does not contain it; `check_no_literals` (Plan:23) covers people, logins, organizations, repositories, Project numbers, iteration titles and branch names, not issue keys or counts; a search of tests/skills finds no reusable function; Task 16 runs before Task 28 exists. Blocking (Missing); the wrong task number alone would be a Note.
- C-010: Plan:276 says "Implement design sections 7.1 and 11.1" but gives a closed list of no-`approved` causes without the planned-`backlog` case (Design:325); Plan:280 tests only the Status-from-empty-or-Backlog rule while Design:884 requires one case per rule and per closed reason. Blocking (Decision); rejects V2's move to Medium.
- C-017: Design:925 puts "wave 13 ... with the status verb" in I-1; Design:927 puts "--status reports" in I-3; but Design:459 binds the verb to `--status` and Design:110 says `--status <run-id>` writes one report from live reads, so the design contradicts itself; no named decision rests on it. Medium (record the choice, or drop the per-call file and the "new status file per call" case at Plan:312).

Forced L1: S-001 review-record defect; S-002 neither; S-003 review-record defect; C-015 review-record defect (withdrawn; "Read all" is a reading instruction).

Final grades: C-003 Blocking (Decision); C-004 Blocking (Decision) for two clauses; C-005 Blocking (Missing) (Plan:25 has `ends_8()`, `ends_11()` and `ends_12()` read the line; Plan:308 and 311 write only the different line `wave <n> is not built`); C-006 Blocking (Missing); C-007 Note; C-009 Note; C-010 Blocking (Decision); C-011 Medium; C-012 Blocking (Decision); C-013 Medium; C-014 Note; C-017 Medium.

Defects to repair before /sc:implement (advocate 3's list):
- Tasks 16, 17, 23 (C-001): state the order `live` and `plan-writes` before `prepare qa --target plan`; Task 16 depends on Task 23 or uses a fixture apply plan; a later `plan-writes` run marks the review stale.
- Task 16 (C-002): drop "creates the ledger at round 1"; the first `superclaude review merge` (Task 17) creates it with the cap of 3.
- Task 28 (C-003): remove the `--base <resolved pr_role branch>` publish-step case.
- Task 23 (C-004): delete the move-ruling `iteration` row (Plan:276) and its test clause (Plan:279); keep Plan:26 and Plan:85; a recorded `move` ruling is ignored or reported as not built.
- Task 26 or Task 7 (C-005): write `wave <n> not built in this version` into record.md for waves 8, 11 and 12 and test it.
- Tasks 28 and 16 (C-006): add the key/count/name paired negative to Task 28's protocol test; change "Task 29" to "Task 28" at Plan:205.
- Task 23 (C-010): add "planned Status is backlog" to the no-`approved`-row list with its own case.
- Task 23 (C-012): replace the `Approved` re-read-row clause at Plan:279 with "an already-approved issue gets none of the four watcher pieces" (Design:883).

Not re-read: Plan:64 and the engine files (merge_cmd.py, ledger_cmd.py); C-001, C-002, C-005 rest on Round 1 citations that all three advocates confirmed.

