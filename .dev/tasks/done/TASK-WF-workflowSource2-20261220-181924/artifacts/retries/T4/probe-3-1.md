002254171132d049e830512890b8abdcdd5f6a71
family: exit-status
defect form: a verb prints a success LIVE line and exits 0, or drops recorded state, when the orca or coder command it depends on gave no answer.
command: grep -n -e 'orca terminal close' -e 'status: running' -e 'LIVE closed' -e 'never read as exited' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
before:
187:    else reason=${code:-no_answer}; fi # the server did not answer: never read as exited
224:    if ! orca terminal close --terminal "$h" --environment "$E" --json >/dev/null 2>&1 &&
225:        orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | grep -qx 'status: running'; then
226:        refuse_live orca_failed "orca terminal close failed and $h still runs"
230:    printf 'LIVE closed terminal=%s\n' "$h"
coupled sites: the close test lines (the refusal only on a read that prints status: running) and the handle removal after them; the wait's no-answer rule (blocked reason=no_answer, never exited) is the rule the fix copies; check and setup already refuse ssh_failed when their marker is missing.
after:
187:    else reason=${code:-no_answer}; fi # the server did not answer: never read as exited
224:    if ! out=$(orca terminal close --terminal "$h" --environment "$E" --json 2>&1) &&
228:            refuse_live orca_failed "the close of $h is not confirmed (status ${st:-unknown}: $(clip "$out")); it stays in $RUN_FILE, so ready refuses until a close is confirmed"
232:    printf 'LIVE closed terminal=%s\n' "$h"
red/green: test_close_drops_the_handle_only_when_the_terminal_is_proved_gone failed against attempt 3's close (exit 0, LIVE closed with Orca down) and passes with the new close.
