# Summary: #719 The report skill's local page server serves the whole state folder

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/719
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`; security change, even though the bounded implementation estimate is under 16 hours)
- Effort estimate: 12 hours
- spec-route: brainstorm — Security changes are Complex under the rubric; the former restoration vehicle #720 is now closed as not planned, so settle the authorized delivery scope before design.

## What the issue asks for

Symptom: The archived local report server exposes private coordinator state files instead of serving only the generated report page.

The issue asks for isolated page-only serving, exact Host validation, no directory listing, regression tests, report-identity checks before listener reuse, no remote font requests, documented server lifetime and a recorded URL-token decision. Its eight acceptance conditions remain requirements, not demonstrated results. The skill and dedicated tests are absent from `origin/integration` at `6edf3355ef6b5769af343df9517d9745208374a4`, while the vulnerable code remains archived; no active server exposure was verified. The original delivery plan was a security amendment in #720's restore PR, but #720 was closed as not planned on 2026-12-02 and explicitly leaves #719's security finding unaffected; this claim is not permission to restore it.

The 12-hour estimate covers approximately 2 hours of threat-model/delivery decisions, 4 hours of request isolation and identity/copy handling, 2 hours of assets/lifetime documentation, and 4 hours of tests and independent validation. It excludes the larger restoration, report-entry writer, dashboard and other-host rollout. A new delivery decision may change the estimate; the token choice and older installed-copy exposure are Not known yet.

## Relevant files and systems (cheatsheet)

Paths below are repository-relative git-object paths, not claims that the files exist in the current working tree. Report-skill paths and the dedicated test file are absent on integration and retained at `archive/pr-684-agent-work-report`, peeled commit `d7d645dddd42e49a72a734f9c8b6952bcbcb4527`.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/agent-work-report/scripts/page.py` (archive) | `ensure_server()` starts whole-state generic HTTP serving and accepts any successful report-URL response; `main()` writes and copies the report; `open_tab()` reuses the report browser tab. |
| `src/superclaude/skills/agent-work-report/scripts/common.py` (archive) | Resolves `.dev/coordinator/`; defines port 8765, report URL and shared state helpers. |
| `src/superclaude/skills/agent-work-report/scripts/run.py` (archive) | Living-report refresh calls the page builder; an isolated served copy must remain current on this path too. |
| `src/superclaude/skills/agent-work-report/templates/report-template.html` (archive) | Has `overview-sha256` identity marker and remote Google Fonts links; marker alone is not authentication. |
| `src/superclaude/skills/agent-work-report/SKILL.md` (archive) | Opening instructions and state layout; server lifetime and stop procedure need explicit treatment. |
| `tests/skills/test_agent_work_report.py` (archive) | Removed dedicated tests; exact server-token searches find no existing server tests. Add rejection tests and identity/freshness checks only on authorized restored code. |
| `.dev/coordinator/` state and separate scratch copy | Do not serve settings, action logs, run data or entry files; a served scratch folder must contain only the report copy. |
| PR #684 / PR #700 | Original import/security deferral and subsequent removal. Removal did not repair archived or prove safety of installed copies. |
| Issue #720 | Former restore route, now closed as not planned. No automatic restore or closeout of #719 follows. |
| Issues #716 / #718 | Related report-entry/display context, not evidence that all coordinator/watcher/dashboard work depends on this isolated server fix. |
| Local clients, browser rebinding and optional URL token | Host rejection limits rebinding; identity markers do not authenticate another local account. Actual forwarding, live browser behavior and other-host copies remain unverified. |

## Analysis

- [Static security and architecture analysis](analysis/analyze-agent-work-report.md).
- [Accuracy check and per-claim evidence](accuracy-check.md).

The analysis used remote-ref/archive textual inspection because graph MCP lookup tools and Augment/auggie were unavailable. The optional graph CLI readiness check succeeded, but the index describes this working tree rather than archived source. No tests, server, browser exploit or installed-copy inspection ran. None of scout's four checked PR candidates fixes this server; scout's broader list is truncated and title-filtered, so it is not an exhaustive PR audit.
