20816d27dc7b7e8f89a35c889ac78bc21a94b973 e8024dac0646a3c5e86da962af84c9df76f95980
T12.AC1 met src/superclaude/commands/pr-submit.md:90, src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:3
T12.AC2 met src/superclaude/commands/pr-submit.md:90, src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:5
T12.AC3 met ./artifacts/t12-test.log:71
T12.AC4 unmet (F1.1) ./artifacts/t12-sync.log:248, ./artifacts/t12-lint.log:196, ./artifacts/t12-full-test-summary.log:19
T12.AC5 met ./artifacts/t12-ci.md:3, :6
T12.AC6 met src/superclaude/commands/pr-submit.md:90
F1.1 sev=blocking trigger=B1 ac=T12.AC4 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-192405/artifacts/t12-full-test-summary.log:19 anchor="the full test suite passes once" chk=y,n,n,n family=full-suite-not-green fix=Run the full suite once on the finished tree with the session's CCSESSION, ANTHROPIC and CLAUDE settings removed and save the summary and exit code (the last run took 75 minutes), or get the owner's own waiver of this wording. covers="and the full test suite passes once; the outputs are under `./artifacts/`" first=A1 origin=new: The saved full run ended with 9 failed, 51919 passed and exit code 2. A later rerun of only the affected files does not make that run a pass. `t12-full-run.md` counts it as passed on a relayed coordinator message, which I could not verify and which the task file does not contain. The failures themselves come from the session's settings, not from this change: with those settings removed I got 319 passed, including all 9.
