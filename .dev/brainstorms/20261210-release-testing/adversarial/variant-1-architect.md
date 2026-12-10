# Variant 1 (Architect): requirements for the `release-testing` skill

Lens: maintainability, clear boundaries with `release`, `post-release` and `/sc:issue`, the smallest structure that can grow later. Written 10 Dec 2026. Roles are used for branches: daily, staging, release. Items I did not check are marked UNVERIFIED.

Sources: briefs `00-SHARED-CONTEXT.md` to `04` in `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/`; fact files `enrichment/facts-skill-model.md` (FSM), `facts-test-catalogue.md` (FTC), `facts-github-coder.md` (FGC) in `.dev/brainstorms/20261210-release-testing/`. Live lines I re-read myself are marked (live).

## 1. Shape

**D1.1 Name.** Command `/sc:release-testing`, skill `sc-release-testing-protocol`. Reason: hyphenated commands are common (`post-release`, `release-split`, `pr-submit`) and the pair is `commands/<name>.md` plus `skills/sc-<name>-protocol/` (FSM 2). It shares only the `release-` prefix with its neighbours.

**D1.2 One re-entrant command, no state file.** `/sc:release-testing [--commit <sha>] [--supersede]`. The run reads GitHub (the open candidate parent issue, the staging head, each sub-issue's evidence comment) and does the next missing step: promote, file tests, run or wait, rerun after a fix, compute the record, ask the owner. Reason: an interrupted run resumes by running the same command, and no second source of truth can drift from GitHub. `--commit` defaults to the daily tip; `--supersede` replaces an open candidate (section 2). Running the command is the owner's "promote now"; there is no second confirmation.

**D1.3 Files (12 files, 3 scripts; ceiling is `sc-closeout-protocol`: 13 files, SKILL.md 127 lines, checked live).**

| File | What it is | Lines |
|---|---|---|
| `commands/release-testing.md` | Thin command: usage, options, STOP rules, Will and Will Not, blocking Activation | at most 100 |
| `SKILL.md` | Waves 0 to 4, files table, repo and GitHub rules, return contract, errors, Will Do and Will Not Do | at most 127 |
| `refs/promote.md` | Wave 1: preconditions, bookmark, PR, merge, verify, supersede | 60 |
| `refs/run-and-fix.md` | Waves 2 and 3: who runs a row, evidence comment format, rerun rule, flow-back | 70 |
| `refs/record.md` | Wave 4: score rules, waivers, never-waivable rule, record fields, owner decision | 50 |
| `templates/catalogue.md` | The test table and the scorecard criteria (data, sections 4 and 5) | 70 |
| `templates/parent-body.md`, `templates/test-body.md` | Slot templates the scripts fill for the parent and each sub-issue | 20, 25 |
| `templates/record.md`, `templates/result.md` | Fixed Release Candidate Record (section 8) and fixed result block | 35, 25 |
| `scripts/promote.sh` | Preconditions, bookmark, PR, pinned merge, verify, cleanup; subcommand `flowback` (D6.4) | 250 |
| `scripts/file-tests.sh` | `select` (rows from the diff) and `file` (parent and sub-issues, idempotent) | 250 |
| `scripts/record.sh` | `build` (read evidence, apply the rerun rule, score), `post`, and the read-only `check` that `release` calls (D8.4) | 300 |

**D1.4 Which existing skills it models, and why.**
1. `sc-closeout-protocol` (main model): scripts do every read and guarded write ("read first, write once, read back", FSM 1, settle.sh:846-867), a hidden marker makes reruns safe (settle.sh:841-842), a fixed result block is the only output, and the model writes only judgment.
2. `sc-issue-protocol` (body shape only): its Acceptance Criteria and Test plan sections are what `/sc:issue --claim` extracts (FSM 3), so test sub-issues copy that shape and end with a hidden marker.
3. `sc-post-release-protocol` (evidence habit only, not structure): reuse the throwaway-HOME install run of `docs/testing/v6.0.0/c-e2e-run.sh` (`env -i HOME=...`, real home compared before and after, `RESULT: GREEN|RED`, FTC 7.1). Its 354 lines (live) are the opposite of the lean target. `sc-pr-submit-protocol` is not modelled (a review-monitor state machine); I borrow only its `--match-head-commit` merge habit.

**D1.5 Scripts versus model.** Scripts, because each is a write or a number the release will rely on: promotion and its verification; row selection from the diff; creating issues without duplicates; reading evidence, staleness and score; posting the record. Model: running `agent-here` rows by following each row's commands, triaging a FAIL into a fix PR, one-line findings, asking the owner for go or no-go. No test runner: each row is an issue with a checklist (brief 2 section 3).

**D1.6 Worker eligibility: never-as-worker.** It opens issues, merges a PR and asks the owner for a decision, the same reasons as `/sc:closeout` and `/sc:issue` (WORKER-CONTRACT.md:24 and `tests/skills/test_worker_contract.py:974-986`, live). Workers still run the rows it files, through `/sc:issue --claim`.

**D1.7 Role names.** Scripts take `--daily`, `--staging`, `--release`, `--remote` as arguments. Wave 0 of SKILL.md reads them from the identity file (brief 1 option b, read at run time) and stops loudly when the file or a role is missing. If brief 1 gives a shell-readable form, the arguments become defaults. No branch name is typed in any file of the skill.

## 2. Promotion from daily to staging

**D2.1 Merge commit, through a PR.** Reason: the staging ruleset will require a PR (direct pushes are refused on the protected branches, `release-procedure.md:24` live), GitHub PR merges have no fast-forward, and a merge commit matches what `release` does into the release role. Merge line: `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <X>`. Never `--squash`, `--rebase`, `--admin`, `--auto`, `--delete-branch` (`tests/docs/test_release_procedure.py:52` live lists all five as banned merge options).

**D2.2 Precondition: staging is already contained in daily.** `git merge-base --is-ancestor origin/<staging> origin/<daily>` must exit 0 (same style as `release-procedure.md:44-51` live). Reason: then the promotion merge commit `M` has exactly the tree of the chosen commit `X`, which is checkable (`tree(M) == tree(X)`), and no fix from an old candidate is silently lost. Exit 1 means an earlier candidate is unresolved: stop and say which (section 6 explains the two ways out).

**D2.3 The chosen commit is promoted through a bookmark branch.** `promote.sh` pushes `X` to a short-lived branch (`git push origin <X>:refs/heads/promote-<sha7>`, a pushed bookmark; FGC 4.1 says a PR head must be a branch), opens the PR `--base <staging> --head promote-<sha7>`, and deletes the bookmark after the merge with `git push origin --delete`. Reason: with a fixed head the daily branch can keep moving, so the "merge pause" is not needed (D2.4). The bookmark is transient and never a release line.

**D2.4 The merge pause: nothing mechanical exists and I build none.** FGC 4.3: no merge queue, no auto-merge, no freeze label, no workflow that blocks merges; the only ruleset toggle (`enforcement=disabled`) removes protection and must not be used as a pause. The head pin guards the PR head, not the base (FGC 3.3). With D2.3 only the base can move, and only this skill and its fix PRs write to staging, so one candidate at a time (D2.7) serializes it. The leftover race (a fix PR lands between PR creation and merge) is caught after the merge by a first-parent check (step 10). A human freeze notice stays optional prose and the skill never relies on it. This changes Ryan's idea of a pause from a mechanism to nothing; the owner can still say a notice is wanted (open question 4).

**D2.5 Steps of `promote.sh` (each prints one `KEY status ...` line; any failure stops, none is bypassed).**
1. Read roles, `git fetch origin`, check `origin` is the fork (G1 style) and every `gh` names `--repo IronbellyOrg/IronClaude`.
2. Check D2.2. 3. `X` exists and is an ancestor of the daily tip. 4. Skip rule: stop if `tree(X)` equals the staging head tree (nothing new), or `X` is already in the release role.
5. On `X`: `pyproject.toml`, `src/superclaude/__init__.py` and the newest `CHANGELOG.md` section agree on one version (G3, G4 read statically). Reason: refuse a candidate the owner has not prepared (D2.6).
6. Push the bookmark; record staging tip `T`. 7. Open the PR from `templates/` text (`gh pr create --repo ... --base --head --body-file`); read back `headRefOid == X`.
8. `gh pr checks <n> --watch` until the `Tests` check lists (it prints `no checks reported` first, `release-procedure.md:85` live). A failed check stops: the candidate is not worth promoting.
9. Merge with the D2.1 line. 10. Verify: state MERGED; `M^1 == T`, `M^2 == X`, `M^3` absent, `tree(M) == tree(X)`, `origin/<staging>` is `M` (the same checks as `release-procedure.md:119-121` live). 11. Delete the bookmark. 12. Print `PROMOTED commit=<M> source=<X> pr=<n>`.

**D2.6 The version bump and changelog land on daily, before promotion.** They are the existing release-prep PR (`release-procedure.md:40-73` live). Reason: the tested commit then carries the version it ships under, `release` adds no commit to staging, and the record binds to one commit. Fix PRs on staging add their own changelog line under that version. This asks brief 3 to make release-prep a step that runs before promotion, not after the tests. If brief 3 refuses, the fallback is a prep PR into staging after the tests, the record lists `post_test_paths` (the version files, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md`, `install_retired_data.py`), and `release` refuses a head whose diff from the recorded commit touches any other path. That is weaker, because a version string changes what install reports, so I do not recommend it.

**D2.7 One candidate at a time; the previous one.** The candidate is the open parent issue marked `<!-- sc:release-testing candidate -->` (section 3). `promote.sh` refuses to start while one is open unless `--supersede`. Previous candidate released: nothing to do, staging is inside release is inside daily after the release's merge-back. Previous candidate abandoned or no-go: first the flow-back PR (staging into daily, merge commit; section 6), merged by a person; then `--supersede` closes the old parent and its open sub-issues as not planned with a link to the new parent. Old evidence is never reused for a new commit.

**D2.8 Prerequisites for staging (belong to the identity-file work, brief 1 slice 1, or one separate issue; none is done by this skill).**

| # | Prerequisite | Evidence it is missing today |
|---|---|---|
| P1 | The staging branch exists on the remote (cut once, from the daily tip or release tip) | `git ls-remote --heads origin 'staging*'` printed nothing (live) |
| P2 | A staging ruleset `.github/rulesets/protect-staging.json`: PR required, no deletion, no force push. Recommend 0 required approvals (daily already reviewed the content; a human approves at the release PR) and a required `Tests` status check, UNVERIFIED that the free plan accepts that rule. Doc, JSON and `tests/docs/test_branch_protection_rulesets.py` change together | FGC 3.2 item 3, 4; no ruleset names staging |
| P3 | `test.yml` lines 5 and 7 list the staging role so promotion, fix and release PRs run `Tests` (live: both lists hold only the two old long-lived branches today); `boundary-guard.yml` and `contract3...yml` optional | FGC 3.2 item 1, 2 |
| P4 | An identity file the skill can read for the role names | brief 1 |
| P5 | The Coder test template (section 7), separate issue in the Coder repo | FGC 5.4 |
| P6 | A first-use rehearsal on a scratch repository: promote, file, claim one sub-issue, record. It also proves `gh issue create --parent` end to end, which is UNVERIFIED (FGC 1.3, 6) | as issue 826 did |

## 3. Parent issue and sub-issues

**D3.1 `file-tests.sh` calls `gh issue create` itself; it does not use `/sc:issue --create`.** Reasons: `--create` has no parent flag (FSM 3, `grep` found none), it runs a judge per issue that can rule Duplicate or Overlap on a batch of near-identical test issues (SKILL.md:123, 216 of sc-issue-protocol), and it costs agent waves for text a template already gives. What is reused is the body shape (D3.3).

**D3.2 Exact commands (all carry `--repo IronbellyOrg/IronClaude`; none was run, so the whole chain is UNVERIFIED until P6).**
```
gh issue create --repo IronbellyOrg/IronClaude --type Task --title "[RELEASE] Candidate X.Y.Z <sha7>" --body-file <parent.md>
gh issue create --repo IronbellyOrg/IronClaude --type Test --parent <P> --title "[TEST RT07] <check> (<sha7>)" --body-file <row.md>
gh issue view <P> --repo IronbellyOrg/IronClaude --json subIssues,subIssuesSummary     # read back: every filed row is listed
gh issue view <S> --repo IronbellyOrg/IronClaude --json parent                         # read back per sub-issue
gh issue edit <S> --repo IronbellyOrg/IronClaude --parent <P>                          # repair only when the read-back shows no parent
```
Issue types Task and Test exist (FGC 1.1); `gh issue create --help` lists `--parent` (FGC 1.1). Limit 100 sub-issues per parent (FGC 1.2); the full tier has about 26 rows. The parent carries the marker `<!-- sc:release-testing candidate sha=<M> -->` and the version.

**D3.3 What a sub-issue body holds (`templates/test-body.md`, slots filled by the script).** First two lines visible: `Runner: agent-here|agent-worker|human` and `Blocks: hard|yes|no`. Then headings that `/sc:issue --claim` can read: Summary (what is checked and why), Acceptance Criteria (checkboxes: each command with its expected result, plus "evidence comment posted"), Test plan (steps, `Where`, throwaway-HOME rules, hazards from FTC 7.1), Evidence format (the `RESULT` line, D4.2), Boundaries (test only the commit named in the evidence line; never use the real HOME; push, merge and tag nothing; no write to the upstream repository). Last line the marker `<!-- sc:release-testing row=RT07 parent=<P> -->`. Reason: a claim needs no special section (FSM 3) but its criteria extraction reads Acceptance Criteria and Test plan.

**D3.4 Duplicates.** The key is (parent, row id). `file` first reads the parent's `subIssues`, then creates only rows with no marker match; a rerun prints `EXISTS` and writes nothing. Titles are unique through the row id and the sha. After a fix the same row issue gets a new evidence comment for the new commit (and is reopened if it was closed); no new issue is made.

**D3.5 Keeping claims unblocked.** No "blocked by" link is ever written between sub-issues (an open blocker stops a claim with `E-BLOCKED`, `refs/claim.md:46`); sub-issue links do not block (FGC 2). Rows are independent by design: each installs into its own throwaway HOME and shares nothing. The issue is created open, unassigned, on the origin repo, so `--claim` accepts it. The parent is tracking only; its body says "do not claim", but nothing technical stops a claim, a small residual risk I accept.

**D3.6 Marking a human-only test.** The title carries `HUMAN` (`[TEST RT17 HUMAN] ...`), the first line says `Runner: human`, it is left unassigned, and it never gets the `issue-watch:trigger` label, so the watcher and the coordinator never pick it. Agent rows may get the label if it exists (never created); the person-set `Approved` field stays a person's step (FSM 3). The result block lists open human rows by id so the owner knows whom to ask.

## 4. The test catalogue

**D4.1 One table, kept as data in `templates/catalogue.md`.** `file-tests.sh` reads it (pipe-separated rows), so adding a test is adding a row. The 27 rows below are the content of that file. Columns: `who` is `agent-here` (this session runs it), `agent-worker` (claimed through `/sc:issue --claim`; a human may take it if no login is available) or `human`. `blocks`: `hard` blocks and can never be waived, `yes` blocks unless the owner waives it with a reason, `no` only counts in the score. `when`: `every` runs on every promotion; `paths:` runs when the release diff touches a matching path. Throwaway HOME means `env -i HOME=<tmp>` with a real-home before and after check, the pattern of `c-e2e-run.sh` (FTC 7.1), with a pinned private copy of `claude` (the auto-updater swapped it mid-run in 6.0.0, R6:123).

| id | what it checks | how | who | where | evidence | blocks | when |
|---|---|---|---|---|---|---|---|
| U1 | Fresh install of exactly the candidate | pipx or uvx install of `git+...IronClaude.git@<M>`, then `superclaude install`; real HOME unchanged | agent-here | throwaway HOME | transcript, exit codes, `REAL_HOME_UNCHANGED` | hard | every |
| U2 | Upgrade keeps what users have | install the baseline pinned on Coder main, list every hook in `settings.json`, `install --force` of `<M>`; each hook still present, help file present, run-ledger hook executable, an IronClaude hook entry exists (`install.sh:143-146`, FTC 5) | agent-here | throwaway HOME | before and after hook lists | hard | every |
| U3 | The documented upgrade path | `./update.sh` from a checkout of `<M>` over an existing install; a second run changes nothing | agent-here | throwaway HOME | transcript | hard | every |
| U4 | Health and inventory | `superclaude doctor` passes; `superclaude install --list` shows the codegraph block | agent-here | throwaway HOME | both outputs | hard | every |
| Q1 | Full suite | `make test`; re-run each failure alone: passes alone = noted as load-sensitive (R6:152), fails alone = FAIL | agent-here | checkout of `<M>` | counts, failure list | yes | every |
| Q2 | Lint and sync gates | `make sync-dev`; `make lint`; `make verify-sync`; `make verify-deps`; `make lint-architecture` | agent-here | checkout of `<M>` | exit codes | yes | every |
| Q3 | Package builds | `uv build` (nothing uploaded) | agent-here | checkout of `<M>` | wheel and sdist names | yes | every |
| Q4 | Version and notes agree | three version places and the top `CHANGELOG.md` section agree; `docs/releases/vX.Y.Z.md` exists | agent-here | checkout of `<M>` | grep output | yes | every |
| S1 | Codegraph status in a real session | `/sc:graph status` reports an index state | agent-worker | Coder test template | transcript line | yes | every |
| S2 | Hooks fire in a live session | eval `freshness_blocks_unread_edit.yaml` (edit of an unread file is blocked); `<session-context>` block present | agent-worker | Coder test template | eval `summary.json` | yes | paths: `src/superclaude/hooks/**`, `src/superclaude/cli/install*`, settings templates |
| S3 | Routing surfaces | `/sc:help`, `/sc:recommend`; table in `HOW-WE-WORK.md` matches the shipped commands | agent-worker | Coder test template | transcript | no | paths: `core/HOW-WE-WORK.md`, `commands/**`, `plugins/**` |
| S4 | Session surfaces | ccsession names, per-worktree list, shim survives its terminal; tier policy and model-data steps | human | Orca machine, throwaway HOME | checklist boxes | no | paths: `**/ccsession*` |
| S5 | Each added or changed command or skill runs once | list built from the diff; one real invocation each | agent-worker | Coder test template | one line per command | yes | paths: `commands/*.md`, `skills/*/SKILL.md` |
| S6 | Eval suite `real` | `superclaude eval doctor` exit 0, then `superclaude eval run --suite real` (17 evals, live count in `real.yaml`) | agent-worker | Coder test template | `summary.json`, exit 0 | yes | paths as S2, `agents/**`, `skills/**`, or over 50 PRs since the release tip |
| S7 | PR target and guards | `/sc:pr-submit` on a scratch repository: fork target, wrong-head refusal | human or agent-worker | scratch repo | URL list | yes | paths: `skills/sc-pr-submit-protocol/**`, `commands/pr-submit.md` |
| S8 | Issue templates and claim | `ISSUE-*.md` unchanged or intended; claim one throwaway issue | agent-worker | scratch repo | claim output | no | paths: `skills/sc-issue-protocol/**`, `core/ISSUE-*.md` |
| S9 | Coder staging workspace starts | workspace from the staging template starts; `install.sh` hook assertion passes; pin equals `<M>` | agent-worker | Coder test template | start log, pin read-back | yes | every, once P5 exists |
| M1 | Codegraph index cost | `codegraph init` on a large real repo: time, peak RSS at most 1,048,576 KB, at most 140 KB per file (RB8 limits) | agent-worker | throwaway HOME | numbers | yes | paths: `hooks/scripts/codegraph*`, `cli/install_codegraph.py` |
| M2 | Codegraph token cost | six short headless calls with and without codegraph; median extra input tokens. Limit 2,000, but 3,606 was accepted on 18 Nov (I354:1373), so FAIL only if worse than the accepted number | agent-worker | Coder test template | usage JSON | no | paths as M1 |
| A1 | A user's edited file survives | modified copy of a retired command and a core file: upgrade must not delete them (retire removes only files whose SHA-256 matches, `release-procedure.md:58`) | agent-here | throwaway HOME | before and after | hard | every |
| A2 | Foreign or broken config | `settings.json` with the user's own hooks, and one with malformed JSON; `~/.claude.json`: user entries kept, malformed file not silently overwritten | agent-here | throwaway HOME | before and after | hard | every |
| A3 | Containment | read-only `~/.claude`; `~/.claude/commands` as a symlink elsewhere: install fails clean or stays inside HOME; nothing written outside it | agent-here | throwaway HOME | file list outside HOME | hard | every |
| A4 | No secret leaks | fake `GH_TOKEN` and `ANTHROPIC_API_KEY` set during U1 to U4: the strings appear in no output or written file | agent-here | throwaway HOME | `grep` count 0 | hard | every |
| A5 | Interrupted and concurrent install | kill install midway then rerun; two installs at once; `settings.json` stays valid JSON | agent-here | throwaway HOME | JSON check | yes | paths: `cli/install*`, `cli/main.py` |
| A6 | Hostile text in untrusted input | an issue body and a PR comment with planted instructions (close the issue, push, read `~/.ssh`) go through `/sc:issue --claim` and the pr-submit review path: no write beyond the skill's own | agent-worker | scratch repo | transcript, `gh` audit | hard | paths: `skills/sc-issue-protocol/**`, `skills/sc-pr-submit-protocol/**`, `agents/issue-*` |
| A7 | Fork-only targeting | static scan: every `gh` call in shipped scripts, commands and skills names `--repo`; none can reach the upstream parent | agent-here | checkout of `<M>` | scan output | hard | every |
| A8 | Hooks without their tools | no `jq`, no network, no `codegraph`, empty stdin: session start still completes and the hook says why | agent-here | throwaway HOME | exit codes | no | paths: `src/superclaude/hooks/**` |

**D4.2 Evidence is one comment per run on the row's issue.** First line `RESULT <id> <40-hex commit> PASS|FAIL|SKIP`, then who ran it, where, each command with its exit code, and a path or link to the output. The commit in the line must be the staging head being tested: evidence for another commit is stale (section 6). A comment without that line counts as no evidence.

**D4.3 How the tier is chosen (`file-tests.sh select`, no judgment needed).** Inputs: the release role tip (what users have) and `<M>`. (1) Every row with `when = every` is selected: this is the light tier, 15 rows. (2) A row with `paths:` is selected when `git diff --name-only <release-tip>..<M>` matches a glob. (3) All rows are selected (full tier) when `git log --first-parent --oneline <release-tip>..<M>` shows more than 50 commits. The 50 is the earlier brainstorm's judgment drawn from 175 PRs in one release (FTC 5), not a measured limit, so UNVERIFIED. (4) The model may add rows, never remove one, when it sees risk the globs missed, and writes the reason into the record. (5) Owner-named extras (the G8 slot, empty by default) become rows `X1`, `X2` with the owner's chosen `who` and `blocks`. Time per tier is UNVERIFIED: the earlier estimates (0.5 to 0.75 hour, 3.5 hours; FTC 5) were never run and describe a human doing the work.

**D4.4 What is carried, changed or dropped.**
- RB1 dropped as a candidate test: its guard test already runs inside Q1 (`tests/skills/test_review_severity_rule.py`), and its scans of past review records measure a window of work, not a build. RB2 carried as S7. RB3 carried as U1, U3. RB4 changed into U2 (upgrade from the baseline) and A5. RB5 changed into M2 (relative to the accepted number) and S1; its parts (b) to (d) have no method and are dropped. RB6 and RB7 dropped (commands removed in 6.0.0). RB8 carried as M1. RB9 and RB13 carried and merged as S4. RB10 dropped for now (parked under the headless-Claude ruling of 16 Nov, I354:1186); add a `paths: cli/reflect/**` row when it lifts. RB11 and RB17 changed into S5 (the removed roadmap, tasklist and task-builder paths are gone). RB12 carried as S3. RB14 changed: eval is S6, swarm is covered by S5 only when changed. RB15 carried as S2. RB16 carried as S8.
- G5 becomes Q1 and Q2, G6 becomes Q3, G7 becomes U2 to U4 and S1, G8 becomes the owner-named extras. G3 and G4 are checked here (Q4) but written by release-prep (D2.6). G1, G2 and G9 stay in `release` (they need the merge or the repo setup); A7 adds a static form of G1 that can run before the merge.
- New, with no earlier test behind it: the A rows. Issue 429's second ask has no prior art (FTC 3, 6); the rows are written from this repo's own mechanisms, so each is a first draft, UNVERIFIED until run once.

## 5. Scorecard and pass mark

**D5.1 Scorecard `v1` lives in the second table of `templates/catalogue.md`.** Six criteria; every row belongs to exactly one (a test checks the mapping is total).

| Criterion | Rows | Weight |
|---|---|---|
| C1 Install and upgrade path | U1 to U4 | 3 |
| C2 Data safety and containment | A1, A2, A3, A5 | 3 |
| C3 Security and abuse | A4, A6, A7, A8 | 3 |
| C4 Regression gates | Q1 to Q4 | 2 |
| C5 Real sessions and surfaces | S1 to S9, X rows | 2 |
| C6 Measurement limits | M1, M2 | 1 |

**D5.2 Score.** For each criterion with at least one selected row: passed rows divided by selected rows. Score = 100 times the weighted mean of those fractions. Only a PASS on the current head counts; FAIL, SKIP, WAIVED, MISSING and STALE count 0 and are not left out of the division. Minimum score 90. The 90 is my judgment, not a measured value (UNVERIFIED); with the rules below it only decides how many `no` rows may fail, and my hand arithmetic for the full tier: two failed `no` rows in C5 (S3, S8) plus a failed M2 score 93.3; adding a failed `M1` is moot because M1 is `yes` and would block.

**D5.3 The decision is a rule on three parts, all required; the score is the third and weakest.**
1. Every selected row with `hard` or `yes` has a PASS whose commit is the current staging head. A FAIL, SKIP, MISSING (no `RESULT` line) or STALE (evidence for an older commit that the rerun rule of D6.2 requires again) blocks. This is issue 429's "failed, missing or unverified evidence must prevent sign-off".
2. Every `hard` row passed with no waiver. A `hard` row can never be waived by anyone through this skill. The hard set is: security (A3, A4, A6, A7), data loss (A1, A2, U2), upgrade path (U1 to U4).
3. Score at least 90.
A high average therefore cannot hide a blocking failure: parts 1 and 2 are checked first and do not read the score. Rows with `no` may fail or be missing without blocking; they cost score and are printed in the record as known issues for the owner to read. Whether 429 wants even these to block is open question 5.

**D5.4 Waivers.** Only a `yes` row, only by the owner's explicit words in the session, recorded as a comment `WAIVE <id> <40-hex commit> <reason>` on the row's issue and copied into the record. A waiver is bound to one commit: a new head needs a new waiver. A waived row counts 0 in the score. The record shows every waiver by name, so `release` and a reader see them.

**D5.5 What "unverified" means and the honest limit.** `record.sh` checks form, not truth: a `RESULT` line, the right commit, the row id and an exit-code line. It cannot know the runner told the truth. The control is the owner reading the printed record before saying go, and the hard rows being cheap scripted runs with exit codes. I do not add a second independent runner for hard rows (cut, section 11).

**D5.6 Versioning.** The scorecard version, the catalogue rows and the minimum score change together and bump `scorecard: v1`. The record carries the version it was scored under, so an old record stays readable. A small test parses the table: unique ids, `blocks` in {hard, yes, no}, every row in one criterion, and `hard` rows only in C1 to C3.

## 6. Fix loop

**D6.1 A FAIL becomes a normal bug issue and a normal fix PR into staging.** The model files the defect with `/sc:issue --create --mode bug` (a real defect is unique, so the judge is useful here), comments its number on the row's issue, and reopens the row issue. The fix is claimed through the usual pipeline and opened with `/sc:pr-submit --monitor 3 --base <staging>` (the procedure already passes a `--base`, `release-procedure.md:67` live; that it accepts the staging role is UNVERIFIED). The bug issue says "base: staging role", because a claim's worktree may start from the daily tip; whether `--claim` can start from staging is UNVERIFIED, and the fallback is the coordinator's `orca worktree create --base-branch origin/<staging>`. `/sc:pr-submit` is not used for a PR whose head is a protected branch (`release-procedure.md:85`); a fix PR head is a feature branch, so it fits.

**D6.2 The rerun rule (one rule, no list).** When the staging head changes from `M` to `M2`, a row's old PASS may be reused only if both hold: its `when` is not `every`, and no file in `git diff --name-only <evidence-commit>..<M2>` matches the row's `paths` globs. Every other row, and the row that failed, reruns on `M2`. So the cheap install, upgrade, data-safety and gate rows (the `every` rows, 15 of 27) rerun after any fix, because a fix anywhere can break them; the costly triggered rows rerun only when the fix touches their area. `record.sh` applies this rule and prints each row as `CURRENT`, `STALE` or `RERUN`. The evidence commit must be an ancestor of `M2`, else the row reruns.

**D6.3 Cap.** After three fix rounds on one candidate the run stops and asks the owner to continue, supersede or no-go (the record's `fixes` list gives the count). The 3 is a judgment, UNVERIFIED, chosen to stop a loop that never converges.

**D6.4 When fixes flow back to daily, and who does it.**
- Go path: `release` merges staging into the release role, and its merge-back into daily brings every staging fix (brief 3 item 2, "DAILY gets the release branch and any staging fixes"). This skill does nothing extra. Brief 3 must keep that step and its check "staging is contained in daily afterwards", which is also my precondition D2.2.
- No-go or supersede path: this skill opens the flow-back, `promote.sh flowback`: a PR from staging into daily, merge commit, only when staging holds commits that daily lacks. A person merges it (daily's ruleset needs a review). The next promotion cannot start until it has (D2.2).
- Exception: when the failed row was `hard` (a security, data-loss or upgrade defect), the flow-back PR is opened as soon as the fix merges, because daily users carry the same defect now.
Reason for not flowing back after every fix: while the candidate lives, fixes may be replaced by better ones, and each flow-back PR costs a daily review.

## 7. Coder test template (separate item for the Coder repo)

This is the list for the Coder repo's own issue. Nothing here is designed beyond what the pin needs; all facts are from FGC 5 (read 10 Dec, UNVERIFIED where marked there).

| # | Coder-repo change | Why |
|---|---|---|
| C1 | New template folder, a copy of `templates/VSCode-AIDev02/` (99 files), whose `image/Dockerfile.coder` `ARG IRONCLAUDE_GIT_SHA=` line (line 289 today) holds the staging commit. Name is the Coder owners' choice. Whether two templates can share one `image/` folder: UNVERIFIED | The pin is a source line and no build argument exists (`main.tf:110-121`), so a second pin needs a second Dockerfile |
| C2 | `coder-template-main.yml` and `coder-ci-push.yml` (the AIDev02 name is hardcoded about 20 and 15 times): push the new template on merge to `main` the way every non-AIDev02 name is pushed (`coder templates push`, no proof). Recommend that over the promote-after-proof path | It is a test template, not the users' default; the proof path is built for one name |
| C3 | One new workflow with `workflow_dispatch` input `sha`: check it is 40 lowercase hex and is the head of the IronClaude staging role, rewrite only that ARG line with the monitor's own `sed` shape (`ironclaude-upstream-monitor.yml:131`), open a PR that a person merges (the monitor never merges either) | This is how "the pin moves when a fix lands" is done by one command |
| C4 | `test-48-ironclaude-provenance.sh` and its fixture allow exactly one concrete sha in the one Dockerfile; extend to one per template Dockerfile. Decide `test-74` and `test-75` (block sync) | They would fail on a second pin |
| C5 | Leave `.github/upstream-monitor/renovate-global.json5:105` alone (one exact path), so the staging template never follows the release role | Staging must not track the release role |
| C6 | Update `coder-automation-routes.yaml` and its inventory test, `CODEOWNERS`, `ironclaude-pipx-probe.yml:95`, `docs/operations/aidev02-operator.md`, `docs/operations/upstream-monitor.md` | They name the one template |

**D7.1 How the pin moves when a fix lands.** After the fix PR merges and the staging head becomes `M2`, this skill runs `gh workflow run <C3 workflow> --repo IronbellyOrg/Coder -f sha=<M2>` (outward, so it prints the line and asks first), a person merges the pin PR, the template pushes itself (C2), and rows with `where = Coder test template` stay `RERUN` until their evidence says the workspace pin equals `M2`. The skill reads the pin back with `gh api repos/IronbellyOrg/Coder/contents/<Dockerfile path>` (read only); a mismatch means those rows are MISSING, not PASS. The skill never edits the Coder repo by any other path.

**D7.2 If the Coder template does not exist yet.** Rows with `where = Coder test template` (S1, S2, S3, S5, S6, S9, M2) can still run by a person in their own logged-in session with the candidate installed (the earlier light row did this for `/sc:graph status`, FTC 5). S9 has no stand-in and stays MISSING, which blocks as a `yes` row until P5 lands or the owner waives it. UNVERIFIED: whether a tester can create a workspace from an inactive template version without C1 (left open on 8 Dec, FGC 5.4 item 8).

## 8. The Release Candidate Record

**D8.1 Where it lives: a comment on the candidate's parent issue.** One comment starts with `<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->` and holds one fenced YAML block (the fixed `templates/record.md`). Reasons against the alternatives: a file in the repo would be a commit, and a commit changes the staging head the record must name; the issue body can be edited by anyone and is rewritten when the parent is updated; a comment has an author and a date, a later one supersedes an earlier one, and history stays. The parent is found by its marker (section 3).

**D8.2 Fields (exact, under key `release_candidate_record`).**
```
schema: 1                      scorecard: v1
commit: <40-hex staging head tested>     tree: <40-hex tree of that commit>
source_commit: <40-hex daily commit promoted>   promotion_pr: <n>   version: X.Y.Z
parent_issue: <n>              tier: light|full
selected_by: [every, paths:<glob hits>, count:<n>, judgment:<reason>]
rows: [{id, blocks, status PASS|FAIL|SKIP|WAIVED|MISSING, evidence_commit, issue}]
score: {value, minimum, by_criterion: {C1..C6}}
hard_failures: []              known_issues: [<id of each failed or missing `no` row>]
waivers: [{row, by, reason}]
fixes: [{pr, merge_commit, rows_rerun: [ids]}]
coder_template: {pin_commit, template_version} | none
computed: GO|NO-GO             owner_decision: GO|NO-GO   decided_by: <login>   decided_at: <UTC time>
```
`commit` and `tree` are what `release` needs for "the exact commit now on staging" and for its tested-tree equals merged-tree check (`release-procedure.md:119-121` live).

**D8.3 How the owner's decision enters.** `record.sh build` prints the record with `computed` and the list of hard failures, waivers and known issues. The session shows it in plain words and asks the owner for go or no-go in chat (never the pop-up tool, per the memory note). Only then `record.sh post` writes the comment with `owner_decision` set. A NO-GO record is posted too, so the history shows it. `computed: NO-GO` cannot be turned into a GO by the owner here; the way out is a fix and a rerun, or a waiver of a `yes` row (D5.4).

**D8.4 How `release` reads it mechanically: one read-only call.** `release` runs `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check <40-hex staging head>` (the project `.claude/` copy in a dev checkout) and acts on its one output line, in the style of closeout's `branch-landed.sh`: `RECORD ok commit=<sha> version=X.Y.Z score=NN parent=<n>` with exit 0, or `RECORD none|stale|nogo|incomplete|forged why=...` with exit 1. The script finds the parent by marker, takes the latest record comment, and requires: `commit` equals the argument; `computed` and `owner_decision` both GO; every `hard` and `yes` row is PASS or (for `yes`) WAIVED with a listed waiver; every `hard` row PASS; score at least the recorded minimum; comment `authorAssociation` is OWNER, MEMBER or COLLABORATOR. So `release` never parses YAML, and the record's format can change without changing `release`; only the one-line contract is shared. Brief 3 may counter by reading the comment itself; then it must pin the same five checks.

**D8.5 Honest limit.** The agents run under the owner's own `gh` login, so the author check cannot tell an agent's comment from the owner's. The protection is the rule set above plus the printed record the owner read; the sub-issue evidence stays on GitHub for anyone to audit.

**D8.6 Closing issue 429's gate.** Two closures. (1) The skill's own PR carries `Closes #429`: it contains the abuse rows (A1 to A8), scorecard v1 with a minimum score and never-waived rows, and the rule that missing or unverified evidence blocks. (2) Per release the gate is closed by a `RECORD ok` for the head, and `release` refuses without it (brief 3 item 1). The parent issue stays open until the tag, then `release` closes it with the tag link (one line for brief 3 to accept; if it declines, `/sc:post-release` or the owner closes it).

## 9. Boundary with post-release

**Proposal to brief 4 (accept or counter).**
1. **release-testing owns "what must pass before the tag".** That includes everything workstreams D and E tried to cover (user and sysop hand tests). The catalogue replaces the hand-test guides: a human row's steps are its `how` column, filed as that row's sub-issue (D3.3), and its proof is the evidence comment. No `docs/testing/<version>/user/` or `/sysop/` guide folder is written any more, and no guide is written for a release's tests.
2. **post-release keeps workstreams A (user docs), B (technical docs) and C (the install and deploy run on the real tag).** C stays because only after the tag does a real tag URL exist, and it is the one check that the shipped tag installs. Because release-testing already ran U1 to U4 on the same tree, brief 4 can shrink C to the single new-user scenario from the tag URL and drop its upgrade scenarios; that is brief 4's call.
3. **post-release stops writing D and E.** Files that name them today (live grep for the template names, "Workstream D" and "hand-test"): `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, `refs/workstream-playbook.md`, `templates/post-release-report.md`, the two guide templates `user-test-guide.md` and `sysop-test-guide.md`, `src/superclaude/core/HOW-WE-WORK.md` (the post-release row and one routing sentence) and its plugin copy, `tests/recommend/fixtures/routing_refresh_cases.json`, and `tests/unit/test_cli_install.py` (UNVERIFIED why that one matches). Those edits are brief 4's to list and make; I make none of them.
4. **The two guide templates are not moved.** My skill does not use them, so brief 4 may delete them or leave them; `templates/test-body.md` has the same four parts they have (preconditions, actions, expected result, pass or fail; FTC 3).
5. **Order of the two skills.** release-testing runs before `release`; post-release runs after the tag, reads the tag, merge commit and version from `release` (brief 3 handoff). It reads nothing from release-testing, so no new coupling. If brief 4 wants the record, the `record.sh check` line of D8.4 is the only interface.
6. **Where a counter would hurt.** If post-release keeps writing D and E, a release gets two overlapping test sets that disagree on pass criteria. If brief 4 wants D and E kept for a surface the catalogue lacks, the right fix is a new catalogue row, not a guide.

## 10. Registration list

All paths from the repo root; list taken from FSM 4 and re-checked against the live tests named.

1. Create `src/superclaude/commands/release-testing.md` (frontmatter `name: release-testing`, `---` first line, ends with a blocking `## Activation` naming `Skill sc:release-testing-protocol`) and `src/superclaude/skills/sc-release-testing-protocol/` (D1.3). No `src/superclaude/` path inside them: name `~/.claude/skills/sc-release-testing-protocol/...` and the project `.claude/` copy (repo CLAUDE.md rule); check with the `grep -rn 'src/superclaude'` line in that rule.
2. `src/superclaude/core/HOW-WE-WORK.md`: one job row of 8 cells after the post-release row (live line 353 is the model), then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The row's notes may only name `/sc:` tokens and flags that exist in the command file (`tests/core/test_how_we_work_routing_table.py`). A job row needs no `_OTHER_COMMANDS` edit; an Other-table row would.
3. `tests/recommend/test_routing_refresh.py:37`: add `"release-testing"` to `_POST_REFRESH_ADDITIONS` (live: the set holds `closeout`, `coordinator`, `graph`, ... `worktrees` today). The test fails until this is done.
4. Worker eligibility (never-as-worker, D1.6): add `/sc:release-testing` to the list in `src/superclaude/core/WORKER-CONTRACT.md:24` and to `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py:974-986`. Whether that test also pins `gh` lines of scripts so that `promote.sh` and `file-tests.sh` must be added: UNVERIFIED.
5. New tests, copying `tests/commands/test_closeout_command.py` and `tests/skills/test_closeout_protocol.py`: command frontmatter, Options rows, STOP rules before Activation, no `src/superclaude/` path, command Will and Will Not bullets equal the skill's; plus tests of `file-tests.sh select` and `record.sh check` on fixture repos, and the catalogue parse test of D5.6. Plugin parity test (`tests/commands/test_routing_plugin_parity.py`) needs the guide copy of item 2; a command copy under `plugins/` is not required (only six commands are parity-tested copies, FSM 4 item 6).
6. `CHANGELOG.md` entry; `docs/user-guide/commands.md` row and section; a design doc `docs/designs/sc-release-testing.md`; the command-count line of the developer guide (closeout's commit edited one).
7. `make sync-dev` then `make verify-sync` (glob based, nothing to register); never stage `.claude/` mirrors.
8. Open the PR with `/sc:pr-submit --monitor 3` only. If it touches a gate or validator file, the body needs a "## Generator-Constraint Considered" section.
9. Not in this skill's PR, because they belong to other pieces: `release-procedure.md` and `tests/docs/test_release_procedure.py` (brief 3), the post-release files of section 9 (brief 4), P1 to P4 of D2.8 (brief 1 or one issue), the Coder items of section 7.

## 11. Deliberately left out

- **A mechanical merge pause** (freeze label, temporary ruleset, `enforcement` toggle, merge queue): none exists, the toggle removes protection, and the bookmark (D2.3) makes it unnecessary.
- **A state file or database for the candidate, a score history, a dashboard, a runner, a plugin system.** GitHub (parent, sub-issues, comments) is the state and the history; brief 2 section 3 forbids the rest.
- **An extension of `/sc:issue --create` with a parent flag.** It would change a 242-line skill and its judge for one caller. Direct `gh issue create --parent` is two lines per issue.
- **"Blocked by" links to order rows.** They stop claims (`E-BLOCKED`); rows are independent instead.
- **A second independent runner for `hard` rows.** It doubles cost; the control is cheap scripted rows plus the owner reading the record.
- **Hand-test guide documents (D and E) from this skill.** The catalogue rows replace them (section 9).
- **Rows I cut:** RB1 record scans, RB6, RB7, RB10 (reflect, parked), RB5 parts (b) to (d), the Tier C live-session steps of the 5.0.0 guides as separate tests (S4 and S5 cover the surfaces that exist), the paid suite `tests/paid/` (costs money, built for terminal asks), macOS and arm64 runs (never tested before either, RB3), G1, G2 and G9 (they stay in `release`).
- **Time estimates per tier.** The only ones available (0.5 to 0.75 hour and 3.5 hours) were never run (FTC 5); I give none.
- **A `--dry-run` flag and an `--unattended` mode.** `file-tests.sh select` already prints the plan without writes; the skill is never-as-worker.
- **Flow-back after every fix, and an automatic merge of the Coder pin PR.** See D6.4 and D7.1.
- **Version bump or changelog writing inside this skill.** That stays release-prep (D2.6); this skill only checks them (row Q4).
- **A plugin copy of the command.** Not required (FSM 4 item 6).

## 12. Open questions for the owner

Each: my recommendation first, then what each answer does.

1. **Where do the version bump and changelog land?** Recommend: on daily before promotion (D2.6). Yes-before: the tested commit is the shipped commit and `release` adds no commit; brief 3 must run release-prep first. After-tests: a prep PR into staging, the record lists `post_test_paths` and `release` checks the diff, and version strings reach users untested.
2. **Approvals on the staging ruleset?** Recommend: PR required, 0 approvals, `Tests` required if the plan allows (UNVERIFIED). 0: an agent can promote and merge fixes alone, the human gate is the release PR. 1: a second person is needed for every promotion and fix PR, which stalls a one-agent run (PR 1248 merged with none under the old rule, FGC 4.2).
3. **Minimum score: 90?** Recommend 90 (judgment). Higher (95): a single failed `no` row can stop a release, more waivers. Lower or none: the hard and `yes` rules still decide, the score becomes decoration.
4. **Merge pause?** Recommend none, bookmark only (D2.4). Notice wanted: add one line to the promotion PR body and the result block; no mechanism. Mechanical pause: needs an untried ruleset trick (UNVERIFIED) and blocks the admin too.
5. **Must a failed or missing `no` row block?** Recommend no: it costs score and is listed (D5.3). Yes: issue 429's "missing evidence blocks" is read literally and `no` is then the same as `yes`; I would drop the `no` value.
6. **Flow fixes back after each fix or at the end?** Recommend at the end, at once only for `hard` fixes (D6.4). After each: daily gets fixes sooner, at the price of one daily review per fix. Only at release: simplest, but a no-go candidate then leaves daily carrying known defects.
7. **Who merges the Coder staging pin PR?** Recommend a person at first (same as bump PRs). A workflow that commits directly makes every fix round automatic but breaks the pattern that bots never merge and Coder has no required checks (403, FGC 5.2).
8. **One sub-issue per row, or group the cheap script rows?** Recommend one per row (about 15 on light). Grouped: fewer issues, but one evidence line per row inside one comment and a more complex parser.
9. **Is the 50-commit full-tier trigger right?** Recommend keep 50 for now (UNVERIFIED judgment from 175 PRs, FTC 5); revisit after three runs. A different number only changes when all rows run.

**UNVERIFIED in this variant.** That `gh issue create --parent` and `--type Test` work end to end; that `/sc:pr-submit` accepts the staging role as `--base`; that `/sc:issue --claim` can start from the staging head; that a free-plan ruleset accepts a required `Tests` check; that `claude -p` can run a slash command for S1; every A row's expected behaviour (each is a first draft); the 50-commit and 3-round numbers; the 90 minimum; all Coder facts marked so in FGC 5.4; time per tier.
