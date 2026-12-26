model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path: none verified on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T3.AC1 | The last review marked it met (`RET/review-2.md:13`). The task failed on the "refuse less" constraint, in read code no listed test reaches (`RET/review-2.md:22`, `RET/review-2.md:24`). | Take the two coordinator-ordered tests out of the named test file again, as at `RET/attempt-2.diff:76-118`. All new cases go in the extra file. |
| T3.AC2 | Met (`RET/review-2.md:14`). However, the early-exit check ran after a read that treated every failure as the end of the input (`RET/attempt-2.diff:57-64`), so a reset socket ended with status 0 (`RET/review-2.md:22`). | Keep the early-exit check. It may run only after a read that really reached the end or the byte cap. |
| T3.AC3 | Met (`RET/review-2.md:15`). Its only NUL-heavy case is one small UTF-16 event (`RET/extras-2.log:217`), so neither the slow read nor a failing read showed up. | Both cases now end as the Python text alone ends. The small UTF-16 case also exercises the new hand-over with the real `uv`. |
| T3.AC4 | Met (`RET/review-2.md:16`). | Keep the pattern test for `session_id` once and no `\u` (`RET/attempt-2.diff:40-41`). |
| T3.AC5 | Met (`RET/review-2.md:17`). | Do not touch the text between the `<<'PY'` line and `PY`. The new Python lines sit in a separate bash string above it. |
| T3.AC6 | Met (`RET/review-2.md:18`). The 5-second limit behind the second finding is at `/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/hooks.json:161`. | No change to `hooks.json`. |

differs-by: The bash read reports three separate outcomes (reached the end, failed, or handed over unfinished). Every earlier attempt treated any unsuccessful read as the end of the input and always read to the end itself.

steps:

1. **Limits of this advice.** I only read files and ran nothing. Do not build the trial idea in `RET/approach-2.md:6`, for two reasons:
   - Its hand-over used `cat`, which the constraints forbid.
   - It reads early only from a pipe or an ordinary file. From general knowledge, not checked here, Node starts child programs with a socket pair as standard input. If Claude Code does the same, that filter would send every real call to Python and remove the speed gain. Sockets must stay on the fast path.

   The claim at `RET/approach-2.md:7`, that bash cannot tell a read error from the end, is contradicted by `RET/review-2.md:22`: bash assigns nothing to the variable when a read fails.

2. **Tests first.** From the restored start state, move the two coordinator-ordered tests out of `test_launch_job_identity.py`, so that file equals its Task 1 state. Create `test_launch_job_identity_stdin.py` with the seven tests at `RET/attempt-2.diff:125-258`, then add these:
   - **Reset socket, real `uv`.** Use `socket.socketpair()`. Send a few bytes from the hook's end and leave them unread. Write the payload from the other end, then close that end. Payloads: nothing, half an event, a whole event for `old`, a whole event for `ordinary`, and 100 NUL bytes. Expect `_REFUSED` each time.
   - **Clean socket.** The same socket pair without the unread bytes, with an event for `ordinary` and the marker stand-in. Expect status 0, no output and `uv` not called.
   - **Empty pipe, real `uv`.** Expect status 0 and no output.
   - **Large NUL-heavy event, real `uv`.** An event for `old` of about 1,000,000 bytes, once in UTF-16 and once in UTF-32. Expect status 2 and the line `launch job: governed Bash call cannot be wrapped safely`. It must also take less time than a plain event of the same byte size (best of three).
   - **Hand-over bytes.** Send more than 1048577 NUL-heavy bytes, once by pipe and once from an ordinary file. The stand-in for `uv` takes the text after `-c`, runs only the part before `import ctypes`, then saves `sys.stdin.buffer.read(1048577)`. Expect exactly the first 1048577 bytes sent.

   Run them against the start state and save the output. The reset-socket and timed tests must fail there. Also run the reset cases against the script from commit `ccba5a81e` in a temporary folder, to confirm it gives `_REFUSED`. If it does not, stop and report.

3. **Change `launch_hook_read`.** Set `launch_hook_end=` at the start. Silence bash's own error text once for the whole function (`} 2>/dev/null`), not on each read as at `RET/attempt-2.diff:10`. The loop becomes:
   ```bash
   while (( left > 0 )); do
       if (( ${#launch_hook_pieces[@]} == 64 )); then
           launch_hook_end=more
           return
       fi
       unset piece
       if IFS= read -r -d '' -n "$left" piece; then
           # the two existing cases, unchanged
       elif [[ -n ${piece+set} ]]; then
           launch_hook_last=$piece
           break
       else
           launch_hook_end=failed
           return
       fi
   done
   ```

4. **Change `launch_hook_waits`.** Keep the three flag checks from `RET/attempt-2.diff:29-30`. Add `[[ ! -d /proc/self/fd/0 ]]`, so a folder goes to Python untouched and still ends with status 1.

5. **Change the block that calls the read.** Drop the "keep only when something was read" guard (`RET/attempt-2.diff:57-61`), because the three outcomes replace it. In this order:
   - Run `launch_hook_read`.
   - If `launch_hook_end` is `failed`, print `launch job: invalid invocation or unavailable private state` to standard error and exit 2. Python gives the same result when its read fails.
   - Otherwise set `launch_hook_kept=1`.
   - Exit 0 if `launch_hook_ordinary` succeeds. Take that function from `RET/attempt-2.diff:32-49`; its "no pieces" test already rejects the hand-over case.

6. **Add the hand-over.** In the hook-mode block, above the `<<'PY'` line, define:
   ```bash
   launch_hook_front='import sys
   from types import SimpleNamespace as _names
   _kept = sys.stdin.buffer
   def _joined(size):
       first = _kept.read(size)
       with open(3, "rb") as rest:
           return first + rest.read(size - len(first))
   sys.stdin = _names(buffer=_names(read=_joined))
   '
   ```
   Inside the existing final `if` for kept input, before its current `exec` line, add:
   ```bash
   if [[ $launch_hook_end == more ]]; then
       exec uv run --no-project python -I -c "$launch_hook_front$launch_identity_code" "$0" "$@" 3<&0 < <(launch_hook_write)
   fi
   ```
   Python then reads the kept bytes first and the unread rest directly. A later read error is raised inside the unchanged code and still ends with status 2. Nothing that passed before is refused. All other input keeps the present start command. Confirm with the real `uv` that descriptor 3 reaches Python; the UTF-16 tests show it. If it does not, stop and report rather than using `cat` or a refusal limit.

7. **Correct the comments.** State the three outcomes, the reason for 64 (`shortcut: more than 64 NUL bytes are handed over, because bash needs one read per NUL byte`) and the early-exit rule. Correct only the header lines Task 2 added: an ordinary session ends before Python, and NUL-heavy input is passed on partly unread. Do not remove any original header line.

8. **Check.** Run `bash -n` on the script and both test files in full. Run `ruff check` and `ruff format --check` on both test files. Save the named file's run as `./artifacts/t3-tests.log`. Compare the Python text and the named test file with their required states. In the report, tell the coordinator that input with more than 64 NUL bytes starts the same `uv` command with a few extra Python lines in front of the unchanged text, since Task 2's wording describes the plain start command.
