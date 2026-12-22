# Revision 1 log

- old package: TASK-WF-designSpec-20261222-020710
- new package: TASK-WF-designSpec-20261222-025733
- old plan sha256: 2876068fb79268fde1a3060302d59f70cf79a501fbf44a45953f96897ba25a95
- review report: .dev/reflect/pre-designSpec-20261222021217/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 6, "note": 5}

## Fix map

## Fix map

```fixmap-v1
{"id": "MF1", "action": "applied", "reason": "Edited the Task 5 intro line ('so the name is COORD-Repo (MF1: ...)') so every test and case uses its own repo name, seeded session id, tmp_path, fake ps and record.json, and asserts the exit status on every refused or started case."}
{"id": "MF2", "action": "applied", "reason": "Edited the Task 5 acceptance line that began 'Each test fails when the Coordinator block ...' so only the tests asserting COORD-Repo is present need to fail on block removal, the negative tests stay as regression checks, and the safe revert (comment out, run, restore, confirm with git diff) is named."}
{"id": "MF3", "action": "applied", "reason": "Edited the Task 4 'check=False' bullet so the helper reads record.json only when it exists and returns the exit status with the record while the default return value is unchanged, and added one Task 4 acceptance line asserting a refused launch gives exit 75 with no record.json and no FileNotFoundError."}
```
