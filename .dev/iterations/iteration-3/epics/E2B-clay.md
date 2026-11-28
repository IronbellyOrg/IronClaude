# Iteration 3 work file (addendum): Clay, epic E2B

Generated Sat 28 Nov 2026 by `scripts/addendum-files.py` from the Iteration 4 work map, for the nine issues of epic E2 that Clay moved from Iteration 4 into Iteration 3 on 28 Nov 2026 (board Iteration field set to Iteration 3, assigned to Clay; milestone unchanged). This copies the workflow of `E2-clay.md` unchanged. Repository: `IronbellyOrg/IronClaude`, base branch `integration`. Iteration 3 ends Sunday 6 December.

## 1. Kickoff prompt

This file and the story files live in IronClaude at `.dev/iterations/iteration-3/`, on `integration`, once the pull request that adds this addendum has merged. Clay starts the epic by opening a new Claude session in an IronClaude checkout of `integration` (after `git pull`) and pasting this:

```text
You lead epic E2B for Clay in IronbellyOrg/IronClaude, iteration 3 (addendum). Read .dev/iterations/iteration-3/epics/E2B-clay.md from top to bottom, then run it exactly as its section 4 says. Keep your progress in .dev/iterations/iteration-3/progress/E2B.md, one line per story. Never merge a pull request. Ask Clay only where this file says the owner decides.
```

## 2. What Clay approves by starting this file

- Claiming each issue below on GitHub, one Orca worktree and one agent per story, in the lanes of section 5.
- For each story: committing on its own feature branch from `integration`, pushing that branch to `origin` (or, with the owner's go in step 1, the branch of the open pull request the story continues), and opening or attaching its pull request with `/sc:pr-submit --monitor 3`, which also pushes the fixes it makes for review findings and failing checks.
- For a story whose route says so: a comment with its evidence on its issue, closing that issue, filing the new issues the route names, and the writes the story's route or decisions name on other repositories (for example rulesets), each only after the checks they give.
- After a story is closed out: removing its worktree with `/sc:worktrees retire issue-<issue> --apply` (section 7, step 13), only when the dry run says its work is safe.
- Not approved: merging (the owner merges, and never with a failing check), pushing to `integration` or `master`, closing an issue outside the story workflow, and any change outside the story's issue.

## 3. Epic goal

The model ids, aliases and tiers are consistent and documented, the coordinator's error recovery and the claim estimate are in place, the spec-panel variants are re-reviewed, and the v5.0.0 impact runbook is reviewed.

## 4. How to run this epic (for the lead session)

1. Check that the files are on `integration`: `git ls-tree origin/integration .dev/iterations/iteration-3/stories/` must list the story files. If it lists nothing, stop and tell Clay: the pull request that adds this folder has not merged yet, and every story agent starts in a worktree made from `origin/integration`.
2. Read this whole file before starting anything.
3. Look at section 5. Every lane whose first story says **Start when: now** can start at once: start one agent for each, in parallel, except that, within each group of stories that edit the same file (section 5), only one runs at a time.
4. Before you start any story, run its **Start when** check and its **Shared files** check. Start it only when both pass. A story that fails a check waits; check again whenever a pull request merges.
5. To start a story, follow the story workflow in section 7, steps 1 and 2: you make its worktree and start its agent with its story file. The agent runs steps 3 to 10 itself.
6. How you and an agent talk: the agent writes `.dev/issues/<issue>/result.md` in its worktree and says in its terminal what it did and what is left, or that it is waiting (for a plan approval or an answer). Read its terminal and that file with the `orca-cli` skill. To give it an answer or the owner's go, type into its terminal with the `orca-cli` skill.
7. When a story's pull request has every check green and every review comment handled, tell Clay it is ready to merge. After the merge, run step 12 (closeout) and step 13 (worktree cleanup), then start the next story in that lane.
8. A story marked **Plan approval: yes** stops after its plan. Show Clay the plan path; type the owner's go into the agent's terminal only after the owner says go.
9. Where a story's decisions or scope say a part needs Clay's answer at the start, ask Clay when that story starts and type the answer into the agent's terminal; the agent writes it into the story's decisions (section 7, step 4) and its pull request. Nothing else waits on anyone.
10. Section 6 lists what this epic needs from other people and what they need from it. Check it before each start.
11. Write one line per story to your progress file whenever its state changes: waiting, started, plan ready, pull request open, merged, closed.

## 5. Lanes: what runs at the same time, and what runs in sequence

Every story is first and only in its own lane here (the stories that follow them in Iteration 4 stay in Iteration 4), so every lane starts now and all nine can run at the same time, one agent each, except the shared-file stories: of the group #915, #922 and #926 only one is started and not yet merged at any time (in that order), and #901 starts only when its shared-file check passes.

| Lane | Stories, in order (owner) | First story starts | Runs with |
|---|---|---|---|
| E2B-L1 | #901 (Clay) | now | every other lane at the same time; shared-file story (group: #901, one at a time) |
| E2B-L2 | #354 (Clay) | now | every other lane at the same time |
| E2B-L3 | #915 (Clay) | now | every other lane at the same time; shared-file story (group: #915, #922, #926, one at a time) |
| E2B-L4 | #922 (Clay) | now | every other lane at the same time; shared-file story (group: #915, #922, #926, one at a time) |
| E2B-L5 | #879 (Clay) | now | every other lane at the same time |
| E2B-L6 | #761 (Clay) | now | every other lane at the same time |
| E2B-L7 | #721 (Clay) | now | every other lane at the same time |
| E2B-L8 | #877 (Clay) | now | every other lane at the same time |
| E2B-L9 | #926 (Clay) | now | every other lane at the same time; shared-file story (group: #915, #922, #926, one at a time) |

## 6. Between people

- #915, #922 and #926 all edit `MODEL-TIERS.md` and `review-tiers.default.json`: one at a time, in that order; #926 records the model-tier check once for all three.
- #915 is needed by #916 (Clay, stays in Iteration 4): #916 starts only after #915 is merged. #877 is needed by #734 (Clay, stays in Iteration 4): #734 starts only after #877 is merged.
- #901 edits the errored-state rule in `WORKER-CONTRACT.md`, as do #793, #734, #869, #918, #20013 and #788 (Iteration 4): the shared-file check of its story keeps them one at a time.
- #721 and #899 (Leandro) both change the claim summary template and the claim files: merge in order, and tell Leandro when #721 starts. #572 (Ryan) and #721 both touch the claim worker files (issue-worker-t1 and t2): run in sequence.
- #877 and #878 (William) both add or run the command front-matter check: whichever merges second runs the new check over the other's command files.
- #354 is also assigned on GitHub to IB-Lea and swill-ib. Step 1's assignee check would stop the claim: before starting #354, ask the owner to have those two removed from it (they remove themselves, or the owner runs `gh issue edit 354 --repo IronbellyOrg/IronClaude --remove-assignee <login>`).

## 7. The story workflow (every story, every step, in this order)

This is the workflow of the team's routing guide (`src/superclaude/core/HOW-WE-WORK.md`, sections 1, 3.2 to 3.4 and 3.11) and of the claim skill (`src/superclaude/skills/sc-issue-protocol/`). A story whose route starts with **Route (replaces steps 5 to 10)** has no code change: that paragraph replaces steps 5 to 10. Its agent may comment on and close its own issue as the route says; this is an exception to the claim launch prompt's rule that only the coordinator writes to an issue, and section 2 approves it.

Why the claim runs with `--pipeline none`: the launch gate is open since 25 Nov (pull request 851 set `GOVERNED_LEVELS_ALLOWED = True` after #442's live observations passed), but a launched claim cannot carry this file's decisions into the agent it starts. So the story's agent runs the claim and its next steps in its own session, which the claim skill allows for `--pipeline none`, and adds the decisions itself in step 4.

1. **Start check (lead).** Run the story's **Start when** command for each issue it names: each must print `CLOSED`. (Each of these is also a GitHub "blocked by" link, and since #848 the claim itself stops with `E-BLOCKED` while one is open, once your installed IronClaude has that change; this check stays the first line.) Run the story's **Shared files** command when it has one: it must print `[]`. If a check fails, the story waits. Then two more checks, for every story:
   - **Assignee.** `gh issue view <issue> --repo IronbellyOrg/IronClaude --json assignees --jq '[.assignees[].login]'` must list only your own login (`gh api user --jq .login`) or nothing. If it lists anyone else, the claim in step 3 would stop: ask the owner to have that person removed (they remove themselves, or the owner runs `gh issue edit <issue> --repo IronbellyOrg/IronClaude --remove-assignee <login>`), then start.
   - **Work already under way.** `orca-ide worktree list --json` (with the `orca-cli` skill) must show no worktree named `issue-<issue>`; if one exists, ask the owner before starting.
   - **Open pull request.** `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,title,body --jq '[.[] | select((.title + " " + .body) | test("(^|[^0-9])#?<issue>([^0-9]|$)")) | .number]'` must print `[]`. If it prints a number, that pull request already carries work on this issue: tell the owner, and do not start a second one. With the owner's go, the story continues on that pull request: make the worktree as in step 2 and type the pull request number into the agent's terminal; the agent checks out its branch (step 3), does only what it leaves undone (step 5), pushes to it (step 9) and attaches with `--pr` (step 10).
2. **Worktree and agent (lead).** With the `orca-cli` skill, create an Orca worktree for the issue from `origin/integration` and start a Claude agent in it, on the model tier its story file's **Expected route** names, with this prompt: `Follow .dev/iterations/iteration-3/stories/<issue>.md from top to bottom.`
3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/IronClaude` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim <issue> --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/<issue>/issue-summary.md` and `.dev/issues/<issue>/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/<issue>/issue-summary.md` under the heading `## Decided for this work (iteration 3)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/IronClaude`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's **Expected route** says what the steps should look like; if `next-steps.md` differs, follow `next-steps.md` and note the difference in your report. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** For a simple bug there is no plan: the diagnosis report goes straight to step 7. Otherwise the planning step (`/sc:workflow`) prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/IronClaude --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `integration`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `integration` or `master`.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base integration --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #<issue>` only when the pull request delivers the whole issue; otherwise `Refs #<issue>` and say what is left. Stay with it until every check is green and every review comment is handled, then report.
11. **Merge (owner).** The owner merges. Never merge with a failing check.
12. **Closeout (lead).** `/sc:closeout <pull request>`. It checks that the pull request merged and settles the issue, the work report entry and the Orca task. A story whose route closes its issue with no pull request skips this step.
13. **Worktree cleanup (lead).** From outside the story's worktree, run `/sc:worktrees retire issue-<issue>`. That dry run says whether the work is safe to remove. When it is, run `/sc:worktrees retire issue-<issue> --apply`: it saves the worktree's `.dev` files to the evidence repo and removes the worktree. When it says the work is not safe, keep the worktree and tell the owner why.
14. **Next (lead).** Start the next story in this lane (section 5), from step 1.

## 8. Stories in order of completion

### 1. E2B-F1-S1 [#901](https://github.com/IronbellyOrg/IronClaude/issues/901): [FEATURE] Coordinator pokes agents stuck or halted on API errors with a retry message

- **Issue:** [#901](https://github.com/IronbellyOrg/IronClaude/issues/901) [FEATURE] Coordinator pokes agents stuck or halted on API errors with a retry message
- **Feature:** E2B-F1 Coordinator operation: sweep, wake and restart in workspaces
- **Priority:** Medium (GitHub: unset); **complexity:** Simple; **kind:** enhancement; **size:** S
- **Lane:** E2B-L1, story 1 of 1 (#901)
- **Start when:** now.
- **Shared files:** this story edits `src/superclaude/core/WORKER-CONTRACT.md`, as do #793 (Clay), #734 (Clay), #869 (Leandro), #918 (Ryan), #20013 (Ryan) and #788 (Ryan), all still in Iteration 4 or later. Start only when `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,files --jq '[.[] | select(any(.files[]; .path == "src/superclaude/core/WORKER-CONTRACT.md")) | .number]'` prints `[]`, and no other story of that list is already claimed and open: for each of them that is still open (`gh issue view <n> --repo IronbellyOrg/IronClaude --json state --jq .state` prints `OPEN`), `gh api repos/IronbellyOrg/IronClaude/issues/<n>/comments --paginate --jq '[.[] | select(.updated_at >= "2026-11-26" and (.body | contains("<!-- sc:issue:claim -->")))] | length'` prints only `0`. #20013 is the planning key of IronOrca issue 13, not an IronClaude issue number: for it run both commands as `gh issue view 13 --repo IronbellyOrg/IronOrca ...` and `gh api repos/IronbellyOrg/IronOrca/issues/13/comments ...`. Before step 9, update your branch from `origin/integration` and keep every other story's change in that file.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
- **Decided for this work:**
  - **Owner instruction (Clay, 28 Nov 2026):** Evaluate this in the context of the ccsession failover as well. A worker can look stuck or halted because the gateway retried or failed over to another model, which is normal and must not be poked; production accepts silent failover (decision D4 of #915), and issue #922 records the failover facts. Before designing detection, find out what a failover looks like on a worker screen and in its transcript compared with a real API-error halt, read the failover and retry code under `src/superclaude/skills/ccsession-tag/` and how the retry cap relates to failover retries, and record the finding in the plan. The poke must never fire during a failover and never type into a session that is failing over.
  - **Question:** (1) What an API-error halt looks like on a worker screen or transcript (not yet seen). (2) The detection window ("within minutes") against the existing idle-at-prompt deadline of at least 10 minutes. (3) The retry message wording. (4) The cap per incident and what exhaustion does (report, no loop). (5) Never type into a busy, unknown or person-prompt session. (6) The rule lives in WORKER-CONTRACT.md and the coordinator, not in the read-only observer. **Decided:** The owner of this story decides at the start that a poke needs both the error text and the idle-at-prompt state, sends one retry message per incident under a cap set once in the contract (the contract owns the rule and #793 points at it; do not copy a count from the other retry rules), reports on exhaustion, and writes it as contract text and tests only. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
  - **Between people:** #901 and #793 write the errored-state rule together (same file, WORKER-CONTRACT.md): run in sequence.
  - **Between people:** #869 and #901 edit the same worker contract rules (errored state and supervision): run in sequence.
  - **Between people:** #734 and #901 both edit WORKER-CONTRACT.md: run in sequence.
  - **Between people:** #918, #20013, #788, #793 and #901 also change WORKER-CONTRACT.md (#918 and #20013 add a bullet or a sentence, #788 the WC-6 and never-start-again rules, #793 and #901 the errored-state rule): one pull request at a time; #918 keeps its bullet self-contained and does not quote WC-6.
- **Expected route:** Feature, simple: plan with `/sc:workflow --depth quick --handoff none`, then `/sc:implement` the printed plan. Model line: `claude-gw-tier2`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/901.md`

### 2. E2B-F2-S1 [#354](https://github.com/IronbellyOrg/IronClaude/issues/354): v5.0.0 impact runbook: review, approve or change, then delegate the testing and measurement

- **Issue:** [#354](https://github.com/IronbellyOrg/IronClaude/issues/354) v5.0.0 impact runbook: review, approve or change, then delegate the testing and measurement
- **Feature:** E2B-F2 Release process and 6.0.0 leftovers
- **Priority:** High; **complexity:** Medium; **kind:** test; **size:** M
- **Lane:** E2B-L2, story 1 of 1 (#354)
- **Start when:** now.
- **Plan approval:** no (see Route): the agent stops after its findings report.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
- **Decided for this work:**
  - **Owner instruction (Clay, 28 Nov 2026):** Clay does not know who made this issue and thinks it may not need doing, or may already be done by other work. Do not start the runbook. First find out who wrote it and why (the issue author and dates, pull request 353, the branch `ironbelly/post-release-v5.0.0`), and whether the checks it asks to run and measure (its 18 changes R1 to R18 and the testing and measurement to delegate) are already done or made unnecessary by later releases, the post-release runs, the hand-test guides, or other open or merged work. Write a short findings report for Clay with evidence: already done (by what), still needed (which parts), or recommend closing it. Do not delegate any testing, and do not close the issue: closing is Clay's decision.
  - **Question:** Keep only the 2026-12-16 review and pull-request repeat in scope (the backlog review's step 1). Approve or change the runbook; three thresholds are proposals (RB5 2,000-token codegraph budget, already accepted at 3,606 by Clay on 2026-11-18; RB1 a 2 percent ceiling on /sc:implement tasks reaching a 4th attempt; RB8 a 140 KB-per-file index flag). Whether the docs/testing/v5.0.0/user/D07-pr-submit.md:115 line may keep `gh repo view --json nameWithOwner` with no `--repo`. Whether #648's resource result needs a separate follow-up. The closing summary: which impacts were confirmed, which not, and which child issues stay separate. **Decided:** The owner (Clay) posts "approved as is" for the runbook rows already used on 11-18 and keeps the three thresholds as proposed (RB5 is already accepted). For D07:115 the simplest answer is to add `--repo IronbellyOrg/IronClaude` so the rule "every gh command in a doc names --repo" holds and the plan package can archive. The 12-16 repeat runs only the review-loop check, the PR-fix check and the upgrade survey that are already defined; none of them runs headless Claude. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
- **Expected route:** **Route (replaces steps 5 to 10):** investigation only. Run the investigation of the owner instruction above, write the findings report to `.dev/issues/354/findings.md` and put its path in `result.md`; stop there and report to Clay. No code, no runbook step, no delegation, and no comment that closes the issue unless Clay says so.
- **Story file:** `.dev/iterations/iteration-3/stories/354.md`

### 3. E2B-F3-S1 [#915](https://github.com/IronbellyOrg/IronClaude/issues/915): [FEATURE] Allow agent calls to accept ccsession model IDs as well as standard CC model aliases

- **Issue:** [#915](https://github.com/IronbellyOrg/IronClaude/issues/915) [FEATURE] Allow agent calls to accept ccsession model IDs as well as standard CC model aliases
- **Feature:** E2B-F3 Closeout, worktrees, agent roster and local tooling
- **Priority:** Medium (GitHub: unset); **complexity:** Simple; **kind:** enhancement; **size:** M
- **Lane:** E2B-L3, story 1 of 1 (#915)
- **Start when:** now.
- **Shared files:** this story edits `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `src/superclaude/cli/review/data/review-tiers.default.json`, as do the other stories of its group (#915, #922 and #926, in that order). Start only when `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,files --jq '[.[] | select(any(.files[]; .path == "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md" or .path == "src/superclaude/cli/review/data/review-tiers.default.json")) | .number]'` prints `[]`. It goes first of the group (#915, #922, #926). #926 records the model-tier check once for the three.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane. It also unblocks #916 (Clay, stays in Iteration 4), #917 (partial) (Clay, stays in Iteration 4), which start only after it is merged.
- **Decided for this work:**
  - **Question:** (1) The route: can an Agent call carry a ccsession id; if not, the smallest route (env remap of the three aliases, generated agent files, or one `claude -p --model` process per eval role). Step 1 is a probe. (2) The policy-test change: which ids agent files and calls may name, and where the text `claude-gw-tier` may appear (`TIER_TEXT_ALLOWED`, test lines 38-44). (3) How failover and the served model are recorded: D4 says production accepts silent failover; D9 says an eval run stops when the served model differs. (4) The pilot: the first 3 or 4 models and few configurations (separate from Decide's own stage one). (5) Open residue: D1 does not say whether skills and commands may carry ids as well as agent files. Already answered by the owner on 2026-11-27: D1 (partial reversal of the alias-only rule), D3, D6, D7, D10, D11, D12, D13. **Decided:** The owner of this story does the probe first and records the route in the pull request. In the same pull request the policy test gets an allow-list rule that names the folders where tier ids and named ids may appear (agent files, `src/superclaude/cli/review/data/`, and the eval slot-map data), so 916, 917 and 487/489 follow one rule. The probe and the policy test are not headless work and can start now. The eval route that launches `claude -p` per role is built only if the owner confirms the headless hold does not cover it; until then the pilot uses the agent-file route only. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
  - **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once.
- **Expected route:** Feature, simple: plan with `/sc:workflow --depth quick --handoff none`, then `/sc:implement` the printed plan. Model line: `claude-gw-tier2`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/915.md`

### 4. E2B-F3-S2 [#922](https://github.com/IronbellyOrg/IronClaude/issues/922): [DOCS] Update docs/reference/model-aliases.md to describe the current model environment

- **Issue:** [#922](https://github.com/IronbellyOrg/IronClaude/issues/922) [DOCS] Update docs/reference/model-aliases.md to describe the current model environment
- **Feature:** E2B-F3 Closeout, worktrees, agent roster and local tooling
- **Priority:** Medium (GitHub: unset); **complexity:** Simple; **kind:** docs; **size:** S
- **Lane:** E2B-L4, story 1 of 1 (#922)
- **Start when:** now.
- **Shared files:** this story edits `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `src/superclaude/cli/review/data/review-tiers.default.json`, as do the other stories of its group (#915, #922 and #926, in that order). Start only when `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,files --jq '[.[] | select(any(.files[]; .path == "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md" or .path == "src/superclaude/cli/review/data/review-tiers.default.json")) | .number]'` prints `[]`. Start only after the earlier ones of this group that are open in this epic (#915) are merged or closed, so the three never run at once. #926 records the model-tier check once for the three.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
- **Decided for this work:**
  - **Question:** Which environment facts the page states (six findings: the `[1m]` values, failover, tier and named ids, the Agent-call limit and its workaround, tier contents, review seat labels that are not tiers); how the policy text is marked "pending 915 and 916"; whether to quote test line numbers at all. Open: the diff of pull request 632 was not read; finding 5 (retry advisers launched on the `opus` alias, pull request 863) is only partly checked. **Decided:** The owner of this story writes the environment facts now, as the issue says, and adds one short "decided on 2026-11-27, not yet in force" list quoting D1, D4, D6, D7, D10 and D12 from the issue 915 comments. The policy sentences about what a primitive may name stay marked pending. No model names of tier contents are copied into the page. If 915 lands first, the same person rebases. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
  - **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once.
- **Expected route:** Feature, simple: plan with `/sc:workflow --depth quick --handoff none`, then `/sc:implement` the printed plan. Model line: `claude-gw-tier2`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/922.md`

### 5. E2B-F3-S3 [#879](https://github.com/IronbellyOrg/IronClaude/issues/879): [BUG] Two ccsession test and launcher defects left over from issue 443

- **Issue:** [#879](https://github.com/IronbellyOrg/IronClaude/issues/879) [BUG] Two ccsession test and launcher defects left over from issue 443
- **Feature:** E2B-F3 Closeout, worktrees, agent roster and local tooling
- **Priority:** Low (GitHub: unset); **complexity:** not set on GitHub (counted as Medium); **kind:** bug-fix; **size:** S
- **Lane:** E2B-L5, story 1 of 1 (#879)
- **Start when:** now.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
- **Decided for this work:**
  - **Question:** Which environment variables `_real_launch` may pass (a short allowed list instead of `os.environ.copy()`). The rule that tells a refusal (return code 1 with a printed reason) from a crash (any other failure, or an empty reason). Whether the 30 repeat runs are still wanted now that #352 (the flaky shim test, "tracked there, not here") is closed by pull request 908. **Decided:** The owner (Clay, per plan/SPLIT-ALL.tsv) fixes both defects in one small pull request, as the pick-up note says. Recommended answer on the 30 repeat runs: do them once after the fix, because the body asks for them ("done once and the result is written in the issue"); if #352's fix (pull request 908) already explains the earlier failures, the owner says so in the pull request and keeps the run count at one batch. Do not touch the shim port window logic. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
- **Expected route:** Bug, medium: `/sc:troubleshoot --fix` with the summary as context; accept its offer to build the plan; then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/879.md`

### 6. E2B-F4-S1 [#761](https://github.com/IronbellyOrg/IronClaude/issues/761): [FEATURE] Issue watcher and coordinator: potential gaps and issues to check against existing work

- **Issue:** [#761](https://github.com/IronbellyOrg/IronClaude/issues/761) [FEATURE] Issue watcher and coordinator: potential gaps and issues to check against existing work
- **Feature:** E2B-F4 Claim, approval and hand-off pipeline
- **Priority:** Medium; **complexity:** Complex; **kind:** docs; **size:** M
- **Lane:** E2B-L6, story 1 of 1 (#761)
- **Start when:** now.
- **Plan approval:** yes, by Clay's instruction (see the owner instruction below): the agent stops after its plan, and again after its findings or proposal, and waits for Clay's go before any change.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
- **Decided for this work:**
  - **Owner instruction (Clay, 28 Nov 2026):** Clay requires a deep review. For each of the 18 gaps, check whether it still applies against every other open issue (all open IronClaude issues and the coordinator, Orca and workspace issues of the other repositories), every planning document in place (the coordinator and watcher design, `WORKER-CONTRACT.md`, the files under `.dev/` that plan this work, the Iteration 4 plan in the IronFlow repository at `.dev/research/release-planning-20261127/`) and all of the Iteration 3 work (`.dev/iterations/iteration-3/`, above all the stories of epic E1 for Ryan). Write one finding per gap: still applies, covered by which issue or pull request, or needs an owner decision, and whether the suggested simplification is appropriate. Present the findings to Clay for his review; change nothing in the repository before he approves.
  - **Question:** One coverage document for the 18 gaps, each marked fully, partly or not at all covered, planned versus built, with the revision cited. The owner then records a decision per still-open gap. Follow-up issues only for work the owner chooses. **Decided:** The owner of the story builds the coverage document from the gap-to-issue list above, marks each covered gap with its covering issue, and files nothing new for gaps that already have an issue. Gap 18 cites #774 for the contract and design text and #823 for the setup runbook. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
- **Expected route:** Feature, complex: `/sc:brainstorm --depth deep --research deep --codebase --blind`, `/sc:design` from its merged requirements, `/sc:workflow --depth deep --handoff none` on the design, then, after the owner approves the plan, `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/761.md`

### 7. E2B-F4-S2 [#721](https://github.com/IronbellyOrg/IronClaude/issues/721): [FEATURE] Refactor the claim pipeline to accurately estimate time and complexity

- **Issue:** [#721](https://github.com/IronbellyOrg/IronClaude/issues/721) [FEATURE] Refactor the claim pipeline to accurately estimate time and complexity
- **Feature:** E2B-F4 Claim, approval and hand-off pipeline
- **Priority:** Medium; **complexity:** Complex; **kind:** enhancement; **size:** L
- **Lane:** E2B-L7, story 1 of 1 (#721)
- **Start when:** now.
- **Plan approval:** yes, by Clay's instruction (see the owner instruction below): the agent stops after its plan, and again after its findings or proposal, and waits for Clay's go before any change.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
- **Decided for this work:**
  - **Owner instruction (Clay, 28 Nov 2026):** Clay wants to talk about this and reconfigure how the AI makes time estimates before anything is built. The estimate must be based on evidence from our own repositories: how long issues of each complexity and size actually took to complete through our system (from claim or first activity to the merged pull request and the closed issue, from the claim comments, `.dev/issues/` records, pull request and issue timestamps and the board). Build that dataset from the IronbellyOrg repositories, compute the distribution for each complexity, record the sample sizes and where the evidence is thin, and propose how the claim uses it instead of the model's guess. It must agree with #923 (the complexity engine), so that complexity is defined in one place, and with #899 and #572, which touch the same claim files. The first deliverable is the evidence and a proposal for Clay to discuss; build nothing before he agrees.
  - **Question:** Measure effort as active working time, not wall-clock time. Where active time can be rebuilt from (transcripts, Orca `worker_done` times) is open. Require a per-piece hours breakdown, stop telling the detail worker the first complexity guess, define "subsystem", and decide whether the 16-hour line (a feature over it only plans, at or under it also builds) should move. Maybe change the `create.md` depth-to-Complexity rule. **Decided:** Start the research and back-test design now (nothing blocks it). The owner of the story decides at the start: the Pipeline default is computed in one named place in `claim.md` that #773 calls; the 16-hour line is edited last, after #772 says what Full means; merge order for `claim.md` is #774, then #721, then #773 and #891; record this in the pull request. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
  - **Between people:** #721 and #899 both change the claim summary template and the claim files: merge in order.
  - **Between people:** #572 and #721 both touch issue-worker-t1 and issue-worker-t2: run in sequence.
- **Expected route:** Feature, complex: `/sc:brainstorm --depth deep --research deep --codebase --blind`, `/sc:design` from its merged requirements, `/sc:workflow --depth deep --handoff none` on the design, then, after the owner approves the plan, `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/721.md`

### 8. E2B-F5-S1 [#877](https://github.com/IronbellyOrg/IronClaude/issues/877): [FEATURE] Re-review and iterate on the five installed-only spec-panel variants

- **Issue:** [#877](https://github.com/IronbellyOrg/IronClaude/issues/877) [FEATURE] Re-review and iterate on the five installed-only spec-panel variants
- **Feature:** E2B-F5 Review panel unification and spec-panel variants
- **Priority:** Medium (GitHub: unset); **complexity:** not set on GitHub (counted as Medium); **kind:** chore; **size:** M
- **Lane:** E2B-L8, story 1 of 1 (#877)
- **Start when:** now.
- **Plan approval:** yes, by Clay's instruction (see the owner instruction below): the agent stops after its plan, and again after its findings or proposal, and waits for Clay's go before any change.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane. It also unblocks #734 (Clay, stays in Iteration 4), which start only after it is merged.
- **Decided for this work:**
  - **Owner instruction (Clay, 28 Nov 2026):** Clay says this is a large piece of work whose findings must be presented to him for his review. Do the review of the five variants against the review panel results (pull request 873 and issue 549 research) and the repository's own `spec-panel` command, and for each variant say what it does, how it compares, and what to keep, merge or drop. Present the findings to Clay. Copy no variant into the repository and change no command before he approves. #734 waits on this story, and #878 adds a front-matter check that touches the same command files.
  - **Question:** (1) for each of the five variants (armb, diffgate, ledger, ponytail, stoprule) one written decision: align with the repository `spec-panel`, retire, or iterate with a stated test that it beats today's `spec-panel`; (2) any variant kept is committed to the repository; (3) order: ledger and stoprule first; (4) whether a variant needs more than a command file (UNVERIFIED, the card did not read them); (5) the archive copy is on the author's machine, so who gets a readable copy is open. **Decided:** decide the stoprule variant first and record "keep and commit" (source command, protocol skill, `stoprule.py`, rubric, canaries, grader), with the reason that #733 and #734 have no other computed verdict source; then the ledger variant; decide the other three without waiting for the #549 plan, and cite only figures #890 does not touch. Record the decisions in the pull request. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
  - **Between people:** #878 and #877: whichever merges second runs the new front-matter check over the other's command files.
  - **Between people:** #734 needs #877 (both Clay): #877 comes first, then #734.
- **Expected route:** Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/877.md`

### 9. E2B-F6-S1 [#926](https://github.com/IronbellyOrg/IronClaude/issues/926): [FEATURE] Update GLM-5.3 to GLM-5.4 and the old Qwen model to qwen4-max

- **Issue:** [#926](https://github.com/IronbellyOrg/IronClaude/issues/926) [FEATURE] Update GLM-5.3 to GLM-5.4 and the old Qwen model to qwen4-max
- **Feature:** E2B-F6 Eval framework and experiment queue
- **Priority:** Medium (GitHub: unset); **complexity:** Simple; **kind:** enhancement; **size:** S
- **Lane:** E2B-L9, story 1 of 1 (#926)
- **Start when:** now.
- **Shared files:** this story edits `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `src/superclaude/cli/review/data/review-tiers.default.json`, as do the other stories of its group (#915, #922 and #926, in that order). Start only when `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,files --jq '[.[] | select(any(.files[]; .path == "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md" or .path == "src/superclaude/cli/review/data/review-tiers.default.json")) | .number]'` prints `[]`. Start only after the earlier ones of this group that are open in this epic (#915, #922) are merged or closed, so the three never run at once. #926 records the model-tier check once for the three.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
- **Decided for this work:**
  - **Question:** Fixes: the new models take the tier position of the old ones; historical references and unrelated Qwen models stay; the Coder `defaults.sh` is "coordinated", not claimed. Open: the exact gateway spellings and window sizes of GLM-5.4 and the new Qwen model (not yet in any file); which Qwen model is replaced (the body assumes `Qwen3.8-max`, the title says only "the old Qwen model"); which of about 23 files that name the old ids are live and which are frozen history. **Decided:** The owner of this story does step 1 (verify the ids and windows on the gateway) first and writes the exact spellings and the replaced Qwen id into the pull request, so 915, 917, 924 and 10554 all read one record. The swap lands before the 924 and 10554 workflows exist, so their first live run finds nothing to file for these two models. The Coder `defaults.sh` change has no Coder issue yet: propose to the owner that one is filed, with the same order rule as 924 decision 10. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
  - **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
  - **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once.
- **Expected route:** Feature, simple: plan with `/sc:workflow --depth quick --handoff none`, then `/sc:implement` the printed plan. Model line: `claude-gw-tier2`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
- **Story file:** `.dev/iterations/iteration-3/stories/926.md`
