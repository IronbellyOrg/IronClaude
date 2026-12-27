# Codegraph grounding (plan package TASK-WF-buildPart04OfThe-20261226-105550)

## Run state

- index_state: stale (the status call of 2026-12-26T10:56Z says "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)")
- checked_at: 2026-12-26T10:56:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- access: mcp (status tool answered)
- token: graph:stale. No graph lookup was used. Every row below comes from Grep and Read.

## Resolved symbols

All found by Grep, the cited ranges Read on 2026-12-26.

| Name | Where | Read |
|---|---|---|
| `ClaudeProcess` with `build_command`, `build_env`, `start`, `wait`, `terminate` | `src/superclaude/cli/pipeline/process.py` lines 72 to 350 | whole range; `build_env` copies the parent environment (168 to 183); `start` opens the output files and sets its own process group (199 to 213); `wait` returns 124 at the time limit (286 to 302); `terminate` signals the process group (304 to 349) |
| `build_call_env`, `InputGuard`, `redact`, `run_order`, `atomic_write`, `secret_values`, `settings_file`, `read_settings_env`, `resolve_upstream`, `gateway_credentials`, `GATEWAY_ENV_NAMES`, `ISOLATION_ARGS` | `src/superclaude/cli/review/decide/eval/runner_env.py` | lines 45 to 75, 181 to 260, 300 to 407: all twelve names exist; `gateway_credentials` returns only names the parent lacks (319 to 323); the name test of line 69 does not match `ANTHROPIC_CUSTOM_HEADERS` |
| `cases.export`, `cases.load`, `cases.inputs`, `cases.git`, `cases.save`, `cases.ROOT` | `.dev/eval-workspaces/exp-subtract-first/cases.py` | lines 102 to 215 |
| `size.added_lines`, `size.match`, `size.figures` | `.dev/eval-workspaces/exp-subtract-first/size.py` | lines 55 to 95: whole-path patterns; folder comparison with `--no-index` |
| `counter.LINE`, `counter.fields` | `.dev/eval-workspaces/exp-subtract-first/counter.py` | lines 12 to 37 |
| `score.plan_values`, `score.planned_cases`, `score.checked`, `score.KINDS`, `score.run_row` | `.dev/eval-workspaces/exp-subtract-first/score.py` | lines 57 to 101 and 278 to 293: a valid line needs four whole token kinds |
| `run.scored`, `run.HERE`, `run.SEED`, `run.PAST`, `run.main` | `.dev/eval-workspaces/exp-subtract-first/run.py` | lines 20 to 35, 172 to 199, 244 to 269 |
| the adviser rules and the brief layout | `src/superclaude/skills/sc-implement-protocol/refs/retry.md` | lines 88 to 97 and 119 to 137 |
| result record fields `usage`, `modelUsage`, `duration_ms`, `subtype`, `is_error` | three saved transcripts named in the review report | read with a script: the GPT transcript's reply records name `gpt-6.1-sol` while its `modelUsage` key is the launch name; the Claude transcript's `modelUsage` holds two entries and its `usage` covers only the first |
| the criteria layouts of the 14 planned cases | `cases.inputs` on the real `frozen/cases.json` | read with a script: plain bullets (10 cases, 6 of them with a note line), lines `T<n>.AC<k>: ...` (2 cases), lines `T<n>.AC<k> - ...` (1 case); every second review holds at least one line with `sev=blocking`; two cases have no attempt diff of attempt 2 |

## Dependents

- `run.py` is imported by `tests/test_cases.py`, `tests/test_counter.py` and `tests/test_score.py` of the same folder (Grep `import run`); `run.main(["--help"])` and `run.main(["chances", ...])` are called there. Tasks 5 and 6 add two commands to `main` and change no existing one.
- `PLAN.md` is read by `score.plan_values` and by the two tests `test_the_real_plan_file_...` of `tests/test_score.py`; Task 1 names both as criteria.
- `sides.py`, the prompts and the passages are new: no dependents.
- Nothing under `src/` changes, so no caller there is touched.

## Pre-check

- Every existing file the tasks name is on disk: `PLAN.md`, `run.py`, `cases.py`, `size.py`, `counter.py`, `score.py`, `frozen/cases.json`, `frozen/snapshots.json`, `tests/test_score.py`, the part file, the specification, the design, `retry.md`, `process.py`, `runner_env.py`.
- Every reused name resolves (table above): 12 of 12 in `runner_env.py`, the class in `process.py`, and the names of the five local modules.
- Not on disk yet, by design: `sides.py`, `tests/test_sides.py`, `prompts/`, `frozen/passages/`, `frozen/goals/` (part 06), `frozen/manifest.json` (part 07).
- Dependents no task names: none found.
- Count: 15 files checked, 15 found; 0 unresolved names.
