# Summary: #572 Evaluate all rf-* and other agents: keep, refactor, simplify or remove

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/572
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — complex work across 54 agent files with breaking removals; hands off to `/sc:design`

## What the issue asks for

Record one disposition (keep, refactor, simplify or remove) for every agent file, with its reason and the command or skill that uses it, found by a search that includes skill `refs/` folders. Each removal goes through its own pull request and worktree off `integration`, is listed as a breaking change in the release notes, and is also removed from existing installs by the retire step.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/agents/` (54 files) | The agents to evaluate |
| `plugins/superclaude/agents/` | Mirror that must match |
| `src/superclaude/commands/reflect.md`, `spec-panel*.md`, `skills/sc-reflect-protocol/` | The remaining rf-* callers |
| `src/superclaude/templates/documents/`, `templates/workflow/`, `templates/modularization-template-review/` | Templates that still name rf-* agents |
| `src/superclaude/skills/sc-cli-eval-protocol/` | Now uses the three eval agents |
| `tests/unit/test_cli_install.py` | Installer list of agents (named in the 2026-11-24 comment) |
| Issues #571, #393, #536, #573 | Parent cleanup plan, retry adviser defect, PM agent text, documentation skill findings |

## Analysis

- [analyze-agents.md](analysis/analyze-agents.md)
