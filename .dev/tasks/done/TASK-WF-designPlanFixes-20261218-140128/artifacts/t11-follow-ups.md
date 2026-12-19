# Follow-ups for the pull request body (Task 11)

Found while changing the docs; each is outside the files this plan may edit.

1. `docs/developer-guide/release-pipeline.md` line 107 says "Three scripts under `src/superclaude/skills/sc-release-testing-protocol/scripts/`. All three take the three role values as arguments ...". The folder now holds a fourth script, `build-template.sh`, which takes `--commit`, `--coder-repo`, `--coder-workflow` and `--coder-ref` and no role values. The sentence is now stale and the developer guide has no section for the build step.
2. `docs/testing/release/a6-baseline.md` carries `common.sh` line numbers (lines 27 to 29); they were updated in this change, and must be updated again whenever `common.sh` lines move.
