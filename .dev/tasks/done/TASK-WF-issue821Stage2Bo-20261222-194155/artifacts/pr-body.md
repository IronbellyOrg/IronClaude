Refs IronbellyOrg/IronClaude#821

## In plain words

Background: the watcher keeps one record per issue in `dispatch.json`, and finished records never left. Pull request 1611 already removes launch-free `failed` records above 1 MiB. This change handles the rest of the finished ones: it shrinks them into small rows instead of deleting them, so the launch guard still sees them.

What each answer does: the owner has decided the four defaults below (his words are quoted in that section). One change follows from his answer: a claimed record counts as finished after 10 days, not 30. The other three stay as built.

Risks: the file can still pass 1 MiB, because rows are never dropped. A claimed record that was turned into a row and back has lost its launch folder and prompt (see Limits).

## What the change does

- Above 1 MiB (1,048,576 bytes), at the end of a cycle and after the earlier trim, the watcher turns two kinds of finished record into rows: a tombstone (an issue that failed three times and was never launched), and a claimed record that has not changed for 10 days. In both cases the issue must be absent from a complete discovery read. Nothing else is touched: `launched`, `unknown`, `pending` and `failed` records stay as they are. A claimed record is compacted whatever launch evidence it carries, and loses that evidence (see Limits).
- A row keeps four facts: its kind, the time it was last changed, the floor that the re-arm check uses, and the approval event id. A launch time still inside the 24 hour window moves to the day cap log, so the day cap count does not change. A row is less than a third of the size of its full record (a test asserts it).
- A row is never dropped. When a cycle examines the issue again, the row becomes its record again before any check runs, so every refusal and every re-arm works as before. In a dry run the record stays in memory and the store is not written.
- `status` and the coordinator listing read a row as the record it stands for and save nothing. `reset` removes a tombstone row and refuses a claimed row, as it does for a claimed record.
- The store schema moves from 3 to 4 with one new map, `completed`. An older file migrates on load. An issue is in `entries` or in `completed`, never both.
- The size warning in `audit.jsonl` gains a third count, `compacted_entries`, next to `store_bytes` and `trimmed_entries`.
- The two design documents (`docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`) describe schema 4, the two new transitions and the new count.

## Four defaults, decided by the owner

The owner answered on 2026-12-23 (chat, relayed by the coordinator), verbatim: "1) Keep 3 out of 4 with the claimed issues shrunk after 10 days wthut changes, not 30." Read as: defaults 1, 2 and 4 stay as built, and a claimed record is finished after 10 days without a change instead of 30.

1. The completion record lives inside `dispatch.json` as schema 4, not in a separate file. Kept.
2. A tombstone is finished at once: no waiting period. Kept.
3. A claimed record is finished after 10 days without a change and absence from discovery. Changed by the owner from 30 days.
4. Rows are never dropped, so the file can still pass 1 MiB with rows alone. The size warning keeps saying so. Kept.

## Limits

- A claimed row that is turned back carries no launch folder, prompt, operation id, launch times or approver fields. It keeps its approval event id, its claim time and its re-arm floor. The coordinator listing shows it as a `report` row with the word `level-unknown`, unless a kept prompt line exists; then the listing follows that line (`governed`, `unadopted`, `adopted`, or a `report` row). It is never missing from the list.
- A schema 4 file is refused by a schema 3 binary. Going back needs a copy of the file saved before the upgrade.
- The audit line carries counts, not issue numbers.
- No in-flight cap exists in the code today. A future cap must say whether a compact row counts toward it.
- A tombstone or claimed record whose issue is still discovered is not compacted.

## Not delivered here

The issue body also holds two sibling items that this change does not deliver: the check that refuses a state folder that is not on a local disk, and the owner runbook update after the live test. They stay with their own work, which is why this body uses `Refs`.

## Follow-ups named, not filed

- Per-issue audit lines, if the owner wants them.
- A different finished-evidence rule, if the owner chooses one.

## Checks run

- `make lint`: all checks passed. `make verify-sync`: all components in sync.
- `make test`, one full run: 46799 passed, 93 skipped, 8 expected failures, 2 failed. One failure was a stale `.claude/` mirror in the checkout; after `make sync-dev` that test file passes (8 passed). The other, `test_the_watcher_record_module_is_not_edited`, compares `record.py` with the last commit and so fails until the change is committed; with the change committed it passes (53 passed in `tests/issue_pipeline/test_approval_record.py`).
- `tests/issue_watch` plus `tests/issue_pipeline`: 6653 passed.
- After the owner's change to 10 days: `make lint` passes, `make verify-sync` is in sync, `tests/issue_watch` plus `tests/issue_pipeline` give 6653 passed (one test deselected), and `test_the_watcher_record_module_is_not_edited` passes with the change committed (53 passed in its file, run in a scratch copy that holds the change in a commit). The full `make test` was not run again for this one-constant change.
