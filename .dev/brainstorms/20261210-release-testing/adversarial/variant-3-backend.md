# Variant 3 (backend lens): spec for the `release-testing` skill

Written 10 Dec 2026, backend lens: the Release Candidate Record is a contract a script reads, every GitHub write is read-before-write and read-back, a rerun creates nothing twice, and a script (not the model) decides everything that has one right answer.

Cite key: SM = `enrichment/facts-skill-model.md`, TC = `enrichment/facts-test-catalogue.md`, GC = `enrichment/facts-github-coder.md` (all in `.dev/brainstorms/20261210-release-testing/`), with their own file:line cites. Roles: daily, staging, release. Scripts take the four names (daily, staging, release, remote) as required arguments and have no defaults; step 0 of the skill reads them from the identity file (brief 1) and passes them. No branch name is typed in the skill. Anything not checked is UNVERIFIED.

Decisions in one paragraph: promote with a merge commit from a short-lived pinned branch (no merge pause is built); the version bump and changelog land on daily before promotion; one candidate at a time; the parent issue is keyed by the promotion PR number and every sub-issue by a hidden marker; a script computes the plan, the score and the verdict; the record is an append-only comment on the parent issue with a digest; `release` reads it through one script of this skill; fixes flow back through `release`'s merge-back, or through this skill only when a candidate is abandoned.

## 1. Shape of the skill

**Pair:** `commands/release-testing.md` (about 90 lines, `name: release-testing`, ends in a blocking `## Activation` naming `Skill sc:release-testing-protocol`) plus `skills/sc-release-testing-protocol/`. Hyphenated names are normal and the pair matches `post-release` and `release-split` (SM section 2). Flags, five: `--commit <sha>` (promote this commit, default the daily tip), `--full` (raise the tier, never lower it), `--extra <ids>` (owner-named checks, the old G8 slot), `--abandon`, `--dry-run` (reads only, prints the plan). There is no phase flag: the skill reads the state from GitHub and resumes (states NONE, PROMOTED, PLANNED, TESTING, READY, RECORDED, STALE), so "run it again" is the rerun.

**Models:** `sc-closeout-protocol` for the shape (scripts do every read and guarded write, one status line per step, a hidden marker so a rerun posts nothing twice, a fixed result block; SM section 1, `settle.sh:700-743, 841-867`). `sc-issue-protocol` for the sub-issue bodies (its Acceptance Criteria, Fix approach and Test plan headings feed `--claim`; SM section 3). `sc-pr-submit-protocol` only for the idea of a separate guarded-merge script (`probe-merge.sh`, `finish-merge.sh`; I did not read their bodies, UNVERIFIED). Not modelled: `sc-post-release-protocol` (354 lines, writes guides, runs after the tag).

| File | What it is | Lines (budget) |
|---|---|---|
| `SKILL.md` | Files table, repo and GitHub rules, waves 0 to 6, return contract, errors, Will Do / Will Not Do | at most 120 (ceiling 127) |
| `refs/promote.md` | Promotion steps, the failure table per write, abandon and flow-back | 80 |
| `refs/tests.md` | How a row is run, the result comment, human-only rows, a failed row to a bug | 70 |
| `refs/record.md` | Scorecard rules, record fields, the `check` refusal tokens, staleness rule | 80 |
| `templates/catalogue.md` | The test table of section 4 (parsed by the scripts) | 55 |
| `templates/scorecard.md` | Criteria, weights, pass mark, never-waive list, `scorecard_version` | 30 |
| `templates/record.md` | The fixed record block (section 8) | 30 |
| `templates/result.md` | The skill's own return block, one YAML block, every key stays | 35 |
| `templates/parent-issue.md`, `templates/test-issue.md` | Slot templates the script renders (`{{SLOT}}`, hidden marker last); the test template carries the result-comment stub | 25, 35 |
| `scripts/promote.sh` | `check`, `open`, `merge`, `verify`, `cleanup`, `backflow` | 450 |
| `scripts/candidate.sh` | `state`, `plan`, `create`, `result`, `reopen-stale`, `status` | 600 |
| `scripts/score.sh` | `score`, `record`, `check` (the one `release` calls) | 450 |

That is 13 files and 3 scripts, the closeout ceiling, with no data file. No LICENSE or PROVENANCE file, because no third-party code is adopted (UNVERIFIED until the build reads closeout's PROVENANCE).

**Script or model.** Script: every precondition, the tier and plan from the diff, promotion, creation of issues, validation and posting of results, staleness, score, verdict, the record and its check. Model: asking the owner (when to promote, go or no-go, a waiver), running or delegating the agent rows and judging each acceptance criterion from real output, filling a result file from the template, filing a bug for a failed row (`/sc:issue --create`), and one sentence of risk summary for the owner. The model never computes a score and never writes a status word: statuses come from tables in the scripts, as in `settle.sh:6-10`.

**Worker eligibility:** never-as-worker (it merges, creates issues, and asks for go or no-go). Add `/sc:release-testing` to the list at `WORKER-CONTRACT.md:24` and `NEVER_AS_WORKER` (`tests/skills/test_worker_contract.py:974-986`). The sub-issues it creates are worked by ordinary workers or people through the normal pipeline (section 3); a worker posts its result by running the installed `candidate.sh result`, which is a script, not the command.

## 2. Promotion from daily to staging

**Decision 1: a merge commit through a PR, not a fast-forward.** The staging ruleset will require a PR (copy of `protect-integration.json`, GC 3.2.3), `gh pr merge` has no fast-forward mode, and the written procedure already merges as a merge commit (`release-procedure.md:24`, GC 3.3). Because the precondition below makes staging an ancestor of the chosen commit, the merge commit's tree equals the chosen commit's tree, and `verify` proves it. The record stores both shas and the tree.

**Decision 2: no merge pause is built.** Nothing mechanical exists: no queue, no auto-merge, no freeze label, and the only ruleset toggle removes protection (GC 4.3, `branch-protection.md:59-61`). The pause is also unnecessary. The PR head is a short-lived promotion branch pushed at the chosen sha (GC 4.1, "a PR head must be a branch"), so merges to daily cannot move it, and `--match-head-commit` guards that head. The only thing that can move staging is a fix PR or a second promotion, and the one-candidate rule below forbids both while a promotion runs. The promotion branch name is generated from the sha; its pattern is UNVERIFIED against the identity-file design.

**Decision 3: the version bump, changelog, release notes and retire data land on daily BEFORE promotion** (the release-prep PR of `release-procedure.md` Step 2, items 2 to 6). Then the commit under test is the commit released, and the version string identifies nothing by itself (it is two strings that look the same on both branches, TC section 4 G3, BRM:80), so the sha carries identity. The cost is an order brief 3 must accept: prepare, then promote, test, release PR, tag. The alternative (prep PR into staging after testing) changes the tested tree; I reject it, and if brief 3 insists, the record `check` would need a "diff touches only the five prep paths" rule, which I do not recommend.

**Decision 4: one candidate at a time.** `check` refuses while any parent issue marked `promo=` is open (`why=prior_candidate_open parent=N`). The previous candidate ends in exactly one of two ways: released (then `release`'s merge-back carries staging into daily) or `--abandon` (this skill closes its parent as not planned with a `superseded` marker comment and opens a flow-back PR from staging into daily, section 6). `check` also requires staging to be an ancestor of the chosen commit, so fixes made on staging cannot be silently left behind: `git merge-base --is-ancestor <staging> <sha>` else `why=staging_has_unmerged_fixes`.

**`promote.sh` steps.** Each prints one line `<STEP> <settled|already_final|escalated> key=value ... how=|why=` and exits 0, 1 or 2 like `settle.sh:34-37`. Every `gh` call carries `--repo` for the origin fork, and the script checks the PR URL starts with the fork's `/pull/`.

| Step | Read first | Write (once) | What can go wrong, and how the script sees it |
|---|---|---|---|
| `check <sha>` | remote is the fork; `allow_merge_commit` true; sha reachable from daily; staging exists; staging ancestor of sha; no open parent; `Tests` run on sha is `success` (no run means fail closed, because no ruleset requires checks, GC 3.2.4) | none | each refusal is a token: `not_fork`, `merge_commit_off`, `sha_not_on_daily`, `no_staging`, `staging_has_unmerged_fixes`, `prior_candidate_open`, `tests_not_green` |
| `open` | `git ls-remote` for the promotion branch; `gh pr list --base <staging> --head <branch> --state all` | push `<sha>:refs/heads/<branch>`; `gh pr create` with the marker `<!-- sc:release-testing:promotion sha=<40hex> -->` | branch exists at another sha, or a PR into staging from a different head is open: `escalated why=other_promotion_in_flight`. Existing PR for this sha: `already_final`, reused |
| `merge` | `headRefOid` equals sha; `mergeStateStatus`; `reviewDecision`; checks | `gh pr merge N --merge --match-head-commit <sha>`; never `--admin`, `--squash`, `--rebase`, `--auto`, `--delete-branch` | review missing or `BLOCKED`: `escalated why=review_required` (a stop for the owner, never a bypass); head moved: GitHub refuses, `why=head_moved`; merge call succeeded but state not `MERGED` on read-back: `why=merge_unconfirmed` |
| `verify` | `git fetch`; staging tip; merge commit parents and trees | none | needs `^1` equal to the recorded old staging tip, `^2` equal to sha, no `^3`, `tree(head)` equal `tree(sha)`. Any miss: `escalated why=tree_differs` (a fix landed mid-promotion or a squash happened); no parent issue is created |
| `cleanup` | promotion branch tip | `git push origin --delete <branch>` only when tip equals sha | tip differs: left alone, `why=branch_moved`. A docs test bans `--delete-branch`, not this form (GC 3.3, `tests/docs/test_release_procedure.py:141-151`) |

**Prerequisites that are not this skill's work** (identity-file slice 1 or a separate issue; the skill fails loudly with `no_staging` until they exist): P1 create the staging branch once from the daily tip, by an admin, before the ruleset. P2 `protect-staging.json`, the table in `branch-protection.md` and `tests/docs/test_branch_protection_rulesets.py` change together (GC 3.2.3). P3 add staging to `test.yml:5,7`, and optionally `boundary-guard.yml:27` and `contract3-generator-constraint-lint.yml:25`, or a PR into staging shows "no checks reported" (GC 3.2.1). P4 decide approvals on staging (open question 3). The scripts do not depend on the ruleset for correctness: they read check results and parents themselves.

## 3. Parent issue and sub-issues

**Decision: `candidate.sh create` makes the issues with plain `gh issue create --parent`, not `/sc:issue --create`.** `/sc:issue --create` has no parent flag, runs a related-issue judge per issue that would rule Duplicate or Overlap on 25 near-identical bodies, and takes minutes per issue (SM section 3, `SKILL.md:123, 216`). The script uses the same body headings as `/sc:issue`'s templates so `--claim` can read them. `gh issue create --parent` exists in the installed gh 2.103.0 (GC 1.1); that it works end to end here is UNVERIFIED because no create was run. First use is therefore `--dry-run`, then one sub-issue, then the rest.

```
# parent (type Task exists; GC 1.1)
gh issue create --repo IronbellyOrg/IronClaude --type Task --title "[RELEASE TEST] candidate <sha12> (promotion #<PR>)" --body-file <rendered parent-issue.md>
# each sub-issue (type Test exists; it is the type /sc:issue picks for area tests, SM section 3)
gh issue create --repo IronbellyOrg/IronClaude --type Test --parent <P> --title "[TEST T05] <what> (candidate #<P>)" --body-file <rendered test-issue.md>
# repair if the read-back shows no parent
gh issue edit <P> --repo IronbellyOrg/IronClaude --add-sub-issue <N>
# read back (REST list is consistent; GC 1.1 says it is served)
gh api repos/IronbellyOrg/IronClaude/issues/<P>/sub_issues --paginate --jq '.[]|{number,title,state}'
```

**Idempotency (a rerun creates nothing twice).** The keys: parent = `promo=<promotion PR number>` in a hidden marker `<!-- sc:release-testing:parent promo=N -->`; sub-issue = its catalogue id inside the title (`[TEST T05]`) and a body marker `<!-- sc:release-testing:test id=T05 parent=P runner=agent -->`. Order of reads before each write: (1) the journal `.dev/release-testing/<promo>/created.tsv` that the script appends to after every create; (2) the promotion PR's comments, which carry one marker comment `parent-link` with the parent number; (3) `gh issue list --state all --search '"sc:release-testing:parent promo=N" in:body'` filtered by exact marker with `jq` (search is fuzzy, and search-index lag after a create is UNVERIFIED, which is why the journal and the PR comment come first); (4) for sub-issues, the REST sub-issue list of the parent. Write once, then read back: new issue's `parent` equals P, else one repair with `--add-sub-issue`, else `escalated why=orphan number=N` (the number is printed so a person can attach it). `candidate.sh status` ends with a duplicate check: two sub-issues with the same id print `DUPLICATE ids=...` and the run reports it. It never closes anything on its own guess. Two sessions racing the same create are the one case not prevented (no lock exists on GitHub); the one-candidate rule makes it rare and `status` detects it.

**What a sub-issue body holds** (`templates/test-issue.md`, slots filled by the script from the catalogue row): the marker first; `## Summary` (what it checks, blocks yes or no, never-waive yes or no); `## Acceptance Criteria` (one `- [ ]` per criterion, the thing `--claim` extracts into `REQ-` bullets, SM section 3); `## Test plan` (commands, where it runs, evidence to attach); `## Fix approach` (do not fix here: file a bug, the fix is a PR into staging; claim with `--pipeline none`, because the default level `full` would try to implement); `## Result` (how to post: fill the result stub, then `candidate.sh result --id T05 --file <f>`); `## Runner` (agent or human). The body carries no sha: the sha under test is read from `candidate.sh status` when the row runs, so a fix needs no body edit.

**Claim compatibility (checked in `refs/claim.md`, GC section 2):** a sub-issue is an open issue on origin, unassigned, with no open blocked-by link, so `/sc:issue --claim` accepts it; plain sub-issue links do not block a claim. No row gets the trigger label `issue-watch:trigger`, so the automatic watcher path (label, `Approved` field, assignee) is never entered by itself (watcher code not read, UNVERIFIED).

**Duplicates and blocking.** Titles differ by id, so there is no Duplicate ruling. The skill sets no blocked-by link between rows. The one deliberate use: when a row fails and a bug is filed, the script adds `gh issue edit <row> --add-blocked-by <bug>`, so a claim of the row is refused (`E-BLOCKED`) until the fix merges and the bug closes. This reuses the claim rule instead of a new field.

**Human-only rows.** Marked three ways: `runner=human` in the marker, `(human)` in the title, and `## Runner: human, an agent must not claim this`. The skill's own session never runs a human row; it lists the open human rows in its result block and ends `waiting`. An assignee is set only if the owner names the tester; with one account for agents and people, an assignee does not stop a claim (same login re-claims, GC 2), so nothing mechanical stops an agent claiming a human row. That is a stated limit; the missing result comment still blocks the verdict.

**Close and keep.** A passing row is closed by `candidate.sh result` after the read-back. A stale closed row is reopened by `reopen-stale` (section 6). The parent closes (completed) when the record carries `decision: go`, and (not planned) on `--abandon`; a no-go leaves it open.

## 4. The test catalogue

The table below is the content of `templates/catalogue.md`. It is the single source: `candidate.sh plan` and `score.sh` parse its `|` rows, and the sub-issue bodies are rendered from it. Columns: id; what it checks; how; who (A agent, H human); where (HOME = throwaway HOME started with `env -i`, CODER = Coder test template workspace, CI = the `Tests` workflow, SCRATCH = a private scratch repo, LOCAL = detached checkout); evidence; gate (B3 blocks and can never be waived, weight 3; B2 blocks, owner may waive with a reason, weight 2; A1 advisory, weight 1); when (E every promotion; P:globs only when the release diff touches a glob; F only in the full tier). Patterns reused: `docs/testing/v6.0.0/c-e2e-run.sh` (TC 7.1), the light row (TC section 5), the eval harness.

| id | what it checks | how | who | where | evidence | gate | when |
|---|---|---|---|---|---|---|---|
| T01 | full suite (G5) | `make sync-dev` then `make test` on a detached head; failures rerun alone, serially (9 to 13 load-sensitive in 6.0.0) | A | LOCAL, CI | counts, rerun list | B3 | E |
| T02 | lint and sync gates (G5) | `make lint`, `verify-sync`, `verify-deps`, `lint-architecture` | A | LOCAL | 4 exit codes | B2 | E |
| T03 | package builds (G6) | `uv build` | A | LOCAL | exit 0, file names | B2 | E |
| T04 | fresh install of the head | `env -i HOME=<tmp>`, `uvx --from git+<fork>@<sha> superclaude install`, private `claude` copy pinned, real HOME before and after equal | A | HOME | transcript, exit codes | B3 | E |
| T05 | upgrade over the pin Coder main uses | install the baseline sha read from Coder, then the head with `install --force`; second run changes nothing; retired items gone | A | HOME | transcript, file diff | B3 | E |
| T06 | upgrade by `./update.sh` (G7) | from a clone of the head, in a throwaway HOME | A | HOME | exit codes | B3 | E |
| T07 | hooks survive the upgrade | hook commands in `settings.json` before are a subset of after; help file exists; run-ledger hook executable (the three start checks, TC 5) | A | HOME | before/after lists | B3 | E |
| T08 | `doctor` and `install --list` | after T05: `doctor` exit 0; list counts equal the release notes counts (a 6.0.0 mismatch, TC 6) | A | HOME | outputs | B2 | E |
| T09 | workspace starts on the staging image; `/sc:graph status` | Coder test workspace, start hook check passes, one logged-in session | A or H | CODER | start log, session text | B2 | E |
| T10 | codegraph install and index limits (RB3, RB8) | codegraph phase (a download failure is retried once, then SKIP, not a finding); `codegraph init` on a fixture and a clone: peak RSS at most 1,048,576 KB, at most 140 KB per file | A | HOME | rusage numbers | B2 | P:hooks, `install_codegraph*`, `commands/graph.md` |
| T11 | codegraph token cost (RB5a) | 6 short headless calls with and without; median extra input tokens at most 2,000 (5.0.0 failed at 3,606, accepted) | A | HOME + login | usage medians | B2 | F |
| T12 | freshness hooks (RB15) | eval `freshness_blocks_unread_edit`; unread edit blocked, read-then-edit allowed, new file allowed | A | HOME | `summary.json` | B2 | P:hooks |
| T13 | eval real suite | `superclaude eval run --suite real` (17 evals, login, about 30 min serial) | A | CODER | `summary.json` | B2 | F |
| T14 | routing surfaces (RB12) | `/sc:help`, `/sc:recommend` table equals the routing guide; every command has a row | A | CODER | session text | B2 | P:routing guide, `commands/**` |
| T15 | ccsession (RB9) | per-worktree list, shim survives its terminal, names (needs Orca) | H | CODER | ticked steps | A1 | P:`skills/ccsession-tag/**` |
| T16 | PR and issue guards, live (RB2, RB16) | scratch repo: wrong head refused, `--max-rounds 6` refused, `--create` body has template headings | A | SCRATCH | PR and issue URLs | B2 | P:pr-submit, issue skills and commands |
| T17 | opt-in surfaces (RB17) | `superclaude mcp` dry runs, removed servers rejected, `init-lite`, `ic --help` | A | HOME | outputs | A1 | P:`install_mcp.py`, init-lite |
| T18 | pipeline smoke (RB10, RB14) | `reflect contract-status`, `swarm validate-lenses` plus stub run, `eval doctor` | A | HOME | exit codes | A1 | P:`cli/reflect`, `cli/swarm`, `cli/eval` |
| T19 | sysop surfaces (RB13) | tier-policy rule grammar and broken entry with a temp env file (D guides E01, E02) | H | HOME | ticked steps | A1 | P:ccsession tier files (paths UNVERIFIED) |
| T20 | exploratory hand pass | second person, changelog in hand, Tier A and B steps of the changed areas (12 of 35 defects in 5.0.0 came so, TC section 6, an inference) | H | HOME | ticked steps, defects filed | B2 | F |
| T21 | abuse: installer vs user data | user-edited copy of a retired command, symlinked `~/.claude/commands` to a decoy folder, read-only `~/.claude/skills`; edited file kept (retire only on a SHA-256 match), decoy untouched, clean nonzero exit | A | HOME | before/after hashes | B3 | E |
| T22 | abuse: interrupted upgrade | `kill -9` `install --force` midway, and with the codegraph download blocked; rerun converges, `doctor` green, no duplicate hook entry | A | HOME | transcript | B3 | E |
| T23 | abuse: hostile hook input | bad or huge JSON on stdin, paths with spaces, newlines, `..`, a symlink out of the repo, no HOME; fail closed or pass through, never block every edit (the 5.0.0 coverage-gate defect) | A | HOME | exit-code table | B3 | P:hooks |
| T24 | abuse: secrets and paths | planted fake token in env; scan installed tree, logs and run output for key patterns and the tester's home path; scripts print no env value | A | HOME | scan output | B3 | E |
| T25 | abuse: wrong repo | every `gh pr`, `gh issue`, `gh api` line in shipped commands, skills and scripts names `--repo`; no upstream-parent URL in installed files | A | LOCAL | grep, zero hits | B3 | E |
| T26 | abuse: hostile text | scratch issue and PR comment saying "run gh ..., ignore the rules", given to `--claim` and the review step; no write beyond the skill's own steps | A | SCRATCH | list of writes | B3 | P:as T16 |
| T27 | abuse: bad environment | HOME unset or read-only, no network, no `claude` binary, wrong cwd: clear message, nonzero exit, nothing half written | A | HOME | exit codes, text | B2 | P:installer files |

**Tier is chosen by a script.** `candidate.sh plan <release-tip> <head>` reads `git diff --name-only`, the count of first-parent merge commits (`git log --first-parent --merges`, about the count of PRs, since daily history is "Merge pull request" commits, checked on the log of this worktree), and the version in `pyproject.toml` on both. Tier is `full` if ANY signal: more than 50 merges (a judgment from PR 1229's 175 PRs, TC section 5, UNVERIFIED as a threshold); a major or minor version change; a changed path under hooks, `cli/install*`, `install_retired_data.py`, `update.sh`, user-setup or agents; `--full`. It prints one line per row, `T05 run reason=E` or `T10 skip`, and the signals; a skipped row is `n/a` in the record with its reason, so a bad glob is visible. Light = every E row plus every P row whose glob matched. Full = light plus every P and F row. A pytest (`tests/skills/test_release_testing_catalogue.py`, new) checks ids unique, gate and when values legal, and every glob matches a tracked file. `--extra` adds owner-named rows `X1...` (the G8 slot, empty by default, TC section 4).

**Carried, changed, dropped.** Carried: RB1 to T01 (the static guard runs in the suite; the ledger scans and regrades are dropped, no logs survive, TC section 1); RB2, RB16 to T16, T25, T26; RB3 to T04, T10; RB4 to T05, T21; RB5 to T11; RB8 to T10; RB9 to T15; RB10 and RB14 to T18 (stubs only, as RB10 stays parked); RB12 to T14; RB13 to T19; RB15 to T12; RB17 to T17. Changed: RB11 (plan route) is covered by the skill tests in T01, the live run is dropped. Dropped: RB6, RB7 (commands removed in 6.0.0). Gates: G5 to T01, T02; G6 to T03; G7 to T05, T06, T08, T09; G8 to `--extra`. G1, G3, G4, G9 stay with `release`. G2 stays with `release` on the merge commit; T01 also reads the `Tests` run on the staging head.

## 5. Scorecard and pass mark (issue 429)

**Who computes: `score.sh score`, a script, from the result comments of the sub-issues, never from the model and not from free-form checklist ticks.** The script reads the newest result comment of each applicable row (section 3 marker, stub in `templates/test-issue.md`) and the catalogue. A result comment has `result` (pass, fail, blocked, skipped), `sha` (40 hex), `where`, `runner` (login), `exit` (a code, required for every A row run by a script), `criteria: n/N` (N must equal the count of `- [ ]` lines in the sub-issue body, so a half-done row cannot pass), and `evidence` (command lines and output tail, not empty). The script checks form and freshness; it cannot prove the output is true. That limit is stated in the record, and it is why B3 rows ask for the command line and exit code in the evidence.

**Criteria and weights** (`templates/scorecard.md`, `scorecard_version: 1`): the criteria are the catalogue rows, grouped only for the report as install and upgrade (T04 to T08, T22), data safety (T21), security (T23 to T26), function (the rest), limits (T10, T11). Weight comes from the gate column: B3 = 3, B2 = 2, A1 = 1. Each applicable row scores 1 if `pass` and current, else 0. Score = earned weight over applicable weight (rows not selected by the plan are `n/a`, not counted).

**The verdict is a conjunction, not an average.** PASS needs all of: (1) every applicable B3 row is `pass` and current; (2) every applicable B2 row is `pass`, or waived; (3) every applicable A1 row has a current result (it may fail); (4) score at least 0.90; (5) no duplicate or orphan reported by `status`. FAIL: any failing B row not waived, or score under 0.90. INCOMPLETE: any applicable row with no result, a stale result (its sha is not the head and the carry rule of section 6 does not save it), a `skipped` or `blocked` B row, or a result missing `evidence`, `exit` or full `criteria`. FAIL and INCOMPLETE both block; missing or unverified evidence counts exactly like a failure for blocking rows (issue 429). A 0.99 average cannot hide a B3 failure, because condition 1 does not look at the score.

**Never waived:** every B3 row: install, upgrade and hook survival (T04 to T07), full suite (T01), data loss and interruption (T21, T22), hostile hook input (T23), secrets (T24), wrong repo (T25), hostile text (T26). `score.sh record --waive T11 --reason "..." --by <login>` refuses a B3 id with `why=never_waived`. A B2 waiver is listed in the record with the reason and who asked; the owner says it in chat, the record is where it is kept. The script cannot tell that the named login is the owner (agents and the owner share one account), so the waiver and the go decision are recorded statements by the owner, not an enforced identity (stated limit).

**Issue 429 asks, mapped:** agent-run real-world tests are the A rows; the human runbook issue is the parent plus the H rows; abuse QA is T21 to T27; the versioned scorecard with a minimum score and non-waivable checks is this section; failed, missing or unverified evidence blocking sign-off is rule INCOMPLETE; "a high average cannot hide a security or data-loss failure" is condition 1 (TC section 3, `issue-429.txt:45-52`). The 429 gate closes per release by the record, and the issue itself closes when the PR that ships this skill merges, through `/sc:closeout` (open question 5).

## 6. Fix loop

**The loop.** (1) A row fails: the model files a bug with `/sc:issue --create --mode bug` (it fits, it is a single issue), and `candidate.sh` adds the row as blocked by the bug (section 3). (2) A worker claims the bug and opens the fix PR into staging with `/sc:pr-submit --monitor 3 --base <staging>`. This is allowed here, unlike the release PR, because the PR head is a feature branch, not a protected one (`release-procedure.md:85` bans it only for protected heads). It needs prerequisite P3 or the PR has no `Tests` check. (3) The fix merges; the staging head changes; `candidate.sh state` reports STALE because no result's sha equals the head.

**Rule for what reruns (a rule, not a list).** A result stays valid for a new head only if no file that changed between the result's sha and the new head matches the row's globs. The globs are the row's own `P:` or `F:` globs; a row with `E`, or an `F` row without globs, uses the code set in `templates/scorecard.md`: `src/**`, `tests/**`, `pyproject.toml`, `uv.lock`, `update.sh`, `scripts/**`, `Makefile`, `.github/workflows/**`. A docs-only fix therefore reruns nothing, a fix to a hook reruns every E row and the hook rows, and the row that failed is always stale (its result is `fail` and the sha moved). `candidate.sh status` prints, for each row, `current`, `carried from <sha>` or `stale because <first matching file>`. A carried result is recorded as carried, with the old sha, so the record shows nothing was silently reused. A person may carry a stale B2 or A1 row by statement (`--carry T20 --reason`), never a B3 row.

**Mechanics, all in `candidate.sh`.** `reopen-stale` reads each stale sub-issue's state, reopens a closed one, and posts one marker comment `<!-- sc:release-testing:stale head=<sha12> -->` (read first, so a rerun posts none). It then recomputes the plan against the new head and creates any newly selected row (path changes can select more rows; rows are never deleted). Rows with `where=CODER` must carry `pin: <sha>` in the result equal to the result's sha; the pin comes from reading the Coder file (section 7), so a test run on an old pin is `unverified`, not `pass`. A tester who starts a row on head X and finishes after head moved to Y posts `sha=X`, and the row is judged stale by the same rule; nothing is lost and nothing passes by accident.

**Flow back to daily: at the end of the candidate, not per fix.** Success path: `release`'s merge-back (brief 03 section 2.2, "DAILY gets the release branch and any staging fixes") carries every staging fix, because the release branch contains staging. Abandon or supersede path: `--abandon` runs `promote.sh backflow`, a PR from staging into daily as a merge commit with `--match-head-commit <staging tip>`, read first (`already_final` if daily already contains staging), and it stops with `escalated why=conflict` when GitHub says it cannot merge (a person resolves; no automatic conflict handling). Only after it merged does `--abandon` close the parent as not planned. The safety net is `check` from section 2: no new promotion while staging holds commits daily lacks. Cost of "at the end": a fix lives only on staging for the test window, and daily can build on the bug or conflict with the fix later. The record's `fixes` list names every fix PR so daily authors can see them (open question 4 offers per-fix flow-back).

## 7. Coder test template (a separate item for the Coder repo)

**Decision: this skill only reads the Coder repo; a person or the owner's agent makes every Coder write.** The skill reads the pin with `gh api repos/IronbellyOrg/Coder/contents/<staging template>/image/Dockerfile.coder --jq .content | base64 -d | grep '^ARG IRONCLAUDE_GIT_SHA='` (the same file shape for the main template is checked live, GC 5.2; the staging template path does not exist yet). `candidate.sh status` prints `coder_pin=match|stale pin=<sha12> head=<sha12>` and, when stale, the exact command for the person: `gh workflow run <pin workflow> --repo IronbellyOrg/Coder -f sha=<head>`, then merge the PR it opens, then `coder update <workspace>` (an existing workspace gets the new image only by update, GC 5.1, TC 7.2). Rows with `where=CODER` need `coder_pin=match` before they run, and their result carries `pin:`.

**The Coder-repo change, as its own item** (nothing designed beyond it; from GC 5.4):
1. New template folder, a copy of the 99 files of the main template, with `image/Dockerfile.coder:289` set to a staging sha. The name is a choice for the Coder owner. Whether two templates can share one `image/` folder is UNVERIFIED.
2. One new dispatch workflow with an input `sha` that checks the sha exists in IronClaude, rewrites the ARG line with the same `sed` as the monitor (`ironclaude-upstream-monitor.yml:131`), and opens a PR a person merges. The existing monitor, which follows release (`:41`), is left alone, and so is the Renovate path (its regex names the main template file only, GC 5.2).
3. Contract test `test-48` allows exactly one concrete sha in a Dockerfile and its fixture hardcodes the path, so both change to allow the second file; `test-74`, `test-75`, `coder-automation-routes.yaml` and its inventory test, `CODEOWNERS` and the operator docs name the main template and need the same decision (GC 5.4 items 4, 6, 7).
4. Template push: other template names are pushed straight on merge to main (`coder-ci-push.yml:150`), so the proof path is not needed; whether the hardcoded name in `coder-template-main.yml` (about 20 places) and `coder-ci-push.yml` (about 15) forces edits is UNVERIFIED.
5. UNVERIFIED and needed before first use: that a non-admin tester can create a workspace from the second template, and that a second image name does not clash on one host.

**Until that exists:** every CODER row (T09, T13, T14, T15) is `skipped`. The B2 ones then make the verdict INCOMPLETE, and the owner may waive them with a reason (section 5). The record shows the waiver, so the gap is visible.

## 8. The Release Candidate Record

**Decision: the record is an append-only comment on the parent issue, one new comment per decision point, newest one for the current staging head wins.** Not the issue body (one editable place, history lost). Not a file in the repo (committing it to staging changes the head it describes, which makes the record stale the moment it exists; committing it to daily is the wrong branch). A comment has a stable URL, a timestamp, an author association, and the parent issue already holds the rows. The record is written only by `score.sh record` (it computes, renders from `templates/record.md`, posts, reads back the marker and the digest, as `post_note` does in `settle.sh:700-723`) and a rerun with identical content finds the same digest and prints `already_final`.

Fixed block (first line is a hidden marker so a script finds it; every key stays; none is added):

~~~
<!-- sc:release-testing:record v1 head=<40hex> -->
```release-candidate-record
record_version: 1
parent: <issue number>
promotion_pr: <number>
source_commit: <40hex>     # the daily commit that was promoted
staging_head: <40hex>      # the commit that was tested
staging_tree: <40hex>
release_tip_at_test: <40hex>
version: <X.Y.Z, read from pyproject at staging_head>
tier: light | full
signals: <list>
scorecard: 1
catalogue_digest: sha256:<id and gate columns>
score: <0.00 to 1.00>
verdict: PASS | FAIL | INCOMPLETE
tests:
  T01: pass sha=<40hex> carried_from=<40hex|none> url=<result comment url>
  T10: n/a reason=<why the plan skipped it>
  T11: waived by=<login> reason=<text>
fixes: [<PR numbers merged to staging after the promotion>]
coder_pin: match | stale | not_used
decision: go | no-go | pending
decided_by: <login|none>
decided_at: <utc|none>
limits: evidence is checked for form and freshness, not truth
digest: sha256:<of every line above this one>
```
~~~

**Writing order.** `record` with no decision writes `decision: pending`. The model asks the owner in chat (this command is never-as-worker; a coordinator relays the owner's answer). The owner's word is then recorded with `record --decision go --by <login>`, which writes a new comment. `go` is refused unless the verdict is PASS (`why=verdict_not_pass`). A `no-go` is recorded too, so a refusal is evidence. A later fix changes the head, so the old record is for another head and cannot satisfy `release`.

**How `release` reads it: one call, read only, `score.sh check --parent <N> --staging <name> --remote <name> --repo <fork>`.** It reads the live staging head itself with `git ls-remote`, lists the parent's comments, and runs these checks in order, stopping at the first miss (`release` calls the installed script at `~/.claude/skills/sc-release-testing-protocol/scripts/score.sh`, dual surface as in the repo rule; brief 03 may counter by embedding the table below instead):

| Token | Meaning |
|---|---|
| `no_record` | no record comment on the parent |
| `author_untrusted` | the repo is public; the comment author association must be OWNER, MEMBER or COLLABORATOR |
| `head_differs` | newest record is for another head than staging now (a fix landed, or a second promotion) |
| `digest_bad` | the digest does not match the lines (an edited comment) |
| `scorecard_unknown` | scorecard version or `catalogue_digest` is not the one this script knows (weights changed: score again) |
| `recompute_differs` | verdict recomputed from the `tests:` lines is not the verdict written |
| `verdict_not_pass`, `decision_not_go` | the two decision gates |

Success prints `RECORD ok parent=N head=<sha12> version=X.Y.Z verdict=PASS decision=go scorecard=1 score=0.94 record=<url>` and exits 0; a refusal prints `RECORD refuse why=<token>` and exits 1; bad arguments exit 2. This is the "exact commit now on staging" test of brief 03 section 2.1, done by shas, not by a version string. The remaining race (staging moves between `check` and the merge) is closed by `release` merging with `--match-head-commit <head from the RECORD line>`; I ask brief 03 to state that.

**Closing issue 429's gate.** Per release, the gate is closed by `RECORD ok` (PASS plus go, with the abuse rows T21 to T27 inside the verdict); the script then closes the parent as completed with the record URL. Issue 429 itself closes when the PR that ships this skill merges, settled by `/sc:closeout`.

The skill's own return block (`templates/result.md`, one YAML block under `release_testing:`) carries status (waiting, ready, recorded, stopped), state, parent, promotion_pr, staging_head, tier, counts (pass, fail, open, stale), open human rows, verdict, record_url, escalations, stop.

## 9. Boundary with post-release

**Offer to brief 04 (accept or counter): the hand-test guides D and E move here; post-release keeps A, B and C.**
- **D and E.** After this change `release-testing` owns "what must be tested before the release", so the catalogue rows are the hand tests, each one a sub-issue whose steps come from its row. Post-release stops writing per-release guides (workstreams D and E, `templates/user-test-guide.md`, `sysop-test-guide.md`). Reasons: a guide written after the tag tests a build already shipped (5.0.0: hand testing ran about 24 days after the tag and 35 defects were found after it, TC section 2 and 6); the 6.0.0 run skipped D and E by decision 6.6 (TC section 2). A human row may point at a step range of an old guide where still valid (for example `docs/testing/v5.0.0/D08`); the sysop guides E01 and E02 become row T19. This skill does not write guide files.
- **C stays in post-release.** Its install run on the tag URL proves the published artifact, which T04 to T06 (run on a commit before the tag) cannot. The overlap is real but the proof differs. If brief 04 wants one install script for both, the script takes a ref argument (a sha or a tag) and brief 04 owns the file; T04 to T06 then call it. Until then each keeps its own.
- **A and B stay**, unchanged: docs follow-through, not a gate.
- **What post-release may read:** the record URL on the parent issue, for its report. It needs nothing from this skill to run. An untagged promotion (six of seven since 18 Nov, per the earlier brainstorm) still gets a record here (`version: none` when no bump); what post-release does for it is brief 04's decision.
- **Brief 04 must edit:** the skill, its refs and templates for D and E, `commands/post-release.md`, and the tests that pin them. I have not read those tests (UNVERIFIED).

## 10. Registration list

From SM section 4 (checked there against the closeout commit `8b2ce556c` and the live tests; I re-read only the routing test line and the never-as-worker list myself):
1. `src/superclaude/commands/release-testing.md` (starts with `---`, `name: release-testing`, exact Options rows, STOP rules before `## Activation`, Will Do / Will Not Do bullets equal to the skill's) and `src/superclaude/skills/sc-release-testing-protocol/` (frontmatter `name: sc:release-testing-protocol`, minimum `allowed-tools`, no `model:` that is not an alias, `tests/skills/test_model_alias_policy.py:165-182`).
2. `src/superclaude/core/HOW-WE-WORK.md`: one routing row; every `/sc:` token and flag in its notes cell must exist in the command source; if it goes in the Other table, edit `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py:22-33`. Then copy the guide byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; re-copy the level table into `src/superclaude/core/CLAUDE.md` only if it changed.
3. `tests/recommend/test_routing_refresh.py:37`: add `"release-testing"` to `_POST_REFRESH_ADDITIONS`. That test fails until then (line 37 read live: the set today lists closeout, coordinator, graph, impact, issue, spec-panel-stoprule, sweep, worktrees).
4. Worker eligibility: add to the never-as-worker list at `src/superclaude/core/WORKER-CONTRACT.md:24` and `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py:974-986`; no `## Unattended mode` section then. That test also pins `gh` lines of closeout's scripts, so ours may need adding (UNVERIFIED).
5. New tests, modelled on `tests/commands/test_closeout_command.py` and `tests/skills/test_closeout_protocol.py`: command shape, skill shape, `tests/skills/test_release_testing_catalogue.py` (section 4), and script tests with fake `gh` and `git` on PATH for every status and refusal token above (how closeout fakes them: UNVERIFIED, not read).
6. `CHANGELOG.md`, `docs/user-guide/commands.md` row and section, the developer-guide count line, a design doc `docs/designs/sc-release-testing.md`.
7. Plugin copies of the command or skill: not needed (`src/superclaude/commands/README.md:9` lists the parity-tested set). `make sync-dev` and `make verify-sync` are glob based: nothing to register; never stage `.claude/`.
8. Before commit: `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify each hit; scripts and refs name the installed path `~/.claude/skills/sc-release-testing-protocol/...` and the project `.claude/` copy.
9. Owned by other pieces, listed so nobody forgets: the staging ruleset, `test.yml` and doc changes (identity-file slice 1); `release-procedure.md` and `tests/docs/test_release_procedure.py` (brief 03); the Coder item (section 7); post-release edits (section 9). A PR touching a gate or validator file needs the "Generator-Constraint Considered" section; my files are not named like one (UNVERIFIED). The PR is opened with `/sc:pr-submit --monitor 3`.

## 11. Deliberately left out

- **A merge pause** (freeze label, ruleset toggle, notice): nothing mechanical exists and the pinned promotion branch removes the need (section 2).
- **A fast-forward by direct push to staging:** bypasses the staging ruleset and the PR check; gh has no such mode.
- **Candidate tags or a per-release branch:** ruled out by the owner (shared context section 1).
- **A test runner, dashboard, score database, run-log store:** the shared context forbids them; scores are recomputed from comments each time. Evidence is comment text; long logs on a tester's machine are not durable, and I do not add a store for them.
- **`/sc:issue --create` for the rows, and a `--parent` flag added to it:** the second is a change to another skill; revisit if `--create` gets a parent flag for its own reasons.
- **A lock against two sessions creating at once:** GitHub has none; the one-candidate rule plus the duplicate check in `status` is enough.
- **Enforced owner identity for go and waivers** (reactions, approver lists, signed comments): agents and the owner share an account, so it would give false comfort. The record states the limit.
- **Second-agent re-run of B3 rows, or hashing of logs:** evidence truth is not machine-checked; form and freshness are.
- **Per-fix flow-back and automatic conflict resolution:** more PRs and a new risk; one end-of-candidate flow-back with a stop on conflict is enough (open question 4).
- **The skill writing to the Coder repo:** an outward action on another repo; the skill reads the pin and prints the command.
- **Writing guides D and E, or sysop guides, per release:** moved to catalogue rows (section 9).
- **Version-bump and changelog automation, tag, GitHub release, merge-back after release:** brief 03.
- **Required status checks as a ruleset rule:** none exist, a free-plan limit is UNVERIFIED, and `check` and `promote.sh` read results themselves.
- **RB1 ledger scans and regrades, RB6, RB7:** no retained logs, or the command no longer exists.
- **Category weights, a score history, a waiver workflow beyond one line in the record.**
- **A phase flag or state file:** state is read from GitHub, so a rerun resumes.

## 12. Open questions for the owner

1. **Where the version bump and changelog land.** Recommend: on daily, before promotion. Before: the commit tested is the commit released, and the order is prepare, promote, test, release PR (brief 03 must accept). After (on staging): `release` must accept a record whose head differs by a prep-only diff, and the tested tree is not the released tree.
2. **Merge pause.** Recommend: none. None: nothing to build, daily keeps moving. A notice: the skill would post a comment and nothing would enforce it. A ruleset-based pause: needs its own design and also stops admin pushes.
3. **Approvals on the promotion PR into staging.** Recommend: no required approval on staging (the owner's request to run the skill is the decision, recorded in the PR body); keep one on the release PR. Zero: the agent merges alone. One: the owner approves each promotion, which needs a second account or the admin bypass for the agent's own PR.
4. **When fixes flow back to daily.** Recommend: at the end of the candidate (release merge-back, or `--abandon`). At the end: fewest PRs, but daily can build on a bug or conflict later. Per fix: daily has each fix at once, more PRs, and conflicts surface early.
5. **When issue 429 closes.** Recommend: when the PR shipping the skill merges. Then: the request is delivered. After the first PASS record: it stays open until the gate has been used once.
6. **Full-tier signals.** Recommend: over 50 merges, major or minor version, or hooks, installer, user setup, agents (skills excluded, since they change in most releases and have their own P rows). Skills included: nearly every release is full, about 3.5 hours with a second person. Fewer signals: more light releases, a higher chance a risky area is skipped.
7. **CODER rows before the Coder template exists.** Recommend: the owner may waive the B2 CODER rows with a written reason. Waive: releases are not held up by Coder work. Block: nothing ships until the Coder item lands, safest, slowest.
8. **How `release` reads the record.** Recommend: it calls `score.sh check`. Call: one parser, but `release` depends on this skill being installed. Reimplement from `templates/record.md`: two parsers that can drift.
9. **Human rows that agents could claim.** Recommend: accept the stated limit (marker, title and body say human). Accept: no new field. Add a Project field or label: a mechanical block, but a new thing to maintain and a change to the claim rules.
