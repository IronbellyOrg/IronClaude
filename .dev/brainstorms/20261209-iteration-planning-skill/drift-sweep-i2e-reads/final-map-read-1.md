sha256 of the file the reader was given: 24e95e6c3559d62b17d40d78a3d0210b3081f68cbba8024cee0b2c447301ec51
reader prompt: ./artifacts/reader-prompts/final-map-read-1.md

Result: no A (text states something wrong) and no O (text omits a condition the code enforces) after reading every row against the code. Five N notes follow.

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. MAP-12 row: "every other assigned login stays only with a ruled removal or a start check". Code `mapcheck.py:262-266` raises the problem when a login is in neither `removes` nor `checks`. A login with a ruled removal is being removed, so "stays only with a ruled removal" reads oddly. The test itself is stated correctly.
2. Line 6: "the MAP checks over the map and the two owner-facing texts". Code `iterplan.py:1679-1687` reads every `overview/*.md` file found on disk, plus `PLAN.md`. "Two texts" means `PLAN.md` and the overviews. The overview set is whatever files exist, not only current owners.
3. Line 18: "refuses (exit 1, nothing written) when a bare number is still left in the text". Code: `planrecord.finish` ends in `render.check_text` (`planrecord.py:108`, `render.py:129-134`), which also refuses a leftover wide dash. The Stops paragraph (line 73) names the wide dash, so the doc as a whole is right.
4. MAP-20 row: "followed at once by its zone label". Code `mapcheck.py:425` starts the label pattern with `\s*`, so any whitespace between the stamp and the label is accepted.
5. Line 12: dependents counted from edges "that point to it from a story of the plan". Code `workmap.py:464-466` has no `from != to` filter, so a self-edge also adds to `unblocks`. The wording is literally true, and MAP-4 already says a self-edge fails.

## What held (shortened)

`build map` lines 3 and 5 (wave 6 gate, files written, nothing written on problems, stale overview removed); `check map` line 6 (missing map exit 1, byte comparison with no file times, the message "plan/map.json is older than the run's files: run build map again", `iterplan.py:1659-1677`); lanes and start lines (lines 10 to 14); tasks and merge proposals (line 11, `workmap.py:310-345`, `config.py:430-439`); story order and write intents (lines 12 and 13, `workmap.py:103-113`, `464-466`, `410-452`); map contents and counts (lines 15 and 16); rendering and MAP-2 (lines 18 and 20); failure reporting (line 22, `mapcheck.py:627-636`); MAP-1 to MAP-26 rows, including MAP-13 and MAP-14 (`shared_scope=set()`, `people_access` values write, read, none or unknown at `intake.py:410-450`, and the `live` verb has no reference to `facts.json`); the rulings section (line 57) against `vocabulary.json`, `rulings.py` and `workmap.py:665-667`; Stops (lines 63 to 73).

## Not verified

- `templates/build/overview.md` not read (the strings `planrecord.overview_text` writes were checked).
- Internals of `links.check_slices` (MAP-15), `cards.py`, `themes.py`, `gh.py`, `data/tsv-schemas.json` not read.
- What `live.py` writes beyond a grep for `facts.json` and `write_facts` (found nothing).
- "Gate G8" is only cross-referenced in `SKILL.md`; no code enforces the label.
- The regex behaviour was not run.
- Crash paths outside the check runner (for example `StopIteration` from `workmap.repo_of` during `build map`) not reviewed.
