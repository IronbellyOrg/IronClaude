# [BUG] Populate swarm result-contract links to manifest, state and event logs

## Issue body

## Bug Summary

A completed swarm result contract can leave its manifest, state and two event-log references blank even when those files exist.

## Environment (OS, version)

- OS: Not known yet
- Version: integration source at `3f4fae5b69bd4668678f1bc86b9af0d429370cf2`.

## Current Behavior

A retained historical bundle has empty `manifest_path`, `state_path`, `event_log_jsonl` and `event_log_md` fields alongside the corresponding files. No fresh reproduction is claimed.

## Expected Behavior

For a complete saved run, these four references identify the actual absolute paths of the corresponding files.

## Steps to Reproduce

1. Inspect the retained bundle evidence associated with [PR #1148](https://github.com/IronbellyOrg/IronClaude/pull/1148) and compare its return contract with its saved files. A fresh reproduction is not yet established.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium. Consumers cannot discover these saved files through the contract; they can use known output paths instead.
- Blast Radius: consumers of saved swarm result contracts.

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- [`commands.py:2245-2260`](https://github.com/IronbellyOrg/IronClaude/blob/3f4fae5b69bd4668678f1bc86b9af0d429370cf2/src/superclaude/cli/swarm/commands.py#L2245-L2260) calls the reducer without an artifact bundle; [`reduce.py:677-702`](https://github.com/IronbellyOrg/IronClaude/blob/3f4fae5b69bd4668678f1bc86b9af0d429370cf2/src/superclaude/cli/swarm/reduce.py#L677-L702) falls back to empty defaults.
- [`models.py:1539-1567`](https://github.com/IronbellyOrg/IronClaude/blob/3f4fae5b69bd4668678f1bc86b9af0d429370cf2/src/superclaude/cli/swarm/models.py#L1539-L1567) describes absolute paths and stamping real instances.

## Related Issues

- [#555](https://github.com/IronbellyOrg/IronClaude/issues/555): detached output delivery and its regression, not this reference-wiring repair.
- [#567](https://github.com/IronbellyOrg/IronClaude/issues/567): worker raw-file paths, a separate closed issue.

## Priority

Medium: degraded behavior with a workaround, because consumers can locate files directly in the output directory.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:troubleshoot "Validate the four missing ordinary artifact references in completed swarm result contracts" --type bug`; `/sc:workflow "Wire the four artifact references using the supported diagnosis and regression test" --depth standard --handoff none`; `/sc:implement <actual-approved-plan-path>` after plan approval; `/sc:pr-submit --monitor 3` only after later shipping approval.

Steps, in order:

- Trace the fresh and relevant resume reduction paths in `commands.py` and `reduce.py`, including file availability and actual names.
- Wire the four ordinary references into the saved result contract and preserve existing behavior for optional or unavailable artifacts. Do not change completion-marker semantics.

## Test plan

- Tests to add or change: extend `tests/swarm/test_e2e_user_guide.py::test_quickstart_lens_bare_review_emits_observability_artifacts` to verify each saved reference resolves to its actual file; cover relevant resume behavior if the trace shows the same path.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: run the focused test with `uv run pytest tests/swarm/test_e2e_user_guide.py -k observability_artifacts`, then the regression gate; require all four paths to identify the saved files.

[masked line]

## Comments

(none)

## Merged pull requests

(none)

## Commits

- bc7c3cc6935e489713d87439c339ab1ce5d0a140 | src/superclaude/cli/swarm/reduce.py, tests/swarm/test_commands_run.py, tests/swarm/test_e2e_user_guide.py, tests/swarm/test_reduce.py, tests/swarm/test_resume_context.py, tests/swarm/test_resume_crash_recovery.py
- 176841c40384f8c9fd76d887df1b458bc68241fd | tests/swarm/test_e2e_user_guide.py, tests/swarm/test_resume_context.py, tests/swarm/test_resume_crash_recovery.py
- d9827fd8a8ae19e5eafacb89d6e45cda08bedfab | src/superclaude/cli/swarm/recipes/bare_review_v1.py
