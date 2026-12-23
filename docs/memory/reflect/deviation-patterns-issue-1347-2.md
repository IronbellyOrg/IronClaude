# Reflect deviation patterns — issue-1347-2

## pre-designSpec-20261221200802 (UC-1, Sweep Engine stage 2 plan, 2026-12-21)
- Recurring pattern: a plan task that changes a rule for a class of rows ("first seen in any other class joins silently") is written against the rows the task has in mind, while later tasks in the same plan feed new row kinds (`pr:`, `inbox:`) through the same branch. Grep the code for the one shared branch (`changes.py` `prev is None`) before accepting a class rule, and name which row kinds it covers.
- Recurring pattern: a plan says an existing test must "pass unchanged" while the same plan changes the behaviour that test asserts. Check every "pass unchanged" line against the fixtures it names (here `NEW_ROW` with class "working") and say which fixtures move.
- Recurring pattern: "already-allowed" read commands are allowed for a different module. The sweep, coord_watch and asks each have their own pinned argv list; a plan that reuses another module's read must name the helper that already does it for the sweep (`_origin_repo`).
- Recurring pattern: a design that needs paging from a CLI that has no page flag, combined with a one-template allowlist. Run `--help` for the real flags before writing a paging rule or its tests.
- Grading note: a held-record placement concern was first graded Blocking because the card read `_accept` alone; reading `detect`, which starts the snapshot as a copy of the baseline, narrowed it to "lost only when written in the same tick as an accepted wake or while a send slot retries", so Medium.
- Process note: the fault-finder (Round 2.5) found the one new blocking finding (the class rule silencing `pr:` and `inbox:` rows), which neither card raised; the evidence validator dropped 6 cites, mostly text that described a fixed state as if it were today's plan.

## pre-designSpec-20261221210928 (UC-1, regenerated plan for the same issue, second review, 2026-12-21)
- Recurring pattern: a fix that adds new row kinds in a later task is tested in an earlier task (here `pr_new` emitted and tested in Task 5, added to `KIND_ORDER` in Task 11); `KIND_ORDER.index` raises for an unknown kind. Check the task that defines a kind against every task that emits or tests it.
- Recurring pattern: "search these three files for fixtures" misses the other test files that build the same default row (`test_pending.py`, `test_send.py`, `test_module.py`, `tests/engine/test_cli.py`). Search the whole test folders, not a named list.
- Recurring pattern: a rule added to protect state ("leaves both files as they are") contradicts the counter that the same plan says must rise on that tick. Read the state code the sentence governs before pinning a test on it.
- Recurring pattern: a migration rule keyed on "sources present in the stored rows" cannot be computed when rows carry no source field and fails for an empty old baseline.
- Process note: the first rewrite fixed all five blockers of the first review but the executor-visible fixes created five new ones in Tasks 4, 5 and 7; the Round 2.5 probe raised the one HIGH item (carry-over through `_accept` could resurrect rows removed by a delivered `row_gone`), resolved inside finding F2.

## pre-cutoverEvidence-20261223034839 (UC-1, cron cutover text plan, 2026-12-23)
- Recurring pattern: a plan that corrects text made stale by a host change lists the files its author already knew. Search the installed rule files (`src/superclaude/{core,commands}`) for the old claim's wording ("not yet scheduled", "nothing starts") before fixing the file list.
- Recurring pattern: a task states a live reading the author took that its own reading step does not tell the executor to repeat.

## pre-inboxListing-20261223150438 (UC-1, inbox listing command plan, 2026-12-23)
- Recurring pattern: an acceptance line says "the new and changed tests fail against the old source". Refusal and guard tests pass on both sources by construction. Ask only the tests of new behaviour to fail first.
