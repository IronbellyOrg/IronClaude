# Summary: #1057 [FEATURE] Add Ready status to Watcher trigger list

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1057
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — complex always goes to brainstorm and then `/sc:design`; it also reverses the documented "Ready triggers nothing" decision and interacts with the Implement re-arm rules.

## What the issue asks for

Make the issue watcher claim an approved, assigned, labelled issue whose Project Status is Ready, with no `--stage`, so that `/sc:recommend` and its next-steps chain decide the work. Pipeline Full runs the chain without pushing; Full Submit also pushes and submits the PR. The accuracy check found the body out of date: Implement (#891, PRs #944 and #946) already exists on integration, Ready is already a source Status for Implement, and the design says Ready triggers nothing, so the change reverses a documented decision and needs a new no-stage prompt form.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/predicates.py` | `ALLOWED_STATUSES` (line 321), `IMPLEMENT_SOURCE_STATUSES` (line 337), `implement_source_check`, `implement_mover_check` |
| `src/superclaude/cli/issue_watch/launch.py` | `PROMPT_PATTERN`, `STAGE_OF_STATUS`, `build_claim_prompt`; no-stage form needed |
| `src/superclaude/cli/issue_watch/cycle.py` | Seen-Status recording, `_implement_gate`, re-arm, `_revalidate`, launch |
| `src/superclaude/cli/issue_watch/github.py` | Project `Pipeline` and `Status` field reads |
| `src/superclaude/cli/issue_watch/complete.py` | End-Status table keyed by the five allowed Statuses; no Ready entry |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `templates/launch-prompt.md` | No-stage path through `/sc:recommend`; optional `--stage` in the launch prompt |
| `docs/designs/issue-watcher-status-pipelines.md`, `docs/designs/issue-watcher.md` | State "Ready triggers nothing"; section 14 describes Implement |
| `tests/issue_watch/`, `tests/skills/test_issue_protocol.py` | Pin current Ready behaviour; need new cases |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1057/analysis/analyze-issue-watch.md`
