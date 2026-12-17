# Question: contract for a pre-plan refusal under `/sc:implement --unattended` (issue 733, decision 4)

## The decision

When `/sc:implement --unattended --report-dir <dir> ...` refuses before any plan exists, which of these is right?

- **YES**: it writes the result record `<report-dir>/return-contract.yaml` anyway, with `plan_sha256: null`, `plan_path: null` and `tasks_total: 0`, `worker_status` from the closed stop mapping (for example `failed` for `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, `blocked` for `E-NO-RULING`), but only when a usable `--report-dir` is known. A missing or duplicate `--report-dir` stays chat-only (no usable directory exists).
- **NO**: such refusals (no source, missing source file, banned or removed flag, inline prompt) are reported in chat only; a result record is written only once a readable plan exists.

"Pre-plan refusal" means the stops `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, `E-NO-RULING` (the `--force` flag) and the parse refusals, before source resolution has produced a readable plan file.

## Facts to read (repository root `/home/coder/workspaces/worktrees/IronClaude/issue-733`)

- The shared worker rules: `src/superclaude/core/WORKER-CONTRACT.md` (WC-4 report directory, WC-5 and WC-6 contract and retry rules, the section on what a coordinator does with a missing contract; search for `return-contract` and `no contract`).
- How other commands treat refusals before their work exists, under `--unattended`: `src/superclaude/commands/workflow.md` (its `## Unattended mode`), `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` (section "When no contract is written" and section "Worker contract"), `src/superclaude/commands/task.md`.
- The issue's own requirements: `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/source.md` lines 25 to 80 (UI-01 to UI-12: the contract is written on every outcome; the `implement:` mapping; what the coordinator relies on), and the plan `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/TASK-WF-implUnattendedR1-20261214-130614.md` Tasks 3, 4 and 7.
- Consumers: the coordinator reads the contract to decide the next Task (WORKER-CONTRACT.md sections 2 and 5; `src/superclaude/cli/issue_watch/`).

## What a good answer must weigh

Safety (a record with a fabricated or null value read as real), coordinator behaviour when a worker leaves no record (a silent worker versus a failed one), the cost and risk of a special case in the helper script, consistency with the other worker commands, and whether the null values depart from the issue's UI-07 mapping in a way that breaks any consumer or existing test. Cite file and line for every factual claim.
