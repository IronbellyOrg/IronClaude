review: 2 of 4

# Open Medium findings, restated by a fresh read-only reviewer

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261224-004734/TASK-WF-designSpec-20261224-004734.md`. The earlier reports carried no findings block the repair script could read for their Medium findings, so a reviewer decided again which are open. All six are open; no new blocking finding. The block below is the reviewer's own, copied as returned.

## Findings block

```findings-v1
{"id":"F2","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"and the `check-config` row of `docs/user-guide/cli-groups.md` to match `./source.md` sections 3 and 4.","refs":[],"claim":"A computer whose defaults file follows docs/designs/issue-watcher-zero-setup-coder-handoff.md allows only IronbellyOrg and skips every IronbellyGroup repository; add that file to Task 9 and put both organizations in its allowed_owners example."}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","anchor":"`allowed_owners` naming only one of the two narrows the sweep to it","refs":[],"claim":"A config whose repo belongs to the excluded organization still runs when the Orca record of the same name has an allowed origin; make run_sweep skip foreign_owner when the loaded config's owner is not in allowed_owners, ignoring case, and test it."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","anchor":"naming any other owner, alone or beside them, is `config_invalid`.","refs":[],"claim":"An exact comparison would refuse a defaults file that names ironbellyorg in lower case, which works today, and stop the whole sweep; state that the comparison ignores case and test a lower-case name."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","anchor":"upgrade every computer and check each enabled config for `no_approver_evidence`","refs":[],"claim":"A defaults file naming another owner stops every project after the upgrade while each check-config still passes; record allowed_owners in the baseline and require run-all --dry-run to exit 0 after each upgrade."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","anchor":"personal repositories, other organizations and forks held outside the two are refused","refs":[],"claim":"The guide would promise a refusal the code cannot make for a repository transferred out of the two organizations while the local origin keeps the old owner; state that ownership is read from the local origin and a transfer is not detected."}
{"id":"N1","severity":"MAJOR","blocking":false,"category":"other","anchor":"which names both organizations and these three refused kinds","refs":[],"claim":"On a computer narrowed to one organization, a repository of the other is skipped with a text that calls its organization allowed; have the text also say that this computer's allowed_owners setting may leave the owner out."}
```
