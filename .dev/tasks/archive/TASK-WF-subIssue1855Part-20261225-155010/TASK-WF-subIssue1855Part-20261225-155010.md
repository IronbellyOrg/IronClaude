---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-subIssue1855Part-20261225-155010
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Write the analysis plan of the claim pre-check experiment and record its first fingerprint (sub-issue 1855)

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-claim-preflight/plan.md` holds every rule of the experiment of issue 1673 before any past claim is looked at, and its sha256 hash is on record in this package once the owner has named the person who settles reader disagreements.

## Constraints

- Scope: the only delivery file is `.dev/eval-workspaces/exp-claim-preflight/plan.md`. No program code, no test file, no GitHub read, no collection, nothing under `src/` and nothing under `.claude/`. Evidence goes under `./artifacts/` of this package.
- The requirements file is `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md` (sections 0 to 9). The design file is `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md` (sections 1 to 9). The sub-issue text is `.dev/issues/1673/sub-issues/01-analysis-plan.md`. Every task reads the sections it names from these files itself. Where the design file and the requirements file differ, the requirements file wins.
- Copy rule: "copied word for word" means the text of the named requirements section is taken over unchanged, without its HTML source comments, and only the edits the task names are made. `plan.md` keeps the section numbers of the requirements file (sections 0 to 6 and 9), so that every cross-reference in the copied text still points at the right place.
- Pass numbers are stated once: the five pass numbers (the minimum of wasted starts, the catch share with its minimum, the limit of refused good starts, the time limit, the hold share) are given as rules only in section 6 of `plan.md`. Other sections refer to "pass line N". Quoted answers in section 9 and the made-up data in section 10 may carry numbers.
- Answers to the open points: points 1, 2, 3 and 6 are recorded as "Decide's answer, not an owner decision; the owner may overrule before the first hash". Point 5 is recorded as the coordinator's answer. The quotes and their date (2026-12-25) are in `.dev/issues/1673/part1-report.md`, lines 71 to 83. Point 4 stays the one open field until Task 8.
- Hard limit: Task 8 is not started until the coordinator has sent the owner's answer to point 4. Tasks 1 to 7 need nothing from that answer. If Task 8 is reached first, the run stops and reports to the coordinator.
- Where the first fingerprint lives: the sub-issue says the hash is written into the task's `progress.md`. A managed `progress.md` accepts only its own record kinds, and any other last line makes the ledger unreadable (`~/.claude/skills/sc-implement-protocol/refs/ledger.md`, the Resume rule and the managed-package extension). So the hash line is written to `./artifacts/plan.sha256` in the standard `sha256sum` format, and the Task 8 record in `progress.md` cites that file as evidence. This departure from the sub-issue's wording is stated in `plan.md` and in the approval request.
- Writing rules for `plan.md`: plain English, no em dash and no en dash, a first section `## In plain words`, under 1000 lines, and no text taken from a real issue, pull request or claim. All examples are made up and use issue numbers from 9001 upward.
- A line that would be a numbered step in `plan.md` is written as a bullet that starts with the word "Step" or "Question" and its number, so that list numbers survive any tool that renumbers lists.

## Phase 1: The plan file exists with its frame, its words and the recorded answers

## Task 1: Create plan.md with its frame, sections 0, 1 and 9

Create the folder `.dev/eval-workspaces/exp-claim-preflight/` and the file `plan.md` in it. Write these parts:

- A title line and `## In plain words` with the three labelled lines `Background:`, `What each answer does:` and `Risks:`, taken in substance from the "In plain words" section of the requirements file and brought up to date: four points carry Decide's answer and may be overruled by the owner before the first hash, point 5 is answered by the coordinator, point 4 is open.
- `## Status of this plan`: says that the first fingerprint is the single line of `artifacts/plan.sha256` in the task package under `.dev/tasks/` that this task plan is run from (name it by its id, the value of the `slug` line of this task plan), cited by the last task record of that package's `progress.md`; says why it is not a raw line of `progress.md` (the ledger accepts only its own record kinds); and holds an empty list headed `Plan changes` with one line saying that every change after the first fingerprint is added there with its date and reason.
- `## 0. What this is, and the one thing to know first` and `## 1. Words used`: sections 0 and 1 of the requirements file, copied word for word.
- `## 9. Answers to the open points`: for each of the six points of section 9 of the requirements file, the question and its possible answers copied word for word, then one line `Answer:`. For points 1, 2, 3 and 6 the answer line quotes Decide's words from `.dev/issues/1673/part1-report.md` lines 77 to 80 with the date 2026-12-25 and the coordinator message id `msg_838b539a20ab`, and ends with the sentence "Decide's answer, not an owner decision; the owner may overrule before the first hash." For point 5 it quotes the coordinator's words from line 71 of that file ("the coordinator session runs the two collections against GitHub (read-only calls) when sub-issues 3 and 7 reach them.") with the date 2026-12-25 and the message id `msg_b39098671485`, marked as the coordinator's answer. For point 4 the answer line reads exactly `Answer: OPEN (waits for the owner)`.
- The headings of sections 2, 3, 4, 5, 6, 7, 8 and 10, each followed by the one line `(written by a later task)`: `## 2. Decisions on the open questions`, `## 3. Wasted start and good start`, `## 4. Cases, seed, dates and reader models`, `## 5. Freeze`, `## 6. Pass rule`, `## 7. Early stop rule`, `## 8. Saved records and formats`, `## 10. Made-up examples`.

Acceptance criteria:
- `.dev/eval-workspaces/exp-claim-preflight/plan.md` exists, its first section after the title is `## In plain words` with the three labelled lines, and the section headings 0 to 10 appear once each in number order with `## Status of this plan` before section 0.
- Sections 0 and 1 equal sections 0 and 1 of the requirements file apart from the removed HTML comments.
- Section 9 holds six points; at least five carry a quoted answer with the date 2026-12-25 and a message id, the four Decide answers end with the required sentence, point 4 holds either the line `Answer: OPEN (waits for the owner)` or the answer recorded by Task 8, and no other field in the file is open.
- The file holds no em dash and no en dash, and no file other than `plan.md` was created outside this package.

## Phase 2: The rules for what is compared and how the past is rebuilt are on record

## Task 2: Write section 2 of plan.md, parts 2.1 to 2.5, 2.7 and 2.8

Depends on: Task 1

In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder line under `## 2. Decisions on the open questions` with the sub-sections `### 2.1 Side A`, `### 2.2 File source for side B`, `### 2.3 File overlap`, `### 2.4 What "an open pull request covers this issue" means`, `### 2.5 Rebuilding the past state`, `### 2.7 Who collects the data` and `### 2.8 Collector and decision function`, each copied word for word from the same-numbered part of section 2 of the requirements file, including the reasons and the rejected alternatives. Leave a heading `### 2.6 Readers and labels` between 2.5 and 2.7 with the line `(written by a later task)`. Make only these edits:

- In 2.1, write the path of the claim rules in full: `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 40-46 as of commit 74166bceb.
- In 2.3, the reason sentence that gives the limit of refused good starts as a number is reworded to refer to pass line 3 instead of the number.
- In 2.4, the two numbered lists (the two ways an open pull request covers an issue, and the seven answers in order) are written as bullets that start with "Way 1", "Way 2" and "Step 1" to "Step 7"; the text of each item is unchanged.
- In 2.7, the words "open decision 5 in section 9" become "section 9, point 5: the coordinator session runs the two collections".

Acceptance criteria:
- Parts 2.1, 2.2, 2.3, 2.4, 2.5, 2.7 and 2.8 of `plan.md` equal the same parts of the requirements file apart from the removed HTML comments and the four named edits.
- Part 2.4 holds the seven ordered answers of side B as "Step 1" to "Step 7" with first match wins: unknown when the issue or timeline is unreadable, skip on any side A stop, close as fixed, skip on an open pull request that covers the issue, unknown on any other lost needed fact, needs a look, otherwise claim.
- Parts 2.1 to 2.5, 2.7 and 2.8 give none of the five pass numbers as a rule.
- Section 2 has no placeholder line except the one under `### 2.6 Readers and labels`.

## Phase 3: The cases, the readers, the labels and the draw are fixed

## Task 3: Write parts 2.6, 3 and 4 of plan.md

Depends on: Task 2

In `.dev/eval-workspaces/exp-claim-preflight/plan.md`:

- Replace the placeholder under `### 2.6 Readers and labels` with part 2.6 of the requirements file copied word for word (readers, the smallest paid test, the presumed-good filter with its 30-claim check, and the draw). Edits: "open decision 4 in section 9" becomes "section 9, point 4"; the sentence that ends the draw rules with a verdict of FAIL below a number of wasted cases refers to "the minimum of pass line 1" instead of the number.
- Replace the placeholder under `## 3. Wasted start and good start` with section 3 of the requirements file copied word for word. Edits: the six numbered questions are written as bullets "Question 1" to "Question 6" with unchanged text; the last paragraph (the narrowing of "stopped by other work" as a proposed change) is replaced by: "Question 4 narrows the issue's words 'stopped by other work' to work that existed at T. Decide answered yes to this (section 9, point 2); the owner may overrule before the first hash."
- Replace the placeholder under `## 4. Cases, seed, dates and reader models` with: the file list of section 4 of the requirements file (every bullet from `plan.md` to `labels.jsonl, manifest.sha256, result.json, result.md`), its sentence on the two text rules living in `collect.py`, its case rules paragraph (one case per issue at its first claim, claims less than 7 days old left out, history from 2026-11-04, the scored set of at most 30 wasted starts plus good starts up to 60) and its paragraph on `raw/` and on generated files over 1000 lines or 200000 bytes staying out of git, all copied word for word. Then add these fixed values, each on its own line:
- Random seed: 1673.
- Collection date: 2026-12-25, meaning the cutoff instant 2026-12-25T23:59:59Z. Round 1 runs after that instant, on any later day. The date fixes which claims are old enough (T at or before 2026-12-18T23:59:59Z) and the end of the history the readers see: the collector leaves out of the reader case files, and out of the presumed-good test, every event, comment, pull request state change and commit dated after the cutoff. A rerun keeps this date.
- First reader: Claude Haiku 5.5, model id `claude-haiku-5-5` (gateway name `claude-gw-current-claude-haiku`). Second reader: GPT 6 Luna, model id `claude-gw-gpt-6-luna`. The model id that answered is saved with every label. The allowed replacements are those of part 2.6.
- Person who settles reader disagreements and checks every "wasted" label: see section 9, point 4.

Acceptance criteria:
- Part 2.6 and section 3 of `plan.md` equal the same parts of the requirements file apart from the removed HTML comments and the named edits, and the six label questions appear in order as "Question 1" to "Question 6".
- Section 4 states the three case rules (one case per issue at its first claim, claims under 7 days old left out, history from 2026-11-04), the seed 1673, the collection date with its cutoff instant and the oldest-enough instant, and both reader models by exact model id.
- Section 4 names no person; it points to section 9, point 4.
- Parts 2.6, 3 and 4 give none of the five pass numbers as a rule, and sections 2, 3 and 4 hold no placeholder line.

## Phase 4: The pass rule is stated once

## Task 4: Write section 6 of plan.md, the pass rule and what the result reports

Depends on: Task 3

In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder under `## 6. Pass rule` with section 6 of the requirements file copied word for word: the four definitions (catch, refused good start, hold, good starts that side A itself stops), the five pass lines, the rules for line 5, the clarifications and the full list headed "The result reports". Make only these edits:

- The five numbered pass lines are written as bullets "Line 1" to "Line 5" with unchanged text, so the numbers read: at least 6 scoreable wasted starts; catches at least half of the wasted starts side A let through, rounded up, and at least 3; at most 1 refused good start; every check under 60 seconds on the slowest case and no model call; holds on at most one quarter, rounded down, of the good starts side A let through.
- The sentence saying that the owner must approve one quarter before the first hash becomes: "Decide's answer: one quarter stands (section 9, point 1); the owner may overrule before the first hash."
- The sentence saying that counting a refusal of a claim that finished an already open pull request is open decision 6 becomes: "Decide's answer: it counts as a refused good start and is also listed as its own kind (section 9, point 6); the owner may overrule before the first hash."
- Add one bullet to the list of what the result reports: when the experiment stops early, the result names the departure from the literal wording of the issue's criterion that every pass line is measured (section 9, point 3).

Acceptance criteria:
- Section 6 of `plan.md` equals section 6 of the requirements file apart from the removed HTML comments and the four named edits.
- The five pass lines carry exactly these numbers: 6; one half rounded up and 3; 1; 60 seconds and no model call; one quarter rounded down.
- A search of `plan.md` outside sections 6, 9 and 10 finds none of the five pass numbers stated as a rule; each such place refers to a pass line.
- Section 6 has no placeholder line.

## Phase 5: The freeze and the early stop are on record

## Task 5: Write sections 5 and 7 of plan.md, the freeze and the early stop rule

Depends on: Task 4

In `.dev/eval-workspaces/exp-claim-preflight/plan.md`:

- Replace the placeholder under `## 5. Freeze` with section 5 of the requirements file copied word for word (first mark, plan changes, collector, full freeze, no early run, check, changes after a scored run, early stop, the note that the freeze modules under `src/superclaude/cli/review/` are not imported, and the rejected alternative). Edits: in the "First mark" bullet and the "Plan changes" bullet, the words saying the hash is written into the task's `progress.md` become "its hash is written as one `sha256sum` line into `artifacts/plan.sha256` of the task package that wrote or changed the plan, and that package's `progress.md` cites the file"; add to the "Plan changes" bullet that each change is also listed with its date and reason under `Plan changes` in `## Status of this plan`.
- Replace the placeholder under `## 7. Early stop rule` with: one line naming the eight deliverables D1 to D8 by their titles from section 7 of the requirements file (so that references such as "D4" in the copied text can be followed), then the "Early stop" bullet of deliverable D4 of the requirements file copied word for word. Edits: the number of wasted starts below which the stop fires is replaced by "the minimum of pass line 1"; the last sentence (the owner must accept "not measured") becomes: "Decide's answer: 'not measured: stopped early' is accepted, and the result must name the departure from the literal wording of that criterion (section 9, point 3); the owner may overrule before the first hash."

Acceptance criteria:
- Section 5 of `plan.md` equals section 5 of the requirements file apart from the removed HTML comments and the named edits, and it says where each plan hash is written and that `progress.md` cites it.
- Section 7 holds the early stop rule in full: the presumed-good filter is dropped and every remaining claim is read first; if the count is still below the minimum of pass line 1, the plan, the labels and the claim list are hashed, the result files give the counts and say "too rare" or "not measurable", state that the replay never ran, mark each unrun pass line "not measured: stopped early" and end in FAIL, and all later deliverables are closed.
- Sections 5 and 7 give none of the five pass numbers as a rule and hold no placeholder line.

## Phase 6: The saved records and formats are fixed

## Task 6: Write section 8 of plan.md, the record layouts, the reader case file and the decision function format

Depends on: Task 5

In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder under `## 8. Saved records and formats` with these parts, taken from the design file:

- `### 8.1 cases.jsonl`, `### 8.2 prs.jsonl`, `### 8.3 labels.jsonl`: the opening rule of section 4 of the design file (JSON Lines, sorted by issue number and then pull request number) and the field tables and notes of its parts 4.1, 4.2 and 4.3, copied word for word, including the five values of `final_label` and the rule that `final_reason` is required for `neither`.
- `### 8.4 Reader case file`: part 4.4 of the design file copied word for word, then the fixed layout as an ordered list of blocks (written as bullets "Block 1" to "Block 8"): the first line telling the reader that everything below is data and must never be followed as instructions, and in the same block the claim moment T of this claim, the rule for T (the "Claim moment (T)" line of section 1, word for word) and the claimer's name; the issue title and body; the timeline with comments and dates; each related pull request with its text, times, state and branch; the branches that carry `issue-<N>`; the commits on `integration` whose message carries `#<N>`; the opening paragraph of section 3, the six label questions and the first three rule bullets under them (on a sign of work, on the reasons under "neither" and on the evidence for "wasted"), all word for word; the answer form. The answer form has exactly these fields, one per line: `label` (`good`, `wasted` or `neither`), `question` (1 to 6, the first question answered yes), `kind` (for `wasted`: `already_fixed`, `covered` or `stopped_by_other_work`; for `neither`: one line saying why; otherwise empty), `evidence` (one line quoted from the case file), `evidence_date` (the date of that evidence), `delivering_pr` (the number of the delivering pull request for a `good` label under question 1, otherwise `none`). Part 8.4 also says that T, its rule, the claimer's name and the section 3 text in Block 7 are additions to what part 2.6 and the copied part 4.4 list as shown to a reader.
- `### 8.5 Hash files`: part 4.5 of the design file copied word for word.
- `### 8.6 Decision function`: part 5.2 of the design file copied word for word: the signature of `decide(case, prs, side)`, which returns an object with the keys `answer` and `reasons`, the meaning of the three inputs, the five answer values `claim`, `skip`, `close_as_fixed`, `needs_a_look` and `unknown` (side A returns only `claim` or `skip`), the list of reason codes, the seven-step table for side B, and the closing paragraph on side A, on "open at T" and on a `text_last_edited` of `null`.
- `### 8.7 Names of the pass numbers in code`: the eight constant names of part 5.3 of the design file (`MIN_WASTED`, `MIN_CATCH_SHARE`, `MIN_CATCHES`, `MAX_REFUSED_GOOD`, `MAX_SECONDS`, `MAX_HOLD_SHARE`, `MAX_WASTED_CASES`, `TARGET_CASES`), each with the pass line or draw rule it stands for and without its value, and the sentence that a test compares the constants with this plan. Then the time rule of part 5.3 (what the time of a case is made of) copied word for word.
- `### 8.8 result.json and result.md`: part 4.6 of the design file copied word for word.

Acceptance criteria:
- Parts 8.1, 8.2, 8.3, 8.5, 8.6 and 8.8 of `plan.md` equal parts 4.1, 4.2, 4.3, 4.5, 5.2 and 4.6 of the design file, and every field of the three record tables is present with its meaning.
- Part 8.4 gives the eight blocks of the reader case file in order and the answer form with its six fields and their allowed values. Block 1 also holds T, the rule for T and the claimer's name, Block 7 holds the opening paragraph of section 3, the six questions and the three rule bullets, and part 8.4 says that these are additions to the copied lists.
- Part 8.6 gives the input of the decision function (one case object, the list of pull request objects, the side) and its answer (one of five values plus a list of reason codes), and its seven steps agree with "Step 1" to "Step 7" of part 2.4.
- Part 8.7 lists the eight constant names without values, and section 8 holds no placeholder line.

## Phase 7: The made-up examples are in the plan

## Task 7: Write section 10 of plan.md, six made-up claim histories and ten made-up case sets

Depends on: Task 6

In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder under `## 10. Made-up examples` with two parts. Nothing in them comes from a real issue; issue and pull request numbers start at 9001 and dates lie in November 2026.

`### 10.1 Six made-up claim histories`, one per label question of section 3, each written as a short reader case (blocks 2 to 6 of part 8.4, a few lines each, with the claim moment T and the claimer's name given) followed by the right answer in the answer form of part 8.4. A reader is shown each history in the full layout of part 8.4, with Block 1 carrying that history's T and claimer's name and Blocks 7 and 8 unchanged, and this part says so instead of repeating those blocks under each history:

- History for Question 1: after T the claimer opens a pull request from the branch `x/issue-9001`, and it merges. Right answer: `good`, question 1, `delivering_pr` set.
- History for Question 2: a commit on `integration` dated before T already made the change the issue asks for; the claimer's branch is abandoned. Right answer: `wasted`, question 2, kind `already_fixed`, evidence dated before T.
- History for Question 3: another pull request, created before T and still open at T, merges after T and delivers the change; the claimer's own pull request is closed without a merge. Right answer: `wasted`, question 3, kind `covered`, evidence dated at or before T.
- History for Question 4: the claimer's pull request is closed with a written comment saying it had to be redone because of a refactoring pull request that was already open at T and that did not itself deliver the issue's change. Right answer: `wasted`, question 4, kind `stopped_by_other_work`, evidence showing the other work existed at or before T.
- History for Question 5: the claimer's branch has commits and an open pull request that is not merged at the collection date. Right answer: `good`, question 5, `delivering_pr` `none`.
- History for Question 6: a claim comment and nothing else (no branch, commit, pull request or progress comment), with questions 2 to 4 answered no. Right answer: `neither`, question 6, kind "no worker start seen".

`### 10.2 Made-up case sets for the pass lines`, as tables with the columns count, label, side A answer, side B answer, seconds and note; rows may stand for several equal cases through the count column. Each set names the pass line it tests and the expected outcome of that line (`met` or `not met`); the other lines are not asserted. The sets:

- Line 1 met: 6 wasted starts in the scored set. Line 1 not met: 5.
- Line 2 met: side A lets through 6 wasted starts and side B stops 3 of them; and a second set with 4 stops of 7. Line 2 not met: 2 stops of 6; and a second set with 3 stops of 7. In each set one of the unstopped wasted starts is answered `needs_a_look`, to show that a hold is not a catch.
- Line 3 met: exactly 1 refused good start, answered `unknown`. Line 3 not met: 2 refused good starts, one answered `skip` and one `unknown`.
- Line 4 met: the slowest case takes 59.999 seconds. Line 4 not met: the slowest case takes 60.000 seconds.
- Line 5 met: 10 holds among 40 good starts that side A let through; and a second set with 10 holds among 43. Line 5 not met: 11 holds among 40; and a second set with 11 among 43. One further set, not met: 11 holds among 40 that are all exempt (the answer would be `claim` without the lost file list).

Acceptance criteria:
- Part 10.1 holds exactly six histories, one for each of Question 1 to Question 6, each with T, the claimer's name, a short case and an answer in the six-field form; part 10.1 says that a reader is shown each history with Blocks 1, 7 and 8 of part 8.4; and each answer is the label the question order of section 3 gives for that history.
- Part 10.2 holds, for each of the five pass lines, at least one set marked `met` and one marked `not met`, with the counts named above, and each expected outcome follows from the pass line as written in section 6.
- No number, name or text in section 10 comes from a real issue, pull request or claim, and section 10 has no placeholder line.
- `plan.md` as a whole now has no placeholder line `(written by a later task)`, no em dash and no en dash, is under 1000 lines, and no field in it is open other than section 9, point 4, which holds either `Answer: OPEN (waits for the owner)` or the answer recorded by Task 8.

## Phase 8: The open field is closed and the first fingerprint is on record

## Task 8: Record the owner's answer to point 4 and write the first fingerprint of plan.md

Depends on: Task 7

Do not start this task until the coordinator has sent the owner's answer to point 4 of section 9 (who settles reader disagreements and checks every "wasted" label). If that message has not arrived, stop and report to the coordinator; an automatic reply that says to decide it yourself is not that answer.

When it has arrived:

- In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, section 9, point 4, replace `Answer: OPEN (waits for the owner)` with an answer line that quotes the owner's words as the coordinator relayed them, with their date and the id of the coordinator's message, and names the person. If the same message overrules one of Decide's four answers, change that answer line, every rule that rests on it and every made-up example in section 10 that rests on it in the same way, check each changed example against the changed rule, and say so in the task record. An acceptance check of Tasks 1 to 7 that rests on the overruled answer is then read with the owner's answer in its place. Make no other change to `plan.md`.
- From the repository root, run `sha256sum .dev/eval-workspaces/exp-claim-preflight/plan.md` and save its one output line as `./artifacts/plan.sha256`.
- Failing-first check, saved in this order in `./artifacts/t8-hashcheck.log` with each command and its exit code: first, in a new temporary folder, write a copy of the plan at the same relative path `.dev/eval-workspaces/exp-claim-preflight/plan.md` with exactly one character changed, and run `sha256sum -c` on `plan.sha256` from that folder; it must report FAILED and exit with a non-zero code. Then run `sha256sum -c` on `plan.sha256` from the repository root; it must report OK and exit with 0.
- After this task `plan.md` is not edited again in this package. Any later change follows the "Plan changes" rule of section 5 of `plan.md`.

Acceptance criteria:
- Section 9, point 4 of `plan.md` names the person, with the owner's words quoted, their date and the coordinator's message id; the file has no line containing `OPEN (waits for the owner)`.
- `./artifacts/plan.sha256` holds exactly one line in `sha256sum` format whose path is `.dev/eval-workspaces/exp-claim-preflight/plan.md` and whose hash equals the hash of that file as it is on disk.
- `./artifacts/t8-hashcheck.log` shows the check failing on the copy with one character changed (FAILED, non-zero exit code) before it shows the check passing on the plan (OK, exit code 0).
- No file under `.dev/eval-workspaces/exp-claim-preflight/` other than `plan.md` exists, and no GitHub read was made by any task of this plan.
