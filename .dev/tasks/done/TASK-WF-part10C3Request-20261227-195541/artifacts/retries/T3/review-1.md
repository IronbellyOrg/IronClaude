bf4546c1d5e48ff2226991f32bb3c41b45f9f078 tree=85343343754c5b41bcc5035cf708f70db19464b5
No earlier blocking findings were given (first review), so there are no status lines. All 14 acceptance criteria are met. I found two breaches of plan decision P8, the rule for what a refused start may write, and one weak test. I read the code and saved test logs and ran nothing.

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`, except the two test logs, which are in the task's `artifacts/` folder.

**Acceptance criteria**

| AC | What it covers | Mark | Citations |
|---|---|---|---|
| T3.AC1 | A made-up study ends in PASS, another in FAIL | met | `tests/test_run.py:285`, `ftd/run.py:159-196` |
| T3.AC2 | A keyboard stop, then a restart, makes only the missing calls | met | `tests/test_run.py:308`, `ftd/run.py:183-193` |
| T3.AC3 | A model program that does not start stops the run, and a later run finishes | met | `ftd/run.py:186-190`, `tests/test_run.py:332` |
| T3.AC4 | Calls of different cases never overlap | met | `ftd/run.py:173`, `ftd/run.py:183-185` |
| T3.AC5 | A frozen file changed between calls ends the study | met | `ftd/run.py:162-163`, `ftd/run.py:176`, `tests/test_run.py:363` |
| T3.AC6 | A `start` check record is saved before the first call | met | `ftd/run.py:178-183` |
| T3.AC7 | A frozen file changed after a stop is recorded and ends the study | met | `ftd/run.py:149-156`, `tests/test_run.py:373` |
| T3.AC8 | A refusal for another reason leaves the check file unchanged | met | `ftd/run.py:154-156`, `tests/test_run.py:389` |
| T3.AC9 | A run without a marker (the committed record of the freeze) writes nothing | met | `ftd/run.py:151-156`, `tests/test_run.py:401` |
| T3.AC10 | Results without the saved calls are refused | met | `ftd/run.py:161`, `tests/test_run.py:410` |
| T3.AC11 | Call counts are printed before the first launch | met | `ftd/run.py:180`, `tests/test_run.py:301` |
| T3.AC12 | A reply identifier used twice fails the later repeat | met | `ftd/run.py:191`, `tests/test_run.py:421` |
| T3.AC13 | Exit codes 0, 1 and 2 | met | `ftd/run.py:199-221` |
| T3.AC14 | The failing and passing test runs are saved | met | `artifacts/t3-red.md:132`, `artifacts/t3-green.md:8` |

**Findings**

F3.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:153 anchor="Any other refusal exits 1 and writes nothing." chk=n,n,n,y family=refused-start-takes-lock fix=Call `freeze.verify` first, and take the `Supervisor` lock only when it fails, just before recording the `start` record. covers=P8 "Any other refusal exits 1 and writes nothing" first=A1 origin=new: When a study that has already made calls is refused for a reason other than a changed frozen file, the code still takes the study lock before checking the files. Taking it rewrites the lock file and the run-state file, deletes the scratch folder, and may stop leftover proxy processes and log that (`src/superclaude/cli/review/decide/eval/runner_supervisor.py:245-276`). The test at `tests/test_run.py:389` compares only the check file, so it does not see this.

F3.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:153 anchor="only when that fails it appends a failed `start` record naming the first differing file" chk=n,n,n,y family=refused-start-takes-lock fix=Take the lock with the root hash saved in the run state and record the failed check against the marker's root hash, or have the coordinator change P8 to exempt an edited marker. covers=P8 "calls `freeze.verify` with the marker's root hash; only when that fails it appends a failed `start` record" first=A1 origin=new: This happens only if the marker's root hash is edited after calls were made. `verify` would then fail, but taking the lock raises a root-hash mismatch first (`src/superclaude/cli/review/decide/eval/runner_supervisor.py:264-267`). The run exits 2 and saves no failed record. I traced this from the code; no test covers it and I did not run it.

F3.3 sev=minor trigger=none ac=T3.AC2 at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:308 anchor="writes the same rows as a run that was never stopped where no attempt was lost" chk=n,n,n,n family=weak-row-comparison fix=Compare whole rows after the lost one, leaving out only the made-up reply identifiers first=A1 origin=new: Medium. For rows after the lost one, the test compares only the findings, not status, outcome or call entries. I found no fault in the code behind it.
