---
name: implement
description: "Middleweight spec executor — walk a spec/PRD/tasklist, per-task spec-compliance QA, one-line ledger"
category: workflow
complexity: standard
mcp-servers: [codegraph]
argument-hint: "<path-or-prompt> [--resume] [--ledger <path>] [--skip-final-review] [--unattended --report-dir <dir> --plan-review <report> [--plan-only] [--waive-plan-review]] [--commit-tasks]"
---

# /sc:implement — Middleweight Spec Executor

Walk a spec, PRD, tasklist, informal writeup, or inline prompt. After each task, verify that task against its acceptance criteria (the source itself, when informal). Lint and tests are extras, never the pass/fail.

## Triggers

**Explicit only.** Activates only when:

1. The user types `/sc:implement ...`
2. Another `/sc:*` command invokes `Skill sc:implement-protocol` with a path or prompt

Does not auto-activate from conversational "implement this" without this command.

## Required Input

**MANDATORY**: a source — one of:

- An existing file: spec, PRD, tasklist, or informal markdown/prose
- Inline prompt / general instructions in `$ARGUMENTS` (no file)

**STOP** if both are missing (bare `/sc:implement`) or the invocation uses removed flags. Informal prose and prompts are valid sources; they become one task whose AC is the source text.

```
Usage: /sc:implement <path-to-spec|prd|tasklist|notes> | /sc:implement <prompt>
STOP: need a source (file or prompt). Will not invent scope beyond that source.
```

## Usage

```bash
/sc:implement <path>
/sc:implement --spec <path>
/sc:implement --prd <path>
/sc:implement --tasklist <path>
/sc:implement Add logout to the header and wire it to /logout
/sc:implement <path> --resume
/sc:implement <path> --ledger <ledger-path>
/sc:implement <path> --skip-final-review
/sc:implement --unattended --report-dir <dir> --plan-review <report> <path>
/sc:implement --unattended --report-dir <dir> --plan-only <path>
/sc:implement --unattended --report-dir <dir> --waive-plan-review <path>
```

`--spec`, `--prd`, `--tasklist` are aliases for one file. A non-path remainder is an inline prompt.

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `<path>` / `--spec` / `--prd` / `--tasklist` | one of path or prompt | Existing file (formal or informal) |
| `<prompt>` | one of path or prompt | Inline instructions; persisted under `.dev/implement/<slug>/source.md` |
| `--resume` | implicit if a matching ledger exists | Continue from first non-complete task |
| `--ledger <path>` | `.dev/implement/<slug>/progress.md` | Override; MUST live under `.dev/implement/`. Managed packages always use the sibling `progress.md`; any other value STOPs |
| `--skip-final-review` | off | Skip the N>1 whole-list pass. On a managed package it also blocks archiving (FINAL is mandatory there) |
| `--commit-tasks` | off | Commit each finished task or batch on the current branch, one commit per boundary, only when typed by the person in the option prefix of a `/sc:implement` message; rules in the protocol skill's `refs/commit-step.md` |
| `--unattended` | off | Run with no person present and write one worker contract; see `## Unattended mode`. The other four flags below are valid only with it |
| `--report-dir <dir>` | none | The one directory that receives `return-contract.yaml`; required with `--unattended` |
| `--plan-review <report>` | none | The final report of the review panel on this plan; required with `--unattended` unless `--plan-only` or `--waive-plan-review` is given |
| `--plan-only` | off | Run every start check and build nothing; the contract says whether a real run would start |
| `--waive-plan-review` | off | Start without a review report; passed in the brief only by the coordinator after the owner approved the waiver for that issue; never together with `--plan-review` |

Banned tokens (STOP `E-LEGACY`, even if a path is also present): the four removed flags named in the protocol skill STOP table. Pass a spec path instead.

## Managed workflow packages

Managed packages: the ledger is the sibling `progress.md`, a fresh FINAL is mandatory, and only the archive helper moves the package; details in `refs/managed-workspace.md` of the protocol skill.

## Behavioral Flow

The command file performs only:

1. Parse `$ARGUMENTS` → one source path, or leftover text as prompt, + optional flags
2. STOP on empty invocation / banned grammar (usage above)
3. Hand off via Activation
4. On skill return, print the ledger path (under `--unattended`, also the path of `return-contract.yaml`)

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:implement-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in the protocol skill at
`~/.claude/skills/sc-implement-protocol/SKILL.md`.

## Codegraph

The protocol skill runs exactly one codegraph readiness check per run (Wave 0; rules in `~/.claude/CODEGRAPH.md`). Only when `index_state` is `fresh` does the run use codegraph, for pre-edit context (definitions, callers and impact of the symbols a task touches) and for the per-task check that the change reached every dependent. Otherwise the run continues on Grep/Read and records a `graph:*` note in `codegraph.md` next to the ledger. Codegraph never causes a STOP.

## Unattended mode

The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:implement` resolves itself. The whole unattended run, step by step, is in `~/.claude/skills/sc-implement-protocol/refs/unattended.md`; the protocol skill's helper script `scripts/unattended_report.py` (subcommands `parse`, `check-dir`, `gate`, `write`) scans the arguments, checks the report directory, checks the plan-review report and writes the contract.

- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument, and only in the option prefix (before the source starts) or after a single existing file path; otherwise nothing here applies and no worker contract is written. The brief form is flags first: `/sc:implement --unattended --report-dir <dir> --plan-review <report> <plan path>`. The mode is selected by this flag alone; it detects neither Orca nor a launch level nor a guard.
- **New flags.** `--report-dir`, `--plan-review`, `--plan-only` and `--waive-plan-review` are valid only together with `--unattended`. Without it, the first three are refused before any work, in chat only, with `--report-dir, --plan-review and --plan-only need --unattended`, and `--waive-plan-review` is refused with `--waive-plan-review needs --unattended`.
- **Report directory.** Exactly one `--report-dir <dir>`. None, the flag twice, or an unusable directory: no work, nothing written, and in chat only the text `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`. Usable means: not inside `.git/` or `.codegraph/`; not under the skills, agents or commands folders of a `.claude/` folder; inside the checkout's `.dev/` by real path, with no `..` and no symlink component; not inside `.dev/implement/` or `.dev/tasks/`; holding neither the source nor the ledger; creatable and writable; no `return-contract.yaml` in it yet. The helper checks this first and again once Wave 0 knows the ledger directory or package.
- **Contract.** `<report-dir>/return-contract.yaml` is written once, last and only by the helper, on every outcome that has a report directory, with the implement-specific facts in one `implement:` mapping (`staging: deferred` among them). `worker_status` is computed from the ledger, never from memory; `report_path` is the ledger and `artifacts` lists the product files, the task notes files, `codegraph.md` and the nested contracts, leaving out paths git ignores and paths outside the repository (WC-4), except that a `--plan-only` run and a refusal before any plan is read write `report_path: null` and `artifacts: []`. A killed run leaves no contract; the next Task resumes from the ledger.
- **Person-mode flags.** None exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags stay `E-LEGACY`, `--ledger` keeps its `E-LEDGER-PATH` rule, `--commit-tasks` is refused as today, and a managed plan with `--skip-final-review` is refused before any write as `E-ARCHIVE-BLOCKED`.
- **Sources.** One existing file. An inline prompt is refused with `E-NO-SOURCE`, because there is no file for a review panel to read. An informal file is a one-task source and the contract records `mode: legacy-file`. Tasks run in source order; independent-set markers are ignored.
- **Gates.** The plan-review gate runs before any ledger or product write: `--plan-review <report>` is required unless `--plan-only` or `--waive-plan-review` is given, and must be the final report of the review panel on this plan, with verdict PASS and no blocking finding, bound to the plan's current text. Without a passing report, and with neither exception given, the run stops with `E-PLAN-NOT-REVIEWED` (`failed`, or `blocked` when the panel's last verdict was FAIL), builds nothing and never runs or grades a review itself. `--plan-only` runs the same checks and builds nothing; a `--plan-only` run without a report ends `ready-gate-not-checked`, which is not permission to build, and with a report the gate runs and must pass. `--waive-plan-review` replaces the report only when the coordinator passes it in the brief after the owner approved the waiver for that issue; it is never given together with `--plan-review`, and a run that finishes under it ends `partial`. Every other point where the protocol would ask a person resolves as a documented default or as `blocked`, with the question in `blocked_question`, never as a question to a person; every blocked outcome is reported, whatever the brief's blocked-gate policy says. The run never writes a `Ruling:` line. The N>=20 notice, the optional auggie call and the one codegraph check never stop it.
- **Nested invocations.** The `sc:impact-protocol` calls at Q1 and Q6 receive `nested/impact-<n>/` together with `--unattended` and `--output-dir <report-dir>/nested/impact-<n>/`, `<n>` counting from 1 and never reused. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`; the optional delegates are not run. The impact call is advisory and fail-open, the one exception to the nested-result rule of `~/.claude/WORKER-CONTRACT.md`: a nested `blocked`, `failed` or missing contract counts as `graph:absent`, each nested contract that exists is listed in `artifacts` also when the call failed, and the step goes on.
- **Outward actions.** Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, clearing an archive marker and any Orca call are off; stage nothing, the coordinator stages `.dev/tasks`. The private-index snapshot and its refs, the revert, the archive helper's move, the ledger, the retry and notes files, `codegraph.md` and the tasks' own product edits stay allowed. An outward action that a task's acceptance criteria need is not performed; review finds the criterion unmet and the normal path applies.

## Boundaries

**Will Not:**

- Invent scope beyond the given source
- Run `codegraph init`, `codegraph index` or `codegraph sync`
- Treat a bare `/sc:implement` with no path and no prompt as a source
- Treat lint or tests as the pass/fail
- Invoke `/sc:task`
- Import MDTM F1, 6-agent phase gates, or `/sc:reflect` as the per-task gate
- Commit without `--commit-tasks` on the invocation line, push, open PRs, or release (a managed archive is not any of these)
- Move a package by any means other than the archive helper

Examples, boundaries and related commands: see the protocol skill (`~/.claude/skills/sc-implement-protocol/SKILL.md`).

## Completion

The run is done when every enumerable task has a `complete` ledger line (verdict `compliant`, or non-compliant plus an operator `Ruling:`). A `compliant` line may carry open minor/note findings recorded in the task's notes file. Suggest `/sc:test` and `/sc:git` only as optional next steps.
