# Resolution of the independent review (`review.md`, verdict FAIL: 1 blocking, 6 medium, 5 note)

Fixed by the design's author on 11 Dec 2026, after the review. The reviewer did not see the fixes; a second review round was not run (one independent review was ordered). Edits are in `design.md`, `summary.md` and `issue-body.md`.

| Finding | What was done |
|---|---|
| B-1 (blocking): the page has no stage or commit line, so "the page is the single author" points at nothing; landing order unsupported | Section 3 rewritten: two authors, no line has two. The page owns the prep items it already holds (read: page lines 28 to 73); the skill owns the gates and two lines the page lacks (`git add` of the five paths, `git commit -m "chore(release): prepare X.Y.Z"`). RL's page edit (section 10, RL edit 3) now lists the lines to add (those two, plus two by-hand script lines) and one parity row that pins page equals skill (RL section 14's page-equals-script check is the precedent). Where prep ends is set by the skill's waves, so it works on today's page. A-3 and A-14 rewritten with the reason for the landing order. Section 0 idea 2, section 12 and section 13 row R-16 and the summary and the issue body follow |
| M-1: no path for a failed check after the merge | New row in the section 7 error table (no repair on a merged PR; fix on a fresh branch, merge, rerun with `--pr <fix PR>`), a test, and one sentence in the summary |
| M-2: the word `REVIEW` is not in the result | Wave 3, the routing table, the phase table and the walk-through now end at the `PREP_PR_OPEN pr=<n>` line with its `next:` text; `REVIEW` stays only as RL's word for its own stops |
| M-3: no guard against running on a role branch | New refusal token `role_branch` (fourteen tokens in all), tested after the PR states so a read-only rerun still works; section 4, section 9, section 17, the summary and the issue body updated |
| M-4: wrong issue number in step 1 | `<N>` is the issue for this release's prep, not the one-time feature issue |
| M-5: overstated saving of a mode | A-1 and the summary say 4 new files and 5 of the 10 edits |
| M-6: wrong precedent for the Skill tool | Cites `sc-brainstorm-protocol` and `sc-auggie-review-protocol` (both list `Skill`); records that no skill calls pr-submit through the tool today (UNVERIFIED window rule) |
| N-1: REFUSED row missing two tokens | Row lists all fourteen conditions |
| N-2: quote of the 1267 bullet | The replacement text keeps "on the tag" |
| N-3: allowed files vs components | The two test files are named in Components Affected; "six new, ten edited" added |
| N-4: what `dirty` counts | Defined: tracked changes outside the five paths and untracked files outside `.dev/` |
| N-5: PR D and PR A gloss | Glossed in summary section 7 and section 6 |
