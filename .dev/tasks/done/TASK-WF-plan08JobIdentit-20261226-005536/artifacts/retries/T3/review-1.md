29874800507b1832d5c25f3afcd96c1a0b8a2336 tree=8a00858544127c260d58083081b410b91bd20e6c review=r1-1

Reviewer AC marks and citations (verbatim from the reply of the reviewer session p08-t3-review; the reply reached the orchestrator cut off after the start of its evidence section for F3.2, the marks and both finding lines are complete):

- **T3.AC1 met.** `PKG/artifacts/t3-tests.log:230` shows 214 passed. The named test file is unchanged since Task 1 (`PKG/artifacts/t3-testfile-equal.txt:2`).
- **T3.AC2 met.** `tests/hooks/test_launch_job_identity.py:1723` and `:1762`.
- **T3.AC3 met.** `tests/hooks/test_launch_job_identity.py:1771`.
- **T3.AC4 met.** `tests/hooks/test_launch_job_identity.py:1784`.
- **T3.AC5 met.** `src/superclaude/hooks/scripts/launch-job-identity.sh:132`. The embedded Python code from there to its closing `PY` line is identical to the committed version.
- **T3.AC6 met.** `src/superclaude/hooks/hooks.json:160`.

Findings (reviewer keys and text verbatim, the four parent keys added):

F3.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:110 anchor="No change may make a guard refuse less." chk=n,n,n,y family=hook-time-limit fix=replace lines 108-111 with `[[ $launch_hook_last == *session_id* && $launch_hook_last != *session_id*session_id* && $launch_hook_last != *\\u* ]] || return 1` and add one test with a densely repeated input [covers="No change may make a guard refuse less."] first=A1 origin=new: the text replacements on lines 108 and 110 slow down with the square of the number of matches, so a large input full of `\u` or `session_id` can exceed the hook's 5-second limit (hooks.json:161), and a timed-out hook lets the call run.

F3.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:98 anchor="the fast path also requires that the flags show standard input open for reading" chk=n,n,n,y family=input-open-mode fix=replace `(8#$flags & 3) != 1` with `(8#$flags & 1) == 0` and add the case to tests/hooks/test_launch_job_identity_stdin.py [covers="the fast path also requires that the flags show standard input open for reading"] first=A1 origin=new: the check rejects write-only input (access mode 1) but accepts access mode 3, which cannot be read either; the script's read then fails, Python gets empty input and ends with status 0, where before this change it failed to read and ended with status 2.

Orchestrator notes (not reviewer text):
- Read-back F3.1: the anchor is byte-present in the plan Constraints (plan line 19). Confirmed, blocking.
- Read-back F3.2: the anchor is not in the plan text; it is the coordinator's instruction for this task (message msg_2ac507e9c8f3, recorded in `./artifacts/t2-coordinator-order.md:20`). The orchestrator counts it as an explicit task instruction and reproduced the status change (old script 2, reviewed script 0), so it is treated as blocking; the coordinator ordered the fix in message msg_55e47ba1029c.
- Origin: neither flagged line is in the start tree (`git show 2987...:src/superclaude/hooks/scripts/launch-job-identity.sh` holds neither `rest=${launch_hook_last` nor `(8#$flags & 3)`), and this is the first review of the chain: `new`.
- Verdict of r1-1: `extra` (two confirmed B4 findings). One fix pass follows (Q5).
