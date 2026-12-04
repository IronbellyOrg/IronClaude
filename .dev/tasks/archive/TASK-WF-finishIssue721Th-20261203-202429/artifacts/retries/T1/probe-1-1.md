c7cb368dfcf70333a39aa2b96337527177a47f81

## family T1.AC3-baseline (covers F1.1 of review r1-1)

- Defect form: an evidence artifact claims "only new failures ... compared with `origin/integration`" but holds no baseline run of the same command on the `origin/integration` state.
- Search command: `grep -n -F "origin/integration" .dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt`
- Before-output: (no match)
- Coupled sites: the Task 1 acceptance text in the plan (the criterion itself, not edited); the saved artifact `task1-expected-failures.txt` is the only file this family touches. Read-only fact used by the fix: `git diff HEAD origin/integration` is empty for `.dev/estimation/policy.json`, `.dev/estimation/policy-hash.txt`, `tests/estimate`, `tests/cli/test_estimate_registered.py` and `src/superclaude/cli/estimate`, so the committed HEAD state of those paths is the `origin/integration` state.
- after: (hit lines of the same command after the fix)
  after: 1:Task 1: expected failures after the policy.json edit, compared with origin/integration
  after: 4:== Baseline (origin/integration state of the two policy files)
  after: 5:How: the two files were restored from git show HEAD:<path> for this run only; git diff H
