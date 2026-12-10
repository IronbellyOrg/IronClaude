# Refactoring Plan: Merge into Base (Variant 1)

## Overview

- Base: Variant 1 (opus:architect), `variant-1-architect.md`, 278 lines. Selected in `base-selection.md` (0.9435 against V3 0.9258 and V2 0.9142; V1 won the debate tiebreaker 18 outright wins to 13 and 4).
- Incorporating strengths from: Variant 3 (backend): refusal tokens, `check` before any write, live-head record check, verdict words, `parent-link` comment, score weights from the `blocks` column. Variant 2 (analyzer): data-limit paragraph, secret scan of the skill's own evidence, waiver cap, head-bound rows, `UNKNOWN` never GO, author-equals-parent-author, one poster for evidence.
- Planned changes: 30 (CH-01 to CH-30), grouped by merge part A (sections 0 to 3), B (sections 4 to 6) and C (sections 7 to 12).
- Fixes for the fault-finder's findings: all 4 HIGH (INV-001, INV-002, INV-007, INV-016) and all 14 MEDIUM (INV-003, 004, 005, 006, 008, 009, 010, 011, 012, 014, 015, 017, 019, 020; see "Invariant resolutions" below). INV-013 and INV-018 were already ADDRESSED. Two of the MEDIUM items (INV-005, the daily review of the flow-back PR, and INV-017, whether a worker can run a test row) are stated as risks with a rehearsal check, not solved, because the answer belongs to other pieces or needs a real run.
- Risk level: Medium overall. The base text is kept; most changes replace a rule or add a table row. The risk is cross-section drift (ids, counts, tokens), controlled by the Shared decisions below and a post-merge consistency check.
- Size rule for the merged text: no more than the base plus about 25 percent (about 60 KB). Replace superseded base text; never keep two versions of a rule side by side. The design that follows must still meet the brief's ceilings (SKILL.md at most 127 lines, 12 files, 3 scripts, command at most about 100 lines).

## Shared decisions (binding on every merge part; ids and words are fixed here so the three parts agree)

1. **Names kept from V1:** decision ids `D<section>.<n>` (do not renumber existing ones; new decisions take the next free number in their section); files `commands/release-testing.md`, `SKILL.md`, `refs/promote.md`, `refs/run-and-fix.md`, `refs/record.md`, `templates/catalogue.md`, `templates/parent-body.md`, `templates/test-body.md`, `templates/record.md`, `templates/result.md`, `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh` (12 files, 3 scripts). No fourth script (see CH-10). Flags: `--commit <sha>` and `--supersede` only.
2. **Row ids (30 rows):** U1 to U4, Q1 to Q6, S1 to S9, M1, M2, A1 to A8, H1. New against V1: Q5, Q6, H1. Q5 "the staging head is the promoted tree and CI is green on it" (`hard`, `every`, head-bound). Q6 "no secret in the evidence the skill itself posts" (`hard`, `every`, head-bound; from V2 R13). H1 one human walk-through of the user install steps (`no`, `paths:` user-guide and install docs; from V2 R26 and V3 T20, the executor reads those rows for the steps). A5 is narrowed to an interrupted install (the concurrent two-install case is cut). A8 is widened to hostile or missing hook input (empty stdin, crafted JSON, no `jq`, no network, no `codegraph`; absorbs V3 T23 and T27, V2 R16). V3 T17 is cut. V3 T21 to T26 are not added as rows: map each to an existing A row; add one only if it checks something no A row checks, and then replace the weakest A row so the total stays at 30.
3. **`who` column has two values, `agent` and `human`** (V1's `agent-here` and `agent-worker` merge; the `where` column already says throwaway HOME, checkout, Coder test template or scratch repo). Reason: the worker contract lets only the coordinator write to an issue (`src/superclaude/skills/sc-issue-protocol/SKILL.md` line 17 and line 92, fault-finder INV-017), so a claimed worker cannot post evidence. The skill's own session runs every `agent` row and posts every evidence comment through `record.sh result` (a form-checking subcommand). A row may be handed to a worker only by the coordinator; the worker returns a result file and the session posts it. Whether a worker can run a test row at all is UNVERIFIED and is one of the things the scratch rehearsal (D2.8 P6) must show.
4. **`blocks` values and weights:** `hard` (never waived, weight 3), `yes` (blocks unless the owner waives it, weight 2), `no` (needs a current result but may fail, weight 1). Hard set (12 rows): U1 to U4, A1 to A4, A6, A7, Q5, Q6. Q1 (full suite) is `yes`, so waivable. The catalogue file carries no criteria table: V1's six criteria and weights table is cut; groups exist only as a `group` label for the printed report.
5. **Score formula (one only):** `score = 100 x (sum of weights of selected rows whose result is PASS on the current head) / (sum of weights of all selected rows)`. FAIL, SKIP, WAIVED, MISSING and STALE count 0 and stay in the division. A row marked `n/a` (a stated, recorded reason such as "Coder test template not built yet and no stand-in evidence is asked for") leaves the selection. Minimum 90 (judgment, UNVERIFIED). The executor of part B recomputes the worked example from this formula; V1's 93.3 and V2's five cases are not valid under it and must not be copied.
6. **Verdict words (V3) over V1's three-part rule:** `PASS`, `FAIL`, `INCOMPLETE`. FAIL: a selected `hard` or `yes` row has a FAIL and no valid waiver, or the score is below 90. INCOMPLETE: no such FAIL, but some selected row of any `blocks` value has no current result (MISSING, STALE, or SKIP without an `n/a` reason). Otherwise PASS. A failed `no` row never blocks: it is listed as a known issue. Blocking parts are evaluated before the score is read. The record carries `verdict`; the field `computed` is dropped. The owner decision is `owner_decision: GO|NO-GO`; GO can be written only when `verdict` is PASS; NO-GO can always be written.
7. **Waivers:** only `yes` rows; comment `WAIVE <id> <40-hex staging head> <reason>` on the row's issue; bound to one head (a new head needs a new waiver comment but the same row does not count twice); at most 2 distinct waived rows per candidate, a third gives FAIL; `record.sh` refuses to record a waiver for a `hard` row (token `never_waived`).
8. **Reading the record: `record.sh check`.** Arguments `--staging <role> --remote <role> --repo <fork> [--head <40-hex>]`; no head is needed. It reads the live staging head itself, finds the newest record comment on the open or just-closed candidate parent, and prints exactly one line. Exit 0: `RECORD ok commit=<sha> version=X.Y.Z score=NN parent=<n>`. Exit 1: `RECORD refuse why=<token>`. Exit 2: `RECORD unknown why=<token>` (a read failed). Tokens: `none`, `head_moved` (record commit differs from the live head, or from `--head` when given), `nogo`, `incomplete`, `author_untrusted` (comment author is not the parent issue's author), `row_changed` (a row's evidence comment is missing or its hash differs), `scorecard_version`, `read_failed`. `release` must treat exit 1, exit 2, a missing script, a nonzero exit of any kind or output without a `RECORD ok` line as refuse. `release` passes `--head <the sha it pins with --match-head-commit>` immediately before it merges, and must merge only that sha (this closes the race of INV-002).
9. **Record row fields add `criterion`-free evidence binding:** each row in `rows` carries `{id, blocks, status, evidence_commit, issue, comment_id, result_sha256}`; `check` recomputes the score from these rows alone (no installed catalogue needed, INV-015) and verifies each `comment_id` still exists with the same hash (INV-003). No whole-record digest, no `lastEditedAt` (cut).
10. **Candidate identity and the lock (resolves INV-001):** the candidate parent issue carries the marker `<!-- sc:release-testing candidate promo=<promotion PR number> -->` and the title `[RELEASE TEST] candidate <sha7> (promotion #<PR>)`; row titles are `[TEST <id>] <check> (candidate #<parent>)`. The bookmark name is `promote-<sha7>` (V1). **One candidate at a time** means one open candidate (an open promotion PR, a `promote-*` bookmark, or an open parent). Every run starts by reading these three and the staging head, then: same `<sha7>` as the open candidate means resume at the first unsettled step (PR open: continue; PR merged and no parent: file the parent; parent open: file missing rows and carry on); a different sha refuses with `candidate_open` naming it; `--supersede` closes the old PR, deletes the old bookmark and closes the old parent (after the flow-back of the fix rule below). A rerun therefore never refuses itself.
11. **`check` before any write (V3, extended):** promotion `check` runs before any write and refuses with a token: `wrong_remote`, `no_staging`, `merge_commit_off` (reads `allow_merge_commit`), `not_on_daily`, `staging_has_unmerged_fixes` (staging is not an ancestor of the chosen sha `X`; tested against `X`, not the daily tip), `no_new_tree` (tree of `X` equals the staging head tree), `version_mismatch` (three version places disagree), `version_already_tagged` (`git ls-remote --tags` already lists the version, INV-006), `no_pr_checks` (a bounded wait of at most 30 minutes for the `Tests` run on the PR, INV-004), `checks_failed`, `candidate_open`. The V1 post-merge verification (`M^1` is the old staging tip, `M^2` is `X`, no `M^3`, `tree(M) == tree(X)`, staging is `M`) stays as the last step.
12. **Tier choice reads from `X`, not the promotion merge commit (resolves INV-007):** `git diff --name-only <release-tip>..<X>` for paths and `git log --first-parent --oneline <release-tip>..<X>` for the commit count, where `X` is the chosen daily commit. The full tier is selected when the count is above 50 (judgment, UNVERIFIED) or the version moved by a major or minor step (V3's one added signal).
13. **Rerun rule after a fix (V3 globs, V2 head-bound, V1 cap, INV-009 and INV-012):** a row's earlier PASS is reused only if the row is not head-bound (Q5, Q6 are always rerun) and no changed path between the evidence commit and the new head matches the row's `paths`; the 17 `every` rows rerun after any fix unless every changed path is on the short no-effect list (`.dev/**`, and `docs/**` except the files a test pins: `docs/developer-guide/release-procedure.md` and `docs/developer-guide/branch-protection.md`), so the default is rerun. A **round** is one rerun cycle after one or more fix PRs have merged and the head moved (not one per PR); the cap is 3 rounds, then the run asks the owner to continue, supersede or no-go.
14. **Coder rows before the template exists (resolves INV-016):** rows with `where = Coder test template` run as a stand-in by a person or agent in a logged-in session with the candidate installed (V1 D7.2); their evidence line carries `where=stand-in`. S9 (a workspace starts from the staging template) is `n/a` until the template exists and does not use a waiver. A stand-in row with no evidence is MISSING and gives INCOMPLETE as any row does. Waivers are never used for "template not built yet".
15. **Flow-back to daily (V3 end-only, INV-005 and INV-011):** only at the end of a candidate. On a go path `release`'s merge-back does it. On a no-go or `--supersede`, `promote.sh flowback` opens a PR staging into daily as a merge commit pinned with `--match-head-commit`; it stops on a conflict; the old parent closes only after that PR merged. Even a candidate with zero fixes needs this PR, because the promotion merge commit `M` is not on daily until some merge brings it there (the staging-is-ancestor precondition fails otherwise); its content diff is empty. Daily's ruleset needs one approving review and the skill's login cannot approve its own PR, so a second reviewer or the owner's admin bypass is needed; this is stated as a risk and as a note for brief 3, not solved here.
16. **Fork-only and role words:** every `gh` call carries `--repo IronbellyOrg/IronClaude` as written in V1; no branch name is typed in the skill (roles daily, staging, release and a remote name passed as arguments, V1 D1.7).
17. **Addendum after merge part C (orchestrator decision):** (a) each row in the record may carry `not_applicable: <reason>`; a row with it leaves the selection and `check` recomputes the score without it (needed so `n/a` rows are visible and the recompute needs no catalogue). (b) Token mapping in `record.sh check`: a recomputed verdict FAIL and an owner decision NO-GO both give `nogo`; INCOMPLETE gives `incomplete`; a written verdict that differs from the recomputed one gives `row_changed`. (c) After merge part A: steps 1 to 5 of the promotion are the pure read-only check; `no_pr_checks` and `checks_failed` can only be read once the PR is open, so they sit at step 8, where a refusal leaves the PR in place and the same command resumes. (d) The file count is "12 files in the skill folder plus the command file"; the closeout ceiling of 13 files counts the skill folder only. (e) After merge part B: the verdict is evaluated in this order: a `hard` or `yes` row with a FAIL and no valid waiver gives FAIL; otherwise any selected row with no current result gives INCOMPLETE; only then a score below 90 gives FAIL. A half-run candidate therefore prints INCOMPLETE, not FAIL by score (missing rows count 0 in the score and would otherwise always fail it).

## Planned Changes

### Merge part A: base sections 1 to 3 (plus a new Section 0)

### Change 1: Evidence-limits section (from Variant 2)
- **Source**: V2 section 0, the paragraph "How much data there is" and "What found defects" only (not the live-recheck list).
- **Target**: Base, new Section 0 before Section 1 (insert), at most 10 lines.
- **Rationale**: S-001 and U-006 (High): three tags and one defect list exist, so every weight, threshold and tier is judgment; all three advocates voted for this paragraph only (95 percent).
- **Integration point**: A short "What the evidence can and cannot support" section; the 90, 50 and 3-round numbers cite it.
- **Risk**: Low, additive.

### Change 2: One re-entrant command with a resume table (base D1.2, D2.7)
- **Source**: V1 D1.2 (kept); Shared decision 10; V3 section 2 `open` row.
- **Target**: Base D1.2, replace.
- **Rationale**: C-003 (95 percent, V1) and INV-001 (HIGH): the lock and the resume rule collided; one table of "same sha resumes, other sha refuses with `candidate_open`" fixes it.
- **Integration point**: flags stay `--commit` and `--supersede`; add the five-line resume table; no state file and no named states.
- **Risk**: Medium, touches the promotion and issue steps.

### Change 3: Who runs a row and who posts evidence (base D1.5, D1.6, D3.3)
- **Source**: V2 section 1 and 3 ("the orchestrator makes every GitHub write"); V3 `result` subcommand; fault-finder INV-017.
- **Target**: Base D1.5, D1.6 and the `who` word wherever it appears in sections 1 and 3.
- **Rationale**: X-001 and C-017 (High): V1 let claimed workers post, which the worker contract forbids (`sc-issue-protocol/SKILL.md` lines 17 and 92); majority V2 (72 percent).
- **Integration point**: Shared decision 3; add a sentence that `/sc:issue --claim` of a row still works because rows have Acceptance Criteria and Test plan headings and no blocking link, with the worker path marked UNVERIFIED until the rehearsal.
- **Risk**: Medium.

### Change 4: Files table and scripts (base D1.3)
- **Source**: V1 D1.3 (kept); the closeout checks of both V2 and V3 (the closeout `scripts/` holds 2 shell scripts and a 12-line data file, `settle.sh` is 1338 lines).
- **Target**: Base D1.3, edit.
- **Rationale**: C-001 (V1, 72 percent) and X-010: 12 files and 3 scripts stay; script line budgets 250, 250, 300 are guidance, not a ceiling (no script ceiling exists in the brief); the closeout count is stated as 13 files with one data file in `scripts/`.
- **Integration point**: update `record.sh` description to add the `result` subcommand and `check`; rename nothing.
- **Risk**: Low.

### Change 5: Promotion `check`, steps table and refusal tokens (base D2.2, D2.5)
- **Source**: V3 section 2 (the `check` row and the steps table with refusal tokens); V1 D2.5 post-merge steps; Shared decision 11.
- **Target**: Base D2.2 and D2.5, replace with one table: step | reads first | writes once | refusal token. Keep V1's 12-step order and its step 10 verification.
- **Rationale**: C-005, C-006, X-008, X-012, S-008 (all V3, 85 to 95 percent); INV-004 (bounded wait, `no_pr_checks`) and INV-006 (`version_already_tagged`) are added here.
- **Integration point**: the precondition becomes "staging is an ancestor of `X`", tested before any write; the post-merge `M^1`, `M^2`, no `M^3`, `tree(M) == tree(X)` checks stay as the last step.
- **Risk**: Medium, many tokens; each must be reachable (the validator checks every token named in the text appears in this table).

### Change 6: Bookmark branch and the merge pause (base D2.3, D2.4)
- **Source**: V1 D2.3, D2.4 (kept); C-004 (unanimous merge: V1 name `promote-<sha7>`).
- **Target**: Base D2.3, D2.4, light edit.
- **Rationale**: all three variants agree on a short-lived pinned branch and no mechanical pause.
- **Integration point**: add one sentence that a leftover race is caught by the post-merge check and `candidate_open` covers two sessions on different shas (INV-001 note, A-009 rejected).
- **Risk**: Low.

### Change 7: One candidate at a time, previous candidate, flow-back before supersede (base D2.7)
- **Source**: V1 D2.7; V3 section 2 Decision 4 and section 6 (`backflow`); Shared decisions 10 and 15.
- **Target**: Base D2.7, replace.
- **Rationale**: C-010 (unanimous merge), INV-001 (HIGH), INV-011: the old parent is closed as not planned only after the flow-back PR merged; open old sub-issues are closed as not planned (V1); even a zero-fix candidate needs the flow-back PR.
- **Integration point**: a short list "released / no-go / abandoned / crashed before the parent existed", each with its one next step.
- **Risk**: Medium to High: this is the HIGH finding.

### Change 8: Prerequisites table (base D2.8)
- **Source**: V1 D2.8 (kept); fault-finder INV-004, INV-005.
- **Target**: Base D2.8, add one line per prerequisite with an owner and "due before the first run"; add the daily-ruleset review note.
- **Rationale**: A-003 (STATED, but no owner named); `test.yml` lines 5 and 7 list only the two old branches (INV-004).
- **Integration point**: P1 to P3 owner = identity-file slice 1 or one separate issue; the skill fails loudly with `no_staging` or `no_pr_checks` until they land.
- **Risk**: Low.

### Change 9: Version bump placement without a fallback (base D2.6)
- **Source**: V1 D2.6; V3 Decision 3 (fallback rejected).
- **Target**: Base D2.6, drop the `post_test_paths` fallback.
- **Rationale**: C-008 (V3, 72 percent) and X-009: the fallback needs a "prep paths only" diff rule in `check` that nobody wants; the bump lands on daily first and brief 3 must run release-prep before testing. A candidate whose version is already tagged is refused (`version_already_tagged`).
- **Integration point**: move the fallback text to Section 11 as "considered and cut".
- **Risk**: Low.

### Change 10: Install and upgrade rows stay model-run, with hazards as notes (base D1.5, D4.1 U1 to U4)
- **Source**: V1 D1.5 and D4.1; V2 section 1 (the three known hazards: the `claude` auto-updater, false `REAL_HOME_CHANGED`, codegraph download failure).
- **Target**: Base U1 to U4 `how` cells and D1.5, add the hazards as short notes.
- **Rationale**: C-002 and X-010 (unanimous merge): no fourth script; `install-run.sh` is an owner-decided exception recorded in the open questions with the recommendation "not yet, add it if the first candidate shows the hazards rebuilt by hand".
- **Integration point**: Section 12 question; Section 11 line.
- **Risk**: Low.

### Change 11: Sub-issue read-back and repair (base D3.2)
- **Source**: V3 section 3 (REST read-back `gh api repos/IronbellyOrg/IronClaude/issues/<P>/sub_issues --paginate`); V2 `orphan` print after one re-read.
- **Target**: Base D3.2 commands block.
- **Rationale**: C-011 (unanimous merge).
- **Integration point**: keep V1's `gh issue create --type Test --parent <P>`; add the REST list for read-back and `orphan` printed after one re-read when the link is missing; the repair is `gh issue edit <S> --parent <P>`. The chain stays UNVERIFIED until P6; `--parent`, `--type`, `--add-blocked-by` exist in the installed `gh` 2.103.0 (INV-018, help text quoted by the fault-finder).
- **Risk**: Low.

### Change 12: Idempotency keys and read order (base D3.4)
- **Source**: V1 D3.4; V2 row marker; V3 `parent-link` comment on the promotion PR (no local journal).
- **Target**: Base D3.4, replace.
- **Rationale**: C-012 (unanimous merge), A-010 (search lag): read the parent's sub-issue list first, match the row marker, then the `parent-link` comment on the promotion PR; a rerun prints `EXISTS`; a second parent for the same promotion PR is detected by `file-tests.sh status`.
- **Integration point**: key is (promotion PR number, row id); Shared decision 10 for the parent marker.
- **Risk**: Medium.

### Change 13: Sub-issue body, titles and human-only rows (base D3.3, D3.6)
- **Source**: V1 D3.3 (Boundaries kept); V3 titles and markers; V2 "skill posts the person's pasted evidence".
- **Target**: Base D3.3 and D3.6, edit.
- **Rationale**: C-004, C-013, C-016 (unanimous merge, but C-013 had different parts, majority: no sha in the body because the body must not change per head); U-004 (Boundaries, Medium).
- **Integration point**: first lines `Runner: agent|human`, `Blocks: hard|yes|no`; title `[TEST <id>] <check> (candidate #<parent>)`; human rows: `runner=human` marker, `(human)` in the title, the body line "an agent must not claim this", unassigned, listed in the result block, and a sentence that nothing mechanical stops the shared login claiming it.
- **Risk**: Medium.

### Change 14: Blocked-by links and the trigger label (base D3.5, D3.6)
- **Source**: V1 D3.5 (no links between rows); V3 section 3 (failed row blocked-by its bug); V2 (no `issue-watch:trigger` label on any row).
- **Target**: Base D3.5 and the label sentence in D3.6.
- **Rationale**: C-014, X-006, C-015 (unanimous): no links between rows or on the parent; a failed row is set blocked-by its bug with `gh issue edit <row> --add-blocked-by <bug>` so a claim is refused until the bug closes. A fix PR into staging does not auto-close the bug (closing keywords act on the default branch only, UNVERIFIED), so the skill closes the bug issue itself when the fix PR merged into staging.
- **Integration point**: one sentence; no label on any row.
- **Risk**: Low.

### Merge part B: base sections 4 to 6

### Change 15: Catalogue table, 30 rows (base D4.1)
- **Source**: V1 D4.1 (kept as base); V2 R01 and R02 (into Q5), R13 (into Q6), R26 and V3 T20 (into H1); V3 T23 and T27 and V2 R16 (into A8); V2 and V3 mapping of abuse rows.
- **Target**: Base D4.1 table, edit rows; remove the second (criteria) table.
- **Rationale**: C-018, C-019, S-005 (merge; parts differ on which extra rows, settled by Shared decision 2). INV-010: the head-bound rows named in the rerun rule must exist in the catalogue.
- **Integration point**: columns `id | what it checks | how | who | where | evidence | blocks | when`, plus `group` for the report; `who` is `agent` or `human`; S9 gets "n/a until the Coder test template exists" and the stand-in note (Shared decision 14); every count in the text (17 `every` rows, 12 `hard`, and so on) is derived from the final table.
- **Risk**: Medium; counts drift if the table changes (a counting check runs after the merge).

### Change 16: Evidence line and form checks (base D4.2)
- **Source**: V1 D4.2; V3 section 5 (`criteria: n/N` equals the checkbox count; `exit` for script rows).
- **Target**: Base D4.2, extend.
- **Rationale**: C-029 (unanimous merge): the line stays `RESULT <id> <40-hex> PASS|FAIL|SKIP`; `record.sh result` rejects a comment whose criteria count differs from the body's checkboxes, and, for script rows, one with no exit code.
- **Integration point**: mention Q6's secret scan runs inside `record.sh result` before posting.
- **Risk**: Low.

### Change 17: How the tier is chosen (base D4.3)
- **Source**: V1 D4.3; V3 section 4 (major or minor version change as one added signal); Shared decision 12.
- **Target**: Base D4.3, replace the count and diff base.
- **Rationale**: C-022, X-007 (V1, 72 percent) and INV-007 (HIGH): V1 measured from the promotion merge commit `M`, whose first-parent history is staging's, so the count would be 1 to a few and the full tier would never trigger by size; base the count and the diff on `X`, the chosen daily commit.
- **Integration point**: say so explicitly and show the command with `<release-tip>..<X>`.
- **Risk**: Medium (this is a HIGH finding; a wrong base silently under-tests).

### Change 18: Carried, changed, dropped (base D4.4)
- **Source**: V1 D4.4 (kept); C-020 and C-021.
- **Target**: Base D4.4, light edit.
- **Rationale**: V1 RB10 dropped and RB16 carried as S8 (majority V1); M1 `yes` with the RB8 limits and M2 `no` failing only if worse than the accepted 3,606 (V1, unanimous).
- **Integration point**: add Q5, Q6, H1 and the A5 and A8 changes to the "new" list.
- **Risk**: Low.

### Change 19: The score, one formula (base D5.1, D5.2)
- **Source**: V3 section 5 (row weight from the gate); V1 D5.2 (denominator rule); Shared decision 5.
- **Target**: Base D5.1 (delete the criteria table) and D5.2 (replace).
- **Rationale**: C-023 (V3, 95 percent) and C-024 and X-011 (V1, 95 and 72 percent); INV-008 (MEDIUM): the two winning rules must give one formula and the old worked numbers (93.3, 94.4 and the V2 cases) must be recomputed.
- **Integration point**: show the formula, then two worked cases recomputed from it by the executor and printed with the arithmetic: one scoring case near the pass mark and one case where a high score is still FAIL because a `hard` row failed.
- **Risk**: Medium (numbers).

### Change 20: The decision rule and the verdict words (base D5.3)
- **Source**: V1 D5.3 (three parts, blocking first); V3 section 5 (PASS, FAIL, INCOMPLETE); Shared decision 6.
- **Target**: Base D5.3, replace.
- **Rationale**: C-025 (unanimous merge), C-026 and X-002 (V3, 72 percent): a missing result is INCOMPLETE and blocks; a failed `no` row does not.
- **Integration point**: hard set listed by id (12 rows); the owner's decision enters as in D8.3.
- **Risk**: Medium.

### Change 21: Waivers (base D5.4)
- **Source**: V1 D5.4; V2 section 5 rule 3 (cap of 2); V3 `never_waived` refusal.
- **Target**: Base D5.4, edit.
- **Rationale**: C-028 (unanimous merge); INV-009: count distinct waived rows, not comments; U-010 (Medium).
- **Integration point**: Shared decision 7.
- **Risk**: Low.

### Change 22: Honest limit and versioning (base D5.5, D5.6)
- **Source**: V1 D5.5, D5.6 (kept).
- **Target**: Base D5.5, D5.6, light edit.
- **Rationale**: D5.5 stays as the plain statement of what the script cannot know; D5.6's catalogue parse test now also checks that the weights come from `blocks` only and that every id named anywhere in the text exists.
- **Integration point**: one sentence on Q6.
- **Risk**: Low.

### Change 23: Failure triage (base D6.1)
- **Source**: V1 D6.1 (kept).
- **Target**: Base D6.1.
- **Rationale**: C-030 (V1, 72 percent): a real defect is filed with `/sc:issue --create --mode bug`; the row is reopened and set blocked-by the bug (Change 14).
- **Integration point**: cross-reference only.
- **Risk**: Low.

### Change 24: Rerun rule and round cap (base D6.2, D6.3)
- **Source**: V3 section 6 (globs with a code set); V2 section 6 (head-bound rows); V1 D6.3 (cap of 3); Shared decision 13.
- **Target**: Base D6.2 and D6.3, replace.
- **Rationale**: C-031 and X-003 (unanimous merge); INV-009 (define a round), INV-010 (head-bound rows must exist: Q5, Q6), INV-012 (the code set must not let a test-pinned doc change pass without a rerun).
- **Integration point**: default is rerun; the no-effect list is short and named; `record.sh` prints each row `CURRENT`, `STALE` or `RERUN`.
- **Risk**: Medium to High.

### Change 25: Flow-back to daily (base D6.4)
- **Source**: V3 section 6; Shared decision 15; INV-005, INV-011.
- **Target**: Base D6.4, replace; delete V1's "immediately when a `hard` row's fix merges" exception.
- **Rationale**: C-032 (V3, 72 percent): end only, so each flow-back costs one daily review; INV-011: the zero-fix case still needs the PR; INV-005: the review needs a second person or the owner's bypass.
- **Integration point**: say plainly that the next promotion is refused until the flow-back merged.
- **Risk**: Medium.

### Merge part C: base sections 7 to 12

### Change 26: Coder pin and Coder rows before the template exists (base D7.1, D7.2)
- **Source**: V3 section 7 (the skill only reads the pin and prints the commands); V1 D7.2 (stand-in); Shared decision 14.
- **Target**: Base D7.1 and D7.2, replace; keep the Coder-repo table C1 to C6 unchanged.
- **Rationale**: C-033 (V3, unanimous), C-034 (V3, 72 percent), INV-016 (HIGH): five blocking Coder rows plus a cap of 2 waivers made a go impossible; stand-in evidence plus `n/a` for S9 fixes it without a waiver.
- **Integration point**: the skill prints `gh workflow run <C3 workflow> --repo IronbellyOrg/Coder -f sha=<M2>` and `coder update <workspace>` but runs neither; Coder rows need `coder_pin=match` in their evidence when the template exists.
- **Risk**: Medium (HIGH finding).

### Change 27: The record, its fields and how `release` reads it (base D8.1 to D8.5)
- **Source**: V1 D8.1 to D8.5; V3 section 8 (`check` reads the live head); V2 section 8 (author equals parent author, `UNKNOWN` never GO, recompute); Shared decisions 8 and 9.
- **Target**: Base Section 8, replace D8.2 (fields), D8.3 (write order stays V1: build, ask the owner in chat, one post), D8.4 (the check contract), D8.5 (honest limit).
- **Rationale**: C-035, C-036 (V1, unanimous), C-037, C-038, X-004 (unanimous merge), INV-002 (HIGH: the record must be bound to the head `release` merges), INV-003, INV-015, INV-019.
- **Integration point**: the one-line contract and token list of Shared decision 8; `release` pins its merge to the head it passed to `check`; missing script or any non-`RECORD ok` output is refuse. The fields `verdict`, `owner_decision`, per-row `comment_id` and `result_sha256` are in; `computed`, digests and `lastEditedAt` are out.
- **Risk**: High: this is the contract with brief 3.

### Change 28: Closing issue 429 and the parent (base D8.6)
- **Source**: V1 D8.6; V2 section 8 (429 closes through `/sc:closeout` after a scratch rehearsal); INV-020.
- **Target**: Base D8.6, replace.
- **Rationale**: C-039 and X-005 (unanimous merge): the parent stays open until `release` tags and closes it with the tag link; V3's "close the parent at go" is cut because it lifts the skill's own one-candidate guard. Issue 429 closes after the negative-case tests exist and one scratch-repository rehearsal ran a candidate, through `/sc:closeout`; the closing note lists what the rehearsal did not cover (the real repo's `Test` issue type, the staging ruleset, the `Tests` trigger on staging).
- **Integration point**: replaces V1's "`Closes #429` in the skill PR".
- **Risk**: Medium.

### Change 29: Boundary with post-release and the registration list (base sections 9 and 10)
- **Source**: V1 sections 9 and 10; V2 section 9 (post-release's workstream C may read the record URL, optional); V2 section 10 (negative record tests, no branch name in scripts); V3 section 10 (fake `gh` and `git` script tests).
- **Target**: Base sections 9 and 10, edit.
- **Rationale**: C-040, C-041, C-042 (unanimous merge; parts differ, settled by taking V1's text and adding the three named items).
- **Integration point**: the executor checks in the repo whether `_EXPECTED_IDS`, `_OTHER_COMMANDS` and a model-alias policy test exist and applies each only if found (otherwise marks UNVERIFIED); the registration list ends with the grep line for `src/superclaude` paths.
- **Risk**: Low.

### Change 30: Deliberately left out and open questions (base sections 11 and 12)
- **Source**: V1 sections 11 and 12; V2 and V3 sections 11 and 12 (S-010).
- **Target**: Base sections 11 and 12, replace with the union, de-duplicated.
- **Rationale**: S-010 (unanimous merge; parts differ): the left-out list gains every cut in "Changes NOT being made" below; the open questions are at most 12, each with a recommendation and one line per answer.
- **Integration point**: questions to keep: version bump before promotion; approvals on the staging ruleset; merge pause; fourth script; when 429 closes; pass mark 90 and the waiver cap; who merges the Coder pin PR; flow-back review by a second person; Coder rows before the template; score tier signals and the 50-commit trigger; human rows that agents could claim; first use as a scratch rehearsal.
- **Risk**: Low.

## Invariant resolutions (every finding of `invariant-probe.md`)

| INV | Severity | Resolution | Where |
|---|---|---|---|
| INV-001 | HIGH | Lock and resume reconciled: same sha resumes at the first unsettled step, a different sha refuses with `candidate_open`; the lock is the open PR, the bookmark or the open parent, and a rerun never refuses itself | Change 2, 7; Shared decision 10 |
| INV-002 | HIGH | `check` reads the live head and prints it; `release` passes the sha it pins with `--match-head-commit` as `--head` and merges only that sha | Change 27; Shared decision 8 |
| INV-007 | HIGH | Commit count and diff base are `<release-tip>..<X>`, never the promotion merge commit | Change 17; Shared decision 12 |
| INV-016 | HIGH | Stand-in evidence for Coder rows before the template exists; S9 is `n/a`; no waiver spent on "not built yet" | Change 26; Shared decision 14 |
| INV-003 | MEDIUM | Per-row `comment_id` and `result_sha256` in the record; `check` refuses `row_changed` | Change 27; Shared decision 9 |
| INV-004 | MEDIUM | Bounded wait (30 minutes) and token `no_pr_checks`; P3 names an owner | Change 5, 8 |
| INV-005 | MEDIUM | Stated as a risk: flow-back PR needs a second reviewer or the owner's admin bypass | Change 25; Section 12 question |
| INV-006 | MEDIUM | `version_already_tagged` refusal from `git ls-remote --tags` | Change 5, 9 |
| INV-008 | MEDIUM | One score formula; worked examples recomputed; no criteria table | Change 19 |
| INV-009 | MEDIUM | A round is one rerun cycle; waivers count distinct rows | Change 21, 24 |
| INV-010 | MEDIUM | Q5 and Q6 exist as the head-bound rows | Change 15, 24 |
| INV-011 | MEDIUM | A zero-fix candidate still needs an (empty content) flow-back PR | Change 7, 25 |
| INV-012 | MEDIUM | Default is rerun; short named no-effect list; test-pinned docs are not on it | Change 24 |
| INV-013 | LOW | Already ADDRESSED (100 sub-issue limit against 30 rows; partial create is INCOMPLETE) | no change |
| INV-014 | MEDIUM | A fix PR is merged with `/sc:pr-submit --monitor 3` (reads CI) and Q5 reruns on every new head, so a head with red CI cannot be recorded | Change 15, 23, 24 |
| INV-015 | MEDIUM | Record rows carry `blocks` and `status`; `check` recomputes from the record alone and refuses `scorecard_version` with a recovery sentence | Change 27; Shared decision 9 |
| INV-017 | MEDIUM | One poster (the skill's session); worker path marked UNVERIFIED and listed in the rehearsal | Change 3 |
| INV-018 | LOW | Already ADDRESSED (`gh` 2.103.0 prints the flags) | no change |
| INV-019 | MEDIUM | `release` treats a missing script or any output without `RECORD ok` as refuse | Change 27; Shared decision 8 |
| INV-020 | MEDIUM | The 429 closing note lists what the rehearsal did not cover | Change 28 |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-003 | V3 flags `--full`, `--extra`, `--abandon`, `--dry-run` and seven named states | Unanimous for V1 (95 percent): `--supersede` covers abandon, a rerun resumes, and an owner extra is the `X1` slot; V1 and V2 both reject a dry-run flag because `check` and `select` already read only |
| C-001, X-010 | V2 fourth script `install-run.sh`; V3 scripts of 450, 600, 450 lines in two files `candidate.sh` and `score.sh` | V1 keeps 12 files and 3 scripts inside the brief's ceiling (72 percent); the fourth script is an owner question (Section 12) |
| C-038 | V3 whole-record digest and `catalogue_digest`; V2 `lastEditedAt` | Majority cut: an unkeyed digest only catches accidents, `lastEditedAt` is UNVERIFIED in `gh --json`; the per-row hash (INV-003) covers the real risk |
| C-012 | V3 local journal `created.tsv` | Majority "no local journal": a second source of truth that drifts from GitHub |
| C-032 | V1 immediate flow-back when a `hard` fix merges | V3 end-only won (72 percent): each flow-back costs a daily review |
| C-023 | V1 six-criterion weights table | V3 row weights from `blocks` won (95 percent): one fewer table and a mapping test |
| X-011 | V2 waived rows leave the denominator | V1 denominator rule won (72 percent): otherwise waiving lifts the score (V2's own worked case 77.8 to 100.0) |
| X-005 | V3 closes the parent at go | Lifts the skill's own one-candidate guard; `release` would then refuse with `head_moved` after a second promotion |
| C-013 | V2 `Tested at:` sha in the issue body | The body must not change per head; the evidence line carries the sha |
| C-017 | V1 `agent-worker` posts evidence | The worker contract lets only the coordinator write to an issue |
| U-009 | V2 sha256 of the full transcript kept on local disk | Local only, another machine cannot check it; the per-row comment hash is on GitHub |
| U-013, C-019 | V3 T17 opt-in surfaces, V3 T27 as its own row, V1 concurrent-install half of A5 | Low value; T27 folds into A8, the concurrent half of A5 is narrow |
| C-008 | V1 and V2 fallback prep PR into staging after the tests | Needs a "prep paths only" rule in `check`; weaker; the owner can still choose it at question 1 |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 2, 7 | Medium to High | A rerun after a crash refuses itself, or two sessions promote at once | Restore base D1.2 and D2.7 and add the resume table by hand |
| 5 | Medium | A refusal token is named in text but not in the table | The validator lists every token in the text; re-add the row |
| 15, 17, 19, 20 | Medium | Counts or worked numbers disagree between sections | Recompute from the final table; the count check prints each number used |
| 24 | Medium to High | A fix that changes a test input skips a rerun | Shrink the no-effect list to `.dev/**` only |
| 26 | Medium | Coder rows block every early candidate | Stand-in rule can be switched to waiver-with-reason only by the owner |
| 27 | High | `release` accepts a record for a head it did not test, or refuses every record | Fall back to base D8.4 with `--head` required |
| Others | Low | Local wording or one table row | Revert the one hunk |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-10 (resume session, after Round 2.5)

