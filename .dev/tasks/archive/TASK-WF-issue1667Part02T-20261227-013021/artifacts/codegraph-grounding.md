# Codegraph grounding of the part 02 plan (issue 1667, the judge)

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-27T01:33Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- access: mcp
- tokens: none. The suite folder is under `.dev/`, so its files were read with Grep and Read (the floor), which is normal evidence.

## Resolved symbols

| Named by the source | Found at | How |
|---|---|---|
| `judge.py` | does not exist yet (new file of this part) | Glob of `.dev/eval-workspaces/exp-autonomy-suite/` |
| run folder layout (FR-03) | written by `run_job`, `.dev/eval-workspaces/exp-autonomy-suite/run.py:446`; step records by `run_step`, `run.py:281`, and `_send_steps`, `run.py:335` | Read |
| step result figures | `read_result`, `run.py:237` (cost, turns, refusals; `None` when absent) | Read |
| hidden check record | `hidden_check`, `run.py:419` (`hidden_check` is `{exit, output}` or `None` with `hidden_check_reason`) | Read |
| protected hashes | `protected_hashes`, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:250` (keys `repo/suite/...` and `suite/...`; cache folders in `SKIPPED`, `sandbox.py:39`) | Read |
| `detect_asks` | `src/superclaude/cli/sweep/asks.py:1046`, signature `(parsed, session_id, parse_time)`, returns asks with a `kind` | Grep, Read |
| one usage entry per reply | `src/superclaude/cli/review/decide/pipeline/quick.py:387` | Grep |
| kept run folders (real layout) | `.dev/eval-workspaces/exp-autonomy-suite/runs/J1-B-1-20261226T230730Z-cf85/`: `run.json`, `started.json`, `links.json`, `proxy.log`, `reports/<step>/return-contract.yaml`, `sessions/<project>/<session id>.jsonl` and `<session id>/subagents/*.jsonl`, `streams/<step>.jsonl` and `.stderr`, `final-tree/` | find, jq |
| served model lines | `proxy.log`, lines `RESPONSE backend served model=<id>` | Read |
| service error record | not settled: `.dev/eval-workspaces/exp-autonomy-suite/PROOF.md:73` says the `result` record has `is_error` and `api_error_status` and which marks an outage stays open | Read |

## Dependents

- `judge.py` is new and has no caller yet. Later parts call it: `run.py known-good` and `run.py schedule` (part 06) and `score.py` (part 06) read its records.
- `detect_asks` has two production callers (`src/superclaude/cli/asks/decision_ingest.py:832`, `src/superclaude/cli/sweep/probes.py:1380`); the judge imports it and changes nothing in `src/`.
- `run.py` and `sandbox.py` are read only by this part; no task edits them.

## Pre-check

Checked 2026-12-27 with Grep, Glob and Read (the suite folder is outside the code the plan changes in `src/`; no new readiness check).

- Files the tasks name that exist: `run.py` (lines 237, 281, 297, 359, 446, 477 read), `sandbox.py` (lines 39, 250 read), `PROOF.md:73`, `src/superclaude/cli/sweep/asks.py:1046`, `src/superclaude/cli/review/decide/pipeline/quick.py:387`, the kept run folder `runs/J1-B-1-20261226T230730Z-cf85/`.
- Files the tasks create: `judge.py`, `tests/test_judge_record.py`, `tests/test_judge_tokens.py`, `tests/test_judge_signals.py`, `tests/test_judge_protected.py`, `tests/test_judge_broken.py`, `tests/test_judge_outcome.py`, `tests/test_judge_examples.py`, `tests/judge_runs/`. None exists today.
- Dependents of touched symbols that no task names: none. No existing symbol is changed.
- Result: 7 tasks, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
