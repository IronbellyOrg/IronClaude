## Accuracy check for #807

**Verdict:** current

Checked against `origin/integration` at d06928211, and the pull requests merged since the issue was opened (194, list truncated: no). The body was rewritten on 2026-12-03 by the owner ruling, so it already reflects today's state.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Add one checklist line to `.github/PULL_REQUEST_TEMPLATE.md`: 'Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable'" | still true (not built) | `.github/PULL_REQUEST_TEMPLATE.md` at d06928211 has no line containing "ledger" |
| 2 | "planning and building through `/sc:workflow` then `/sc:implement` ... is already the routing rule" | still true | `src/superclaude/core/HOW-WE-WORK.md` level 3 routing row |
| 3 | S12-F18: CI runs `ruff format --check src/ tests/` and `make verify-deps` | still true | `.github/workflows/test.yml` (dropped item, recorded as covered) |
| 4 | S12-F20: `contract3-generator-constraint-lint.yml` requires the Generator-Constraint section | still true | `.github/workflows/contract3-generator-constraint-lint.yml` |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| none found | the template still lacks the ledger line | `.github/PULL_REQUEST_TEMPLATE.md` | none: the line is still to be added |

<!-- sc:issue:accuracy-check -->
