002254171132d049e830512890b8abdcdd5f6a71 tree=42418f591e46d24c3187764a24539ecb8ad741b0
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
F3.1 resolved
T4.AC1 unmet src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:180 [findings: F4.1]
T4.AC2 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:194
T4.AC3 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:64
T4.AC4 met .dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/t4-size.md:3
T4.AC5 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1
F4.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:180 anchor="a failed or refused verb exits non-zero" chk=y,n,n,n family=exit-status fix=when orca terminal read fails, end with a LIVE line that exits 1 (for example LIVE blocked ... reason=read_failed, or LIVE refuse orca_failed) instead of LIVE idle first=A4 origin=new: `open` and `send` report success when the screen read fails. I used a fake orca whose wait answers satisfied but whose `terminal read` fails with runtime_unavailable "Could not connect". `send --environment rt-env --terminal term_t --line x --out <f>` printed `LIVE idle terminal=term_t screen=<f>` and exited 0, and <f> held Orca's error JSON instead of the screen. This happens because line 180 moves the failed read's output into --out anyway, line 182 falls back to the wait's status `running`, and line 186 then reports idle. The design says open and send end with "orca terminal read --screen into the screen file" (.dev/issues/1479/design.md:50), so the caller gets a success line and no screen.
F4.2 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:230 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:230 chk=n,n,n,n family=run-file-race fix=take a lock (for example flock on the run file) around open's append and close's rewrite, or log it as a follow-up first=A4 origin=new: `close` rewrites the run file by copying every other line to a temporary file and moving it over the original (lines 230-231); `open` appends with >> (line 203), and neither takes a lock; an open that appends between close's grep and its mv loses its handle. Found by reading the code, not reproduced.
F4.1 resolved
