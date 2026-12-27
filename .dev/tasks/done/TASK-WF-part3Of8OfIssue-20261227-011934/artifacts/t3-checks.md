# Task 3: checks of the new fingerprint

## The fingerprint file

File: `.dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/plan.sha256`, lines: 1
```
8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1  .dev/eval-workspaces/exp-claim-preflight/plan.md
```

## Failing first: a copy of the plan with one character changed

The copy is in a temporary folder; its first letter "T" was changed to "t". Bytes that differ from the plan: 1.
The fingerprint line was copied and its path changed to name that copy. Command: `sha256sum -c <copy of the line>`.
```
<temporary folder>/plan.md: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
exit code: 1
```

## The real plan

Command, at the repository root: `sha256sum -c .dev/tasks/to-do/TASK-WF-part3Of8OfIssue-20261227-011934/artifacts/plan.sha256`.
```
.dev/eval-workspaces/exp-claim-preflight/plan.md: OK
exit code: 0
```

## Tests of the experiment folder

Command: `uv run pytest .dev/eval-workspaces/exp-claim-preflight -q -p no:cacheprovider`, captured in `./artifacts/t3-test-1.md`. Exit code of the capture: 0.
```
347 passed in 10.43s
```

## Changed tracked files

Command: `git diff --name-only HEAD` (every tracked file that differs from the last commit, staged or not), with the paths under `.dev/tasks/` left out.
```
.dev/eval-workspaces/exp-claim-preflight/collect.py
.dev/eval-workspaces/exp-claim-preflight/plan.md
.dev/eval-workspaces/exp-claim-preflight/test_collect.py
```
Paths in that list outside plan.md, collect.py and test_collect.py of the experiment folder: 0

## sha256 of the three files as they are now
```
8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1  .dev/eval-workspaces/exp-claim-preflight/plan.md
f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb  .dev/eval-workspaces/exp-claim-preflight/collect.py
18cbb269e9ce5ddf97e4d107d49ffa3a2bcc736958d5e0ad9860567cf4e608b7  .dev/eval-workspaces/exp-claim-preflight/test_collect.py
```
