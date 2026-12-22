# Codebase context (Wave 2A, quality_tier: fallback_1)

Source: hand analysis by issue-worker-t1 on 2026-12-22 with git, Grep and Read (codegraph does not index config or Markdown); re-read here for the pin-site lines. Full text: `.dev/issues/618/analysis/analyze-pyproject.md`.

## Pin sites (verified 2026-12-22 in this worktree)

| File | Lines | Content |
|---|---|---|
| `pyproject.toml` | 50-54 | comment "Pinned exactly..." and `"ruff==0.15.20"` in the `dev` extra |
| `.pre-commit-config.yaml` | 126-134 | comment says `rev` MUST equal the pyproject pin and names a missing `quick-check.yml`; `rev: v0.15.20`, hook `ruff-format`, `files: '^(src|tests)/'` |
| `.github/workflows/test.yml` | 96-106 | `uv pip install -e ".[dev]"`, then `ruff check src/ tests/` and `ruff format --check src/ tests/` |
| `Makefile` | 50, 55 | `uv run ruff check .` and `uv run ruff format .` |
| `CONTRIBUTING.md` | 39, 46 | lists `ruff check` only |
| `.github/workflows/README.md` | 20, 55-61 | documents the ruff commands |
| `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` | 355-356 | gates VG-3 (`make lint`) and VG-4 (`uv run ruff format --check src/ tests/`) |

No `.ruff-version` file exists. `which ruff` prints `/usr/local/bin/ruff` (0.17.7).

## Format check results (origin/integration, `--no-cache`)

| Ruff | Scope | Flagged |
|---|---|---|
| 0.17.7 | `src/ tests/` | 6 (all Markdown) |
| 0.17.7 | `.` | 7 (the 6 plus `repro/boundary_fork_repro.py`) |
| 0.15.20 | `src/ tests/` | 0 |
| 0.15.20 | `.` | 1 (`repro/boundary_fork_repro.py`) |

The six: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`.

## Existing pattern

`pyproject.toml:185-194` already has a `[tool.ruff.format] exclude` list (six frozen eval scorers, PR #1577); Markdown is deliberately not excluded here.
