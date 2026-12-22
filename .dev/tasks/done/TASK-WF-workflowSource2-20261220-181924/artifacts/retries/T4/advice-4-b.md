model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | `close` reports success when Orca does not answer at all (review-3.md:6, review-3.md:11). The test is `orca terminal close ... \|\| read \| grep -qx 'status: running'` (attempt-3.diff:243-244). When the read gets no answer, grep fails, so the refusal is skipped and the code drops the handle and prints `LIVE closed` (attempt-3.diff:247-249). Attempt 3 copied this from attempt 2 unchanged (approach-3.md:4). The wait in the same file makes the opposite choice: no answer is never read as exited (attempt-3.diff:206). The fake orca always answers the read with `status: running` (attempt-3.diff:335) and the tests never call `close`, so the run passed anyway (extras-3.log:7). | In `cmd_close`, treat the terminal as gone only when one of two things is true. Either `orca terminal close` succeeds, or the screen read answers with a `status:` line that is not `running`. That is the same evidence the wait uses for `exited` (attempt-3.diff:199, attempt-3.diff:204). In every other case, call `refuse_live orca_failed` (exit 1, attempt-3.diff:87) with text saying the close is not confirmed. Keep the handle in the run file. Add one test with two cases. |
| T4.AC2 | Not missed: met (review-3.md:7). The only `orca terminal create` is behind `--shell` (attempt-3.diff:213-215). | No change. The new refuse text must not contain the words `integration`, `master` or `main`. |
| T4.AC3 | Not missed: met (review-3.md:8). Names come only from flags (attempt-3.diff:83). | No change. |
| T4.AC4 | Not missed: 233 lines (attempt-3.diff:19) were accepted (review-3.md:9). | The new `cmd_close` replaces 4 lines (attempt-3.diff:243-246) with about 6, so the script ends near 235 lines. Write the real `wc -l` count to `./artifacts/t4-size.md`. |
| T4.AC5 | Not missed: met (review-3.md:10). Nothing before the flag loop reads a runtime id (attempt-3.diff:20-57). | No change. |

differs-by: No earlier attempt asked for proof that the terminal is gone. All three read "close failed and the read gave no answer" as "not running" (attempt-3.diff:243-247, approach-3.md:4). Attempt 4 drops the handle only on a successful close or on a read that answers with a status other than `running`, the same rule the wait uses for `exited` (attempt-3.diff:199, attempt-3.diff:204). Otherwise it refuses with `orca_failed`, exits 1 and keeps the handle.

steps:
1. Start from the task's start snapshot and reapply all of attempt 3 (attempt-3.diff:1-561). Every earlier blocking finding is fixed in it (review-3.md:2-5), and F3.1 is the only blocking finding left (review-3.md:11).
2. In `live-session.sh`, replace only the `if` block of `cmd_close` (attempt-3.diff:243-246) with this:
   ```bash
   if ! orca terminal close --terminal "$h" --environment "$E" --json >/dev/null 2>&1; then
       # gone only on a read that answers "status: <not running>", as the wait reads exited; no answer is never gone
       st=$(orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | sed -n 's/^status: //p' | head -n 1)
       [ -n "$st" ] && [ "$st" != running ] ||
           refuse_live orca_failed "close of $h is not confirmed (status: ${st:-no answer}); $h stays in $RUN_FILE, run close again when Orca answers"
   fi
   ```
   Add `st=""` to the `local` line (attempt-3.diff:241). Do not add a branch for an Orca "terminal does not exist" error code. No such code appears in the repo or the proof files (I searched for `not_found`, `terminal_not_found` and similar and found nothing for terminals), and design.md leaves even the exited field open (.dev/issues/1479/design.md:128). Guessing a code would accept a guess as proof.
3. Keep the handle on refusal; it is the plan owner's call to confirm. Dropping it would let `ready` move the workspace while a session may still run, which is exactly what `sessions_open` exists to stop (.dev/issues/1479/design.md:54). The cost: if the port forward is down, `close` refuses and `ready` refuses until a person restarts the forward or removes the line from the run file. The refuse text names the run file so the person knows where to look. Report this to the plan owner as the open decision.
4. F3.2 (the run-file race, zero new lines): add a trailing comment on the existing `grep -vxF` line (attempt-3.diff:247): `# shortcut: no lock, a handle open appends during this rewrite is lost; add flock if groups share one environment`. Adding no lock code keeps the line count down.
5. Test fake (attempt-3.diff:323-338): at the start of the fake orca, after it logs the call, add one line: `case " ${FAKE_FAIL:-} " in *" $2 "*) echo 'error: runtime_unavailable Could not connect' >&2; exit 1 ;; esac`. In the `terminal read` answer (attempt-3.diff:335), change `status: running` to `status: ${FAKE_STATUS:-running}`.
6. Add one test, `test_close_refuses_when_orca_does_not_answer_and_closes_an_exited_terminal`. Write `term_agent1` to the run file. First run `close --environment rt-env --terminal term_agent1` with `FAKE_FAIL="close read"`: assert exit 1, the last line starts with `LIVE refuse orca_failed: `, and the run file still holds `term_agent1\n`. Then run with `FAKE_FAIL=close FAKE_STATUS=exited`: assert exit 0, the last line is `LIVE closed terminal=term_agent1`, and the run file no longer holds it. The second case is the plan's Task 12 path: G01 Step 8 ends `LIVE exited` and is then closed.
7. Show that the test fails without the fix, then passes with it. Run the new test against the old block (attempt-3.diff:243-246): the first case must fail with exit 0 and `LIVE closed`. Then run it with the new block and it must pass. Never stage the failing state.
8. Run `make sync-dev`, `bash -n` on the script and `uv run ruff check` on the two test files (as in extras-3.log:1-5). Run the T4.AC1 pytest command and save its output to `./artifacts/t4-tests.log`. Run both T4.AC2 grep commands and confirm each prints nothing. Write the `wc -l` count to `./artifacts/t4-size.md`.
9. Stage `.dev/tasks` and the `src/`, `tests/` and `docs/` changes. Never stage `.claude/`. Do not commit.

I could only read files, so I ran nothing; step 7 is what proves the fix. The main risk is in the Task 12 close of an exited terminal. That close works only if the real `orca terminal close` succeeds on it, or the read still answers with a status other than `running`. The wait already relies on that read (attempt-3.diff:199). If Orca instead removes exited terminals and answers with an error, this `close` refuses, and the Task 12 live run will show it. Keeping or dropping the handle on refusal is left to the plan owner.
