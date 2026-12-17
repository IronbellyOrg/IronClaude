# Analysis report: src/superclaude/cli/issue_pipeline (architecture, quick)

Codegraph: index_state=fresh, checked_at=2026-11-24T21:03:12Z; degraded: none (one `codegraph_files` lookup used; quick depth)

Target: `src/superclaude/cli/issue_pipeline` on master `f2894fc44` (origin/master, 2026-11-24). Run for issues #791, #792, #793 (items C10, C11, C12 of umbrella #716). Static reading only; nothing was executed or modified.

## Metrics

- 10 Python files, 2122 lines (`cli.py` 489, `approval_record.py` 416, `complete.py` 431, `stage_predicates.py` 301, `reads.py` 182, `plan_hash.py` 90, `brief.py` 80, `release.py` 66, `approval_line.py` 62, `__init__.py` 5).
- One click group `issue_pipeline_group` with 11 verbs (`cli.py:62-409`): plan-hash, check-approval, init, adopt-create, adopt-mark, record-create, record-show, record-mark, release-worker, complete, stage-status.
- No coordinator verb group (`superclaude coordinator`), no `refuse(argv)` function, no `/sc:coordinator` command and no `sc-coordinator-protocol` skill exist under `src/superclaude` (searched `ls skills commands`, `grep -rn 'sc:coordinator' src`).

## Findings

| # | Severity | Finding | Evidence |
|---|---|---|---|
| 1 | Medium | The only code that validates a worker's completion payload is the closed three-line result-file reader (`outcome`, `artifacts`, `pull_request`). No code validates the `worker_done` message or `return-contract.yaml`. | `complete.py:144-168`, outcome agreement check `complete.py:364-366`; `grep worker_contract_version src tests` finds only docs and tests of text (`tests/skills/test_worker_contract.py`, `tests/sweep/conftest.py`) |
| 2 | Medium | The coordinator is a prompt-driven session governed by `WORKER-CONTRACT.md`; the package holds the helpers it would call (adopt, record, complete, stage-status) but nothing that watches workers or sends check-ins. | `cli.py:109-409`; `WORKER-CONTRACT.md:96-181` (liveness rules written as prose and tables) |
| 3 | Low | Liveness states S0-S11, the L0-L5 ladder, the nudge text and the typed-copy text already exist as contract text with a text-pinning test. | `WORKER-CONTRACT.md:117-130, 149-166`; `tests/skills/test_worker_contract.py:~200-235` |
| 4 | Low | The restart rule is stated two ways: restart allowed with a budget (`WORKER-CONTRACT.md:155, 158`) and never relaunch a dead worker by itself (`WORKER-CONTRACT.md:303`). | read on master, same file |
| 5 | Low | `complete.py` is the sole GitHub writer besides `repo_init.py` and is coordinator-only by contract; no worker path imports it. | `complete.py:1-12` |

## Architecture notes

- Layering is clean: `cli.py` depends on `approval_record`, `stage_predicates`, `reads`, `complete`; `complete.py` imports only `issue_watch.predicates` and `issue_watch.runner` (`complete.py:38-45`). New check-in or validator code can sit beside `complete.py` without new cross-package imports.
- Any future `worker_done` or contract validator should build on the existing YAML reader `read_contract` (`sweep/probes.py:781`) for `return-contract.yaml` and keep `_read_summary` (`complete.py:144`) for the three-line result file, rather than add a third parser.

## Recommendations

1. Decide the single restart rule before writing any playbook (finding 4).
2. Keep one source for liveness states: point a playbook at `WORKER-CONTRACT.md` instead of copying the table (finding 3).
3. Add the required-field check for `return-contract.yaml` on the existing `read_contract` in `src/superclaude/cli/sweep/probes.py:781` (finding 1); keep `complete.py` for the three-line result file.
