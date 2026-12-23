# Open items O2, O8 and O12 (read-only checks of Task 7, run 2026-12-22)

All reads are GET requests through `scripts/precedent_lookup.py` (`Reader`, `_run`) or `gh repo list`; nothing was written to GitHub. The script prints counts only.

## O8: scan time against the 60 second line and the 120 second limit

- Repository `IronbellyOrg/IronClaude` (335 issues closed as completed): `find` read the comment pages in 72 calls and **39.1 seconds** of wall time (`{"status": "scanned", ... "calls": 72, "elapsed": 39.1}`) with 0 marked comments; that run read only the comment pages, because the scan reads the closed-issue list only when a candidate entry exists. A second measurement that read both lists in full took 40.9 seconds for the comment pages and 17.1 seconds for the closed-issue pages (87 calls, **57.9 seconds** in all). The per-entry reads of the pull request and the timeline are in neither figure. One run is not a stable figure.
- The first design read every comment with one `--paginate` request: it took 27.6 seconds in one run and hit the 30 second per-request limit in the next (`unavailable`, `time_limit`). The code therefore reads each list one page of 100 rows per request (`read_pages`), so a long list can no longer hit the per-request limit, and only the 120 second total can end a scan.
- Against the 60 second line: under it (39.1 and 57.9 seconds), so no `since` cursor is added now. It is close: a follow-up for a cursor is recorded as a condition, not built: add the cursor when a measured full scan passes 60 seconds. Against the 120 second limit: under it; over it every run would be `unavailable` and create and claim would take the ordinary route.

## O2: does the Coder repository have its own closed precedent

- `gh repo list IronbellyOrg` shows `Coder` (private). A read-only pass over `IronbellyOrg/Coder` found **0 comments that hold the precedent marker** and 110 issues closed as completed (21 calls, 15.1 seconds). So no precedent comment exists there yet; the writer of this plan has not run on that repository. The repository of this plan, `IronbellyOrg/IronClaude`, also holds 0 marked comments.

## O12: is the repository limited to collaborators

- `repos/IronbellyOrg/IronClaude/interaction-limits` answers `collaborators_only` (exit 0). This agrees with the owner's standing note of 2026-12-22 that interactions are limited to collaborators until 2027-06-22. The trust filter of the reader still checks every comment author itself, and does not rely on this limit.
