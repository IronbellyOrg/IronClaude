# Merge Execution Log

## Metadata
- Base: Variant 1 (opus:architect), `variant-1-architect.md`
- Executor: merge-executor agents (no model override): parts A, B and C in parallel on separate files, then one fix executor on the assembled file; the orchestrator assembled `merged-output.md` by concatenating the parts and made one edit (open question 6) by hand
- Changes applied: 30 of 30 planned, plus 29 post-merge fixes in two cycles: F1 to F17 and G4 to G12 by the fix executor, G1 to G3 by the orchestrator by hand
- Status: success (see Post-Merge Validation)
- Timestamp: 2026-12-10T15:55:54Z
- Output: `merged-output.md` (466 lines, 85 KB; the base was 278 lines and 47 KB)

## Changes Applied

Entries are the executors' own logs, unedited: part A `merge-parts/log-A.md`, part B `merge-parts/log-B.md`, part C `merge-parts/log-C.md`, fixes `merge-parts/log-fix.md`.

### Part A (front matter and sections 0 to 3)

#### Change 1: Evidence-limits section

- **Status**: Applied
- **Source**: V2 section 0 ("How much data there is", "What found defects"; live-recheck list left out)
- **Target**: New Section 0 before Section 1
- **Before**: No such section
- **After**: Two short paragraphs (8 lines) say every weight, threshold and tier is judgment; the 90, 50 and 3-round numbers cite section 0
- **Provenance**: `<!-- Source: Variant 2 (analyzer), Section ref: 0, merged per Change #1 -->`
- **Self-check**: structure ok (heading `## 0.`); no ids cited; no contradiction

#### Change 2: One re-entrant command with a resume table

- **Status**: Applied
- **Source**: Base D1.2; Shared decision 10; V3 section 2
- **Target**: D1.2 replaced; candidate identity added to D3.2
- **Before**: One sentence: the run reads the parent, staging head and evidence, `--supersede` replaces an open candidate (the lock in D2.7 refused any second run)
- **After**: Same flags, plus a 5-row table (nothing open; same sha mid-promotion; merged and no parent; open parent; different sha gives `candidate_open`); a rerun never refuses itself
- **Provenance**: `<!-- Source: Base (original, modified): resume table so the lock and a rerun no longer collide (Change #2) -->`
- **Self-check**: structure ok; refs D2.5, D2.7, D3.2, D3.4 exist; `candidate_open` is in the D2.5 table (step 1); no contradiction with D2.7

#### Change 3: Who runs a row and who posts evidence

- **Status**: Applied
- **Source**: V2 sections 1 and 3; V3 `result` subcommand; INV-017; Shared decision 3
- **Target**: D1.5, D1.6, D3.3, D3.6 (the `who` word)
- **Before**: `agent-here`, `agent-worker`, `human`; claimed workers post evidence
- **After**: `who` is `agent` or `human`; the skill's session posts every evidence comment through `record.sh result`; a worker returns a result file; `--claim` of a row still expected to work, the worker path UNVERIFIED until the P6 rehearsal. I read `sc-issue-protocol/SKILL.md` line 92 live (the orchestrator is the only writer to GitHub) and line 17 (`--claim` is started through the coordinator); I worded the citation to those lines
- **Provenance**: `<!-- Source: Base (original, modified): one poster of evidence; workers cannot write to an issue (Change #3; INV-017; Variant 2 sections 1, 3) -->`
- **Self-check**: structure ok; refs D2.8 P6, D3.3, D3.5 exist; `record.sh result` named in the D1.3 table; no remaining `agent-here` or `agent-worker` in part A

#### Change 4: Files table and scripts

- **Status**: Applied
- **Source**: Base D1.3; closeout checks of V2 and V3
- **Target**: D1.3
- **Before**: 12 files, 3 scripts, ceiling "13 files"; `record.sh` has `build`, `post`, `check`
- **After**: Same 12 files and 3 scripts; closeout stated as 13 files with one 12-line data file in `scripts/`, `settle.sh` 1338 lines, line budgets are guidance not a ceiling; `record.sh` adds `result`; `file-tests.sh` adds `status`; `templates/catalogue.md` loses the criteria table
- **Provenance**: `<!-- Source: Base (original, modified): result, check, status subcommands; closeout count (Change #4) -->`
- **Self-check**: structure ok; the table lists 13 paths: the command file plus 12 files in the skill folder (SKILL.md, 3 refs, 5 templates, 3 scripts); I made the heading say so, because the base's "12 files" excluded the command file without saying it; no fourth script

#### Change 5: Promotion `check`, steps table, refusal tokens

- **Status**: Applied
- **Source**: V3 section 2; Base D2.5 (12 steps, step 10 verification); Shared decision 11
- **Target**: D2.2 (precondition against `X`, with a token) and D2.5 (one table)
- **Before**: D2.2 tested against the daily tip; D2.5 a numbered list with no tokens
- **After**: D2.5 is a 12-row table (step, reads first, writes once, token) in V1's order; tokens: `wrong_remote`, `merge_commit_off`, `candidate_open`, `no_staging`, `staging_has_unmerged_fixes`, `not_on_daily`, `no_new_tree`, `version_mismatch`, `version_already_tagged`, `no_pr_checks`, `checks_failed`, plus step 9 to 11 tokens `review_required`, `merge_unconfirmed`, `tree_differs`, `branch_moved` (from V3 section 2). Wording note for the orchestrator: Shared decision 11 says `check` runs before any write and also lists `no_pr_checks` and `checks_failed`; the `Tests` run can only be read after the PR exists, so I put steps 1 to 5 as the pure `check` and steps 8 to 11 as refusals after the first write that leave the PR in place and resume
- **Provenance**: `<!-- Source: Variant 3 (backend), Section ref: 2, merged per Change #5; steps and verification from Base D2.5 -->`
- **Self-check**: structure ok; every token named in part A appears in the D2.5 table (grep run); step 10 keeps `M^1`, `M^2`, no `M^3`, `tree(M) == tree(X)`

#### Change 6: Bookmark branch and the merge pause

- **Status**: Applied
- **Source**: Base D2.3, D2.4
- **Target**: D2.3, D2.4
- **Before**: Bookmark deleted after merge; leftover race caught by step 10
- **After**: Bookmark deleted only when its tip is still `X`; D2.4 adds that `candidate_open` covers two sessions on different shas and the same sha resumes
- **Provenance**: `<!-- Source: Base (original, modified): one sentence on the bookmark name and when it is deleted (Change #6) -->` and `<!-- Source: Base (original, modified): added that the post-merge check and candidate_open cover the leftover races (Change #6) -->`
- **Self-check**: structure ok; step 10 of D2.5 exists; no contradiction

#### Change 7: One candidate at a time, previous candidate, flow-back before supersede

- **Status**: Applied
- **Source**: Base D2.7; V3 sections 2 and 6; Shared decisions 10 and 15
- **Target**: D2.7
- **Before**: One marker-based lock; flow-back, then `--supersede`
- **After**: Lock is three things (open promotion PR, `promote-*` bookmark, open parent); same sha resumes, different sha gives `candidate_open`; three endings (released, no-go or supersede with the flow-back first, crashed before the parent existed); old parent and open sub-issues close as not planned only after the flow-back PR merged; zero-fix candidate still needs the (empty-content) PR; flow-back skipped only when staging is already an ancestor of daily (my reading of "the promotion never merged", not in the plan text)
- **Provenance**: `<!-- Source: Base (original, modified): three-part lock, flow-back before the old parent closes, zero-fix case (Change #7; ...) -->`
- **Self-check**: structure ok; refs D1.2, D6.4, D8.6 exist (D6.4, D8.6 are in other parts, base ids); `staging_has_unmerged_fixes` is in the D2.5 table

#### Change 8: Prerequisites table

- **Status**: Applied
- **Source**: Base D2.8; INV-004, INV-005
- **Target**: D2.8
- **Before**: P1 to P6 with "evidence it is missing today", no owner
- **After**: Same six rows plus an Owner column (P1 to P3 identity-file slice 1 or one separate issue; P4 identity-file slice 1; P5 the Coder-repo issue and not due before the first run; P6 whoever builds the skill, also due before 429 closes); a lead line says the skill fails with `no_staging` or `no_pr_checks` until P1 to P3 land; a paragraph states the flow-back review risk (daily ruleset needs 1 approving review, one admin-role bypass, read live in `.github/rulesets/`; the skill's login cannot approve its own PR). "Due" is stated in the heading and the P5 and P6 rows instead of a separate column, to save size
- **Provenance**: `<!-- Source: Base (original, modified): an owner and a due point per prerequisite; daily-ruleset review note (Change #8; INV-004, INV-005) -->`
- **Self-check**: structure ok; refs D7.2, D8.6, D1.6 exist; tokens `no_staging`, `no_pr_checks` in D2.5; I did not name the daily branch (file named only as `.github/rulesets/`)

#### Change 9: Version bump placement without a fallback

- **Status**: Applied
- **Source**: Base D2.6; V3 Decision 3
- **Target**: D2.6
- **Before**: Bump lands on daily first; fallback prep PR into staging with `post_test_paths`
- **After**: Same placement; the fallback and `post_test_paths` are removed; a candidate with disagreeing version places or an already-tagged version is refused (D2.5 step 5); section 11 is named as the place for "considered and cut" (part C writes it)
- **Provenance**: `<!-- Source: Base (original, modified): fallback to a prep PR into staging dropped (Change #9; Variant 3 Decision 3) -->`
- **Self-check**: structure ok; `version_mismatch` and `version_already_tagged` are in the D2.5 table; the section 11 and 12 pointers depend on part C

#### Change 10: Install and upgrade rows stay model-run, hazards as notes

- **Status**: Applied (part A share only)
- **Source**: Base D1.5, D4.1 U1 to U4; V2 section 1 hazards
- **Target**: D1.5 (done here); the U1 to U4 `how` cells belong to part B (section 4)
- **Before**: D1.5 had no hazards
- **After**: D1.5 names the three hazards (`claude` auto-updater, false `REAL_HOME_CHANGED`, codegraph download failure) and says no fourth script; `install-run.sh` is left to the owner (section 12 question, part C)
- **Provenance**: `<!-- Source: Base (original, modified): who has two values; install rows stay model-run with hazard notes (Changes #3, #10; Variant 2 section 1) -->`
- **Self-check**: structure ok; the U1 to U4 cell edit is for the part B executor; no contradiction with D1.3

#### Change 11: Sub-issue read-back and repair

- **Status**: Applied
- **Source**: V3 section 3 (REST read-back); V2 `orphan`
- **Target**: D3.2 commands block
- **Before**: `gh issue view <P> --json subIssues,subIssuesSummary` plus per-sub `--json parent` and a repair
- **After**: Kept `--type Test --parent <P>`; read-back is the REST list `gh api repos/IronbellyOrg/IronClaude/issues/<P>/sub_issues --paginate`; per-sub `--json parent`; after one re-read `orphan <S>` is printed, repair `gh issue edit <S> --parent <P>`, read back again; chain still UNVERIFIED until P6; `gh` 2.103.0 lists the three flags
- **Provenance**: `<!-- Source: Base (original, modified): REST read-back, orphan, candidate identity (Changes #2, #11; Variants 3 and 2 section 3) -->`
- **Self-check**: structure ok; every `gh` carries `--repo IronbellyOrg/IronClaude` (the `gh api` path spells the repo); no contradiction

#### Change 12: Idempotency keys and read order

- **Status**: Applied
- **Source**: Base D3.4; V2 row marker; V3 `parent-link` comment
- **Target**: D3.4 (and the identity paragraph in D3.2)
- **Before**: Key (parent, row id); read the parent's `subIssues`; titles unique
- **After**: Key (promotion PR number, row id); `parent-link` comment on the promotion PR first, then a marker search (fuzzy, lag UNVERIFIED), then the parent's sub-issue list; `EXISTS` on rerun; no local journal; `file-tests.sh status` detects duplicate parents or rows; race not prevented, stated; parent marker `<!-- sc:release-testing candidate promo=<PR> -->`
- **Provenance**: `<!-- Source: Base (original, modified): key (promotion PR number, row id), read order, parent-link comment (Change #12; ...) -->`
- **Self-check**: structure ok; `status` is listed in the D1.3 table; plan order ("sub-issue list first") reconciled with the need to know `P` first: the parent is found by `parent-link`, then the list is read first for rows

#### Change 13: Sub-issue body, titles and human-only rows

- **Status**: Applied
- **Source**: Base D3.3 and D3.6; V3 titles and markers; V2 pasted evidence
- **Target**: D3.3, D3.6
- **Before**: `Runner: agent-here|agent-worker|human`; `HUMAN` in the title; agent rows may get a label
- **After**: First lines `Runner: agent|human`, `Blocks: hard|yes|no`; title `[TEST <id>] <check> (candidate #<P>)`; marker `row=<id> parent=<P> runner=...`; no sha in the body; Boundaries kept; human rows: `runner=human`, `(human)` in the title, body line "an agent must not claim this", unassigned, listed in the result block, sentence that nothing mechanical stops the shared login claiming it; the skill posts pasted evidence through `record.sh result`
- **Provenance**: `<!-- Source: Base (original, modified): two who values, no sha in the body, session posts evidence (Changes #3, #13; ...) -->` and `<!-- Source: Base (original, modified): human rows marked three ways; no trigger label; pasted evidence posted by the skill (Changes #13, #14; ...) -->`
- **Self-check**: structure ok; refs D4.2, D5.3, D1.6 exist; no contradiction with D3.5

#### Change 14: Blocked-by links and the trigger label

- **Status**: Applied
- **Source**: Base D3.5; V3 section 3; V2 (no trigger label)
- **Target**: D3.5, label sentence in D3.6
- **Before**: No link ever written; agent rows may get the trigger label
- **After**: No links between rows or on the parent; a failed row is set `--add-blocked-by <bug>` so a claim is refused until the bug closes; the skill closes the bug when the fix PR merged into staging (closing keywords act on the default branch only, UNVERIFIED); no `issue-watch:trigger` label on any row
- **Provenance**: `<!-- Source: Base (original, modified): failed row blocked by its bug; the skill closes the bug (Change #14; Variant 3 section 3) -->`
- **Self-check**: structure ok; ref D6.1 exists (part B); no contradiction with D3.6

### Part B (sections 4 to 6)

#### Change 15: Catalogue table, 30 rows (base D4.1)

- Status: Applied
- Source: Variant 1 D4.1 (base); Variant 2 R01, R02 (Q5), R13 (Q6), R26 (H1), R16 (A8); Variant 3 T20 (H1), T23, T27 (A8), T21 to T26 mapped to A rows
- Target: Base D4.1 table and the criteria table
- Before: 27 rows, `who` with three values, 8 columns, second table with six weighted criteria
- After: 30 rows (Q5, Q6, H1 new; A5 narrowed to an interrupted install; A8 widened; S9 `n/a` note; U1 to U4 hazard notes; S7 `who` agent), `who` is agent or human, 9 columns with `group`, criteria table deleted, counts derived below the table
- Provenance tag: Base (original, modified): 30 rows, criteria table cut (Change #15); second tag names Variant 2 R01, R02, R13, R26 and Variant 3 T20
- Self-check: counts re-derived row by row (30, 17, 13, 12, 12, 6) and by awk; match the plan's 17 and 12. V3 T21 to T26 were mapped to A1, A3, A5, A8, A4, A7, A6 and no row was added (total stays 30)

#### Change 16: Evidence line and form checks (base D4.2)

- Status: Applied
- Source: Variant 1 D4.2; Variant 3 Section 5 (`criteria: n/N`, `exit`)
- Target: Base D4.2
- Before: one `RESULT` line, who, where, commands with exit codes, link; wrong commit is stale
- After: same line plus `runner`, `where` (`where=stand-in`), `criteria: n/N`; `record.sh result` refuses when N differs from the `- [ ]` count, a command row has no exit code, the commit is not the live head, or the Q6 scan finds a secret; no `RESULT` line is MISSING
- Provenance tag: Variant 3 (backend), Section 5: form checks, merged per Change #16
- Self-check: `RESULT` line format unchanged; Q6 scan named inside `record.sh result` as the plan says

#### Change 17: How the tier is chosen (base D4.3)

- Status: Applied
- Source: Variant 1 D4.3; Variant 3 Section 4 (version step signal); Shared decision 12
- Target: Base D4.3
- Before: diff and count read from `<M>` (the promotion merge commit); light tier 15 rows
- After: diff and count read from `<release-tip>..<X>`, with the reason stated; light tier 17 rows; full tier above 50 commits or a major or minor version step (both UNVERIFIED); extras `X1`, `X2` noted as not the commit `X`
- Provenance tag: Base (original, modified): count and diff taken from X, version signal added (Change #17)
- Self-check: the two commands show `<release-tip>..<X>`; "17 rows" equals the derived `every` count

#### Change 18: Carried, changed, dropped (base D4.4)

- Status: Applied
- Source: Variant 1 D4.4; plan C-020, C-021
- Target: Base D4.4
- Before: RB and G carry map; the A rows listed as the only new rows
- After: RB map unchanged (RB10 dropped, RB16 carried as S8); G map gains "Q5 reads CI on the staging head before the merge"; new list now A rows, Q5, Q6, H1; A5 and A8 changes stated; one bullet maps the abuse rows of the other drafts to existing rows
- Provenance tag: Base (original, modified): new rows listed, abuse rows mapped (Change #18)
- Self-check: every id named exists in the table; the Q5 and G2 link rests on Variant 2 R02's note "G2 cannot run on a merge commit that does not exist yet" (my reading, small)

#### Change 19: The score, one formula (base D5.1, D5.2)

- Status: Applied
- Source: Variant 3 Section 5 (row weight from the gate); Variant 1 D5.2 (denominator rule); Shared decision 5
- Target: Base D5.1 (criteria table deleted) and D5.2 (replaced)
- Before: six criteria with weights 3, 3, 3, 2, 2, 1 and a mean of fractions; example 93.3
- After: weights hard 3, yes 2, no 1 from `blocks`; one formula with non-PASS states counting 0 in the division; `n/a` with a recorded reason leaves the selection; whole-number test against 90; two worked cases recomputed (90.9 PASS, 95.5 FAIL) with arithmetic checked from two sides; effect of the 90 for the full and light tier
- Provenance tag: Variant 3 (backend), Section 5: weights from the gate column (Change #19); Base (original, modified): one formula, worked cases recomputed (Change #19)
- Self-check: no 93.3, 94.4 or V2 number appears; every number traces to the log's worked cases above

#### Change 20: The decision rule and verdict words (base D5.3)

- Status: Applied
- Source: Variant 1 D5.3; Variant 3 Section 5; Shared decision 6
- Target: Base D5.3
- Before: three required parts (blocking rows, hard rows unwaived, score at least 90), no verdict words
- After: PASS, FAIL, INCOMPLETE; rule order hard/yes FAIL, then missing result, then score; hard set listed by id (12 rows, grouped by kind); failed `no` row never blocks; `owner_decision` GO only on PASS, NO-GO always, `release` checks both (D8.3, D8.4)
- Provenance tag: Variant 3 (backend), Section 5: verdict words, merged per Change #20
- Self-check: the 12 ids listed equal the derived hard set; order of rules is an interpretation, flagged in note 2 above

#### Change 21: Waivers (base D5.4)

- Status: Applied
- Source: Variant 1 D5.4; Variant 2 Section 5 rule 3 (cap of 2); Variant 3 `never_waived`; Shared decision 7
- Target: Base D5.4
- Before: `yes` row only, owner words, `WAIVE <id> <commit> <reason>`, bound to one commit, counts 0
- After: same, bound to one staging head with the same row counted once, cap of 2 distinct rows (a third gives FAIL), `never_waived` token for a `hard` row, no waiver for "template not built yet"
- Provenance tag: Variant 2 (analyzer), Section 5 rule 3 (cap of 2); Variant 3 (backend) `never_waived`: merged per Change #21
- Self-check: D5.3 rule 1 and D5.4 agree on "more than 2 distinct rows" and "a third gives FAIL"

#### Change 22: Honest limit and versioning (base D5.5, D5.6)

- Status: Applied
- Source: Variant 1 D5.5, D5.6
- Target: Base D5.5, D5.6
- Before: form checks listed (line, commit, row id, exit-code line); parse test: unique ids, `blocks` values, criterion mapping, `hard` only in C1 to C3
- After: form checks add criteria count and the Q6 scan (with the A4 split); parse test checks `blocks`, `who`, `when`, weights from `blocks` only, and every row id named in the skill text exists
- Provenance tag: Base (original, modified): Q6 sentence and form checks (Change #22); parse test follows the new table (Change #22)
- Self-check: no reference to criteria C1 to C6 remains (grep for "C1" in part B finds none)

#### Change 23: Failure triage (base D6.1)

- Status: Applied
- Source: Variant 1 D6.1
- Target: Base D6.1
- Before: file bug, comment on row, reopen row, fix PR with `--monitor 3 --base <staging>`
- After: same, plus the row set blocked by the bug (link rule and bug closing by cross-reference to D3.5) and the CI read as the reason a red head cannot be recorded (Q5)
- Provenance tag: Base (original, modified): blocked-by and CI read (Change #23)
- Self-check: cross-reference only, no second statement of the D3.5 rule

#### Change 24: Rerun rule and round cap (base D6.2, D6.3)

- Status: Applied
- Source: Variant 3 Section 6 (globs); Variant 2 Section 6 (head-bound rows); Variant 1 D6.3 (cap of 3); Shared decision 13
- Target: Base D6.2 and D6.3
- Before: reuse only if `when` is not `every` and no changed path matches; cap of 3 fix rounds
- After: default is rerun; Q5, Q6 and failed rows always rerun; `paths:` rows reuse only with ancestor evidence and no matching path; the other 15 `every` rows rerun unless every changed path is on the short no-effect list (`.dev/**`; `docs/**` except the two test-pinned release and branch-protection docs); `record.sh` prints `CURRENT`, `STALE`, `RERUN`; a round is one rerun cycle after fix PRs merged and the head moved, counted as distinct heads tested less one; cap 3 then owner decides
- Provenance tag: Variant 3 (backend), Section 6 globs and Variant 2 (analyzer), Section 6 head-bound rows: merged per Change #24; Base (original, modified): a round is defined (Change #24)
- Self-check: 15 = 17 `every` rows less Q5 and Q6; the two named docs match Shared decision 13. The meaning of `RERUN` (a row that failed on the older head) is my wording of the base's three words, since the plan names the three states without defining them

#### Change 25: Flow-back to daily (base D6.4)

- Status: Applied
- Source: Variant 3 Section 6; Shared decision 15; INV-005, INV-011
- Target: Base D6.4
- Before: go path nothing extra; no-go path `promote.sh flowback`; exception: flow-back as soon as a `hard` row's fix merges
- After: only at the end; go path unchanged; no-go or `--supersede` path opens the PR as a merge commit pinned with `--match-head-commit`, stops on a conflict, old parent closes only after it merged; zero-fix candidate still needs the PR (empty content diff); next promotion refused until it merged; review risk stated; `hard` exception deleted
- Provenance tag: Variant 3 (backend), Section 6: flow-back at the end only; base exception for a fixed `hard` row deleted (Change #25)
- Self-check: no sentence keeps the immediate flow-back exception; D2.2 and D2.7 are named as they exist in the base

### Part C (sections 7 to 12)

#### Change 26: Coder pin and Coder rows before the template exists

- Status: Applied
- Source: V3 section 7 (skill only reads the pin and prints the commands); V1 D7.2 (stand-in); Shared decision 14
- Target: Base D7.1, D7.2 (table C1 to C6 kept word for word)
- Before: D7.1 had the skill run `gh workflow run` after asking; D7.2 left S9 MISSING until P5 or a waiver
- After: D7.1 reads the pin and prints two commands, runs neither, rows need `coder_pin=match`; D7.2 stand-in with `where=stand-in`, S9 `n/a` with no waiver, a stand-in row without evidence is MISSING
- Provenance tag: `Variant 3 (backend), Section ref: 7, merged per Change #26`; `Base (original, modified)` on D7.2
- Self-check: row list S1, S2, S3, S5, S6, S9, M2 kept; no waiver path for "not built yet"; UNVERIFIED line kept.

#### Change 27: The record, its fields and how `release` reads it

- Status: Applied
- Source: V1 D8.1 to D8.5; V3 section 8; V2 section 8; Shared decisions 8 and 9
- Target: Base D8.2, D8.3, D8.4, D8.5 (D8.1 kept, shortened); new D8.7
- Before: `computed` plus `owner_decision`, `by_criterion`, `RECORD none|stale|nogo|incomplete|forged`, `check <40-hex>` argument, five checks
- After: fields add `verdict` and per-row `comment_id`, `result_sha256`; `check --staging --remote --repo [--head]` with exit 0, 1, 2 and the 8 tokens of Shared decision 8; refuse rule; `--head` pinned to `--match-head-commit`; D8.7 list of what brief 3 must accept
- Provenance tag: `Variant 3 (backend), Section ref: 8; Variant 2 (analyzer), Section ref: 8; merged per Change #27`
- Self-check: token list equals Shared decision 8 (none, head_moved, nogo, incomplete, author_untrusted, row_changed, scorecard_version, read_failed). Two executor choices to confirm: (a) I added a `not_applicable: [{row, reason}]` field so an `n/a` row and its reason are recorded and `check` can recompute; (b) the decision gives no token for a recomputed verdict of FAIL or for a written `verdict` that differs from the recomputed one, so I mapped FAIL to `nogo` and the mismatch to `row_changed`. Both stay inside the fixed token list; change them if the lead wants other wording.

#### Change 28: Closing issue 429 and the parent

- Status: Applied
- Source: V1 D8.6; V2 section 8; INV-020
- Target: Base D8.6
- Before: the skill's PR carried `Closes #429`; parent closed by `release` at the tag
- After: 429 closes through `/sc:closeout` after negative-case tests and one scratch rehearsal, closing note lists three uncovered items (`Test` issue type, staging ruleset, `Tests` trigger); parent stays open until `release` tags; closing at go is named as lifting the one-candidate guard
- Provenance tag: `Base (original, modified): D8.6 replaced per Change #28`
- Self-check: no `Closes #429` remains; the parent closes at the tag only.

#### Change 29: Boundary with post-release and the registration list

- Status: Applied
- Source: V1 sections 9 and 10; V2 sections 9 and 10; V3 section 10
- Target: Base sections 9 and 10
- Before: post-release read nothing from release-testing; registration list without negative record tests or fake `gh` and `git`
- After: workstream C tests the tag URL and may read the record URL (optional); registration adds negative record tests, fake `gh` and thin `git` wrapper (confirmed: `tests/skills/test_closeout_protocol.py` does this), a no-branch-name check, and the `grep -rn 'src/superclaude'` line last
- Provenance tag: `Base (original, modified)` on both sections
- Self-check: live checks on 10 Dec. `_EXPECTED_IDS` exists (`tests/core/test_how_we_work_routing_table.py:58`, subset check, no edit needed for a new row); `_OTHER_COMMANDS` exists (line 27, equality, no edit for a job row); the model-alias test exists (`tests/skills/test_model_alias_policy.py`, `test_frontmatter_model_is_an_alias_when_present`); `_POST_REFRESH_ADDITIONS` at `test_routing_refresh.py:37` and `NEVER_AS_WORKER` at `test_worker_contract.py:978` (the base said 974-986; the tuple now starts at 978); `WORKER-CONTRACT.md:24` holds the never-as-worker list. Whether the worker-contract test pins `gh` lines of scripts stays UNVERIFIED (it names closeout's two scripts at lines 2890 and 2892).

#### Change 30: Deliberately left out and open questions

- Status: Applied
- Source: V1, V2, V3 sections 11 and 12; plan table "Changes NOT Being Made"; S-010
- Target: Base sections 11 and 12
- Before: section 11 had 13 bullets; section 12 had 9 questions
- After: section 11 is the de-duplicated union in four groups (every row of the plan table plus the V2 and V3 lists); section 12 has 12 questions in the order of Change 30, each with "Recommend:" and one line per answer, plus an UNVERIFIED paragraph
- Provenance tag: `Base (original, modified): union ... per Change #30`
- Self-check: 12 questions (cap is 12); question 4 carries the "not yet" recommendation; question numbers cited in sections 7 and 11 (7, 8, 3, 4, 1) match.

### Post-merge fixes

Decided by the orchestrator after the contradiction rescan (`merge-parts/rescan.md`) and the invariant re-check (`debate/invariant-recheck.md`). Cycle 1: F1 to F17 (after the first rescan and re-check). Cycle 2: G1 to G3 (by hand) and G4 to G12 (after the second pass and second re-check).

#### Fix F1 (RS-001, NEW-001, RS-002, NEW-002, NEW-007)

- Status: Applied
- Where: D1.2 (text, resume table, new "How a rerun reaches the parent" paragraph), D2.5 (intro, step 1), D2.7 (lock sentence, flow-back bullet), D8.4 (`just-closed` removed)
- Before: `--commit` defaulted to the daily tip and named `X` on every run; resume table had 5 rows, rows 3 and 4 ran the full D2.5 check; no flow-back rows; "open or just-closed candidate parent".
- After: `X` comes from the open candidate (PR head, bookmark, or PR number in the parent marker `promo=<n>`); `--commit` only starts a candidate or must equal its `X`, else `candidate_open`; rows 3 and 4 skip D2.5 steps 1 to 5 and rerun steps 10 and 11 from the merged PR first; new rows 6 (open flow-back PR: wait) and 7 (merged flow-back, old parent open: close it, continue with new `--commit`); `--supersede` starts the close-out and is not a state; parent reached via the PR with head `promote-<sha7>` then an EXACT search for the marker string; D8.4 reads the open candidate parent.

#### Fix F2 (RS-003)

- Status: Applied
- Where: D8.2 (code block and the note after it), D5.2 (second bullet), D7.2
- Before: top-level `not_applicable: [{row, reason}]`; D5.2 and D7.2 said "marked `n/a`".
- After: per-row `not_applicable: <reason>` inside `rows` (status SKIP with the reason); the row stays in `rows` but leaves selection and score; `record.sh build` sets it only from `coder_template: none` for S9; D5.2 and D7.2 reworded to match.

#### Fix F3 (RS-004)

- Status: Applied
- Where: D6.2 (item 3 tail and the print-label paragraph), D7.1
- Before: `record.sh` printed `CURRENT`, `STALE`, `RERUN`; D7.1 Coder rows "stay `RERUN`".
- After: `CURRENT` and `RERUN` are print labels of `record.sh build`; stored status of a row that must rerun is `STALE` (has a PASS or FAIL for an older head) or `MISSING` (has none); D7.1 says "stay `STALE` or `MISSING`".

#### Fix F4 (RS-005)

- Status: Applied
- Where: D4.2, D7.1
- Before: D7.1 required `coder_pin=match`, not in the evidence format; stand-in rows could not carry it.
- After: D4.2: rows with `where = Coder test template` carry `coder_pin=<40-hex>` checked by `record.sh result` against the staging head; stand-in rows carry `where=stand-in` instead; D7.1 applies only once P5 exists.

#### Fix F5 (RS-006)

- Status: Applied
- Where: D4.2
- Before: N must equal the number of `- [ ]` lines.
- After: N must equal the number of checkbox lines, `- [ ]` and `- [x]` both counted.

#### Fix F6 (RS-007)

- Status: Applied
- Where: section 4 table, `when` cells of S6 and M2
- Before: S6 "paths as S2, `agents/**`, `skills/**`, or over 50 commits since the release tip (D4.3)"; M2 "paths as M1".
- After: S6 `paths:` followed by the S2 globs plus `src/superclaude/agents/**`, `src/superclaude/skills/**` ("or over 50 commits" dropped); M2 `paths: hooks/scripts/codegraph*, cli/install_codegraph.py` (the M1 globs).
- Note: the S2 cell itself lists "settings templates" as its third item, which is not a glob. I copied it unchanged into S6 and did not invent a glob. A later pass may want a real glob there.

#### Fix F7 (RS-009)

- Status: Applied
- Where: D2.8 (heading line, P6 row), D8.6, section 12 question 12
- Before: every prerequisite due before the first run except P5; P6 "Due also before issue 429 closes"; question 12 "Is the first real candidate a scratch-repository rehearsal?" with "No: the first real promotion is the rehearsal".
- After: P6 is due before issue 429 closes, not before the first real run (D2.8, D8.6 and question 12 agree); question 12 is "Does a scratch-repository rehearsal come before the first real promotion?" with the Yes and No lines as instructed (429 stays open until a rehearsal has run).

#### Fix F8 (RS-010)

- Status: Applied
- Where: D4.3 step 1, D6.2 item 3
- Before: "17 rows"; "The 15 other `every` rows (17 less Q5 and Q6)".
- After: "17 rows (16 while S9 is `n/a`)"; "(17 less Q5 and Q6; 14 while S9 is `n/a`)".

#### Fix F9 (RS-011, NEW-008)

- Status: Applied
- Where: D3.2, D5.6, D5.2 (extras bullet), D4.3 item 5
- Before: "the catalogue has at most 30 rows"; parse test had no exemption; extras not mentioned in the score.
- After: the catalogue file has 30 rows and a run may add owner extras `X1`, `X2` named in chat (no `--extra` flag); the D5.6 parse test exempts `X<n>` ids; D5.2 says extras count in the score with the weight of the `blocks` value the owner chose.

#### Fix F10 (RS-012)

- Status: Applied
- Where: D8.2 code block
- Before: `selected_by: [every, paths:<glob hits>, count:<n>, judgment:<reason>]`
- After: `selected_by: [every, paths:<glob hits>, count:<n>, version: major|minor|none, judgment:<reason>]`

#### Fix F11 (RS-013)

- Status: Applied
- Where: section 0 (second paragraph), D5.2, D4.3 step 3, D6.3
- Before: the 90, 50 and 3 had no pointer to section 0; section 0 did not say why A7 is `hard`.
- After: "(section 0)" added after the 90, the 50 and the 3; section 0 adds "A7 is `hard` for the fork-only rule (a safety rule), not because of the ranking."

#### Fix F12 (RS-014)

- Status: Applied
- Where: section 9, item 4
- Before: "has the same four parts (FTC 3)"
- After: "has the same four parts plus Evidence format and Boundaries (FTC 3)"

#### Fix F13 (RS-015)

- Status: Applied
- Where: D4.4 (first bullet, dropped list), section 9 item 1
- Before: owned "user and sysop hand tests" with no sysop row and no mention in the dropped list.
- After: both places say the old sysop guide steps that still matter are covered by U1 to U4 and A1 to A8, and a sysop-only step the owner wants becomes one more row.

#### Fix F14 (NEW-003)

- Status: Applied
- Where: D8.4 (token list and the sentence after it), D8.2 (note on `comment_id` and `result_sha256`)
- Before: `row_changed` fired only for a missing or changed evidence comment or a verdict mismatch; WAIVED rows had no bound comment.
- After: `check` parses the `RESULT` line of each hashed evidence comment and compares PASS, FAIL or SKIP with the row's `status`; a WAIVED row carries the `comment_id` and hash of its `WAIVE` comment and is verified the same way; any mismatch or missing comment gives `row_changed`.

#### Fix F15 (NEW-004)

- Status: Applied
- Where: Q5 `how` cell. D6.2 has no CI sentence, so nothing changed there.
- Before: Q5 needed a `success` run of `Tests` for `<M>`; no rule on attempts.
- After: for the CI part the newest attempt of the `Tests` run for `<M>` decides (G2, `docs/developer-guide/release-procedure.md` line 126, confirmed live); a failed run may be run again and the rerun is a new attempt; two push runs for one attempt: ask the owner.

#### Fix F16 (NEW-005, INV-014)

- Status: Applied
- Where: D6.1
- Before: "merged with `/sc:pr-submit --monitor 3 --base <staging>`: that mode reads CI ..."
- After: the PR is opened with `/sc:pr-submit --monitor 3 --base <staging>` (reads reviews and CI and fixes; does not itself merge; UNVERIFIED beyond the merge-guard text in `src/superclaude/commands/pr-submit.md`); the skill merges a fix PR with the D2.1 line (head pinned, same banned options) only when the newest `Tests` attempt for the PR head is `success`, or a person merges; a PR into staging from anyone else while a candidate is open is outside the rules and moves the head (Q5 fails, `check` refuses `head_moved`). No other place carried the "merged with" claim (grep checked).

#### Fix F17 (NEW-006)

- Status: Applied
- Where: D6.2 item 3
- Before: no-effect list was `.dev/**` and `docs/**` except two pinned docs.
- After: the no-effect list is `.dev/**` only; added "A docs-only fix still reruns the `every` rows by design: they are cheap, and fix PRs always add a changelog line (D2.6)."

#### Fix G1 (NAF-001)

- Status: Applied
- Where: "How a rerun reaches the parent" (after D1.2), D2.7 first sentence, D1.2 resume table row 1
- Before: a plain rerun reached the parent only through `promote-<sha7>`; "open" had three sources, so after step 11 and before the parent existed nothing was open.
- After: a plain rerun takes the newest promotion merge on the staging history, reads its PR number and searches the exact marker; "open" has a fourth source (newest promotion merge whose parent is missing or open); row 1 requires that merge to have a closed parent.

#### Fix G2 (NAF-002)

- Status: Applied
- Where: D6.1, Q5 cell
- Before: Q5 and `fixes` assumed fix PRs could be told from foreign merges, with no marker.
- After: a fix PR's body carries `candidate #<parent>`; `record.sh build` counts only those as fixes; any other merge after `M` is foreign and fails Q5.

#### Fix G3 (NAF-003)

- Status: Applied
- Where: D8.4 token `row_changed`
- Before: any "missing comment" gave `row_changed`, including rows that legitimately have none.
- After: only a row that carries a `comment_id` can give `row_changed`; MISSING, STALE, SKIP and `not_applicable` rows are not checked that way.

#### Fix G4 (RS-017, RS-024)

- Status: Applied
- Where: D2.5 step 6 and step 10 (table cells), D2.5 tag
- Before: step 6 "Staging tip `T` (recorded)"; step 10 always required `M^1 == T` and `origin/<staging>` is `M`, impossible on a rerun after a fix PR merged.
- After: step 10 First run checks `M^1 == T` (read at step 6), `M^2 == X`, no `M^3`, `tree(M) == tree(X)`, staging is `M`; a rerun (D1.2 rows 3 and 4) checks only `M^2 == X`, no `M^3`, `tree(M) == tree(X)` and `M` is an ancestor of the current staging head, and says why (`T` not stored, no state file). Step 6 now says `T` is kept for step 10 of the same run only. Step 7 writes nothing: D3.4's `parent-link` comment is written right after the parent exists (after step 12), so no such comment exists at step 7, and no new store was added.

#### Fix G5 (RS-018)

- Status: Applied
- Where: D6.2 item 2
- Before: any `paths:` row kept its old PASS when no glob matched.
- After: item 2 ends with the exception: Coder rows (S1, S2, S3, S5, S6, S9, M2, taken from the `where` column) rerun on every new head once P5 exists, because the Coder pin moves with each fix (D7.1).

#### Fix G6 (RS-019)

- Status: Applied
- Where: D8.4 (end of the paragraph after the token list), D8.2 (note after the code block)
- Before: `check` recomputed from the rows and would have honoured `not_applicable` on any row.
- After: `check` accepts `not_applicable` only on S9 and only when the record says `coder_template: none`; on any other row, or on S9 with a template present, it gives `row_changed`; D8.2 says the same next to the field.

#### Fix G7 (RS-020)

- Status: Applied
- Where: section 4 table, `when` cells of S2, S3, S5, S6, S7, S8, M1, M2, A5, A6; D4.3 item 2
- Before: cells mixed `src/superclaude/...` globs with bare ones (`commands/*.md`, `hooks/scripts/codegraph*`, `core/ISSUE-*.md`) and "settings templates".
- After: every glob is from the repo root. "Settings templates" is now `src/superclaude/cli/user_settings_defaults.json` (found under `src/superclaude/cli/`; `install_user_setup.py` loads it, checked live; not UNVERIFIED). Paths for hooks scripts, `core/`, `commands/`, `skills/`, `agents/` and `cli/` were checked to exist. S4 `**/ccsession*`, A8, H1 and the `plugins/**` and `docs/**` globs were already root-relative. D4.3 item 2 states globs are matched against repo-root paths and are data for `select`, not instructions to read an installed primitive (so the section 10 item 10 grep hits are justified).

#### Fix G8 (RS-021)

- Status: Applied
- Where: D1.2 table (row 5 pointer, row 6 wording, new row 8), D2.7 second bullet
- Before: 7 rows; no row said which run opens the flow-back PR or what a NO-GO record does.
- After: row 8 "`--supersede` given, or the newest record is a NO-GO" runs `promote.sh flowback` (D6.4) first, then the D2.7 close-out once that PR has merged; row 6 states it wins over rows 2 to 4 (and over row 8 when a flow-back PR is already open); the table has 8 rows and keeps the old numbers (row 8 appended, so the references to rows 2, 3, 4 and 6 stay valid); row 5 and D2.7 point to row 8.

#### Fix G9 (RS-022)

- Status: Applied
- Where: section 9 item 5
- Before: "`record.sh check` (D8.4) is the only interface" for post-release.
- After: post-release does not call `check` (no open parent exists after the tag, so it would print `none`); workstream C reads the record URL from the closed parent if it wants the record.

#### Fix G10 (RS-023)

- Status: Applied
- Where: D5.3 rule 2, D5.2 first bullet, D8.4
- Before: STALE was "a PASS for an older head"; SKIP always counted 0 and stayed in the division; no rule for STALE in the RESULT-versus-status compare.
- After: STALE is "a PASS or a FAIL for an older head" and the SKIP clause says `not_applicable`; D5.2 says SKIP counts 0 except a row carrying `not_applicable`, which leaves the selection; D8.4 skips the RESULT-versus-status comparison for STALE rows.
- Note: G3 (by hand) said MISSING, STALE, SKIP and `not_applicable` rows carry no `comment_id`. To fit G10 I rewrote the D8.4 `row_changed` text into one consistent list and kept only "MISSING, SKIP and `not_applicable` rows carry no `comment_id`"; a STALE row is simply not compared (its last result is for an older head). The G3 meaning (only a row with a `comment_id` can give `row_changed`) is unchanged.

#### Fix G11 (RS-025)

- Status: Applied
- Where: D7.2, section 12 question 9
- Before: "five blocking Coder rows and a cap of 2 waivers" (twice).
- After: "four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a`" (the `yes` rows with `where` = Coder test template, minus S9); rest of the sentences kept.

#### Fix G12 (RS-014)

- Status: Applied
- Where: section 9 item 4
- Before: "has the same four parts plus Evidence format and Boundaries (FTC 3)"
- After: "covers the four parts of the old guides (preconditions, actions, expected result, pass or fail; FTC 3) inside its Test plan and Acceptance Criteria, and adds Evidence format and Boundaries." I did not check FTC 3 for the four part names; they are the orchestrator's decision.

## Executor notes the orchestrator acted on

- Part A: `no_pr_checks` and `checks_failed` can only be read once the PR exists, so they sit at step 8 (accepted; plan addendum 17c). The file count is 12 files in the skill folder plus the command file (addendum 17d).
- Part B: verdict order is a failed hard or yes row, then INCOMPLETE, then the score (accepted; addendum 17e). Worked cases recomputed by the executor and again by the orchestrator: 66 total weight, 60 of 66 = 90.9, 59 of 66 = 89.4, 63 of 66 = 95.5; light tier 45, 41 of 45 = 91.1, 40 of 45 = 88.9.
- Part C: a per-row `not_applicable` field, and `nogo` for a recomputed FAIL (accepted; addendum 17a, 17b).
- Size: parts ran +48 to +59 percent over the base sections against a +25 percent target. Whole file: see Metadata. Every increase is required content (the resume table, the check contract, the 30-row catalogue with one more column, the union of cuts, 12 questions with answer lines). The design that follows must still meet the brief's ceilings, which apply to the skill files, not to this requirements document.

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: sections 0 to 12 in order, one H1; no level gaps (script check).
- Section ordering: promotion before issues before catalogue before score before fix loop before Coder before record, as in the base.
- Script checks (`merge-parts/validate.py`, output in `merge-parts/validation-3.txt`): 66 pass, 1 fail.
  - FAIL retired term /install-run\.sh/ (fourth script (allowed only in questions and left-out))  [lines [65, 389, 433] in sections ['1', '11', '12']]
  - The one remaining FAIL (`install-run.sh` outside sections 11 and 12) is the pointer in D1.5 to open question 4 (the owner-decided fourth script) and is allowed; the check only knows sections 11 and 12.

### Internal References
- Decision ids referenced are all defined; section references resolve; all row ids named in the text exist in the catalogue table; every refusal token named is in the D2.5 table; all eight `record.sh check` tokens, the three exit codes and the `RECORD ok` line are in section 8 (script checks).
- Counts in the text match the table: 30 rows, 17 `every`, 12 `hard`, 12 `yes`, 6 `no`.

### Contradiction Re-Scan
- First scan by an independent reader (`merge-parts/rescan.md`): 15 findings (High 1, Medium 8, Low 6). All 15 were fixed by F1 to F17 or by the orchestrator's edit to question 6 (RS-008).
- Second pass after cycle 1, and the third and final pass after cycle 2 (the review loop allows three reviews):

Re-read `merged-output.md` (465 lines) after fixes F1 to F17 (log: `log-fix.md`). Line numbers below are lines of the fixed file.

##### (1) Were the 15 first-pass items fixed?

| ID | Fixed? | Evidence (line, 15 words max) |
|---|---|---|
| RS-001 | FIXED | Line 24: `X` comes from the open candidate; line 36 says rerun takes `X` from it. New gap: RS-016. |
| RS-002 | FIXED | Row 3 (line 30) and D2.5 (line 87) now rerun steps 10 and 11 first. New gap: RS-017. |
| RS-003 | FIXED | Per-row `not_applicable` in D8.2 (lines 320, 329), D5.2 (line 233), D7.2 (line 305). New gap: RS-019. |
| RS-004 | FIXED | Line 273: `CURRENT`, `RERUN` are print labels; stored status `STALE` or `MISSING`; D7.1 matches. |
| RS-005 | FIXED | Line 207: `coder_pin=<40-hex>` or `where=stand-in`; line 302 limits D7.1 to after P5. |
| RS-006 | FIXED | Line 207: `- [ ]` and `- [x]` lines both count. |
| RS-007 | FIXED | S6 and M2 `when` cells (lines 187, 192) now start with `paths:`. New gap: RS-020. |
| RS-008 | FIXED | Line 439: question 6 asks whether a failed `no` row may block; D5.3 pointer (line 247) now lands. |
| RS-009 | FIXED | Lines 116, 125, 348, 461 all say P6 is due before 429 closes, not before first run. |
| RS-010 | FIXED | Line 211 "17 rows (16 while S9 is `n/a`)"; line 272 "14 while S9 is `n/a`". |
| RS-011 | FIXED | Line 143 and 215: catalogue has 30 rows, owner extras on top; line 261 exempts `X<n>`. |
| RS-012 | FIXED | Line 319: `selected_by` has `version: major\|minor\|none`; line 215 says owner names extras in chat. |
| RS-013 | FIXED | "(section 0)" now at lines 213, 235, 276; line 16 explains A7 `hard`. |
| RS-014 | PARTLY | Line 364 says "four parts plus" two = six; D3.3 (line 148) lists five headings. |
| RS-015 | FIXED | Lines 220 and 361 say sysop steps are covered by U1 to U4 and A1 to A8. |

Result: 14 FIXED, 1 PARTLY, 0 NOT FIXED. RS-014 is Low and a count of "parts" that FTC 3 defines; I could not check FTC 3, so it stays PARTLY.

##### (2) NEW after the fixes

NEW after the fixes:

| ID | Category | Where (section and line in merged-output.md) | What disagrees (quote both sides, 20 words each) | Severity | Suggested one-line fix |
|---|---|---|---|---|---|
| RS-016 | 4 impossible sequence | D1.2 lines 24, 30, 38 and D2.7 line 111 against D2.5 step 11 (line 101) | D1.2: `X` comes from "the head of the open promotion PR ..., or the bookmark, or" the open parent's marker. Step 11 deletes the bookmark; D2.7: "Crashed before the parent existed: run the same command again". | Medium | After step 11 with no parent there is no open PR, bookmark or parent, so the run is row 1 and `staging_has_unmerged_fixes` refuses. File the parent before step 11, or find the newest merged `promote-*` PR. |
| RS-017 | 4 impossible sequence | D1.2 row 4 (line 31) against D2.5 step 10 (line 100) | Row 4: "The same verify first if the rows are missing". Step 10 requires "`origin/<staging>` is `M`", which is false once any fix PR has merged into staging. | Medium | On a rerun, verify that `M` is an ancestor of the staging head and the first-parent chain holds; require `origin/<staging>` is `M` only before any fix. |
| RS-018 | 1 opposing claims | D6.2 item 2 (line 271) against D7.1 (line 302) and D4.2 (line 207) | D6.2: a `paths:` row "keeps its old PASS" if no glob matches. D7.1: Coder rows "stay `STALE` or `MISSING` until their evidence carries `coder_pin=<40-hex>` equal to the staging head". | Medium | State that Coder rows (S1, S2, S3, S5, S6, S9, M2) are the exception to D6.2 item 2 once P5 exists, or say a kept PASS may carry an older `coder_pin`. |
| RS-019 | 2 field not checked | D8.2 line 329 against D8.4 line 340 | D8.2: `record.sh build` sets `not_applicable` "only from `coder_template: none`" for S9. D8.4: `check` "recomputes verdict and score from the record's own rows". | Medium | Nothing stops a record from carrying `not_applicable` on a `hard` row and `check` would drop it from the score. Make `check` accept it only for S9 with `coder_template: none`, else `row_changed`. |
| RS-020 | 2 token defined differently | D4.3 item 2 (line 212) against `when` cells of S2, S3, S5, S6, M1, M2 (lines 183 to 192) | D4.3: a row is selected when `git diff --name-only` "matches a glob" (repo-root paths). S6: `src/superclaude/hooks/**`; S5: `commands/*.md`; M2: `hooks/scripts/codegraph*`; S2 and S6: "settings templates". | Medium | Cells mix `src/superclaude/...` and bare prefixes, and "settings templates" is not a glob. Write every glob from the repo root (`src/superclaude/commands/*.md`) and give the settings templates a real path. |
| RS-021 | 1 opposing claims | D1.2 table rows 4 to 7 (lines 31 to 34) against D2.7 (lines 108, 110) | D2.7: "No-go, or replaced with `--supersede`: first the flow-back". Table: row 5 says "`--supersede` is the way out"; no row says which run opens the flow-back PR, or what a NO-GO record does. | Medium | Add a row: open candidate with `--supersede`, or a NO-GO record, runs `promote.sh flowback`. Say row 6 wins over row 4 when a flow-back PR is open, and that D2.7's "three things" become four. |
| RS-022 | 1 opposing claims | D9 item 5 (line 365) against D8.4 (line 335) and D8.7 item 4 (line 355) | D9: "`record.sh check` (D8.4) is the only interface" for post-release, which runs after the tag. D8.4: reads "the open candidate parent"; D8.7: `release` closes the parent at the tag. | Low | After the tag `check` finds no open parent and prints `none`. Say post-release reads the record URL from the closed parent and does not call `check`. |
| RS-023 | 2 token defined differently | D5.3 rule 2 (line 245) and D5.2 first bullet (line 232) against D6.2 (line 273), D8.2 (line 329) and D8.4 (line 340) | D5.3: STALE is "a PASS for an older head". D6.2: STALE has "a PASS or FAIL". D5.2: SKIP "count 0 and stay in the division"; D8.2: an `n/a` row has status SKIP and leaves the score. | Low | Say STALE covers a PASS or a FAIL; except `not_applicable` rows from the SKIP rule; and let `check` skip the RESULT-versus-status compare for STALE rows. |
| RS-024 | 4 impossible sequence | D2.5 step 6 and step 10 (lines 96, 100) against D1.2 "no state file" (line 24) | Step 6: "Staging tip `T` (recorded)". Step 10: "`M^1 == T`". On a rerun the rows read the merged PR only, so `T` is not stored anywhere. | Low | Name where `T` is kept (a PR comment written at step 7), or say the rerun checks only `M^2 == X`, `tree(M) == tree(X)` and that `M` is an ancestor of staging. |
| RS-025 | 3 numbers | D7.2 (line 305) and question 9 (section 12) against S9 `n/a` (line 305) | D7.2: S9 "leaves the selection" yet "five blocking Coder rows and a cap of 2 waivers would make every early go impossible". Without S9 there are four. | Low | Say "four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a`" in D7.2 and question 9. |

##### (3) Verdict

Counts of the NEW table: High 0, Medium 6 (RS-016 to RS-021), Low 4 (RS-022 to RS-025). Total 10. Categories: 1 opposing claims 3 (RS-018, RS-021, RS-022); 2 token or field 2 (RS-020, RS-023); 3 numbers 1 (RS-025); 4 impossible sequence 3 (RS-016, RS-017, RS-024); 5 retired base rule 0 (re-grepped: `computed`, `agent-here`, `agent-worker`, `just-closed`, the six-criterion table and `Closes #429` appear only as dropped or negated).

Verdict: no High items after the fixes. The 15 first-pass items are 14 FIXED and 1 PARTLY (RS-014, Low). The 6 new Medium items are all gaps in the resume path (RS-016, RS-017, RS-021), the Coder rerun rule (RS-018), the `check` recompute (RS-019) and the glob cells (RS-020).

##### Third pass

Re-read the changed parts of `merged-output.md` (466 lines) after fixes G1 to G12 (log: `log-fix.md`): D1.2 and its table, D2.5, D2.7, the section 4 table, D4.2, D4.3, D5.2, D5.3, D6.1, D6.2, D7.1, D7.2, D8.2, D8.4, section 9 and question 9. Judged strictly: the rule must be in `merged-output.md`. Line numbers are lines of the 466-line file.

| ID | Fixed? | Evidence (line, 15 words max) |
|---|---|---|
| RS-014 | FIXED | Line 365: no count of parts conflicts with D3.3 now. The four part names were not checked against FTC 3. |
| RS-016 | FIXED | Lines 39 and 109: newest promotion merge is a fourth source, so the window after step 11 is covered. |
| RS-017 | FIXED | Line 101: a rerun checks `M^2`, no `M^3`, tree, and `M` ancestor of staging head. |
| RS-018 | FIXED | Line 272: Coder rows (S1, S2, S3, S5, S6, S9, M2) rerun on every new head once P5 exists. |
| RS-019 | FIXED | Lines 330 and 341: `check` accepts `not_applicable` only on S9 with `coder_template: none`, else `row_changed`. |
| RS-020 | FIXED | Lines 184 to 199, 213: every glob is from the repo root; the settings path is a real file. |
| RS-021 | FIXED | Line 35 row 8 runs `promote.sh flowback` on `--supersede` or NO-GO; line 33 row 6 wins; line 109 says four things. |
| RS-022 | FIXED | Line 366: post-release does not call `check`; it reads the record URL from the closed parent. |
| RS-023 | FIXED | Lines 233, 246, 341: STALE is PASS or FAIL; SKIP exception for `not_applicable`; STALE skips the compare. |
| RS-024 | FIXED | Lines 97 and 101: `T` is kept for step 10 of the same run only; a rerun does not use it. |
| RS-025 | FIXED | Lines 306 and 454: "four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a`". |
| NAF-001 | FIXED | Lines 28, 39, 109: row 1 needs the newest promotion merge's parent closed; merge found by `--first-parent --merges`. |
| NAF-002 | FIXED | Lines 181 and 267: a fix PR body carries `candidate #<parent>`; any other merge is foreign and fails Q5. |
| NAF-003 | FIXED | Line 341: only a row that carries a `comment_id` is checked; MISSING, SKIP, `not_applicable` rows are not. |

Result: 14 FIXED, 0 PARTLY, 0 NOT FIXED.

NEW after cycle 2 (High items, or two sections that now say opposite things): none. I looked for opposite statements between D1.2 rows 1 to 8 and D2.7, D6.2 item 2 and D7.1, D8.2 and D8.4, D6.1 and Q5, and section 9 item 5 and D8.4, and found none. Not reported by instruction (Low wording): D8.4 says SKIP rows carry no `comment_id` while D4.2 allows a `RESULT ... SKIP` comment; line 24 does not list the newest promotion merge among the sources of `X`.

Verdict: CLEAN (0 High; all 14 re-checked items FIXED).

### Invariant Re-Check (fault-finder, Round 2.5 items against the merged text)
- First re-check (`debate/invariant-recheck.md`): of the original 20, 16 ADDRESSED, 4 PARTIAL (INV-001, INV-005, INV-014, INV-017), 0 UNADDRESSED; 8 new findings (1 HIGH, 4 MEDIUM, 3 LOW), all handled by F1 to F17.
- Second re-check after the fixes:

Read against merged-output.md at 465 lines and merge-parts/log-fix.md (F1 to F17).

| ID | Status now | Evidence (line or section, 15 words max) |
|----|------------|----------|
| INV-001 | ADDRESSED | Line 36: "So a rerun never refuses itself: it takes `X` from the open candidate". Rows 3 and 4 skip steps 1 to 5 (lines 30-31, 87). |
| INV-005 | PARTIAL | Line 284: "Risk, not solved here". Still an owner question 8 (line 448); no rule lets a one-login no-go finish. |
| INV-014 | ADDRESSED | Line 266: skill merges a fix PR "only when the newest `Tests` attempt for the PR head is `success`". A person merging, or a third party, is detected by Q5 and `head_moved`, not blocked. |
| INV-017 | PARTIAL | Line 67: "UNVERIFIED: whether a claimed worker can run a test row at all". P6 (line 125) is now due only before 429 closes, not before the first real run. |
| NEW-001 | ADDRESSED | Line 87: "the run skips steps 1 to 5 ... reruns steps 10 and 11 first, read from the merged PR". |
| NEW-002 | ADDRESSED | Rows 6 and 7, lines 33-34: open flow-back PR waits; merged flow-back closes the old parent. |
| NEW-003 | ADDRESSED | Line 340: "`check` ... parses the `RESULT` line of each hashed evidence comment and compares". WAIVED rows hash the `WAIVE` comment. |
| NEW-004 | ADDRESSED | Line 180 (Q5): "the newest attempt of the `Tests` run for `<M>` decides ... a rerun is a new attempt". |
| NEW-005 | ADDRESSED | Line 266: "does not itself merge"; "The skill merges a fix PR into staging with the D2.1 merge line". |
| NEW-006 | ADDRESSED | Line 272: no-effect list is ".dev/**" only; "A docs-only fix still reruns the `every` rows by design". |
| NEW-007 | PARTIAL | Line 38: reach the parent "through the promotion PR whose head is `promote-<sha7>`". That needs a sha7 a plain rerun does not have (see NAF-001). "Just-closed" is gone, line 340. |
| NEW-008 | ADDRESSED | Lines 143, 215, 234, 261: extras `X1`, `X2` counted in the score and exempt from the parse test. |

##### NEW after the fixes

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| NAF-001 | state_variables | A plain rerun (no `--commit`) finds the open candidate when no promotion PR is open and no bookmark exists, and also in the window after the bookmark is deleted and before the parent is filed. | UNADDRESSED | MEDIUM | Line 24 takes `X` from "the head of the open promotion PR, or the bookmark, or the head of the promotion PR whose number is in the open parent's marker"; line 38 reaches the parent only through `promote-<sha7>`. In the long steady state of testing (merged PR, bookmark deleted, parent open) a plain run has no sha7 and no rule to list open issues by marker prefix. Line 108 defines "open" as an open PR, a bookmark or an open parent, so after step 11 (line 101) and before the parent exists nothing is open: row 1 applies (line 28) and step 2 refuses `staging_has_unmerged_fixes` (line 92). Fix: say that the run lists open issues for the marker prefix `sc:release-testing candidate` first, and that the parent is filed before the bookmark is deleted. |
| NAF-002 | interaction_effects | Q5 can tell which first-parent commits after the promotion are "merged fix PR[s]" (line 180) and so can fail on a foreign PR (line 266). | UNADDRESSED | MEDIUM | The skill has no state file (line 24, line 390). Nothing marks a PR as a fix PR: no label, no body marker, no field of the record other than `fixes` (line 324), which is written by `record.sh build` from the same unmarked history. Q5 is `hard` and never waived (line 247), so either it passes any PR or fails every fix. Needed: a fix PR carries the row issue number in its body and `build` reads it, or `fixes` is built from PRs the skill merged. |
| NAF-003 | interaction_effects | `row_changed` does not fire for rows that legitimately have no evidence comment. | UNADDRESSED | LOW | Line 340: `row_changed` when "a row's evidence or `WAIVE` comment is missing". Line 329 says a row with no evidence and no waiver carries no `comment_id`, and a `not_applicable` row (S9) has none by design (line 233). The text does not exempt MISSING, STALE and `not_applicable` rows from "missing comment", so `check` could refuse an honest INCOMPLETE or S9 record with the wrong token. Harm is small: it fails closed. |

##### Second summary

- **Re-checked (12)**: ADDRESSED 9, PARTIAL 3 (INV-005, INV-017, NEW-007), UNADDRESSED 0.
- **NEW after the fixes (3)**: UNADDRESSED 3 (HIGH 0, MEDIUM 2, LOW 1).
- **HIGH not ADDRESSED**: none.

## Summary
- Total changes planned: 30
- Successfully applied: 30
- Failed: 0
- Skipped: 0
- Post-merge fixes: 29 applied of 29 (F1 to F17, G1 to G12), in two fix cycles; the third review (the last the loop allows) found 0 open
- Post-merge validation: see the second re-check and second pass above; script checks 66 pass, 1 fail (allowed pointer)
