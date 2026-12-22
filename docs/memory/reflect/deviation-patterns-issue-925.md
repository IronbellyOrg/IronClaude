# Reflect deviation patterns: issue-925

## pre-designSpec-20261222021217 (UC-1, plan for the Coordinator session name in ccsession-orca, 2026-12-22)
- Recurring pattern: a plan that tests a machine-wide process check with a fixed name and one shared seeded session id passes when run one test at a time and fails at random under the project's parallel CI (`pytest -n auto`). Give every test its own repository name and its own seeded session id, and its own temporary folder per case.
- Recurring pattern: an acceptance line of the form "each test fails when the new block is removed" cannot hold for the negative tests (other folder, explicit name); limit it to the tests that assert the new behavior is present.
- Recurring pattern: a helper step that says a keyword argument "lets a test assert the exit status" without reading the helper; check what the shared helper reads and returns before relying on it (here an unconditional record read and no exit status).
- Recurring pattern: documentation text copied from a design sentence that is itself inconsistent with the design's own rule (the `--session-id` list); repair in the plan and say it overrides the design line.
- Process note: the panel engine refused (ExclusionExhausted) and the run fell back to the rotation; reviewer 1 reported a different model than its pin. The advocate debate converged at 0.93, and the invariant probe added the per-case test-state and nested-folder findings that neither card raised.
- Process note: a reworded issue acceptance check (`--here` to `--here --agents`) was caught only in Round 2; compare the plan's acceptance wording with the issue text at Tier 1.
- Full review: .dev/reflect/pre-designSpec-20261222021217/REPORT.md
