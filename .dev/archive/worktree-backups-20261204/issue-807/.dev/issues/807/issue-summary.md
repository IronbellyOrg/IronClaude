# Summary: #807 [FEATURE] Coordinator C26: Build process for the coordinator pull requests and the local end-to-end gate

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/807
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 1 hours
- spec-route: design — Simple, with a stated acceptance criterion (the template has the ledger line)

## What the issue asks for

After the 2026-12-03 owner ruling, the issue asks for one checklist line in the pull request template: "Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable". When that line is in `.github/PULL_REQUEST_TEMPLATE.md`, the issue is done. Everything else in the original text was dropped or moved to #782 and #785.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `.github/PULL_REQUEST_TEMPLATE.md` | The one file to change: add the ledger line under the Checklist (for example under "Code Quality" or "Git Workflow") |
| `src/superclaude/core/HOW-WE-WORK.md` | Level 3 routing rule that the line reminds authors of (`/sc:workflow` then `/sc:implement`) |
| `tests/` | Check whether any test pins the template text (grep for `PULL_REQUEST_TEMPLATE`) and update it if so |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
