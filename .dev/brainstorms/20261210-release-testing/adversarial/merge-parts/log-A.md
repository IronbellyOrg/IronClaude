# Merge Log, Part A (front matter, sections 0 to 3)

Executor: merge-executor for part A. Plan: `refactor-plan.md` Changes 1 to 14. Base: Variant 1 sections 1 to 3 (lines 1 to 94).

## Per-change entries

### Change 1: Evidence-limits section
- **Status**: Applied
- **Source**: V2 section 0 ("How much data there is", "What found defects"; live-recheck list left out)
- **Target**: New Section 0 before Section 1
- **Before**: No such section
- **After**: Two short paragraphs (8 lines) say every weight, threshold and tier is judgment; the 90, 50 and 3-round numbers cite section 0
- **Provenance**: `<!-- Source: Variant 2 (analyzer), Section ref: 0, merged per Change #1 -->`
- **Self-check**: structure ok (heading `## 0.`); no ids cited; no contradiction

### Change 2: One re-entrant command with a resume table
- **Status**: Applied
- **Source**: Base D1.2; Shared decision 10; V3 section 2
- **Target**: D1.2 replaced; candidate identity added to D3.2
- **Before**: One sentence: the run reads the parent, staging head and evidence, `--supersede` replaces an open candidate (the lock in D2.7 refused any second run)
- **After**: Same flags, plus a 5-row table (nothing open; same sha mid-promotion; merged and no parent; open parent; different sha gives `candidate_open`); a rerun never refuses itself
- **Provenance**: `<!-- Source: Base (original, modified): resume table so the lock and a rerun no longer collide (Change #2) -->`
- **Self-check**: structure ok; refs D2.5, D2.7, D3.2, D3.4 exist; `candidate_open` is in the D2.5 table (step 1); no contradiction with D2.7

### Change 3: Who runs a row and who posts evidence
- **Status**: Applied
- **Source**: V2 sections 1 and 3; V3 `result` subcommand; INV-017; Shared decision 3
- **Target**: D1.5, D1.6, D3.3, D3.6 (the `who` word)
- **Before**: `agent-here`, `agent-worker`, `human`; claimed workers post evidence
- **After**: `who` is `agent` or `human`; the skill's session posts every evidence comment through `record.sh result`; a worker returns a result file; `--claim` of a row still expected to work, the worker path UNVERIFIED until the P6 rehearsal. I read `sc-issue-protocol/SKILL.md` line 92 live (the orchestrator is the only writer to GitHub) and line 17 (`--claim` is started through the coordinator); I worded the citation to those lines
- **Provenance**: `<!-- Source: Base (original, modified): one poster of evidence; workers cannot write to an issue (Change #3; INV-017; Variant 2 sections 1, 3) -->`
- **Self-check**: structure ok; refs D2.8 P6, D3.3, D3.5 exist; `record.sh result` named in the D1.3 table; no remaining `agent-here` or `agent-worker` in part A

### Change 4: Files table and scripts
- **Status**: Applied
- **Source**: Base D1.3; closeout checks of V2 and V3
- **Target**: D1.3
- **Before**: 12 files, 3 scripts, ceiling "13 files"; `record.sh` has `build`, `post`, `check`
- **After**: Same 12 files and 3 scripts; closeout stated as 13 files with one 12-line data file in `scripts/`, `settle.sh` 1338 lines, line budgets are guidance not a ceiling; `record.sh` adds `result`; `file-tests.sh` adds `status`; `templates/catalogue.md` loses the criteria table
- **Provenance**: `<!-- Source: Base (original, modified): result, check, status subcommands; closeout count (Change #4) -->`
- **Self-check**: structure ok; the table lists 13 paths: the command file plus 12 files in the skill folder (SKILL.md, 3 refs, 5 templates, 3 scripts); I made the heading say so, because the base's "12 files" excluded the command file without saying it; no fourth script

### Change 5: Promotion `check`, steps table, refusal tokens
- **Status**: Applied
- **Source**: V3 section 2; Base D2.5 (12 steps, step 10 verification); Shared decision 11
- **Target**: D2.2 (precondition against `X`, with a token) and D2.5 (one table)
- **Before**: D2.2 tested against the daily tip; D2.5 a numbered list with no tokens
- **After**: D2.5 is a 12-row table (step, reads first, writes once, token) in V1's order; tokens: `wrong_remote`, `merge_commit_off`, `candidate_open`, `no_staging`, `staging_has_unmerged_fixes`, `not_on_daily`, `no_new_tree`, `version_mismatch`, `version_already_tagged`, `no_pr_checks`, `checks_failed`, plus step 9 to 11 tokens `review_required`, `merge_unconfirmed`, `tree_differs`, `branch_moved` (from V3 section 2). Wording note for the orchestrator: Shared decision 11 says `check` runs before any write and also lists `no_pr_checks` and `checks_failed`; the `Tests` run can only be read after the PR exists, so I put steps 1 to 5 as the pure `check` and steps 8 to 11 as refusals after the first write that leave the PR in place and resume
- **Provenance**: `<!-- Source: Variant 3 (backend), Section ref: 2, merged per Change #5; steps and verification from Base D2.5 -->`
- **Self-check**: structure ok; every token named in part A appears in the D2.5 table (grep run); step 10 keeps `M^1`, `M^2`, no `M^3`, `tree(M) == tree(X)`

### Change 6: Bookmark branch and the merge pause
- **Status**: Applied
- **Source**: Base D2.3, D2.4
- **Target**: D2.3, D2.4
- **Before**: Bookmark deleted after merge; leftover race caught by step 10
- **After**: Bookmark deleted only when its tip is still `X`; D2.4 adds that `candidate_open` covers two sessions on different shas and the same sha resumes
- **Provenance**: `<!-- Source: Base (original, modified): one sentence on the bookmark name and when it is deleted (Change #6) -->` and `<!-- Source: Base (original, modified): added that the post-merge check and candidate_open cover the leftover races (Change #6) -->`
- **Self-check**: structure ok; step 10 of D2.5 exists; no contradiction

### Change 7: One candidate at a time, previous candidate, flow-back before supersede
- **Status**: Applied
- **Source**: Base D2.7; V3 sections 2 and 6; Shared decisions 10 and 15
- **Target**: D2.7
- **Before**: One marker-based lock; flow-back, then `--supersede`
- **After**: Lock is three things (open promotion PR, `promote-*` bookmark, open parent); same sha resumes, different sha gives `candidate_open`; three endings (released, no-go or supersede with the flow-back first, crashed before the parent existed); old parent and open sub-issues close as not planned only after the flow-back PR merged; zero-fix candidate still needs the (empty-content) PR; flow-back skipped only when staging is already an ancestor of daily (my reading of "the promotion never merged", not in the plan text)
- **Provenance**: `<!-- Source: Base (original, modified): three-part lock, flow-back before the old parent closes, zero-fix case (Change #7; ...) -->`
- **Self-check**: structure ok; refs D1.2, D6.4, D8.6 exist (D6.4, D8.6 are in other parts, base ids); `staging_has_unmerged_fixes` is in the D2.5 table

### Change 8: Prerequisites table
- **Status**: Applied
- **Source**: Base D2.8; INV-004, INV-005
- **Target**: D2.8
- **Before**: P1 to P6 with "evidence it is missing today", no owner
- **After**: Same six rows plus an Owner column (P1 to P3 identity-file slice 1 or one separate issue; P4 identity-file slice 1; P5 the Coder-repo issue and not due before the first run; P6 whoever builds the skill, also due before 429 closes); a lead line says the skill fails with `no_staging` or `no_pr_checks` until P1 to P3 land; a paragraph states the flow-back review risk (daily ruleset needs 1 approving review, one admin-role bypass, read live in `.github/rulesets/`; the skill's login cannot approve its own PR). "Due" is stated in the heading and the P5 and P6 rows instead of a separate column, to save size
- **Provenance**: `<!-- Source: Base (original, modified): an owner and a due point per prerequisite; daily-ruleset review note (Change #8; INV-004, INV-005) -->`
- **Self-check**: structure ok; refs D7.2, D8.6, D1.6 exist; tokens `no_staging`, `no_pr_checks` in D2.5; I did not name the daily branch (file named only as `.github/rulesets/`)

### Change 9: Version bump placement without a fallback
- **Status**: Applied
- **Source**: Base D2.6; V3 Decision 3
- **Target**: D2.6
- **Before**: Bump lands on daily first; fallback prep PR into staging with `post_test_paths`
- **After**: Same placement; the fallback and `post_test_paths` are removed; a candidate with disagreeing version places or an already-tagged version is refused (D2.5 step 5); section 11 is named as the place for "considered and cut" (part C writes it)
- **Provenance**: `<!-- Source: Base (original, modified): fallback to a prep PR into staging dropped (Change #9; Variant 3 Decision 3) -->`
- **Self-check**: structure ok; `version_mismatch` and `version_already_tagged` are in the D2.5 table; the section 11 and 12 pointers depend on part C

### Change 10: Install and upgrade rows stay model-run, hazards as notes
- **Status**: Applied (part A share only)
- **Source**: Base D1.5, D4.1 U1 to U4; V2 section 1 hazards
- **Target**: D1.5 (done here); the U1 to U4 `how` cells belong to part B (section 4)
- **Before**: D1.5 had no hazards
- **After**: D1.5 names the three hazards (`claude` auto-updater, false `REAL_HOME_CHANGED`, codegraph download failure) and says no fourth script; `install-run.sh` is left to the owner (section 12 question, part C)
- **Provenance**: `<!-- Source: Base (original, modified): who has two values; install rows stay model-run with hazard notes (Changes #3, #10; Variant 2 section 1) -->`
- **Self-check**: structure ok; the U1 to U4 cell edit is for the part B executor; no contradiction with D1.3

### Change 11: Sub-issue read-back and repair
- **Status**: Applied
- **Source**: V3 section 3 (REST read-back); V2 `orphan`
- **Target**: D3.2 commands block
- **Before**: `gh issue view <P> --json subIssues,subIssuesSummary` plus per-sub `--json parent` and a repair
- **After**: Kept `--type Test --parent <P>`; read-back is the REST list `gh api repos/IronbellyOrg/IronClaude/issues/<P>/sub_issues --paginate`; per-sub `--json parent`; after one re-read `orphan <S>` is printed, repair `gh issue edit <S> --parent <P>`, read back again; chain still UNVERIFIED until P6; `gh` 2.103.0 lists the three flags
- **Provenance**: `<!-- Source: Base (original, modified): REST read-back, orphan, candidate identity (Changes #2, #11; Variants 3 and 2 section 3) -->`
- **Self-check**: structure ok; every `gh` carries `--repo IronbellyOrg/IronClaude` (the `gh api` path spells the repo); no contradiction

### Change 12: Idempotency keys and read order
- **Status**: Applied
- **Source**: Base D3.4; V2 row marker; V3 `parent-link` comment
- **Target**: D3.4 (and the identity paragraph in D3.2)
- **Before**: Key (parent, row id); read the parent's `subIssues`; titles unique
- **After**: Key (promotion PR number, row id); `parent-link` comment on the promotion PR first, then a marker search (fuzzy, lag UNVERIFIED), then the parent's sub-issue list; `EXISTS` on rerun; no local journal; `file-tests.sh status` detects duplicate parents or rows; race not prevented, stated; parent marker `<!-- sc:release-testing candidate promo=<PR> -->`
- **Provenance**: `<!-- Source: Base (original, modified): key (promotion PR number, row id), read order, parent-link comment (Change #12; ...) -->`
- **Self-check**: structure ok; `status` is listed in the D1.3 table; plan order ("sub-issue list first") reconciled with the need to know `P` first: the parent is found by `parent-link`, then the list is read first for rows

### Change 13: Sub-issue body, titles and human-only rows
- **Status**: Applied
- **Source**: Base D3.3 and D3.6; V3 titles and markers; V2 pasted evidence
- **Target**: D3.3, D3.6
- **Before**: `Runner: agent-here|agent-worker|human`; `HUMAN` in the title; agent rows may get a label
- **After**: First lines `Runner: agent|human`, `Blocks: hard|yes|no`; title `[TEST <id>] <check> (candidate #<P>)`; marker `row=<id> parent=<P> runner=...`; no sha in the body; Boundaries kept; human rows: `runner=human`, `(human)` in the title, body line "an agent must not claim this", unassigned, listed in the result block, sentence that nothing mechanical stops the shared login claiming it; the skill posts pasted evidence through `record.sh result`
- **Provenance**: `<!-- Source: Base (original, modified): two who values, no sha in the body, session posts evidence (Changes #3, #13; ...) -->` and `<!-- Source: Base (original, modified): human rows marked three ways; no trigger label; pasted evidence posted by the skill (Changes #13, #14; ...) -->`
- **Self-check**: structure ok; refs D4.2, D5.3, D1.6 exist; no contradiction with D3.5

### Change 14: Blocked-by links and the trigger label
- **Status**: Applied
- **Source**: Base D3.5; V3 section 3; V2 (no trigger label)
- **Target**: D3.5, label sentence in D3.6
- **Before**: No link ever written; agent rows may get the trigger label
- **After**: No links between rows or on the parent; a failed row is set `--add-blocked-by <bug>` so a claim is refused until the bug closes; the skill closes the bug when the fix PR merged into staging (closing keywords act on the default branch only, UNVERIFIED); no `issue-watch:trigger` label on any row
- **Provenance**: `<!-- Source: Base (original, modified): failed row blocked by its bug; the skill closes the bug (Change #14; Variant 3 section 3) -->`
- **Self-check**: structure ok; ref D6.1 exists (part B); no contradiction with D3.6

## Final checks (after re-reading part-A.md)

- (a) Decision ids cited: D1.1 to D1.7, D2.1 to D2.8, D3.1 to D3.6 (all in part A), plus D4.2, D5.3, D6.1, D6.4, D7.2, D8.4, D8.6 (base ids that exist; the plan allows D4.1, D5.3, D5.4, D6.2, D6.4, D7.2, D8.4, and D4.2, D6.1, D8.6 are base ids that Changes 16, 23 and 28 keep)
- (b) Refusal tokens named in part A: `candidate_open`, `wrong_remote`, `merge_commit_off`, `no_staging`, `staging_has_unmerged_fixes`, `not_on_daily`, `no_new_tree`, `version_mismatch`, `version_already_tagged`, `no_pr_checks`, `checks_failed`, `review_required`, `merge_unconfirmed`, `tree_differs`, `branch_moved`; all are in the D2.5 table (grep run). Part A names no record token (`head_moved`, `nogo`, and so on) and no `never_waived`
- (c) Numbers: 12 files, 3 scripts, 30 rows ("at most 30 rows, derived from the final table in section 4"); the 12 hard and 17 every counts are not used in part A
- (d) The em dash and en dash grep found nothing in part-A.md; no branch name typed (the one `main` is the word in "main model" of D1.4)
- Size: part-A.md is about 26.5 KB against about 19 KB allowed (base sections 1 to 3 are 15.3 KB, plus 25 percent). The overrun comes from the required D1.2 resume table, the D2.5 table with tokens, the owner column in D2.8, and Section 0. I cut provenance reasons and wording but not content. Flagged for the orchestrator.
- No `UNVERIFIED` mark was dropped (the base's marks on the issue chain, free-plan rule, and closing keywords are kept; new ones added for the worker path and search lag)

