# Review notes 1 and 3 of issue 1367 are not defects

Source: the "Summary" section of `./source.md` and the troubleshoot evidence it cites. Both notes are written down here with their reasons; neither needs an edit to the record or to `.markdownlint.json`.

## Note 1

Verdict: not a defect.
Reason: the assumption markers the note asks for are already in the record on rows A and B of both revisions; they were added by an earlier commit, before issue 1367 was opened, and row C needs none.
Evidence:
- Commit 29619e1b3 (the first draft of the record) holds no `ASSUMPTION:` marker; a case-insensitive search for "assum" in it finds only the ordinary word in risk row R-1.
- Commit 49f944d2e (pull request 1343, merged 2026-12-14, before issue 1367 opened) added `ASSUMPTION:` to rows A and B of both revisions.
- Record lines 43, 44, 172 and 173 carry those markers today (a search of the page for `ASSUMPTION` in this run lists exactly those four lines).
- Row C (record lines 45 and 174) needs none: each of its cells is labelled inference, cites F8 or F11, or is a paraphrase.

## Note 3

Verdict: not a defect.
Reason: the page's local bracket (a disable comment before the second revision block and an enable comment after it) is what lets a repeated set of headings pass the heading-uniqueness rule MD024, so the current page already works and `.markdownlint.json` stays as it is.
Evidence:
- The pinned linter (markdownlint-cli v0.38.0, `.pre-commit-config.yaml` lines 87 to 91) exits 0 on the current page (the Task 1 check log, `./artifacts/t1-checks.log` line 19).
- The same page with both comments removed exits 1 with MD024 on seven repeated headings (lines 162, 166, 182, 200, 210, 226 and 244 of that copy; the experiment is in `./artifacts/t4-checks.log`).
- A third revision block (a copy of the second block) placed outside the comments exits 1 with MD024 on the seven repeated headings of that block.
- The same third block placed between the disable comment (record line 132) and the enable comment (record line 263) exits 0.

## For the pull request body

Two of the four review notes need no change. Note 1 (assumption markers) is already met: commit 49f944d2e added `ASSUMPTION:` to rows A and B of both revisions before the issue was opened, and the markers are on record lines 43, 44, 172 and 173. Note 3 (markdownlint and a second revision block) is met by the page's own disable and enable comments, which the pinned linter v0.38.0 accepts, so neither the record nor `.markdownlint.json` changes. This paragraph is the text the submit step puts in the pull request description, and the ledger line for Task 4 cites the verdict and reason lines of this file.

## Follow-up (not a change here)

Follow-up, not a change here: CI does not run the Markdown linter; only the local pre-commit hook does (a search of `.github` for `markdownlint` and `pre-commit` finds nothing).
