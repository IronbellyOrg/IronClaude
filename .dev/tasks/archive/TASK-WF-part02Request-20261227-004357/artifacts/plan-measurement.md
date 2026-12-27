# Measurements made while the plan was written (issue 1671, part 02)

Taken 2026-12-26 23:50 UTC on branch `ironbelly/issue-1671-p02` at 1062006aea. Read-only commands; nothing was changed.

## The live prompt lines

- `git hash-object src/superclaude/skills/sc-implement-protocol/refs/qa.md`: e6a4bb847ceb7fcf44c636348cb3d657cfaa9db3
- Line 321 and line 352 of that file are each exactly three backticks (the code fence).
- sha256 of lines 322 to 351 (`sed -n '322,351p' <file> | sha256sum`): d811706b86357603ac213d28538b898467cc7f5bd8cd2c86c79f08a1f06fdb50
- None of the 30 lines ends in a space (`grep -c ' $'` gives 0).
- `.pre-commit-config.yaml` has a `trailing-whitespace` fixer (line 9) and an `end-of-file-fixer` (line 17); a file without trailing spaces that ends with one newline is left alone by both. `ruff-format` covers `^(src|tests)/` only (line 134).

## Saved real review files

Source: the finding lines (lines that start with `F` and a digit) of all 760 files `.dev/tasks/done/*/artifacts/retries/T*/review-*.md`: 2,417 lines.

| What | Count |
|---|---|
| Lines with a `chk=` key | 1,416 |
| `chk=` as four letters with commas (`y,n,n,n`) | 1,324 |
| `chk=` with names and `=` (`amiss=y,false=n,harm=n,constraint=n`) | 37 |
| `chk=` with names and `:` (`amiss:y,false:n,harm:n,constraint:n`) | 33 |
| `chk=` as four letters without commas (`ynnn`) | 12 |
| `chk=` four letters with commas, followed directly by other text (`(anchor`, `:`) | 10 |
| Lines without `chk=` | 1,001 |
| of those, status lines (`F1.1 resolved`, `F1.1 open`, `F1.1: resolved`) | about 905 |
| Lines of the comma form whose `anchor=` value starts with a double quote | 621 |
| Lines of the comma form whose `anchor=` value holds ` | `, ` ; ` or `" and "` (a sign of two anchors in one value) | 7 |
| Lines of the comma form with two or more `y` | 78 |

Criterion marks (lines that start with `T<id>.AC<k>`): the word after the id is `met` 1,615 times, `unmet` 205 times, another word 7 times.

Three files read as examples of the forms:

- `.dev/tasks/done/TASK-WF-acceptTheIssuePi-20261219-202122/artifacts/retries/T2/review-1.md`: one mark per line; an unmet mark ends in `findings=F1.1,F1.2`; a citation with the `T2.AC3@` prefix; a quoted anchor; the parent's four keys `sev=`, `trigger=`, `first=`, `origin=`, the last two after `fix=` and before the `: ` that starts the text.
- `.dev/tasks/done/TASK-WF-buildI2BRequest-20261215-031052/artifacts/retries/T11/review-1.md`: three marks on one line, separated by `; `; a mark without any citation (`T11.AC1 met except the F1.1 sentence`); an anchor of the form `path:line-line`.
- `.dev/tasks/done/TASK-WF-adoptRoundFix-20261222-230137/artifacts/retries/T2/review-1.md`: a citation of the form `path:line-line`; a quoted `covers=` value after `fix=`.

These files are what the parent session saved, with its four keys added; a reviewer's own reply has no `sev=`, `trigger=`, `first=` or `origin=`.

## Carried over

These measurements were taken for the first plan of this request (package `TASK-WF-part02Request-20261226-234903`) and are carried unchanged into the rebuilt plan; the live file, the folder and the branch head did not change in between (the review's input snapshot was recomputed without drift on 2026-12-27).
