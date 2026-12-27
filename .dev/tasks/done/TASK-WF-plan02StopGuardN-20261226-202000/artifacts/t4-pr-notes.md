# Notes for the request text: issue 1775, part 02 (the worker stop guard finds the program under either name)

## 1. Outcome for finding C-0867

Delivered. Finding C-0867 said that the worker stop guard starts the Orca program under one name only (`orca`), so on a machine where the program is installed as `orca-ide` the guard found no tool and allowed every stop.

Changed file: `src/superclaude/hooks/scripts/worker-stop-guard.sh` (60 lines changed in the diff: 46 added, 14 removed).

- Lines 3 to 8: the header says the program is asked as `orca` first and, when that is absent or shows no open task, as `orca-ide`.
- Line 10: the version line, now `# worker-stop-guard-version: 4` (was 3). The line `Default mode: log ...` moved to line 11 so that the version line stays inside the first ten lines.
- Lines 146 to 153: the order and its limit in a comment, the last four lines starting with `shortcut:`.
- Line 160 and line 187: the call takes the program name from the variable `WSG_ORCA_BIN`. The seven lines of time arithmetic (now 177 to 183) are unchanged.
- Lines 210 to 245: the page loop, unchanged in what it does, now a function of its own (`wsg_ask_program`).
- Lines 247 to 270: `wsg_resolve_identity` asks `orca` when it is on the path; when that did not end with an open task, or `orca` is absent, and `orca-ide` is on the path, it asks `orca-ide` under the same 4 second deadline. When neither shows an open task the row keeps the first program's reason and exit code.
- Line 336: the logged field `orca_on_path` is `yes` when either name is found.

Test files: `tests/hooks/test_worker_stop_guard.py` line 104 (the pinned version number, 3 to 4, the only changed line of that file) and `tests/hooks/test_worker_stop_guard_identity.py` (344 lines added, none changed or removed; 26 new tests).

## 2. Tests run

| When | File | Result | Evidence |
|---|---|---|---|
| Before the script change | `tests/hooks/test_worker_stop_guard_identity.py` | 11 failed, 36 passed | `./artifacts/t1-red.md` |
| After the script change | the identity file and `tests/hooks/test_worker_stop_guard.py` | 94 passed | `./artifacts/t2-green.md` |
| After the script change | `tests/hooks/test_worker_stop_guard_block.py` and `tests/hooks/test_worker_stop_guard_cap.py`, both unchanged | 27 passed | `./artifacts/t2-dependents.md` |
| After the last tests were added | `tests/hooks/test_worker_stop_guard_identity.py` | 59 passed | `./artifacts/t3-budget.md` |

The 11 failures before the change are the tests that need `orca-ide` to be asked or counted; they are listed by name in `./artifacts/t1-red-note.md`. `make sync-dev`, `make verify-sync`, `make lint` and `uv run ruff format --check src/ tests/` all ended with exit code 0 (`./artifacts/t3-checks.md`). The full test run is not part of this plan; it happens once before the commit, after asking the coordinator.

## 3. Every verdict that changed

Allowed before, refused now (enforce mode only; log mode still prints nothing and only logs `would_block`):

- Only `orca-ide` is on the path and it shows an open task for this terminal (`test_only_orca_ide_with_an_open_task_blocks`).
- Both names are on the path, `orca` does not show the open task (it fails, answers text that is not JSON, has no row, has a closed row, has no row on three slow pages, or ends at once with status 124) and `orca-ide` shows it (`test_orca_ide_open_task_blocks_when_orca_does_not_show_it`, five cases; `test_orca_ending_with_status_124_still_lets_orca_ide_block`).

Refused before, allowed now, for a single stop with the same count of earlier blocks for its dispatch: none. `orca` is still asked first, with the same call and the same time limits, and an open task it shows ends the lookup before `orca-ide` is started. Tests: `test_an_open_task_from_orca_blocks_whatever_orca_ide_does` (five cases: `orca-ide` sleeps, ignores the stop signal, fails, answers text that is not JSON, is absent), `test_a_hanging_orca_ide_never_hides_an_open_task_that_orca_shows`, and `test_the_orca_path_is_the_same_with_orca_ide_also_present` (three cases).

The three-stop sequence, a changed verdict in both directions. The limit of two blocks per dispatch (script section 4c, unchanged) is shared by both names. Take three stops of one dispatch where `orca` fails on the first two and shows the open task on the third, while `orca-ide` shows it every time:

| Stop | Before (only `orca` is asked) | Now |
|---|---|---|
| 1 | allowed | refused (through `orca-ide`) |
| 2 | allowed | refused (through `orca-ide`) |
| 3 | refused | allowed: the limit of two is used up (`would_block` false, reason `cap_reached`, 2 blocks) |

Why this is not a guard that refuses less, in my own words: the third stop is not let through by the new lookup. The lookup still finds the open task; the stop passes only because the existing limit of two refusals per dispatch has already been spent, on two stops that used to pass unnoticed. Over the three stops one was refused before and two are refused now, and for any number of stops the count of refusals is at least what it was. For one stop taken alone with the same slots already used, nothing moves from refused to allowed. Tests: `test_three_stops_share_the_limit_of_two_blocks_between_both_names` and its counterpart `test_three_stops_with_orca_alone_block_only_the_third`.

The coordinator approved the plan with this sequence on 2026-12-26 at 20:31 UTC as a coordinator decision ("It is not an owner Ruling."), in these words: "for one stop with the same slots taken, no stop moves from refused to allowed, because orca is asked first and unchanged; after any number of stops the count of refusals is at least today's; stop 3 passes only through the existing limit of two, which the change does not touch. So I do not read it as a guard that refuses less."

One more difference, not a verdict: after a closed row from `orca`, `orca-ide` is now asked once, where before no second program was ever started. The row and the calls of `orca` are the same (`test_the_orca_path_is_the_same_with_orca_ide_also_present[closed_row]` pins exactly one call).

## 4. The order that was built, and its limit

The order is `orca` first, `orca-ide` second. The part text (`.dev/issues/1775/sub-issues/02-stop-guard-name.md`) says `orca-ide` first. The order was turned round because asking `orca-ide` first would let a hanging `orca-ide` use up the time in which `orca` would have shown an open task, and a stop that is refused today would be allowed: that makes the guard refuse less, which only the owner's own words can accept. The coordinator set the order on 2026-12-26 (message of 19:33 UTC, point 1): "Order: orca-first. Today's call to orca stays first and unchanged; orca-ide is tried second, and only when orca did not show an open task, inside the same 4 second deadline. ide-first is not allowed: it makes the guard refuse less, and only the owner's own words can accept that."

The known limit: `orca` keeps its full time limit, so on a machine where `orca` is another program that hangs, `orca-ide` gets about 1 second, or no call at all when `orca` ignores the stop signal. A slow `orca-ide` then ends as unknown and the stop is allowed. Such a machine has no working guard today either. The script says so in the comment that starts with `shortcut:` (lines 150 to 153). Tests: `test_a_sleeping_orca_leaves_orca_ide_under_one_second`, `test_an_orca_that_ignores_term_leaves_no_time_to_ask_orca_ide`, `test_both_names_sleeping_end_inside_five_seconds_and_allow`.

Additions the coordinator ordered that are not in the plan text (messages of 2026-12-26, 19:33 UTC points 2a and 3, and 20:48 UTC points 3 and 4), named here for the final review:

- The hang test: `test_a_hanging_orca_ide_never_hides_an_open_task_that_orca_shows`. Order, in the coordinator's words: "the hang case of your file (orca-ide hangs, orca answers with an open task in 1 to 2.5 seconds) still blocks in enforce mode".
- The comment that starts with `shortcut:` in the script, and `test_script_states_the_limit_of_asking_orca_first`, which checks for that comment itself and not for a count. Order: "Put a \"shortcut:\" comment with that limit in the script." and "check for that comment itself, not for a count".
- The wording "about 1 second, or no call at all when the first program ignores the stop signal", with `test_an_orca_that_ignores_term_leaves_no_time_to_ask_orca_ide` to hold it.
- The order sentence in the request text (this section).

`make sync-dev` and `make verify-sync` were run in this checkout under the coordinator's earlier answer to my question C1, quoted from my notes of that answer: "C1. You may run make sync-dev and make verify-sync in this checkout." That answer reached me as a coordinator message in this session; it is not in a file of the repository.

## 5. Plugin copy, version line, and how a machine gets the new script

- The script has no plugin copy: no file matches `plugins/superclaude/hooks/scripts/*stop-guard*`, so nothing else was updated.
- The version line went from 3 to 4.
- A machine gets the new script only when its hooks are installed again. That is a person's step and not part of this change; no installed hook was touched, and the tests ran the script only against temporary home folders with made-up input.

## 6. The line the request body must carry

`Refs IronbellyOrg/IronClaude#1775 (part 02)`

No closing word (Fixes, Closes, Resolves) is used with the issue number: it would close the whole issue. The coordinator's message of 20:31 UTC adds that, once the part 01 remainder is built on the same branch as its own small step, the request says "Refs IronbellyOrg/IronClaude#1775 (parts 01 and 02)".

## 7. Follow-up candidates seen while building (no issue is created)

- `docs/user-guide/freshness-hooks.md` line 97 still says script version 3 for the stop guard and names only `orca`; it is outside the three files this plan may change (review of Task 2).
- When both names point at the same program, a lookup that ends without an open task asks that program twice; the second try could be skipped when both names resolve to one file.
- The evidence commands in the plan text name the first, archived package folder as owner; the runs used the current package name.
- The plan places the small on-path test in Task 3; it was written in Task 1 so that it was seen to fail first (final review F1).
- The carried list from the earlier parts (handoff 27) is unchanged and stays with the coordinator.
