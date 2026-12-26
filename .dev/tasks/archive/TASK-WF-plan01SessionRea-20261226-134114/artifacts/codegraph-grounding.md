# Codegraph grounding

## Run state

Taken from the one readiness check of this workflow run (made for the first package, `TASK-WF-plan01SessionRea-20261226-130259`); the regeneration is the same run and makes no second check.

- index_state: fresh (Changes since index: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-26T13:03:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- access: mcp (lookup tools listed)
- tokens: none

## Resolved symbols

| Name in the source or plan | Where | How confirmed |
|---|---|---|
| `.dev/eval-workspaces/exp-cost-recording/` | does not exist yet; this plan creates it | `ls` |
| issue 1674 usage row (`USAGE_FIELDS`) | `.dev/eval-workspaces/exp-finding-followups/schema.py:27-31` | Read: `call_id, stage, role, packet, requested_model, served_model, input_tokens, cache_read_tokens, cache_write_tokens, output_tokens, first_ts, last_ts, status` |
| token and time field names | `src/superclaude/cli/review/telemetry.py:76-80` | Read in the first package's run |
| task record grammar (`progress.md`) | `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`: start line 38, verdict line 57, Ruling 71, retry forms 93-96 and regexes 102-103, FINAL 243 | Read |
| working-time rule | `src/superclaude/cli/estimate/active_time.py:98` (`union = sum(min(b[0] - a[0], cap) ...)`, inside `measure`, defined at line 88) | Read |
| client started from Python | `src/superclaude/cli/pipeline/process.py:140-142` (`cmd = ["claude", "--print", ...]`) | Read |
| evidence writer header lines | `src/superclaude/cli/evidence/summarize.py:697-716` | Read |
| `superclaude evidence capture` options | `--kind`, `--out`, `--owner`, `--keep-first`, `--from`, `--task-start`, `--attempt` | `--help` |
| `private/` folders | ignored by `.gitignore:171` | Read |
| Python version | 3.12 (`uv run python`) | run |

Session file facts, measured on the newest 120 session files and 300 helper files of this repository under `~/.claude/projects/` (counts and field names only, no message text kept):

- Record types seen: the 24 names in the plan's list of known record types. No line failed to parse as JSON.
- `assistant` records: 115088 in session files, all with `timestamp`, `cwd`, `message.id` and `message.usage` holding the four count names; 41 lack `requestedModel`, and 41 have `message.model` equal to `<synthetic>`. No count fell between two lines of one reply.
- `api-request-blob` records (73174): none holds a reply id or a `usage` field.
- `user` records: 75008 hold a `tool_result` item (2983 with `is_error`), against 75011 tool calls.
- Helper ids: 4558 results carry `toolUseResult.agentId`; 4528 of those ids have a helper file, 30 do not. 579 of 5107 helper files have no start call in their session's files.
- Tool calls naming a path ending in `progress.md`: in session files 1232 `Bash`, 157 `Edit`, 427 `Write`; in helper files 13, 9 and 10.
- From the review of the first package: 1485 of 1487 writes through a shell variable set the variable in the same command; about 300 writes use a relative path; 95 of 1491 record-writing calls returned an error.
- `.dev/tasks/done/` holds 237 finished packages.

## Dependents

- No existing code calls the new files; they are new.
- `.dev/eval-workspaces/exp-finding-followups/schema.py` is read by one new test and is not changed.
- Nothing under `src/` is imported or changed by this plan.

## Pre-check

Checked 2026-12-26 after the Wave 3 gate passed (no new readiness check).

- Tasks 1 to 10 name 7 existing files, all present and read only: `.dev/eval-workspaces/exp-finding-followups/schema.py`, `.dev/eval-workspaces/exp-finding-followups/test_schema.py`, `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/estimate/active_time.py`, `src/superclaude/cli/pipeline/process.py`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `.gitignore`.
- Existing symbols named: `USAGE_FIELDS` (resolves), `measure` (resolves). Neither is changed, so no dependent needs an update.
- Every other file a task names is new, under `.dev/eval-workspaces/exp-cost-recording/`.
- Dependents of touched symbols that no task names: 0.
- Not checked: whether a real finished package will give `rows: ok` (Task 10 finds out and ends blocked if none does); what the client's running total includes (the plan reports the comparison and does not assert it).
- Simple plan: no (`remediate.py complexity` printed `{"simple": false}`).

Count: 10 tasks checked, 7 existing files found, 2 symbols resolved, 0 missing, 0 unnamed dependents.
