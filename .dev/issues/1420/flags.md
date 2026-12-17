# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | Keep the user's supplied `--mode bug`. |
| Type | cicd | The slow workflow concerns automated checks: `origin/integration` defines the job `test`, displayed as "Test on Python 3.10", in `.github/workflows/test.yml`. |
| Issue type | Bug | derived from the mode and the area by the rule in `refs/labels.md` (a bug is Bug) |
| Complexity | Simple | Follows the requested quick depth. |
