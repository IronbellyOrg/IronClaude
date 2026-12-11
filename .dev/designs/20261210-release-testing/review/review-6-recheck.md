# Review 6: recheck of the fixes to review 5 (settings, assignees, group testing explanation)

Reviewer: independent, read-only. Date: 2026-12-11.
Subject: `git diff HEAD` of design.md and summary.md in this folder, after the fixes to review-5-settings.md (F1 to F9 and the Notes).

## Scope checked

Text read in full: design.md sections 0, 1, 2, D3.2 and D3.3 (for the `check` and resume rules), D4.1 to D4.6, section 12 items 14 to 16, section 13, section 15 rows 35 to 37, section 16 rows 20 to 24 and its heading, section 17 and section 21; summary.md in full (2c, 2d, 5, 6, 8, 9).

Code and live state read on 11 Dec 2026 (read-only):
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`: module docstring, `parse_args` and `validate` (lines 285 to 321), `Report.state` and `Report.lines` (238 to 255), `load_watcher_settings` (371 to 407), `resolve_project` (600 to 632), `sync_project` (780 to 870), `prepare` and `main` (880 to 926), `MAX_CALLS` (line 64); `refs/prepare.md:16` (how the helper is launched); `tests/skills/test_issue_prepare.py` (46 test functions).
- GitHub and machine: `gh api graphql` for the Projects linked to IronbellyOrg/IronClaude (one, number 2); `~/.config/superclaude/` (only `issue-watch.d/`, no `issue-watch-defaults.json`; `issue-watch.d/IronClaude.json` names Project `PVT_kwDODPJUp84Bo16j`).
- Greps: dashes and the two branch words in both files; stale-phrase searches (settings file, one option, one flag, ask again, ASSIGNEES confirmed).

Method for step 1: I traced the three runs from the text alone, without the helper or the scripts (none are built).

## Findings

None Blocking. Five Medium weaknesses are listed under "Follow-up candidates". No Blocking finding: nothing in them changes a named decision, a required behaviour, an acceptance check or a quoted number the deliverable rests on, and none loses or exposes data.

## Verified OK

### Step 1: F1 and F2 are fixed. Three runs traced

(a) First run, no parent, team file present. Wave 1 calls `propose --commit X --team F` (D4.6 step 1): the D4.2 lookup (title, candidate marker, author equals the running login) finds no parent, so `propose` runs `promote.sh check` (a refusal stops before anyone is asked), reads the team file (`TEAM ok`), prints one `ASSIGN` line per row, and the session asks the one question. The owner's answer becomes the `<row> <login|->` file. `open --commit X --assignees F` (D4.2, "None found") runs `check` again, requires the file (`no_assignees` otherwise), checks every login against the collaborators with push permission (D4.6, last bullet; `assignee_refused`), creates the parent, runs the settings pass on it and prints `PARENT <P> X=<X> state=new`; a failed set prints `UNSET parent ...` and exits 1. One unambiguous behaviour. The owner is asked once. The only second question is the stated one: a login that is not a collaborator, naming only that login (D4.6 "The question"). A failed set cannot be skipped: it exits 1 and the run stops.

(b) Resumed run after the promotion pull request merged (check line 3 would print `REFUSE already_on_staging`). `propose` finds the open parent first (D4.6 step 1), sees the confirmed block, prints `ASSIGNEES confirmed P=<n>` and stops with no check and no question. `open` finds the parent, `--commit` absent or the same, runs the settings pass and prints `state=open`; it runs no `check` on that branch. `promote.sh run` goes straight to the verify step when the PR is merged (D3.3). `rows` runs no check and reads its assignee table from the parent. So the refusal is never reached on a resume, and `ASSIGNEES confirmed` is reached. This fixes F2. A `--commit` for another sha reaches `open` and gets `candidate_open`. Nothing asks the owner twice; D4.6, D4.2, section 21 and summary 2c ("also after the promotion has merged") agree.

(c) Rerun after a failed set on the parent. The parent exists with its lock marker and its assignee block (the block is written into the body at creation). The rerun: `propose` prints `ASSIGNEES confirmed`; `open` takes the "One found" branch, which now runs the settings pass of D4.5 on the parent first (the helper reads first and writes only the difference), exits 1 with `UNSET` if it still fails, and prints `state=open` only after the pass is clean. This fixes F1. A failed set cannot be skipped silently: D4.2 (both branches), D4.3 (rows: the pass visits every row, then exit 1, the `ROWS` line carries `unset=<d>`), D4.5 (reads the helper's lines and not its exit code), section 2 (Wave 2), section 21 and summary 2c ("A rerun also finishes the settings of the parent") all say a failed set is a stop.

### Step 2: F3 to F9 and the Notes

- F3 fixed. D4.5 now says the Project is the repository's one linked Project (number 2) and lists the three real unresolved cases (none linked, several with no tie-break, a config naming another Project); section 16 row 24 and summary question 24 say the same, and no text says a machine without the watcher's file cannot file. Matches `resolve_project` (`no_project`, `project_ambiguous`, `project_mismatch`) and the live read (`totalCount` 1, number 2, title "Ironclaude - Development").
- F4 fixed. D4.6 last bullet: `open --assignees` checks every login against `gh api repos/<R>/collaborators --paginate` before it creates the parent; the helper's refusal is the second line. Section 0 counts `assignee_refused` as a refusal of `open`, which is now true.
- F5 fixed. D4.5 states that `main` returns 0 whenever the issue was read and that `file-tests.sh` turns every `not set:` line, and a last line other than `prepare: complete`, into `UNSET` and exit 1; one test feeds it a fake helper output. Checked against `Report.lines()` (the last line is always `prepare: <complete|partial|failed>`; a refused write prints `not set: ...`) and `main` (`return 0 if report.issue_read else 1`, line 926). An old installed copy exits 2 (argparse) and prints no `prepare:` line, so it also becomes an `UNSET`.
- F6 fixed. Section 17 and summary 2c now say the "near 100 of 100" guess holds only for Simple and Medium issues, that about 20 issues (every `GnnC` row, every `human` row, the parent) are expected to use the 19-heading complex template and lose points, and that capping Complexity at Medium removes the loss.
- F7 fixed. `propose` step 1 uses the D4.2 lookup with the author test.
- F8 fixed. The call line now has `--no-label` (and `--assignee <login>` or `--no-assign`), and the Labels read-back makes the presence of the trigger label an `UNSET label`.
- F9 acknowledged, not changed (the review said follow-up only). Section 17 states that sub-issue auto-add was observed only on issues that are not sub-issues, and that a miss is now a stop.
- Notes applied: design.md:48 now shows both flags and says the one question comes before filing; D4.3 says "up to 3 reads"; D4.4 uses the full heading `Components Affected (from /sc:analyze)`; the `human` row is named "the one allowed empty setting" in the Assignee cell; `areas[].owner` is mapped through `people[].id` to `login`; the helper is found at `~/.claude/skills/sc-issue-protocol/scripts/` first, then the project `.claude/skills/` copy, and an older copy exits 2; summary 9 still points to section 17.

Consistency checks that passed:
- Counts: 6 new helper flags (`--assignee`, `--no-assign`, `--no-label`, `--complexity`, `--priority`, `--iteration current`) in D4.5, section 12 item 14, section 21 and summary 2c; about 160 lines, about 20 tests, cap 20 raised to 30 everywhere; 10 script subcommands (3 + 3 + 4); 2 command flags in section 0, section 2 and D4.6; 12 added questions (13 to 24) in the section 16 heading; questions 20 to 24 carry the same topic and answer in design section 16 and summary section 8; section 15 rows 35 to 37 and section 12 items 14 to 16 cross-reference correctly; summary says "three scripts of about 650 lines", the same as section 0.
- D4.5 table against D4.6, section 21 and summary 2c: type, parent link, assignee, labels, Priority, Complexity, Project, Status, Iteration and body agree on value, setter and failure meaning; the parent differs only where stated.
- Greps: the em dash and en dash count is 0 in design.md and 0 in summary.md; `grep -nE '\b(integration|master)\b'` prints nothing for both.

### Step 3: new statements checked against the code

- The helper call line: `--membership-reads 3` is inside the accepted range 1 to 3 (`validate`, line 317); `--status backlog` is a key of `STATUS_WORDS`; `--out <file>` is a file path (`write_out` writes the file and creates its parent; `refs/prepare.md:16` uses `<D>/prepare.json`); `--repo` and `--issue` are the required flags. The six new flags are new by design (an old copy rejects them with exit 2, as the text says).
- `main` returns 0 whenever the issue was read: true (line 926).
- One linked Project and `resolve_project` picks it without a file: true (`len(ids) == 1`, lines 622 to 623; live read confirms one). The defaults file only breaks a tie among several; the watcher config can only cause `project_mismatch`. On this machine `issue-watch.d/IronClaude.json` names the same Project id, so no mismatch.
- `--status backlog` writes only when Status is empty or already Backlog (`current not in (None, "Backlog")` gives `not set`), as D4.5 says.
- 930 lines, 46 test functions, `MAX_CALLS = 20`: confirmed.

## Follow-up candidates (Medium)

1. **A stale count of command options.** design.md:33 (section 1 file table, the command row) still says "usage, one option" and design.md:411 (section 14, row "Flag `--commit`") says "no other choice is a flag". Sections 0, 2 and D4.6 give two flags (`--commit`, `--team`). Fix the two words so the command file is not written with one option.
2. **The settings call has no launcher.** D4.5 writes the call as `issue_prepare.py --repo ...`. The existing skill launches it as `uv run --no-project python "<skill base>/scripts/issue_prepare.py" ...` (`refs/prepare.md:16`), and the user and repo rule is UV only (never `python script.py`). Write the launcher into D4.5 so `file-tests.sh` does not call `python3 ...` or rely on the shebang.
3. **The fixes to F1 and F2 have no named regression test.** Section 13 item 3 lists `open` cases (`state=open`, `state=new`, `candidate_open`, a foreign author) and `rows` cases (`FILED`, `EXISTS`, `orphan`, the expansion), and section 12 item 16 lists the `propose` team-file cases. None names: `propose` with an open parent holding the block prints `ASSIGNEES confirmed` and runs no `check` (including when `check` would print `already_on_staging`); `open` on an existing parent whose first set failed runs the pass again and exits 1 on an `UNSET`; `rows` exit 1 with `unset=<d>`; a fake helper with `not set:` or `prepare: partial` or exit 2. D4.5 mentions only the one parse test. These are the two defects the last review found, so add them to section 13 or item 16.
4. **A parent without the confirmed block, and where the parent's login lives.** `propose` skips the question only for a parent "whose body holds the confirmed table". If an open parent exists without it (edited by hand, or made by an older build), `propose` runs `check` and asks, `open` takes the found branch and ignores the answer (the file is required only when no parent is found), and `rows` then refuses `no_assignees`: a stuck run. A one-line rule (the found branch writes the block into a parent that lacks one, or refuses with a clear token) closes it. Also, the found branch needs the parent's assignee login to run the settings pass, and the text does not say the table file has a line for the parent (D4.6 says only that the parent is proposed to the approver). Say that the block holds a `parent <login>` line.
5. **A rerun repairs only what the helper writes.** Type, labels, parent link and body are set once at `gh issue create`. If the read-back of one of them is `UNSET` (for example GitHub drops a type silently, `refs/labels.md` step 3), the settings pass cannot fix it, so each rerun ends `UNSET` again until a person edits the issue. The text does not say that a person must correct it by hand (`gh issue edit`) before the rerun, which D4.3 says for `orphan` but not here.

## Notes

- D4.5 says "the watcher's settings file or the defaults file ... only break a tie between several". Only the defaults file breaks a tie; the watcher config only causes `project_mismatch` (it is listed in the same sentence as the third unresolved case).
- Wave 1 row of section 2 says "then ONE question to the owner" and does not say it is skipped on `ASSIGNEES confirmed`; D4.6 does say so. A short parenthesis in the row would remove the doubt.
- D4.2's heading line is `open [--commit X]` but Wave 1 calls `open --commit X --assignees <file>`; add `--assignees` to the heading.
- Section 0 line "12 named (ten names) and two added (`no_assignees`, `assignee_refused`)" is right (10 + 2 = 12) but reads as 12 plus 2; "12 named, the last two added on 11 Dec" would be clearer.
- design.md is now 173,924 bytes; summary.md:9 says "about 172 KB". Section 1 budgets add to 670 lines (150 + 260 + 260) against "about 650" in section 0 and the summary.
- The D4.5 heading still says "none is left empty" while the Assignee cell allows the one empty setting of a `human` row; the cell is the clear statement.
- The `human` row's Complexity `Complex` is stated only in D4.5 (D5.3 says only that `GnnC` is `Complex`); D4.5 wins by its wording.
- Item 14 still says "the matching lines in `refs/prepare.md`" without naming lines 9, 58 and 73 (the helper's flag limits and "never removes an assignee"), which the exact-set `--assignee` changes. Carried over from review 5.
- summary section 9 was not extended for the new unchecked items; it points to design section 17, which holds them.

Verdict: PASS
