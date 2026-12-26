---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-015542
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Ranked list of the places where commands and skills ask the user (issue 919)

Source: ./source.md

Goal: One new file, `docs/designs/decide-call-sites.md`, lists every place where a command file under `src/superclaude/commands` or a skill folder under `src/superclaude/skills` stops to ask the user a question or puts a set of decisions to them, ranks those places by the value of a call to Decide (`/sc:decide`, the tool that recommends an answer to an open decision), and ends with the one question for the owner. No other file in the repository changes.

## Constraints

- Scope is the narrowed text summarised in `./source.md`: one written, ranked list. Decide is wired into nothing, and no command, skill or agent file is changed. No file under `src/superclaude/`, `plugins/` or `.claude/` is created, edited or deleted.
- The only delivery file is `docs/designs/decide-call-sites.md`. Evidence goes under `./artifacts/` in this package.
- Coverage is of today's files: the 46 command files (`src/superclaude/commands/*.md` without `README.md`) and the 38 skill folders of `src/superclaude/skills/` named in Tasks 2 to 4. Agents are not reviewed.
- An asking place is a step that does one of two things. It stops and waits for a person's answer to a question (also when the question goes to the coordinator that stands in for the owner). Or it puts a set of decisions to the user: it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait. A rule that says a step must not ask, an example, quoted text, and a message to another agent that no person answers are not asking places.
- A prompt inside a script counts. A script in a skill folder that stops for typed input (for example `src/superclaude/skills/ccsession-tag/session_keep.py`, the `input(` call near line 1111) is an asking place of that skill, and its entry says it is a script prompt. So is a printed message that puts a question or a decision to a person (for example `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` line 1707); a notice that only reports waiting is not.
- Method, in this order. First the text searches of Task 1. Then every command file and every tracked file of the 38 skill folders (`git ls-files`, so also scripts, JSON, YAML, text and extensionless files) is read in full by a helper agent on a small model (Haiku 5.5, read-only), which lists the asking places it finds; the searches are leads for the helpers and never the only evidence. The session that writes the list then reads only the steps the searches and the helpers point to. Two large models are never put on the same job, and no helper runs on a large model.
- Every candidate place gets a row in the ledger `./artifacts/places-ledger.md` with the columns file, line, found by (the search term, `helper`, or both) and disposition (`P-<n>`, the id of its entry, or `ruled out:` with a reason). A row is required for every place a helper listed and for every hit line of the three searches of Task 1. No row is left without a disposition.
- A coverage row may say "never asks the user anything" only when the ledger holds no row with an entry id for that file or folder and the helper read record shows that every line of each of its tracked files was read.
- The list recommends and decides nothing for the owner. It must say that it is not permission to call Decide anywhere.
- The file is plain English for a reader who has not seen this work: every issue number or internal name is explained where it first appears, and it uses no em dash and no en dash. Where a quoted heading holds such a dash, the entry writes a hyphen in its place and gives the line number, so the reader can still find it.
- Create no GitHub issue and write nothing on issue 919; follow-ups go into the pull request text.
- An entry (one asking place) has these fields: an id `P-<n>`; the command or skill; the repo-relative file and the step (heading text plus line number); what is asked or which decisions are put to the user; the kind of answer (a matter of fact, a choice between stated options, or something only the owner may settle); what a Decide call would gain; what it would cost; and which Decide setting it needs (the basic single-model setting that runs today, the deeper runs of issue 1720, or the quick mode of issue 1140).

## Phase 1: Search evidence and the file skeleton

## Task 1: Create docs/designs/decide-call-sites.md with its opening sections and the search evidence

Create `docs/designs/decide-call-sites.md`. Its frontmatter starts with `ask_format: 1` (the file ends with a question for a person, added in Task 6). Its first prose section is `## In plain words`, at most 15 lines, with three labelled parts written for this file and not copied from `./source.md`. `Background:` says in one or two sentences what the list is and that nothing is wired by it. `What each answer does:` has one line for each of the four options of the closing question, with the same labels Task 6 uses: `Top five, automatic` (each of the five places named first becomes its own issue to add a Decide call that runs without being asked), `Top five, on request` (the same five issues, but the call runs only when a person asks for it), `None for now` (no issue is opened until the deeper Decide runs of issue 1720 work) and `Other places` (the owner names the places and says whether their call is automatic or on request, and each becomes its own issue). `Risks:` says that the list could be read as permission to call Decide everywhere and is not, and that Decide's deeper settings are still switched off (issue 1720).

Then write `## How this list was made`, which states: the commit the review was made at (`git rev-parse HEAD`); the counts (46 command files, 38 skill folders); the definition of an asking place from Constraints; the search terms used; that every command file and every tracked file of the 38 skill folders was then read in full by a helper on a small model; that the session writing the list read the steps the searches and the helpers pointed to; that the read record is the helpers' own report; where the ledger and the read records are kept (the package folder of this plan, named by its id); and the two limits recorded in `.dev/issues/919/analysis/analyze-commands.md` that apply to every entry (with the basic setting the calling session answers the question itself, so a direct call adds no second model, `src/superclaude/skills/sc-decide-protocol/SKILL.md`; and a call that passes the question as typed text records this repository's name in its request file, same file). Re-read the cited lines of that skill file before quoting them. It also says that a place that no search term matches and no helper lists still passes the checks. Then write `## Decide today`, which names the one existing call (`src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, the coordinator's watch step) and the rule file that says which questions a Decide answer may be sent for (`src/superclaude/core/WORKER-CONTRACT.md`), each with the line number confirmed by a fresh Read.

Run three searches with `git grep`, which reads every tracked file, over `src/superclaude/commands` and `src/superclaude/skills`, case-insensitive, and save the matching lines with file and line number. Core terms, saved to `./artifacts/t1-hits-core.txt`: `AskUserQuestion`, `DECISION NEEDED`, `ask the user`, `STOP and ask`. Wide terms, saved to `./artifacts/t1-hits-wide.txt`: `prompt user`, `prompt the user`, `ask user`, `asks the user`, `wait for the user`, `user approval`, `confirm with the user`, `confirm before`, `present to user`, `present to the user`, `y/n`, `yes/no`, `yes / no`, `STOP AND WAIT`, `--interactive`, `outstanding decisions`, `user decision`. Script search, over files that are not Markdown, saved to `./artifacts/t1-hits-scripts.txt`: `input(`, `getpass`, `read -p`, `read -r -p`, `select ` at the start of a shell line, `click.confirm`, `click.prompt`, `questionary`. A term with no match is recorded as "no match".

Create the ledger `./artifacts/places-ledger.md` with its header row and one row, without a disposition yet, for every line of the three hit files.

Acceptance criteria:
- `docs/designs/decide-call-sites.md` exists, its frontmatter's first key is `ask_format: 1`, and its first prose section is `## In plain words` with the three labelled parts, at most 15 lines.
- `What each answer does:` holds four lines with the labels `Top five, automatic`, `Top five, on request`, `None for now` and `Other places`, and the file nowhere says "No answer needed".
- The sections `## How this list was made` and `## Decide today` exist and hold the commit, both counts, the definition, the search terms, the helper read, both limits and the one existing call, each cited path existing on disk. The file does not say that only the steps the searches pointed to were read.
- The three hit files exist and hold file-and-line matches or "no match" for every term listed above, and `./artifacts/places-ledger.md` holds one row for every line of the three hit files.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Phase 2: Commands

## Task 2: Read the 46 command files, then add their coverage table and entries

Depends on: Task 1

Start read-only helper agents on Haiku 5.5 for the 46 files under `src/superclaude/commands/` named below, in batches of at most 3,000 lines. Each helper gets the definition of an asking place from Constraints, the wide-search hit lines of its files as leads, and this instruction: read every file in full, in consecutive ranges of at most 500 lines for a longer file; return for each file its path, its total line count, the line ranges read, and every asking place found (line number, the words quoted from that line, and whether it is a question or a set of decisions), or "none". Save each helper's answer unchanged to `./artifacts/t2-read-<batch>.md`. A file whose answer does not show ranges from line 1 to its last line (`wc -l`) with no gap is read again, and that answer is saved beside the first one with `-r<n>` after the batch name (`-r1`, `-r2` and so on); a file's latest answer is the one naming it with the highest `n`, or else the first. Add one ledger row for every place a helper listed.

Then read the step behind every ledger row of these 46 files and give the row its disposition: an entry id, or `ruled out:` with a reason.

In `docs/designs/decide-call-sites.md` add `## Coverage: command files`, a table with exactly one row for each of these 46 files under `src/superclaude/commands/`: `adversarial.md`, `agent.md`, `analyze.md`, `auggie-review.md`, `brainstorm.md`, `business-panel.md`, `cleanup-audit.md`, `cleanup.md`, `cli-eval.md`, `closeout.md`, `coordinator.md`, `decide.md`, `design.md`, `document.md`, `explain.md`, `git.md`, `graph.md`, `handoff.md`, `help.md`, `impact.md`, `implement.md`, `init-lite.md`, `issue.md`, `iteration-clickup.md`, `iteration-plan.md`, `pm.md`, `post-release.md`, `pr-submit.md`, `recommend.md`, `reflect.md`, `release-pipeline.md`, `release-prep.md`, `release-split.md`, `release-testing.md`, `release.md`, `research.md`, `spec-panel-stoprule.md`, `spec-panel.md`, `swarm-wizard.md`, `sweep.md`, `task.md`, `test.md`, `troubleshoot.md`, `validate-tests.md`, `workflow.md`, `worktrees.md`. The table has three columns: the full repo-relative path; "Asks itself" (the ids of its entries, or "never asks the user anything"); and "Hands over to" (the skill folder the file activates, or "nothing"). A file can have entry ids and a skill at once, for example `task.md`.

Then add `## Asking places in command files`: one entry per stop, with the fields listed in Constraints, for the ledger rows of these files that were not ruled out; rows of one stop share its id.

Acceptance criteria:
- `./artifacts/t2-read-*.md` name each of the 46 files at least once, and each file's latest answer is complete, with ranges from line 1 to the line count that `wc -l` prints and no gap.
- Every ledger row for a file under `src/superclaude/commands/` has a disposition, and every place listed in `./artifacts/t2-read-*.md` has a ledger row. The ledger holds rows for `src/superclaude/commands/cleanup.md` lines 142 to 144 and `src/superclaude/commands/task.md` line 95, each with an entry id.
- The coverage table has 46 rows, one per file named above, each with its full path `src/superclaude/commands/<name>.md` in the first column and both other columns filled; a row says "never asks the user anything" only when no ledger row for that file carries an entry id.
- Every entry names a file and a step with a line number, and a Read of that line shows the question or the set of decisions the entry describes.
- Every entry has all the fields listed in Constraints, with ids `P-<n>` unique in the file.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Phase 3: Skills

## Task 3: Read the first 19 skill folders, then add their coverage rows and entries

Depends on: Task 2

For these 19 folders under `src/superclaude/skills/`, start helpers as in Task 2 over every tracked file of each folder (`git ls-files src/superclaude/skills/<folder>`), at any depth (`SKILL.md`, `refs/`, `templates/`, `rules/` and the like): `ccsession-tag`, `confidence-check`, `sc-adversarial-protocol`, `sc-auggie-review-protocol`, `sc-bare-review`, `sc-brainstorm-protocol`, `sc-cleanup-audit-protocol`, `sc-cli-eval-protocol`, `sc-closeout-protocol`, `sc-coordinator-protocol`, `sc-crash-recovery`, `sc-decide-protocol`, `sc-git-protocol`, `sc-graph-protocol`, `sc-handoff-protocol`, `sc-impact-protocol`, `sc-implement-protocol`, `sc-init-lite-protocol`, `sc-issue-protocol`. The same batch size, the same instruction and the same re-read rule apply; a file of more than 1,500 lines is given to a helper alone, even when it is longer than the batch limit. A file with a line too long to be read whole (such as `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`) is also given to a helper alone, which reads it in consecutive byte ranges (`cut -b`) that reach its size (`wc -c`) and returns them. Save the answers unchanged to `./artifacts/t3-read-<batch>.md` and add one ledger row for every place a helper listed.

Then read the step behind every ledger row of these 19 folders and give the row its disposition.

In `docs/designs/decide-call-sites.md` add `## Coverage: skill folders`, a table that this task fills with exactly one row for each of the 19 folders. Each row gives the full repo-relative folder path in the first column and, in the second, the ids of its entries or "never asks the user anything". The existing Decide call in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` is named in the row of `sc-coordinator-protocol` as "already calls Decide" and is not a new entry; the showing of the outstanding decisions in the same file (near line 38) is an asking place with an entry.

Then add `## Asking places in skills` with one entry per stop, with the fields listed in Constraints, for the ledger rows of these 19 folders that were not ruled out; rows of one stop share its id. Continue the `P-<n>` numbering after the command entries. Where a place is the same stop already entered for a command file, write one entry, name both files in it, and give the second ledger row the disposition of that entry id.

Acceptance criteria:
- `./artifacts/t3-read-*.md` name every tracked file of the 19 folders at least once (compare with `git ls-files src/superclaude/skills/<folder>`), and each file's latest answer is complete, with ranges from line 1 to the line count that `wc -l` prints and no gap (byte ranges from byte 1 to `wc -c`).
- Every ledger row for a file in these 19 folders has a disposition, and every place listed in `./artifacts/t3-read-*.md` has a ledger row. The ledger holds rows, each with an entry id, for `src/superclaude/skills/ccsession-tag/session_keep.py` (the `input(` prompt), the session-name prompt of `src/superclaude/skills/ccsession-tag/ccsession` (near line 2299) and `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` line 38.
- The skill coverage table holds one row for each of the 19 folders named above, each with its full path `src/superclaude/skills/<folder>` in the first column; a row says "never asks the user anything" only when no ledger row for that folder carries an entry id.
- Every new entry names a file and a step with a line number, and a Read of that line shows the question or the set of decisions the entry describes.
- Every new entry has all the fields listed in Constraints, and no id is used twice in the file.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Task 4: Read the other 19 skill folders, then add their coverage rows and entries

Depends on: Task 3

Do for these 19 folders under `src/superclaude/skills/` what Task 3 did for the first 19, with the helper answers saved to `./artifacts/t4-read-<batch>.md`: `sc-iteration-clickup-protocol`, `sc-iteration-plan-protocol`, `sc-pm-protocol`, `sc-post-release-protocol`, `sc-pr-submit-protocol`, `sc-recommend`, `sc-reflect-protocol`, `sc-release-pipeline-protocol`, `sc-release-prep-protocol`, `sc-release-protocol`, `sc-release-split-protocol`, `sc-release-testing-protocol`, `sc-spec-panel-stoprule-protocol`, `sc-swarm-wizard-protocol`, `sc-sweep-protocol`, `sc-task-protocol`, `sc-troubleshoot-protocol`, `sc-validate-tests-protocol`, `sc-workflow-protocol`. That is: helpers over every tracked file of each folder with the batch size, instruction and re-read rule of Task 2 and the 1,500-line and long-line rules of Task 3; one ledger row per place a helper listed; a disposition for every ledger row of these folders after a Read of its step; one row per folder added to the table `## Coverage: skill folders`, with the full folder path and the entry ids or "never asks the user anything"; one entry per stop not ruled out (rows of one stop share its id) under `## Asking places in skills`, with the fields listed in Constraints and the `P-<n>` numbering continued; and one entry naming both files where a place is the same stop as an earlier entry.

Acceptance criteria:
- `./artifacts/t4-read-*.md` name every tracked file of the 19 folders at least once (compare with `git ls-files src/superclaude/skills/<folder>`), and each file's latest answer is complete, with ranges from line 1 to the line count that `wc -l` prints and no gap (byte ranges from byte 1 to `wc -c`).
- Every ledger row for a file in these 19 folders has a disposition, and every place listed in `./artifacts/t4-read-*.md` has a ledger row. The ledger holds rows for `src/superclaude/skills/sc-release-split-protocol/SKILL.md` lines 177, 228 and 374, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` line 359, `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md` line 77 and `src/superclaude/skills/sc-task-protocol/SKILL.md` lines 235 to 236, each with an entry id.
- The skill coverage table holds 38 rows in all, one for each folder named in Task 3 and in this task, each with its full path in the first column; a row says "never asks the user anything" only when no ledger row for that folder carries an entry id.
- Every new entry names a file and a step with a line number, and a Read of that line shows the question or the set of decisions the entry describes.
- Every new entry has all the fields listed in Constraints, and no id is used twice in the file.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Phase 4: Ranking and the question for the owner

## Task 5: Rank the asking places and give a reason for the top five

Depends on: Task 4

In `docs/designs/decide-call-sites.md` add `## Ranking`, placed after `## Decide today` and before the coverage tables. It first states the ranking rule in two or three plain sentences: value is how often the place interrupts a person and how much a recommendation attached to it would help, set against the cost of the call (time, model calls) and the harm if a wrong recommendation is acted on; a place whose answer only the owner may settle, a script prompt, or a place that needs a Decide setting that does not run today ranks lower. Then one table lists every entry id of the file exactly once, in rank order, with the place in a few words, the kind of answer and the Decide setting it needs. Under the table, `### The five to do first` gives each of the top five a short reason of one to three sentences. If the file holds fewer than five entries, say so and give a reason for each.

Acceptance criteria:
- `## Ranking` lists every `P-<n>` id that has an entry exactly once, and no id that has no entry.
- `### The five to do first` holds five reasons (or one per entry when there are fewer than five), each naming its entry id and file.
- The ranking rule is stated before the table, and no ranked place is described as approved or decided.
- `git status --short -- src/superclaude plugins .claude` prints nothing.

## Task 6: End the file with the one question for the owner and record the checks

Depends on: Task 5

End `docs/designs/decide-call-sites.md` with one ask block, outside any code fence and as the last part of the file. Its first line starts exactly `DECISION NEEDED:` and asks, in one plain sentence, which of the listed places get a Decide call and whether the call is automatic. Under it: `Category: owner-only`; `Context:` (one to three sentences for a reader coming in blind, at most 600 characters); `Options:` with four lines `- <label>: <what choosing it does>`, using the labels and meanings of Task 1 (`Top five, automatic`, `Top five, on request`, `None for now`, `Other places`); `Recommend: <label> (Agent triage): <reason>`; and `Evidence: docs/designs/decide-call-sites.md`. Each option says what would happen next (each pick becomes its own issue; nothing is wired by this file). The block recommends and decides nothing.

Then run these checks from the repository root and save their commands and output to `./artifacts/t6-checks.log`:

- Rows: each of the 46 command file paths is the first cell of exactly one row of `## Coverage: command files`, and each of the 38 skill folder paths is the first cell of exactly one row of `## Coverage: skill folders`. A path that only appears elsewhere in the file does not count.
- Disk: the file names of `src/superclaude/commands/*.md` without `README.md`, and the folder names of `src/superclaude/skills/`, are the same sets as the rows of the two tables. If the branch has taken in newer commits and a name was added or removed, add or remove its row (reading a new file as in Tasks 2 to 4) and run the check again.
- Paths and lines: every path starting `src/superclaude/` or `docs/` that the file cites exists on disk, and every cited line number is within the length of its file.
- Ledger: no row of `./artifacts/places-ledger.md` lacks a disposition; every entry id in the ledger has an entry in the file and every entry in the file has a ledger row; every place listed in `./artifacts/t2-read-*.md`, `./artifacts/t3-read-*.md` and `./artifacts/t4-read-*.md`, and every line of `./artifacts/t1-hits-core.txt`, `./artifacts/t1-hits-wide.txt` and `./artifacts/t1-hits-scripts.txt`, has a ledger row, compared by file and line; a missing row or a `ruled out:` without a reason fails the check.
- Read record: every command file and every tracked file inside the 38 skill folders (`git ls-files src/superclaude/skills`, without the files directly in that folder) is named in a read file, and its latest answer has ranges from line 1 to its line count with no gap (byte ranges from byte 1 to `wc -c`).
- Nothing changed: `git status --short -- src/superclaude plugins .claude` and `git diff --name-only origin/integration...HEAD -- src/superclaude plugins` (three dots: only this branch's own recorded changes) both print nothing.

Acceptance criteria:
- The last block of `docs/designs/decide-call-sites.md` is one ask block whose first line starts `DECISION NEEDED:`, with `Category: owner-only`, `Context`, four `Options` lines whose labels are the four labels of the `What each answer does:` lines, a `Recommend` line with an authority label, and `Evidence`; the file holds exactly one line that starts `DECISION NEEDED:`.
- `./artifacts/t6-checks.log` shows 46 of 46 command rows and 38 of 38 skill folder rows, equal name sets against the disk, zero cited paths missing and zero cited lines out of range, zero ledger rows without a disposition or with `ruled out:` and no reason, zero listed places or search hits without a ledger row, zero files in scope without a complete read record, and empty output for both commands that look for changes.
- The file contains no em dash and no en dash, and nowhere says "No answer needed".
- `git status --short` lists only `docs/designs/decide-call-sites.md` outside `.dev/`.
