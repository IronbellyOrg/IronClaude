# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T02:41:22Z (the one readiness check of this workflow run; this regenerated package reuses it)
- worktree_root: the checkout that holds this package
- projectPath: the same checkout
- access: mcp
- tokens: none for the readiness check. Markdown is not indexed, so every Markdown lookup below used Grep and Read (the floor, normal evidence). The lookups for this regenerated plan were Grep and Read only.

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| Standing order O1 | `src/superclaude/core/WORKER-CONTRACT.md:336` (bullet starting `- 2026-12-03 (O1):`) | Read |
| Restatement of the order in rule WC-17 | `src/superclaude/core/WORKER-CONTRACT.md:68` (`after a plan passed review on disk (standing order O1)`) | Grep, Read |
| Relay must quote the person's words | `src/superclaude/core/WORKER-CONTRACT.md:61` and `:63` | Read |
| "The coordinator owns the review loop" | `src/superclaude/core/WORKER-CONTRACT.md:545` (`passes the report of a PASS as --plan-review`); no test pins that phrase (Grep in `tests/`, 0 hits) | Grep, Read |
| Plan approval step | `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md:5-8` | Read |
| Planned plan-check command | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:62-63`, `refs/chain.md:6`, `refs/plan-approval.md:6`; no code (Grep for `plan-check` in `src/`, `docs/`, `plugins/` finds only these three files; two unrelated test files use the Python name `plan_check` for CI steps) | Grep |
| Command registration pattern | `src/superclaude/cli/main.py:608-610` (`coordinator_standing_group`); roster `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py` (entry at line 38, the only test that lists `"coordinator-standing"` as a roster member) | Read, Grep |
| Finding a git top level in package code | `src/superclaude/cli/evidence/cli.py:71` | Grep |
| Review result format | `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 9.1: `input_sha256.tasklist` (line 817), `evidence_validator_ran` (line 832), `finding_counts` (line 853) | Grep |
| YAML reader | `pyproject.toml:38` (`pyyaml>=6.0`) | Grep |
| Unattended build review check | function `gate` at `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:358`; rule at `src/superclaude/skills/sc-implement-protocol/refs/unattended.md:44` | Read |
| Order wording pins | `tests/skills/test_worker_contract.py:5484-5497` (`STANDING_ORDERS`, limit at line 5493), `tests/skills/test_coordinator_protocol.py:531` and `:556-559`, `tests/skills/test_implement_unattended.py:811` (opening words, left unchanged) | Read |
| Restatement of the order in docs | `docs/designs/issue-watcher-chain-map.md:141` (row WRK-04) | Read |

## Dependents

- Phrase `passed review on disk`: `WORKER-CONTRACT.md:68` and `:336`, `sc-coordinator-protocol/SKILL.md:62`, `tests/skills/test_coordinator_protocol.py:557`, `tests/skills/test_implement_unattended.py:811`, `docs/designs/issue-watcher-chain-map.md:141`.
- Phrase `reads the passing result for the plan`: `WORKER-CONTRACT.md:336`, `tests/skills/test_worker_contract.py:5493`, `docs/designs/issue-watcher-chain-map.md:141`.
- Phrase `read that passing result itself`: `refs/plan-approval.md:8`, `tests/skills/test_coordinator_protocol.py:531`.
- No file under `plugins/` holds `(O1)` or `standing order O1` (Grep, 0 hits), so no plugin copy needs the wording change.
- `gate` (`unattended_report.py:358`): one caller, `main` in the same file. This plan does not change it.

## Pre-check

- Wave 3 gate (full): passed. 5 tasks, 4 phases, tasks numbered 1 to 5, every dependency names a lower task, every task has acceptance criteria, no checkbox or numbered line, the criteria id sits only on `Covers:` lines (3), four `Start state:` opt-out bullets on the tasks that add a command or change text an agent reads.
- Files named by tasks that exist today: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `refs/plan-approval.md`, `refs/chain.md`, `docs/designs/issue-watcher-chain-map.md`, `src/superclaude/cli/main.py`, `src/superclaude/cli/evidence/cli.py`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`, `refs/unattended.md`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_implement_unattended.py`, `tests/cli/test_cli_registration.py`, `pyproject.toml`.
- Files a task creates: `src/superclaude/cli/coordinator.py`, `tests/cli/test_coordinator_plan_check.py` (Task 2).
- Dependents of touched text that no task names: none found (Grep; an empty answer is not proof of absence).
- Count: 15 existing files confirmed, 2 new, 0 unresolved.
