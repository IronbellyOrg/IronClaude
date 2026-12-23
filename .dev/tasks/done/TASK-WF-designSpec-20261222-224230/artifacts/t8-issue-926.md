# Open item O4: the derived path on issue 926 (Task 8, read-only run of 2026-12-23)

Run: `find_precedent(reader, "like #926", None)` of `scripts/precedent_lookup.py` against `IronbellyOrg/IronClaude` with the real `gh` (read-only GETs and `pr view`; nothing was written to GitHub). The script printed counts only.

Outcome:

- Issue 926 has **no note** (0 marked comments), so the derived path ran.
- The issue is closed as completed, and the timeline holds exactly one merged pull request that closes it: **#947** (found through the `cross-referenced` events and confirmed by that pull request's `closingIssuesReferences`).
- The derived entry: 14 files, 6 of them tests, 0 deleted paths, `files_truncated` false, `closed_at` 2026-11-30, `kind` `uncategorized`, `mode` `unknown` (so no flag would be filled from it).
- Cost of the read: 12 calls, 10.9 seconds.

So O4 holds for issue 926: the derived path finds exactly one closing pull request (947), as the design expected. The 926 entry is derived only; nothing was posted.
