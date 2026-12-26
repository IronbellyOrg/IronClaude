# Codegraph grounding

## Run state

- index_state: fresh (Changes since index: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-26T13:03:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
- access: mcp (lookup tools listed)
- tokens: none

## Resolved symbols

| Name in the source | Where | How confirmed |
|---|---|---|
| `.dev/eval-workspaces/exp-cost-recording/` | does not exist yet; this plan creates it | `ls` |
| issue 1674 usage row (`USAGE_FIELDS`) | `.dev/eval-workspaces/exp-finding-followups/schema.py:27` | codegraph_search, then Read of lines 27 to 31: `call_id, stage, role, packet, requested_model, served_model, input_tokens, cache_read_tokens, cache_write_tokens, output_tokens, first_ts, last_ts, status` |
| token and time field names | `src/superclaude/cli/review/telemetry.py:76-80` (`tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`, `wall_s`) | Read |
| task record grammar (`progress.md`) | `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:38` (start line), `:57` (complete or blocked line), `:71` (Ruling), `:102` (retry), `:103` (halt), `:243` (FINAL), sections "Post-ruling complete line" (`:74`) and "Re-review complete line" (`:84`) | Grep |
| parallel-time rule | `src/superclaude/cli/estimate/active_time.py:88` (`measure`) | codegraph_node, symbols only; used as a rule, not imported |
| test discovery | `pyproject.toml:103-110`: `testpaths = ["tests"]`, `python_files = ["test_*.py"]`, `--strict-markers`; a path argument overrides `testpaths` | Read |
| sister experiment test layout | `.dev/eval-workspaces/exp-finding-followups/test_schema.py:4` imports its module by plain name from the test's own folder | Read |
| `private/` folders | ignored by `.gitignore:171` | `git check-ignore -v` |

Session file facts (field names and counts only, from a read of one real session; no message text was kept):

- Sub-agent starts are tool calls named `Agent` with input keys `description`, `prompt`, `subagent_type`, and often `name` and `model`.
- The tool result of such a call carries `agentId`.
- Lines of the task record are written by tool calls named `Bash` (27 seen) and `Edit` (5 seen).

## Dependents

- No existing code calls the new files; they are new.
- `.dev/eval-workspaces/exp-finding-followups/schema.py` is read by one new test and is not changed. Its existing users (`test_schema.py` and the other modules of that folder) are untouched.
- Nothing under `src/` is imported or changed by this plan.

## Pre-check

Checked 2026-12-26 after the Wave 3 gate passed (no new readiness check; files confirmed with `ls`, lines with Read earlier in this run).

- Tasks 1 to 8 name 5 existing files, all present: `.dev/eval-workspaces/exp-finding-followups/schema.py`, `.dev/eval-workspaces/exp-finding-followups/test_schema.py`, `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/estimate/active_time.py`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`. All are read only.
- Existing symbols named: `USAGE_FIELDS` (resolves), `measure` (resolves). Both are used as a reference, neither is changed, so no dependent needs an update.
- Every other file a task names is new, under `.dev/eval-workspaces/exp-cost-recording/`, which does not exist yet.
- `.dev/tasks/done/` exists and holds finished packages for Task 8. Whether their session files are still on this machine is not checked here; Task 8 handles the case where they are not.
- `superclaude evidence capture` has the options `--kind`, `--out`, `--owner` that Task 8 uses (`--help` read).
- Dependents of touched symbols that no task names: 0 (no existing symbol is changed).
- Simple plan: no (`remediate.py complexity` printed `{"simple": false}`).

Count: 8 tasks checked, 5 existing files found, 2 symbols resolved, 0 missing, 0 unnamed dependents.
