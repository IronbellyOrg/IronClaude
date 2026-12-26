pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 3: End an ordinary session's hook call before uv is started

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_job_identity.py -v` passes in full, the three cases of the tests of new behaviour (M3) included, with no edit to the test file since Task 1. Output saved as `./artifacts/t3-tests.log`.
- For the session `ordinary` with the store present the marker stand-in is not called; for the bound session `old` and for the link that points nowhere it is called.
- Every "same result as the Python text alone" case passes, so no input of that list gets a different exit status or output than the Python code alone gives.
- The two fixed results hold: `session_id` first `unbound` then `old` still ends with exit status 2; `old` first and `unbound` second still ends with exit status 0 and no output.
- `git diff` shows no changed line between the `<<'PY'` line and the closing `PY` line.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:160
AC ids: T3.AC1 to T3.AC6 are the six bullets above, in order.

Steps:
1. **Test files.** Remove the two coordinator-ordered tests from `tests/hooks/test_launch_job_identity.py` and check it equals its end-of-Task-1 state. Recreate `tests/hooks/test_launch_job_identity_stdin.py` with the seven tests from `RET/attempt-2.diff:125-258`. Correct the comment of the unconnected-socket test: that input now goes to Python unread.

2. **Replace the flags check with a list of allowed inputs.** Read `flags:` and `ino:` from `/proc/self/fdinfo/0`. Any failure or missing field means "do not read".
   - Flags: `(( (8#$flags & ~02100002) == 0 ))`. This allows only read-only or read-write, plus the large-file and close-on-exec bits. It rejects non-waiting, write-only, mode 3, path-only and packet-mode input in one test.
   - Kind: accept `[[ -p /dev/stdin || -f /dev/stdin ]]`.
   - Also accept `-S /dev/stdin`, but only when a line of `/proc/net/unix` has this inode with type `0001` (a local stream socket). Load that file once with `mapfile -t`, then match per line. A `read` loop there may rescan the file for every line.
   - Everything else (folders, terminals, devices, TCP and packet sockets) goes to Python untouched.
   - Do not narrow this to "pipe or ordinary file". From my knowledge of Node, its child processes get a local stream socket as "piped" input. I could not check what Claude Code uses. If it is a socket, that narrowing would pass every test and lose the whole speed gain in real use.

3. **Give the read loop three endings.** Run `unset piece` before each `read`, and keep `2>/dev/null` on it.
   - `read` fails and `piece` is set: real end of input, as now.
   - `read` fails and `[[ -z ${piece+set} ]]`: mark the read as failed and stop. The reviewer checked with a marker value that a failed read assigns nothing (`RET/review-2.md:22`). Confirm it with `unset`.
   - 64 pieces are stored and `left` is above 0: mark the read as stopped early and stop.

4. **Hand back to Python.**
   - Failed: drop what was kept, run `exec 0>/dev/null`, and use the plain last `exec uv` line. Standard input is then write-only, so the Python code prints its own refusal and ends with status 2. The write-only test already proves that result (`RET/extras-2.log:244`). No refusal text is copied into bash.
   - Stopped early: leave standard input in place, pass the kept bytes on descriptor 3 with `3< <(launch_hook_write)`, and start the same `uv` command with `"$launch_hook_join$launch_identity_code"`. `launch_hook_join` is a single-quoted string that ends in a line break and must not contain `<<'PY'`:
     ```python
     import sys, types
     def _whole(n, rest=sys.stdin.buffer.read):
         with open(3, "rb") as kept:
             head = kept.read()
         return head + rest(n - len(head))
     sys.stdin = types.SimpleNamespace(buffer=types.SimpleNamespace(read=_whole))
     ```
     A later read error then still raises inside the Python code and is refused, and the byte cap stays exact. Do not use `cat`: the plan forbids it (plan file line 25). Do not use a copying process either: if it failed, Python would see a clean end of input.
   - Finished: hand over the kept bytes as in Task 2, also when they are empty.

5. **Early exit.** Reuse `launch_hook_ordinary` from `RET/attempt-2.diff:36-49`. Call it only when the read finished. Drop the "only when something was read" condition from `RET/attempt-2.diff:57-61`.

6. **Comments.** State the first constraint's rule above the early exit in one or two lines. Correct the header lines Task 2 added: an ordinary session ends before Python, and NUL-heavy input is passed on in two parts. Do not write that a failed read "looks like the end of the input".

7. **Add tests to the extra file.** Run each against the start state and the script from commit `ccba5a81e` (written to a temporary folder), and save both results.
   - Local socket pair whose other end closes with unread data, which causes a reset. Cases: no data, half an event, a whole event for `old`, a whole event for `ordinary`, and an event after 100 NUL bytes. All expect status 2 with the old refusal text.
   - The same reset over TCP, with half an event: refused.
   - A packet-type local socket carrying a whole event for `old`: same result as the old script.
   - A healthy local stream socket carrying an `ordinary` event: status 0 and the `uv` marker is not called. This protects the speed gain.
   - NUL-heavy input against `_p08_python_alone`, comparing status and both outputs: a UTF-16 event for `old` under 64 KiB with a varied command (the output repeats the command, which proves the bytes), UTF-16 events for `old` padded to 1048576 and to 1048578 bytes, a large UTF-32 event, and 1 MiB of NUL bytes.
   - Time: the large UTF-16 event stays under 2.2 times plain input of the same size, best of three, like the existing packed-input test.

8. **Check the unproven points first, on a temporary copy.** Confirm that `uv run` passes descriptor 3 to Python; if it does not, the 1 MiB NUL case ends with status 2 instead of 0. If `node` is installed, start a harmless child with piped input and record what its standard input is. Report that to the coordinator with the cost of the fast path, including the `/proc/net/unix` lookup.

9. **Run and report.** Run both test files, `ruff check`, `ruff format --check` and `bash -n`. Confirm the Python text is byte-identical. Name one remaining limit to the coordinator: a pipe switched to packet mode only from its writing end cannot be seen from the reading end. I ran nothing: this advice comes from reading the files and from general knowledge of bash, Linux and Node.

differs-by: Bash's read gets three separate endings (finished, failed, stopped early), and the last two are handed back to the Python code with the error or the unread rest preserved. Every earlier attempt treated any ending as the end of input and added one guard per odd input.
