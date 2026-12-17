sha256 of the file the reader was given: 37654ca58e6ace25b9d66c37d09e31e4f1ac582a6ae86d789e750fb9abf601fb (SKILL.md); 92aa3c375f113afad7eb5e3ca37a92e2416553f1a024a67a310994213f26e42d (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-12.md

**Result: I found no disagreement of type A or O in the 19 rows or their JSON entries.** Three wording notes follow. I compared all 19 SKILL.md rows with their `error-codes.json` entries cell by cell (code, wave, when, effect, exit), and they are identical.

## Disagreements (A and O)

None.

## Notes (N)

- **N1.** `E-ITER-NOT-A-PERSON-SESSION`, exit cell `none` (JSON `null`).
  - The row says "the command stops; no result block", and that holds. The driver never raises the code: it only appears in `NO_BLOCK` at `closeout.py:42`.
  - If the code is passed as `status --stop E-ITER-NOT-A-PERSON-SESSION`, the driver returns "stopped" with exit 2 and the message "this stop prints no result block" (`iterplan.py:2507-2512`).
  - So a literal reader of the exit column gets "none" where that one call exits 2.
  - The table's own definition of "none" is outside the region I was told to read.
- **N2.** `E-ITER-GH-AUTH`: the row says "no token scope is checked". The behaviour matches that, because the check is only `gh auth status` succeeding (`gh.py:353-358`, `intake.py:53-59`). The code's own message string says "or lacks a scope this skill needs" (`intake.py:57`). That is a code-message wording issue, not a defect in the text.
- **N3.** `E-ITER-WRITER`, `E-ITER-REPO-REFUSED` and `E-ITER-GH-READ` each have a parenthetical "inside an `apply` row it is journaled `failed`". The real rule is wider: `Applier.execute` journals any `GhError` or `SnapshotError` raised in a row as `failed` (`apply.py:395-402`). The text states only the narrower case and does not claim it is the whole rule, so nothing is wrong. At wave 11 the `WRITER` login case is also a verb-level stop before any row runs (`apply.py:86`, `intake.read_writer`). That is consistent with the row's "0, 11 / stop / 4".

## What held (compared and equal)

All 19 rows (NOT-A-PERSON-SESSION, RUN-NOT-FOUND, USAGE, CONFIG-MISSING, CONFIG-INVALID, GH-AUTH, WRITER, REPO-REFUSED, REPO-UNREADABLE, REPO-RENAMED, PROJECT-FIELD, NO-ITERATION, ROLE-UNRESOLVED, NO-REVIEW-ENGINE, RUN-LOCKED, GH-READ, RULING-INVALID, SNAPSHOT-COUNT, OVERWRITE-REFUSED) matched the code in every cause, wave and exit, at the sites listed in the reader's full report. Specifically confirmed in this round: `E-ITER-OVERWRITE-REFUSED` "An amend that changes at least one top-level key moves the config baseline, and one that changes none leaves it (`intake.py:681-705`, `state.py:708-713`)", the JSON/table equality of all 19 entries, and the raise-site sets of RUN-NOT-FOUND, USAGE, CONFIG-INVALID, REPO-REFUSED, GH-READ and SNAPSHOT-COUNT.

## What I did not read or verify

- "No verb reaches either guard with user input" (`gh.py:108`, `branches.py:86`). I checked the roles and gh arguments I saw, which come from validated config and internal strings, but I did not trace every caller of `Gh.read`.
- I did not read `apply.py` lines 200-360, including `dry_run`.
- I did not read `snapshot.py` lines 1-100 or 340 onward.
- I did not read `tables.py` or `keys.py` beyond the exception classes.
- `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `writeplan.py`, `brief.py`, `themes.py`, `links.py`, `cards.py`, `render.py`, `planrecord.py`, `review.py` and `journal.py` were only grep-checked for raises of the 19 codes. None raise them.
- `src/superclaude/cli/review/ledger.py` has no `E-ITER-` code and is unrelated to these 19 rows.
- I did not read the exit-code paragraph above the table, which is outside the assigned region.

(The reader's per-row "what held" list is condensed in this saved copy; the disagreements, notes and the not-read list are verbatim.)
