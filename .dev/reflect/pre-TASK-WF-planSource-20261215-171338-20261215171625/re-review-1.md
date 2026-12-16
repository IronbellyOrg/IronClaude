review: 2 of 3

# Re-review of the repaired plan TASK-WF-planSource-20261215-174847 (reflect-reviewer, sonnet class; saved by the orchestrator from the agent's returned text, condensed)

Candidate: `.dev/tasks/to-do/TASK-WF-planSource-20261215-174847/TASK-WF-planSource-20261215-174847.md` (sha256 38d807c5a1bf27e4a053b8dc38331111f3f5415d69dfb89fb0715c97de9eaffd).
Baseline: `.dev/tasks/archive/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md` (sha256 ba5d3d97237a14390e101815885d6ae1bbe4794e1937f72d0b22785ebbae5c1c).
Prior report: `REPORT.md` of this run (sha256 f83ddfb992c7a22a83995c4ec2e3e7f47910378b097ef2a488457eb9bacda863).
Evidence block: the coordinator's `diff -w` output (five hunks: the slug line, line 194, line 196, line 201 and lines 203-204, all Task 12 apart from the slug); its text is in `.dev/tasks/to-do/TASK-WF-planSource-20261215-174847/artifacts/plan.diff`.

## Prior blocking findings
- B1 (remove-then-create can lose the job; recovery recreates it enabled): resolved. Line 194 now reads the old row's id, enabled and reuseSession first, creates the new job with `create_args(workspace, enabled=<old value>)`, checks it with `list_automations`, then removes the old job by its recorded id; a failed create or check stops with the old job intact; two rows with the job's name stop the run; no recovery path runs the default creation for a job that was off; acceptance line 203 pins a failed create and check, a disabled job staying disabled, and an idempotent second run. Source repair F4 (source.md:349) is met.
- B2 (a row with no `reuseSession` key returned `exists`): resolved. A keyless row counts as not reused (source.md:347); the whole-reply guard is reconciled (no row of the reply carries the key: `exists` with a not-reported note; any row carries it: a keyless row is not reused); null and non-boolean values are unknown and carried in `needs-migration`; the fake stores `reuseSession` and `enabled` from the create argv; the disabled-job test is rewritten (`reuseSession: true`, plus a keyless-beside-keyed case).

No blocking finding is open.

## Follow-up candidates (Medium and Note; never repaired by a fix cycle)
- N1 (Medium, origin=changed): the dict shape of the not-reported note and whether `--migrate` acts in the guard case are not stated (line 194 against line 201).
- N2 (Medium, origin=changed): no stated outcome or acceptance check for a failed removal after a good create (two jobs with one name), for the two-row guard branch, and for the null, non-boolean, keyless and missing-id stops of `--migrate`.
- N3 (Medium, origin=unchanged, earlier M7): `--migrate --dry-run` has no stated behaviour.
- N4 (Medium, origin=unchanged, earlier M1): Task 11 has no outcome when `orca automations create` has no create-disabled option.
- N5 (Note, origin=changed): line 194 names only `reuseSession` and `enabled` to confirm from a real reply (not `id` or the removal argv shape); the fake Orca change names no remove handler.

Plan gate rules checked on the candidate: no checkbox or numbered lines; REQ ids only on Covers lines; tasks 1 to 16 contiguous; every Depends on names a lower task.

Coverage: the diff file, the prior report (B1, B2, M1-M7, R-001, R-002), source.md lines 330-364, candidate lines 170-214, net.py, commands.py:120-162, tests/asks/test_asks.py:530-604 and tests/engine/test_allowlist_asks.py. Not re-read: test_callsite_inventory.py, test_sentinel_pins.py, tests/paid/harness.py (outside the changed lines). Not checked: the real Orca reply, the removal verb and duplicate-name behaviour (nothing was run).

verdict: PASS

scoped PASS: changed lines + prior blockers; 4 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id":"N1","severity":"MAJOR","blocking":false,"category":"contradiction","anchor":"when no row of the whole reply carries a `reuseSession` key","refs":["TASK-WF-planSource-20261215-174847.md:194","TASK-WF-planSource-20261215-174847.md:201","src/superclaude/cli/asks/net.py:87-88"],"claim":"origin=changed. Line 194 says the exists dict is only for a row whose reuseSession is true, yet the whole-reply guard returns exists for a keyless row with a not-reported note; the dict shape of that note and whether --migrate acts in the guard case are not stated. Medium, not blocking."}
{"id":"N2","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"when the create or the check fails it stops with the old job intact and reports `failed` with the exact create argv","refs":["TASK-WF-planSource-20261215-174847.md:194","TASK-WF-planSource-20261215-174847.md:202","TASK-WF-planSource-20261215-174847.md:203"],"claim":"origin=changed. No outcome is stated for a failed removal after a good create and check; the two-row guard has no acceptance check; null, non-boolean, keyless and missing-id --migrate stops are not in acceptance. Medium, not blocking."}
{"id":"N3","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"Add `superclaude asks install-net --migrate` to `install_net_command` in `src/superclaude/cli/asks/commands.py`","refs":["TASK-WF-planSource-20261215-174847.md:194","src/superclaude/cli/asks/net.py:87-91","src/superclaude/cli/asks/commands.py:142-144"],"claim":"origin=unchanged (prior M7). --migrate --dry-run has no stated behaviour or acceptance row. Medium."}
{"id":"N4","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"read `orca automations create --help` once to find it, for example an explicit disabled option","refs":["TASK-WF-planSource-20261215-174847.md:180","TASK-WF-planSource-20261215-174847.md:186","TASK-WF-planSource-20261215-174847.md:194"],"claim":"origin=unchanged (prior M1). Task 11 gives no stop outcome when orca automations create has no create-disabled option. Medium."}
{"id":"N5","severity":"MINOR","blocking":false,"category":"other","anchor":"creates the new job with `create_args(workspace, enabled=<old value>)`","refs":["TASK-WF-planSource-20261215-174847.md:194","tests/asks/test_asks.py:545-554"],"claim":"origin=changed. The field-name confirmation names only reuseSession and enabled, not id or the removal argv shape; the fake Orca change names no remove handler. Note."}
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
```
