---
mode: pre
status: partial
verdict: FAIL
tier: 2
finding_counts: {blocking: 2, label_high: 0, medium: 0, note: 0}
---

# Coordinator review of the issue 1774 plan (received 2026-12-27 as a task brief)

## In plain words

Background: the coordinator reviewed the plan and found two safety faults in part 1.
What each answer does: No answer needed. Both are repaired in the plan.
Risks: without the repair, the change would weaken the lock write guard and leave local folders passing the lock gate.

## Findings

- B1 Blocking (Safety), task 2 (and later task 9): the exact-path check follows symlinks on both sides (`src/superclaude/pr_submit/contract_setup/lockgate.py:190-191`, `writer.py:127-128`). A branch that makes `.dev/pr-monitor` or the lock file a symlink into `src/` or `.claude/` matches, and only the `src`/`.claude` test (`lockgate.py:192`, `writer.py:138`) stops the overwrite at `writer.py:99-104`. Fix: compare the resolved destination with the unresolved `repo_root / _LOCAL_OVERRIDE_REL` (repo_root itself resolved), and add a symlink test. Task 9: do not resolve `.dev/pr-monitor/probes` through symlinks either.
- B2 Blocking (Safety), task 1: local references pass the lock gate (`src/superclaude/pr_submit/conflicts.py:227`): `demo @ /abs/x` and `demo @ ${PROJECT_ROOT}/x` are local folders whose build code the lock command could run. Fix: refuse every `name @ target` unless the target starts with `https://`, `git+https://` or `git+ssh://`; test both forms; also scan `tool.uv.build-constraint-dependencies`. The same applies to a `[tool.uv.sources]` `git` or `url` value that is a `file:` or plain path target (git, index and https URL sources keep passing).
