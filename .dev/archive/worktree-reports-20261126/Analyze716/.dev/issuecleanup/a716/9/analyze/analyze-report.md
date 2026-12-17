# /sc:analyze report: src/superclaude/cli (architecture, quick)

Run for issues #806, #807, #808 (items C25, C26, C27 of umbrella #716). Master `f2894fc44`, 2026-11-24.

Scope note: the issues' area (the coordinator skill, its templates, its escalation verb, its build process) does not exist on master, so no narrower source path covers it. `src/superclaude/cli` was used as the nearest existing area (watcher, sweep, observe, issue_pipeline, pr_submit neighbours); CI and Makefile were read for C26.

## Findings (architecture)

1. [info] No coordinator package, skill, command or `superclaude coordinator` verb group exists (`ls src/superclaude/skills`, `ls src/superclaude/commands`: no match). All three items extend unbuilt stages S13 to S15 (`SPEC.md:497-499`).
2. [info] Reusable pattern for C25: `tests/skills/test_issue_protocol.py:146-158` two-way inventory of refs, templates, scripts; `:283-287` files-table row test.
3. [info] C26: CI already runs `ruff check src/ tests/`, `ruff format --check src/ tests/`, `make verify-deps`, `make lint-architecture` (`.github/workflows/test.yml:100-135`); Contract 3 workflow exists (`.github/workflows/contract3-generator-constraint-lint.yml`).
4. [info] C27: no code on master marks an Orca workspace unread; the Orca CLI offers `worktree set --unread`. No notice sender in `src/`.
5. [low] `Makefile:48-50` `make lint` differs from CI's lint (whole repo `ruff check .` plus lint-architecture vs `src/ tests/`); relevant to C26 wording only.

Codegraph: index_state=fresh, checked_at=2026-11-24T21:07:11Z; degraded: none (graph rows were not needed; Grep and Read were the floor)
