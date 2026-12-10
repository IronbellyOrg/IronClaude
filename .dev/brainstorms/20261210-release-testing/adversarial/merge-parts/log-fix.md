# Post-merge fix log (F1 to F17)

Target: `adversarial/merged-output.md` (now 465 lines). One entry per fix: Status, where, before, after.

## F1 (RS-001, NEW-001, RS-002, NEW-002, NEW-007)
- Status: Applied
- Where: D1.2 (text, resume table, new "How a rerun reaches the parent" paragraph), D2.5 (intro, step 1), D2.7 (lock sentence, flow-back bullet), D8.4 (`just-closed` removed)
- Before: `--commit` defaulted to the daily tip and named `X` on every run; resume table had 5 rows, rows 3 and 4 ran the full D2.5 check; no flow-back rows; "open or just-closed candidate parent".
- After: `X` comes from the open candidate (PR head, bookmark, or PR number in the parent marker `promo=<n>`); `--commit` only starts a candidate or must equal its `X`, else `candidate_open`; rows 3 and 4 skip D2.5 steps 1 to 5 and rerun steps 10 and 11 from the merged PR first; new rows 6 (open flow-back PR: wait) and 7 (merged flow-back, old parent open: close it, continue with new `--commit`); `--supersede` starts the close-out and is not a state; parent reached via the PR with head `promote-<sha7>` then an EXACT search for the marker string; D8.4 reads the open candidate parent.

## F2 (RS-003)
- Status: Applied
- Where: D8.2 (code block and the note after it), D5.2 (second bullet), D7.2
- Before: top-level `not_applicable: [{row, reason}]`; D5.2 and D7.2 said "marked `n/a`".
- After: per-row `not_applicable: <reason>` inside `rows` (status SKIP with the reason); the row stays in `rows` but leaves selection and score; `record.sh build` sets it only from `coder_template: none` for S9; D5.2 and D7.2 reworded to match.

## F3 (RS-004)
- Status: Applied
- Where: D6.2 (item 3 tail and the print-label paragraph), D7.1
- Before: `record.sh` printed `CURRENT`, `STALE`, `RERUN`; D7.1 Coder rows "stay `RERUN`".
- After: `CURRENT` and `RERUN` are print labels of `record.sh build`; stored status of a row that must rerun is `STALE` (has a PASS or FAIL for an older head) or `MISSING` (has none); D7.1 says "stay `STALE` or `MISSING`".

## F4 (RS-005)
- Status: Applied
- Where: D4.2, D7.1
- Before: D7.1 required `coder_pin=match`, not in the evidence format; stand-in rows could not carry it.
- After: D4.2: rows with `where = Coder test template` carry `coder_pin=<40-hex>` checked by `record.sh result` against the staging head; stand-in rows carry `where=stand-in` instead; D7.1 applies only once P5 exists.

## F5 (RS-006)
- Status: Applied
- Where: D4.2
- Before: N must equal the number of `- [ ]` lines.
- After: N must equal the number of checkbox lines, `- [ ]` and `- [x]` both counted.

## F6 (RS-007)
- Status: Applied
- Where: section 4 table, `when` cells of S6 and M2
- Before: S6 "paths as S2, `agents/**`, `skills/**`, or over 50 commits since the release tip (D4.3)"; M2 "paths as M1".
- After: S6 `paths:` followed by the S2 globs plus `src/superclaude/agents/**`, `src/superclaude/skills/**` ("or over 50 commits" dropped); M2 `paths: hooks/scripts/codegraph*, cli/install_codegraph.py` (the M1 globs).
- Note: the S2 cell itself lists "settings templates" as its third item, which is not a glob. I copied it unchanged into S6 and did not invent a glob. A later pass may want a real glob there.

## F7 (RS-009)
- Status: Applied
- Where: D2.8 (heading line, P6 row), D8.6, section 12 question 12
- Before: every prerequisite due before the first run except P5; P6 "Due also before issue 429 closes"; question 12 "Is the first real candidate a scratch-repository rehearsal?" with "No: the first real promotion is the rehearsal".
- After: P6 is due before issue 429 closes, not before the first real run (D2.8, D8.6 and question 12 agree); question 12 is "Does a scratch-repository rehearsal come before the first real promotion?" with the Yes and No lines as instructed (429 stays open until a rehearsal has run).

## F8 (RS-010)
- Status: Applied
- Where: D4.3 step 1, D6.2 item 3
- Before: "17 rows"; "The 15 other `every` rows (17 less Q5 and Q6)".
- After: "17 rows (16 while S9 is `n/a`)"; "(17 less Q5 and Q6; 14 while S9 is `n/a`)".

## F9 (RS-011, NEW-008)
- Status: Applied
- Where: D3.2, D5.6, D5.2 (extras bullet), D4.3 item 5
- Before: "the catalogue has at most 30 rows"; parse test had no exemption; extras not mentioned in the score.
- After: the catalogue file has 30 rows and a run may add owner extras `X1`, `X2` named in chat (no `--extra` flag); the D5.6 parse test exempts `X<n>` ids; D5.2 says extras count in the score with the weight of the `blocks` value the owner chose.

## F10 (RS-012)
- Status: Applied
- Where: D8.2 code block
- Before: `selected_by: [every, paths:<glob hits>, count:<n>, judgment:<reason>]`
- After: `selected_by: [every, paths:<glob hits>, count:<n>, version: major|minor|none, judgment:<reason>]`

## F11 (RS-013)
- Status: Applied
- Where: section 0 (second paragraph), D5.2, D4.3 step 3, D6.3
- Before: the 90, 50 and 3 had no pointer to section 0; section 0 did not say why A7 is `hard`.
- After: "(section 0)" added after the 90, the 50 and the 3; section 0 adds "A7 is `hard` for the fork-only rule (a safety rule), not because of the ranking."

## F12 (RS-014)
- Status: Applied
- Where: section 9, item 4
- Before: "has the same four parts (FTC 3)"
- After: "has the same four parts plus Evidence format and Boundaries (FTC 3)"

## F13 (RS-015)
- Status: Applied
- Where: D4.4 (first bullet, dropped list), section 9 item 1
- Before: owned "user and sysop hand tests" with no sysop row and no mention in the dropped list.
- After: both places say the old sysop guide steps that still matter are covered by U1 to U4 and A1 to A8, and a sysop-only step the owner wants becomes one more row.

## F14 (NEW-003)
- Status: Applied
- Where: D8.4 (token list and the sentence after it), D8.2 (note on `comment_id` and `result_sha256`)
- Before: `row_changed` fired only for a missing or changed evidence comment or a verdict mismatch; WAIVED rows had no bound comment.
- After: `check` parses the `RESULT` line of each hashed evidence comment and compares PASS, FAIL or SKIP with the row's `status`; a WAIVED row carries the `comment_id` and hash of its `WAIVE` comment and is verified the same way; any mismatch or missing comment gives `row_changed`.

## F15 (NEW-004)
- Status: Applied
- Where: Q5 `how` cell. D6.2 has no CI sentence, so nothing changed there.
- Before: Q5 needed a `success` run of `Tests` for `<M>`; no rule on attempts.
- After: for the CI part the newest attempt of the `Tests` run for `<M>` decides (G2, `docs/developer-guide/release-procedure.md` line 126, confirmed live); a failed run may be run again and the rerun is a new attempt; two push runs for one attempt: ask the owner.

## F16 (NEW-005, INV-014)
- Status: Applied
- Where: D6.1
- Before: "merged with `/sc:pr-submit --monitor 3 --base <staging>`: that mode reads CI ..."
- After: the PR is opened with `/sc:pr-submit --monitor 3 --base <staging>` (reads reviews and CI and fixes; does not itself merge; UNVERIFIED beyond the merge-guard text in `src/superclaude/commands/pr-submit.md`); the skill merges a fix PR with the D2.1 line (head pinned, same banned options) only when the newest `Tests` attempt for the PR head is `success`, or a person merges; a PR into staging from anyone else while a candidate is open is outside the rules and moves the head (Q5 fails, `check` refuses `head_moved`). No other place carried the "merged with" claim (grep checked).

## F17 (NEW-006)
- Status: Applied
- Where: D6.2 item 3
- Before: no-effect list was `.dev/**` and `docs/**` except two pinned docs.
- After: the no-effect list is `.dev/**` only; added "A docs-only fix still reruns the `every` rows by design: they are cheap, and fix PRs always add a changelog line (D2.6)."

## Final checks
- `grep -nE '—|–'` on merged-output.md printed nothing.
- Every `D<n>.<n>` id cited in the file is defined as a bold decision heading (comm check printed nothing); `question 12`, `section 0`, `section 11` and `D4.3 item 5` exist.
- Stale phrases (`just-closed`, "same sha resumes", `stay RERUN`, "at most 30 rows", "or over 50") no longer appear.

## Orchestrator fixes after the second re-check (G1 to G3, applied by hand in `merged-output.md`)

## G1 (NAF-001)
- Status: Applied
- Where: "How a rerun reaches the parent" (after D1.2), D2.7 first sentence, D1.2 resume table row 1
- Before: a plain rerun reached the parent only through `promote-<sha7>`; "open" had three sources, so after step 11 and before the parent existed nothing was open.
- After: a plain rerun takes the newest promotion merge on the staging history, reads its PR number and searches the exact marker; "open" has a fourth source (newest promotion merge whose parent is missing or open); row 1 requires that merge to have a closed parent.

## G2 (NAF-002)
- Status: Applied
- Where: D6.1, Q5 cell
- Before: Q5 and `fixes` assumed fix PRs could be told from foreign merges, with no marker.
- After: a fix PR's body carries `candidate #<parent>`; `record.sh build` counts only those as fixes; any other merge after `M` is foreign and fails Q5.

## G3 (NAF-003)
- Status: Applied
- Where: D8.4 token `row_changed`
- Before: any "missing comment" gave `row_changed`, including rows that legitimately have none.
- After: only a row that carries a `comment_id` can give `row_changed`; MISSING, STALE, SKIP and `not_applicable` rows are not checked that way.

## Fix cycle 2 (G4 to G12)

## G4 (RS-017, RS-024)
- Status: Applied
- Where: D2.5 step 6 and step 10 (table cells), D2.5 tag
- Before: step 6 "Staging tip `T` (recorded)"; step 10 always required `M^1 == T` and `origin/<staging>` is `M`, impossible on a rerun after a fix PR merged.
- After: step 10 First run checks `M^1 == T` (read at step 6), `M^2 == X`, no `M^3`, `tree(M) == tree(X)`, staging is `M`; a rerun (D1.2 rows 3 and 4) checks only `M^2 == X`, no `M^3`, `tree(M) == tree(X)` and `M` is an ancestor of the current staging head, and says why (`T` not stored, no state file). Step 6 now says `T` is kept for step 10 of the same run only. Step 7 writes nothing: D3.4's `parent-link` comment is written right after the parent exists (after step 12), so no such comment exists at step 7, and no new store was added.

## G5 (RS-018)
- Status: Applied
- Where: D6.2 item 2
- Before: any `paths:` row kept its old PASS when no glob matched.
- After: item 2 ends with the exception: Coder rows (S1, S2, S3, S5, S6, S9, M2, taken from the `where` column) rerun on every new head once P5 exists, because the Coder pin moves with each fix (D7.1).

## G6 (RS-019)
- Status: Applied
- Where: D8.4 (end of the paragraph after the token list), D8.2 (note after the code block)
- Before: `check` recomputed from the rows and would have honoured `not_applicable` on any row.
- After: `check` accepts `not_applicable` only on S9 and only when the record says `coder_template: none`; on any other row, or on S9 with a template present, it gives `row_changed`; D8.2 says the same next to the field.

## G7 (RS-020)
- Status: Applied
- Where: section 4 table, `when` cells of S2, S3, S5, S6, S7, S8, M1, M2, A5, A6; D4.3 item 2
- Before: cells mixed `src/superclaude/...` globs with bare ones (`commands/*.md`, `hooks/scripts/codegraph*`, `core/ISSUE-*.md`) and "settings templates".
- After: every glob is from the repo root. "Settings templates" is now `src/superclaude/cli/user_settings_defaults.json` (found under `src/superclaude/cli/`; `install_user_setup.py` loads it, checked live; not UNVERIFIED). Paths for hooks scripts, `core/`, `commands/`, `skills/`, `agents/` and `cli/` were checked to exist. S4 `**/ccsession*`, A8, H1 and the `plugins/**` and `docs/**` globs were already root-relative. D4.3 item 2 states globs are matched against repo-root paths and are data for `select`, not instructions to read an installed primitive (so the section 10 item 10 grep hits are justified).

## G8 (RS-021)
- Status: Applied
- Where: D1.2 table (row 5 pointer, row 6 wording, new row 8), D2.7 second bullet
- Before: 7 rows; no row said which run opens the flow-back PR or what a NO-GO record does.
- After: row 8 "`--supersede` given, or the newest record is a NO-GO" runs `promote.sh flowback` (D6.4) first, then the D2.7 close-out once that PR has merged; row 6 states it wins over rows 2 to 4 (and over row 8 when a flow-back PR is already open); the table has 8 rows and keeps the old numbers (row 8 appended, so the references to rows 2, 3, 4 and 6 stay valid); row 5 and D2.7 point to row 8.

## G9 (RS-022)
- Status: Applied
- Where: section 9 item 5
- Before: "`record.sh check` (D8.4) is the only interface" for post-release.
- After: post-release does not call `check` (no open parent exists after the tag, so it would print `none`); workstream C reads the record URL from the closed parent if it wants the record.

## G10 (RS-023)
- Status: Applied
- Where: D5.3 rule 2, D5.2 first bullet, D8.4
- Before: STALE was "a PASS for an older head"; SKIP always counted 0 and stayed in the division; no rule for STALE in the RESULT-versus-status compare.
- After: STALE is "a PASS or a FAIL for an older head" and the SKIP clause says `not_applicable`; D5.2 says SKIP counts 0 except a row carrying `not_applicable`, which leaves the selection; D8.4 skips the RESULT-versus-status comparison for STALE rows.
- Note: G3 (by hand) said MISSING, STALE, SKIP and `not_applicable` rows carry no `comment_id`. To fit G10 I rewrote the D8.4 `row_changed` text into one consistent list and kept only "MISSING, SKIP and `not_applicable` rows carry no `comment_id`"; a STALE row is simply not compared (its last result is for an older head). The G3 meaning (only a row with a `comment_id` can give `row_changed`) is unchanged.

## G11 (RS-025)
- Status: Applied
- Where: D7.2, section 12 question 9
- Before: "five blocking Coder rows and a cap of 2 waivers" (twice).
- After: "four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a`" (the `yes` rows with `where` = Coder test template, minus S9); rest of the sentences kept.

## G12 (RS-014)
- Status: Applied
- Where: section 9 item 4
- Before: "has the same four parts plus Evidence format and Boundaries (FTC 3)"
- After: "covers the four parts of the old guides (preconditions, actions, expected result, pass or fail; FTC 3) inside its Test plan and Acceptance Criteria, and adds Evidence format and Boundaries." I did not check FTC 3 for the four part names; they are the orchestrator's decision.

## Cycle 2 checks
- `grep -nE '—|–'` on merged-output.md printed nothing.
- Every `D<n>.<n>` id cited is defined; stale phrases ("five blocking", "settings templates") are gone; the D1.2 table has 8 rows.
