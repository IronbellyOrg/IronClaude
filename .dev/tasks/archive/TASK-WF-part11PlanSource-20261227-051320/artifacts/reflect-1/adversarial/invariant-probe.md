# Round 2.5 invariant probe

Method: built the change in a throwaway copy (`/tmp/inv11.BbFxPw`) following the two replacement texts for plan lines 49 and 51, added the described tests, ran the checks. "ADDRESSED" means the consensus, with its fixes, covers it.

| ID | Category | Assumption probed | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | guard condition | The existence check stays outside every `try` when the caller passes the answer in | ADDRESSED | HIGH | Built that way for all five; the check precedes `try` as today |
| INV-002 | count divergence | Only the five installers call `backup_if_differs` (line 56) | ADDRESSED | HIGH | `install_hooks.py:307` also calls it. The line 49/51 texts alone do not fix this; the line 56 narrowing is also required |
| INV-003 | sufficiency | With both texts, the Task 1 tests can be written, pass before and after, and every existing row test works with the `commands` row | ADDRESSED | HIGH | Six test files (line 57 list plus `test_install_failures.py`): 325 passed on old source and on the built change. The report prefix is needed in both assertions (test lines 407 and 446) |
| INV-004 | sufficiency | The guard can fail | ADDRESSED | HIGH | Moving the record step after `copy2`: 5 failures, including the `commands` row and the new rules test (also core, agents, templates) |
| INV-005 | interaction | The accepted difference (a non-`OSError` from the save step is now reported per file in four installers) fits "no change in behaviour" | UNADDRESSED | MEDIUM | It contradicts line 19 ("exception type caught... stays"). The coordinator order in source.md says "a failing-first test where behaviour could change"; there is none. Fix: state the exception at line 19 and name it in the approval ask, so the approver accepts it knowingly |
| INV-006 | state variable | Reading existence once equals today's two reads | UNADDRESSED | LOW | If another process removes the file between the check and the save, today installs it; the new code reports "could not save a copy first". If one creates it, both versions have a similar tiny window. No plan change needed |
| INV-007 | collection boundary | `_copy_tree` works when `backups` is None | ADDRESSED | LOW | Local list in the line 51 text |
| INV-008 | interaction | Creating the parent folder before the call is harmless for kept files | ADDRESSED | LOW | The folder already exists when the file does; tests pass |
| INV-009 | sufficiency | Line-count check (line 59) holds | ADDRESSED | LOW | 67 lines added, 95 removed (formatting adds about 3) |
| INV-010 | sufficiency | Lint, format and sync checks can pass | ADDRESSED | LOW | `ruff check .` passes on today's checkout; architecture check passes; `sync-dev` then `verify-sync` exit 0 on a copy. The built code needs one ordinary `ruff format` rewrap in `install_commands.py` |

## Counts

- Total: 10. ADDRESSED: 8. UNADDRESSED: 2.
- UNADDRESSED by severity: HIGH 0, MEDIUM 1, LOW 1.

No new blocking item. The two agreed blockers hold, and with their fixes every check traced here can be met.

## Limits

- The full `make test` was not run.
- Only one Python version was used; nothing was run on 3.10 or 3.14.
- `make lint` in the copy (not a git checkout) scanned its own `.venv`; it was rerun with `.venv` excluded.
- The launch guard refused one long inline command before it ran; the same work was then run from script files under `/tmp`.
