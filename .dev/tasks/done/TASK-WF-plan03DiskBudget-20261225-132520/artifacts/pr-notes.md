# Pull request notes for sub-issue 1830 (disk budget watcher)

- C-0424: the disk budget watcher of `superclaude eval run` now measures the run folder with `os.walk` and reads each file with one guarded `os.lstat` call, so a folder that vanishes during a measurement is skipped and the watcher keeps running and still reports a later run that is over the budget.
- C-0515: the advice printed after a breach now says "run without --keep-home on the next invocation" in place of "pass --keep-home False", which the command refuses; `docs/eval/retention.md` quotes the same new text.
- Not done: a run that goes over the budget and ends before the next measurement still exits 0. That is unchanged.
- Every other finding of the audit: out of scope for this run, stays recorded in issue 1703.

Refs IronbellyOrg/IronClaude#1830
Refs IronbellyOrg/IronClaude#1763
