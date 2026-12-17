# Code analysis: agent-work-report security follow-up (#719)

## Scope and method

Followed the Discover → Scan → Evaluate → Recommend → Report flow of `/sc:analyze`, without a depth flag. Reviewed `origin/integration` commit `6edf3355ef6b5769af343df9517d9745208374a4` using `git show`, `git ls-tree`, `git grep` and path history. The target skill and dedicated tests are absent there, so the retained implementation was inspected read-only at `archive/pr-684-agent-work-report`, peeled commit `d7d645dddd42e49a72a734f9c8b6952bcbcb4527`. Archived behavior is not described as an active server on integration.

Codegraph: index_state=fresh, checked_at=2026-12-04T05:34:49Z; degraded: graph:unlisted

Access: cli; worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator. The CLI status and version check succeeded (1.6.2), but graph MCP lookup tools and Augment/auggie tools were not available to this worker. Used textual inspection instead; the local-worktree index would not establish remote-ref or archived behavior anyway. No source was changed, server started, tests run, browser exploit attempted, or installed copy inspected.

## Discover

- Python scripts: archived `scripts/page.py` renders HTML, copies it to shared state, starts the detached HTTP server, and opens/reloads an Orca tab.
- Archived `scripts/common.py` resolves the repository and `.dev/coordinator/` state folder and defines the report port/address.
- Archived `scripts/run.py` refreshes the living report and calls `page.main(cur)`; isolation must preserve fresh content on this path as well as ordinary generation.
- Archived `templates/report-template.html` includes the page identity marker and three external font links.
- Archived `SKILL.md` documents opening the server but not a complete stop procedure. Archived `tests/skills/test_agent_work_report.py` has no matches for `ensure_server`, `http.server`, or `8765`.
- Integration path history ends in PR #700's removal, after PR #684's import. No restoration appears in this target-path history.

## Evaluate: prioritized findings

| Severity | Finding | Evidence and impact |
|---|---|---|
| Medium, conditional on running archived/restored code | Whole state folder is the HTTP document root, with no application Host/path/token restriction. | Archived `page.py`, `ensure_server()`, starts generic `http.server` with `--directory state_dir()` and loopback binding. `common.py`, `state_dir()`, returns the coordinator state folder. That folder includes settings, action history and run data, not just the rendered page. The Codex finding and Clay's deferred-fix reply are confirmed in PR #684 comments 4637549094 and 4637552079. |
| Medium, conditional | A foreign successful response is accepted as server identity. | `ensure_server()` closes any successful `urlopen(REPORT_URL)` response and returns without reading its body. The claim “anything that answers” is too broad: HTTP errors take the exception/start path. A page marker is identity evidence, not access control. |
| Low | Page assets contact a third party. | Archived HTML references Google Fonts. This fails the issue's explicit no-third-party-request acceptance requirement. No network observation was performed. |
| Medium process risk | Restoration is no longer planned, so the issue's assumed delivery vehicle is stale. | #720 is CLOSED as not planned. Its 2026-12-02 owner-recorded comment explicitly says the skill stays archived and that #719's security finding is unaffected. A security amendment cannot simply be launched as an already-approved restore. |
| Test/documentation gap | Rejection behavior, identity checks and lifetime lack issue-specific evidence. | Archived dedicated tests have none of the three server search tokens. Startup detaches the server; the cited opening instructions do not describe stopping it. No acceptance point is claimed to pass on restored code. |

## Quality, architecture and performance

The narrow change crosses rendering/copy freshness, request handling, listener probing, assets, documentation and tests, but does not require building a dashboard or report-entry writer. The existing shared renderer is the right place to keep an isolated served copy current for both daily and living refreshes. Do not point a generic file server back at the full state tree. No measured performance problem was found or benchmarked; the correctness and exposure boundary are the main concerns.

## Recommendations and validation roadmap

1. Settle the delivery route before implementation: #720 was closed, not authorized by this claim. Keep #719's security requirements for any future use; do not infer permission to restore or close it.
2. If implementation is authorized, serve only an isolated copy of `report.html`, reject state-file and folder requests, disable listings, and require the exact expected Host. Keep the rendered copy fresh through both generation paths. Do not imply Host validation authenticates another local account.
3. Probe for the report's own marker before reuse and fail safely on a foreign successful listener without killing an unrelated process. Record the separate URL-token decision and its impact on tab reuse.
4. Drop remote fonts or package local assets, and document server ownership/lifetime and stopping it.
5. At minimum test state-file rejection (both named files), folder/listing rejection and wrong-Host rejection. Also cover valid page access, fresh content after regeneration/refresh, a foreign successful listener, identity validation, and chosen lifetime/token behavior. Observe a page load for third-party requests. Run restored tests in the normal suite only after restoration is authorized.

## Limits and metrics

Static analysis only; no live confidentiality breach established. Coder forwarding, actual browser DNS-rebinding support, older installed copies, local listeners and the separate IronFlow copy remain Not known yet. No numerical coverage or runtime-performance measurement was made. Scout's merged-PR search reached 200 and retained only four report-title candidates; all four changed-file lists were checked and none changes this server. This is not an exhaustive review of every merged or unlinked PR.
