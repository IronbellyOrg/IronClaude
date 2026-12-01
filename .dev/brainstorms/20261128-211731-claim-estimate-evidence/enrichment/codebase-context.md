# Codebase enrichment (quality_tier: primary; Augment code search on `integration`, two queries, plus one read-only `gh` count)

## Claim estimate surfaces (confirmed by search and by the issue analysis)

- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:61-74` Wave 4: worker writes the summary and effort; rubric (simple up to 4 h in one area, medium 4-16 h, complex over 16 h or more than one subsystem or security or data migration). Effort "always recorded in hours".
- `templates/issue-summary.md:8-9` holds `Complexity:` and `Effort estimate: <hours> hours` (single number, no per-piece lines).
- `templates/claim-comment.md:10-11`, `templates/next-steps.md` print the same number.
- `templates/issue-feature-complex.md:66-67` (create mode) has its own `Effort Estimate (hours)` and `Complexity` lines (a second place that estimates).
- `refs/create.md:36` maps create depth to Complexity.
- Past finished claims keep their summaries: for example `.dev/issues/644/issue-summary.md` (Complexity simple, 0.1 hours). `.dev/issues/*/` is a local record of every claim made from a checkout and is the likeliest source of "estimate at claim time" for a back-test.

## Where time can be reconstructed (leads, not confirmed sources)

- Session transcripts (JSONL, per-line `timestamp`, `tool_use` and `tool_result` pairs). Existing, already-written parsers: `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py` (pairs tool_use start with tool_result end) and `session-hbcover.py` (first user message, assistant tool uses, `worker_done`).
- `src/superclaude/skills/ccsession-tag/ccsession` already reads transcript birth and modify times (`get_btime`, `get_mtime`) to list sessions: a session's first and last timestamps are cheap to get.
- Orca worker `worker_done` heartbeat records (observed in `session-hbcover.py`); swarm `worker_done` events with `elapsed_ms` (`src/superclaude/cli/swarm/dispatch.py:~309-331`) are a different system (swarm), not issue work.
- Issue watcher audit and cycle records (`src/superclaude/cli/issue_watch/audit.py`, `cycle.py:~1523-1544`): `approved_at`, `launched`, `claimed` events; the module already computes approval-to-launch p95 (a precedent for percentiles in this codebase).
- `src/superclaude/pr_submit/models.py`: PR monitor event log (`RUN_STARTED`, `PR_CREATED`, ...) gives start and end of the pull request phase.
- `.dev/tasks/done/<pkg>/progress.md` and artifacts timestamps: per-plan start and finish (evidence for implementation time, not planning time).

## Sample size, read from GitHub today (`gh issue list --state closed --limit 1000`)

- 191 closed issues in IronbellyOrg/IronClaude, created between 2026-01-28 and 2026-11-26. Close reasons: 109 completed, 81 not planned, 1 duplicate. 143 issues are open.
- Issue type on closed issues: 45 Feature, 13 Bug, 3 Task, 3 Test, 127 with no type. So at most about 64 closed issues carry a type and fewer carry the Complexity field (the field and the claim flow are recent, mid-November 2026).
- Consequence: a per-complexity distribution is thin by construction. Complex work in particular will have a handful of samples. The claim summaries in `.dev/issues/` and the claim comments are the larger source of "estimated hours", and the merged pull requests (88 merged since 2026-11-22 alone) are the larger source of "actual elapsed".

## Not examined

- Whether the Complexity issue field is filled on closed issues (needs `gh api graphql` or the field endpoint; not run).
- Whether transcripts older than a few weeks still exist on disk (retention of saved conversations was not checked; UNVERIFIED).
- Codegraph was unavailable (server disconnected); Augment and `gh` were the only tools used.
