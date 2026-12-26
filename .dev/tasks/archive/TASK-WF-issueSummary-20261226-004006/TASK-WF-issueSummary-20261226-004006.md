---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-004006
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Ranked list of the places where commands and skills ask the user (issue 919)

Source: ./source.md
Goal: One new file, `docs/designs/decide-call-sites.md`, lists every place where a command file under `src/superclaude/commands` or a skill folder under `src/superclaude/skills` stops to ask the user a question, ranks those places by the value of a call to Decide (`/sc:decide`, the tool that recommends an answer to an open decision), and ends with the one question for the owner. No other file in the repository changes.

## Constraints

- Scope is the narrowed text summarised in `./source.md`: one written, ranked list. Decide is wired into nothing, and no command, skill or agent file is changed. No file under `src/superclaude/`, `plugins/` or `.claude/` is created, edited or deleted.
- The only delivery file is `docs/designs/decide-call-sites.md`. Evidence goes under `./artifacts/` in this package.
- Coverage is of today's files: the 46 command files (`src/superclaude/commands/*.md` without `README.md`) and the 38 skill folders of `src/superclaude/skills/` named in Tasks 2 to 4. Agents are not reviewed.
- Find the asking places with text searches first, then read only the steps the searches point to; do not read every file in full. A helper agent that reads files runs on a small model (for example Haiku 5.5), and two large models are never put on the same job.
- The list recommends and decides nothing for the owner. It must say that it is not permission to call Decide anywhere.
- The file is plain English for a reader who has not seen this work: every issue number or internal name is explained where it first appears, and it uses no em dash.
- Create no GitHub issue and write nothing on issue 919; follow-ups go into the pull request text.
- An entry (one asking place) has these fields: an id `P-<n>`; the command or skill; the repo-relative file and the step (heading text plus line number); what is asked; the kind of answer (a matter of fact, a choice between stated options, or something only the owner may settle); what a Decide call would gain; what it would cost; and which Decide setting it needs (the basic single-model setting that runs today, the deeper runs of issue 1720, or the quick mode of issue 1140).

## Phase 1: Search evidence and the file skeleton

## Task 1: Create docs/designs/decide-call-sites.md with its opening sections and the search evidence

Create `docs/designs/decide-call-sites.md`. Its frontmatter starts with `ask_format: 1` (the file ends with a question for a person, added in Task 6). Its first prose section is `## In plain words` with the three labelled lines `Background:`, `What each answer does:` and `Risks:`, taken from the "In plain words" section of `./source.md` and at most 15 lines long. Then write `## How this list was made`, which states: the commit the review was made at (`git rev-parse HEAD`); the counts (46 command files, 38 skill folders); the search terms used; that only the steps the searches pointed to were read; and the two limits recorded in `.dev/issues/919/analysis/analyze-commands.md` that apply to every entry (with the basic setting the calling session answers the question itself, so a direct call adds no second model, `src/superclaude/skills/sc-decide-protocol/SKILL.md`; and a call that passes the question as typed text records this repository's name in its request file, same file). Re-read the cited lines of that skill file before quoting them. Then write `## Decide today`, which names the one existing call (`src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, the coordinator's watch step) and the rule file that says which questions a Decide answer may be sent for (`src/superclaude/core/WORKER-CONTRACT.md`), each with the line number confirmed by a fresh Read.

Run the searches over `src/superclaude/commands` and `src/superclaude/skills` for at least these terms, case-insensitive: `AskUserQuestion`, `DECISION NEEDED`, `ask the user`, `STOP and ask`, `wait for the user`, `user approval`, `confirm with the user`, `yes / no`, `STOP AND WAIT`. Save the matching lines, with file and line number, to `./artifacts/t1-search-hits.txt`.

Acceptance criteria:
- `docs/designs/decide-call-sites.md` exists, its frontmatter's first key is `ask_format: 1`, and its first prose section is `## In plain words` with the three labelled lines, at most 15 lines.
- The sections `## How this list was made` and `## Decide today` exist and hold the commit, both counts, the search terms, both limits and the one existing call, each cited path existing on disk.
- `./artifacts/t1-search-hits.txt` exists and holds file-and-line matches for every search term listed above (a term with no match is recorded as "no match").
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Phase 2: Commands

## Task 2: Add the coverage table and the entries for the 46 command files

Depends on: Task 1

In `docs/designs/decide-call-sites.md` add `## Coverage: command files`, a table with exactly one row for each of these 46 files under `src/superclaude/commands/`: `adversarial.md`, `agent.md`, `analyze.md`, `auggie-review.md`, `brainstorm.md`, `business-panel.md`, `cleanup-audit.md`, `cleanup.md`, `cli-eval.md`, `closeout.md`, `coordinator.md`, `decide.md`, `design.md`, `document.md`, `explain.md`, `git.md`, `graph.md`, `handoff.md`, `help.md`, `impact.md`, `implement.md`, `init-lite.md`, `issue.md`, `iteration-clickup.md`, `iteration-plan.md`, `pm.md`, `post-release.md`, `pr-submit.md`, `recommend.md`, `reflect.md`, `release-pipeline.md`, `release-prep.md`, `release-split.md`, `release-testing.md`, `release.md`, `research.md`, `spec-panel-stoprule.md`, `spec-panel.md`, `swarm-wizard.md`, `sweep.md`, `task.md`, `test.md`, `troubleshoot.md`, `validate-tests.md`, `workflow.md`, `worktrees.md`. Each row gives the full repo-relative path, and one of: the ids of its entries; "asks the user nothing itself; hands over to the skill `<folder>`" (when the file activates a skill); or "never asks the user anything". Write a row from the search hits of `./artifacts/t1-search-hits.txt` and a Read of the steps those hits point to; for a file with no hit, read its headings and its activation section before writing "never asks".

Then add `## Asking places in command files`: one entry, with the fields listed in Constraints, for every place where one of these files itself stops to ask the user. A search hit that is a rule saying a step must not ask is not an entry.

Acceptance criteria:
- The coverage table has 46 rows, one per file named above, each with its full path `src/superclaude/commands/<name>.md`; no row is left without one of the three statuses.
- Every entry names a file and a step with a line number, and a Read of that line shows the question the entry describes.
- Every entry has all the fields listed in Constraints, with ids `P-<n>` unique in the file.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Phase 3: Skills

## Task 3: Add the coverage rows and the entries for the first 19 skill folders

Depends on: Task 2

In `docs/designs/decide-call-sites.md` add `## Coverage: skill folders`, a table that this task fills with exactly one row for each of these 19 folders under `src/superclaude/skills/`: `ccsession-tag`, `confidence-check`, `sc-adversarial-protocol`, `sc-auggie-review-protocol`, `sc-bare-review`, `sc-brainstorm-protocol`, `sc-cleanup-audit-protocol`, `sc-cli-eval-protocol`, `sc-closeout-protocol`, `sc-coordinator-protocol`, `sc-crash-recovery`, `sc-decide-protocol`, `sc-git-protocol`, `sc-graph-protocol`, `sc-handoff-protocol`, `sc-impact-protocol`, `sc-implement-protocol`, `sc-init-lite-protocol`, `sc-issue-protocol`. Each row gives the full repo-relative folder path and either the ids of its entries or "never asks the user anything". A folder's review covers its `SKILL.md` and its reference files (`refs/`, `templates/`, `rules/` and the like), found through the search hits of `./artifacts/t1-search-hits.txt`; for a folder with no hit, read the headings of its `SKILL.md` before writing "never asks".

Then add `## Asking places in skills` with one entry, with the fields listed in Constraints, for every place where one of these 19 folders stops to ask the user. Continue the `P-<n>` numbering after the command entries. Where a place is the same stop already entered for a command file, write one entry and name both files in it. The existing Decide call in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` is named in the row of `sc-coordinator-protocol` as "already calls Decide" and is not a new entry.

Acceptance criteria:
- The skill coverage table holds one row for each of the 19 folders named above, each with its full path `src/superclaude/skills/<folder>`, and each with entry ids or "never asks the user anything".
- Every new entry names a file and a step with a line number, and a Read of that line shows the question the entry describes.
- Every new entry has all the fields listed in Constraints, and no id is used twice in the file.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Task 4: Add the coverage rows and the entries for the other 19 skill folders

Depends on: Task 3

In `docs/designs/decide-call-sites.md` extend the table `## Coverage: skill folders` with exactly one row for each of these 19 folders under `src/superclaude/skills/`: `sc-iteration-clickup-protocol`, `sc-iteration-plan-protocol`, `sc-pm-protocol`, `sc-post-release-protocol`, `sc-pr-submit-protocol`, `sc-recommend`, `sc-reflect-protocol`, `sc-release-pipeline-protocol`, `sc-release-prep-protocol`, `sc-release-protocol`, `sc-release-split-protocol`, `sc-release-testing-protocol`, `sc-spec-panel-stoprule-protocol`, `sc-swarm-wizard-protocol`, `sc-sweep-protocol`, `sc-task-protocol`, `sc-troubleshoot-protocol`, `sc-validate-tests-protocol`, `sc-workflow-protocol`. Rows and entries follow the same rules as Task 3: the full folder path; entry ids or "never asks the user anything"; a review of `SKILL.md` and the reference files through the search hits of `./artifacts/t1-search-hits.txt`; one entry per asking place under `## Asking places in skills`, with the fields listed in Constraints and the `P-<n>` numbering continued.

Acceptance criteria:
- The skill coverage table holds 38 rows in all, one for each folder named in Task 3 and in this task, each with its full path.
- Every new entry names a file and a step with a line number, and a Read of that line shows the question the entry describes.
- Every new entry has all the fields listed in Constraints, and no id is used twice in the file.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Phase 4: Ranking and the question for the owner

## Task 5: Rank the asking places and give a reason for the top five

Depends on: Task 4

In `docs/designs/decide-call-sites.md` add `## Ranking`, placed after `## Decide today` and before the coverage tables. It first states the ranking rule in two or three plain sentences: value is how often the question interrupts a person and how much a recommendation attached to it would help, set against the cost of the call (time, model calls) and the harm if a wrong recommendation is acted on; a place whose answer only the owner may settle, or that needs a Decide setting that does not run today, ranks lower. Then one table lists every entry id of the file exactly once, in rank order, with the place in a few words, the kind of answer and the Decide setting it needs. Under the table, `### The five to do first` gives each of the top five a short reason of one to three sentences. If the file holds fewer than five entries, say so and give a reason for each.

Acceptance criteria:
- `## Ranking` lists every `P-<n>` id that has an entry exactly once, and no id that has no entry.
- `### The five to do first` holds five reasons (or one per entry when there are fewer than five), each naming its entry id and file.
- The ranking rule is stated before the table, and no ranked place is described as approved or decided.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Task 6: End the file with the one question for the owner and record the three checks

Depends on: Task 5

End `docs/designs/decide-call-sites.md` with one ask block, outside any code fence and as the last part of the file. Its first line starts exactly `DECISION NEEDED:` and asks, in one plain sentence, which of the listed places get a Decide call and whether the call is automatic. Under it: `Category: owner-only`; `Context:` (one to three sentences for a reader coming in blind, at most 600 characters); `Options:` with at least three lines `- <label>: <what choosing it does>` (for example: the five places named first, with the call made automatically; the five places named first, with the call made only when a person asks for it; no place for now, until the deeper Decide runs of issue 1720 work; other places, named by the owner); `Recommend: <label> (Agent triage): <reason>`; and `Evidence: docs/designs/decide-call-sites.md`. Each option says what would happen next (each pick becomes its own issue; nothing is wired by this file). The block recommends and decides nothing.

Then run the three checks from the repository root and save their commands and output to `./artifacts/t6-checks.log`: a count that each of the 46 command file paths and each of the 38 skill folder paths named in Tasks 2 to 4 appears in the file; a check that every path starting `src/superclaude/` or `docs/` that the file cites exists on disk; and `git status --short -- src/superclaude plugins .claude` together with `git diff --name-only origin/integration -- src/superclaude`, both of which must print nothing.

Acceptance criteria:
- The last block of `docs/designs/decide-call-sites.md` is one ask block whose first line starts `DECISION NEEDED:`, with `Category: owner-only`, `Context`, at least three `Options` lines that each say what choosing it does, a `Recommend` line with an authority label, and `Evidence`; the file holds exactly one line that starts `DECISION NEEDED:`.
- `./artifacts/t6-checks.log` shows 46 of 46 command files and 38 of 38 skill folders found in the file, zero cited paths missing on disk, and empty output for both commands that look for changes under `src/superclaude`.
- The file contains no em dash and no en dash.
- `git status --short` lists only `docs/designs/decide-call-sites.md` outside `.dev/`.
