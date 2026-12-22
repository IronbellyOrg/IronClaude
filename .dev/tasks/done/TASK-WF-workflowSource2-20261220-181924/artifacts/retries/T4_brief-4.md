pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 4: Add `scripts/live-session.sh`, its tests and its two script-list entries
Acceptance criteria:
- T4.AC1: `uv run pytest tests/skills/test_release_testing_live_session.py tests/skills/test_release_testing_e2e_install.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_promote.py -q` passes (evidence `./artifacts/t4-tests.log`); every verb ends with one `LIVE` line, and a failed or refused verb exits non-zero.
- T4.AC2: `grep -n 'claude -p\|--print\|surface chat' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing; the only `orca terminal create` call is behind `--shell`; `grep -nw 'integration\|master\|main' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing.
- T4.AC3: The script holds no default workspace, environment or repository name (the caller passes them) and reads no secret.
- T4.AC4: The script is about 200 lines; its line count is written in `./artifacts/t4-size.md`.
- T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1
Steps:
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
differs-by: No earlier attempt required proof before `close` drops the handle. Attempts 2 and 3 treated a missing answer as "not running" (attempt-3.diff:243-246, approach-3.md:4). Attempt 4 drops the handle only on proof the terminal is gone, and on an unconfirmed close it decides to keep the handle. That is the plan owner's call the reviewer left open (review-3.md:11). I chose keep for two reasons. The design removes the handle only after a close (.dev/issues/1479/design.md:52). And a kept handle makes `ready` refuse, which protects a session that may still be running (.dev/issues/1479/design.md:54).
