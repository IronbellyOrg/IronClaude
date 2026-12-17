# Codebase context for the iteration ClickUp skill (Wave 2A, quality_tier: primary)

Source: `mcp__litellm__augment_code-augment_code_search` on `IronbellyOrg/IronClaude` branch `integration` (pushed code only), plus Grep of `src/superclaude` in the working tree for the word ClickUp.

## Where ClickUp already appears in IronClaude

Grep of `src/superclaude` finds the word in only these files: `skills/sc-issue-protocol/scripts/clickup_claim.py`, `skills/sc-issue-protocol/refs/claim.md`, `refs/create.md`, `SKILL.md`, `templates/claim-comment.md`, `commands/issue.md`, the agents `issue-estimator`, `issue-worker-t1`, `issue-worker-t2`, `issue-worker-t3`, and `skills/sc-closeout-protocol/PROVENANCE.md`. Nothing else writes to ClickUp. There is no ClickUp code in the planning skill design, the issue watcher or the coordinator.

## The one existing ClickUp script: `sc-issue-protocol/scripts/clickup_claim.py`

(Read through the search result; its path and facts are from `integration`.)

- Standard library only (`urllib`). Called by `/sc:issue --claim` in Wave 3 as `clickup_claim.py --issue-url <url> --issue-number <N> --repo <owner/repo>`; the skill writes its stdout to `.dev/issues/<N>/clickup.json`.
- Configuration by environment only: `CLICKUP_API_TOKEN` (required; the person's own personal token `pk_...`; sent only in the `Authorization` header; never printed, logged or written to disk), `CLICKUP_WORKSPACE_ID` (required), `CLICKUP_LIST_IDS` (optional, comma separated, sent as `list_ids[]`), `CLICKUP_MAX_PAGES` (optional page cap, default 20; a bad value is ignored).
- ClickUp API v2 calls it relies on: `GET /api/v2/user` (reads `user.id`); `GET /api/v2/team/{team_id}/task` with `page` (starts at 0), `subtasks=true`, `include_markdown_description=true`, optional `list_ids[]`, at most 100 tasks per page, **closed tasks excluded by default**; `PUT /api/v2/task/{task_id}` with `{"assignees": {"add": [<user id>]}}`.
- It matches a task to a GitHub issue by two rules: `github_link` (the issue URL in the task) then `title_number`; zero matches give `not_found`; more than one gives `ambiguous` with the candidate list; one match already assigned gives `already_assigned`.
- Its output is one JSON object on stdout and always exit 0 except for bad arguments (exit 2): statuses `skipped` (no token or no workspace), `not_found`, `ambiguous`, `already_assigned`, `assigned`, `error` with reason `auth` (HTTP 401 or 403), `rate_limited` (HTTP 429: wait `Retry-After` once, retry once, then give up), `page_cap` (the cap stopped the search before an empty page, so "exactly one match" cannot be proven and nothing is assigned), or a short reason. It catches every other exception and prints no traceback so the token cannot leak.
- Tests: `tests/skills/test_clickup_claim.py`.
- Every ClickUp outcome of `/sc:issue --claim` except an argument error is non-fatal to the claim (SKILL.md line 105).

## What this means for the new skill

- A kept, tested pattern for ClickUp calls exists: stdlib only, environment-only configuration, token only in a header, one JSON object out, closed statuses, one retry on HTTP 429, no traceback. The new skill's scripts should follow it and may share a helper, rather than copy the throwaway Iteration 4 push script (which wrote its receipt in a `finally` block and refused to run if a receipt existed).
- The same environment names are in use: `CLICKUP_API_TOKEN`, `CLICKUP_WORKSPACE_ID`, `CLICKUP_LIST_IDS`. The Iteration 4 push used a list id (`901715162567`) and a workspace id (`14226392`).
- Listing tasks for a rollover review must ask for closed tasks too (the claim script's listing leaves them out by default), and must page until an empty page, or fail closed at the cap as `clickup_claim.py` does.
- The claim script already writes `assignees.add` on an existing task; the new skill's reassignment needs `assignees.add` and `assignees.rem` on `PUT /task/{id}`, which has not been exercised in the repository.
- No hook, watcher or coordinator rule reads ClickUp (confirmed by the planning design's `release-pieces.md` row 22), so a ClickUp write cannot change what the issue infrastructure does.
