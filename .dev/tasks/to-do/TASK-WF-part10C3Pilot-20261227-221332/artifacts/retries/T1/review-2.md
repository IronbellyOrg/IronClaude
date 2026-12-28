09e50d65707f5c369e420f886ea8bb37c91ee397 tree=6e479b99c329c225f3bf62fd17d0eceabb272698
**Earlier blocking findings**

F1.1 resolved
F1.2 resolved

- **F1.1 (spare case run although the check-the-findings call was made):** `ftd/pilot.py:82-87` and `:129` now decide from the call folder, which matches where `ftd/calls.py:215` creates it. The test is at `tests/test_pilot.py:460-464` in the diff's new-file numbering.
- **F1.2 (a failed first review stopped the whole pilot):** `ftd/pilot.py:125-128` no longer stops when the first review fails with a connection error. The test is at `tests/test_pilot.py:467-472`, same numbering.

**Acceptance criteria**

File paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`, except the two run records.

| AC | Mark | Citation |
|---|---|---|
| T1.AC1 (call counts, one at a time) | met | `ftd/pilot.py:107`, `:115-130` |
| T1.AC2 (rows checked, unscored, in the results file) | met | `ftd/pilot.py:70`, `:113-114` |
| T1.AC3 (bad names and bad pilot cases refused, nothing written) | met | `ftd/pilot.py:93-94`, `:32-35`; `ftd/run.py:44-46` |
| T1.AC4 (prompt sizes saved first; exactly 30 cases) | met | `ftd/pilot.py:37-38`, `:104`, `:110-111` |
| T1.AC5 (refused model name) | met | `ftd/run.py:57-60`; `ftd/pilot.py:92` |
| T1.AC6 (model program does not start) | met | `ftd/pilot.py:77-79`, `:121` |
| T1.AC7 (equal or missing reply identifiers stop the pilot) | unmet (F3.1) | `ftd/pilot.py:125-128` |
| T1.AC8 (restart after a keyboard stop) | met | `ftd/pilot.py:106-130` |
| T1.AC9 (changed inputs or code, lost call record) | met | `ftd/run.py:63-79`; `ftd/pilot.py:95`, `:132-133` |
| T1.AC10 (planned calls printed first; exit codes) | met | `ftd/pilot.py:112`, `:146-160` |
| T1.AC11 (`tests/test_run.py` passes unchanged) | met | `ftd/run.py:36`, `:233`; the diff does not touch that test file |
| T1.AC12 (failing and passing runs saved) | met | `T1.AC12@.dev/tasks/to-do/TASK-WF-part10C3Pilot-20261227-221332/artifacts/t1-red.md:2`; `.../artifacts/t1-green.md:8` |

**Findings**

F2.1 sev=blocking trigger=B1 ac=T1.AC7 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:125 anchor="Two equal reply identifiers on the identical prompt, or a missing one: exit 1, no report." chk=y,n,n,n family=identifier-stop-unreadable-reply fix=Treat a review whose reply arrived but could not be read as answered, for example `answered = all(row["status"].get("reason") in (None, "unparseable") for row in (first, again))`. Add a test where one of the two identical reviews gets an unreadable reply with no identifier, and expect exit 1. covers="or a missing one: exit 1, no report" first=A2 origin=fix-induced: The stop for a missing identifier only applies when neither review has any failure reason. A reply that arrived but could not be read is marked "unparseable" (`ftd/calls.py:296-300`), so it counts as not answered. If either of the two identical reviews is like that and a reply has no identifier, the pilot does not stop and `main` returns 0.

**Not a finding:** the exit code text in `run_pilot.py` and `main` mentions "no usable report", which nothing produces yet. Task 2 of the plan (the report) adds it.

I did not rerun any tests: the pass result comes from the saved run record (1351 passed). I did not check the row validator or the run supervisor beyond the calls shown above.
