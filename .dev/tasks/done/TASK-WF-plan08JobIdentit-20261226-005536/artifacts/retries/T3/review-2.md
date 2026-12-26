29874800507b1832d5c25f3afcd96c1a0b8a2336 tree=62a0b2bda96cd7c500898516d548ccd4c5789b39 review=r2-2

Orchestrator note: this is the re-review after the one repair of attempt 2 (`repair-2-1.md`), the last failing review of attempt 2. It replaces the record of the review before the repair (tree 4fb743307cf5fd0e27e1eaf23315db7d4fa71683; by `refs/qa.md` its name is r2-1, the orchestrator named its prompt `prompt-1-2.md` and its pinned ref `retry/T3/r1-2` by a slip, and the names are kept). That review's blocking finding line F3.3 is kept verbatim in `repair-2-1.md` and its note F3.4 is in `notes.md`.

Reviewer status lines, AC marks and citations (verbatim from the reply of the reviewer session p08-t3-review-3; the reply reached the orchestrator cut off in its closing section "Also checked, with no defect found"; the status lines, the marks and both finding lines are complete):

F3.1 resolved
F3.2 resolved
F3.3 resolved

| Criterion | Mark | Evidence |
|---|---|---|
| T3.AC1: the named test file passes, unedited since Task 1 | met | My run of both test files gave 221 passed, and lint and format checks passed. The named file's diff has the same checksum as at the end of Task 1. `tests/hooks/test_launch_job_identity.py:1722`, `:1732` |
| T3.AC2: ordinary session does not call the stand-in for `uv`; recorded session and broken link do | met | `tests/hooks/test_launch_job_identity.py:1723`, `:1762`; `src/superclaude/hooks/scripts/launch-job-identity.sh:129` |
| T3.AC3: same result as the Python text alone | met | `tests/hooks/test_launch_job_identity.py:1771` |
| T3.AC4: the two fixed results for `session_id` written twice | met | `tests/hooks/test_launch_job_identity.py:1784` |
| T3.AC5: Python text unchanged | met | It is byte-identical to the script before part 08. `src/superclaude/hooks/scripts/launch-job-identity.sh:134`, `:668` |
| T3.AC6: launch path unchanged | met | `src/superclaude/hooks/hooks.json:160` |

Findings (reviewer keys and text verbatim, the four parent keys added):

F3.5 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:78 anchor="No change may make a guard refuse less." chk=n,n,n,y family=input-open-mode fix=run `unset piece` before each read; in the failure branch, a still-unset `piece` means the read failed rather than reached the end, so print the Python refusal line and exit 2 unless standard input is a folder; add a reset-socket case to tests/hooks/test_launch_job_identity_stdin.py [covers="No change may make a guard refuse less."] first=start origin=inherited: when the other end resets a socket used as standard input, the old script ended with status 2 and the changed script ends with status 0 and prints nothing. I reproduced this with local and TCP sockets, with no data, half an event and a whole event. The error is reported only once, and bash has already consumed the data, so Python then sees an empty input. The comment at lines 124-125 ("as before part 08") is therefore wrong for this case. From reading the code, an error after a NUL byte would also pass the previous piece on twice. I checked that bash assigns nothing to the variable when a read fails, using a marker value rather than `unset`. I infer, but did not test, that Claude Code never gives a hook such an input.

F3.6 sev=blocking trigger=B4 ac=scope at=src/superclaude/hooks/scripts/launch-job-identity.sh:68 anchor="No change may make a guard refuse less." chk=n,n,n,y family=hook-time-limit fix=limit the number of NUL-separated pieces (for example 1000, then print the refusal line and exit 2) and add a timed test; this refuses some junk input that passed before, so it needs the coordinator's agreement [covers="No change may make a guard refuse less."] first=start origin=inherited: an event for a recorded session encoded as UTF-16 or UTF-32 is full of NUL bytes, and bash reads it very slowly. A 1 MB UTF-16 event took 11.7 seconds and UTF-32 took 27.1 seconds, against 0.13 to 0.15 seconds before part 08. The hook's limit is 5 seconds (`src/superclaude/hooks/hooks.json:161`), and the earlier finding and the new test's comment both say a timed-out hook lets the call run (I did not test that). The script still ends with status 2 if left to finish. This read loop comes from Task 2, not from this task's change, and Claude Code sends UTF-8, so the input is made up.

Orchestrator notes (not reviewer text):
- Read-back: both anchors are byte-present in the plan Constraints (plan line 19). Both flagged lines (the read loop) are in the start tree: origin `inherited`; the `covers=` quote is byte-present in the plan Constraints, which lifts the inherited cap. Both confirmed, blocking by the mechanical derivation.
- The orchestrator reproduced both on made-up input in a temporary home: reset socket (no data, half an event): script before part 08 status 2, current script status 0; UTF-16 event of 600252 bytes for a recorded session: 0.09 s before part 08, 6.83 s now (status 2 both times); 1 MiB of NUL bytes: 0.10 s before, 23.14 s now.
- F3.6 is the NUL case the coordinator ruled a note in message msg_55e47ba1029c ("If your reviewer shows a way a raw NUL byte reaches the hook through Claude Code, stop and send it"). The reviewer shows no such way and says the input is made up.
- Verdict of this review: `extra`. The fix pass and the one repair of Task 3 are used; by the coordinator's word (message msg_47aa728ea1e6) nothing is changed and the findings went to the coordinator (message msg_27ff15530984, `./artifacts/t3-review-3-ask.md`).
Status after the review r3-1 of the rebuilt attempt 3 (tree 5825fe0fe231b02dbd3cecfbdf8c1059fd3a0873):
F3.5 resolved
F3.6 resolved
