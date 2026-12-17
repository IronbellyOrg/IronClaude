# Emerging consensus after Round 2 (input to the Round 2.5 invariant probe)

Plan under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-052035/TASK-WF-issueSummary-20261201-052035.md (6 tasks), source.md in the same folder.

Agreed grades (both advocates, after Round 2):
- C-001 No owner gate before Task 2 (Task 2 depends only on Task 1 existing; Task 1 records the wording choice as UNRESOLVED): Blocking (Decision).
- C-002 / X-002 Task 6 command `uv run superclaude sweep run` passes no `--run`: Blocking (Decision). The `--root` part is a Note (disclose or pin it).
- C-003 Constraints line 21 and Task 4's sentence say a settled worker with no parsed contract is "never reported as finished"; false for guard-refused workers (outcome failed, no contract, classified finished at classify.py:273-279): Medium.
- C-005 Task 3's "existing JSON test" is not named and does not pin a row that carries the note: Note.
- C-006 Task 4 and the whole tests/sweep suite are never run in acceptance: Medium.
- C-007 two Task 6 counts have no measurement method: Medium. C-008 Task 6 no-write check has no command: Medium.
- C-009 docs/designs/orchestrator-mode.md:304 and :343 still say min(D, 50) while the Goal promises "without obsolete numbers": Medium.
- C-011 the Goal says the group holds "every worker it could not read a contract for": Medium.
- C-010, C-012, C-013, X-003, X-004: Note.
Split: C-004 (acceptance bullet 2 of Task 6 is unconditional while the plan allows a `blocked:` outcome): Variant 1 says Medium, Variant 2 says Blocking (lower end).
Proposed plan changes: add an owner-confirmation gate before Task 2 with a "wording not retained" branch; pass `--run <id>` in the Task 6 command; make acceptance bullet 2 conditional on a live sweep; narrow Constraints line 21 and Task 4's sentence to rows in the new group.
Group logic (Tasks 2 and 3): the new group holds only rows that carry NOTE_NO_CONTRACT, which is set at one place (classify.py:342, `_rule_fallback`), so it never contains a guard-refused row.
