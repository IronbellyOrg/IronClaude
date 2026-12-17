# Post-pin cited paths (Task 7, issue 1081)

This is a check by an agent. It is not the confirmation of a person, and nothing in it says a person has confirmed anything. The rows are in `./post-pin-paths.tsv` (40 data rows, tab-separated, header row first).

## What was read, and when

- Run on 2026-12-11 (about 04:05Z to 04:30Z), in the checkout `/home/coder/workspaces/worktrees/IronClaude/issue-1081`, with read-only `git log`, `git show`, `git grep`, `git diff` and file reads only. No `gh` command of any kind was run. The document was not edited.
- Range: pin 2 `6cc2e8291258e25d6fce531a72137ee8a7b0002e` to tip `0a1a8f8dece935a2d071914b24cad916824b8c7f`.
- The 40 paths and their commit counts come from the bullet "Cited paths changed after pin 2, UNVERIFIED" of `### Not fully re-read`. For each path, `git log --format=%h <pin 2>..<tip> -- <path>` printed exactly the count and the abbreviated hashes (same order) that the bullet lists: 40 of 40 paths agree, 108 commit-path pairs in all.
- Citations were found by a search of the whole document, outside the register rows too, for the full path and, where the file name is not shared with another cited path, for the short name followed by `:line`. Short names that are ambiguous (`cli.py`, `claim.md`, `SKILL.md`, `issue.md`, `brief.py`, `HOW-WE-WORK.md`, `README.md`, `CLAUDE.md`, `result.md`, `settle.md`, `chains.md`, `probes.py`, `report.py`, `sweep.md`, `test_cli.py`) were not assigned to a path; where a frozen line cites one by short name I read it in context. Document line numbers in this file are those of the document in this checkout when the run was made (after the Task 4 edits); identify a line by its first words if the numbers have moved.
- Rule used for the decision: `cited text unchanged` when the cited lines or claims still hold at the tip, or the diff does not touch them (a moved line number, or a changed neighbouring clause, is not a change); `changed` when the post-pin change alters what the citation was used to prove, or when a quoted value or sentence no longer holds. Dated statements ("at pin 2", "between pin 1 and pin 2 prints nothing") stay true as dated and were not marked `changed` for that reason alone.

## Counts per decision (40 rows)

| Decision | Rows |
|---|---|
| `cited text unchanged` | 31 |
| `changed` | 9 |
| `not read` | 0 |
| Total | 40 |

## `changed` rows and the entries they affect

1. `docs/designs/issue-closeout-coordinator-route.md` (4 commits): gap 11 entry, K-5, rows S-260, S-262, S-265, S-266. The design was revised after pin 2 (notice keyed on the saved number, wait for amendment A5, "cleanup pending" mark, longer status line 3). The quoted line 3 and the line numbers quoted from it moved or gained text; the merge-check rule the entry relies on still holds. Feeds item H3.
2. `docs/designs/issue-watcher-setup.md` (8 commits): gap 13 entry (quotes `:234` "6 launches" and `:366` reason table "6 launches"; both now say 50), frozen G13.c2 row (cites `:234`), gap 15 entry (`:558` "alert sink not chosen / status does not read the audit log" replaced by the built rule), gap 18 entry (`:5`, `:266`, `:582` reworded). The frozen G15.c2 row cites `:565` (the hand duty); that text is unchanged (now `:626`). Feeds H1 and H2.
3. `docs/designs/issue-watcher.md` (5 commits): gap 13 entry (quotes `:823` "day cap | 6 per rolling 24 h"; now 50), gap 18 entry (`:33` sentence about the owner-run live test reworded; the quoted opening words still match), FU-4 row now "built". Feeds H1 and H2.
4. `src/superclaude/cli/issue_pipeline/brief.py` (1 commit): gap 9 entry (quotes the docstring `:4-7`, now longer; `_governed` rewritten). The frozen gap 9 state line (doc line 1201, "the head goes into every level none row at `brief.py:109`") still holds in substance (now `:174`).
5. `src/superclaude/cli/issue_watch/cycle.py` (3 commits): `DAY_CAP = 50` at `:36` (frozen gap 13 coverage line, G13.c2 row and state line say "still `DAY_CAP = 6` at pin 2", dated), and `status_report` now reads the audit tail (the gap 8 entry quotes the docstring `:1416-1418` "audit ... not read"; the gap 8 and gap 15 trigger lists "status_report starts reading the audit log" and "#816 gets a pull request" have fired). Feeds H1 and H2.
6. `src/superclaude/commands/worktrees.md` (1 commit): line 17 no longer says "for a person only"; gap 11 entry, row S-166, frozen G11.c2 row. Feeds H3.
7. `src/superclaude/core/HOW-WE-WORK.md` (1 commit): line 365 gains "(the coordinator may, after the person's yes)"; row S-168 and the gap 11 entry (G11.c2 "routing guide describes the manual route"). Feeds H3.
8. `src/superclaude/core/WORKER-CONTRACT.md` (7 commits): the Post-merge finish duty (saved number and notice, merge check, not-done result, other results, cleanup) now stands after the Completion bullet; the Never bullet (`:359`) gained an exception and two prohibitions (gap 18 entry quotes it); the gap 11 entry and frozen gap 11 lines say nothing is built. The WC-9 `index.lock` sentence and a Secrets line in the brief layout also changed (not cited). Feeds H3.
9. `tests/issue_watch/test_cycle.py` (3 commits): the day-cap tests cited at `:3143-:3156` / `:3145` (row S-189, gap 13 entry, sub-claim record) now use 50, not 6. Feeds H1.

## `not read` rows

None. Parts not read inside `cited text unchanged` rows are listed next.

## What was NOT checked

- No diff was longer than the 800-line limit (the longest is 671 lines of `git log -p`). Diffs 1 to 31 were read in full. For the test files (rows 32 to 40) only the hunks around the cited line ranges, the first and last hunks and all hunk headers were read; the appended tests were not read: `test_cycle.py` +434 lines at pin-2 line 6099 (streak and shadow tests), `test_brief.py` +211 lines, `test_cli.py` +214 and four small hunks, `test_worker_contract.py` +283 lines at pin-2 line 4270 and the index.lock tests, `test_issue_protocol.py` +102 and +11 lines. `test_audit_reader.py` and `test_shadow_acceptance.py` are new files (not in pin 2); their bodies were not read, the document cites them only in a pull request's file list (S-268).
- The pull requests behind the commits were not mapped and none was read or credited (Task 8 reads them). `gh` was not used.
- Blame was not re-run; statements of the form "line N was written by PR X at pin 2" were treated as dated.
- Ambiguous short-name citations (see above) were not assigned to a path; frozen lines that cite such a name were read in context only where they bear on a changed hunk.
- Whether the code works, or whether any test passes, was not checked; nothing was run.
- The verdict words of every frozen line are the owner's. The held items below are facts for the owner and propose no wording.

## Held items (frozen lines reached by a post-pin change)

Written in `./owner-hold.md`, section 6, and nowhere in the document:

- H1: gap 13 (coverage line, G13.c2 row, state line): the cap raised to 50 is built at the tip (rows 2, 3, 5, 9 above).
- H2: gaps 8 and 15 (the lines that treat #816 as `planned-scheduled`, and the alert that "status does not read the audit log"): the reader and the three-bad-cycles alert are built at the tip (rows 2, 3, 5 above).
- H3: gap 11 (coverage line, G11.c1 to c3 rows, state line): the post-merge finish route is written into the contract, the worktrees command and the routing guide, and pinned by tests, and stays dormant until amendment A5 (rows 1, 5 to 8 above).

Frozen lines read and found NOT affected: gap 3 and gap 5 rows citing `worker-brief.txt`, `status-pipelines.md`, `launch-prompt.md`, `claim.md:133`; the G10.c3 row (`issue.md`, `claim.md`, `launch-prompt.md`); the gap 9 state line (`brief.py`, `test_brief.py:345`); the G15.c2 row (`issue-watcher-setup.md:565`); the G13.c3 row (`slo_numbers` still has no caller in `src`; definition now at `cycle.py:1809`).
