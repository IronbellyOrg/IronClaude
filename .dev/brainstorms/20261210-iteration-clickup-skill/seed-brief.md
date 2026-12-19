# Seed brief: design the iteration ClickUp skill (design only)

Written 10 December 2026 for `/sc:brainstorm` then `/sc:design`. Design only: no skill files, no ClickUp calls, no push, no GitHub writes. Plain English, no em dashes or en dashes. Every item named with its repo, number and a few words on what it is. Workers write files; no text-only returns (the planning skill's rule, see below). The ClickUp token is only in the environment variable `CLICKUP_API_TOKEN`: never print it, write it to a file or put it in a prompt.

## The ask (Clay, via the coordinator)

A new skill, proposed name `iteration-clickup` (the design may change the name), command `/sc:iteration-clickup`, that takes the output of the iteration planning skill and creates the ClickUp items from it. It is NESTED in the iteration planning skill: at the end of its run the planning skill is told to call it. The call goes through a shared skill parameter with `iteration-clickup` as its default value, never a fixed name written into the planning skill's steps. It is a skill (not a script alone), lives next to the planning skill in IronClaude (`src/superclaude/skills/` and `src/superclaude/commands/` once built), and is invoked as `/sc:iteration-clickup` or from the planning skill's last step.

It must also review the plan against the previous iteration: what rolled over, what was done, what was cancelled, what was handled in some other way. It then closes the matching ClickUp tasks or reassigns existing ones to fit the new iteration.

## Fixed inputs and decisions (do not reopen)

- ClickUp shape is two levels, flat: one feature item per theme group, one subtask per person under it, one assignee per subtask, time logged on the subtask. The GitHub side keeps its full detail; the ClickUp text is short plain English (2 to 3 sentences of what and why, one line saying all instructions, results and discussion are on the linked GitHub issues, the list of those issues with cleaned titles and links, 2 to 3 acceptance lines, a last line about time; tags `ai`, `internal` and `story` or `subtask`; priority high; status to do; Department AI; one assignee per subtask; one due date for the iteration).
- Worked example: `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-4-20261210-preview.md` and `.json`, pushed into ClickUp on 10 Dec 2026, receipt `ironclaude-iteration-4-20261210-push-receipt.json` in the same folder. Throwaway scripts that built and pushed it: `/tmp/it4-clickup-build.py` and `/tmp/it4-clickup-push.py` (read them for the field values; the design says what the real, kept scripts are).
- The push needs an explicit approval from the owner after he has read the preview. Nothing is created in ClickUp before that.

## What the design must answer

1. Steps in order, which are scripts and which are the model, and every file written (preview, receipt, mapping of GitHub issue to ClickUp item, rollover report). Workers write files; no text-only returns.
2. Re-runs must not create duplicates. The mapping file is the proof of what already exists; say how a half-finished push is resumed.
3. Rollover review. Previous iteration is Iteration 3: ClickUp parent `1dfj1yrxh1d` ("IronClaude iteration 3: Leandro's epic E3 and William's epic E4", the old person-as-epic shape) with Leandro's subtask `1dfj1yrxh1e` (12 stories) and William's subtask `1dfj1yrxh1f` (2 stories), receipt `ironclaude-iteration-3-20261128-push-receipt.json`, plus the "[Placeholder] William Surmak ..." subtasks William made himself. For each story in the new plan, say how the skill decides: done, cancelled, rolled over unchanged, rolled over to a different person, or dropped; and what it does in ClickUp for each (close, move under the new feature, reassign, comment). Never delete a task: time already logged must survive. Closing means setting a closed status with a comment that says why.
4. Tasks people made by hand (William's placeholders, anything not in the mapping file): the skill lists them and never changes them without a named approval.
5. Approval points: what the owner sees and answers before anything is closed, moved or reassigned, as a file he can read in plain English.
6. Failure handling: a failed call, a rate limit, an item that was already changed by hand since the preview.
7. How the planning skill calls it (parameter name, default, what it passes in, what it reads back), and what the planning skill does if the call is skipped.
8. Increments: what the smallest first build is, and what comes after.

## Facts already gathered (read from the files; verify before relying)

- Planning skill design: `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (revision 3, PASS). Its levels: feature (theme group), task (one person's stories in one feature, id `<feature id>-<person id>`, one assignee), theme (heading inside a task), story (one GitHub issue); the owner file per person. Section 11.3 records the ClickUp shape and Q21 (decision 12) records that a later build and push is a "maybe" with four preconditions: (a) a preview file the owner approves, (b) a separate push approval line, (c) a receipt file written after the push, (d) a re-run reads the receipt and creates nothing already there. The planning skill's own safety design (one exact approval line; the writer account; worker agents write a file, not text; the driver scripts decide and write after a read) is a model for this skill. Planning skill output folder per run: the run dir with `map.json`, `PLAN.md`, `handoff/` (feature files with task sections, owner files, story files), `approvals.tsv`.
- Iteration 4 push (10 Dec 2026): list "Sprint 4 (7/13 - 7/31)" id `901715162567`, workspace `14226392`, folder `90174360968`; Department custom field id `43bdc469-92f0-47b0-b4e0-b6f436734609` with option AI `38f311fa-5331-415d-9839-e8028198f19b`; priority 2 (high); tags ai, internal, story or subtask; due date `1797760800000` ms (2026-12-20 10:00 UTC); users Ryan Wiancko 10716339, Clay Merritt 89277286, William Surmak 95355439; ClickUp API v2 `POST /list/{list}/task` with `parent` for a subtask and `markdown_description`. The throwaway build script wrote each feature's and each task's plain-English text by hand and mapped themes to features with a regex; the throwaway push script writes the receipt in a `finally` block and refuses to run if the receipt exists (so a half-finished push cannot be resumed, only restarted by hand).
- Iteration 3 receipt holds only ClickUp ids, names, assignees and the issue numbers per subtask (no GitHub repo prefix, no per-item status); Iteration 4 receipt holds ClickUp id, url, name, parent, assignees and issues as `Owner/Repo#N`.
- The iteration planning skill reads the previous iteration's published handoff folder for carry-over (`.dev/iterations/iteration-N/`), and its wave 1 snapshot records each issue's live state; ClickUp holds no data the GitHub-side infrastructure reads.

## Not in scope

Changing the planning skill's design file (a later one-paragraph change records the parameter; this design says what that change is, but does not edit that file). Building anything. Any ClickUp or GitHub write or read of live ClickUp state (the design must say how a later build reads live ClickUp, but this run does not).
