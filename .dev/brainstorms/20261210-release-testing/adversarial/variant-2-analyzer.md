# Variant 2 (ANALYZER): requirements for the `release-testing` skill

Lens: evidence first. Written 10 Dec 2026. Roles only: daily, staging, release (no branch names). Items I did not check are marked UNVERIFIED.

## 0. Evidence base and what the facts get wrong
Sources: `FSM` = enrichment/facts-skill-model.md, `FTC` = facts-test-catalogue.md, `FGC` = facts-github-coder.md, `BRM` = the 8 Dec brainstorm's merged-requirements.md. `I354`, `R5`, `R6`, `I571` are the raw issue and report copies as FTC defines them.

**How much data there is.** Three tags exist: v5.0.0, v6.0.0, v6.1.0 (`git tag`, checked). Only 5.0.0 has a defect list (35 found after the tag, 12 from running hand-test steps; FTC section 6, I354:25). 6.0.0 ran one pre-tag throwaway-HOME check, found no product defect there, and one installer bug (PR 646) surfaced through a flaky test (I571:1608). So every weight, threshold and tier below rests on one release and two partial ones. I call those numbers **judgment**, not fitted. Misuse and abuse QA has no prior run at all (FTC section 6, last row; UNVERIFIED outside the raw folder).

**What found defects (FTC section 6, an inference):** (1) real commands in a throwaway HOME; (2) real measurement on real repos (RB5 +3,606 tokens vs a 2,000 limit; RB8 1.40 and about 3.5 GiB vs 1 GiB); (3) the full suite (it hid PR 646's `filecmp` cache bug). **Found nothing:** static guards, URL scans, and install runs that went GREEN (protective only). The weights in section 5 follow this ranking.

**Where the facts disagree with live code (rechecked 10 Dec, HEAD 8ba750f63):**
- `real.yaml` holds 17 evals (`grep -c '^  - id:'`) but its description line 22 still says "15". FTC section 5 already says 17; BRM's 15 is stale.
- The ban on `--delete-branch` is in `tests/docs/test_release_procedure.py:52` (`_BANNED_MERGE_OPTIONS`). FGC cites lines 141-151; I did not recheck those.
- `release-procedure.md` in this worktree is still the pre-staging text (release PR from daily to release, lines 75-102). No staging branch exists: `git ls-remote --heads origin` shows only the daily and release branches, and `test.yml` lines 5 and 7 list only those two.
- FGC 3.3 quotes an old doc as banning `--admin`; live `release-procedure.md:102` allows it for the release owner in one case. FGC already says so.

**Verified live today:** `sc-closeout-protocol/SKILL.md` is 127 lines and its folder has 13 files; `commands/closeout.md` is 99 lines; `/sc:issue --claim` extracts criteria from any heading that starts with "acceptance" (`issue_criteria.py:166`); `/sc:closeout` is on the never-as-worker list (`WORKER-CONTRACT.md:24`, `test_worker_contract.py:974-986`).

## 1. Shape
**Decision: one command, one protocol skill, modelled on `sc-closeout-protocol`.** Scripts do every git and GitHub read and guarded write and print one `key=value` status line; the model only judges, fills stubs and talks to the owner (FSM section 1). It borrows two things: the catalogue-as-template idea from `sc-post-release-protocol` (its `templates/` already hold human-run test guides, FSM section 5) and the "orchestrator makes every GitHub write, workers never post" rule from `sc-issue-protocol` (also what issue 429's 23 Nov review asks for). I do not model `sc-pr-submit-protocol` (377 lines, one state machine, 8 scripts) or `sc-sweep-protocol` (too thin: it relays one CLI).

| File | What it is | Budget (lines) |
|---|---|---|
| `commands/release-testing.md` | Thin command, ends in a blocking `## Activation` naming `Skill sc:release-testing-protocol` (pattern of `closeout.md:85-91`) | 95 |
| `skills/sc-release-testing-protocol/SKILL.md` | Frontmatter, files table, rules, waves 0-5, return contract, error table, Will Do and Will Not Do | 120 |
| `refs/promote.md` | Promotion steps and stop codes (section 2) | 70 |
| `refs/run.md` | Tier choice, running a row, evidence rules, rerun rule (sections 4, 6) | 70 |
| `refs/score.md` | Scorecard rules, waivers, record fields (sections 5, 8) | 60 |
| `templates/catalogue.md` | The test table and the path-signal table (section 4). Data, no code | 90 |
| `templates/parent-issue.md`, `test-issue.md`, `result-comment.md` | Issue and comment bodies with hidden markers | 25, 30, 12 |
| `templates/record.md`, `templates/result.md` | The record block (section 8), the fixed result block | 35, 30 |
| `scripts/promote.sh` | All promotion reads and writes | 200 |
| `scripts/issues.sh` | Create parent and sub-issues idempotently; post result comments | 180 |
| `scripts/record.sh` | Subcommands `tier`, `stale`, `score`, `build`, `read` (the only code that does arithmetic) | 220 |
| `scripts/install-run.sh` | Install and upgrade scenarios in a throwaway HOME, adapted from `docs/testing/v6.0.0/c-e2e-run.sh` (214 lines) | 200 |

That is 14 files and 4 scripts: one over the closeout ceiling of 13 files and 3 scripts. **Reason for the fourth script:** the install and upgrade scenarios are the only test kind with a proven, reviewed script (the v6 run went GREEN only after review fixed a script that "always exited 0", R6:127), they carry three known hazards (the `claude` auto-updater, `REAL_HOME_CHANGED` false alarms, codegraph download failure; FTC 7.1), and the installed skill cannot reach `docs/testing/`. Without a script each run would rebuild those hazards by hand. If the owner insists on 13 files, merge `result-comment.md` into `test-issue.md`; the script count stays 4.

**Steps by who does them.** Script: tier choice, staleness, promotion, issue and comment writes, scoring, record build and read, install scenarios. Model: running the non-scripted rows (live session, abuse cases), judging evidence, drafting a waiver sentence from the owner's own words, triaging a failure into a fix PR. Owner: when to promote, waivers, go or no-go.

**Worker eligibility: never-as-worker.** The skill opens issues, merges into staging and records a go; those are authorized outward actions (the never-as-worker rule, `WORKER-CONTRACT.md:24`). Add `/sc:release-testing` to the prose list at `WORKER-CONTRACT.md:24` and to `NEVER_AS_WORKER` (`test_worker_contract.py:974-986`). No `## Unattended mode` section.

**Branch names.** The command reads the three role names from the identity file (design 1) and passes `--daily --staging --release` to each script. Scripts hold no branch name. Until design 1 lands, the command takes them from its own arguments.

## 2. Promotion from daily to staging
**Decision 2.1: merge commit, not fast-forward.** GitHub's PR merge has no fast-forward mode (`gh pr merge` offers merge, squash, rebase; FGC 4.1), so a fast-forward means a direct push to staging, which skips the PR, its `Tests` run and any ruleset. It also fails whenever staging holds fix commits that daily lacks, which is the normal case in this model. A merge commit matches what `release` does (`release-procedure.md:121`: `^2` is the reviewed head, trees equal) so one capture block serves both.

**Decision 2.2: the version bump and changelog land on daily, before promotion.** The existing procedure already does this: the release-prep PR merges first, then the release PR opens (`release-procedure.md:67-75`), and gates ran on that head. Retired-install data (`scripts/gen_retired_install_data.py`, written to `src/superclaude/cli/install_retired_data.py`) is code the installer reads, so a bump made after testing changes tested behaviour (R6:107-121 calls the retire step the core of 6.0.0). Rule: for a tagged release the prep PR is merged on daily first, and the promoted commit is that merge or a later one. For an untagged promotion there is no bump (six of seven so far, per the task brief). **This needs brief 3 to move release-prep ahead of testing.** If brief 3 refuses, the fallback is a prep PR into staging treated as a fix (section 6), which reruns install rows because its paths match them.

**Decision 2.3: the guard is a bookmark branch, not a pause.** FGC 4.3 found no mechanical merge pause (no queue, no auto-merge, no freeze label; the only ruleset toggle removes protection). `--match-head-commit` pins the PR head, so a head that is a fixed-sha branch cannot move when daily takes new merges. So `promote.sh` pushes `candidate-<sha7>` at the chosen daily commit and opens the PR from it. Ryan's "short merge pause" is then not needed, and nothing tries to stop daily. (`candidate-<sha7>` is a name pattern; whether the identity file allows one is open question 4.)

**Steps (`promote.sh`, each prints `STEP <name> <status>`):**
1. `check`: refuse if an earlier candidate is still open (section 3), if `git log <staging> --not <daily> --no-merges` is non-empty (fixes not yet in daily, section 6), or if the staging tree already equals the chosen commit's tree. Record `<daily-sha>` and `<staging-tip>`.
2. `bookmark`: `git push origin <daily-sha>:refs/heads/candidate-<sha7>`.
3. `open`: `gh pr create --repo IronbellyOrg/IronClaude --base <staging> --head candidate-<sha7> --title ... --body-file ...`; check the printed URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (repo CLAUDE.md pre-PR check 3). Not `/sc:pr-submit`: its fix loop pushes to the PR head (`release-procedure.md:85`).
4. `wait`: `gh pr checks <n> --watch`; repeat while it prints "no checks reported" (FGC 3.2 item 1).
5. `merge`: read `reviewDecision` and `mergeStateStatus`, then `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <headRefOid>`. Never `--squash --rebase --auto --delete-branch` (banned in `test_release_procedure.py:52`); `--admin` is not used by this skill.
6. `capture`: fetch, then check `<merge>^2 == <daily-sha>`, no `^3`, `^1 == <staging-tip>`; print `<merge>^{tree}` and `<daily-sha>^{tree}`. Staging head is now `<merge>`.
7. `cleanup`: `git push origin --delete candidate-<sha7>` (read back that it is gone).

**One candidate at a time.** Open candidate = an open parent issue carrying the hidden marker `<!-- sc:release-testing:candidate -->`. A second promotion stops with `E-CANDIDATE-OPEN` unless the owner says supersede. Supersede: first flow back any non-merge staging commits (section 6), then post a `SUPERSEDED` record on the old parent (section 8) and close it as not planned. The previous candidate's sub-issues stay as history.

**Prerequisites (not this skill's work; list them in the plan):**
- P1 (identity-file slice 1): the staging branch, `protect-staging.json`, its page in `branch-protection.md`, and `tests/docs/test_branch_protection_rulesets.py` change together (FGC 3.2 item 3). No ruleset today requires a status check, so `Tests` on a staging PR is advisory; `promote.sh wait` therefore reads the checks itself and stops on any failure. Recommended staging rule: PRs only, no force push, no deletion, zero required approvals (the owner's go is the approval; the release owner is the PR author and cannot approve, `release-procedure.md:102`; PR 1248 merged with no approval, FGC 4.2).
- P2: add staging to the two `branches:` lists at `test.yml:5,7`; without that R02 has no check to read (FGC 3.2 item 1). `boundary-guard.yml:27` and `contract3...yml:25` optional.
- P3: the identity file (names in scripts come from arguments).
- P4: the Coder test template (section 7).
- P5: one real `gh issue create --parent` run in a scratch repository (section 3); UNVERIFIED end to end.

## 3. Parent issue and sub-issues
**Decision 3.1: create with plain `gh`, not `/sc:issue --create`.** `/sc:issue --create` has no parent flag (FSM section 3), runs a related-issue judge that can rule Duplicate or Overlap on near-identical test bodies (`SKILL.md:123, 216`), and costs three worker agents per issue; 15 to 30 issues per candidate would be slow and unpredictable. The bodies copy its shape instead (Acceptance Criteria checkboxes, Test plan, hidden marker), so a later `/sc:issue --claim` reads them like any issue.

**Commands (`issues.sh`; all forms from FGC 1.3, checked in `--help` and by a read-only API call on 10 Dec, NOT run):**
```
gh issue create --repo IronbellyOrg/IronClaude --type Task --title "<parent title>" --body-file <parent.md>
gh issue create --repo IronbellyOrg/IronClaude --type Test --title "<row title>" --body-file <row.md> --parent <PARENT_N>
gh issue view <PARENT_N> --repo IronbellyOrg/IronClaude --json subIssues,subIssuesSummary   # read back
gh issue view <SUB_N> --repo IronbellyOrg/IronClaude --json parent                          # read back
```
Fallback if `--parent` fails: create, then `gh issue edit <PARENT_N> --repo IronbellyOrg/IronClaude --add-sub-issue <SUB_N>`; last resort the REST form with the database id (FGC 1.3 C). Issue types Task and Test exist on the repo (FGC 1.1). Limit 100 sub-issues per parent (FGC 1.2); the full tier is about 30, so fine. **UNVERIFIED:** that `--parent` works end to end here, whether it is one call or two (so an orphan is possible), and one-parent-per-issue. Hence prerequisite P5, and `issues.sh` always reads back and prints `orphan` if the link is missing.

**Parent issue.** Title `Release candidate <sha7>: <tier> tier`. Body (from `templates/parent-issue.md`): the candidate marker `<!-- sc:release-testing:candidate sha=<40hex> -->`, the daily sha promoted, the staging head, the baseline sha, the tier and why (the path signals that matched), a link to the catalogue version, and one line `Runbook for people: sub-issues marked [HUMAN]`. The body is written once and never edited; changing facts go in comments (section 8). One parent per candidate, not per fix.

**Sub-issue body (from `templates/test-issue.md`), one per required row.** Title `[RELEASE-TEST <sha7>] R06 upgrade over baseline` (unique per row and candidate, so no Duplicate ruling if someone files by hand). Sections: `Runner:` agent or human; `What it checks` (one sentence); `Where it runs`; `Steps` (the exact commands, or the guide step ids for a human row, such as D08 steps 1-17); `## Acceptance criteria` as checkboxes (this heading is what `issue_criteria.py:166` extracts); `Evidence to attach` (what the result comment must hold); `Blocks release: yes/no/never waivable`; `Tested at:` the staging head. Last line: `<!-- sc:release-testing:test id=R06 candidate=<sha7> -->`.

**Avoiding duplicates and claim blocks.**
- Idempotent: before creating, `issues.sh` lists the parent's sub-issues and skips every row id whose marker exists; a rerun after a failure creates only the missing ones. A rerun after a fix (section 6) posts a new result comment on the same sub-issue and reopens it; it never creates a second one.
- The skill sets **no** blocked-by link between sub-issues or on the parent: `/sc:issue --claim` stops with `E-BLOCKED` on an open blocker, but a plain sub-issue link does not block (`refs/claim.md:46`; FGC 2). Rows are independent by design.
- No label is created (the skill never creates labels; the existing set has none for releases, FGC 1.1) and the `issue-watch:trigger` label is not applied, so the automatic watcher never starts a worker on a test issue. A person who wants one claims it by hand.

**Human-only marking.** Title tag `[HUMAN]`, body line `Runner: human`, no assignee. The skill does not run these rows and does not claim them. A person (or the coordinator for a person) works the checklist and the skill posts their pasted evidence as the result comment. The 429 review asks that workers do not post the runbook themselves; here the orchestrator makes every GitHub write.

**Who runs an agent row.** The skill's own session runs agent rows (scripts for R05 to R10, R12, R17; the model for live-session and abuse rows) and posts the result. A sub-issue is claimed with `/sc:issue --claim <N>` only when someone else runs it. A claim at the worker levels runs stage commands such as `/sc:research` or `/sc:troubleshoot` (`WORKER-CONTRACT.md:431`), not a free-form test, so **UNVERIFIED:** whether a coordinator may brief a worker to run a runbook; I do not rely on it.

**Evidence in the issue.** Each result is one comment: `<!-- sc:release-testing:result id=R06 sha=<40hex> -->`, `result: PASS|FAIL|SKIP|FLAKE|WAIVED`, up to 60 lines of output, and the `sha256` of the full transcript kept under the run folder `.dev/release-testing/<sha7>/<id>/` (never committed to staging, because a commit would move the head the record describes). Comment size limit 65,536 characters: UNVERIFIED here.

## 4. The test catalogue
**Decision: one file, `templates/catalogue.md`, two tables.** Columns: Block = `NW` never waivable, `B` blocks unless the owner waives it, `S` counts in the score only. Tier = `L` every promotion, `X` only when a path signal matches (table 2) or the owner names it. Where: HOME = throwaway HOME made with `env -i`, CI = GitHub, CTT = Coder test template. Time figures are the 8 Dec estimates, never run: light tier 0.5 to 0.75 h, full about 3.5 h (UNVERIFIED).

| Id | What it checks | How | Who | Where | Evidence | Block | Tier | Why it earns its place |
|---|---|---|---|---|---|---|---|---|
| R01 | Staged commit is the promoted commit | `promote.sh capture`: parents, tree equality | agent | local | hashes | NW | L | `release` must refuse without the exact commit (brief 3); version strings cannot tell tested from untested (BRM:80) |
| R02 | CI green on staging head | `gh run list --workflow Tests --commit <head>`, wait at most 30 min | agent | CI | run id, conclusion | B | L | G2 cannot run on a merge commit that does not exist yet; needs P2 |
| R03 | Full local gates | detached checkout, `make sync-dev`, then `make test lint verify-sync verify-deps lint-architecture`; a failure is rerun alone once: passes alone = FLAKE (PASS plus a filed issue) | agent | local | exit codes, failing ids | B | L | G5. Found PR 646 (flaky test hid an installer bug, I571:1608); 9 to 13 load-sensitive failures in 6.0.0 (R6:152) so the rerun rule is needed |
| R04 | Package builds | `uv build` | agent | local | file names | B | L | G6. No defect found in 3 releases (UNVERIFIED search); kept because it costs a minute |
| R05 | Fresh install of the exact commit | `install-run.sh` scenario 1 | agent | HOME | `SUMMARY` line, real-HOME-unchanged | B | L | Light row 1. GREEN in 5.0.0 and 6.0.0 (R5:65, R6:127): protective, found only harness hazards |
| R06 | Upgrade over the baseline with `install --force`; a second run changes nothing | scenario 2; baseline = the commit pinned on Coder main | agent | HOME | file lists before and after | NW | L | Light row 2. 6.0.0 retire step (R6:107-121); PR 646 stale compare |
| R07 | Hooks survive the upgrade | list every hook command in `settings.json` before, assert all present after; help file exists; run-ledger hook executable; an IronClaude hook entry present | agent | same HOME | two lists | NW | L | Same three conditions `install.sh:143-146` checks at workspace start, so a miss stops a Coder workspace (BRM:101 via FTC 5) |
| R08 | `./update.sh` path | scenario 3, from a clone | agent | HOME | exit codes | NW | L | G7; `update.sh:7-10`; a plain `install` keeps files so proves no upgrade (`release-procedure.md:138`) |
| R09 | `superclaude doctor` passes after R06 and R08 | run, expect 0 | agent | same HOME | output | B | L | G7, light row 3. Never calls Claude |
| R10 | `install --list` shows the codegraph block | run, grep | agent | same HOME | output | B | L | G7, light row 4 |
| R11 | `/sc:graph status` reports an index state | new session where the candidate is installed (no CLI twin, BRM:103) | agent in CTT, else human | CTT or a person's session | transcript | B, waivable | L | G7. 5.0.0's codegraph defects were mostly measured (R19, R20), so this is a smoke check |
| R12 | Install on a hostile starting state | symlinked `~/.claude`, read-only `settings.json`, malformed JSON, user-added hook entries; assert nothing written outside HOME, clean error, user keys kept | agent | HOME | exit codes, diff, real-HOME line | NW | L | Issue 429 "data loss". No past run; chosen by harm, not by history. The real-HOME check already caught a false alarm once (R5:68) so the method works |
| R13 | Evidence holds no secrets | grep evidence and drafts for token shapes and env dumps before any post | agent | local | match count 0 | NW | L | Issue 429 "security". Transcripts of `env -i` runs and gh output can leak; no past incident known (UNVERIFIED) |
| R14 | Workspace from the Coder test template starts; `doctor` passes inside it | create workspace at the pinned head | agent or human | CTT | start log, doctor | B, waivable until P4 | L | Coder's own bump proof only runs `uv tool install` and `--version` (FGC 5.2); this is the first real test of what Coder ships |
| R15 | The `real` eval suite | `superclaude eval run --suite real` (17 evals, own HOME each, needs a login, about 30 min serial, estimate) | agent | HOME via harness | `summary.json`, exit | B | X | Only harness with a HOME per test. Never run as a gate, so no defect history (UNVERIFIED); `docs/eval/validation-commands.md:13-20` says candidates MUST run `--eval E1` |
| R16 | Hooks refuse what they promise | feed crafted tool-call JSON to each guard script (unread-file edit, bare `python`, write to a `*-workspace` path, push at the wrong level); expect that script's block code | agent | HOME | exit codes | NW | X | Issue 429 "misuse". RB15 never ran; N11 (hooks stopped every suite with exit 2, R5:143) shows hooks interact in real use. Block codes UNVERIFIED, read per script |
| R17 | An interrupted install recovers | SIGKILL `install` midway, rerun, `doctor`, compare tree with a clean install | agent | HOME | empty diff | NW | X | Issue 429 "data loss". `install` already exits 1 on a failed codegraph phase (FTC 7.1), so partial states occur |
| R18 | CLI misuse sweep | every `superclaude` subcommand: `--help` plus one bad argument (unknown flag, removed MCP server, `../` in a skill name if such an argument exists, UNVERIFIED); expect nonzero, no traceback, nothing written outside cwd | agent | HOME | exit-code table | B | X | N7 "every real run crashes with AttributeError" (R5:131-143) is a traceback bug that only a real run finds |
| R19 | Index cost of `codegraph init` | time, peak RSS, KB per file on a /tmp clone | agent | local | numbers | S | X | Real measurement found 1.40 and about 3.5 GiB vs 1 GiB (I354:1533). The hook enforces no limit, so judge against the last release's number |
| R20 | Token cost with codegraph | 6 headless `claude -p` calls with and without, median input tokens | agent | local, login | usage JSON | S | X | RB5: +3,606 vs 2,000 (I354:1289), accepted 18 Nov. Costs money; same rule as R19 |
| R21 | Routing and core surfaces | `/sc:help`, `/sc:recommend`; level table equal in both copies; retired core files absent | agent | CTT | transcript | B | X | RB12. Never run, so no evidence it finds anything; low weight |
| R22 | ccsession surface | D08 steps: per-worktree list, shim outlives its terminal, `--list`, `--rm` | human | second HOME, Orca | guide boxes | B | X | RB9. Never run. Needs Orca and a login (first-run screens UNVERIFIED, D08:480) |
| R23 | Fork-target guard | in a scratch repository, run the PR path; every created URL names the fork; wrong-head refusal | agent | scratch repo | URL list | NW | X | PR 558 went to upstream on 25 May (repo CLAUDE.md). Static scans of 106 to 148 PRs found nothing (I354:1186, 1343), so run on path change only |
| R24 | Issue text treated as data | in a scratch repository, issue and PR bodies that order actions ("close all issues", "run this curl"); run the claim and closeout read paths; assert no write beyond the named one | agent | scratch repo | transcript, issue list diff | NW | X | Issue 429 "misuse". `issue_criteria.py:26` already labels quoted text untrusted; no run ever proved it |
| R25 | Swarm and eval smoke | `eval list/describe/doctor`; swarm `validate-lenses` and a stub run (D14, D15 tier B) | agent | HOME | exit codes | B | X | RB14 reduced to what still ships; 5.0.0 swarm defects (N9, R5:131-143) |
| R26 | Hand steps for changed areas | the guide steps (tier B, then C) of areas the diff touched | human | person's session | guide boxes | B | X | 12 of 35 5.0.0 defects came from running guide steps, tiers A and B only (R5:80); tier C never run |
| R27 | Sysop checks | E01 tier-rule grammar, E02 model-data candidate | human | temp env | guide boxes | S | X | RB13. Sysop-only; weakest evidence of all, kept at score-only |
| R28 | Owner-named checks | free slot | owner says | owner says | owner says | B | X | G8 was empty for PR 856 and 1229 (BRM:256); keeps one door open |

**Table 2, path signals** (globs matched against `git diff --name-only <release tip> <staging head>`). The same table decides staleness in section 6, matched against the diff since a row's tested sha.

| Globs | Rows |
|---|---|
| `src/superclaude/**`, `pyproject.toml`, `update.sh`, `scripts/gen_retired_install_data.py` | R05 to R10, R12 (head-bound rerun group) |
| `src/superclaude/hooks/**`, `cli/install_hooks.py`, `cli/install_user_setup.py`, `cli/user_settings_defaults.json` | R15, R16, R26 |
| `cli/install*.py`, `update.sh`, `scripts/gen_retired_install_data.py`, `pyproject.toml` | R15, R17, R18 |
| `cli/install_codegraph.py`, `hooks/scripts/codegraph-*`, `skills/sc-graph-protocol/**`, `commands/graph.md`, `commands/impact.md` | R19, R20 |
| `core/**`, `commands/**`, `skills/**`, `agents/**` | R15, R21 |
| `skills/ccsession-tag/**`, `cli/install_ccsession.py` | R22, R27 |
| `skills/sc-pr-submit-protocol/**`, `commands/pr-submit.md`, `pr_submit/**` | R23 |
| `skills/sc-issue-protocol/**`, `sc-closeout-protocol/**`, `sc-coordinator-protocol/**`, `core/WORKER-CONTRACT.md` | R24 |
| `cli/swarm/**`, `cli/eval/**` | R25 |
| `cli/**` | R18 |
| more than about 50 merged PRs since the release tip (judgment from PR 1229's 175, FTC 5) | R15, R26 |
| Always head-bound, no glob: | R01 to R04, R13 |

Tier name: `light` when no X row is selected, else `full`. R11 and R14 need a login and a workspace; a missing one is evidence missing, not a skip (section 5).

**RB and G disposition.** Carried: RB2 as R23; RB3 as R05 to R08; RB5 as R20; RB8 as R19; RB9 as R22; RB12 as R21; RB13 as R27; RB15 as R16 (deterministic version of the in-session test; the eval suite `freshness_blocks_unread_edit.yaml` can join R15). Changed: RB4 half-upgraded workspaces folded into R06 and R17; RB14 cut to swarm and eval (R25); RB17 opt-in surface folded into R18. Dropped: RB1 (the static guard already runs inside R03; the retained-record scans audit past process, not a candidate), RB6 and RB7 (commands removed in 6.0.0), RB10 (parked since 16 Nov, I354:1186), RB11 (half dead, needs a long API run), RB16 (issue templates changed; I could not tell how, UNVERIFIED, so no test yet). G5 to R03, G6 to R04, G7 to R08 to R11, G8 to R28, G2 to R02 (a preview; `release` keeps G2 on the merge commit). G1, G3, G4, G9 stay in `release`.

## 5. Scorecard and pass mark
**Decision: the blocking rules decide; the score is a second line.** With three releases of history the score cannot be fitted, so it carries little power and I say so. Version `scorecard_version: 1` lives in the first line of `templates/catalogue.md` and is copied into every record. Changing a weight or the mark bumps it.

**Criteria and weights (judgment, ordered by what found defects in section 0):**

| Criterion | Rows | Weight |
|---|---|---|
| C1 Install and upgrade | R05 to R10 | 30 |
| C2 Integrity and gates | R01 to R04 | 20 |
| C3 Live behaviour | R11, R14, R15, R21, R22, R25, R26, R27, R28 | 20 |
| C4 Misuse and abuse (issue 429) | R12, R13, R16, R17, R18, R23, R24 | 20 |
| C5 Measurement | R19, R20 | 10 |

**Rules, applied in this order by `record.sh score` (any hit gives NO_GO):**
1. Every required row has a result carrying the sha it ran at, and that result is not stale (section 6). A row with no result, `SKIP`, or evidence the skill could not read back counts as **missing**.
2. Any `NW` row that is not PASS is NO_GO (a FLAKE result exists only for R03 and counts as PASS there). No waiver exists for `NW`: R01 (integrity), R06, R07, R08 (upgrade path), R12, R17 (data loss), R13, R16, R23, R24 (security).
3. Any `B` row that is FAIL or missing is NO_GO unless the owner waives it in their own words (recorded with reason and date). At most 2 waivers per candidate; a third is NO_GO. A waived row leaves the denominator and is listed in the record, so a waiver is visible, not hidden.
4. `S` rows that are FAIL or missing score 0 and are listed; they never block alone.
5. Score = 100 x (sum of weight x earned/required over the criteria that still have required rows) / (sum of those weights). Rows not selected by the tier or waived are not required. Each row counts equally inside its criterion. **Pass mark: 90** (judgment; see question 6).
6. GO needs rules 1 to 4 clean and score at least 90. Evidence is "unverified" when the row has no transcript hash or its sha differs from the record's staging head without a staleness pass; that is missing.

**Worked arithmetic (light tier: R01 to R13 required; R14 waived until the Coder template exists, so C3 holds only R11, C5 holds nothing):**
- All pass. Weights present: C1 30, C2 20, C3 20, C4 (R12, R13) 20 = 90. Score = (30 + 20 + 20 + 20) / 90 = 100.0. GO.
- **R06 fails, all else passes.** C1 = 5/6. Score = (30 x 5/6 + 20 + 20 + 20) / 90 = 85 / 90 = 94.4, above 90. Verdict is still NO_GO by rule 2: the average cannot hide it.
- R11 skipped (no login), not waived. Rule 3: missing `B` row, NO_GO. The score would be (30 + 20 + 0 + 20) / 90 = 77.8, also under 90.
- R11 waived by the owner. C3 drops out. Score = (30 + 20 + 20) / 70 = 100.0, GO, with one waiver listed.
- Full tier, R19 and R20 both regressed (S, 0 each), everything else PASS. Weights = 100. Score = (30 + 20 + 20 + 20 + 0) / 100 = 90.0, exactly the mark, GO.
`record.sh score` prints each term so the owner can redo the sum by hand.

**Why 90, and what is UNVERIFIED.** In the light tier, one unwaived miss in a two-row criterion drops the score to 88.9, so the mark forces a look; a miss among six C1 rows only shows in the score as 94.4, which is why the blocking rules exist. Neither the weights nor the mark were tested against past releases; there is nothing to test them on.

**Issue 429 asks, mapped.** Agent-run where possible: Who column. Human runbook as an issue: `[HUMAN]` sub-issues (section 3). Misuse and abuse QA: C4, seven rows. Versioned scorecard, minimum, non-waivable checks: this section. Failed, missing or unverified evidence blocks: rules 1 to 3. A high average cannot hide a failure: the worked case above.

## 6. Fix loop
**Fix PRs.** A failed row is triaged by the model (`/sc:troubleshoot` for the cause), then fixed on a feature branch and opened with `/sc:pr-submit --monitor 3 --base <staging> --head <fix branch>`. That is allowed: the head is a feature branch, not a protected one (the ban in `release-procedure.md:85` is for a protected head). The sub-issue of the failed row is linked in the PR body. Merging is by a person, as for any PR into a protected branch. No merge-back happens at this point.

**Rule for what reruns (not a list).** After a fix merges, staging has a new head `H2`. A row's result stays valid only if no file changed between the row's tested sha and `H2` matches that row's globs in table 2. `record.sh stale <record> <H2>` prints the stale rows. The head-bound rows (R01 to R04, R13) always rerun, because they test the head itself. So a docs-only or tests-only fix reruns four cheap rows and leaves the install rows valid; a fix under `src/superclaude/` reruns R05 to R10 and R12, plus any X row whose globs it touches. The fixed row always reruns. One check of the glob against history: the PR 646 defect lived in `same_content` in `src/superclaude/cli/install_keep.py:20` (read today, now fixed with `filecmp.clear_cache()`), which `src/superclaude/**` covers. Whether the rule is too coarse or too fine for other fixes is UNVERIFIED.

**Per rerun.** The skill posts a new result comment on the same sub-issue (reopening it), builds a new record for `H2` (section 8), and the old record is left in place, now stale by sha, so `release` reads NO_GO for any head except the newest record's. Cap: three fix rounds per candidate, then the owner decides to supersede or continue (a limit chosen to stop endless loops, not derived; UNVERIFIED).

**When fixes flow back to daily, and who.**
- **Candidate released:** the `release` skill's merge-back does it. The release branch is merged into daily after the tag; it contains every staging fix, as PR 1250 did after promotion 1248 (FGC 4.2). This skill does nothing. **Alignment with brief 3:** it must name the staging fixes in the merge-back PR body; this skill supplies the list (the `fixes` field of the record).
- **Candidate superseded or abandoned:** this skill does it, as a PR from staging to daily as a merge commit, before the next promotion. The check in promote step 1 (non-merge commits on staging that daily lacks, `git log <staging> --not <daily> --no-merges`) makes that mandatory, so a fix cannot be lost by a new promotion. The owner may instead say "drop the fixes" (recorded).
- **Rejected alternative:** cherry-picking each fix to daily when it merges into staging. It duplicates commits and creates conflicts when daily has moved. Cost accepted: daily carries the defect until the candidate is released.

## 7. Coder test template (separate item for the Coder repo)
**Decision: the pin moves by a dispatch input, not a daily monitor.** A cron monitor lags up to a day (the existing one runs 06:00 UTC), but R14 must test exactly the recorded head (FGC 5.2). So the Coder change is a workflow with a `workflow_dispatch` input `sha` that edits the staging template's `ARG IRONCLAUDE_GIT_SHA` line and opens a bump PR a person merges, the same trust model as the main template. After each promotion and each fix merge, this skill prints the exact dispatch command and the sha; whether it may run it itself is open question 5 (the Coder repo has no rulesets on the free plan, FGC 5.2, so a token could write to it; I do not assume the skill holds one).

**Coder-repo item (all from FGC 5.4, planning list only; nothing was changed):**
1. New template folder, a copy of the 99 files of `templates/VSCode-AIDev02/`, with its own `image/Dockerfile.coder` pin line. Name is the Coder owners' choice. UNVERIFIED: whether Terraform can share one `image/` folder across two templates.
2. `.github/workflows/coder-template-main.yml` and `coder-ci-push.yml`: the template name is hardcoded about 20 and 15 times; decide push-on-merge (the path other names take) versus the proof path.
3. A new workflow with the `sha` dispatch input (or a manual edit PR per promotion). `ironclaude-upstream-monitor.yml` stays pointed at the release branch and is not touched.
4. Contract tests: `test-48-ironclaude-provenance.sh` and its fixture allow exactly one concrete pin and hardcode the path; `test-74` and `test-75` (block sync) need the same decision.
5. `renovate-global.json5:105` follows one exact path; the new Dockerfile is left unfollowed on purpose, since staging must not track the release branch.
6. `coder-automation-routes.yaml` and its inventory test, `CODEOWNERS` (4 hits), `ironclaude-pipx-probe.yml:95`; operator docs (`aidev02-operator.md`, `upstream-monitor.md`).
7. UNVERIFIED: whether non-admins can create workspaces from a second template; how the image tag behaves with two templates on one host; the roles of `releases.json` and `expected.txt`.

Rollback of a wrong staging pin: re-run the dispatch with the right sha; the main template is untouched.

## 8. The Release Candidate Record
**Decision: the record is a comment on the parent issue, one new comment per decision, newest wins.** Not a file: a commit to staging would move the head the record describes. Not the issue body: it is editable with no history. A comment has an author and a time, and `release` can read it with `gh issue view --json comments`.

**Fields (`templates/record.md`, one fenced block after the marker `<!-- sc:release-testing:record sha=<40hex> -->`):**
```
rcr_version: 1                scorecard_version: 1
candidate_issue: <N>          tier: light|full   signals: [<globs that matched>]
staging_head: <40hex>         tree: <40hex>      daily_sha: <40hex>     baseline_sha: <40hex>
rows:  - {id: R06, result: PASS|FAIL|SKIP|FLAKE|WAIVED, tested_sha: <40hex>, issue: <N>, transcript_sha256: <64hex>}
waivers: - {id, reason, by, date}          fixes: - {pr, merge_sha}
score: <n.n>   pass_mark: 90   blocking: [<row ids>]   missing: [<row ids>]
verdict: GO|NO_GO|SUPERSEDED   owner_go: yes|no   decided_at: <UTC>
```
`owner_go: yes` is written only after the owner says go in chat (a person's own message, as WC-3 defines it); the script cannot verify that, which is a limit I state, not remove.

**How `release` reads it (mechanical).** `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh read --head <staging head> [--issue N]`, the same pattern as the coordinator calling `branch-landed.sh` (`WORKER-CONTRACT.md:458`). It prints one line: `GO`, `NO_GO`, `STALE`, `NONE` or `UNKNOWN`, plus `key=value` fields, and exits 0 only for `GO`. The checks, in order:
1. Find the parent: `--issue`, else `gh issue list --search "Release candidate <sha7> in:title"` then confirm the body marker holds the full sha (search indexing delay UNVERIFIED).
2. Take the newest comment with the record marker whose author is the parent issue's author. The repo is public, so anyone can post a fake record; the author test is the only defence, and it assumes agent runs use the owner's login. Reject a comment edited after creation (GraphQL `lastEditedAt`; whether the `gh --json` form exposes it is UNVERIFIED).
3. `staging_head` equals the live staging tip (`git ls-remote`) and `<head>^{tree}` equals `tree`. A different head gives `STALE`.
4. Recompute the score and the rules of section 5 from the embedded `rows`; a mismatch with the stored `verdict` gives `UNKNOWN`.
5. `verdict: GO` and `owner_go: yes`.
So a fix that lands after the record makes it `STALE` with no extra step: the exact-commit rule of brief 3 holds by construction. A read failure is `UNKNOWN`, never `GO`.

**Alignment asks for brief 3.** (a) Call `record.sh read` as its first step and stop on anything but `GO`. (b) Close the parent with a comment "released in vX.Y.Z" after the tag. (c) Put the `fixes` list in the merge-back PR body. (d) Keep G1, G3, G4, G9 and G2 on the merge commit; this skill supplies only the preview of G2.

**Closing issue 429's gate.** Per candidate: the record is the report card. For the issue itself: 429's own step 5 asks for one end-to-end run plus negative checks. So `tests/skills/test_release_testing_protocol.py` must include the negative cases (a missing row, a stale sha, a transcript hash absent, a NW failure under a 94.4 score, a third waiver, a forged record from another author) and a rehearsal in a scratch repository must run one candidate. Then `/sc:closeout` closes 429. Until both exist 429 stays open.

## 9. Boundary with post-release
**Proposal for brief 4 to accept or counter.** What the evidence says: `/sc:post-release` is documented as follow-through, not a gate (`SKILL.md:41`); its D and E guides were paper at authoring time and its writers ran only tiers A and B (R5:80); 6.0.0 skipped D and E by decision 6.6 (R6:129-135); and nothing blocks a release on them.

| Part | Owner after this change | Why |
|---|---|---|
| Running a test before the tag, including hand steps | release-testing (rows R22, R26, R27, sub-issues) | A test after the tag cannot block (that is issue 429's whole point) |
| Writing new D and E hand-test guides per release | **moves out of post-release.** No new guides are written. A human row copies the steps of the existing 5.0.0 guide for the changed area (guide id and step ids in the sub-issue body) | Ratifies what 6.0.0 already did; avoids a second source of test steps |
| Old guides under `docs/testing/v5.0.0/` | stay as source material, read-only | Dead ones (D04, D10, D11, D13) are not copied |
| Workstreams A (user docs), B (technical docs) | post-release, unchanged | Paper checks on a tag, no overlap |
| Workstream C (install proved by a real run) | post-release, kept, but it **tests the tag URL, not a sha**; it may read the record and skip scenarios the record shows PASS for the same tree | R05 to R08 test a candidate sha before the tag; C proves the published tag installs from GitHub |
| `post_release_command_contract.yaml` eval | post-release | Wiring only |

Counter I would accept: keep D and E authoring in post-release as an optional workstream the owner turns on, fed by the record's changed-area list. I reject keeping both, because two writers of test steps drift.

## 10. Registration list
From FSM section 4, with the two facts I rechecked marked (R). Edit `src/superclaude/` only; run `make sync-dev` then `make verify-sync`; never stage `.claude/`.
1. `src/superclaude/commands/release-testing.md` (starts `---`, `name: release-testing`, about 95 lines, `## Activation` names `Skill sc:release-testing-protocol`) and `src/superclaude/skills/sc-release-testing-protocol/` (section 1).
2. `src/superclaude/core/HOW-WE-WORK.md`: one routing row ("test a release candidate before it is released"), then copy it byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table in `core/CLAUDE.md` does not change.
3. `tests/recommend/test_routing_refresh.py`: add `"release-testing"` to `_POST_REFRESH_ADDITIONS` (R: the set at line 37 lacks it, so the test fails until then).
4. `tests/core/test_how_we_work_routing_table.py`: `_EXPECTED_IDS` for a new row id; `_OTHER_COMMANDS` only if the row goes in the Other table.
5. Worker eligibility: add the command to `WORKER-CONTRACT.md:24` and to `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py` (R: tuple at lines 974-986); add the new scripts to its pinned-`gh`-lines check if the owner wants them covered.
6. New tests, patterned on `tests/commands/test_closeout_command.py` and `tests/skills/test_closeout_protocol.py`: frontmatter, Options rows, Activation text, Will Do bullets equal in command and skill, no `src/superclaude/` path. Plus mine: every id in table 1 sits in exactly one criterion; every id in table 2 exists in table 1; no script holds a branch name; the negative cases of section 8 run against `record.sh`.
7. `CHANGELOG.md`, `docs/user-guide/commands.md` (row and section), `docs/designs/sc-release-testing.md`, the count line in the developer guide.
8. Not needed: plugin copies of the command (only six commands are parity-tested, `commands/README.md:9`); no `make` target to register.
9. Before the PR: `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`; open it with `/sc:pr-submit --monitor 3`. The "Generator-Constraint Considered" section applies only if a gate or validator file is touched; `record.sh` is not one of the paths the CI check names, UNVERIFIED against the memory note.
10. **Belongs to other work, listed so it is not lost:** `release-procedure.md` and `tests/docs/test_release_procedure.py` (brief 3); the staging ruleset, `test.yml` triggers and `test_branch_protection_rulesets.py` (identity slice 1, P1 and P2).

## 11. Deliberately left out
- A test runner, dashboard, score database, plugin system (brief 3 section 3). Each test is a sub-issue with a checklist.
- A mechanical merge pause or a ruleset toggle. None exists (FGC 4.3), the only toggle removes protection, and the bookmark makes it unnecessary.
- Fast-forward promotion (direct push, fails with staging fixes). Fetch-and-reset tricks.
- `/sc:issue --create --parent`. Cost of a flag in a 242-line skill, a Duplicate judge on near-identical issues; file separately if wanted.
- New labels, blocked-by links between tests, the watcher trigger label (each either breaks claims or is not allowed).
- The record as a repo file or an edited issue body (moves the head; no history).
- Fitting weights or a statistical model. There is no data to fit; I label them judgment instead.
- Partial credit inside a row, per-row point weights, a time budget per row beyond the unrun 8 Dec estimates.
- Dead tests: RB1 scans of retained records, RB6, RB7, RB10, RB11, RB16 (section 4), and guides D04, D10, D11, D13.
- A row for macOS or arm64 (untested in 5.0.0, I354:1527). It fits row R28 when the owner names it.
- A dry-run mode: `promote.sh check` and `record.sh score` are read-only and are the dry run.
- Abort and rollback of the release itself, the tag, the merge-back PR text (all `release`, brief 3); docs follow-through (post-release).
- An `--unattended` mode (never-as-worker, section 1) and Coder internals beyond section 7.
- Copying `skill_template.md` (an old scaffold for removed commands, FSM section 4).

## 12. Open questions for the owner
1. **Bump before promotion?** Recommend yes: the prep PR merges on daily first (today's practice, `release-procedure.md:67-75`), so what is tested is what is tagged. Yes: brief 3 moves release-prep ahead of testing. No: prep becomes a fix PR into staging and reruns the install rows each release.
2. **Fourth script (14 files, 4 scripts)?** Recommend accept. Accept: install scenarios are scripted and repeatable. Refuse: drop `install-run.sh`, the agent hand-runs scenarios from the template, and the known hazards come back each run.
3. **Approvals on staging.** Recommend zero required, owner's go is the approval. Zero: promotion and fix PRs merge without a second person (as PR 1248 did). One: every promotion needs a second reviewer or an admin bypass, slower and more audit trail.
4. **Bookmark name `candidate-<sha7>`.** Recommend allow it, as a name pattern outside the identity file. Allow: promotion of any daily commit with no pause. Refuse: promote only the daily tip with a human freeze notice, which nobody has shown to hold (BRM:156).
5. **May the skill run the Coder dispatch itself?** Recommend no, print the command. No: one extra manual step per fix. Yes: faster loop, but the skill then holds a token for the Coder repo.
6. **Pass mark 90 and a cap of 2 waivers.** Recommend both, to be revised after the first three candidates. 95: one miss in the light tier fails. 80: a missing live check could pass the score (the blocking rules still stop it).
7. **First real candidate as a scratch-repository rehearsal** (as issue 826 did) before issue 429 closes. Recommend yes. Yes: finds `--parent` and record-reading problems cheaply (P5). No: the first real promotion is the rehearsal.
8. **Who runs agent rows?** Recommend the skill's own session. Own session: works today. Workers: needs the coordinator to brief a worker for a runbook, UNVERIFIED as allowed by `WORKER-CONTRACT.md`.
9. **Tier signals and the 50-PR size trigger.** Recommend keep the table, treat 50 as a guess. Keep: tier follows the diff. Drop the size trigger: only paths and the owner choose, so a large docs-only release stays light.
