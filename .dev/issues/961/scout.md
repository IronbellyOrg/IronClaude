# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #961
- url: https://github.com/IronbellyOrg/IronClaude/issues/961
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-30T23:05:10Z

The current login commented on 2026-12-17: "no this issuenwas closed and is irrelevant". GitHub nevertheless returns OPEN. Earlier marked claim and accuracy-check comments were authored by swill-ib, not the current login.

### Merged pull requests since creation

- Result truncated at the 200 limit: yes (200 returned; older results omitted). Individual PR file lists can also be capped, so absence of a path is not conclusive.
- Relevant results shown below, not an exhaustive list of the 200 returned. The date-inclusive search starts 2026-11-30.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| [#1255](https://github.com/IronbellyOrg/IronClaude/pull/1255) | State the review rule the new rulesets enforce | 2026-12-08T20:13:43Z | `.github/PULL_REQUEST_TEMPLATE.md`, `docs/developer-guide/contributing-code.md`, others |
| [#1202](https://github.com/IronbellyOrg/IronClaude/pull/1202) | Raise the default Review Repair rounds | 2026-12-04T08:06:51Z | `src/superclaude/commands/pr-submit.md`, `src/superclaude/pr_submit/fsm.py`, protocol and tests |
| [#1175](https://github.com/IronbellyOrg/IronClaude/pull/1175) | Add ledger checklist line | 2026-12-03T22:39:32Z | `.github/PULL_REQUEST_TEMPLATE.md` |

The previous accuracy-check comment identifies #1032 and #1044 as issue-template changes and #1337 is identified in the 2026-12-16 relevancy comment as a PR-template change. Those older PRs were not independently confirmed by this capped result; see the default-branch commits below.

### Commits on the default branch since creation

The log is long; the rows below select directly relevant paths. `origin/integration` was fetched before the log.

| Commit | Changed files |
|---|---|
| `f10fd8e80` | `.github/PULL_REQUEST_TEMPLATE.md` (launch-context and real-host checklist lines) |
| `eadb8e215` | `.github/PULL_REQUEST_TEMPLATE.md` (review rule) |
| `453f8592b` | `.github/PULL_REQUEST_TEMPLATE.md` (ledger checklist line) |
| `387846836` | `src/superclaude/commands/pr-submit.md`, `src/superclaude/pr_submit/fsm.py`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and references |
| `1a22ee509` | `src/superclaude/commands/pr-submit.md`, `src/superclaude/pr_submit/fsm.py`, PR-submit protocol and scripts |
| `3621637cc` | `src/superclaude/pr_submit/fsm.py`, PR-submit protocol, issue launch template |
| `2852873e4` | `src/superclaude/commands/pr-submit.md`, PR-submit state machine, loop guard and protocol |
| `351522d70`, `d5a99a088` | `src/superclaude/core/ISSUE-TIERS.md`, issue-protocol templates |
| `24a944a5b`, `c5857de52` | `docs/reference/complexity-framework.md` |

### First guesses

- Complexity: medium: The requested research compares several template variants against multiple real pull requests and requires a reviewable recommendation.
- Type: feature: The request proposes an improved reviewer-facing template rather than reporting a specific software failure.
