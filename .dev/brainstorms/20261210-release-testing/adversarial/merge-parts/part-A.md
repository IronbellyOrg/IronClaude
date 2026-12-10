# Requirements for the release-testing skill (merged requirements)

Merged from three variants: V1 architect as base, V2 analyzer, V3 backend. Written 10 Dec 2026. Roles are used for branches: daily, staging, release. Items not checked are marked UNVERIFIED.

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (opus:architect) -->
<!-- Merge date: 2026-12-10 -->

Sources: briefs `00-SHARED-CONTEXT.md` to `04` in `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/`; fact files `enrichment/facts-skill-model.md` (FSM), `facts-test-catalogue.md` (FTC), `facts-github-coder.md` (FGC) in `.dev/brainstorms/20261210-release-testing/`. Live lines re-read by a variant are marked (live).

## 0. What the evidence can and cannot support

<!-- Source: Variant 2 (analyzer), Section ref: 0, merged per Change #1 -->
**How much data there is.** Three tags exist: v5.0.0, v6.0.0, v6.1.0. Only 5.0.0 has a defect list (35 found after the tag, 12 from running hand-test steps; FTC section 6). 6.0.0 ran one pre-tag throwaway-HOME check, found no product defect there, and one installer bug (PR 646) surfaced through a flaky test. So every weight, threshold and tier here rests on one release and two partial ones: they are **judgment**, not fitted numbers. The pass mark of 90, the 50-commit trigger for the full tier and the cap of 3 rounds all cite this section. Misuse and abuse checks have no prior run at all (FTC section 6, last row).

**What found defects (an inference):** (1) real commands in a throwaway HOME; (2) real measurement on real repos (RB5 +3,606 tokens against a 2,000 limit; RB8 1.40 and about 3.5 GiB against 1 GiB); (3) the full suite (it hid PR 646's `filecmp` cache bug). **Found nothing:** static guards, URL scans, and install runs that went GREEN (protective only). The `blocks` values in section 4 follow this ranking.

## 1. Shape

<!-- Source: Base (original) -->
**D1.1 Name.** Command `/sc:release-testing`, skill `sc-release-testing-protocol`. Reason: hyphenated commands are common (`post-release`, `release-split`, `pr-submit`) and the pair is `commands/<name>.md` plus `skills/sc-<name>-protocol/` (FSM 2). It shares only the `release-` prefix with its neighbours.

<!-- Source: Base (original, modified): resume table so the lock and a rerun no longer collide (Change #2) -->
**D1.2 One re-entrant command, no state file, no named states.** `/sc:release-testing [--commit <sha>] [--supersede]`, the only flags. The run reads GitHub (the promotion PR, the `promote-*` bookmark, the candidate parent issue, the staging head, each row's evidence comment) and does the next missing step: promote, file tests, run or wait, rerun after a fix, build the record, ask the owner. Reason: an interrupted run resumes by running the same command, and no second source of truth can drift from GitHub. `--commit` defaults to the daily tip and names the commit `X`; `--supersede` replaces an open candidate (D2.7). Running the command is the owner's "promote now"; there is no second confirmation. The candidate's identity is in D3.2.

| # | What the run finds on GitHub | What it does |
|---|---|---|
| 1 | No open promotion PR, no `promote-*` bookmark, no open parent | Starts at step 1 of D2.5 |
| 2 | A bookmark or open promotion PR for the same `<sha7>` as `X`, not merged | Continues at the first unsettled step of D2.5 |
| 3 | The promotion PR for that `<sha7>` is merged, no parent | Files the parent and rows (D3.2, D3.4) |
| 4 | An open parent for that `<sha7>` | Files missing rows, then runs, reruns after a fix, or builds the record (sections 6 to 8) |
| 5 | Rows 2 to 4 for a different `<sha7>` | Refuses with `candidate_open` naming it; `--supersede` is the way out (D2.7) |

So a rerun never refuses itself: the same sha resumes, a different sha refuses.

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

<!-- Source: Variant 3 (backend), Section ref: 2, merged per Change #5; steps and verification from Base D2.5 -->
**D2.5 Steps of `promote.sh`.** Each step prints one `KEY status ...` line; a refusal prints `REFUSE why=<token>` and stops; none is bypassed. Steps 1 to 5 are the `check`: they only read, so a refusal there changes nothing. A refusal at steps 8 to 11 leaves the PR as it is, so the same command resumes (D1.2); a failed `Tests` run means the candidate is not worth promoting, and the way out is another sha with `--supersede`.

| # | Step | Reads first | Writes once | Refusal token |
|---|---|---|---|---|
| 1 | Roles, remote, candidate | Roles; `git fetch origin`; `origin` is the fork; `allow_merge_commit` is true; promotion PR, bookmark, parent (D1.2) | none | `wrong_remote`, `merge_commit_off`, `candidate_open` |
| 2 | Staging | Staging branch exists; staging is an ancestor of `X` (D2.2) | none | `no_staging`, `staging_has_unmerged_fixes` |
| 3 | `X` on daily | `X` exists and is an ancestor of the daily tip | none | `not_on_daily` |
| 4 | Skip rule | `tree(X)` against the staging head tree; `X` already in the release role | none | `no_new_tree` (either case) |
| 5 | Version | On `X`, `pyproject.toml`, `src/superclaude/__init__.py` and the newest `CHANGELOG.md` section agree on one version (G3, G4 read statically); `git ls-remote --tags` does not list it | none | `version_mismatch`, `version_already_tagged` |
| 6 | Bookmark | Staging tip `T` (recorded) | Push `X` to `promote-<sha7>` | none |
| 7 | Open the PR | Any PR already open for this head | `gh pr create --repo IronbellyOrg/IronClaude --base --head --body-file` from `templates/`; read back `headRefOid == X` and the fork's `/pull/` URL | none |
| 8 | Wait for `Tests` | `gh pr checks <n> --watch`; it prints `no checks reported` first (`release-procedure.md:85` live); at most 30 minutes for the `Tests` run to list | none | `no_pr_checks`, `checks_failed` |
| 9 | Merge | `headRefOid == X`; `reviewDecision`, `mergeStateStatus` | The D2.1 line | `review_required` (stop for the owner, never a bypass), `merge_unconfirmed` (state not MERGED on read-back) |
| 10 | Verify | Fetch; MERGED; `M^1 == T`, `M^2 == X`, `M^3` absent, `tree(M) == tree(X)`, `origin/<staging>` is `M` (as `release-procedure.md:119-121` live) | none | `tree_differs` |
| 11 | Delete the bookmark | Bookmark tip | `git push origin --delete` | `branch_moved` (tip is not `X`: left alone) |
| 12 | Report | none | Print `PROMOTED commit=<M> source=<X> pr=<n>` | none |

<!-- Source: Base (original, modified): fallback to a prep PR into staging dropped (Change #9; Variant 3 Decision 3) -->
**D2.6 The version bump and changelog land on daily, before promotion.** They are the existing release-prep PR (`release-procedure.md:40-73` live). Reason: the tested commit then carries the version it ships under, `release` adds no commit to staging, and the record binds to one commit. Fix PRs on staging add their own changelog line under that version. This asks brief 3 to make release-prep a step that runs before promotion, not after the tests. A candidate with disagreeing version places or an already tagged version is refused (D2.5 step 5). There is no fallback of a prep PR into staging after the tests: it needs a "prep paths only" diff rule in `check` that nobody wants. Section 11 lists it as considered and cut; the owner can still choose it at the open question on the version bump (section 12).

<!-- Source: Base (original, modified): three-part lock, flow-back before the old parent closes, zero-fix case (Change #7; Variant 3 section 2, section 6) -->
**D2.7 One candidate at a time; the previous one.** A candidate is open when any of three things exists: an open promotion PR into staging, a `promote-*` bookmark, or an open parent issue (section 3). Every run reads these and the staging head first: the same `<sha7>` resumes (D1.2), a different sha refuses with `candidate_open` naming the open one, and `--supersede` is the only way past. How the previous candidate ends:
- **Released:** nothing to do here. `release`'s merge-back carries staging into daily and `release` closes the parent with the tag link (D8.6).
- **No-go, or replaced with `--supersede`:** first the flow-back, unless staging is already an ancestor of daily (the promotion never merged). `promote.sh flowback` opens a PR from staging into daily as a merge commit pinned with `--match-head-commit`, stops on a conflict, and a person merges it (D6.4). Only after that PR merged does the skill close the old parent and its open sub-issues as not planned, with a link to the new parent, and close the old promotion PR and delete its bookmark if still there. Even a candidate with zero fixes needs this PR: the promotion merge commit `M` is not on daily until some merge brings it there, so `staging_has_unmerged_fixes` would refuse the next promotion; its content diff is empty.
- **Crashed before the parent existed:** run the same command again (D1.2 rows 2 and 3), or `--supersede` for another sha.

Old evidence is never reused for a new commit.

<!-- Source: Base (original, modified): an owner and a due point per prerequisite; daily-ruleset review note (Change #8; INV-004, INV-005) -->
**D2.8 Prerequisites for staging (the skill does none of them; each is due before the first run except P5). Until P1 to P3 land the skill fails loudly with `no_staging` or `no_pr_checks` (D2.5).**

| # | Prerequisite | Evidence it is missing today | Owner |
|---|---|---|---|
| P1 | The staging branch exists on the remote (cut once, from the daily tip or release tip) | `git ls-remote --heads origin 'staging*'` printed nothing (live) | Identity-file slice 1 (brief 1) or one separate issue |
| P2 | A staging ruleset `.github/rulesets/protect-staging.json`: PR required, no deletion, no force push. Recommend 0 required approvals (daily already reviewed the content; a human approves at the release PR) and a required `Tests` status check, UNVERIFIED that the free plan accepts that rule. Doc, JSON and `tests/docs/test_branch_protection_rulesets.py` change together | FGC 3.2 item 3, 4; no ruleset names staging | As P1 |
| P3 | `test.yml` lines 5 and 7 list the staging role so promotion, fix and release PRs run `Tests` (live: both lists hold only the two old long-lived branches today); `boundary-guard.yml` and `contract3...yml` optional | FGC 3.2 item 1, 2 | As P1 |
| P4 | An identity file the skill can read for the role names | brief 1 | Identity-file slice 1 (brief 1) |
| P5 | The Coder test template (section 7), separate issue in the Coder repo. Not due before the first run: the stand-in rows of D7.2 cover it | FGC 5.4 | The Coder-repo issue |
| P6 | A first-use rehearsal on a scratch repository: promote, file, run one sub-issue (by the session, and by a claimed worker if possible), record. It also proves `gh issue create --parent` end to end and whether a worker can run a row (D1.6), both UNVERIFIED (FGC 1.3, 6). Due also before issue 429 closes (D8.6) | as issue 826 did | Whoever builds this skill |

**Review risk on the flow-back PR (a risk, not solved here).** Daily's ruleset (`.github/rulesets/`, read live) requires 1 approving review with one admin-role bypass in pull-request mode, and the skill's login cannot approve its own PR. So each flow-back PR (D2.7) needs a second reviewer or the owner's admin bypass. A note for brief 3 and an open question (section 12).

## 3. Parent issue and sub-issues

<!-- Source: Base (original) -->
**D3.1 `file-tests.sh` calls `gh issue create` itself; it does not use `/sc:issue --create`.** Reasons: `--create` has no parent flag (FSM 3, `grep` found none), it runs a judge per issue that can rule Duplicate or Overlap on a batch of near-identical test issues (SKILL.md:123, 216 of sc-issue-protocol), and it costs agent waves for text a template already gives. What is reused is the body shape (D3.3).

<!-- Source: Base (original, modified): REST read-back, `orphan`, candidate identity (Changes #2, #11; Variants 3 and 2 section 3) -->
**D3.2 Exact commands (all carry `--repo IronbellyOrg/IronClaude`; none was run, so the whole chain is UNVERIFIED until P6).**
```
gh issue create --repo IronbellyOrg/IronClaude --type Task --title "[RELEASE TEST] candidate <sha7> (promotion #<PR>)" --body-file <parent.md>
gh issue create --repo IronbellyOrg/IronClaude --type Test --parent <P> --title "[TEST <id>] <check> (candidate #<P>)" --body-file <row.md>
gh api repos/IronbellyOrg/IronClaude/issues/<P>/sub_issues --paginate --jq '.[]|{number,title,state}'   # read back: every filed row is listed
gh issue view <S> --repo IronbellyOrg/IronClaude --json parent                                          # read back per sub-issue
gh issue edit <S> --repo IronbellyOrg/IronClaude --parent <P>                                           # repair, only when the re-read still shows no parent
```
Issue types Task and Test exist (FGC 1.1); the installed `gh` 2.103.0 lists `--parent`, `--type` and `--add-blocked-by` in its help (FGC 1.1). After each create the script reads back; if the link is missing it re-reads once, prints `orphan <S>`, repairs once with the last command and reads back again; a link still missing leaves the `orphan` line for a person to attach. Limit 100 sub-issues per parent (FGC 1.2); the catalogue has at most 30 rows (derived from the final table in section 4). A row that could not be filed has no result, which gives INCOMPLETE (D5.3).

**Candidate identity.** The parent carries the marker `<!-- sc:release-testing candidate promo=<promotion PR number> -->`, the version and the title above; each row title ends `(candidate #<P>)`. The marker is keyed by the promotion PR number, so a crashed candidate is found again (D1.2, D3.4).

<!-- Source: Base (original, modified): two `who` values, no sha in the body, session posts evidence (Changes #3, #13; Variants 3 and 2 section 3) -->
**D3.3 What a sub-issue body holds (`templates/test-body.md`, slots filled by the script).** First two lines visible: `Runner: agent|human` and `Blocks: hard|yes|no`. Then headings that `/sc:issue --claim` can read: Summary (what is checked and why), Acceptance Criteria (checkboxes: each command with its expected result, plus "evidence comment posted"), Test plan (steps, `Where`, throwaway-HOME rules, hazards from FTC 7.1), Evidence format (the `RESULT` line, D4.2; the session posts it through `record.sh result`, a worker returns a result file, D1.6), Boundaries (test only the commit named in the evidence line; never use the real HOME; push, merge and tag nothing; no write to the upstream repository). Last line the marker `<!-- sc:release-testing row=<id> parent=<P> runner=agent|human -->`. The body carries no sha, because it must not change per head; the evidence line carries it. Reason: a claim needs no special section (FSM 3) but its criteria extraction reads Acceptance Criteria and Test plan.

<!-- Source: Base (original, modified): key (promotion PR number, row id), read order, `parent-link` comment (Change #12; Variants 3 and 2 section 3) -->
**D3.4 Duplicates.** The key is (promotion PR number, row id). To find the parent `P`, `file` reads the `parent-link` comment on the promotion PR (one comment, written right after the parent is created, holding `P`), then searches for the parent marker and filters by exact match with `jq` (search is fuzzy and its lag after a create is UNVERIFIED, so it comes last). With `P` known it reads the parent's sub-issue list (the REST command of D3.2) first, matches each row marker, and creates only the rows with no match; a rerun prints `EXISTS` for the rest and writes nothing. There is no local journal, which would be a second source of truth. `file-tests.sh status` checks for duplicates (two parents for one promotion PR, or two rows with one id), prints `DUPLICATE ...` and closes nothing on its own guess. Two sessions racing the same create are not prevented (GitHub has no lock); the one-candidate rule makes it rare and `status` detects it. After a fix the same row gets a new evidence comment for the new commit (reopened if closed); no new issue is made.

<!-- Source: Base (original, modified): failed row blocked by its bug; the skill closes the bug (Change #14; Variant 3 section 3) -->
**D3.5 Keeping claims unblocked.** No "blocked by" link is written between sub-issues or on the parent (an open blocker stops a claim with `E-BLOCKED`, `refs/claim.md:46`); sub-issue links do not block (FGC 2). Rows are independent by design: each installs into its own throwaway HOME and shares nothing. The one deliberate use: when a row fails and a bug is filed (D6.1), the skill runs `gh issue edit <row> --repo IronbellyOrg/IronClaude --add-blocked-by <bug>`, so a claim of the row is refused until the bug closes. A fix PR into staging does not close the bug itself (closing keywords act on the default branch only, UNVERIFIED), so the skill closes the bug when the fix PR has merged into staging. The row is created open, unassigned, on the origin repo, so `--claim` accepts it. The parent is tracking only; its body says "do not claim", but nothing technical stops a claim, a small residual risk I accept.

<!-- Source: Base (original, modified): human rows marked three ways; no trigger label; pasted evidence posted by the skill (Changes #13, #14; Variants 3 and 2 section 3) -->
**D3.6 Marking a human-only test.** Three marks: `runner=human` in the row marker, `(human)` in the title (`[TEST <id>] <check> (human) (candidate #<P>)`), and the body line "an agent must not claim this" beside `Runner: human`. It is left unassigned, and no row ever gets the `issue-watch:trigger` label, so the watcher and the coordinator never pick one up. The skill's session never runs a human row: a person works the checklist and the skill posts the pasted evidence through `record.sh result` (D1.6). The result block lists open human rows by id so the owner knows whom to ask. Nothing mechanical stops the shared login from claiming a human row (one login serves agents and people, and the same login can re-claim, FGC 2); that is a stated limit, and a missing evidence comment still blocks the verdict (INCOMPLETE, D5.3). The person-set `Approved` field stays a person's step (FSM 3).
