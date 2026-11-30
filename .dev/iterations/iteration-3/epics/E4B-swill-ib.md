# Iteration 3 work file (addendum): swill-ib, epic E4B

Generated Mon 30 Nov 2026 by `scripts/william-addendum-files.py` of the Iteration 4 planning run, for the six issues that the owner moved into Iteration 3 on 30 Nov 2026 (board Iteration field set to Iteration 3 and, where the writer had access, assigned to swill-ib; milestone unchanged): two in IronClaude, two in IronOps, one in Coder and one in InfraDocs. This copies the workflow of `E4-swill-ib.md` unchanged except for the repository and base branch of each story. Repositories and base branches: IronClaude `integration`; Coder, IronOps and InfraDocs `main`. Iteration 3 ends Sunday 6 December.

## 1. Kickoff prompt

This file and the story files live in IronClaude at `.dev/iterations/iteration-3/`, on `integration`, once the pull request that adds this addendum has merged. swill-ib starts the epic by opening a new Claude session in an IronClaude checkout of `integration` (after `git pull`) and pasting this:

```text
You lead epic E4B for swill-ib in IronbellyOrg/IronClaude, iteration 3 (addendum). Read .dev/iterations/iteration-3/epics/E4B-swill-ib.md from top to bottom, then run it exactly as its section 4 says. Keep your progress in .dev/iterations/iteration-3/progress/E4B.md, one line per story. Never merge a pull request. Ask swill-ib only where this file says the owner decides.
```

## 2. What swill-ib approves by starting this file

- Claiming each issue below on GitHub, one Orca worktree and one agent per story, in the order and lanes of section 5; the worktree of a story is made from a clone of the story's own repository (section 4, step 5).
- For each story: committing on its own feature branch from `integration`, pushing that branch to `origin` (or, with the owner's go in step 1, the branch of the open pull request the story continues), and opening or attaching its pull request with `/sc:pr-submit --monitor 3`, which also pushes the fixes it makes for review findings and failing checks.
- For a story whose route says so: a comment with its evidence on its issue, closing that issue, filing the new issues the route names, and the writes the story's route or decisions name on other repositories (for example rulesets), each only after the checks they give.
- After a story is closed out: removing its worktree with `/sc:worktrees retire issue-<issue> --apply` (section 7, step 13), only when the dry run says its work is safe.
- Not approved: merging (the owner merges, and never with a failing check), pushing to a base branch (`integration` or `main`) or `master`, closing an issue outside the story workflow (a story whose route says verify and close may close its own issue after the owner's yes that the story names), and any change outside the story's issue.

## 3. Epic goal

The pin-bump record, the command front-matter check, the pve5 test fixtures and three verify-and-close chores (Coder#544, IronOps#3 and InfraDocs#26) are done, each in its own repository, with nothing that waits on a condition, on Iteration 3 work of another person or on Ironeye.

## 4. How to run this epic (for the lead session)

1. Check that the files are on `integration`: `git ls-tree origin/integration .dev/iterations/iteration-3/stories/` must list `867.md`, `878.md`, `coder-544.md`, `ironops-3.md`, `ironops-5.md` and `infradocs-26.md`. If it lists nothing, stop and tell swill-ib: the pull request that adds this addendum has not merged yet, and every IronClaude story agent starts in a worktree made from `origin/integration`.
2. Read this whole file before starting anything. Then run the access check of section 6 for every repository a story names; a story whose repository fails it waits and is reported to the owner.
3. Look at section 5. Every lane whose first story says **Start when: now** can start at once: start one agent for each, in parallel.
4. Before you start any story, run its **Start when** check. Start it only when it passes. A story that fails the check waits; check again whenever a story closes.
5. To start a story, follow the story workflow in section 7, steps 1 and 2: you make its worktree and start its agent with its story file. The story's repository and base branch are at the top of its story file. For a story of another repository (Coder, IronOps, InfraDocs), make the worktree from `origin/main` of a clone of that repository (`gh repo clone IronbellyOrg/<repo>` when you have none), and give the agent the absolute path of the story file in your own IronClaude checkout, because that repository has no copy of it. The agent runs steps 3 to 10 itself.
6. How you and an agent talk: the agent writes `.dev/issues/<issue>/result.md` in its worktree and says in its terminal what it did and what is left, or that it is waiting (for a plan approval or an answer). Read its terminal and that file with the `orca-cli` skill. To give it an answer or the owner's go, type into its terminal with the `orca-cli` skill.
7. When a story's pull request has every check green and every review comment handled, tell swill-ib it is ready to merge. After the merge, run step 12 (closeout) and step 13 (worktree cleanup), then start the next story in that lane.
8. A story marked **Plan approval: yes** stops after its plan. Show swill-ib the plan path; type the owner's go into the agent's terminal only after the owner says go.
9. Where a story's decisions or scope say a part needs swill-ib's answer or the owner's yes at the start (IronOps#3, InfraDocs#26 and the `IR7_REFUSE` line of Coder#544 do), ask swill-ib when that story starts and type the answer into the agent's terminal; the agent writes it into the story's decisions (section 7, step 4) and its pull request or closing comment. A story that waits for a yes stays open and the others go on.
10. Section 6 lists what this epic needs from other people and what they need from it. Check it before each start.
11. Write one line per story to your progress file whenever its state changes: waiting, started, plan ready, pull request open, merged, closed.

## 5. Lanes: what runs at the same time, and what runs in sequence

Stories in the same lane run one after another, in the order shown. Different lanes run at the same time, one agent each. No story of this epic edits `WORKER-CONTRACT.md`.

| Lane | Stories, in order (owner) | First story starts | Runs with |
|---|---|---|---|
| E4B-L1 | #867 (swill-ib), then Coder#544 (swill-ib) | now | every other lane at the same time |
| E4B-L2 | #878 (swill-ib) | now | every other lane at the same time |
| E4B-L3 | IronOps#3 (swill-ib) | now | every other lane at the same time |
| E4B-L4 | IronOps#5 (swill-ib) | now | every other lane at the same time |
| E4B-L5 | InfraDocs#26 (swill-ib) | now | every other lane at the same time |

## 6. Between people

- **Access (check before any start).** These stories touch four repositories. As read on 30 Nov 2026 by the account that moved them: swill-ib has Write on IronClaude and Read on Coder; the account could not read swill-ib's access on IronOps or InfraDocs, and it could not assign swill-ib there (IronOps#3, IronOps#5 and InfraDocs#26 are on the board in Iteration 3 but have no assignee). Run, as swill-ib: `gh api repos/IronbellyOrg/<repo> --jq .permissions` for Coder, IronOps and InfraDocs. A story that comments on and closes an issue needs `triage` or `push` true; IronOps#5 pushes a branch and needs `push` true. When a check fails, ask the owner to have an organization owner grant the access (and assign the issue to swill-ib), then start; do not work around it.
- #867 (first in lane E4B-L1) settles done-when 1 of Coder#544 (second in that lane): #544 starts after #867 is closed.
- #878 and #877 (Clay, Iteration 3) both add or run the command front-matter check: whichever merges second runs the new check over the other's command files.
- IronOps#3 and IronOps#5 both concern the pve5 profiles and the collector suite: IronOps#3 only comments and closes; IronOps#5 changes test fixtures and never the copied operator profiles. They are in different lanes and can run at the same time.
- #769 (Ryan, Iteration 4): the skill-listing baseline of its startup cap pilot is taken after #878 merges. Coder#514 (Ryan, Iteration 4): its wording on what a workspace update does not refresh is reused in the #867 comment.

## 7. The story workflow (every story, every step, in this order)

`<repo>` and `<base>` below are the repository and base branch at the top of the story's story file: IronClaude and `integration`, or Coder, IronOps or InfraDocs and `main`. The commands of the story file already have them filled in.

This is the workflow of the team's routing guide (`src/superclaude/core/HOW-WE-WORK.md`, sections 1, 3.2 to 3.4 and 3.11) and of the claim skill (`src/superclaude/skills/sc-issue-protocol/`). A story whose route starts with **Route (replaces steps 5 to 10)** has no code change: that paragraph replaces steps 5 to 10. Its agent may comment on and close its own issue as the route says; this is an exception to the claim launch prompt's rule that only the coordinator writes to an issue, and section 2 approves it.

Why the claim runs with `--pipeline none`: the launch gate is open since 25 Nov (pull request 851 set `GOVERNED_LEVELS_ALLOWED = True` after #442's live observations passed), but a launched claim cannot carry this file's decisions into the agent it starts. So the story's agent runs the claim and its next steps in its own session, which the claim skill allows for `--pipeline none`, and adds the decisions itself in step 4.

1. **Start check (lead).** Run the story's **Start when** command for each issue it names: each must print `CLOSED`. (Each of these is also a GitHub "blocked by" link, and since #848 the claim itself stops with `E-BLOCKED` while one is open, once your installed IronClaude has that change; this check stays the first line.) If a check fails, the story waits. Then two more checks, for every story:
   - **Assignee.** `gh issue view <issue> --repo IronbellyOrg/<repo> --json assignees --jq '[.assignees[].login]'` must list only your own login (`gh api user --jq .login`) or nothing. If it lists anyone else, the claim in step 3 would stop: ask the owner to have that person removed (they remove themselves, or the owner runs `gh issue edit <issue> --repo IronbellyOrg/<repo> --remove-assignee <login>`), then start.
   - **Work already under way.** `orca-ide worktree list --json` (with the `orca-cli` skill) must show no worktree named `issue-<issue>`; if one exists, ask the owner before starting.
   - **Open pull request.** `gh pr list --repo IronbellyOrg/<repo> --state open --limit 200 --json number,title,body --jq '[.[] | select((.title + " " + .body) | test("(^|[^0-9])#?<issue>([^0-9]|$)")) | .number]'` must print `[]`. If it prints a number, that pull request already carries work on this issue: tell the owner, and do not start a second one. With the owner's go, the story continues on that pull request: make the worktree as in step 2 and type the pull request number into the agent's terminal; the agent checks out its branch (step 3), does only what it leaves undone (step 5), pushes to it (step 9) and attaches with `--pr` (step 10).
2. **Worktree and agent (lead).** With the `orca-cli` skill, create an Orca worktree for the issue from `origin/<base>` and start a Claude agent in it, on the model tier its story file's **Expected route** names, with this prompt: `Follow .dev/iterations/iteration-3/stories/<issue>.md from top to bottom.`
3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/<repo>` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim <issue> --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/<issue>/issue-summary.md` and `.dev/issues/<issue>/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/<issue>/issue-summary.md` under the heading `## Decided for this work (iteration 3)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/<repo>`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's **Expected route** says what the steps should look like; if `next-steps.md` differs, follow `next-steps.md` and note the difference in your report. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** For a simple bug there is no plan: the diagnosis report goes straight to step 7. Otherwise the planning step (`/sc:workflow`) prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/<repo> --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `<base>`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `<base>` or `master`.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base <base> --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #<issue>` only when the pull request delivers the whole issue; otherwise `Refs #<issue>` and say what is left. Stay with it until every check is green and every review comment is handled, then report.
11. **Merge (owner).** The owner merges. Never merge with a failing check.
12. **Closeout (lead).** `/sc:closeout <pull request>`. It checks that the pull request merged and settles the issue, the work report entry and the Orca task. A story whose route closes its issue with no pull request skips this step.
13. **Worktree cleanup (lead).** From outside the story's worktree, run `/sc:worktrees retire issue-<issue>`. That dry run says whether the work is safe to remove. When it is, run `/sc:worktrees retire issue-<issue> --apply`: it saves the worktree's `.dev` files to the evidence repo and removes the worktree. When it says the work is not safe, keep the worktree and tell the owner why.
14. **Next (lead).** Start the next story in this lane (section 5), from step 1.

For a story of another repository, step 2's prompt names the story file by its absolute path in your own IronClaude checkout: `Follow <path of your IronClaude checkout>/.dev/iterations/iteration-3/stories/<file>.md from top to bottom.` (the file name is in the story's entry below).

## 8. Stories in order of completion

### 1. E4B-F1-S1 [#867](https://github.com/IronbellyOrg/IronClaude/issues/867): [FEATURE] Record the result of the Coder pin bump to the 6.0.0 / 6.1.0 tag

- **Issue:** [#867](https://github.com/IronbellyOrg/IronClaude/issues/867) [FEATURE] Record the result of the Coder pin bump to the 6.0.0 / 6.1.0 tag
- **Repository and base branch:** `IronbellyOrg/IronClaude`, `integration`
- **Feature:** E4B-F1 Release process and 6.0.0 leftovers
- **Priority:** Medium; **complexity:** Simple; **kind:** chore; **size:** XS
- **Lane:** E4B-L1, story 1 of 2 (#867, Coder#544)
- **Start when:** now.
- **Plan approval:** no (see Route).
- **Decided for this work:**
  - **Scope:** record the result of the Coder pin bump for the 6.0.0 and 6.1.0 tags in one comment on the issue, then close it. No code change in IronClaude. Read the Coder pull requests that bumped the IronClaude pin for those tags and the runs of the pin monitor workflow (`ironclaude-upstream-monitor.yml` in the Coder repository); this is read-only.
  - **The per-owner answer:** the comment states the pin result, the image update result, what each workspace owner answered about clicking Update, and one line on what an update does not refresh (a workspace update never refreshes a user's `~/.claude/CLAUDE.md`, Coder#514). The lead posts one message asking each workspace owner the one question about Update; an owner who has not answered by the end of the iteration is written as "not checked". Nothing waits for an answer.
- **Expected route:** **Route (replaces steps 5 to 10):** Record and close, no new code. Read the evidence named in Scope, write the comment (command and output or link for each fact; "not checked" where nothing could be read) and close the issue. If a fact needed for the comment cannot be read at all, stop and report which.
- **Story file:** `.dev/iterations/iteration-3/stories/867.md`

### 2. E4B-F2-S1 [Coder#544](https://github.com/IronbellyOrg/Coder/issues/544): [FEATURE] Ship version 2 of IronClaude's launch-level hooks (protect integration) to every workspace

- **Issue:** [Coder#544](https://github.com/IronbellyOrg/Coder/issues/544) [FEATURE] Ship version 2 of IronClaude's launch-level hooks (protect integration) to every workspace
- **Repository and base branch:** `IronbellyOrg/Coder`, `main`
- **Feature:** E4B-F2 Worker safety: launch guard, worktree boundary and unattended running
- **Priority:** Low; **complexity:** not set; **kind:** chore; **size:** XS
- **Lane:** E4B-L1, story 2 of 2 (#867, Coder#544)
- **Start when:** after IronClaude#867 is closed: `gh issue view 867 --repo IronbellyOrg/IronClaude --json state --jq .state` prints `CLOSED`.
- **Plan approval:** no (see Route).
- **Decided for this work:**
  - **Scope:** verify and close, no new code. The four done-when items: (1) the workspace template pins an IronClaude version at or after `2da1ed163` (card: pin `e20e8cce6` in `templates/VSCode-AIDev02/image/Dockerfile.coder`, Coder pull request 548; check with `git merge-base --is-ancestor 2da1ed163 e20e8cce6` in an IronClaude checkout); (2) the update path overwrites an older installed hook (card: `ironclaude/install.sh` passes `--force` when the pin SHA changes; read it again); (3) a note says when each existing workspace picks the hooks up; (4) the IronClaude switch `IR7_REFUSE` stays off until this is shown.
  - **Who flips `IR7_REFUSE` and when (recommended answer applied, the owner may change it at the start):** nobody yet. It stays off. The owner flips it only after the workspaces run hook version 2 (a workspace that has not restarted still runs version 1), and the note says so. Do not edit IronClaude for it.
  - **The note:** the pin result, that hooks are overwritten at the next update after a pin change, that a workspace picks the hooks up when it updates and restarts, and the line above about `IR7_REFUSE`. In your own workspace read the hook version marker lines and record what you see.
- **Expected route:** **Route (replaces steps 5 to 10):** Verify and close, no new code. Check the four items against Coder `origin/main` and your workspace, post the note on the issue with the evidence for each item and close it. If one item fails, stop and report which.
- **Story file:** `.dev/iterations/iteration-3/stories/coder-544.md`

### 3. E4B-F3-S1 [#878](https://github.com/IronbellyOrg/IronClaude/issues/878): [BUG] src/superclaude/commands/agent.md has no opening --- in its front matter

- **Issue:** [#878](https://github.com/IronbellyOrg/IronClaude/issues/878) [BUG] src/superclaude/commands/agent.md has no opening --- in its front matter
- **Repository and base branch:** `IronbellyOrg/IronClaude`, `integration`
- **Feature:** E4B-F3 Closeout, worktrees, agent roster and local tooling
- **Priority:** Medium; **complexity:** not set; **kind:** bug-fix; **size:** XS
- **Lane:** E4B-L2, story 1 of 1 (#878)
- **Start when:** now.
- **Plan approval:** no (see Route).
- **Decided for this work:**
  - **First:** run the before and after test the issue asks for: in a throwaway session, see whether Claude Code still names the command `sc:agent` after the opening `---` is added (the issue notes the line may change how the command is named). Write the result in the pull request.
  - **Scope:** add the opening `---` to `src/superclaude/commands/agent.md` and to its plugin copy (the card says the plugin copy has the same defect; confirm by reading it), and add one check that fails when any file in `src/superclaude/commands/` lacks its opening `---`. The check scans the live folder, not a fixed list, so a command file added later is covered.
  - **Between people:** #877 (Clay, Iteration 3) copies five spec-panel command variants into the same folder (`spec-panel-armb.md`, `spec-panel-diffgate.md`, `spec-panel-ledger.md`, `spec-panel-ponytail.md`, `spec-panel-stoprule.md`). Whichever of #878 and #877 merges second runs the new check over the other's files and fixes any file that fails. Whether those five files have a valid opening `---` is UNVERIFIED; one read settles it.
- **Expected route:** **Expected route:** Bug, simple. The claim writes `next-steps.md`: `/sc:troubleshoot --depth quick` with the summary as context (no `--fix`), then `/sc:implement` the report it prints. Model line `claude-gw-tier2`.
- **Story file:** `.dev/iterations/iteration-3/stories/878.md`

### 4. E4B-F4-S1 [IronOps#3](https://github.com/IronbellyOrg/IronOps/issues/3): Split cross-repository test dependencies after InfraDocs→IronOps migration

- **Issue:** [IronOps#3](https://github.com/IronbellyOrg/IronOps/issues/3) Split cross-repository test dependencies after InfraDocs→IronOps migration
- **Repository and base branch:** `IronbellyOrg/IronOps`, `main`
- **Feature:** E4B-F4 Proxmox infrastructure and the claude-pve wrapper
- **Priority:** Low; **complexity:** not set; **kind:** test; **size:** XS
- **Lane:** E4B-L3, story 1 of 1 (IronOps#3)
- **Start when:** now.
- **Plan approval:** no (see Route).
- **Decided for this work:**
  - **Question:** accept the copy design (the node packages were copied into IronOps and the repository root is derived from the test folder, as the comment of 2026-07-31 describes) or revert to the two-root split the issue proposed. **Decided (recommended answer, the owner may change it at the start):** accept the copy design; the issue is delivered by relocation. The rules that comment set stay: tooling and procedure live in IronOps, node evidence stays in InfraDocs, and InfraDocs wins on node history (`pve/runbooks/README.md`).
  - **Scope:** verify and close, no new code. Run the onboarding suite once (the card expects 34 passed) and the collector suite (18 passed and 10 failed: those 10 are IronOps#5, not this issue). Quote both results in the closing note, state that the copy design is accepted, and point IronOps#5 at the README drift boundary so its fix touches test fixtures only.
  - **The owner's yes:** close only after the lead types the owner's yes for the copy design into the agent's terminal.
- **Expected route:** **Route (replaces steps 5 to 10):** Verify and close, no new code. Run the two suites, comment with the commands and results, and close the issue after the owner's yes. If the owner says revert to the two-root split, stop and report; do not change code.
- **Story file:** `.dev/iterations/iteration-3/stories/ironops-3.md`

### 5. E4B-F4-S2 [IronOps#5](https://github.com/IronbellyOrg/IronOps/issues/5): pve5 collector suite: 10 failures from profiles missing a firmware field (STOR-016 gate)

- **Issue:** [IronOps#5](https://github.com/IronbellyOrg/IronOps/issues/5) pve5 collector suite: 10 failures from profiles missing a firmware field (STOR-016 gate)
- **Repository and base branch:** `IronbellyOrg/IronOps`, `main`
- **Feature:** E4B-F4 Proxmox infrastructure and the claude-pve wrapper
- **Priority:** Medium; **complexity:** not set; **kind:** test; **size:** S
- **Lane:** E4B-L4, story 1 of 1 (IronOps#5)
- **Start when:** now.
- **Plan approval:** no (see Route).
- **Decided for this work:**
  - **First:** run `pve/scripts/tests/test-pve5-storage-reconciliation-collector.sh` and read the first failing note. The issue says all ten failures are one cause (a profile with no firmware field makes the STOR-016 gate refuse with exit code 4), but the card notes the ten tests build synthetic profiles that already carry `DISK_n_FIRMWARE`, so the stated cause may be wrong (UNVERIFIED until the suite is run).
  - **Scope (recommended answer, decided at the start by the owner of this story and recorded in the pull request):** fix test fixtures or the tests only: add the firmware field to the synthetic fixtures, or separate the hermetic tests from the STOR-016 gate (options 1 and 3 of the issue). Never edit the copied operator profiles under `pve/runbooks/pve5-onboard/`: InfraDocs wins on node history (`pve/runbooks/README.md`). Real operator profiles do not need a firmware field: the collector comments say firmware is absent by design and ignored outside test mode (card; read the comments to confirm).
- **Expected route:** **Expected route:** Bug, simple (a failing test). The claim writes `next-steps.md`: `/sc:troubleshoot --depth quick` with the summary as context (no `--fix`), then `/sc:implement` the report it prints. Model line `claude-gw-tier2`.
- **Story file:** `.dev/iterations/iteration-3/stories/ironops-5.md`

### 6. E4B-F4-S3 [InfraDocs#26](https://github.com/IronbellyOrg/InfraDocs/issues/26): pve3: guest mm corruption on VM102 (coder) - host CPU on pre-mitigation microcode 0x123; boot disk failing (ISS-P05/ISS-P06)

- **Issue:** [InfraDocs#26](https://github.com/IronbellyOrg/InfraDocs/issues/26) pve3: guest mm corruption on VM102 (coder) - host CPU on pre-mitigation microcode 0x123; boot disk failing (ISS-P05/ISS-P06)
- **Repository and base branch:** `IronbellyOrg/InfraDocs`, `main`
- **Feature:** E4B-F4 Proxmox infrastructure and the claude-pve wrapper
- **Priority:** Low; **complexity:** not set; **kind:** bug-fix; **size:** XS
- **Lane:** E4B-L5, story 1 of 1 (InfraDocs#26)
- **Start when:** now.
- **Plan approval:** no (see Route).
- **Decided for this work:**
  - **Scope:** verify and close, no new code. The card says the issue is stale: ISS-P05 and ISS-P06 were closed on 2026-07-30, the CPU was replaced (ISS-P09, resolved 2026-10-20) and VM 102 now runs on pve7. Re-read `systems/pve3.md` (lines 5-7, 312-317 and 366 on `main` as the card cites them) and confirm each statement before commenting.
  - **Recommended answer applied:** close it as superseded by the host record, and keep the one open check, ISS-P07 (read the removed ADATA disk's label against serial `2I1120017618`), in `systems/pve3.md`. No other issue changes. Close only after the lead types the owner's yes into the agent's terminal.
- **Expected route:** **Route (replaces steps 5 to 10):** Verify and close, no new code. Comment with the lines of `systems/pve3.md` as evidence and close the issue after the owner's yes. If a statement does not hold, stop and report which.
- **Story file:** `.dev/iterations/iteration-3/stories/infradocs-26.md`
