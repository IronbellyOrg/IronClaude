# Codegraph grounding

## Run state

- index_state: stale (codegraph_status answered "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)")
- access: mcp
- checked_at: 2026-12-26T23:22Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- token: graph:stale (every lookup of this run used Grep and Read)

## Resolved symbols

Read with Grep and Read on 2026-12-26, branch ironbelly/issue-1667-p01r at db5f3c1578.

- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`: `DEFAULT_RUBRIC` (line 25, `refs/rubric.md`), `DEFAULT_CANARIES` (line 26), `first` (221), `load_canaries` (634), `build_batches` (657), `render_batch` (721), `parse_grader_reply` (793), `evaluate_reply` (829), `WHY_WORDS = 25` (789), the same-class marker in `cmd_finalize` (1585 to 1592).
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`: 8 claims, 4 with `"answer": true`, 4 with `"answer": false`.
- `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`: step S4 (line 24) and step S9 (line 29).
- `src/superclaude/agents/finding-grader.md`: frontmatter `model: sonnet` (line 5), body from line 10.
- `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py`: `HAIKU = "claude-haiku-5-5"` (35), the grader line (211), `_gateway` call (89), `_environment` (144, calls `build_call_env`).
- `.dev/eval-workspaces/exp-autonomy-suite/run.py`: imports (31 to 40), `JobSession(ClaudeProcess)` (140), `read_result` (237, reads `total_cost_usd`), the proxy start (465 to 473).
- `src/superclaude/cli/pipeline/process.py`: `ClaudeProcess.__init__` with `model` (92), `--model` passed at 163 to 164.
- `src/superclaude/cli/review/decide/eval/proxy.py`: `start` (252), `stop` (270); `runner_env.py`: `build_call_env` (329), `resolve_upstream`, `settings_file`, `ISOLATION_ARGS`.

## Dependents

The plan changes no existing symbol. The new probe script reads the symbols above and is read by its own test file only.

## Pre-check

Checked with Glob, Grep and Read (no new readiness check): 2 tasks; every existing file a task names exists (`stoprule.py`, `refs/canaries.json`, `refs/rubric.md`, `finding-grader.md`, `run.py`, `sandbox.py`, `process.py`, `proxy.py`, `runner_env.py`); the symbols `load_canaries`, `render_batch`, `evaluate_reply`, `proxy.start`, `resolve_upstream`, `build_call_env`, `ISOLATION_ARGS`, `ClaudeProcess` resolve; the two new files do not exist yet; no existing symbol is changed, so no dependent is unnamed. Simple plan: no (`remediate.py complexity`).
