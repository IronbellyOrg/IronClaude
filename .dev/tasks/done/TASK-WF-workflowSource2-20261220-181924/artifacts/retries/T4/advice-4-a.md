model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Attempt 3 took "Orca gave no answer" to mean "the terminal is gone". When `orca terminal close` fails, the script refuses only if the follow-up read prints exactly `status: running` (attempt-3.diff:243-246). So when the read also gets no answer, the script drops the handle, prints `LIVE closed` and exits 0 (review-3.md:11). The wait in the same script makes the opposite choice: no answer is never read as exited (attempt-3.diff:206). The implementer says this close logic was copied unchanged from attempt 2 (approach-3.md:4). The design removes the handle only after a close (.dev/issues/1479/design.md:52). It also makes `ready` refuse while a handle is held, because moving the workspace ends every open session (.dev/issues/1479/design.md:54). No test ever ran `close`: the fake `orca` has no way to fail (attempt-3.diff:323-338), and the tests never call `close` (attempt-3.diff:427-561). | `close` drops the handle and prints `LIVE closed` only when one of these proves the terminal is gone: the close succeeded, Orca answered the close with a "terminal is gone" error code, or a read answered with a `status:` line other than `running`. In every other case it prints `LIVE refuse orca_failed: ...`, says the close is not confirmed, exits 1 and **keeps** the handle. Add one test for both outcomes. |
| T4.AC2 | Not missed: met (review-3.md:7). The only `orca terminal create` is in the `--shell` branch (attempt-3.diff:213-215). Sessions start with `--agent claude` and `--surface terminal` (attempt-3.diff:217-218). | No change. |
| T4.AC3 | Not missed: met (review-3.md:8). Workspace and environment come only from flags (attempt-3.diff:83). The header says no name is held and no secret is read (attempt-3.diff:23-24). | No change. |
| T4.AC4 | Not missed: 233 lines (attempt-3.diff:19) were accepted (review-3.md:9). | The new `close` adds about 2 lines (about 235 in total). Write the real `wc -l` count to `./artifacts/t4-size.md`. |
| T4.AC5 | Not missed: met (review-3.md:10). Nothing before the flag loop reads a runtime id (attempt-3.diff:20-57). | No change. |

differs-by: No earlier attempt required proof before `close` drops the handle. Attempts 2 and 3 treated a missing answer as "not running" (attempt-3.diff:243-246, approach-3.md:4). Attempt 4 drops the handle only on proof the terminal is gone, and on an unconfirmed close it decides to keep the handle. That is the plan owner's call the reviewer left open (review-3.md:11). I chose keep for two reasons. The design removes the handle only after a close (.dev/issues/1479/design.md:52). And a kept handle makes `ready` refuse, which protects a session that may still be running (.dev/issues/1479/design.md:54).

steps:
1. Start from the task's start snapshot and reapply all of attempt 3 (attempt-3.diff:1-561): the script, the new test file, the install-list entry and the G01 presence-loop line. Every earlier blocking finding is resolved there (review-3.md:2-5), and T4.AC2 to T4.AC5 are met (review-3.md:7-10).
2. In `live-session.sh`, replace only `cmd_close` (attempt-3.diff:240-250) with this:
   ```bash
   cmd_close() { # the handle leaves the run file only when the close is confirmed
       local h=${F[terminal]} out st=""
       has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
       if ! out=$(orca terminal close --terminal "$h" --environment "$E" --json 2>&1) &&
           ! [[ "$(field .error.code "$out")" =~ ^terminal_(not_found|exited|gone)$ ]]; then
           st=$(orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | sed -n 's/^status: //p' | head -n 1)
           [ -n "$st" ] && [ "$st" != running ] ||
               refuse_live orca_failed "the close of $h is not confirmed (status ${st:-unknown}: $(clip "$out")); it stays in $RUN_FILE, so ready refuses until a close is confirmed"
       fi
       grep -vxF -- "$h" "$RUN_FILE" >"$RUN_FILE.tmp.$$"
       mv "$RUN_FILE.tmp.$$" "$RUN_FILE"
       printf 'LIVE closed terminal=%s\n' "$h"
   }
   ```
   - The `status:` line is read the same way the wait reads it (attempt-3.diff:199, 204), so a read with no answer leaves `st` empty and the script refuses. Plan Task 12 needs `close` to work on a terminal that already exited. That works whenever the close succeeds, Orca answers with a "gone" code, or the read reports a status other than `running`.
   - Where the three code names come from: I saw `terminal_not_found`, `terminal_exited` and `terminal_gone` in a copy of Orca's own source outside this repo, where they mean the terminal is gone. They are not checked against the CLI's `.error.code` output, and design section 8 already leaves the "exited" field open (.dev/issues/1479/design.md:128). Task 12 confirms them on the real workspace.
   - The header's list of refusal reasons already includes `orca_failed` (attempt-3.diff:30), so the header does not change.
   - Do not add a lock for F3.2 (the rare race on the run file between `open` and `close`): it would add lines in both `open` and `close`.
3. In the test file, add three switches to the fake `orca` (attempt-3.diff:323-338):
   - As its first line after the call log: when `FAKE_DOWN` is set, print `{"ok":false,"error":{"code":"runtime_unavailable","message":"Could not connect"}}` and exit 1.
   - A `"terminal close")` case: when `FAKE_CLOSE_FAIL` is set, print it and exit 1.
   - In `"terminal read")`: print `status: ${FAKE_STATUS:-running}` instead of the fixed `running`.
4. Add one test, `test_close_drops_the_handle_only_when_the_terminal_is_proved_gone`:
   - Write `term_a` to the run file and run `close --environment rt-env --terminal term_a` with `FAKE_DOWN=1`. Expect exit 1, a last line starting `LIVE refuse orca_failed: `, and the run file still holding `term_a`.
   - Run it again with `FAKE_CLOSE_FAIL='{"ok":false}'` and `FAKE_STATUS=exited`. Expect exit 0, `LIVE closed terminal=term_a`, and `term_a` gone from the run file.
5. Check that the test fails without the fix and passes with it. Put attempt 3's `cmd_close` back for one local run: the first half must fail (exit 0 and the handle dropped). Restore the fix and the test passes. Never stage the failing state.
6. Run `make sync-dev`, `bash -n` on the script and `uv run ruff check` on the two test files. Then run the T4.AC1 pytest command and save its output to `./artifacts/t4-tests.log`. Run the two T4.AC2 grep commands and confirm each prints nothing. Write `wc -l` of the script to `./artifacts/t4-size.md`.
7. Stage `.dev/tasks` and the `src/`, `tests/` and `docs/` changes. Never stage `.claude/` copies. Do not commit unless asked.

I did not run anything; this was read-only. I also did not check what the real Orca command line prints when `orca terminal close` targets a terminal that has exited or no longer exists. The risk the plan owner needs to know: if the port forward (the local tunnel to the workspace's Orca server) breaks while a session is open, `close` now refuses and keeps the handle. `ready` then refuses too, and `ready` is the only verb that restarts the forward. Recovery is manual: restart the forward, or delete the handle line from the run file once you have confirmed on the workspace that the session ended. The refusal text names the run file so you can do that.
