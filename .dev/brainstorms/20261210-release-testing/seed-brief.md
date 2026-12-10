---
topic: "@/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/02-release-testing.md (brief 2: the release-testing skill, before the release)"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-10T00:20:00+00:00
---

# Seed Brief: release-testing

(Dialogue ran in auto-proceed mode: no `--interactive`, so the answers below are taken from the brief, its shared context, and issue 429. Each is marked as taken from a source, not from the owner.)

## Problem Statement

IronClaude has decided on three long-lived branches (daily, staging, release). Today a release is one pull request from the daily branch to the release branch, and the testing around it is manual and scattered: the v5.0.0 runbook RB1 to RB17 (issue 354), hand-test guides D01 to D16 and E01 to E02 written by `/sc:post-release`, and an open request (issue 429) for a pre-sign-off real-world and abuse test gate with a scorecard. Nothing promotes a chosen commit into staging, files the tests as work items, scores the result, or hands the `release` skill a go or no-go record. The job is to design the smallest `release-testing` skill (command `/sc:release-testing` unless naming says otherwise) that does all of that, with agents doing the steps and the owner deciding when to promote and whether to go.

## Known Context

- Source: `.dev/coordinator/release-plan-20261208/briefs/00-SHARED-CONTEXT.md` (binding rules) and `02-release-testing.md` (the seven things it must do). Briefs 1 (identity file), 3 (`release` skill), 4 (post-release update) are siblings. The Release Candidate Record is the contract with brief 3.
- Branch decisions already made (shared context section 1): no per-release branches, no candidate tags, no freeze of daily, only a short merge pause during promotion. Fixes found in staging are PRs into staging, then flow back to daily. Release merges staging into release as a merge commit.
- Branch names are never typed into skills; roles are used (daily, staging, release). The identity file design (brief 1) decides how names return.
- GitHub sub-issues: the Issue type has `parent` and `subIssues` fields (checked 9 Dec by GraphQL). The exact `gh` or REST way to create them is UNVERIFIED.
- Issue 429 asks for: agent-run real-world tests, human-delegated runbook issue, misuse and abuse QA, a versioned scorecard with a minimum score and non-waivable blocking checks, and unverified or missing evidence blocking sign-off (its 23 Nov review comment lists these).
- Size ceilings: `SKILL.md` no longer than `sc-closeout-protocol` (127 lines, 13 files, 3 scripts) unless a reason is written; command file about 100 lines; scripts only where a step must be deterministic. Model skills: `sc-closeout-protocol`, `sc-issue-protocol`, `sc-pr-submit-protocol`, `sc-sweep-protocol`.
- Do not build a test runner, dashboard, score database or plugin system. Each test is an issue with a checklist. Do not duplicate `release` or `post-release`.

## Constraints

- Read only: post nothing to GitHub, no commit, push, merge, tag or branch change; write only under this worktree's `.dev/`.
- Plain English, no em or en dashes, cite file and line, mark unchecked items UNVERIFIED.
- Design must end with a "Deliberately left out" list.
- Must say what has to be registered when a command and skill are added (command, protocol skill, `HOW-WE-WORK.md`, plugin copies, `make sync-dev`, `make verify-sync`, tests).
- The Coder repo change is listed as a separate item for that repo; Coder internals are not designed here.
- Sub-issues must be claimable by the existing issue pipeline (`/sc:issue --claim`) and workers.
- No questions to the owner during the run: open questions go in the summary with a recommendation and one line per answer.

## Success Criteria

- Every one of the seven items in the brief has a stated, smallest answer: promotion steps; parent and sub-issue creation; the test catalogue as a table in a template file; scorecard with pass mark and never-waivable checks; fix loop; Coder test template pin change; Release Candidate Record and issue 429 gate closing.
- The catalogue says for each test: what it checks, how, agent or human, where it runs, evidence, whether it blocks, and whether it runs on every promotion or only bigger or riskier ones, and how that is chosen from the release's own changes.
- The Release Candidate Record fields agree with brief 3's "refuse to start without a go record for the exact commit now on STAGING".
- The boundary with `post-release` (who owns hand-test guides) is stated so brief 4 can accept or counter it.

## Open Questions

1. Promotion: merge commit or fast-forward into staging; where the version bump and changelog PR land (before promotion on daily, or on staging); what happens to the previous candidate.
2. Sub-issue creation: `gh` support or GraphQL `addSubIssue` mutation; does the existing `/sc:issue --create` take a parent?
3. Which tests run on every promotion (the light row, five install and upgrade checks) and which only on bigger or riskier ones; how risk is read from the diff.
4. Scorecard: criteria list, minimum score, non-waivable checks (security, data loss, upgrade path), how unverified evidence counts.
5. Which fixes rerun which tests; when fixes flow back to daily and who does it (this skill or `release`'s merge-back).
6. Where do hand-test guides D and E belong: here, or still in post-release.
7. Where the Release Candidate Record lives (issue body, a file in the repo, a comment) so `release` can read it mechanically.

## Enrichment Context

Full digest: `enrichment/codebase-context.md`. Sources: `enrichment/facts-skill-model.md`, `enrichment/facts-test-catalogue.md`, `enrichment/facts-github-coder.md`. Research was off (`--research none`).

- **Skill shape.** Closeout is the lean model (127 lines, scripts do reads and guarded writes, model fills one verdict file, fixed result block). A new pair is `commands/release-testing.md` plus `skills/sc-release-testing-protocol/`. Registration includes the routing row, a copy in the plugin guide, `_POST_REFRESH_ADDITIONS` (a test fails until added), worker eligibility, CHANGELOG and user guide.
- **Sub-issues.** `gh issue create --parent N` and `gh issue edit --add-sub-issue` exist; fields are live on this repo; a real create was not run (UNVERIFIED). `/sc:issue --create` has no parent flag. A claim is stopped by an open blocked-by link but not by a sub-issue link.
- **Catalogue inputs.** RB1 to RB17: 11 carry over, 4 partly, 2 dead. Guides D01 to D16 and E01 to E02 exist only for 5.0.0 and several are for removed commands. Gates G5, G6, G7, G8 are tests; G1, G3, G4, G9 are merge-time. The earlier brainstorm's light row (five checks, about 0.5 to 0.75 hour) and full tier (about 3.5 hours) were never run. What found real defects: real runs in a throwaway HOME and real measurement. No misuse or abuse test has ever been run.
- **Branches.** No `staging` branch, ruleset or workflow trigger exists. No ruleset requires status checks. No merge pause mechanism exists; the head pin is the only guard, and a PR head must be a branch (a bookmark branch at the chosen commit is the way to promote an older commit).
- **Coder.** One pin line (`Dockerfile.coder:289`), edited by a daily monitor that follows the release branch. A staging template needs a second folder and about 6 file groups of Coder-repo edits; several points are UNVERIFIED.
