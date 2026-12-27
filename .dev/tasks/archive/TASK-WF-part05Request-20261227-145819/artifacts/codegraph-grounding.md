# codegraph grounding

## Run state

index_state: stale
access: mcp
checked_at: 2026-12-27T14:58:00Z
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
graph:stale: index sync and reference resolution were pending, so this plan rests on Grep and Read.

## Resolved symbols

- `ftd/score.py`: `_object`, `_name`, `_marker`, `main`, `_score`, `_output` (all under `.dev/eval-workspaces/exp-find-then-disprove/`)
- `ftd/formats.py`: record format `ftd-check/1`
- Direct `superclaude` imports of the experiment: `ftd/casecheck.py:15` (`cli.review.handoff.safety`), `ftd/protect.py:9` (`cli.review.safety_route`)
- `src/superclaude/cli/review/decide/eval/`: `runner_supervisor.py`, `runner_env.py`, `evidence.py`, `proxy.py`; `src/superclaude/cli/pipeline/process.py`
- `proxy.py:36-38`: the packaged proxy is `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, which imports `models` (`:213`) from that folder
- Pattern only: `src/superclaude/cli/review/grader_eval/freeze.py`

## Dependents

- `_object`, `_name`, `_marker`: used only inside `ftd/score.py`; tests reach them through `score.main`.
