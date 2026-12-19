# Analyze report: issue watcher (architecture, quick)

Command: `/sc:analyze src/superclaude --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a717/3/analyze`
Effective scope: `src/superclaude/cli/issue_watch/` (15 Python files, 6,965 lines). The command was started with the wider path `src/superclaude`; all reads and graph calls were narrowed to the watcher package, the area of issues 815, 816 and 817.
Codegraph: index_state=fresh, checked_at=2026-11-24T21:02:58Z; degraded: none

## Layout

`cycle.py` (1,544 lines) holds the poll cycle, `status_report` and `slo_numbers`; `github.py` (1,158) holds every `gh` argv builder, typed read and `CallBudget`; `record.py` the store; `audit.py` the audit line builders and the only audit writer (`AuditLog.append`); `runner.py` the env-less subprocess runner; `cli.py` the click verbs (`once`, `status`, `check-config`, `reset`, `run-all`).

## Findings (architecture)

| # | Severity | Finding | Evidence |
|---|---|---|---|
| 1 | Medium | The audit log has a writer and no reader; `status_report` takes `audit` and ignores it, and `slo_numbers` has no production caller. Issues 816 and 820 and 814 each need the same reader. | `cycle.py:1400-1422`, `cycle.py:1497`, `audit.py:125-143` |
| 2 | Low | The poll never sets an environment for its children, so a credential in the process environment reaches `gh` and Orca alike. A narrow token (issue 815) would be inherited by launched sessions if Orca passes it on (UNVERIFIED). | `runner.py:67-110` |
| 3 | Low | `CallBudget` counts calls made, not calls avoided; a conditional-read scheme (issue 817) needs a second counter. | `github.py:530-560` |
| 4 | Low | The 900 s health age equals three 5-minute cycles in a constant, not derived from the cron interval; a configurable interval (issue 811) breaks it. | `cycle.py:45`, `cycle.py:1465` |

## Recommendation

Build one audit reader and one status extension together, so the status schema changes once (plan stage S12 is an unconfirmed reference after PR 729), then use it for issues 814, 816 and 820. Keep 815 and 817 behind their triggers.

Nothing in the source was changed.
