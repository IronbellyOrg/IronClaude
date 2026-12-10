# Review of the pr-submit update to the `/sc:release` design

Scope: the changed parts only (diff `/tmp/release-design-pr-submit.patch`, 322 lines, against the committed design) of `design.md` (316 lines) and `summary.md` (72 lines) in this folder. Read-only review; no other file was edited.

## Verdict

PASS (with notes). 0 blocking findings, 9 medium follow-ups, 7 notes.

No blocking finding because none of the defects below changes a named decision, a required behaviour, an acceptance check or a quoted number, and none lets the text push to a protected head, open a PR on the upstream parent or tag or merge something the owner did not approve (the `--go` pin, the record check on the PR head and `shape` still refuse a moved head). The `open` subcommand, however, has several mechanical defects that should be fixed in the text before PR B is written (M1 to M5). I checked each one by running git in a scratch repository, not by reasoning alone.

## What I checked

Evidence is the file I read and what it said. Piece 2 means `release-testing-skill/.dev/designs/20261210-release-testing/` (its design at commit `8e2c223`, 510 lines, summary 82 lines, which is the version the update cites; its branch has since moved to `d9fb962e3`, 512 and 85 lines, with edits only in D5.2, D5.8, G10, G12, question 13 and a new question 17, none in sections 9 or 19).

a. Claims about piece 2's final text.
- True: section 19 exists and defines `--frozen-head` (D19.2), P7 and PS-1 (D3.5 row P7, D19.6), the plan-gate skip as PS-1b (D19.2), question 15 "Does `--frozen-head` skip pr-submit's plan gate? Yes" (section 16 row 15), D19.4 text "Piece 3's release pull request and merge-back: `--frozen-head` with the right `--head` and `--base`", D19.5 "the clamp itself is a protocol rule the model follows", D19.3 on Augment declining an oversized promotion PR, D3.3 step 1 (`git worktree add -b promote-<sha7> <tmp-folder> X`, "which the repo worktree rule allows") and steps 2 and 6.
- True: row C1 is a safety row, never waivable (D5.6 row C1, D6.2 safety set); row R1 grades pr-submit findings for the promotion PR; row B1 is not a safety row (waivable).
- True: D9.1 says `score` is replaced by `coverage`, `passes` and `findings`, a failing verdict is spelled `FAIL` not `NOT_PASS`, the `check` command line, output line `RECORD ok commit=<sha> version=X.Y.Z parent=<n>`, the four refusal tokens and exit codes 0 and 1 are unchanged; D9.2 says `check` reads the verdict `PASS` and owner decision `GO` and does not recompute them; HANDOFF items 1 to 5 match (items 3 and 5 as cited). GO over a FAIL verdict is refused with `not_pass` (D9.1), so the cell "refuses to write a GO over a FAIL verdict" is true.
- True: the closed-mismatch list items on question 8 and D3.7, D3.6 (four drop commands after an untagged release merge), P2 and question 2, `check` line 4 and line 6 (`release_not_contained`), HANDOFF item 5 "not planned".
- False or unsupported: "Piece 2's summary, step 10, says release asks again" (design.md:134, kept) and the new "summary step 10" in the closed list (design.md:238). Piece 2's summary has 6 steps in its section 5 (its question list has an item 10 about tier signals); neither piece 2 file contains a sentence saying release asks its own go (grep of both files at `8e2c223` and at HEAD for "second go", "own go", "asks again", "two goes" found nothing). See M6.
- Imprecise: "Lines 85 and 184 of the current page ... give a plain `gh pr create` (piece 2's section 19 names them)" (design.md:211). Piece 2's closing paragraph of section 19 names lines 85, 79 and 176. In the real page, line 85 says not to use pr-submit; the plain `gh pr create` lines are 79 and 176; line 184 is the merge-back paragraph and does not forbid pr-submit (it mentions an ordinary `/sc:pr-submit` PR for a content-carrying sync). See N2.
- Mismatch rows: both are accurate quotes of piece 2 (D3.3 step 1 and D19.4). The piece 2 side requests are reasonable.

b. The `open` subcommand (design.md:70, wave rows at :53 and :56, section 19 text at :97).
- `git worktree add -B <branch> <tmp> origin/<branch>` run in a scratch repository: resets the local branch to `origin/<branch>` (a local commit on the branch name was dropped from the branch), sets tracking, and refuses with `fatal: '<branch>' is already used by worktree at <path>` when the branch is checked out in any other worktree, including the main checkout and including the very folder the script would reuse.
- Rerun after a crash with the same fixed folder: the literal command fails with the same message as the "elsewhere" case. After the folder is deleted but the registration remains (a cleaned `/tmp`), it still fails until `git worktree prune`. So "a fixed folder name, so a rerun after a crash reuses it" is not what the command does. See M2.
- `git worktree remove <folder>` without `--force` refuses (`contains modified or untracked files`) when `body.md` sits in the folder root (tested). `.dev/pr-monitor/` is gitignored (`.gitignore:250`), so run logs would not block removal, but `body.md` does. See M1.
- pr-submit has no `--body-file`: `src/superclaude/commands/pr-submit.md:8` and `:56` list `--title` and `--body`; `--body-file` appears only in `reply-resolve-thread.sh`. The printed command is invalid as written. See M1.
- `fail` is not defined anywhere except in the format string `CHECK <name> pass|fail|stop` (design.md:63); a `fail` exits 1 and ends the run, so it is a stop in effect, with no value for the result block's `stop` key (the 8 codes). See M3.
- Two-run protocol holes: crash after the PR exists but before pr-submit finishes (second `open` says pass; nothing shows pr-submit ran); pr-submit's run log lives under the temporary folder (default `.dev/pr-monitor/pr-<N>-<ts>/`, `pr-submit.md:57`) and the second `open` deletes it; a second concurrent session's `open` would delete the checkout under a running pr-submit; no state guard. See M4, M5, M7.
- Kinds: release is head STAGING, base RELEASE; back is head RELEASE, base DEVELOPMENT. Correct for both. Repo worktree rule (`CLAUDE.md:149-152`): a script that creates and removes its own checkout under `$TMPDIR` fits the exception in spirit; neither `promote.sh` nor `open` is one of "the four cases", which the update itself records (mismatch row 1) and schedules for the PR A edit of `CLAUDE.md`. Compliant once that edit lands.

c. Leftovers and counts.
- Byte grep for `gh pr create`, `NOT_PASS`, `pass mark`, `weights`, `score`, "4 subcommands": the only hits are intentional (the forbidden-token list, the "no longer read" statements, the description of piece 2's change, and the test assertion that no `gh pr create` line is on Steps 4 and 5). Nothing says the release PR is not opened with pr-submit.
- Counted by me: section 3 subcommand rows 5 (`state`, `open`, `before`, `merge`, `tag`); section 9 stop-code rows 8; section 7 state words 5; section 16 cut rows 21; section 15 mismatch rows 2; section 17 Q rows 11; summary Q table rows 11. All agree with design.md:21, :24, :314 and summary.md ("5, 8 and 5", "21 cuts", "Two small ones remain", "12 to 28" rows and "250 to 310" lines match design.md:21 and :219).

d. Page and test consistency (`docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`).
- `_REQUIRED_COMMANDS` starts at line 19. Row :20 is the prep pr-submit line, :21 the prep fallback tail (`--base integration --head <branch>`), :22 the release `gh pr create`, :35 the merge-back `gh pr create`, :40 the is-ancestor line, :41 the `git switch -c post-release...origin/integration` line, :44 `git rev-parse origin/master`. The row numbers `:20,21,22,35,40,41,44` and the claim that :22 and :35 are the plain `gh pr create` rows are true; `:30,31` is the `gh run list ... --branch master --commit` row. Page line :67 (prep PR with pr-submit) is as stated.
- The claim about page lines 85 and 184 is the imprecise one (N2).

e. Safety.
- `protect-master.json` and `protect-integration.json` both carry `deletion`, `non_fast_forward`, `pull_request` rules and one bypass actor with `bypass_mode: pull_request`, so a direct push is refused for admins too. The claim is true for those two files. The two PR heads are STAGING and RELEASE (master); integration is only the base of the merge-back, and no staging ruleset exists yet (piece 2 P2; `.github/rulesets/` holds only master, integration and the release tags). See M8.
- A pr-submit that ignored `--frozen-head` (the flag does not exist yet; PS-1 unbuilt) could push a fix commit to a head. The permanent acts stay guarded: `--go` must prefix the record commit, `merge` pins `--match-head-commit` to the record commit, the record check runs on the PR head and `shape` runs before the tag. No path to the upstream parent (`ORIGIN` first in every subcommand; pr-submit's `pr_target_ok` at `fsm.py:543` and `origin_ok` at `fsm.py:559`). No new merge or tag path was added by this update.

f. Dashes and placeholders. Byte grep for U+2013, U+2014, U+2212 and U+2015 found 0 in both files. The only grep hits for "placeholder" are "role placeholders" (design.md:211 and :213), which is the intended meaning. No TODO, TBD, FIXME or filler text. `design.md` still ends with its own end marker.

## Blocking findings

None.

## Medium follow-ups

M1. `open` prints a pr-submit command that cannot work, and its cleanup cannot work with the same file. Evidence: design.md:70 prints `--body-file <that folder>/body.md`; `src/superclaude/commands/pr-submit.md:8,56` accept `--title` and `--body` only (piece 2 itself writes `--body "..."`, D19.4 and D3.3 step 2). `body.md` is untracked in the worktree root, so the second run's `git worktree remove` (no `--force`) refuses; with `--force` it would also delete anything else left there. Smallest fix: print `--body "<two-line body>"`, write no file, and have the script say it removes the folder with `git worktree remove` (the folder then holds only ignored files).

M2. The "rerun reuses the folder" claim is wrong for the command given. Evidence: tested (same folder, and registration kept after the folder was deleted). Smallest fix: say that `open` first runs `git worktree prune`, then `git worktree list --porcelain`; if the branch is checked out at its own fixed folder it reuses it without calling `add`; only another path prints the `fail`. Also guard `$TMPDIR` (unset under `set -u` or empty gives a root-level folder) and run `git fetch` before the `add`, so the checkout is the live tip.

M3. The failure of `open` is an unlisted stop. Evidence: design.md:70 ("no new stop code") against section 9 (a stop ends the run with `status: stopped` and a `stop:` code; `test_every_stop_code_has_a_seeded_case`) and the result template's closed key set (design.md:178). The same `fail` is also the only outcome for other failures (fetch, path exists, `gh` read error), which the text folds into one reason. Smallest fix: define `fail` once (exit 1, result block `status: partial`, `stop:` empty, `next:` names the reason and the one command that clears it) and list the `why` tokens (`branch_checked_out_elsewhere`, `checkout_failed`), with a stub test each.

M4. pr-submit's findings and run log are lost, and the go prompt cannot show them on the normal path. Evidence: piece 2 D19.3 says finding counts are read from the run log events, not from the result block; design.md:53 says the session keeps "status, verified findings, run log path" from the result block; the second `open` deletes the folder that holds the log (default output dir is under the worktree, `pr-submit.md:57`); design.md:132 shows "the number of verified findings and the run log path" at the go, and the resumed go (MERGED or TAGGED) is "the same prompt" with no source for them after a hand merge hours later. The `REVIEW` message in the first session can carry them. Smallest fix: pass `--output-dir <stable folder outside the checkout, for example $TMPDIR/ironclaude-release-<kind>-<version>-log>` in the printed command; say the session reads the finding count from the run log before the second `open`; on a resumed run print "pr-submit result not available" instead of promising it.

M5. Nothing shows that pr-submit actually ran. After a crash or a second session, the second `open` says `pass pr=<n>` for any open PR, including one a person opened by hand with `gh pr create` or one whose pr-submit run died. The owner's rule (every PR through pr-submit) is then followed only by the session's discipline. Smallest fix: have the printed text tell a resumed session to re-run `/sc:pr-submit --monitor 3 --frozen-head --pr <n>` (piece 2 D19.4 says `--pr <N>` works on an open PR and never rebases) when no pr-submit result is in the session, or state in section 19 that the rule is by instruction only.

M6. False cross-reference to piece 2 (see a). The "two goes" item is not a closed mismatch because piece 2 never says release asks again; the line "checked in piece 2's final text" is therefore untrue for that item. It does not change the decision (the worker contract requires release's own go). Smallest fix: drop "(summary step 10)" at design.md:134 and :238 and say "release asks its own go because the worker contract requires it; piece 2 neither says nor contradicts it".

M7. `open` has no state guard and no `already_final`. Every other subcommand prints `CHECK already_final pass` when its act is done and `merge` and `tag` require a `state`. `open --kind release` in MERGED, TAGGED or DONE with a newer commit on STAGING would prepare a second release PR; `open --kind back` in DONE prepares a PR with no diff. Also a leftover checkout (crash, or the owner closes the PR per section 13, which does not mention removing it, design.md:200) keeps the head branch checked out and makes the next release's `open` print `branch_checked_out_elsewhere`. A second concurrent session's `open` deletes the checkout under a running pr-submit (the summary says a two-session lock is not built, summary.md:37). Smallest fix: `open --kind release` needs `state` NO_PR or PR_OPEN, `--kind back` needs TAGGED; add "remove the checkout" to section 13's abort row; accept the concurrency limit in writing.

M8. The server backstop for the STAGING head is asserted, not shown, and a precondition is missing. Evidence: design.md:97 and :170 say "both rulesets refuse a direct push" citing `protect-master.json` and `protect-integration.json`; the PR heads are RELEASE (master) and STAGING, and STAGING's ruleset is piece 2's P2, mentioned only in the parenthesis of design.md:170 and nowhere in section 5 as a prerequisite of the first run. Also nothing checks that pr-submit knows `--frozen-head` before `open` prints it (an unknown flag may be ignored by the model-run skill, leaving ordinal 3). Smallest fix: add P2 to section 5 as a prerequisite next to piece 1's slice and P7, and let `open` refuse (`fail`, `why=frozen_head_missing`) when `~/.claude/commands/sc/pr-submit.md` and `.claude/commands/sc/pr-submit.md` both lack the string `--frozen-head`.

M9. The page's by-hand route lacks the checkout step. design.md:211 keeps "the page stays usable without the skill" but the new page lines are `/sc:pr-submit ... --frozen-head --head <staging> ...`, which needs the head branch checked out locally (piece 2 D19.4; `pr_branch_ok` in `fsm.py` fails closed on a detached or different branch), and raw `git worktree add` in a session is forbidden by `CLAUDE.md:149`. Smallest fix: one page sentence telling a person to switch their own clone to that branch (a person, not a session), plus the new page test asserting it.

## Notes

N1. design.md:182 cites `fsm.py:536-559`; `pr_target_ok` starts at 543 and `origin_ok` at 559, and design.md:42 already says 543-559. Use 543-559.

N2. design.md:211 and :213 should say the page's plain `gh pr create` lines are 79 and 176 (test rows :22 and :35) and line 85 is the "do not use pr-submit" sentence; line 184 does not need replacing for this purpose. Piece 2 section 19 names 85, 79 and 176.

N3. design.md:225 cites piece 2 "as pushed in commit `8e2c223`, 510 lines, summary 82 lines". True for that commit; piece 2's branch is now at `d9fb962e3` (512 and 85 lines). Nothing cited moved; reword to "at commit 8e2c223 or later, sections 9 and 19 unchanged".

N4. design.md:26 ("Every part traces to an item of brief 3 section 2, nothing is here that the brief did not ask for") now has a part with no brief row: `open` comes from the owner's order of 10 Dec. Add a row or a sentence.

N5. design.md:63 says the script "never writes a file in the checkout" and lists its only writes; `open` also creates a folder under `$TMPDIR` and (as written) a file in it. Add them to the list.

N6. `NEXT open_pr ... exits 1` is a second kind of line next to `CHECK ... pass|fail|stop` with no description in section 3, and exit 1 now means both "stop" and "go run this command". Piece 2's `promote.sh` does the same; say so once.

N7. `-B` resets an existing local branch of that name to `origin/<branch>`, discarding any local-only commits on it (recoverable from the reflog). For protected branch names this is acceptable; one clause in the `open` row would say so.

<!-- END -->
