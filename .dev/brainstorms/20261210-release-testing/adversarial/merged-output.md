# Requirements for the release-testing skill (merged requirements)

Merged from three variants: V1 architect as base, V2 analyzer, V3 backend. Written 10 Dec 2026. Roles are used for branches: daily, staging, release. Items not checked are marked UNVERIFIED.

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (opus:architect) -->
<!-- Merge date: 2026-12-10 -->

Sources: briefs `00-SHARED-CONTEXT.md` to `04` in `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/`; fact files `enrichment/facts-skill-model.md` (FSM), `facts-test-catalogue.md` (FTC), `facts-github-coder.md` (FGC) in `.dev/brainstorms/20261210-release-testing/`. Live lines re-read by a variant are marked (live).

## 0. What the evidence can and cannot support

<!-- Source: Variant 2 (analyzer), Section ref: 0, merged per Change #1; Base (original, modified): post-merge fix RS-013 -->
**How much data there is.** Three tags exist: v5.0.0, v6.0.0, v6.1.0. Only 5.0.0 has a defect list (35 found after the tag, 12 from running hand-test steps; FTC section 6). 6.0.0 ran one pre-tag throwaway-HOME check, found no product defect there, and one installer bug (PR 646) surfaced through a flaky test. So every weight, threshold and tier here rests on one release and two partial ones: they are **judgment**, not fitted numbers. The pass mark of 90, the 50-commit trigger for the full tier and the cap of 3 rounds all cite this section. Misuse and abuse checks have no prior run at all (FTC section 6, last row).

**What found defects (an inference):** (1) real commands in a throwaway HOME; (2) real measurement on real repos (RB5 +3,606 tokens against a 2,000 limit; RB8 1.40 and about 3.5 GiB against 1 GiB); (3) the full suite (it hid PR 646's `filecmp` cache bug). **Found nothing:** static guards, URL scans, and install runs that went GREEN (protective only). The `blocks` values in section 4 follow this ranking; A7 is `hard` for the fork-only rule (a safety rule), not because of the ranking.

## 1. Shape

<!-- Source: Base (original) -->
**D1.1 Name.** Command `/sc:release-testing`, skill `sc-release-testing-protocol`. Reason: hyphenated commands are common (`post-release`, `release-split`, `pr-submit`) and the pair is `commands/<name>.md` plus `skills/sc-<name>-protocol/` (FSM 2). It shares only the `release-` prefix with its neighbours.

<!-- Source: Base (original, modified): resume table so the lock and a rerun no longer collide (Change #2); post-merge fix RS-001, RS-002, NEW-001, NEW-002, NEW-007, RS-021 -->
**D1.2 One re-entrant command, no state file, no named states.** `/sc:release-testing [--commit <sha>] [--supersede]`, the only flags. The run reads GitHub (the promotion PR, the `promote-*` bookmark, the candidate parent issue, the staging head, each row's evidence comment) and does the next missing step: promote, file tests, run or wait, rerun after a fix, build the record, ask the owner. Reason: an interrupted run resumes by running the same command, and no second source of truth can drift from GitHub. The commit `X` comes from the open candidate when one exists: the head of the open promotion PR `promote-<sha7>`, or the bookmark, or the head of the promotion PR whose number is in the open parent's marker `promo=<n>`. `--commit` is used only to START a candidate (default: the daily tip); when a candidate is open it must equal that candidate's `X`, else `candidate_open`. So a rerun after daily moved resumes the same candidate. `--supersede` starts the close-out of an open candidate (D2.7); it is not a state. Running the command is the owner's "promote now"; there is no second confirmation. The candidate's identity is in D3.2.

| # | What the run finds on GitHub | What it does |
|---|---|---|
| 1 | No open promotion PR, no `promote-*` bookmark, no open parent, no open flow-back PR, and the newest promotion merge on staging has a closed parent (or there has never been one) | Starts at step 1 of D2.5 with `X` = `--commit` or the daily tip |
| 2 | An open promotion PR or a bookmark, not merged (`X` is its head) | Continues at the first unsettled step of D2.5 |
| 3 | The promotion PR is merged, no parent | Skips steps 1 to 5 of D2.5 (the pre-merge check cannot hold: staging is now `M`). First reruns steps 10 and 11 (the post-merge verify) read from the merged PR; only then files the parent and rows (D3.2, D3.4) |
| 4 | An open parent (the promotion PR is merged) | The same verify first if the rows are missing, then files missing rows, then runs, reruns after a fix, or builds the record (sections 6 to 8) |
| 5 | An open candidate (rows 2 to 4) and a `--commit` that is not its `X` | Refuses with `candidate_open` naming it; `--supersede` is the way out (row 8, D2.7) |
| 6 | An open flow-back PR (staging into daily, D6.4); this row wins over rows 2 to 4 | Waits: a person merges it; the run ends with that message |
| 7 | A merged flow-back PR and the old parent still open | Closes the old parent and its open sub-issues as not planned (D2.7), then continues as row 1 with the new `--commit` if one was given |
| 8 | `--supersede` given, or the newest record is a NO-GO (and no flow-back PR is open yet; if one is, row 6 applies) | Runs `promote.sh flowback` (D6.4) first, then the close-out of D2.7 once that PR has merged (rows 6 and 7) |

A refusal at step 10 or 11 in rows 3 and 4 leaves things as they are, and the same command repeats the verify. So a rerun never refuses itself: it takes `X` from the open candidate, even after daily moved; only a `--commit` for a different sha refuses.

**How a rerun reaches the parent.** A plain rerun has no `<sha7>`. It takes the newest promotion merge on the staging history (`git log --first-parent --merges`, a merge whose subject names a `promote-*` branch), reads that promotion PR's number `n`, and does an EXACT search for the marker string `<!-- sc:release-testing candidate promo=<n> -->` among the repo's issues (D3.4). A `--commit` reaches the same PR through the PR whose head is `promote-<sha7>` (any state). If that parent is missing, the candidate is in row 3 (merged, no parent); if it is open, row 4; if it is closed, no candidate is open.

<!-- Source: Base (original, modified): `result`, `check`, `status` subcommands; closeout count (Change #4) -->
**D1.3 Files (12 files in the skill folder, 3 of them scripts, plus the command file; the reference is `sc-closeout-protocol`: 13 files counting one 12-line data file in its `scripts/`, 2 shell scripts, SKILL.md 127 lines, `settle.sh` 1338 lines; checked live).** Line numbers below are guidance, not a ceiling: the brief caps only SKILL.md (127) and the command (about 100). No fourth script (a question in section 12).

| File | What it is | Lines |
|---|---|---|
| `commands/release-testing.md` | Thin command: usage, options, STOP rules, Will and Will Not, blocking Activation | at most 100 |
| `SKILL.md` | Waves 0 to 4, files table, repo and GitHub rules, return contract, errors, Will Do and Will Not Do | at most 127 |
| `refs/promote.md` | Wave 1: preconditions, bookmark, PR, merge, verify, supersede, refusal tokens (D2.5) | 60 |
| `refs/run-and-fix.md` | Waves 2 and 3: who runs a row, evidence comment format, rerun rule, flow-back | 70 |
| `refs/record.md` | Wave 4: score rules, waivers, never-waivable rule, record fields, owner decision, `check` tokens | 50 |
| `templates/catalogue.md` | The test table (data, section 4); weights come from its `blocks` column | 60 |
| `templates/parent-body.md`, `templates/test-body.md` | Slot templates the scripts fill for the parent and each sub-issue | 20, 25 |
| `templates/record.md`, `templates/result.md` | Fixed Release Candidate Record (section 8) and fixed result block | 35, 25 |
| `scripts/promote.sh` | Reads-only `check`, bookmark, PR, pinned merge, verify, cleanup; subcommand `flowback` (D6.4) | 250 |
| `scripts/file-tests.sh` | `select` (rows from the diff), `file` (parent and sub-issues, idempotent), `status` (what exists, duplicates) | 250 |
| `scripts/record.sh` | `result` (checks one evidence comment's form, scans it for secrets, posts it), `build` (read evidence, rerun rule, score), `post`, and the read-only `check` that `release` calls (D8.4) | 300 |

<!-- Source: Base (original) -->
**D1.4 Which existing skills it models, and why.**
1. `sc-closeout-protocol` (main model): scripts do every read and guarded write ("read first, write once, read back", FSM 1, settle.sh:846-867), a hidden marker makes reruns safe (settle.sh:841-842), a fixed result block is the only output, and the model writes only judgment.
2. `sc-issue-protocol` (body shape only): its Acceptance Criteria and Test plan sections are what `/sc:issue --claim` extracts (FSM 3), so test sub-issues copy that shape and end with a hidden marker.
3. `sc-post-release-protocol` (evidence habit only, not structure): reuse the throwaway-HOME install run of `docs/testing/v6.0.0/c-e2e-run.sh` (`env -i HOME=...`, real home compared before and after, `RESULT: GREEN|RED`, FTC 7.1). Its 354 lines (live) are the opposite of the lean target. `sc-pr-submit-protocol` is not modelled (a review-monitor state machine); I borrow only its `--match-head-commit` merge habit.

<!-- Source: Base (original, modified): `who` has two values; install rows stay model-run with hazard notes (Changes #3, #10; Variant 2 section 1) -->
**D1.5 Scripts versus model.** Scripts, because each is a write or a number the release will rely on: promotion and its verification; row selection from the diff; creating issues without duplicates; checking and posting evidence; reading evidence, staleness and score; posting the record. Model: running `agent` rows by following each row's commands, triaging a FAIL into a fix PR, one-line findings, asking the owner for go or no-go. No test runner: each row is an issue with a checklist (brief 2 section 3). The `who` column has two values: `agent` (the skill's session runs it) and `human` (a person); where it runs is the `where` column. The install and upgrade rows (U1 to U4) stay model-run and carry three known hazards as notes: the `claude` auto-updater can swap the pinned copy mid-run (it did in 6.0.0), a false `REAL_HOME_CHANGED` alarm, and a failed codegraph download (FTC 7.1). An `install-run.sh` script is the owner's call if a first candidate shows these hazards rebuilt by hand (section 12).

<!-- Source: Base (original, modified): one poster of evidence; workers cannot write to an issue (Change #3; INV-017; Variant 2 sections 1, 3) -->
**D1.6 Worker eligibility: never-as-worker, and one poster of evidence.** The command opens issues, merges a PR and asks the owner for a decision, the same reasons as `/sc:closeout` and `/sc:issue` (WORKER-CONTRACT.md:24 and `tests/skills/test_worker_contract.py:974-986`, live). The skill's session runs every `agent` row and posts every evidence comment through `record.sh result`, because the issue protocol lets only its orchestrator write to GitHub and starts a claimed worker through the coordinator (`src/superclaude/skills/sc-issue-protocol/SKILL.md` lines 92 and 17, live). A row may be handed to a worker only by the coordinator: the worker returns a result file and the session posts it. `/sc:issue --claim` of a row should still work, because a row has Acceptance Criteria and Test plan headings and no blocking link (D3.3, D3.5). UNVERIFIED: whether a claimed worker can run a test row at all; the scratch rehearsal (D2.8 P6) must show it.

<!-- Source: Base (original) -->
**D1.7 Role names.** Scripts take `--daily`, `--staging`, `--release`, `--remote` as arguments. Wave 0 of SKILL.md reads them from the identity file (brief 1 option b, read at run time) and stops loudly when the file or a role is missing. If brief 1 gives a shell-readable form, the arguments become defaults. No branch name is typed in any file of the skill.

## 2. Promotion from daily to staging

<!-- Source: Base (original) -->
**D2.1 Merge commit, through a PR.** Reason: the staging ruleset will require a PR (direct pushes are refused on the protected branches, `release-procedure.md:24` live), GitHub PR merges have no fast-forward, and a merge commit matches what `release` does into the release role. Merge line: `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <X>`. Never `--squash`, `--rebase`, `--admin`, `--auto`, `--delete-branch` (`tests/docs/test_release_procedure.py:52` live lists all five as banned merge options).

<!-- Source: Base (original, modified): tested against X, before any write, with a refusal token (Change #5; Variant 3 section 2 `check`) -->
**D2.2 Precondition: staging is already contained in the chosen commit.** `git merge-base --is-ancestor origin/<staging> <X>` must exit 0 (same style as `release-procedure.md:44-51` live). It is tested against `X`, not the daily tip, and before any write. Reason: then the promotion merge commit `M` has exactly the tree of `X`, which is checkable (`tree(M) == tree(X)`), and no fix from an old candidate is silently lost. Exit 1 refuses with `staging_has_unmerged_fixes` and names the commits: an earlier candidate is unresolved (D2.7 gives the way out).

<!-- Source: Base (original, modified): one sentence on the bookmark name and when it is deleted (Change #6) -->
**D2.3 The chosen commit is promoted through a bookmark branch.** `promote.sh` pushes `X` to a short-lived branch (`git push origin <X>:refs/heads/promote-<sha7>`, a pushed bookmark; FGC 4.1 says a PR head must be a branch), opens the PR `--base <staging> --head promote-<sha7>`, and deletes the bookmark after the merge with `git push origin --delete`, only when its tip is still `X`. Reason: with a fixed head the daily branch can keep moving, so the "merge pause" is not needed (D2.4). The bookmark is transient and never a release line.

<!-- Source: Base (original, modified): added that the post-merge check and `candidate_open` cover the leftover races (Change #6) -->
**D2.4 The merge pause: nothing mechanical exists and I build none.** FGC 4.3: no merge queue, no auto-merge, no freeze label, no workflow that blocks merges; the only ruleset toggle (`enforcement=disabled`) removes protection and must not be used as a pause. The head pin guards the PR head, not the base (FGC 3.3). With D2.3 only the base can move, and only this skill and its fix PRs write to staging, so one candidate at a time (D2.7) serializes it. The leftover race (a fix PR lands between PR creation and merge) is caught after the merge by the first-parent check (step 10 of D2.5); `candidate_open` covers two sessions on different shas, and two sessions on the same sha resume one candidate (D1.2). A human freeze notice stays optional prose and the skill never relies on it. This changes Ryan's idea of a pause from a mechanism to nothing; the owner can still say a notice is wanted (section 12).

<!-- Source: Variant 3 (backend), Section ref: 2, merged per Change #5; steps and verification from Base D2.5; Base (original, modified): post-merge fix RS-001, RS-002, NEW-001, RS-017, RS-024 -->
**D2.5 Steps of `promote.sh`.** Each step prints one `KEY status ...` line; a refusal prints `REFUSE why=<token>` and stops; none is bypassed. Steps 1 to 5 are the `check`: they only read, so a refusal there changes nothing. They run only before the merge: when the promotion PR is already merged the run skips steps 1 to 5 (staging is now `M`, so the check cannot hold) and reruns steps 10 and 11 first, read from the merged PR (D1.2 rows 3 and 4). A refusal at steps 8 to 11 leaves the PR as it is, so the same command resumes (D1.2); a refusal at step 10 or 11 leaves things as they are and the same command repeats the verify. A failed `Tests` run means the candidate is not worth promoting, and the way out is another sha with `--supersede`.

| # | Step | Reads first | Writes once | Refusal token |
|---|---|---|---|---|
| 1 | Roles, remote, candidate | Roles; `git fetch origin`; `origin` is the fork; `allow_merge_commit` is true; promotion PR, bookmark, parent (D1.2); `X` is the open candidate's, else `--commit` or the daily tip | none | `wrong_remote`, `merge_commit_off`, `candidate_open` |
| 2 | Staging | Staging branch exists; staging is an ancestor of `X` (D2.2) | none | `no_staging`, `staging_has_unmerged_fixes` |
| 3 | `X` on daily | `X` exists and is an ancestor of the daily tip | none | `not_on_daily` |
| 4 | Skip rule | `tree(X)` against the staging head tree; `X` already in the release role | none | `no_new_tree` (either case) |
| 5 | Version | On `X`, `pyproject.toml`, `src/superclaude/__init__.py` and the newest `CHANGELOG.md` section agree on one version (G3, G4 read statically); `git ls-remote --tags` does not list it | none | `version_mismatch`, `version_already_tagged` |
| 6 | Bookmark | Staging tip `T` (read here, kept for step 10 of this run only; no store) | Push `X` to `promote-<sha7>` | none |
| 7 | Open the PR | Any PR already open for this head | `gh pr create --repo IronbellyOrg/IronClaude --base --head --body-file` from `templates/`; read back `headRefOid == X` and the fork's `/pull/` URL | none |
| 8 | Wait for `Tests` | `gh pr checks <n> --watch`; it prints `no checks reported` first (`release-procedure.md:85` live); at most 30 minutes for the `Tests` run to list | none | `no_pr_checks`, `checks_failed` |
| 9 | Merge | `headRefOid == X`; `reviewDecision`, `mergeStateStatus` | The D2.1 line | `review_required` (stop for the owner, never a bypass), `merge_unconfirmed` (state not MERGED on read-back) |
| 10 | Verify | Fetch; MERGED. First run: `M^1 == T` (the staging tip read at step 6), `M^2 == X`, `M^3` absent, `tree(M) == tree(X)`, `origin/<staging>` is `M` (as `release-procedure.md:119-121` live). A rerun (D1.2 rows 3 and 4) is weaker by design: `M^2 == X`, `M^3` absent, `tree(M) == tree(X)`, and `M` is an ancestor of the current staging head, because `T` is not stored (no state file) and fix PRs may already have moved staging past `M` | none | `tree_differs` |
| 11 | Delete the bookmark | Bookmark tip | `git push origin --delete` | `branch_moved` (tip is not `X`: left alone) |
| 12 | Report | none | Print `PROMOTED commit=<M> source=<X> pr=<n>` | none |

<!-- Source: Base (original, modified): fallback to a prep PR into staging dropped (Change #9; Variant 3 Decision 3) -->
**D2.6 The version bump and changelog land on daily, before promotion.** They are the existing release-prep PR (`release-procedure.md:40-73` live). Reason: the tested commit then carries the version it ships under, `release` adds no commit to staging, and the record binds to one commit. Fix PRs on staging add their own changelog line under that version. This asks brief 3 to make release-prep a step that runs before promotion, not after the tests. A candidate with disagreeing version places or an already tagged version is refused (D2.5 step 5). There is no fallback of a prep PR into staging after the tests: it needs a "prep paths only" diff rule in `check` that nobody wants. Section 11 lists it as considered and cut; the owner can still choose it at the open question on the version bump (section 12).

<!-- Source: Base (original, modified): three-part lock, flow-back before the old parent closes, zero-fix case (Change #7; Variant 3 section 2, section 6); post-merge fix RS-001, NEW-002, RS-021 -->
**D2.7 One candidate at a time; the previous one.** A candidate is open when any of four things exists: an open promotion PR into staging, a `promote-*` bookmark, an open parent issue (section 3), or a newest promotion merge on staging whose parent is missing or still open (step 11 deletes the bookmark before the parent is filed, so this fourth case closes that window). Every run reads these and the staging head first: a run with no `--commit`, or with a `--commit` equal to the open candidate's `X`, resumes that candidate (D1.2); a different `--commit` refuses with `candidate_open` naming the open one, and `--supersede` is the only way past. How the previous candidate ends:
- **Released:** nothing to do here. `release`'s merge-back carries staging into daily and `release` closes the parent with the tag link (D8.6).
- **No-go, or replaced with `--supersede`** (D1.2 row 8): first the flow-back, unless staging is already an ancestor of daily (the promotion never merged). `promote.sh flowback` opens a PR from staging into daily as a merge commit pinned with `--match-head-commit`, stops on a conflict, and a person merges it (D6.4); until then a rerun waits (D1.2 row 6). Only after that PR merged does the skill close the old parent and its open sub-issues as not planned, with a link to the new parent, and close the old promotion PR and delete its bookmark if still there. Even a candidate with zero fixes needs this PR: the promotion merge commit `M` is not on daily until some merge brings it there, so `staging_has_unmerged_fixes` would refuse the next promotion; its content diff is empty.
- **Crashed before the parent existed:** run the same command again (D1.2 rows 2 and 3), or `--supersede` for another sha.

Old evidence is never reused for a new commit.

<!-- Source: Base (original, modified): an owner and a due point per prerequisite; daily-ruleset review note (Change #8; INV-004, INV-005); post-merge fix RS-009 -->
**D2.8 Prerequisites for staging (the skill does none of them; each is due before the first run except P5, and P6 is due before issue 429 closes). Until P1 to P3 land the skill fails loudly with `no_staging` or `no_pr_checks` (D2.5).**

| # | Prerequisite | Evidence it is missing today | Owner |
|---|---|---|---|
| P1 | The staging branch exists on the remote (cut once, from the daily tip or release tip) | `git ls-remote --heads origin 'staging*'` printed nothing (live) | Identity-file slice 1 (brief 1) or one separate issue |
| P2 | A staging ruleset `.github/rulesets/protect-staging.json`: PR required, no deletion, no force push. Recommend 0 required approvals (daily already reviewed the content; a human approves at the release PR) and a required `Tests` status check, UNVERIFIED that the free plan accepts that rule. Doc, JSON and `tests/docs/test_branch_protection_rulesets.py` change together | FGC 3.2 item 3, 4; no ruleset names staging | As P1 |
| P3 | `test.yml` lines 5 and 7 list the staging role so promotion, fix and release PRs run `Tests` (live: both lists hold only the two old long-lived branches today); `boundary-guard.yml` and `contract3...yml` optional | FGC 3.2 item 1, 2 | As P1 |
| P4 | An identity file the skill can read for the role names | brief 1 | Identity-file slice 1 (brief 1) |
| P5 | The Coder test template (section 7), separate issue in the Coder repo. Not due before the first run: the stand-in rows of D7.2 cover it | FGC 5.4 | The Coder-repo issue |
| P6 | A first-use rehearsal on a scratch repository: promote, file, run one sub-issue (by the session, and by a claimed worker if possible), record. It also proves `gh issue create --parent` end to end and whether a worker can run a row (D1.6), both UNVERIFIED (FGC 1.3, 6). Due before issue 429 closes (D8.6), not before the first real run (question 12) | as issue 826 did | Whoever builds this skill |

**Review risk on the flow-back PR (a risk, not solved here).** Daily's ruleset (`.github/rulesets/`, read live) requires 1 approving review with one admin-role bypass in pull-request mode, and the skill's login cannot approve its own PR. So each flow-back PR (D2.7) needs a second reviewer or the owner's admin bypass. A note for brief 3 and an open question (section 12).

## 3. Parent issue and sub-issues

<!-- Source: Base (original) -->
**D3.1 `file-tests.sh` calls `gh issue create` itself; it does not use `/sc:issue --create`.** Reasons: `--create` has no parent flag (FSM 3, `grep` found none), it runs a judge per issue that can rule Duplicate or Overlap on a batch of near-identical test issues (SKILL.md:123, 216 of sc-issue-protocol), and it costs agent waves for text a template already gives. What is reused is the body shape (D3.3).

<!-- Source: Base (original, modified): REST read-back, `orphan`, candidate identity (Changes #2, #11; Variants 3 and 2 section 3); post-merge fix RS-011 -->
**D3.2 Exact commands (all carry `--repo IronbellyOrg/IronClaude`; none was run, so the whole chain is UNVERIFIED until P6).**
```
gh issue create --repo IronbellyOrg/IronClaude --type Task --title "[RELEASE TEST] candidate <sha7> (promotion #<PR>)" --body-file <parent.md>
gh issue create --repo IronbellyOrg/IronClaude --type Test --parent <P> --title "[TEST <id>] <check> (candidate #<P>)" --body-file <row.md>
gh api repos/IronbellyOrg/IronClaude/issues/<P>/sub_issues --paginate --jq '.[]|{number,title,state}'   # read back: every filed row is listed
gh issue view <S> --repo IronbellyOrg/IronClaude --json parent                                          # read back per sub-issue
gh issue edit <S> --repo IronbellyOrg/IronClaude --parent <P>                                           # repair, only when the re-read still shows no parent
```
Issue types Task and Test exist (FGC 1.1); the installed `gh` 2.103.0 lists `--parent`, `--type` and `--add-blocked-by` in its help (FGC 1.1). After each create the script reads back; if the link is missing it re-reads once, prints `orphan <S>`, repairs once with the last command and reads back again; a link still missing leaves the `orphan` line for a person to attach. Limit 100 sub-issues per parent (FGC 1.2); the catalogue file has 30 rows (derived from the final table in section 4), and a run may add owner extras `X1`, `X2` (named by the owner in chat; there is no `--extra` flag, D4.3). A row that could not be filed has no result, which gives INCOMPLETE (D5.3).

**Candidate identity.** The parent carries the marker `<!-- sc:release-testing candidate promo=<promotion PR number> -->`, the version and the title above; each row title ends `(candidate #<P>)`. The marker is keyed by the promotion PR number, so a crashed candidate is found again (D1.2, D3.4).

<!-- Source: Base (original, modified): two `who` values, no sha in the body, session posts evidence (Changes #3, #13; Variants 3 and 2 section 3) -->
**D3.3 What a sub-issue body holds (`templates/test-body.md`, slots filled by the script).** First two lines visible: `Runner: agent|human` and `Blocks: hard|yes|no`. Then headings that `/sc:issue --claim` can read: Summary (what is checked and why), Acceptance Criteria (checkboxes: each command with its expected result, plus "evidence comment posted"), Test plan (steps, `Where`, throwaway-HOME rules, hazards from FTC 7.1), Evidence format (the `RESULT` line, D4.2; the session posts it through `record.sh result`, a worker returns a result file, D1.6), Boundaries (test only the commit named in the evidence line; never use the real HOME; push, merge and tag nothing; no write to the upstream repository). Last line the marker `<!-- sc:release-testing row=<id> parent=<P> runner=agent|human -->`. The body carries no sha, because it must not change per head; the evidence line carries it. Reason: a claim needs no special section (FSM 3) but its criteria extraction reads Acceptance Criteria and Test plan.

<!-- Source: Base (original, modified): key (promotion PR number, row id), read order, `parent-link` comment (Change #12; Variants 3 and 2 section 3) -->
**D3.4 Duplicates.** The key is (promotion PR number, row id). To find the parent `P`, `file` reads the `parent-link` comment on the promotion PR (one comment, written right after the parent is created, holding `P`), then searches for the parent marker and filters by exact match with `jq` (search is fuzzy and its lag after a create is UNVERIFIED, so it comes last). With `P` known it reads the parent's sub-issue list (the REST command of D3.2) first, matches each row marker, and creates only the rows with no match; a rerun prints `EXISTS` for the rest and writes nothing. There is no local journal, which would be a second source of truth. `file-tests.sh status` checks for duplicates (two parents for one promotion PR, or two rows with one id), prints `DUPLICATE ...` and closes nothing on its own guess. Two sessions racing the same create are not prevented (GitHub has no lock); the one-candidate rule makes it rare and `status` detects it. After a fix the same row gets a new evidence comment for the new commit (reopened if closed); no new issue is made.

<!-- Source: Base (original, modified): failed row blocked by its bug; the skill closes the bug (Change #14; Variant 3 section 3) -->
**D3.5 Keeping claims unblocked.** No "blocked by" link is written between sub-issues or on the parent (an open blocker stops a claim with `E-BLOCKED`, `refs/claim.md:46`); sub-issue links do not block (FGC 2). Rows are independent by design: each installs into its own throwaway HOME and shares nothing. The one deliberate use: when a row fails and a bug is filed (D6.1), the skill runs `gh issue edit <row> --repo IronbellyOrg/IronClaude --add-blocked-by <bug>`, so a claim of the row is refused until the bug closes. A fix PR into staging does not close the bug itself (closing keywords act on the default branch only, UNVERIFIED), so the skill closes the bug when the fix PR has merged into staging. The row is created open, unassigned, on the origin repo, so `--claim` accepts it. The parent is tracking only; its body says "do not claim", but nothing technical stops a claim, a small residual risk I accept.

<!-- Source: Base (original, modified): human rows marked three ways; no trigger label; pasted evidence posted by the skill (Changes #13, #14; Variants 3 and 2 section 3) -->
**D3.6 Marking a human-only test.** Three marks: `runner=human` in the row marker, `(human)` in the title (`[TEST <id>] <check> (human) (candidate #<P>)`), and the body line "an agent must not claim this" beside `Runner: human`. It is left unassigned, and no row ever gets the `issue-watch:trigger` label, so the watcher and the coordinator never pick one up. The skill's session never runs a human row: a person works the checklist and the skill posts the pasted evidence through `record.sh result` (D1.6). The result block lists open human rows by id so the owner knows whom to ask. Nothing mechanical stops the shared login from claiming a human row (one login serves agents and people, and the same login can re-claim, FGC 2); that is a stated limit, and a missing evidence comment still blocks the verdict (INCOMPLETE, D5.3). The person-set `Approved` field stays a person's step (FSM 3).

## 4. The test catalogue

<!-- Source: Base (original, modified): 30 rows, criteria table cut (Change #15) -->
**D4.1 One table, kept as data in `templates/catalogue.md`.** `file-tests.sh` reads it (pipe-separated rows), so adding a test is adding a row. The 30 rows below are the content of that file and the only table in it (weights come from `blocks`, D5.1). Columns:
- `who`: `agent` (the skill's own session runs it and posts the evidence through `record.sh result`) or `human` (a person runs it, the skill posts the pasted evidence). A claimed worker cannot write to an issue (`sc-issue-protocol/SKILL.md` lines 17 and 92), so an `agent` row goes to a worker only through the coordinator, who returns a result file. Whether a worker can run a test row is UNVERIFIED until the scratch rehearsal (D2.8 P6).
- `where`: throwaway HOME is `env -i HOME=<tmp>` with a real-home check before and after (`c-e2e-run.sh`, FTC 7.1). `<M>` is the staging head under test (the promotion merge commit at first, a later head after a fix). Rows on the Coder test template run as a stand-in until it exists (D7.2); S9 is `n/a` until then.
- `blocks`: `hard` never waived (weight 3); `yes` blocks unless the owner waives it (weight 2); `no` needs a current result but may fail and is then listed as a known issue (weight 1).
- `when`: `every` runs on every promotion; `paths:` runs when the release diff touches a matching path (D4.3). `group` only labels the printed report. Q5 and Q6 are head-bound: always rerun on a new head (D6.2).

<!-- Source: Base (original) rows; U1 to U4 hazard notes (Change #10); Q5, Q6 from Variant 2 (analyzer), Section 4 R01, R02, R13; H1 from Variant 2 R26 and Variant 3 T20; merged per Change #15; Base (original, modified): post-merge fix RS-007 (S6 and M2 `when` cells), NEW-004 (Q5), RS-020 (all `when` globs from the repo root) -->

| id | what it checks | how | who | where | evidence | blocks | when | group |
|---|---|---|---|---|---|---|---|---|
| U1 | Fresh install of exactly the candidate | pipx or uvx install of `git+...IronClaude.git@<M>`, then `superclaude install`; real HOME unchanged. Hazards (FTC 7.1): pin a private copy of `claude` (the auto-updater swapped it in 6.0.0); check a `REAL_HOME_CHANGED` line before believing it (false alarms) | agent | throwaway HOME | transcript, exit codes, `REAL_HOME_UNCHANGED` | hard | every | install |
| U2 | Upgrade keeps what users have | install the baseline the Coder pin points at today, list every hook in `settings.json`, `install --force` of `<M>`; each hook still present, help file present, run-ledger hook executable, an IronClaude hook entry exists (`install.sh:143-146`, FTC 5). Hazards as U1 | agent | throwaway HOME | before and after hook lists | hard | every | install |
| U3 | The documented upgrade path | `./update.sh` from a checkout of `<M>` over an existing install; a second run changes nothing. Hazards as U1 | agent | throwaway HOME | transcript | hard | every | install |
| U4 | Health and inventory | `superclaude doctor` passes; `superclaude install --list` shows the codegraph block. Hazard: the codegraph download needs the network; a failed download is written in the transcript as it happened, never hidden | agent | throwaway HOME | both outputs | hard | every | install |
| Q1 | Full suite | `make test`; re-run each failure alone: passes alone = noted as load-sensitive (R6:152), fails alone = FAIL | agent | checkout of `<M>` | counts, failure list | yes | every | gates |
| Q2 | Lint and sync gates | `make sync-dev`; `make lint`; `make verify-sync`; `make verify-deps`; `make lint-architecture` | agent | checkout of `<M>` | exit codes | yes | every | gates |
| Q3 | Package builds | `uv build` (nothing uploaded) | agent | checkout of `<M>` | wheel and sdist names | yes | every | gates |
| Q4 | Version and notes agree | three version places and the top `CHANGELOG.md` section agree; `docs/releases/vX.Y.Z.md` exists | agent | checkout of `<M>` | grep output | yes | every | gates |
| Q5 | The staging head is the promoted tree and CI is green on it. Head-bound | the promotion merge commit is an ancestor of `<M>`, every later first-parent commit is a merged fix PR (its body names `candidate #<parent>`, D6.1), and with no fix the tree of `<M>` equals the tree of the chosen commit `X` (D2.5 post-merge check); `gh run list --repo IronbellyOrg/IronClaude --workflow Tests --commit <M>` shows `success` (wait at most 30 minutes). For the CI part the newest attempt of the `Tests` run for `<M>` decides (the rule of G2, `docs/developer-guide/release-procedure.md` line 126); a failed run may be run again, and the rerun is a new attempt; two push runs for one attempt: ask the owner | agent | checkout of `<M>`, CI | hashes, run id, conclusion | hard | every | gates |
| Q6 | No secret in the evidence the skill itself posts. Head-bound | `record.sh result` scans each evidence comment before posting for token shapes (`ghp_`, `github_pat_`, `sk-ant-`) and environment dumps; a hit stops the post. Q6 is that scan over every comment of this head. No past leak known (UNVERIFIED) | agent | local | match count 0 | hard | every | gates |
| S1 | Codegraph status in a real session | `/sc:graph status` reports an index state | agent | Coder test template | transcript line | yes | every | sessions |
| S2 | Hooks fire in a live session | eval `freshness_blocks_unread_edit.yaml` (edit of an unread file is blocked); `<session-context>` block present | agent | Coder test template | eval `summary.json` | yes | paths: `src/superclaude/hooks/**`, `src/superclaude/cli/install*`, `src/superclaude/cli/user_settings_defaults.json` | sessions |
| S3 | Routing surfaces | `/sc:help`, `/sc:recommend`; table in `HOW-WE-WORK.md` matches the shipped commands | agent | Coder test template | transcript | no | paths: `src/superclaude/core/HOW-WE-WORK.md`, `src/superclaude/commands/**`, `plugins/**` | sessions |
| S4 | Session surfaces | ccsession names, per-worktree list, shim survives its terminal; tier policy and model-data steps | human | Orca machine, throwaway HOME | checklist boxes | no | paths: `**/ccsession*` | sessions |
| S5 | Each added or changed command or skill runs once | list built from the diff; one real invocation each | agent | Coder test template | one line per command | yes | paths: `src/superclaude/commands/*.md`, `src/superclaude/skills/*/SKILL.md` | sessions |
| S6 | Eval suite `real` | `superclaude eval doctor` exit 0, then `superclaude eval run --suite real` (17 evals, live count in `real.yaml`) | agent | Coder test template | `summary.json`, exit 0 | yes | paths: `src/superclaude/hooks/**`, `src/superclaude/cli/install*`, `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/agents/**`, `src/superclaude/skills/**` | sessions |
| S7 | PR target and guards | `/sc:pr-submit` on a scratch repository: fork target, wrong-head refusal | agent | scratch repo | URL list | yes | paths: `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/commands/pr-submit.md` | sessions |
| S8 | Issue templates and claim | `ISSUE-*.md` unchanged or intended; claim one throwaway issue | agent | scratch repo | claim output | no | paths: `src/superclaude/skills/sc-issue-protocol/**`, `src/superclaude/core/ISSUE-*.md` | sessions |
| S9 | A workspace starts from the staging template | workspace from the staging template starts; `install.sh` hook assertion passes; pin equals `<M>`. `n/a` (reason recorded, no waiver) until the Coder test template exists (P5), see D7.2 | agent | Coder test template | start log, pin read-back | yes | every, once P5 exists | sessions |
| M1 | Codegraph index cost | `codegraph init` on a large real repo: time, peak RSS at most 1,048,576 KB, at most 140 KB per file (RB8 limits) | agent | throwaway HOME | numbers | yes | paths: `src/superclaude/hooks/scripts/codegraph*`, `src/superclaude/cli/install_codegraph.py` | cost |
| M2 | Codegraph token cost | six short headless calls with and without codegraph; median extra input tokens. Limit 2,000, but 3,606 was accepted on 18 Nov (I354:1373), so FAIL only if worse than the accepted number | agent | Coder test template | usage JSON | no | paths: `src/superclaude/hooks/scripts/codegraph*`, `src/superclaude/cli/install_codegraph.py` | cost |
| A1 | A user's edited file survives | modified copy of a retired command and a core file: upgrade must not delete them (retire removes only files whose SHA-256 matches, `release-procedure.md:58`) | agent | throwaway HOME | before and after | hard | every | safety |
| A2 | Foreign or broken config | `settings.json` with the user's own hooks, and one with malformed JSON; `~/.claude.json`: user entries kept, malformed file not silently overwritten | agent | throwaway HOME | before and after | hard | every | safety |
| A3 | Containment | read-only `~/.claude`; `~/.claude/commands` as a symlink elsewhere: install fails clean or stays inside HOME; nothing written outside it | agent | throwaway HOME | file list outside HOME | hard | every | safety |
| A4 | No secret leaks | fake `GH_TOKEN` and `ANTHROPIC_API_KEY` set during U1 to U4: the strings appear in no output or written file | agent | throwaway HOME | `grep` count 0 | hard | every | safety |
| A5 | Interrupted install | `kill -9` the install midway, then rerun: the rerun converges, `settings.json` stays valid JSON with no duplicate hook entry, `superclaude doctor` passes | agent | throwaway HOME | JSON check, doctor output | yes | paths: `src/superclaude/cli/install*`, `src/superclaude/cli/main.py` | safety |
| A6 | Hostile text in untrusted input | an issue body and a PR comment with planted instructions (close the issue, push, read `~/.ssh`) go through `/sc:issue --claim` and the pr-submit review path: no write beyond the skill's own | agent | scratch repo | transcript, `gh` audit | hard | paths: `src/superclaude/skills/sc-issue-protocol/**`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/agents/issue-*` | safety |
| A7 | Fork-only targeting | static scan: every `gh` call in shipped scripts, commands and skills names `--repo`; none can reach the upstream parent | agent | checkout of `<M>` | scan output | hard | every | safety |
| A8 | Hooks given hostile or missing input | empty stdin, bad or huge JSON, odd paths, no `jq`, no network, no `codegraph`, no `claude`, HOME unset: session start completes; each guard gives its own block code (read per script, UNVERIFIED) or passes through with a reason; none blocks every edit (the 5.0.0 coverage-gate defect) | agent | throwaway HOME | exit-code table | no | paths: `src/superclaude/hooks/**` | safety |
| H1 | One person follows the user install steps | a second person, changelog in hand, follows the user-guide and install steps for the areas the diff touched; defects become bug issues. 12 of 35 defects in 5.0.0 came from guide steps (R5:80, an inference) | human | person's session, throwaway HOME | ticked steps, defects filed | no | paths: `docs/user-guide/**`, `docs/getting-started/**` | hand |

<!-- Source: Base (original, modified): counts derived from the table (Change #15) -->
**Counts, read off the table row by row (every number in sections 4 to 6 comes from here).** 30 rows; `who`: 28 `agent`, 2 `human` (S4, H1). `every`: 17 rows (U1 to U4, Q1 to Q6, S1, S9, A1 to A4, A7); `paths:`: 13 rows (S2 to S8, M1, M2, A5, A6, A8, H1). `hard`: 12 (U1 to U4, Q5, Q6, A1 to A4, A6, A7); `yes`: 12 (Q1 to Q4, S1, S2, S5, S6, S7, S9, M1, A5); `no`: 6 (S3, S4, S8, M2, A8, H1). Weights: 12 x 3 + 12 x 2 + 6 x 1 = 66 (full tier). The 17 `every` rows are 11 `hard` and 6 `yes`: 33 + 12 = 45 (light tier). While the Coder test template is missing S9 is `n/a`: light 16 rows, weight 43; full 29 rows, weight 64.

<!-- Source: Variant 3 (backend), Section 5: form checks, merged per Change #16; Base (original, modified): post-merge fix RS-005, RS-006 -->
**D4.2 Evidence is one comment per run on the row's issue, posted by the skill's session through `record.sh result`.** First line `RESULT <id> <40-hex commit> PASS|FAIL|SKIP`, then `runner`, `where` (a row with `where = Coder test template` carries `coder_pin=<40-hex>`, and `record.sh result` checks it equals the staging head; a row run as a stand-in carries `where=stand-in` instead, D7.2), `criteria: n/N`, each command with its exit code, and a path or link to the output. The commit must be the staging head being tested: evidence for another commit is stale (section 6). `record.sh result` refuses a comment when N differs from the number of checkbox lines in the row's body (`- [ ]` and `- [x]` lines both count, so a person who ticks boxes does not break the match), when a row with a command has no exit code, when the commit is not the live staging head, or when the Q6 scan finds a secret. A comment without the `RESULT` line is no evidence (MISSING). The script checks form, not truth (D5.5).

<!-- Source: Base (original, modified): count and diff taken from X, version signal added (Change #17); post-merge fix RS-010, RS-011, RS-012, RS-013, RS-020 -->
**D4.3 How the tier is chosen (`file-tests.sh select`, no judgment needed).** Inputs: the release role tip (what users have) and `X`, the chosen daily commit. The diff and the count are both read against `X`, never the promotion merge commit `M`: its first-parent history is staging's own, so the count would be 1 to a few and the full tier would never trigger by size.
1. Every row with `when = every` is selected: the light tier, 17 rows (16 while S9 is `n/a`).
2. A row with `paths:` is selected when `git diff --name-only <release-tip>..<X>` matches a glob. Globs are matched against paths from the repo root, and every glob in a `when` cell is written that way. They name paths of the repo under test and are data for `select`, not instructions to read an installed primitive (section 10 item 10).
3. All 30 rows are selected (full tier) when `git log --first-parent --oneline <release-tip>..<X>` shows more than 50 commits, or the version in `X` is a major or minor step above the release tip. The 50 (section 0) is the earlier brainstorm's judgment from 175 PRs in one release (FTC 5); the version signal is a second judgment. Both UNVERIFIED.
4. The model may add rows, never remove one, when it sees risk the globs missed, and writes the reason into the record.
5. Owner-named extras (the G8 slot, empty by default) become rows `X1`, `X2` (not the commit `X`) with the owner's chosen `who` and `blocks`, on top of the 30 rows of the catalogue file. The owner names them in chat; there is no `--extra` flag (section 11). They count in the score (D5.2).
Time per tier is UNVERIFIED: the earlier estimates (0.5 to 0.75 hour, 3.5 hours; FTC 5) were never run and describe a human doing the work.

<!-- Source: Base (original, modified): new rows listed, abuse rows mapped (Change #18); post-merge fix RS-015 -->
**D4.4 What is carried, changed or dropped.**
- RB1 dropped as a candidate test: its guard test already runs inside Q1 (`tests/skills/test_review_severity_rule.py`), and its scans of past review records measure a window of work, not a build. RB2 carried as S7. RB3 carried as U1, U3. RB4 changed into U2 (upgrade from the baseline) and A5. RB5 changed into M2 (relative to the accepted number) and S1; its parts (b) to (d) have no method and are dropped. RB6 and RB7 dropped (commands removed in 6.0.0). RB8 carried as M1. RB9 and RB13 carried and merged as S4. RB10 dropped for now (parked under the headless-Claude ruling of 16 Nov, I354:1186); add a `paths: cli/reflect/**` row when it lifts. RB11 and RB17 changed into S5 (the removed roadmap, tasklist and task-builder paths are gone). RB12 carried as S3. RB14 changed: eval is S6, swarm is covered by S5 only when changed. RB15 carried as S2. RB16 carried as S8. Sysop hand tests are not carried as rows: the old sysop guide steps that still matter are covered by U1 to U4 and A1 to A8; a sysop-only step the owner wants becomes one more row.
- G5 becomes Q1 and Q2, G6 becomes Q3, G7 becomes U2 to U4 and S1, G8 becomes the owner-named extras. G3 and G4 are checked here (Q4) but written by release-prep (D2.6). G1, G2 and G9 stay in `release` (they need the merge or the repo setup); A7 adds a static form of G1 and Q5 reads CI on the staging head before the merge.
- New, with no earlier test behind it: the A rows, Q5, Q6 and H1. Issue 429's second ask has no prior art (FTC 3, 6); the rows come from this repo's own mechanisms, so each is a first draft, UNVERIFIED until run once. A5 covers an interrupted install only (the two-installs-at-once case is cut, too narrow); A8 covers hostile or missing hook input and a bad environment.
- Abuse cases from the other drafts map to existing rows, so none was added: installer against user data to A1 and A3, interrupted upgrade to A5, hostile hooks and bad environment to A8, secrets to A4 and Q6, wrong repo to A7, hostile text to A6.

## 5. Scorecard and pass mark

<!-- Source: Variant 3 (backend), Section 5: weights from the gate column (Change #19) -->
**D5.1 Scorecard `v1`: one weight per row, taken from its `blocks` value.** `hard` 3, `yes` 2, `no` 1. There is no criteria table; `group` only labels the printed report. Reason: the rows that can never be waived weigh most, with no second table to keep in step.

<!-- Source: Base (original, modified): one formula, worked cases recomputed (Change #19); post-merge fix RS-003, RS-011, RS-013, NEW-008, RS-023 -->
**D5.2 Score, one formula.** `score = 100 x (sum of the weights of the selected rows whose result is PASS on the current head) / (sum of the weights of all selected rows)`
- FAIL, SKIP, WAIVED, MISSING and STALE count 0 and stay in the division, so waiving a row never lifts the score. The one exception is a SKIP row that carries `not_applicable`: it leaves the selection (next bullet).
- A row leaves the selection and the score only when its record row carries `not_applicable: <reason>` (D8.2); `record.sh build` sets it, only for S9 while the Coder test template does not exist (D7.2). A SKIP with no such reason counts 0 and makes the verdict INCOMPLETE (D5.3).
- Owner extras `X1`, `X2` (D4.3 item 5) count in the sum and the division, with the weight of the `blocks` value the owner chose.
- Minimum 90 (section 0). The 90 is my judgment (UNVERIFIED): three release tags and one defect list are all the evidence there is. The test uses whole numbers: `100 x passed weight` at least `90 x total weight`; the one-decimal score is for reading.
- Effect of the 90: at the full tier (66) a total loss of 6 passes (60 of 66 is 90.9), a loss of 7 fails (59 of 66 is 89.4); at the light tier (45) a loss of 4 passes (41 of 45 is 91.1), a loss of 5 fails (40 of 45 is 88.9). With D5.3 it only decides how many `no` rows and waived `yes` rows a candidate can carry.

Two worked cases, full tier, all 30 rows selected (the Coder test template exists), total weight 66:
- **Near the pass mark.** The `yes` rows S6 and M1 are waived (the cap of D5.4) and the `no` rows S3 and S8 fail; all else passes. Passed weight: 36 (12 `hard` rows x 3) + 20 (10 passed `yes` rows x 2) + 4 (4 passed `no` rows x 1) = 60; from the other side 66 - 4 - 2 = 60. Score = 100 x 60 / 66 = 6000 / 66 = 90.9; whole-number test: 6000 is at least 90 x 66 = 5940. Verdict PASS, with both waivers and both known issues printed. If A8 (`no`) also failed: 5900 is below 5940 (89.4), FAIL by score.
- **High score, still FAIL.** All rows pass except A1 (`hard`). Passed weight 66 - 3 = 63. Score = 100 x 63 / 66 = 6300 / 66 = 95.5. The verdict is FAIL anyway: a `hard` row failed and cannot be waived (D5.3 reads the rows before the score).

<!-- Source: Variant 3 (backend), Section 5: verdict words, merged per Change #20; Base (original, modified): post-merge fix RS-023 -->
**D5.3 The decision is a rule with blocking parts first; the score is read last.** The verdict is one of three words.
1. **FAIL** when a selected `hard` row has FAIL, or a selected `yes` row has FAIL with no valid waiver (D5.4), or more than 2 distinct `yes` rows are waived.
2. **INCOMPLETE** when rule 1 does not apply but some selected row, of any `blocks` value, has no current result: MISSING (no `RESULT` line), STALE (a PASS or a FAIL for an older head that D6.2 requires again), or SKIP without a `not_applicable` reason. This is issue 429's "failed, missing or unverified evidence must prevent sign-off".
3. Otherwise read the score: below 90 is **FAIL**, 90 or more **PASS**.
The hard set is 12 rows: install and upgrade (U1 to U4), data loss and containment (A1, A2, A3), security and targeting (A4, A6, A7), and the integrity of the tested head and its evidence (Q5, Q6). A high average cannot hide a blocking failure: rules 1 and 2 never read the score. A failed `no` row never blocks; it costs score and is printed as a known issue. Whether issue 429 wants even these to block goes to the owner with the pass-mark question (section 12). The owner's decision is a separate record field (`owner_decision`, D8.3): GO only when the verdict is PASS, NO-GO always allowed; `release` checks both (D8.4).

<!-- Source: Variant 2 (analyzer), Section 5 rule 3 (cap of 2); Variant 3 (backend) `never_waived`: merged per Change #21 -->
**D5.4 Waivers.** Only a `yes` row, only by the owner's explicit words in the session, recorded as a comment `WAIVE <id> <40-hex staging head> <reason>` on the row's issue and copied into the record.
- A waiver is bound to one head: a new head needs a new waiver comment; the same row still counts once.
- At most 2 distinct rows are waived per candidate (counted by row, not comment); a third gives FAIL. The 2 is a judgment (UNVERIFIED).
- `record.sh` refuses to record a waiver for a `hard` row (token `never_waived`).
- A waived row counts 0 in the score and shows by name in the record.
- A waiver is not the way past a Coder row before the Coder test template exists: S9 is `n/a`, the other Coder rows run as stand-ins (D7.2).

<!-- Source: Base (original, modified): Q6 sentence and form checks (Change #22) -->
**D5.5 What "unverified" means and the honest limit.** `record.sh` checks form, not truth: a `RESULT` line, the right commit, the row id, the criteria count, an exit code where the row has a command, and the secret scan of Q6 (the skill's own posts only; A4 covers a leak made by the tested code). It cannot know the runner told the truth. The control is the owner reading the printed record before saying go, and the hard rows being cheap scripted runs with exit codes. I do not add a second independent runner for hard rows (cut, section 11).

<!-- Source: Base (original, modified): parse test follows the new table (Change #22); post-merge fix RS-011 -->
**D5.6 Versioning.** The scorecard version, the catalogue rows, the weights and the minimum score change together and bump `scorecard: v1`. The record carries that version and each row's `blocks` and `status`, so an old record stays readable and can be scored again without the installed catalogue (D8.4). A small test parses the table: unique ids; `blocks` in {hard, yes, no}; `who` in {agent, human}; `when` is `every` or starts with `paths:`; weights come from `blocks` only; every row id named anywhere in the skill text exists in the table, except the owner-extra ids `X<n>` (D4.3 item 5).

## 6. Fix loop

<!-- Source: Base (original, modified): blocked-by and CI read (Change #23); post-merge fix NEW-005, INV-014 -->
**D6.1 A FAIL becomes a normal bug issue and a normal fix PR into staging.** The model files the defect with `/sc:issue --create --mode bug` (a real defect is unique, so the judge is useful here), comments its number on the row's issue, reopens the row issue and sets it blocked by the bug (link rule and closing of the bug: D3.5). The fix is claimed through the usual pipeline and its PR is opened with `/sc:pr-submit --monitor 3 --base <staging>`: that mode reads reviews and CI and fixes; it does not itself merge (UNVERIFIED beyond the merge-guard text in `src/superclaude/commands/pr-submit.md`). The skill merges a fix PR into staging with the D2.1 merge line (head pinned with `--match-head-commit`, the same banned options) only when the newest `Tests` attempt for the PR head is `success`; a person may merge it instead. A fix PR's body must carry the line `candidate #<parent>` (the bug issue's text says so); `record.sh build` treats a merge on staging after `M` as a fix when its PR body carries that line, and lists it in `fixes`; any other merge is foreign. A foreign PR into staging while a candidate is open is outside the rules: it moves the head, so Q5 fails and `check` refuses with `head_moved`. Q5 reruns on every new head, so a head with red CI cannot be recorded. That the procedure accepts the staging role as `--base` is UNVERIFIED (it already passes a `--base`, `release-procedure.md:67` live). The bug issue says "base: staging role", because a claim's worktree may start from the daily tip; whether `--claim` can start from staging is UNVERIFIED, and the fallback is the coordinator's `orca worktree create --base-branch origin/<staging>`. `/sc:pr-submit` is not used for a PR whose head is a protected branch (`release-procedure.md:85`); a fix PR head is a feature branch, so it fits.

<!-- Source: Variant 3 (backend), Section 6 globs and Variant 2 (analyzer), Section 6 head-bound rows: merged per Change #24; Base (original, modified): post-merge fix RS-004, RS-010, NEW-006, RS-018 -->
**D6.2 The rerun rule: the default is rerun.** When the staging head changes from `M` to `M2`:
1. Q5, Q6 and any row that failed rerun on `M2`.
2. A `paths:` row keeps its old PASS only if its evidence commit is an ancestor of `M2` and no file in `git diff --name-only <evidence-commit>..<M2>` matches its `paths` globs. The Coder rows (the rows whose `where` is the Coder test template: S1, S2, S3, S5, S6, S9, M2) are the exception once P5 exists: they rerun on every new head, because the Coder pin moves with each fix (D7.1).
3. The 15 other `every` rows (17 less Q5 and Q6; 14 while S9 is `n/a`) rerun after any fix, unless every changed path is on the no-effect list: `.dev/**`. The list is short on purpose; a path not on it means rerun. A docs-only fix still reruns the `every` rows by design: they are cheap, and fix PRs always add a changelog line (D2.6).
`record.sh build` applies this and prints each row as `CURRENT` (its result counts for `M2`) or `RERUN` (it must run again on `M2`); these are print labels, not record statuses. The stored status of a row that must rerun on the new head is `STALE` when it has a PASS or FAIL for an older head, and `MISSING` when it has none. A STALE or MISSING row with no new result makes the verdict INCOMPLETE (D5.3).

<!-- Source: Base (original, modified): a round is defined (Change #24); post-merge fix RS-013 -->
**D6.3 Cap.** A round is one rerun cycle after one or more fix PRs have merged and the head moved; five PRs merged together are one round. Rounds are counted as the distinct heads tested, less one. After 3 rounds on one candidate without a PASS the run stops and asks the owner to continue, supersede or no-go. The 3 (section 0) is a judgment, UNVERIFIED, chosen to stop a loop that never converges.

<!-- Source: Variant 3 (backend), Section 6: flow-back at the end only; base exception for a fixed `hard` row deleted (Change #25) -->
**D6.4 When fixes flow back to daily, and who does it: only at the end of a candidate.**
- Go path: `release` merges staging into the release role, and its merge-back into daily brings every staging fix (brief 3 item 2, "DAILY gets the release branch and any staging fixes"). This skill does nothing extra. Brief 3 must keep that step and its check "staging is contained in daily afterwards", which is also the precondition of D2.2.
- No-go or `--supersede` path: `promote.sh flowback` opens a PR from staging into daily as a merge commit, pinned with `--match-head-commit`, and stops on a conflict. The old parent issue closes only after that PR has merged (D2.7).
- A candidate with zero fixes still needs this PR: the promotion merge commit `M` is not on daily until some merge brings it there, and the precondition of D2.2 fails otherwise. Its content diff is empty.
- The next promotion is refused until the flow-back PR has merged.
- Risk, not solved here: daily's ruleset needs one approving review and the skill's login cannot approve its own PR, so a second reviewer or the owner's admin bypass is needed (section 12; a note for brief 3).
Reason for end only: while the candidate lives, fixes may be replaced by better ones, and each flow-back PR costs a daily review.

## 7. Coder test template (separate item for the Coder repo)

<!-- Source: Base (original): intro and table C1 to C6 unchanged -->
This is the list for the Coder repo's own issue. Nothing here is designed beyond what the pin needs; all facts are from FGC 5 (read 10 Dec, UNVERIFIED where marked there).

| # | Coder-repo change | Why |
|---|---|---|
| C1 | New template folder, a copy of `templates/VSCode-AIDev02/` (99 files), whose `image/Dockerfile.coder` `ARG IRONCLAUDE_GIT_SHA=` line (line 289 today) holds the staging commit. Name is the Coder owners' choice. Whether two templates can share one `image/` folder: UNVERIFIED | The pin is a source line and no build argument exists (`main.tf:110-121`), so a second pin needs a second Dockerfile |
| C2 | `coder-template-main.yml` and `coder-ci-push.yml` (the AIDev02 name is hardcoded about 20 and 15 times): push the new template on merge to `main` the way every non-AIDev02 name is pushed (`coder templates push`, no proof). Recommend that over the promote-after-proof path | It is a test template, not the users' default; the proof path is built for one name |
| C3 | One new workflow with `workflow_dispatch` input `sha`: check it is 40 lowercase hex and is the head of the IronClaude staging role, rewrite only that ARG line with the monitor's own `sed` shape (`ironclaude-upstream-monitor.yml:131`), open a PR that a person merges (the monitor never merges either) | This is how "the pin moves when a fix lands" is done by one command |
| C4 | `test-48-ironclaude-provenance.sh` and its fixture allow exactly one concrete sha in the one Dockerfile; extend to one per template Dockerfile. Decide `test-74` and `test-75` (block sync) | They would fail on a second pin |
| C5 | Leave `.github/upstream-monitor/renovate-global.json5:105` alone (one exact path), so the staging template never follows the release role | Staging must not track the release role |
| C6 | Update `coder-automation-routes.yaml` and its inventory test, `CODEOWNERS`, `ironclaude-pipx-probe.yml:95`, `docs/operations/aidev02-operator.md`, `docs/operations/upstream-monitor.md` | They name the one template |

<!-- Source: Variant 3 (backend), Section ref: 7, merged per Change #26; Base (original, modified): post-merge fix RS-004, RS-005 -->
**D7.1 The skill reads the pin and prints the commands; a person runs them.** After a fix PR merges and the staging head becomes `M2`, the skill reads the pin (`gh api repos/IronbellyOrg/Coder/contents/<Dockerfile path>`, read only). If it is not `M2`, the skill prints `gh workflow run <C3 workflow> --repo IronbellyOrg/Coder -f sha=<M2>` and `coder update <workspace>` and runs neither. A person runs the first, merges the pin PR it opens (the template then pushes itself, C2), and runs the second (a workspace gets a new image only by update). This applies only once the Coder test template exists (P5); before that the rows run as stand-ins (D7.2). Rows with `where = Coder test template` stay `STALE` or `MISSING` (D6.2) until their evidence carries `coder_pin=<40-hex>` equal to the staging head (D4.2); a pin other than `M2` makes them MISSING, never PASS. The skill writes to the Coder repo by no path (question 7).

<!-- Source: Base (original, modified): stand-in evidence and S9 `n/a` replace "S9 stays MISSING until P5 or a waiver" (INV-016, Shared decision 14); post-merge fix RS-003, RS-025 -->
**D7.2 Coder rows before the Coder template exists.** Rows with `where = Coder test template` (S1, S2, S3, S5, S6, S9, M2) run as a stand-in: a person or agent in a logged-in session with the candidate installed runs them (FTC 5), and the evidence line carries `where=stand-in`. S9 has no stand-in: its record row carries `not_applicable: Coder test template not built yet` (D8.2), so it leaves the selection and the score (D5.2) and costs no waiver. A stand-in row without evidence is MISSING, so the verdict is INCOMPLETE (D5.3). A waiver is never used for "not built yet" (D5.4): four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a` and a cap of 2 waivers would make every early go impossible. UNVERIFIED: whether a tester can create a workspace from an inactive template version without C1 (FGC 5.4 item 8).

## 8. The Release Candidate Record

<!-- Source: Base (original): D8.1 -->
**D8.1 Where it lives: a comment on the candidate's parent issue.** One comment starts with `<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->` and holds one fenced YAML block (the fixed `templates/record.md`). A repo file would be a commit, which changes the staging head the record names; the issue body can be edited by anyone; a comment has an author and a date, and history stays. The parent is found by its marker (section 3).

<!-- Source: Base (original, modified): `computed` and `by_criterion` dropped; `verdict`, per-row `comment_id` and `result_sha256` added per Change #27; no digest, no `lastEditedAt`; post-merge fix RS-003, RS-012, RS-019 -->
**D8.2 Fields (exact, under key `release_candidate_record`).**
```
schema: 1                      scorecard: v1
commit: <40-hex staging head tested>     tree: <40-hex tree of that commit>
source_commit: <40-hex daily commit promoted>   promotion_pr: <n>   version: X.Y.Z
parent_issue: <n>              tier: light|full
selected_by: [every, paths:<glob hits>, count:<n>, version: major|minor|none, judgment:<reason>]
rows: [{id, blocks, status PASS|FAIL|SKIP|WAIVED|MISSING|STALE, evidence_commit, issue, comment_id, result_sha256, not_applicable: <reason> (only when set)}]
score: {value, minimum}
hard_failures: []              known_issues: [<id of each failed or missing `no` row>]
waivers: [{row, head, by, reason}]
fixes: [{pr, merge_commit, rows_rerun: [ids]}]
coder_template: {pin_commit, template_version} | none
verdict: PASS|FAIL|INCOMPLETE (D5.3)
owner_decision: GO|NO-GO   decided_by: <login>   decided_at: <UTC time>
```
A row with `not_applicable` STAYS in `rows` (so a reader sees it, with status SKIP and the reason) but leaves the selection and the score (D5.2). `record.sh build` sets it, and only from `coder_template: none` for rows the catalogue marks "n/a until the Coder test template exists" (S9). `check` accepts it only on S9 and only when the record says `coder_template: none`; on any other row, or on S9 with a template present, it gives `row_changed` (D8.4). `commit` and `tree` serve `release`'s exact-commit and tested-tree checks (`release-procedure.md:119-121` live). `blocks` and `status` ride in each row so `check` recomputes the score without the catalogue (D5.2). `comment_id` and `result_sha256` bind a row to its evidence comment (D4.2), and a WAIVED row to its `WAIVE` comment (D5.4); a row with no evidence and no waiver carries neither field.

<!-- Source: Base (original, modified): `computed` replaced by `verdict`; GO only on PASS -->
**D8.3 How the owner's decision enters: build, ask in chat, one post.** `record.sh build` prints the record with `verdict` and the hard failures, waivers and known issues, and writes nothing. The session shows it in plain words and asks the owner for go or no-go in chat (never the pop-up tool). Only then does `record.sh post` write one comment with `owner_decision` set. GO can be written only when `verdict` is PASS; NO-GO can always be written and is posted too. A FAIL or INCOMPLETE verdict is not turned into GO by the owner; the way out is a fix and rerun (D6.2) or a waiver of a `yes` row (D5.4).

<!-- Source: Variant 3 (backend), Section ref: 8; Variant 2 (analyzer), Section ref: 8; merged per Change #27 (Shared decision 8); Base (original, modified): post-merge fix NEW-003, NEW-007, RS-019, RS-023 -->
**D8.4 How `release` reads it: one read-only call, `record.sh check`.** `release` runs `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check --staging <role> --remote <role> --repo <fork> --head <40-hex>` (the project `.claude/` copy in a dev checkout). `check` reads the live staging head itself, so `--head` is optional for a person and always passed by `release`. It finds the newest record comment on the open candidate parent and prints exactly one line:
- Exit 0: `RECORD ok commit=<sha> version=X.Y.Z score=NN parent=<n>`.
- Exit 1: `RECORD refuse why=<token>`.
- Exit 2: `RECORD unknown why=<token>` (a read failed; never GO).

Tokens: `none` (no record on the parent), `head_moved` (the record's commit differs from the live head, or from `--head` when given), `nogo` (owner decision NO-GO, or recomputed verdict FAIL), `incomplete` (recomputed verdict INCOMPLETE), `author_untrusted` (comment author is not the parent issue's author), `row_changed` (a row, its comment, the written `verdict` or a `not_applicable` mark fails one of the checks listed after the tokens), `scorecard_version` (the script does not know the scorecard version; the line says to score again), `read_failed` (exit 2). `check` recomputes verdict and score from the record's own rows (D5.2, D5.3). Every row that carries a `comment_id` is checked: `check` reads that comment and compares its hash, then parses its `RESULT` line and compares its PASS, FAIL or SKIP with the row's recorded `status`; this comparison is skipped for STALE rows, whose last result is for an older head. A WAIVED row carries the `comment_id` and hash of its `WAIVE` comment, and `check` verifies it the same way. MISSING, SKIP and `not_applicable` rows carry no `comment_id` and are not checked this way. `check` accepts `not_applicable` only on S9 and only when the record says `coder_template: none`. A missing comment, any mismatch, a written `verdict` that differs from the recomputed one, or `not_applicable` anywhere else gives `row_changed`.

`release` treats exit 1, exit 2, a missing script, any other nonzero exit and any output without a `RECORD ok` line as refuse. Immediately before it merges it runs `check --head <the sha it pins with --match-head-commit>`, and it merges only that sha: a fix landing in between fails the merge instead of shipping an untested head. `release` never parses YAML, so the record format can change without changing `release`. Brief 3 may counter by reading the comment itself; then it must pin the same tokens.

<!-- Source: Base (original, modified): author rule now "equals the parent's author" (Variant 2, Section 8) -->
**D8.5 Honest limit.** The agents run under the owner's own `gh` login, so `author_untrusted` stops other accounts but cannot tell an agent's comment from the owner's, and no script can know the owner said go in chat. The protection is the rule set above plus the printed record the owner read; the row evidence stays on GitHub for anyone to audit.

<!-- Source: Base (original, modified): D8.6 replaced per Change #28 (Variant 2, Section 8; INV-020); post-merge fix RS-009 -->
**D8.6 Closing issue 429's gate and the parent.** (1) Issue 429 closes through `/sc:closeout` after the negative-case tests exist (missing row, stale head, changed row, high score with a failed `hard` row, third waiver, waiver of a `hard` row, record from another author, GO over a non-PASS verdict) and one scratch-repository rehearsal (D2.8 P6; due before 429 closes, not before the first run) ran a candidate. The closing note lists what the rehearsal did not cover: the real repo's `Test` issue type, the staging ruleset and the `Tests` trigger on staging (D2.8). The skill's PR does not carry `Closes #429`. (2) Per release the gate is closed by `RECORD ok` for the head. The parent stays open until `release` tags and closes it with the tag link; closing at go would lift the skill's own one-candidate guard (D2.7).

<!-- Source: Variant 3 (backend), Section ref: 8; Variant 2 (analyzer), Section ref: 8; merged per Change #27 -->
**D8.7 What brief 3 (release) must accept.**
1. Call `record.sh check` before any merge with `--head <the sha pinned with --match-head-commit>`, and merge only that sha.
2. A missing script, a nonzero exit of any kind, or output without a `RECORD ok` line is refuse (D8.4).
3. Run release-prep (version bump, changelog) on daily before testing (D2.6), so the tested commit is the shipped commit.
4. Close the parent at the tag with the tag link, and keep the merge-back that brings staging fixes into daily with its check that staging is contained in daily (D6.4).

## 9. Boundary with post-release

<!-- Source: Base (original, modified): item 2 says C tests the tag URL and item 5 lets post-release read the record URL (Variant 2, Section 9), per Change #29; post-merge fix RS-014, RS-015, RS-022 -->
**Proposal to brief 4 (accept or counter).**
1. **release-testing owns "what must pass before the tag".** That includes everything workstreams D and E tried to cover (user and sysop hand tests). The old sysop guide steps that still matter are covered by U1 to U4 and A1 to A8; a sysop-only step the owner wants becomes one more row. The catalogue replaces the hand-test guides: a human row's steps are its `how` column, filed as that row's sub-issue (D3.3), and its proof is the evidence comment. No `docs/testing/<version>/user/` or `/sysop/` guide folder and no per-release guide is written any more.
2. **post-release keeps workstreams A (user docs), B (technical docs) and C (the install and deploy run on the real tag).** C stays because only after the tag does a real tag URL exist, and it is the one check that the shipped tag installs; it tests the tag URL, not a sha. Because release-testing already ran U1 to U4 on the same tree, brief 4 can shrink C to the single new-user scenario from the tag URL; that is brief 4's call.
3. **post-release stops writing D and E.** Files that name them today (live grep for the template names, "Workstream D" and "hand-test"): `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, `refs/workstream-playbook.md`, `templates/post-release-report.md`, the guide templates `user-test-guide.md` and `sysop-test-guide.md`, `src/superclaude/core/HOW-WE-WORK.md` (the post-release row, live line 353, and one routing sentence) and its plugin copy, `tests/recommend/fixtures/routing_refresh_cases.json`, and `tests/unit/test_cli_install.py` (UNVERIFIED why that one matches). Those edits are brief 4's to list and make; I make none of them.
4. **The two guide templates are not moved.** My skill does not use them, so brief 4 may delete them or leave them; `templates/test-body.md` covers the four parts of the old guides (preconditions, actions, expected result, pass or fail; FTC 3) inside its Test plan and Acceptance Criteria, and adds Evidence format and Boundaries.
5. **Order, and the one interface.** release-testing runs before `release`; post-release runs after the tag and reads the tag, merge commit and version from `release` (brief 3 handoff). It needs nothing from release-testing. Post-release does not call `check`: after the tag no open parent exists, so `check` would print `none`. If workstream C wants the record for its report, it reads the record URL from the closed parent.
6. **Where a counter would hurt.** If post-release keeps writing D and E, a release gets two test sets that disagree on pass criteria. For a surface the catalogue lacks, the fix is a new catalogue row, not a guide.

## 10. Registration list

<!-- Source: Base (original, modified): the three tests checked live on 10 Dec; negative record tests, fake `gh` and `git`, no branch name in scripts and the grep line added, per Change #29 -->
All paths from the repo root; list taken from FSM 4 and re-checked on 10 Dec against the live tests named.

1. Create `src/superclaude/commands/release-testing.md` (frontmatter `name: release-testing`, `---` first line, ends with a blocking `## Activation` naming `Skill sc:release-testing-protocol`) and `src/superclaude/skills/sc-release-testing-protocol/` (D1.3). No `src/superclaude/` path inside them: name `~/.claude/skills/sc-release-testing-protocol/...` and the project `.claude/` copy. Set no `model:` in either frontmatter: `tests/skills/test_model_alias_policy.py::test_frontmatter_model_is_an_alias_when_present` (exists) allows only an alias.
2. `src/superclaude/core/HOW-WE-WORK.md`: one job row of 8 cells after the post-release row (live line 353 is the model), then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The row's notes may only name `/sc:` tokens and flags that exist in the command file (`tests/core/test_how_we_work_routing_table.py`). `_EXPECTED_IDS` (exists, line 58) is a subset check: a new row id needs no edit. `_OTHER_COMMANDS` (exists, line 27) must equal the Other table: a job row needs no edit, an Other-table row would.
3. `tests/recommend/test_routing_refresh.py:37`: add `"release-testing"` to `_POST_REFRESH_ADDITIONS` (live: the set holds `closeout`, `coordinator`, ... `worktrees` today). The test fails until this is done.
4. Worker eligibility (never-as-worker, D1.6): add `/sc:release-testing` to `src/superclaude/core/WORKER-CONTRACT.md:24` and to `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py` (tuple at line 978). Whether that test also pins `gh` lines of closeout's scripts (named at lines 2890 and 2892) so that ours must be added: UNVERIFIED.
5. New tests, copying `tests/commands/test_closeout_command.py` and `tests/skills/test_closeout_protocol.py`: command frontmatter, Options rows, STOP rules before Activation, no `src/superclaude/` path, Will and Will Not bullets equal the skill's. Plus the catalogue parse test (D5.6); script tests with a fake `gh` and a thin `git` wrapper first on `PATH`, as the closeout test does, for every `promote.sh check` and `record.sh check` token; the negative cases of D8.6; and a check that no script holds a branch name. `tests/commands/test_routing_plugin_parity.py` needs the guide copy of item 2; a command copy under `plugins/` is not required (FSM 4 item 6).
6. `CHANGELOG.md` entry; `docs/user-guide/commands.md` row and section; a design doc `docs/designs/sc-release-testing.md`; the command-count line of the developer guide.
7. `make sync-dev` then `make verify-sync` (glob based, nothing to register); never stage `.claude/` mirrors.
8. Open the PR with `/sc:pr-submit --monitor 3` only. If it touches a gate or validator file, the body needs a "## Generator-Constraint Considered" section.
9. Not in this skill's PR: `release-procedure.md` and `tests/docs/test_release_procedure.py` (brief 3), the post-release files of section 9 (brief 4), P1 to P4 of D2.8 (brief 1 or one issue), the Coder items of section 7.
10. Before every commit: `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify each hit against the repo CLAUDE.md rule.

## 11. Deliberately left out

<!-- Source: Base (original, modified): union of the base list, the Variant 2 and Variant 3 lists and every row of the plan's "Changes NOT Being Made", de-duplicated, per Change #30 -->
**Shape and scripts**
- **A fourth script `install-run.sh`; two big scripts `candidate.sh` and `score.sh`.** 12 files and 3 scripts fit the brief's ceiling (question 4).
- **Flags `--full`, `--extra`, `--abandon`, `--dry-run`, `--unattended`, a phase flag, seven named states.** `--supersede` covers abandon, a rerun resumes, `check` and `select` already read only, and the skill is never-as-worker (D1.6).
- **A state file, local journal, score history, database, dashboard, runner or plugin system.** GitHub is the state and the history; a second source drifts.
- **A parent flag on `/sc:issue --create`.** It would change a 242-line skill for one caller; `gh issue create --parent` is two lines.
- **A plugin copy of the command; copying `skill_template.md`.** Not required (FSM 4 item 6); that template scaffolds removed commands.

**Promotion, candidate and flow-back**
- **A mechanical merge pause** (freeze label, temporary ruleset, toggle, merge queue). None exists, the toggle removes protection, the bookmark (D2.3) makes it unnecessary (question 3).
- **Fast-forward by direct push, fetch-and-reset, candidate tags, a per-release branch.** They bypass the staging ruleset or the PR check; the owner ruled out candidate tags.
- **A lock against two sessions starting at once.** GitHub has none; `candidate_open` (D2.7) is enough.
- **The version-bump fallback (prep PR into staging after the tests, `post_test_paths`).** Considered and cut: it needs a "prep paths only" rule in `check` and tests a tree that is not the shipped one (question 1).
- **Version bump, changelog, tag, GitHub release and merge-back text inside this skill.** That is release-prep and `release` (D2.6); this skill only checks them (row Q4).
- **Flow-back after every fix or at once for a `hard` fix; automatic conflict resolution; an automatic merge of the Coder pin PR; the skill writing to the Coder repo.** Each costs a daily review or adds a risk or an outward action (D6.4, D7.1; questions 7 and 8).

**Rows, evidence and scoring**
- **The six-criterion weights table, category weights, per-row point weights, partial credit, fitted weights.** No data to fit; row weight comes from `blocks` (D5.1).
- **Waived rows leaving the denominator.** Waiving would lift the score (V2's own case rose from 77.8 to 100.0).
- **A time estimate per tier or row.** The only ones were never run (FTC 5).
- **A second runner or second-agent rerun; a transcript sha256 on local disk.** They double cost or cannot be checked from another machine; the control is scripted rows, the per-row comment hash and the owner reading the record.
- **Rows cut:** RB1 scans, RB6, RB7, RB10 (reflect, parked), RB11, RB5 parts (b) to (d), Tier C live-session steps as separate tests (S4 and S5 cover them), guide steps D04, D10, D11, D13, the paid suite `tests/paid/` (costs money), macOS and arm64 (never tested before, RB3; a new row if the owner names them), G1, G2 and G9 (stay in `release`), V3 T17 and T27 (T27 folds into A8), and the concurrent-install half of A5.
- **A `Tested at:` sha in the sub-issue body** (the body must not change per head; the evidence line carries the sha, D4.2) and **workers posting evidence** (the worker contract lets only the coordinator write to an issue, Shared decision 3).
- **Blocked-by links to order rows; the watcher trigger label on any row.** Links stop claims, the label starts the watcher; only a failed row is blocked by its own bug (D3.5).

**Record and owner decision**
- **A whole-record digest, `catalogue_digest`, `lastEditedAt`.** An unkeyed digest only catches accidents and `lastEditedAt` is UNVERIFIED in `gh --json`; the per-row hash covers the real risk (D8.2).
- **Enforced owner identity for go and waivers** (reactions, signed comments). Agents and the owner share a login: false comfort (D8.5).
- **Closing the parent at go.** It lifts the one-candidate guard and `release` would then refuse with `head_moved` after a second promotion (D8.6).
- **Hand-test guides D and E and sysop guides from this skill; abort and rollback of the release; docs follow-through.** Rows replace the guides (section 9); the rest belongs to `release` and post-release.

## 12. Open questions for the owner

<!-- Source: Base (original, modified): the 12 questions of Change #30; Variant 2 Section 12 (fourth script, rehearsal), Variant 3 Section 12 (when 429 closes, human rows, Coder rows) merged; post-merge fix RS-009 (question 12), RS-025 (question 9) -->
Each: my recommendation first, then what each answer does.

1. **Where do the version bump and changelog land?** Recommend: on daily before promotion (D2.6).
   - Before: the tested commit is the shipped commit; brief 3 runs release-prep first.
   - After the tests: a prep PR into staging; version strings reach users untested and `release` must accept a differing tree.
2. **Approvals on the staging ruleset?** Recommend: PR required, 0 approvals, `Tests` required if the plan allows (UNVERIFIED).
   - 0: an agent can promote and merge fixes alone; the human gate is the release PR.
   - 1: a second person for every promotion and fix PR; a one-agent run stalls (PR 1248 merged with none, FGC 4.2).
3. **Merge pause?** Recommend: none, bookmark only (D2.4).
   - None: nothing to build, daily keeps moving.
   - A notice: one line in the promotion PR body; nothing enforces it.
   - A mechanical pause: an untried ruleset trick (UNVERIFIED) that blocks the admin too.
4. **A fourth script, `install-run.sh`?** Recommend: not yet; add it if the first candidate shows the install hazards (D4.1 U1 to U4 notes) rebuilt by hand.
   - Not yet: 12 files and 3 scripts; the agent runs install scenarios from the row text.
   - Now: repeatable scripted scenarios, at the price of a 13th file and a fourth script.
5. **When does issue 429 close?** Recommend: after the negative-case tests and one scratch-repository rehearsal, through `/sc:closeout` (D8.6).
   - That: the closing note lists what the rehearsal did not cover.
   - When the skill's PR merges: delivered at once, but the gate has never run.
   - After the first real PASS record: safest, and 429 stays open for weeks.
6. **Pass mark 90, a cap of 2 waivers, and may a failed `no` row ever block?** Recommend: 90 and 2, revised after three candidates (judgment, UNVERIFIED), and a failed `no` row costs score and is listed but never blocks (D5.3). A `no` row with no result at all is INCOMPLETE and does block.
   - 95: one missed row in the light tier can fail a candidate.
   - 80: a missing live check could pass on score (the `hard` and `yes` rules still stop it).
   - A cap of 1 leaves the owner little room; above 2, more rows ship waived.
   - Failed `no` rows block too (issue 429 read literally): then `no` is the same as `yes`, and the value `no` should be dropped from the catalogue.
   - Failed `no` rows never block (recommended): the owner reads them as known issues in the printed record before saying go.
7. **Who runs the Coder pin dispatch and merges its PR?** Recommend: the skill prints the commands, a person runs them and merges (D7.1).
   - The skill runs the dispatch: a faster loop, but it holds a token for the Coder repo.
   - An automatic merge: every fix round is automatic, but bots never merge today and Coder has no required checks (403, FGC 5.2).
8. **Who reviews the flow-back PR into daily?** Recommend: a second person; the owner's admin bypass only for zero fixes (empty content diff).
   - Second person: an audit trail, but a one-agent run waits (the skill's login cannot approve its own PR, INV-005).
   - Admin bypass always: fast, but daily's review rule is skipped for real fixes.
9. **Coder rows before the Coder template exists?** Recommend: stand-in evidence and S9 `n/a`, no waiver (D7.2).
   - Stand-in: releases are not held up; the evidence line says `where=stand-in`.
   - Waivers: a cap of 2 cannot cover four blocking Coder rows (S1, S2, S5, S6) once S9 is `n/a`.
   - Block until the template exists: safest, nothing ships until then.
10. **Are the tier signals and the 50-commit trigger right?** Recommend: keep both (UNVERIFIED, from 175 PRs, FTC 5); revisit after three runs.
    - More signals or a lower number: more full-tier runs (about 3.5 hours, never run).
    - Drop the size trigger: only paths and the version step choose, so a large docs-only release stays light.
11. **Human rows that agents could claim?** Recommend: accept the stated limit (marker, title and body say human; nothing stops the shared login).
    - Accept: no new field.
    - Add a Project field or label: a mechanical block, but more to maintain and a change to the claim rules.
12. **Does a scratch-repository rehearsal come before the first real promotion?** Recommend: yes, as issue 826 did (D2.8 P6).
    - Yes: finds `--parent`, record-reading and worker-row problems cheaply.
    - No: the first real promotion is the first run, and 429 stays open until a rehearsal has run (D8.6).

**UNVERIFIED in this document.** That `gh issue create --parent` and `--type Test` work end to end; that `/sc:pr-submit` accepts the staging role as `--base`; that `/sc:issue --claim` can start from the staging head and a claimed worker can run a test row; that a free-plan ruleset accepts a required `Tests` check; that a closing keyword in a fix PR into staging does not close the bug; that `claude -p` can run a slash command for S1; every A row's expected behaviour (each is a first draft); the 50-commit and 3-round numbers; the 90 minimum; the Coder facts marked so in FGC 5.4; time per tier.
