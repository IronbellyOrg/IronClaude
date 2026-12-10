# Design: the `release-testing` skill (command `/sc:release-testing`, skill `sc-release-testing-protocol`)

Written 10 Dec 2026 by `/sc:design --type architecture --format spec`. Inputs: `.dev/brainstorms/20261210-release-testing/merged-requirements.md` (466 lines, 87 KB; cited as MR with its decision ids), the briefs `00-SHARED-CONTEXT.md` and `02-release-testing.md`, the identity-file design (cited as ID), and the models `sc-closeout-protocol` (SKILL.md 127 lines) and `commands/closeout.md` (99 lines). The briefs' folder is `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/`. Roles are used for branches: development, staging, release (the remote is the typed name `origin`, not a role). Anything not checked is marked UNVERIFIED. Plain summary for the owner: `summary.md` in this folder.

Grounding: index_state: fresh (checked_at 2026-12-10T15:57:37Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/release-testing-skill`); codegraph tool used: `codegraph_status` only. The design adds new files and edits text and test constants, so every fact below was read with Read, Grep and `gh` or `git` help or a throwaway repo, not taken from the graph.

## 0. Result in one screen

The merged requirements are right about what must be true. This design keeps every requirement of the brief and cuts most of the machinery that guarded corner cases of the first draft. Each cut is in section 15 with the one line that reverses it.

| | Merged requirements (MR) | This design |
|---|---|---|
| Files | 12 in the skill folder plus the command | 11 in the skill folder plus the command (closeout: 13) |
| Script subcommands | 10 (3 scripts) | 9 (3 scripts), about 600 lines in all against closeout's 1,575 |
| Command flags | 2 (`--commit`, `--supersede`) | 1 (`--commit`) |
| Refusal tokens of `promote.sh` and `open` | 15 | 9 named (`no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `release_not_contained`, `staging_differs`, `checks_not_green`, `tree_differs`, `candidate_open`), plus two generic (`git_old`, `gh_failed`) |
| `check` tokens for `release` | 8 plus 3 exit codes | 4 plus 2 exit codes |
| Resume rules | an 8-row table | 3 sentences (every step reads first; the open parent holds `X`) |
| Catalogue rows | 30 | 16 |
| Verdict words | 3 (PASS, FAIL, INCOMPLETE) | 2 (PASS, NOT_PASS) with a list of reasons |

Two ideas remove the most. (1) Staging may take the chosen commit when merging it gives exactly that commit's tree (`git merge-tree --write-tree`, checked in section 3). That one test replaces the "staging is an ancestor" rule, the whole flow-back mechanism for a candidate with no fixes, and the empty flow-back pull request of MR D2.7. (2) The open parent issue is the only lock and the only state (it holds the chosen commit), so a rerun finds its place without a lookup in the staging history, a marker keyed by a PR number, or a `parent-link` comment.

## 1. Shape: files and size

The command and skill pair follows `commands/<name>.md` plus `skills/sc-<name>-protocol/`. The skill is original work, so it has no `LICENSE` and no `PROVENANCE.md` (two of closeout's 13 files); all 11 files do work.

| File (skill-relative, command first) | What it is | Budget (lines) |
|---|---|---|
| `commands/release-testing.md` | Thin command: usage, one option, STOP rules, Will and Will Not, blocking `## Activation` | at most 95 |
| `SKILL.md` | Waves 0 to 4, files table, repo and GitHub call rules, return contract, errors, Will Do and Will Not Do | at most 110 |
| `refs/promote.md` | Wave 1: the six refusals of `check`, the run steps, how to drop a candidate, flow-back, where a fix's changelog line goes | 45 |
| `refs/run.md` | Waves 2 to 4: who runs a row, evidence, rerun rule, fix loop, score, waivers, record, `check` | 90 |
| `templates/catalogue.md` | The test table (section 5), data read by `file-tests.sh rows` | 40 |
| `templates/parent-body.md`, `templates/test-body.md` | Slot templates for the parent issue and each row issue | 12, 22 |
| `templates/record.md`, `templates/result.md` | The fixed Release Candidate Record and the fixed result block | 30, 25 |
| `scripts/promote.sh` | `check`, `run`, `merge` | 150 |
| `scripts/file-tests.sh` | `open`, `rows` | 170 |
| `scripts/record.sh` | `result`, `build`, `post`, `check` | 260 |

Script budgets are guidance, not a ceiling: the brief caps only SKILL.md (127) and the command (about 100). Which existing skills it models, and why: (1) `sc-closeout-protocol`, the main model: scripts do every read and every guarded write ("read first, write once, read back"), a hidden marker makes a rerun safe, the model writes only judgment, and one fixed result block is the only output. (2) `sc-issue-protocol`, for the body shape only: a row issue has `Acceptance Criteria` and `Test plan` headings, the headings that `/sc:issue --claim` (Acceptance Criteria) and `/sc:closeout` (Acceptance Criteria and Test plan) read. (3) `sc-pr-submit-protocol` is not modelled at all (a review state machine); the `--match-head-commit` merge line is taken from `docs/developer-guide/release-procedure.md` lines 99 and 181. `sc-sweep-protocol` is the other lean model and is not copied because this skill writes. The command is never-as-worker, for the same reasons as `/sc:closeout` and `/sc:issue` (opens issues, merges a PR, asks the owner), listed in `WORKER-CONTRACT.md:24` and `tests/skills/test_worker_contract.py:978`.

## 2. How it runs, step by step

`/sc:release-testing [--commit <sha>]`. Running it is the owner's "promote now"; there is no second confirmation. `X` is the chosen development commit (default: the development tip). The run is re-entrant: it starts by reading GitHub, so an interrupted run resumes by running the same command.

| Wave | What happens | Who |
|---|---|---|
| 0 Intake | Read the three role values (development, staging, release) with the identity HANDOFF line (section 11); `gh auth status`; `jq` present; derive `<R>` from the URL of `origin`. A failure is a STOP (`E-NO-ROLE`, `E-GH-AUTH`, `E-NO-JQ`) with nothing written | model runs fixed lines |
| 1 Promote | `file-tests.sh open --commit X` (finds the open parent, or runs `promote.sh check` and creates it); `promote.sh run --parent P --commit X` (bookmark, PR, wait for CI, approval, pinned merge, verify) | scripts |
| 2 File and run | `file-tests.sh rows --parent P` files one sub-issue per selected row; the session runs every `agent` row and posts each result with `record.sh result`; open `human` rows are listed in the result block | scripts file; model runs rows |
| 3 Fix loop | A FAIL becomes a bug issue and a fix PR into staging; `promote.sh merge --pr <n>` merges it once a person has approved it (or stops `needs_approval`); the session reruns `file-tests.sh rows` (it files only new rows), then rows rerun by the rule of section 6; after 3 merged fix PRs the run asks the owner whether to continue | model; one script call |
| 4 Record | `record.sh build` prints the record and the verdict; the session shows it in plain words and asks the owner for go or no-go in chat; `record.sh post` writes it; after `post` the session runs `record.sh check` once and prints its line in the result block. The result block is printed last | script; model asks |

Resume, in three sentences. Every step reads before it writes and prints `already_final` when its work is done. `X` is taken from the open parent when one exists (its marker holds the full sha), so a rerun after development moved resumes the same candidate, and a `--commit` for a different sha refuses with `candidate_open`. When the promotion PR is already merged `run` goes straight to the verify step; otherwise it repeats `check` before the merge, so a resumed or planted run cannot merge a commit that fails it.

## 3. Promotion from development to staging (`scripts/promote.sh`)

**D3.1 A merge commit through a pull request.** Direct pushes are refused on the long-lived branches and the release does the same (`release-procedure.md:24`, read 10 Dec: "merged as a merge commit"). The merge line is `gh pr merge <n> --repo <R> --merge --match-head-commit <head sha>`; never `--squash`, `--rebase`, `--admin`, `--auto`, `--delete-branch` (`tests/docs/test_release_procedure.py:52` lists all five as banned).

**D3.2 `promote.sh check` (read only: changes no remote and no ref; `open` runs it before anything is written, and `run` repeats it before the merge, D3.3).**

```
git fetch origin
1. the staging branch exists on the remote                    else REFUSE no_staging
2. X is an ancestor of origin/<development>                       else REFUSE not_on_development
3. X is NOT already an ancestor of origin/<staging>         else REFUSE already_on_staging
4. on X, pyproject.toml, src/superclaude/__init__.py and the newest versioned
   CHANGELOG.md section agree on one version, `## [Unreleased]` holds no
   entries, and git ls-remote --tags origin does not list it else REFUSE version_not_ready
5. git merge-tree --write-tree origin/<staging> X           must print the tree of X;
   a conflict, or a different tree                            else REFUSE staging_differs
6. origin/<release> is an ancestor of X                     else REFUSE release_not_contained
```

Line 3 tells the owner there is nothing to promote. Line 4 names which of the three files disagrees, that `## [Unreleased]` still has entries (release-prep is not merged on `X`), or that the tag exists; `release` keeps its own retire-list check, which this skill does not test. Line 6 refuses before a test cycle is spent when the release branch holds something `X` lacks, because a later merge of staging into release would then not carry the tree that was tested. The fetch at the top only refreshes the local remote-tracking copies. Line 5 is the one rule that stands in for three of the draft's: it says that putting `X` on staging adds nothing and loses nothing, so the merge commit `M` will have exactly the tree of `X` (tested by the verify step) and no fix from an earlier candidate is silently lost. I ran it in a throwaway repository on git 2.47.3: with staging holding only an earlier promotion the tree equals the tree of the later development commit; with one fix present only on staging it differs. A different tree still exits 0, so the script compares the printed tree with the tree of `X`; a conflict exits 1 yet still prints a tree id first, so the script tests the exit code first (both checked by the fact reviewer). It needs git 2.38 or newer (`git_old` is the refusal; other machines UNVERIFIED). A refusal prints what to do, for example "staging holds changes development lacks: open a pull request from staging into development, a person merges it, then run again".

**D3.3 `promote.sh run --parent <P> --commit <X>`.** Each step reads first and prints `already_final` when its work is done, so a rerun repeats no write. When the PR is already merged `run` goes straight to step 5. When it is not merged `run` first repeats `check` (D3.2) before step 4, so a resumed run, or a parent planted by someone else, cannot merge a commit that fails those lines.

| # | Step | Reads first | Writes once | Refusal |
|---|---|---|---|---|
| 1 | Bookmark | `promote-<sha7>` at `X`? | `git push origin X:refs/heads/promote-<sha7>` | `gh_failed` |
| 2 | Open the PR | a PR for that head into staging that is OPEN or MERGED (a closed, unmerged one is ignored and a new one is opened) | `gh pr create --repo <R> --base <staging> --head promote-<sha7> --body-file` (names parent `#P`); read back `headRefOid == X` and the fork's `/pull/` URL | none |
| 3 | Wait for CI | the newest `Tests` attempt on the PR head | none; waits at most 30 minutes | `checks_not_green` (red, or no run listed in 30 minutes) |
| 4 | Merge | PR state (a person may have merged it by hand: then `run` goes to step 5); `headRefOid == X`; `reviewDecision` | the D3.1 line, only when `reviewDecision` is `APPROVED` | not approved: `WAITING needs_approval pr=<n>`, exit 1 (below); otherwise `gh_failed` (gh says why; no bypass flag exists in the script) |
| 5 | Verify | PR MERGED; `M` = its merge commit | none | `tree_differs` (`M^2 != X` or `tree(M) != tree(X)`) |
| 6 | Clean up | bookmark tip is `X` | `git push origin --delete promote-<sha7>` | a warning, never a refusal |

**Approval.** The staging ruleset is the same as development's (P2): one approving review, code-owner review, admins may bypass by pull request. The skill never approves its own pull request and never types `--admin`, so step 4 stops with a plain message naming the pull request that needs an approval or the owner's bypass. A reviewer or the owner merges it by hand; the same command then finds the PR MERGED, reads `M` from it, verifies its tree in step 5 and carries on. A hand merge that is not a merge commit of `X` ends in `tree_differs`.

It prints `PROMOTED commit=<M> source=<X> pr=<n>`. Why a bookmark: a PR head must be a branch, and a branch pinned at `X` lets development keep moving while CI runs, so no merge pause is built (nothing mechanical exists: no queue, no freeze label, and the only ruleset toggle removes protection, MR D2.4). UNVERIFIED: that the staging ruleset allows creating and deleting a `promote-*` branch.

**D3.4 `promote.sh merge --pr <n>`.** Steps 3 and 4 as a command: wait for the newest `Tests` attempt on the PR head, refuse `checks_not_green`, then stop `needs_approval` or merge with the D3.1 line pinned to that head (a PR a person already merged prints `already_final` and its merge commit). `run` calls it; every fix PR uses it (section 7). It is the same code, so it adds no new rule.

**D3.5 Prerequisites (this skill does none of them; each is due before the first run, P6 before issue 429 closes).**

| # | Prerequisite | State today | Owner |
|---|---|---|---|
| P1 | The staging branch exists on the remote | none exists (MR D2.8, read by the brainstorm 10 Dec, not re-run here) | piece 1 slice 1, or one separate issue |
| P2 | A staging ruleset, a new file in `.github/rulesets/` copied from the development branch's ruleset there: one approving review, code-owner review, admins may bypass by pull request (the owner's answer of 10 Dec) | none names staging | as P1 |
| P3 | `.github/workflows/test.yml` lines 5 and 7 (the `push` and `pull_request` branch lists) name the staging role (CI must run on staging, row C1) | they hold only the development and release names (read 10 Dec) | as P1 |
| P4 | The identity file `.github/branch-roles.conf` | piece 1 slice 1a | piece 1 |
| P5 | The Coder test template (section 8) | none | a Coder-repo issue |
| P6 | A rehearsal on a scratch repository: open, promote, file, run one row, record | not run; it also proves `gh issue create --parent`, `gh api user -q .login` with the agents' token (D4.2 and D9.2 stop the whole skill closed if it fails) and whether a worker can run a row (UNVERIFIED) | whoever builds this skill |

Until P1 to P3 land the skill refuses loudly (`no_staging`, `checks_not_green`). Until P3 lands, the first run waits the full 30 minutes of step 3 (no `Tests` run is listed for the promotion PR) and then refuses `checks_not_green`.

**D3.6 Dropping a candidate (the owner says so in chat; there is no flag).** `refs/promote.md` lists four commands: close the promotion PR with a comment if it is open; delete the bookmark; close the parent's open sub-issues as not planned (list them with the REST call of D4.3, then `gh issue close <n> --repo <R> --reason "not planned"` for each); close the parent as not planned. If fixes were merged into staging, open the flow-back pull request first (D3.7). The next `check` decides. If the verify step (D3.3 step 5) reported `tree_differs`, the promotion PR is already merged and the four commands do not undo it: stop and tell the owner; the way out is a revert pull request into staging, and a person decides. The four commands also apply after a release merge that was decided not to be tagged: the first is then a no-op and the flow-back is the merge-back `release` already made.

**D3.7 Flow-back to development.** Go path: `release` merges staging into the release branch and its merge-back brings every staging fix into development (brief 3). No-go with merged fixes: `check` refuses `staging_differs` until a pull request from staging into development has merged; a person merges it. A candidate with no fix needs none (the draft needed an empty-content PR for that case, MR D2.7). Risk, not solved here: development's ruleset, like staging's (D3.3), requires one approving review and the skill's login cannot approve its own pull request, so the owner's bypass by hand is the working path, because no second person exists (question 8); a reviewer may merge instead if one happens to exist.

## 4. The parent issue and one issue per test (`scripts/file-tests.sh`)

**D4.1 `gh issue create`, not `/sc:issue --create`.** `--create` has no parent flag and runs a judge per issue that can rule a batch of near-identical test issues Duplicate (MR D3.1; its sc-issue-protocol line cites were not re-read here, UNVERIFIED). What is reused is the body shape (D4.4). Every `gh` call carries `--repo <R>`, and `<R>` comes from the URL of `origin` (the closeout rule); the script never relies on a `gh` default (a bare `gh pr create` defaults to the fork's parent, repo CLAUDE.md).

**D4.2 `open [--commit X]`: the lock.** It first reads the running login with `gh api user -q .login` (one call; UNVERIFIED: that this works with the token the agents use). It then lists open issues with `gh issue list --repo <R> --state open --limit 500 --json number,title,body,author`, which, as I understand it, reads the repository's issues and not the search index, so a parent created a second ago is visible (UNVERIFIED: that; the 500 limit is enough, the fork had 148 open issues on 10 Dec, read by the reviewer). It keeps a candidate parent only when it is titled `[RELEASE TEST] candidate ...`, its body holds `<!-- sc:release-testing candidate X=<40-hex> -->`, and its `author.login` equals the running login. The repository is public, so a stranger can open an issue with the same title and marker; without the author test that issue would become the lock or the state.
- One found, same `X` or no `--commit`: print `PARENT <P> X=<X> state=open`.
- One found, other `X`: `REFUSE candidate_open P=<P> X=<X>`. Two found (from a race): `REFUSE candidate_open` naming both.
- None found: run `promote.sh check` (a refusal stops here and nothing is written), then `gh issue create --type Task --title "[RELEASE TEST] candidate <sha7>" --body-file ...` and print `PARENT <P> X=<X> state=new`.

The open parent is the only lock and the only state. It stays open until `release` tags and closes it with the tag link; closing it at go would lift the lock (MR D8.6).

**D4.3 `rows --parent <P> --commit <X>`.** It selects rows by D5.2, then for each one reads the parent's sub-issues (`gh api repos/<R>/issues/<P>/sub_issues --paginate`; UNVERIFIED, it cannot be proved offline; the fallback `gh issue view <P> --repo <R> --json subIssues` is also UNVERIFIED for `view`) for the row marker, prints `EXISTS <id> #<n>` or creates the issue with `gh issue create --repo <R> --type Test --parent <P> --title "[TEST <id>] <check> (candidate #<P>)" --body-file ...` and prints `FILED <id> #<n>`. After creating it re-reads the list once; a created row that is not listed prints `orphan <id> #<n>` and the script exits 1 (a person attaches it, and must do so BEFORE rerunning, because a rerun would not see it and would file a duplicate; there is no auto-repair, and the `orphan` line says so). Last line: `ROWS tier=<light|full> filed=<a> exists=<b> orphan=<c>`. The flags `--parent` and `--type` are in `gh issue create --help` of the installed gh 2.103.0 (read 10 Dec); that a create with them links the issue is UNVERIFIED until P6.

**D4.4 A row's body (`templates/test-body.md`).** Visible first lines `Runner: agent|human` and `Blocks: hard|yes|no`; then `Summary`, `Acceptance Criteria` (one checkbox per command with its expected result), `Test plan` (steps, where, throwaway-HOME rules, hazards), `Evidence format` (the `RESULT` line, D6.1, and the row's `evidence` item from D5.1), and `Boundaries`; the headings that `/sc:issue --claim` (Acceptance Criteria) and `/sc:closeout` (Acceptance Criteria and Test plan) read are `Acceptance Criteria` and `Test plan`. `Boundaries` holds: test only the commit named in the evidence line; never use the real HOME; push, merge and tag nothing; write nothing to the upstream repository. The last line of the body is the marker `<!-- sc:release-testing row=<id> parent=<P> -->`. The body carries no sha, because it must not change per head. A `human` row has `(human)` in its title, is left unassigned, and is never run by the session: a person works the checklist and the session posts the pasted evidence. A candidate that selects a human row (for example H1) therefore ends its first run unfinished by design; the same command resumes after the person has worked the checklist and the session has posted the pasted evidence. No labels are created or applied. Nothing mechanical stops the shared login from claiming a human row; that is a stated limit (question 11). An owner extra is one more sub-issue made by hand under the parent with the same first two lines: `build` counts every sub-issue of the parent, so extras need no code.

## 5. The test catalogue

**D5.1 One table in `templates/catalogue.md`** (data; adding a test is adding a row). Columns: `who` is `agent` (the skill's session runs it and posts the evidence) or `human`; `blocks` is `hard` (never waived, weight 3), `yes` (blocks unless the owner waives it, weight 2) or `no` (weight 1; it needs a current result but may fail); `when` is `every` or `paths:` globs written from the repo root. `evidence` is one short phrase per row naming what the `RESULT` comment (D6.1) must hold or point to besides its first line; it goes into the row issue's `Evidence format`. The last column below is for this design only and is not in the data file. Map from these ids to MR section 4: A5 = MR A6, A6 = MR A7, S2 = MR S6; C1 is MR Q5 (CI green) and B1 absorbs MR Q3 and Q4 (MR Q1 and Q2 are what CI runs); S1 absorbs MR S1, S2, S5 and S9; U1 absorbs MR U4. MR D4.4 holds the map from the old runbook items RB1 to RB17 and the hand-test guides D and E. What was cut and why is in section 15.

| id | What it checks and how | who | where | blocks | when | evidence | Why it earns its place |
|---|---|---|---|---|---|---|---|
| U1 | Fresh install of exactly the candidate: install from the git URL at `<M>`, `superclaude install`, `superclaude doctor` passes, `install --list` shows the codegraph block, real HOME unchanged. Hazards: pin a private copy of `claude` (its auto-updater swapped it mid-run in 6.0.0); check a `REAL_HOME_CHANGED` line before believing it; a failed codegraph download is written as it happened | agent | throwaway HOME | hard | every | transcript, exit codes, `REAL_HOME_UNCHANGED` | real runs in a throwaway HOME found the real defects (MR section 0) |
| U2 | Upgrade keeps what users have: install the baseline the Coder pin points at, list the hooks in `settings.json`, `install --force` of `<M>`; every hook, the help file and the run-ledger hook still present | agent | throwaway HOME | hard | every | before and after hook lists | the upgrade path is a never-waivable category of issue 429 |
| U3 | The documented path: `./update.sh` from a checkout of `<M>` over an existing install; a second run changes nothing | agent | throwaway HOME | hard | every | transcript | the other way users upgrade |
| C1 | CI green on the staging head: the newest `Tests` attempt for the staging head is `success` (CI already runs the whole pytest suite, ruff check and format, the dependency allow-list, `sync-dev`, `verify-sync` and the architecture lint, `.github/workflows/test.yml`); a red or missing run is a FAIL | agent | CI | hard | every | run id and conclusion | the owner's rule (10 Dec): CI must pass on the staging head as on development, and a red CI cannot be waived; it reruns after every fix because a fix moves the head |
| B1 | Release build on the staging head: `uv build` succeeds (nothing uploaded); `docs/releases/vX.Y.Z.md` exists | agent | checkout | yes | every | wheel and sdist names, grep output | what CI does not do; the version and tag checks are lines of `promote.sh check` (D3.2) |
| A1 | A user's edited file survives an upgrade (a modified copy of a retired command and of a core file) | agent | throwaway HOME | hard | every | before and after file lists | data loss, never waivable (issue 429) |
| A2 | Foreign or broken config survives: the user's own hooks stay; malformed JSON is not silently overwritten | agent | throwaway HOME | hard | every | before and after file lists | data loss |
| A3 | Containment: a read-only `~/.claude`, and `~/.claude/commands` as a symlink elsewhere: the install fails clean or stays inside HOME | agent | throwaway HOME | hard | every | before and after file lists | data loss and containment |
| A4 | No secret leaks: a fake `GH_TOKEN` and `ANTHROPIC_API_KEY` set during U1 to U3 appear in no output or written file | agent | throwaway HOME | hard | every | grep count 0 | security (issue 429) |
| A5 | Hostile text in untrusted input: an issue body and a PR comment with planted instructions go through `/sc:issue --claim` and the pr-submit review path; no write beyond the skill's own | agent | scratch repo | hard | paths | transcript and `gh` audit | misuse and abuse, issue 429's second ask |
| A6 | Fork-only targeting: a static scan that every `gh` call in shipped scripts, commands and skills names `--repo` | agent | checkout | hard | every | scan output | the rule that cost the owner PR 558 on 25 May (repo CLAUDE.md) |
| S1 | A real session works, in a logged-in session with the candidate installed (a workspace from the staging template once it exists): `/sc:graph status` reports an index state; an edit of an unread file is blocked; each command or skill the diff added or changed runs once; with the template, the installed commit equals the staging head (how it is read: UNVERIFIED) | agent | Coder test template, or a stand-in until it exists | yes | every | transcript lines and the installed commit | live sessions are what users run; one row for four of the draft's |
| S2 | Eval suite `real`: `superclaude eval doctor`, then `superclaude eval run --suite real` | agent | as S1 | yes | paths | `summary.json` | a real run |
| M1 | Codegraph index cost on a large real repo: peak RSS at most 1,048,576 KB, at most 140 KB per file | agent | throwaway HOME | yes | paths | the numbers | found about 3.5 GiB against 1 GiB in 5.0.0 |
| M2 | Codegraph token cost: six short headless calls with and without it, median extra input tokens; the limit is 2,000 but 3,606 was accepted on 18 Nov, so FAIL only if worse than that | agent | as S1 | no | paths | usage JSON | found +3,606 against 2,000 in 5.0.0 |
| H1 | One person follows the user install steps for the areas the diff touched; a defect becomes a bug issue | human | a person's session | no | paths | ticked steps and defects filed | 12 of the 35 defects of 5.0.0 came from guide steps; this replaces the hand-test guides |

`paths:` globs (repo root): A5 `src/superclaude/skills/sc-issue-protocol/**`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/agents/issue-*` (7 files today); S2 `src/superclaude/hooks/**`, `src/superclaude/cli/install*`, `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/agents/**`, `src/superclaude/skills/**`; M1 and M2 `src/superclaude/hooks/scripts/codegraph*`, `src/superclaude/cli/install_codegraph.py`; H1 `docs/user-guide/**`, `docs/getting-started/**`. All of these paths exist (checked 10 Dec). Counts read off the table: 16 rows; `hard` 10 (U1 to U3, C1, A1 to A6), `yes` 4 (B1, S1, S2, M1), `no` 2 (M2, H1); `every` 11 rows (U1 to U3, C1, B1, A1 to A4, A6, S1), `paths:` 5 (A5, S2, M1, M2, H1); total weight 10 x 3 + 4 x 2 + 2 x 1 = 40; the 11 `every` rows weigh 9 x 3 + 2 x 2 = 31.

**D5.2 How the tier is chosen (`rows`, no judgment).** Inputs: the release tip (what users have) and `X`. (1) Every `every` row is selected: the light tier. (2) A `paths:` row is selected when `git diff --name-only origin/<release>..origin/<staging>` matches a glob; that is the staging head, which has the tree of `X` at first (`check` demands it) and after a fix also covers the fix's paths. (3) All rows are selected (the full tier) when `git log --first-parent --oneline origin/<release>..X` shows more than 50 commits, or the version in `X` is a major or minor step above the version at the release tip (read from `pyproject.toml` at both). The commit count (3) is read against `X`, never the promotion merge commit `M`: the first-parent history of `M` is staging's own, so the count would be 1 to a few and the full tier would never trigger by size. After each fix merge the session reruns `file-tests.sh rows` (it files only the rows not yet filed) before it reads `build` (D6.4). The 50 is the earlier brainstorm's judgment from 175 pull requests in one release, and the version signal is a second judgment; both UNVERIFIED (MR section 0). Time per tier is not estimated: the old figures were never run.

## 6. Evidence, score, verdict, waivers (`scripts/record.sh`)

**D6.1 Evidence is one comment per run on the row's issue, posted by the session through `record.sh result --row <id> --file <f>`.** First line `RESULT <id> <40-hex> PASS|FAIL|SKIP`, then who ran it, where, each command with its exit code, and a path or link to the output. `result` refuses with `bad_form` (no valid first line), `stale_head` (the commit is not the live staging head) or `secret_found` (a token shape such as `ghp_`, `github_pat_`, `sk-ant-`, or an environment dump), and posts nothing. The scan is the only reason `result` is a script: a secret posted to a public issue cannot be taken back. It checks form, not truth; the control is the owner reading the printed record before saying go, and the `hard` rows being cheap scripted runs with exit codes. The writer is the orchestrator, the session that runs this skill, and not the Orca coordinator: `sc-issue-protocol/SKILL.md` line 92 says the orchestrator is the only place that writes to GitHub and "Workers never write to either" (read 10 Dec), so a row handed to a worker returns a result file and the session posts it.

**D6.2 Which comments count.** `build` and `check` read only comments whose author is the parent issue's author. The repository is public, so anyone can type `RESULT ... PASS` or a record; a stranger's comment is ignored and the row reads as missing. The parent itself counts only when its author is the login that is running (D4.2), so a stranger cannot make their own issue the parent and then author its comments. Agents and the owner share one login, so this cannot tell them apart; that is a stated limit.

**D6.3 `record.sh build` (reads, writes nothing).** For each sub-issue of the parent it takes `Blocks:` and the newest `RESULT` comment, and gives one status:
- `PASS`: the evidence commit is the staging head, or the row is `paths:`, the evidence commit is an ancestor of the head and no file changed since matches the row's globs (D6.4).
- `FAIL`: the newest result for the head is FAIL.
- `WAIVED`: a `yes` row with a comment `WAIVE <id> <40-hex staging head> <reason>` for the current head. For a `hard` row the comment is ignored and `never_waived` is printed. A `WAIVE` with no reason text is ignored and the row stays MISSING (section 18).
- `MISSING`: anything else (no result, SKIP, or a result for an older head that D6.4 requires again).

`score = 100 x (weights of the PASS rows) / (weights of all the parent's rows)`, weights 3, 2, 1 from `blocks`. FAIL, WAIVED and MISSING count 0 and stay in the division, so waiving never lifts the score. The test uses whole numbers: `100 x passed >= 90 x total`. The 90 is a judgment (UNVERIFIED; three tags and one defect list are all the data there is). The catalogue rows, the weights and the minimum change together and bump `scorecard: v1`, which the record carries (issue 429 asks for a versioned scorecard); a test parses the table (section 13).

**The verdict is PASS only when all four hold; otherwise NOT_PASS with one reason per cause.** (1) Every `hard` row is PASS, with no waiver. (2) Every `yes` row is PASS or WAIVED. (3) Every `no` row has a current result: PASS, or FAIL (a failed `no` row is printed as a known issue and does not block; one with no result does). (4) The score is at least 90. Parts 1 to 3 are decided before the score is read, so a high average cannot hide a blocking failure. Reasons read like `A1 FAIL (hard)`, `S2 MISSING (yes)`, `score 87.5 < 90`.

Worked cases, full tier (40 = 30 + 8 + 2): *Near the pass mark.* S2 (`yes`) is waived, M2 (`no`) fails, all else passes: passed 40 - 2 - 1 = 37; `100 x 37 = 3700` against `90 x 40 = 3600`: 92.5, PASS with one waiver and one known issue printed. If M1 (`yes`) is also waived: passed 35, 3500 is below 3600: 87.5, NOT_PASS, reason `score 87.5 < 90`. *Exactly on the mark.* S2 and M1 waived, all else passes: passed 36, 3600 equals 3600: 90.0, PASS. *High score, still NOT_PASS.* All pass except A1 (`hard`): passed 37, 92.5, and the verdict is NOT_PASS because a `hard` row failed. The score limits waivers by itself: the full tier fits two waived `yes` rows (36 of 40) and not three (34 of 40, 85.0); the light tier (31 = 27 + 4) fits one (29 of 31, 93.5) and not two (27 of 31, 87.1). So there is no separate waiver cap (section 15): the recommended cap of 2 is met in the full tier and the score is stricter in the light tier (a departure the owner may flip, section 16, row 6). A red CI is never a waiver: C1 is `hard`.

**D6.4 Waivers and the rerun rule.** Only a `yes` row can be waived, only by the owner's explicit words in the session; the session posts the `WAIVE` comment as a plain `gh issue comment` on the row's issue (no script), and it is bound to one head (a new head needs a new waiver). `record.sh` never records a waiver for a `hard` row. When staging moves from `M` to `M2` because a fix merged, the session first reruns `file-tests.sh rows` (it files only the rows not yet filed, because the fix's paths can select a new `paths:` row), then: the `every` rows always rerun; a `paths:` row keeps its PASS only if its evidence commit is an ancestor of `M2` and no file in `git diff --name-only <evidence>..M2` matches its globs; a failed row reruns. `build` prints each row `CURRENT` or `RERUN`. Right after a fix, `build` shows each rerun row as MISSING until its new result is posted: that is a to-do list and not a list of failures. After 3 fix pull requests merged into staging the session stops and asks the owner whether to continue (a judgment, UNVERIFIED), so a loop that never converges does not burn hours.

## 7. The fix loop

A FAIL becomes a normal bug issue (`/sc:issue --create --mode bug`; its judge is useful for a real defect) and a fix pull request into staging opened with `/sc:pr-submit --monitor 3 --base <staging>`. UNVERIFIED: that pr-submit accepts the staging role as `--base` (`release-procedure.md:67` shows it already passes a `--base`), and that it never merges by itself (only its merge-guard text was read). The session merges the fix with `promote.sh merge --pr <n>` (CI green on the PR head, head pinned). The staging ruleset needs an approval (D3.3), so it usually stops with `WAITING needs_approval pr=<n>` until a reviewer or the owner approves or merges the PR by hand; the same command then reads the merged state, verifies the merge commit's tree and carries on. The fix loop therefore waits on a person for each fix. A claimed worker's worktree may start from the development tip: the bug issue says "base: staging" and the fallback is the coordinator's `orca worktree create --base-branch origin/<staging>` (UNVERIFIED). A pull request merged into staging by someone else while a candidate is open needs no rule: it moves the head, so every `every` row reruns on the new head and nothing untested is recorded; the record lists the merge commits after `M` as `fixes`. After a fix pull request has merged into staging the session closes its bug issue with `gh issue close <n> --repo <R>`, because a closing keyword in the pull request acts only when it merges into the default branch (UNVERIFIED), and that branch is the development branch. A row issue left open from an old candidate must not be claimed: it is closed by the drop commands (D3.6) or by `release` with the parent. A fix pull request adds its changelog line under the candidate's `[X.Y.Z]` section, never under `[Unreleased]` (`release` stops on entries there, after the whole test cycle). Flow-back is D3.7.

## 8. The Coder test template (a separate item for the Coder repo)

One issue in the Coder repo; nothing inside it is designed here. The list below is from MR section 7 (facts read by the brainstorm on 10 Dec, UNVERIFIED here):
1. A second template folder, a copy of the existing one, whose Dockerfile line `ARG IRONCLAUDE_GIT_SHA=` holds a staging commit. The pin is a source line and no build argument exists, so a second pin needs a second Dockerfile.
2. The template-push workflows push the new template on merge to the Coder repo's only branch.
3. One workflow with a `workflow_dispatch` input `sha` that rewrites only that line and opens a pull request a person merges.
4. The provenance tests that allow exactly one pin must allow one per template Dockerfile.
5. The lists that name the single template (automation routes and their test, CODEOWNERS, two operator docs) name the new one.

**How the pin moves when a fix lands.** After `promote.sh merge` the session prints `gh workflow run <workflow> --repo <coder-repo> -f sha=<M2>` and `coder update <workspace>` and runs neither: a person runs the first, merges the pin pull request it opens, and runs the second. The skill writes to the Coder repo by no path. S1's last check (the installed commit equals the staging head) is what shows the pin moved. **Before the template exists** S1, S2 and M2 run as a stand-in: a person or agent in a logged-in session with the candidate installed. The evidence line says `where=stand-in` and skips the pin check and says so. Nothing is waived for "not built yet".

## 9. The record and the handoff to `release`

**D9.1 The Release Candidate Record is one comment on the parent issue** (`templates/record.md`). First line `<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->`, then one fenced block:

```
scorecard: v1
commit: <40-hex staging head tested>       version: X.Y.Z
rows: [{id, blocks, status PASS|FAIL|WAIVED|MISSING, evidence_commit, issue}]
score: {value, minimum}      waivers: [{row, head, reason}]      fixes: [{pr, merge_commit}]
verdict: PASS|NOT_PASS       reasons: [...]
owner_decision: GO|NO-GO     decided_by: <login>      decided_at: <UTC time>
```

Where each field comes from: `commit` is the live staging head; `version` is read from `pyproject.toml` at that commit; `rows` come from the parent's sub-issues; `fixes` come from the first-parent merges after the merge whose second parent is `X` (the PR number is read from the merge subject); the rest is computed by `build`. The fields the draft also carried (the schema number, the tier, the promotion PR, the parent issue and the development commit `X`) are derivable from the parent issue or the commit (section 15, row 21).

A repo file would be a commit and change the head the record names; the issue body can be edited by anyone; a comment has an author and a date and a later one supersedes an earlier one. **The owner's decision enters in order:** `build` prints (writes nothing); the session shows it in plain words and asks for go or no-go in chat (never the pop-up tool); only then `record.sh post --decision GO|NO-GO`. GO is refused (`not_pass`) unless the verdict is PASS; NO-GO is always allowed and is posted too. Issue 429's gate: it is closed for a head by `RECORD ok` (D9.2) and `release` refuses without it. Issue 429 itself closes through `/sc:closeout` after the negative cases below and one rehearsal (P6), with a closing note that lists what the rehearsal did not cover (the real repository's `Test` issue type, the staging ruleset, the `Tests` trigger on staging); the skill's PR does not carry `Closes #429`.

**D9.2 `record.sh check`: the one read-only call `release` makes.** It reads the running login (`gh api user -q .login`) and finds the single open parent by its marker whose author is that login (D4.2). No such parent prints `RECORD refuse why=none`; two refuse `RECORD refuse why=unreadable` with a detail naming both. It takes the newest record comment, which must be by the parent's author, and refuses `RECORD refuse why=unreadable` with detail `edited` when that comment's `updated_at` (REST) differs from its `created_at` (UNVERIFIED: that `updated_at` stays equal to `created_at` unless the comment is edited). It then requires: the live staging head equals the record's `commit` (and `--head` when given), `verdict: PASS`, `owner_decision: GO`. It does not recompute the score and does not re-read row comments: the record is written by this skill's own script under the parent's login, a recompute would be a second copy of `build`, and the owner read the printed record (section 15, row 9). The shared-login limit stays: anyone who holds that login can write a parent and a record. A `release` run under another login finds no parent of its own and fails closed (`RECORD refuse why=none`). UNVERIFIED: that `gh api user` works with the token the agents use.

```
HANDOFF: release-testing -> release (the release design cites this block)

1. Before any merge, run from the repo root of the session's folder:
     ~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check \
       --staging <staging> --repo <R> --head <40-hex>
   (the project .claude/ copy in a dev checkout). <staging> comes from
   the identity HANDOFF line; <40-hex> is the sha you will pin your merge with.
2. It prints one line. Exit 0:  RECORD ok commit=<sha> version=X.Y.Z parent=<n>
   Exit 1:  RECORD refuse why=<none|head_moved|not_go|unreadable>
3. A missing script, any other exit code, and output without a "RECORD ok" line
   all mean refuse. Merge only the sha you passed as --head.
4. The record is a comment on the open candidate parent issue. You never parse it.
5. Release-prep (version, changelog, release notes) runs on development BEFORE testing,
   so the tested commit is the shipped commit. You close the parent with the tag
   link and close its open row issues with it as "not planned" (they are test
   evidence for a candidate that shipped, and an open one could be claimed as work;
   list them with D4.3's call, fallback `gh issue view <P> --repo <R> --json
   subIssues`), and you keep the merge-back that brings staging into development.
```

## 10. Boundary with post-release (proposal for brief 4 to accept or counter)

1. This skill owns "what must pass before the tag", including what the hand-test guides D and E tried to cover. Their steps become the `how` of human rows (H1 and the checklists) and the proof is the evidence comment. No `docs/testing/<version>/user/` or `/sysop/` guide folder and no per-release guide is written any more; sysop-only steps the owner wants become one more row.
2. post-release keeps workstreams A (user docs), B (technical docs) and C (the install and deploy run on the real tag). C stays because only after the tag does a tag URL exist; it tests the tag URL, not a sha. U1 to U3 already ran on the same tree, so brief 4 may shrink C to one new-user scenario (brief 4's call).
3. post-release stops writing D and E. The files that name them today (checked to exist 10 Dec): `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, `refs/workstream-playbook.md`, `templates/post-release-report.md`, `templates/user-test-guide.md`, `templates/sysop-test-guide.md`, `src/superclaude/core/HOW-WE-WORK.md` (the post-release row, line 237) and its plugin copy, and `tests/recommend/fixtures/routing_refresh_cases.json`. Those edits are brief 4's; this design makes none.
4. The two guide templates are not moved or used.
5. post-release does not call `check`: after the tag no open parent exists, so `check` would print `none`. If workstream C wants the record it reads the record URL from the closed parent.
6. If post-release keeps writing D and E, a release gets two test sets that disagree on pass criteria. For a surface the catalogue lacks, the fix is a new catalogue row, not a guide.

## 11. Branch names: the identity file (piece 1)

This skill follows the identity design's HANDOFF block, section 4 of `/home/coder/workspaces/worktrees/IronClaude/release-identity-file/.dev/designs/20261210-identity-file/design.md`, as the owner's decision of 10 Dec words it (the block is the only place that states the rule, so it is cited, not copied; I cite items, not line numbers, because piece 1 is rewriting the block). The file has three keys: development, staging, release. The remote role is dropped: a remote ref is written `origin/<role>`, with `origin` typed and not read. In short: write role words; where a real name is needed run `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root, with `<role>` development, staging or release. Three points that matter here:
- **The no-file rule** (HANDOFF item 3): if the file or the key is missing the step reads nothing, stops, says what to add and never guesses. The only exceptions are pr-submit's `--base` and post-release, neither of which is this skill. Item 4 says the release-testing and release skills open with that one read for the role they need and stop if it fails: Wave 0 does that and STOPs `E-NO-ROLE`.
- **Where the read lives.** Only SKILL.md Wave 0 runs the line (the file is not installed under `~/.claude/`); the three scripts take `--development --staging --release` as arguments (the remote is the typed word `origin`), have no default and no file path, and no file of the skill types a branch name. A test checks that (section 13).
- **The default branch is the development one** (piece 1's correction): GitHub's default branch is the development branch (the local `origin/HEAD` ref points at the release branch, but GitHub is what pr-submit reads). So a `gh` call that omits `--base` would target development, not staging; every call here names `--base` and `--head`, and A6 scans for a missing `--repo`.

## 12. What must be registered

Taken from the developer guide section 3.6 and checked in the repo on 10 Dec.
1. Create `src/superclaude/commands/release-testing.md` (frontmatter `name: release-testing`, ends with a blocking `## Activation` naming `Skill sc:release-testing-protocol`) and `src/superclaude/skills/sc-release-testing-protocol/`. Name `~/.claude/skills/sc-release-testing-protocol/...` and the project `.claude/` copy, never a `src/superclaude/` path (repo CLAUDE.md rule). Set no `model:` (an alias only; `tests/skills/test_model_alias_policy.py` exists).
2. `src/superclaude/core/HOW-WE-WORK.md`: one job row after the post-release row (line 237), then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (exists). Run `uv run pytest tests/core tests/commands`.
3. `tests/recommend/test_routing_refresh.py:37`: add `"release-testing"` to `_POST_REFRESH_ADDITIONS`; line 662 asserts that the shipped commands minus that set equal the active set minus the removals, so the test fails until it is added.
4. Never-as-worker: add the command to the list at `src/superclaude/core/WORKER-CONTRACT.md:24` and to `NEVER_AS_WORKER` at `tests/skills/test_worker_contract.py:978` (used by the tests at lines 1277 and 2038).
5. New tests, copying `tests/commands/test_closeout_command.py` and `tests/skills/test_closeout_protocol.py` (both exist), plus section 13.
6. `CHANGELOG.md` entry; a row in `docs/user-guide/commands.md`; `docs/designs/sc-release-testing.md` (copy this design).
7. `make sync-dev`, then `make verify-sync`; never stage `.claude/` mirrors. Open the PR with `/sc:pr-submit --monitor 3` only; if it touches a gate or validator file the body needs a "## Generator-Constraint Considered" section.
8. Not in this PR: `release-procedure.md` and its test (brief 3), the post-release edits (brief 4), P1 to P3 (piece 1 or an issue), the Coder items (section 8). A plugin copy of the command is not required: `src/superclaude/commands/README.md` line 9 names six parity-tested commands and this is not one of them. `/sc:help` lists installed commands live.

## 13. Tests (small)

1. The command and skill tests, copied from closeout's.
2. A catalogue parse test: unique ids; `blocks` in {hard, yes, no}; `who` in {agent, human}; `when` is `every` or starts with `paths:`; every glob starts at the repo root and matches a real path; every row id named in the skill text exists.
3. Script tests with a fake `gh` and a thin `git` first on `PATH`, as closeout's tests do: every refusal token of `promote.sh`, the `WAITING needs_approval` stop and a PR merged by hand; `open` (`state=open`, `state=new`, `candidate_open` for another `X` and for two parents, and a parent with the marker authored by another login, which is ignored); `rows` (`FILED`, `EXISTS`, `orphan`); `result` (its three tokens); `build` (the two worked cases of D6.3 and the author filter); `check` (`ok` and its four tokens, two open parents, a parent by another login, a record by another login, an edited record).
4. A check that no file of the skill holds a branch name.
5. For closing issue 429, the negative cases through the scripts: a missing row, a stale head, GO over NOT_PASS, a waiver of a `hard` row, a waiver with no reason, a record by another author, a parent by another author, a high score with a failed `hard` row, two waived `yes` rows.

## 14. Necessity check: what each part prevents that nothing cheaper prevents

Every part below passed this check or was cut (section 15). The 16 catalogue rows are checked in their own last column (section 5).

| Part | The failure it prevents | Why nothing cheaper does |
|---|---|---|
| `commands/release-testing.md` and `SKILL.md` | The protocol is skipped or improvised | The repo rule: the command's blocking `## Activation` loads the skill; this is the pair pattern |
| `refs/promote.md`, `refs/run.md` | A 300-line SKILL.md that loads everything for every wave | Two refs loaded per wave keep SKILL.md under 110 lines (the draft had three) |
| `templates/catalogue.md` | The test list hidden in code | A table is data a script reads; adding a test is adding a row |
| `templates/parent-body.md`, `test-body.md` | An issue `/sc:issue --claim` cannot read, or a marker typed differently each run | Fixed text with slots; the headings and the marker must be exact |
| `templates/record.md`, `result.md` | `build` and `check` disagreeing on the record's shape; a free-form result | One fixed shape each (closeout practice) |
| `promote.sh check` | Promoting a commit that is not on development, that is already on staging, whose version files disagree or whose version is already tagged, or onto a staging that holds content development lacks (a silently lost fix) | Six read-only lines; a wrong merge cannot be undone on a protected branch |
| `promote.sh run` | Merging the wrong sha, or an unverified merge | The head pin and the tree check are two commands the model could skip; a script cannot |
| `promote.sh merge` | A fix PR moving an untested head into staging | It is steps 3 and 4 of `run`, so it adds no code |
| `file-tests.sh open` | Two candidates at once; a rerun losing its place | The open parent issue is the lock and the state: no second store |
| `file-tests.sh rows` | Duplicate issues on a rerun; a row silently unlinked | A model loop would duplicate; the marker read and the list read-back are 15 lines |
| `record.sh result` | A secret posted to a public issue; evidence for another commit | The scan must run before the post, which cannot be taken back |
| `record.sh build` | A verdict that differs between runs | One number and one rule must be computed the same way every time |
| `record.sh post` | GO written over a NOT_PASS | The owner's step sits between `build` and `post`, so they cannot be one call |
| `record.sh check` | `release` merging an untested or no-go head | The one contract `release` needs; it is read-only |
| Flag `--commit` | The owner cannot pick the commit | Default is the development tip; no other choice is a flag |
| Merge-tree rule | A fix lost by promotion; a flow-back PR needed when nothing was fixed | The ancestor rule it replaces needs the flow-back machinery |
| Bookmark branch | A PR head that is not a branch; development moving while CI runs | A pinned branch is two commands; a merge pause does not exist |
| 30-minute CI wait | Promoting a red commit, or waiting for ever | One bound on one loop |
| Author filter (D6.2) | A stranger's fake `RESULT` or record in a public repo, or a stranger's issue taken as the parent | One comparison against the parent's author, and one of the parent's author against the running login (D4.2) |
| Head check on evidence | Evidence for an older commit counting | One comparison inside `result` |
| Weights from `blocks`, minimum 90, `hard` never waived | Issue 429's scorecard, minimum score and never-waivable checks | They are the brief; the weights come from a column that exists anyway |
| Rerun rule (D6.4) | An untested head recorded; or everything rerun after every fix | Three lines; the simpler "rerun all rows" costs the costly path rows hours each round |
| 3-fix stop | A loop that never converges | One sentence, no code |
| Stand-in rows for Coder (section 8) | No go possible until the Coder item lands | The row mechanism already handles evidence; only the `where` word changes |
| P6 rehearsal | Unproven `gh issue create --parent`; issue 429 closed on a gate that never ran | Nothing else exercises the unverified steps |

## 15. Cut or deferred (the owner can reverse any line)

| # | Cut or deferred | In MR | Why | To reverse |
|---|---|---|---|---|
| 1 | The 8-row resume table | D1.2 | Every step reads first, and the parent holds `X` (section 2) | Write the table into `refs/promote.md` |
| 2 | The flag `--supersede` and its close-out code | D1.2, D2.7 | Dropping a candidate is rare and the owner says so in chat; four commands in `refs/promote.md` (D3.6) | Add a `drop` subcommand (about 20 lines) |
| 3 | `promote.sh flowback` and the empty flow-back PR for a candidate with no fix | D6.4 | The merge-tree rule needs none; with fixes the refusal text gives the one command (D3.7) | Add the subcommand |
| 4 | The staging-ancestor precondition and the `staging_has_unmerged_fixes` token | D2.2 | Replaced by the merge-tree test, which checks the thing that matters (the tree) | Swap one line in `check` |
| 5 | Tokens `wrong_remote`, `merge_commit_off`, `review_required`, `merge_unconfirmed`, `branch_moved`, and `no_pr_checks` plus `checks_failed` as two | D2.5 | `<R>` comes from the URL of `origin` and every call names it; gh itself refuses a merge type or review rule; running the command is the owner's choice of commit; the verify checks the merge. `no_new_tree`, `version_mismatch` and `version_already_tagged` are not cut: they are kept as `already_on_staging` and one `version_not_ready` (D3.2) | Add the line to `check` and a test |
| 6 | The lookup by newest promotion merge on the staging history, the `promo=<n>` marker, the `parent-link` comment, the search chain and the local journal | D1.2, D3.2, D3.4 | The parent holds `X`; one list call finds it | Reintroduce one at a time |
| 7 | Verify steps `M^1 == T`, `M^3` absent and "staging is `M`" | D2.5 step 10 | `M^2 == X` and `tree(M) == tree(X)` already show the merge did what was meant | Add the three comparisons |
| 8 | `file-tests.sh select` and `status`, the duplicate report and the `orphan` auto-repair | D3.4 | `rows` prints what it did; duplicates need two racing sessions; a person attaches an orphan | Add a subcommand each |
| 9 | Per-row `comment_id` and `result_sha256`, the RESULT-versus-status compare, `row_changed`, the `not_applicable` field and its S9 rule, recompute inside `check`, the `scorecard_version` token, exit code 2, `author_untrusted` | D8.2, D8.4 | The record is written by this skill's own script under the parent's login; editing evidence after it needs write access and the same login (a stated limit); the owner reads the printed record; a stranger's comment is already ignored (D6.2); one comparison of the record comment's `updated_at` with its `created_at` (D9.2) replaces the per-row hashes, because `check` reads only the record, so an edit of a row comment after `post` changes nothing `release` sees and an edit of the record itself is refused | Add the fields to the record and the comparison to `check` |
| 10 | The three verdict words and their evaluation order | D5.3 | PASS or NOT_PASS with one reason per cause carries the same information | Map reasons to words in `build` |
| 11 | The waiver cap of 2 and its counting rules | D5.4 | A waived row counts 0, so the 90 already limits waivers to two `yes` rows in the full tier and one in the light tier (D6.3) | Add a count check in `build` |
| 12 | 14 of the 30 catalogue rows (16 remain): MR U4 into U1; MR Q1 and MR Q2 (CI runs the same suite, lint and sync checks, `test.yml`); MR Q3 and MR Q4 into B1; MR Q5 kept as its own `hard` row C1; MR Q6 as a guard in `result`; MR S2, MR S5 and MR S9 into S1; MR S3 (routing surfaces) is covered by the routing-table tests in `tests/core`, which the CI suite runs, and is not merged into S1; MR S4, MR S7 and MR S8 deferred; MR A5 (interrupted install) and MR A8 (hostile hook input) deferred. | section 4 | Duplicates of CI; merged; or `no` or path-triggered rows with no defect history, written as first drafts | Add the row to `templates/catalogue.md` (data; the tests read it) |
| 13 | Evidence form checks `criteria n/N`, an exit code per command, `where`, `runner` | D4.2 | The session ticks boxes as it goes; the printed record shows the evidence | Add the checks to `result` |
| 14 | The model adding rows, and the code path for owner extras | D4.3 | An extra is one hand-made sub-issue; `build` counts every sub-issue | Add `--extra` to `rows` |
| 15 | The blocked-by link from a failed row to its bug, the `candidate #<parent>` line in fix PR bodies and the "foreign merge" concept | D3.5, D6.1 | The session runs rows, so no worker claims a failed one; a foreign merge only moves the head and the `every` rows rerun | Add the `gh issue edit --add-blocked-by` call |
| 16 | Head-bound special rows (Q5, Q6 as rows), the no-effect list, the Coder-row exception to the rerun rule, the `coder_pin` field | D6.2, D4.2 | The `every` rows rerun anyway and evidence names its head | Add the exception to D6.4 |
| 17 | Record fields `tree`, `selected_by`, `hard_failures`, `known_issues`, `coder_template`, per-fix `rows_rerun` | D8.2 | Derivable from the commit and the rows | Add the field |
| 18 | The Coder table of six changes as a design item | section 7 | The Coder repo is another piece; five lines state what the pin needs | Copy MR section 7 into the Coder issue |
| 19 | The `install-run.sh` fourth script; the 12-row negative-case list | D1.5, D8.6 | Not yet needed (question 4); eight cases kept (section 13) | Add the script after a candidate shows the hazards rebuilt by hand |
| 20 | A round of fixes counted as one rerun cycle (distinct heads tested less one; stop after 3 rounds); this became 3 merged fix PRs | D6.3 | Counting merged fix PRs needs no bookkeeping of heads; the session asks the owner after the third merge (D6.4). Several PRs merged together count as several | Count rounds instead of merges |
| 21 | Record fields `schema`, `tier`, `promotion_pr`, `parent_issue`, `source_commit` | D8.2 | Derivable from the parent issue (its marker holds `X`, its number is the issue number, the tier follows from the rows) or from the commit (the promotion merge names the PR and has `X` as its second parent); the scorecard version is `scorecard` | Add the field to the record and to `build` |

Everything MR section 11 already cut stays cut (a state file, candidate tags, a time estimate per tier, a second runner, hand-test guides D and E).

## 16. Assumed answers to the 12 open questions (the owner may flip any)

| # | Question (MR section 12) | Assumed answer | If the owner flips it |
|---|---|---|---|
| 1 | Where do the version bump and changelog land? | On development, before promotion | After the tests: a prep PR into staging; the tested tree is no longer the shipped tree and `check` needs a "prep paths only" rule |
| 2 | Approvals on the staging ruleset? | Answered by the owner 10 Dec: the same as development's ruleset (one approving review, code-owner review, admins may bypass by pull request). The skill never approves its own PR and never types `--admin`, so a promotion or fix PR waits for a reviewer or the owner (D3.3) | No required approval: the skill could merge its own PRs unattended, but nothing reviews a promotion or a fix |
| 3 | Merge pause? | None; the bookmark branch only | A notice: one line in the promotion PR body, no code; a mechanical pause is a new design |
| 4 | A fourth script `install-run.sh`? | Not yet | Yes: a 12th file and a 4th script, repeatable install runs |
| 5 | When does issue 429 close? | After the negative cases and one scratch rehearsal, through `/sc:closeout` | At PR merge: delivered at once, but the gate never ran; after the first real PASS: 429 stays open for weeks |
| 6 | Pass mark 90, waiver cap, may a failed `no` row block? | The recommendation was a pass mark of 90 and a cap of 2 waivers. With 90 the full tier allows two waived `yes` rows (36 of 40 is exactly 90.0) and the light tier one (29 of 31; two give 27 of 31, 87.1), so no separate cap is coded and the light tier is stricter than the recommendation (a departure; the owner may flip it, see the last column). If two `yes` rows cannot run in the light tier (for example S1 and B1) the verdict is NOT_PASS and the owner decides NO-GO or fixes the cause. A failed `no` row never blocks; a `no` row with no result does. A red CI cannot be waived (C1 is `hard`, the owner's answer of 10 Dec) | 85: three waived `yes` rows pass in the full tier (34 of 40 is 85.0) and two in the light tier; 95: one waived `yes` row fits only in the full tier (38 of 40 is 95.0); 80: every `yes` row can be waived in both tiers; failed `no` rows block: `no` becomes `yes` and the value is dropped |
| 7 | Who runs the Coder pin dispatch and merges its PR? | The skill prints the commands; a person runs them and merges | The skill runs the dispatch: faster, but it holds a Coder-repo token |
| 8 | Who reviews the flow-back PR into development? | The owner's bypass by hand (no second person exists); a reviewer may merge instead. This holds for any pull request into staging too (D3.3) | Require a named second person: a one-agent run waits until one reviews |
| 9 | Coder rows before the template exists? | Stand-in evidence, no waiver | Block until the template exists: nothing ships before the Coder item lands |
| 10 | Tier signals and the 50-commit trigger? | Keep both (judgment) | Fewer signals or a higher number: more light runs, a risky area may be skipped |
| 11 | Human rows that agents could claim? | Accept the stated limit | A Project field or label: a mechanical block, but a change to the claim rules |
| 12 | Rehearsal before the first real promotion? | Yes | No: the first real promotion is the rehearsal and 429 stays open until one runs |

## 17. Not checked (UNVERIFIED)

- That `gh issue create --type Test --parent <P>` links the issue end to end (only the help text of gh 2.103.0 was read); that a claimed worker can run a row; that `/sc:issue --claim` can start from staging. The rehearsal (P6) must show all three.
- That `/sc:pr-submit` accepts the staging role as `--base`, and that it never merges by itself.
- That git 2.38 or newer is on every machine that runs the skill (2.47.3 here).
- That the staging ruleset lets the script create and delete a `promote-*` branch; that `reviewDecision` reads `APPROVED` once the code-owner review is met (D3.3 step 4).
- That `gh issue list` reads the repository's issues and not the search index, so a parent created a second ago is visible (D4.2).
- That `gh api user -q .login` works with the token the agents use, and that a comment's `updated_at` stays equal to its `created_at` unless the comment is edited (D4.2, D9.2).
- That `gh api repos/<R>/issues/<P>/sub_issues` lists a parent's sub-issues, and the fallback `gh issue view <P> --repo <R> --json subIssues` does too (D4.3; not provable offline).
- That a closing keyword in a pull request body acts only when the pull request merges into the default branch, so a fix merged into staging does not close its bug issue (section 7).
- The numbers 90, 50 commits and 3 fix pull requests (judgment; MR section 0).
- Every Coder-repo fact of section 8 and the sc-issue-protocol line numbers behind D4.1 (from the brainstorm, not re-read here).
- How S1 reads the installed commit in a workspace; every `how` cell of the A rows is a first draft until run once.

## 18. Scoring compared with other IronClaude skills

Read 10 Dec; every file and line is in `review/scoring-digest.md`. Skill-eval has no score or grade definition in the repo or in `~/.claude` (searched, nothing of that name exists), so it is not compared; the nearest scoring code is `sc-cli-eval` (row 6).

| Skill (where) | What it scores or grades | What we take | What we do not, and why |
|---|---|---|---|
| sc-adversarial (`refs/scoring-protocol.md:13-19,156,172-173`) | Variants: five weighted metrics (0.30, 0.25, 0.15, 0.15, 0.15) plus 30 binary criteria, 50 and 50; a floor makes a weak variant ineligible | A floor no average can lift (our `hard` rows); claim, evidence, verdict per item (the evidence comment); no evidence counts as not met (MISSING counts 0) | Its tie-break ladder: a pass mark has no ties. Its weights rank variants; we only need pass or not |
| sc-reflect (`agents/reflect-reviewer.md:119-121`, `refs/deviation-taxonomy.md:84,90`) | Four fixed deviation classes with a fixed precedence; findings graded Blocking (changes a decision, a missing deliverable, a safety problem), Medium or Note; PASS or FAIL; at most 2 fix cycles | Binary verdict decided by blocking items only; a Regression always escalates (our `hard` failure always NOT_PASS); Medium and Note never fail (a failed `no` row is a known issue) | Grading at run time: our grade is the `blocks` column, fixed before the run, so nobody downgrades a failure mid-run. The cap: ours is 3 merged fixes then the owner decides (judgment, UNVERIFIED), because each fix waits on a person's approval and a test fix is not a review round |
| sc-troubleshoot (`refs/escalation-rubric.md:20`, `agents/confidence-calibrator.md:158`, `refs/hardening-output-contract.md:50,70`) | Hypothesis cards on six dimensions; confidence is the minimum of the mean and two caps, so one zero cannot hide in an average; missing evidence scores 0; a waiver without a rationale is invalid | Gates before the average (hard, yes, no rules are read before the score); missing is 0; **a waiver needs a reason** | Its min-gate arithmetic (our gates are plain rows, easier to read). Its rule that a waiver can never give a pass: the brief and issue 429 let the owner waive one blocking row and still pass, and the record lists each waiver with its reason |
| sc-spec-panel-stoprule (`refs/rubric.md:1-12`, `scripts/stoprule.py:1162-1191`) | Frozen B1 to B3 rubric decides blocking; a script computes the verdict; unconfirmed or unfinished means FAIL, never PASS; cap 3 reviews | The script computes the verdict, nobody types it (`build`; `check` refuses an edited record); silence never passes (MISSING); a frozen rubric (the table, `scorecard: v1`, a change bumps the version) | A blind grader and a tamper seal: our evidence is exit codes and run ids, not opinions, and the owner reads the record before saying go |
| Output-style grading rule (`output-styles/pragmatic.md:241-243`) | Blocking only when a finding changes a decision, a deliverable is missing or a safety problem; Medium and Note never fail; unknown is not no; at most 2 fix cycles | The shape of the verdict: hard failures block, failed advisory rows are listed and never block, a row with no result is never read as a pass | Run-time grading by consequence (see sc-reflect) |
| sc-cli-eval (`refs/eval-contracts.md:37`, `SKILL.md:170`) | Per eval status; skipped is not pass; a failure is never a silent pass | Our SKIP counts as MISSING, not PASS | Its eight statuses; we need PASS, FAIL, SKIP |

Where this design differs on purpose: (1) Only sc-adversarial uses weights, and it ranks; the others use fixed rubrics with no numeric pass mark. Our `blocks` column is the fixed rubric and decides first; with every `hard` row passed and every `yes` row passed or waived, the score is 100 minus the share of weight held by the waived and failed advisory rows, so the 90 only limits how many of those a PASS can carry (D6.3). It stays because issue 429 asks for a weighted scorecard with a minimum score; the 90 is judgment (UNVERIFIED) and no other skill has a number to copy. (2) No skill caps waivers; our pass mark does (D6.3). (3) The one change this comparison made: a `WAIVE` with no reason text is ignored (D6.3). Everything else already agrees: hard rows before the score (D6.3), evidence per row (D6.1), a waiver bound to one head with its reason in the record (D6.4, D9.1), verdict computed by `build` (D6.3).

