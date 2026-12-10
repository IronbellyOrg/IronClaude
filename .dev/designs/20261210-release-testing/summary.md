# Release testing: the plan in plain English

For the owner. Written 10 Dec 2026, revised the same day after your orders on testing coverage, scoring and pull requests. The full design is `design.md` in this folder (section numbers below point into it). Nothing has been built, posted or committed by this plan.

## 1. What it is

A new command, `/sc:release-testing`, that an agent runs between "development work is ready to release" and the `release` skill. It takes one commit from the development branch (where day-to-day work lands), puts it on the staging branch (where one release candidate is tested), files one GitHub issue per test, gets the tests run, grades the results, and asks you for go or no-go. It writes the answer in a fixed form that the `release` skill checks before it merges anything. It does not bump versions, tag, or write the hand-test guides; the version bump belongs to the development branch before promotion, the tag to `release`, and the user and technical docs to `post-release`.

Size, stated plainly: the first design had 16 tests and weights. After your orders it has a regression check for every shipped surface, so `design.md` grew to about 107 KB (about 510 lines, from 70 KB). The skill itself stays small: 11 files, three scripts of about 600 lines, against `sc-closeout-protocol`'s 13 files and 1,575 script lines. The step text for the tests lives outside the skill, in `docs/testing/release/`. Section 15 of the design lists every cut with a one-line way to put it back.

## 2. What it tests now (design section 5)

You said the 16 tests did not check that the skills, commands, agents, hooks and CLI we ship still work, and that release 5 was tested for exactly that. I counted what ships today: 38 commands, 30 skills, 45 agents, 23 hooks and 19 top-level CLI commands (85 runnable leaves), plus the installer and upgrade paths, the MCP setup, ccsession, the routing guide and the plugin copy.
- **The catalogue** groups all of it into 18 surface groups (routing and help, plan and implement, review and reflect, troubleshoot, ideation and panels, pull requests and git, issue pipeline, coordination, swarm, eval, code quality, code graph, research, specialist agents, freshness hooks, guard hooks, ccsession, installer and MCP) plus 13 cross-cutting rows (CI green, build, fresh install, upgrade, `update.sh`, six safety checks, plugin copy, and the review of the promotion pull request). A candidate has up to 49 test issues: each group gives one row for the agent steps and one for the live-session steps.
- **The plugin copy is already stale** (48 of 143 files that have a twin differ today), so its row compares against a written baseline list and fails only on new drift; the safety scan for `gh` calls without `--repo` works the same way (about 42 lines to fix or list on day one).
- **Carried forward from release 5:** of the 35 old items (the issue 354 runbook RB1 to RB17 and the hand-test guides D01 to D16 and E01 to E02), 29 stay (7 as written, 22 refreshed for 6.x) and 6 are dropped because they only tested things that no longer exist (sprint, roadmap, tasklist, cli-portify, save and load, the task-file route). Eight groups had no guide in release 5 and get new step text.
- **No surface can ship without a row.** One new test fails the build when a shipped command, skill, agent, hook or CLI command is in no row, when a row names something that no longer exists, or when a named item has no step text.
- **Three tiers.** Tier A is read-only checks, Tier B runs in a throwaway home folder (agents do both). Tier C needs an interactive live Claude Code session (an agent session in the Coder test template once it exists, or in a stand-in, or a person), never headless `claude -p`, following your standing ruling of 16 Nov. So the steps that exist only as headless or proxy runs are not run: the reflect scorer and proxy steps (D12 17 and 18), the swarm proxy step (D14 17) and the codegraph token measurement. They stay in the step files marked "not run: 16 Nov ruling" so the gap is visible. The long interactive `/sc:workflow` and `/sc:implement` run (D06 Steps 7 to 9) stays, because the guide runs it in an interactive session; question 17 lets you drop it. The `real` eval suite is not run either, for another reason: its real executor is not wired yet, so a run proves nothing.
- **Time, nothing measured yet:** about 7 hours of agent work for Tier A and B (about 2 hours elapsed with 4 helper agents), about 7 hours of interactive live-session work for Tier C, up to about 15 with the two long runs (the long implement run and the real pull request steps). A person must do: the real pull request steps on a sandbox (D07), the throwaway GitHub issue test (D05), the LiteLLM gateway step, the Orca step, the model-data publish steps, every approval or bypass of a pull request into staging, and any live row when no live session exists, about 2 to 3 hours in all (mostly counted inside the live figure). The rehearsal must record real times.

**What a full pass costs, per candidate (design section 5, D5.9; nothing measured, the rehearsal must record real figures).** One run files up to 49 test issues and posts one evidence comment on each. It uses one orchestrating session for the whole run, up to 4 helper agents for the agent steps (about 7 hours of agent work, about 2 hours elapsed when they run in parallel), and one interactive live session for the live steps (about 7 hours, up to about 15 with the long implement run and the real pull request steps), plus one pr-submit run for the promotion pull request and one for each fix pull request (each waits up to about 10 minutes for the reviewers). That is about 14 to 22 hours of session time one after another, or about 9 to 17 hours elapsed with helpers. A person's 2 to 3 hours (the real pull request steps and the approvals) are partly inside those figures, not on top. A fix reruns only the rows whose area it touched (UNVERIFIED), and the loop allows at most 3 passes, so the worst case is three times the figure if almost every row reruns. The token cost has not been measured; with no headless runs it is the cost of interactive sessions.

## 3. How the grading works now (design section 6)

The weights 3, 2 and 1 and the pass mark of 90 are gone, as you ordered.
- Every result carries findings graded by consequence: **Blocking** (changes a decision, a deliverable is missing, or a safety problem), **Medium** (a real weakness that blocks nothing), **Note** (form only). When unsure, it grades Blocking.
- The verdict is PASS or FAIL, decided only by Blocking findings, and a script computes it (nobody types it). A missing, skipped or stale result is a failure, not a pass.
- The fix loop is capped at 2 fix cycles (3 passes). After that it stops and gives you the open Blocking findings; it never runs a fourth pass.
- Medium findings are listed as follow-ups and you are asked once whether to open one issue for them.
- A waiver needs a written reason, is tied to one commit, and is never allowed on the safety rows (CI green, the three install and upgrade paths, and the six safety checks). I went one step further: a finding graded Blocking for a safety reason is never waivable on any row (for example a guard hook that fails open); question 16 lets you relax that. Every waiver is printed before the go and kept in the record.
- A test that was never filed counts as missing: the script builds the list of expected tests from the catalogue, so a candidate with no test issues cannot pass.
- A coverage scorecard (version 1) is kept per group: selected, passed, failed, waived, missing. That is what issue 429 asked for in place of a minimum score; design section 20 maps every one of its 15 asks to where the design meets it, and says plainly that the numeric minimum is replaced by full coverage plus zero open Blocking findings, on your instruction.
- One limit: the session that ran a row grades its own finding. The evidence is commands with exit codes, and you see every Blocking, waived and Medium item before the go.
- **The check `release` runs is unchanged** (same command, same output line, same four refusal reasons). Inside the record, a failing verdict is now spelled FAIL instead of NOT_PASS and the score fields are replaced by the coverage table.

## 4. Pull requests and pr-submit (design section 19)

Every pull request now goes through `/sc:pr-submit --monitor 3`, including the promotion pull request. The problem: at level 3 pr-submit pushes fix commits to the head of the pull request, and a promotion pull request must stay exactly the tested commit. Today nothing marks a pull request as "head must not change".
- **Smallest change, one new option `--frozen-head`.** With it, `--monitor 3` is still typed but pr-submit behaves as at level 1: it waits for the reviewers, verifies and records findings, makes no edit, push, reply or draft change. It also skips its plan gate for such a pull request (you can drop that part). About 15 lines of code, 10 new tests, and the text and docs, as its own pull request built before the first promotion.
- **Findings on a frozen pull request** are recorded (run log and the review row R1), and any fix goes as a separate pull request into staging, or the candidate is dropped and a new commit is promoted. pr-submit only rebases at level 0, so no rebase guard is needed. If Augment declines a very large promotion pull request, one review comment may still be posted; the head does not change.
- **A backstop exists already:** the merge is pinned to the tested commit and refuses a moved head.
- Piece 3 (release) cites this section for the release pull request and the merge-back. The lines in the release procedure that say not to use pr-submit for those are piece 3's edit.

## 5. What it does, step by step

1. **Reads the branch names** from the identity file (roles development, staging, release; the remote is the typed name `origin`). If one is missing it stops and says what to add.
2. **Opens the candidate** after six read-only checks (staging exists, the commit is on development and not already on staging, version files agree and the changelog's unreleased section is empty, the release branch is inside the commit, and staging would get exactly that content). It creates the parent issue, which is the only lock and memory.
3. **Promotes.** It pushes a short-lived branch `promote-<sha>` and a temporary checkout of it (your own checkout is not switched), the session opens the pull request with `/sc:pr-submit --monitor 3 --frozen-head`, the script waits up to 30 minutes for the checks, stops for an approval or your bypass (it never approves its own pull request or uses the admin flag), merges as a merge commit pinned to that commit, and verifies the result.
4. **Files the tests** (up to 49 sub-issues) and runs them; agents post one evidence comment per row after a script checks the commit and rejects secrets.
5. **Handles failures** with a bug issue and a fix pull request into staging (also needs an approval, so the fix loop waits on a person each time); only rows whose area the fix touched rerun.
6. **Grades, shows you the record in plain words, asks for go or no-go, writes the record,** and prints the one-line check for `release`.

## 6. What it needs first (the skill does none of these)

- **P1 to P3, staging itself:** the branch, a copy of the development ruleset (one approving review, code-owner review, admin bypass by pull request), and the `Tests` workflow listing staging.
- **P4,** the identity file from piece 1. **P5,** the Coder test template (separate Coder-repo item). **P6,** one rehearsal on a scratch repository, which also measures the time of each tier.
- **P7,** the `--frozen-head` change to pr-submit. **P8,** the 18 step files in `docs/testing/release/` (8 of them need new text).

## 7. What was cut, and why (design section 15)

The 8-row resume table, `--supersede`, `flowback`; the ancestor rule; half the refusal reasons; re-checking evidence inside the record check; the weights, the 90, the light and full sets and the 50-commit signal (replaced by your orders); a waiver cap; the rows S1, S2, M1, M2 and H1 as separate rows (folded into groups); a second grading agent; a hook that blocks pushes to a frozen head (the pinned merge already refuses); the other two pr-submit designs (a branch-name rule, a new state); a fourth install script; the hand-test guides D and E.

## 8. The questions: the answer I assumed, and what flipping does

1. **Version bump and changelog:** on development before promotion (you confirmed). After the tests instead: the tested tree is not the shipped tree.
2. **Staging approvals (you answered):** the same as development's. Dropping the rule: the skill could merge its own pull requests, with nobody reviewing.
3. **Merge pause:** none. A notice is one line in the pull request.
4. **Fourth install script:** not yet. Yes: a 12th file and a 4th script.
5. **Closing issue 429:** after the negative cases and one rehearsal. At merge: the gate has never run.
6. **Pass mark, waiver cap:** replaced by your order. Restoring the weights and 90 is a change to the build step only.
7. **Coder pin dispatch:** the skill prints the commands, a person runs them.
8. **Review of a flow-back pull request (and any into staging):** your bypass by hand, no second person exists. Requiring a named second person: a one-agent run waits.
9. **Live rows before the Coder template exists:** stand-in; with no live session those rows are missing and only your waiver with a reason clears them.
10. **Tier signals and the 50 commits:** dropped; every candidate gets the full pass.
11. **Human steps an agent could claim:** accept the limit.
12. **Rehearsal first:** yes.
13. **New: run the live steps headlessly with `claude -p`?** **No** (corrected after your note): Tier C runs in an interactive live session, never headless, as your 16 Nov ruling says. The flip is Yes, headless: a runner could drive Tier C with no session and the reflect and swarm proxy steps and the token measurement could run, but that conflicts with the 16 Nov ruling and costs API tokens.
14. **New: who grades a finding?** The session that ran the row. A fresh grading agent per Blocking finding is the alternative.
15. **New: does `--frozen-head` skip pr-submit's plan gate?** Yes. Keep it: a promotion can stop on plan packages gated earlier.
16. **New: is a Blocking safety finding waivable on a row that is not a safety row?** No, never (stricter than your order). Yes: only the 10 safety rows are unwaivable.
17. **New: keep the long interactive `/sc:workflow` and `/sc:implement` run (up to about 3.5 hours)?** Yes (it is interactive, so the 16 Nov ruling does not forbid it). No: saves the time and tokens, and `/sc:implement` is then covered only by the cheap checks.

## 9. What I could not check

`gh issue create --parent` end to end; whether a worker can run a test; that `--frozen-head` keeps pr-submit from pushing (it is a rule the model follows, and the skipped plan gate is untested until built); that an agent can drive an interactive live session in the Coder template or a stand-in (if none can, a person must run every live row); every time estimate (sums of the 5.0.0 guides' own estimates); git 2.38 or newer everywhere; that `gh api user` works with the agents' token; every Coder-repo fact. The full list is design section 17.
