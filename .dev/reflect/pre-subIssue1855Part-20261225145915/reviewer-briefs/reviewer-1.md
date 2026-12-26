# Reviewer 1 brief (analyzer lens), run pre-subIssue1855Part-20261225145915

You review a PLAN (a task list) before it is carried out, against the SOURCE that asked for it. You are an independent reader who did not write the plan. Look for concrete defects: a requirement of the source with no task, two tasks that contradict each other, an acceptance check that cannot be passed or does not test what it claims, a statement about a cited file that the file does not support, a step that would act outside the stated scope. Name the consequence of each defect. A review that finds no defect is valid: then say what you checked. Never invent a finding.

Grade by consequence: a finding is blocking only when correcting it would change a named decision, required behaviour, acceptance check or quoted number that a task rests on; or a required deliverable is missing in substance; or following the text would lose or expose data or act outside the declared scope. A real weakness that nothing named rests on is MAJOR and not blocking. Wording only is MINOR.

You are read-only. Audit the hunks in this brief; you may also Read and Grep under the repository root /home/coder/workspaces/worktrees/IronClaude/issue-1673. The T1 card excerpt is one earlier reader's opinion, not a fact: check it, disagree where the files disagree, and add what it missed.

Short names: PLAN = `.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md`; SRC = `.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/source.md` (the spec, one line); SUB = `.dev/issues/1673/sub-issues/01-analysis-plan.md`; REQ = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`; DESIGN = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`; REPORT1 = `.dev/issues/1673/part1-report.md`.

Your lens: deviations and their causes. Check each deviation the excerpt names, look for contradictions between tasks and for departures from the source that the plan does not declare.

Return your card as text: a short verdict line (PASS or FAIL), your findings in prose with file:line evidence, what you checked, then the findings block described at the end of the first section.

## T1 card excerpt

## Root cause and deviation section (analyzer lens)

Verdict of this pass: the plan covers every requirement of the source. One declared departure from the source wording and four smaller weaknesses were found. None of them stops an implementer from producing the plan file the source asks for.

### D-1 Declared departure: where the first fingerprint is written

- SRC:1 says: "writing the plan's sha256 hash into progress.md (the first fingerprint)". SUB:16 says: "The plan's sha256 hash written into the task's `progress.md`, before any data is collected."
- PLAN:25 moves the hash line to `./artifacts/plan.sha256` and has the Task 8 record in `progress.md` cite that file, giving as reason that a managed `progress.md` accepts only its own record kinds.
- PLAN:185 and PLAN:191 carry this through (the save step and its acceptance check). PLAN:36 and PLAN:115 make the plan file itself say where the hash lives.
- Class: necessary deviation (the literal instruction would break the ledger the executor reads). It is stated openly in PLAN:25. It needs the approver's yes because it changes the literal delivery of SUB:16.
- Grade: Medium. Nothing downstream is wrong if the approver accepts it; if the approver wants the literal wording, Tasks 1, 5 and 8 change.

### D-2 "In plain words" may repeat a pass number outside section 6

- PLAN:35 tells Task 1 to take the "In plain words" lines "in substance" from the requirements file. REQ:12 reads: "The experiment may stop early with FAIL if fewer than 6 wasted starts are found."
- PLAN:22 says the five pass numbers are given as rules only in section 6, and PLAN:104 checks that a search outside sections 6, 9 and 10 finds none of them. Task 1 has no edit telling the writer to refer to pass line 1 in the Risks line.
- Consequence: an implementer who copies REQ:12 fails the check of PLAN:104 in Task 4, or writes the number twice. SUB:26 asks that "The pass numbers are stated once".
- Class: drift risk inside the plan (two tasks disagree). Grade: Medium.

### D-3 After Task 8 the "In plain words" section still says point 4 is open

- PLAN:35 has Task 1 write that "point 4 is open". PLAN:184 has Task 8 replace only the answer line of point 4 and "Make no other change to `plan.md`".
- Consequence: the frozen plan file would say in its first section that point 4 is open while section 9 names the person. The fingerprint then covers a file that contradicts itself in a summary line. No rule or number rests on that line.
- Class: drift risk. Grade: Medium.

### D-4 "that criterion" loses its referent in section 7

- PLAN:116 replaces the last sentence of the early stop bullet (REQ:292, which names REQ-1673004) with a sentence that says "the literal wording of that criterion". The sentence that named the criterion is the one being replaced.
- Consequence: wording only; PLAN:99 words the same thing in full ("the issue's criterion that every pass line is measured"). Grade: Note.

### D-5 Two occurrences of the early-stop number, one edit instruction

- REQ:292 carries the number twice ("with fewer than 6 wasted starts" and "still under 6"). PLAN:116 says "the number of wasted starts below which the stop fires is replaced by" a reference, in the singular. PLAN:120 (acceptance) words only the second occurrence.
- Consequence: wording; PLAN:121 still checks that section 7 gives none of the pass numbers. Grade: Note.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T14:54:09Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1673 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1673

### .dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md:1-194

````text
1	---
2	schema: workflow-plan/1.2
3	source: ./source.md
4	strategy: systematic
5	depth: deep
6	slug: TASK-WF-subIssue1855Part-20261225-145401
7	version: "1"
8	priority: Medium
9	created_date: "2026-12-25"
10	---
11	
12	# Write the analysis plan of the claim pre-check experiment and record its first fingerprint (sub-issue 1855)
13	
14	Source: ./source.md
15	Goal: `.dev/eval-workspaces/exp-claim-preflight/plan.md` holds every rule of the experiment of issue 1673 before any past claim is looked at, and its sha256 hash is on record in this package once the owner has named the person who settles reader disagreements.
16	
17	## Constraints
18	
19	- Scope: the only delivery file is `.dev/eval-workspaces/exp-claim-preflight/plan.md`. No program code, no test file, no GitHub read, no collection, nothing under `src/` and nothing under `.claude/`. Evidence goes under `./artifacts/` of this package.
20	- The requirements file is `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md` (sections 0 to 9). The design file is `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md` (sections 1 to 9). The sub-issue text is `.dev/issues/1673/sub-issues/01-analysis-plan.md`. Every task reads the sections it names from these files itself. Where the design file and the requirements file differ, the requirements file wins.
21	- Copy rule: "copied word for word" means the text of the named requirements section is taken over unchanged, without its HTML source comments, and only the edits the task names are made. `plan.md` keeps the section numbers of the requirements file (sections 0 to 6 and 9), so that every cross-reference in the copied text still points at the right place.
22	- Pass numbers are stated once: the five pass numbers (the minimum of wasted starts, the catch share with its minimum, the limit of refused good starts, the time limit, the hold share) are given as rules only in section 6 of `plan.md`. Other sections refer to "pass line N". Quoted answers in section 9 and the made-up data in section 10 may carry numbers.
23	- Answers to the open points: points 1, 2, 3 and 6 are recorded as "Decide's answer, not an owner decision; the owner may overrule before the first hash". Point 5 is recorded as the coordinator's answer. The quotes and their date (2026-12-25) are in `.dev/issues/1673/part1-report.md`, lines 71 to 83. Point 4 stays the one open field until Task 8.
24	- Hard limit: Task 8 is not started until the coordinator has sent the owner's answer to point 4. Tasks 1 to 7 need nothing from that answer. If Task 8 is reached first, the run stops and reports to the coordinator.
25	- Where the first fingerprint lives: the sub-issue says the hash is written into the task's `progress.md`. A managed `progress.md` accepts only its own record kinds, and any other last line makes the ledger unreadable (`~/.claude/skills/sc-implement-protocol/refs/ledger.md`, the Resume rule and the managed-package extension). So the hash line is written to `./artifacts/plan.sha256` in the standard `sha256sum` format, and the Task 8 record in `progress.md` cites that file as evidence. This departure from the sub-issue's wording is stated in `plan.md` and in the approval request.
26	- Writing rules for `plan.md`: plain English, no em dash and no en dash, a first section `## In plain words`, under 1000 lines, and no text taken from a real issue, pull request or claim. All examples are made up and use issue numbers from 9001 upward.
27	- A line that would be a numbered step in `plan.md` is written as a bullet that starts with the word "Step" or "Question" and its number, so that list numbers survive any tool that renumbers lists.
28	
29	## Phase 1: The plan file exists with its frame, its words and the recorded answers
30	
31	## Task 1: Create plan.md with its frame, sections 0, 1 and 9
32	
33	Create the folder `.dev/eval-workspaces/exp-claim-preflight/` and the file `plan.md` in it. Write these parts:
34	
35	- A title line and `## In plain words` with the three labelled lines `Background:`, `What each answer does:` and `Risks:`, taken in substance from the "In plain words" section of the requirements file and brought up to date: four points carry Decide's answer and may be overruled by the owner before the first hash, point 5 is answered by the coordinator, point 4 is open.
36	- `## Status of this plan`: says that the first fingerprint is the single line of `artifacts/plan.sha256` in the task package `TASK-WF-subIssue1855Part-20261225-145401` under `.dev/tasks/`, cited by the last task record of that package's `progress.md`; says why it is not a raw line of `progress.md` (the ledger accepts only its own record kinds); and holds an empty list headed `Plan changes` with one line saying that every change after the first fingerprint is added there with its date and reason.
37	- `## 0. What this is, and the one thing to know first` and `## 1. Words used`: sections 0 and 1 of the requirements file, copied word for word.
38	- `## 9. Answers to the open points`: for each of the six points of section 9 of the requirements file, the question and its possible answers copied word for word, then one line `Answer:`. For points 1, 2, 3 and 6 the answer line quotes Decide's words from `.dev/issues/1673/part1-report.md` lines 77 to 80 with the date 2026-12-25 and the coordinator message id `msg_838b539a20ab`, and ends with the sentence "Decide's answer, not an owner decision; the owner may overrule before the first hash." For point 5 it quotes the coordinator's words from line 71 of that file ("the coordinator session runs the two collections against GitHub (read-only calls) when sub-issues 3 and 7 reach them.") with the date 2026-12-25 and the message id `msg_b39098671485`, marked as the coordinator's answer. For point 4 the answer line reads exactly `Answer: OPEN (waits for the owner)`.
39	- The headings of sections 2, 3, 4, 5, 6, 7, 8 and 10, each followed by the one line `(written by a later task)`: `## 2. Decisions on the open questions`, `## 3. Wasted start and good start`, `## 4. Cases, seed, dates and reader models`, `## 5. Freeze`, `## 6. Pass rule`, `## 7. Early stop rule`, `## 8. Saved records and formats`, `## 10. Made-up examples`.
40	
41	Acceptance criteria:
42	- `.dev/eval-workspaces/exp-claim-preflight/plan.md` exists, its first section after the title is `## In plain words` with the three labelled lines, and the section headings 0 to 10 appear once each in number order with `## Status of this plan` before section 0.
43	- Sections 0 and 1 equal sections 0 and 1 of the requirements file apart from the removed HTML comments.
44	- Section 9 holds six points; five carry a quoted answer with the date 2026-12-25 and a message id, the four Decide answers end with the required sentence, and the only open field in the whole file is the line `Answer: OPEN (waits for the owner)` under point 4.
45	- The file holds no em dash and no en dash, and no file other than `plan.md` was created outside this package.
46	
47	## Phase 2: The rules for what is compared and how the past is rebuilt are on record
48	
49	## Task 2: Write section 2 of plan.md, parts 2.1 to 2.5, 2.7 and 2.8
50	
51	Depends on: Task 1
52	
53	In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder line under `## 2. Decisions on the open questions` with the sub-sections `### 2.1 Side A`, `### 2.2 File source for side B`, `### 2.3 File overlap`, `### 2.4 What "an open pull request covers this issue" means`, `### 2.5 Rebuilding the past state`, `### 2.7 Who collects the data` and `### 2.8 Collector and decision function`, each copied word for word from the same-numbered part of section 2 of the requirements file, including the reasons and the rejected alternatives. Leave a heading `### 2.6 Readers and labels` between 2.5 and 2.7 with the line `(written by a later task)`. Make only these edits:
54	
55	- In 2.1, write the path of the claim rules in full: `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 40-46 as of commit 74166bceb.
56	- In 2.3, the reason sentence that gives the limit of refused good starts as a number is reworded to refer to pass line 3 instead of the number.
57	- In 2.4, the two numbered lists (the two ways an open pull request covers an issue, and the seven answers in order) are written as bullets that start with "Way 1", "Way 2" and "Step 1" to "Step 7"; the text of each item is unchanged.
58	- In 2.7, the words "open decision 5 in section 9" become "section 9, point 5: the coordinator session runs the two collections".
59	
60	Acceptance criteria:
61	- Parts 2.1, 2.2, 2.3, 2.4, 2.5, 2.7 and 2.8 of `plan.md` equal the same parts of the requirements file apart from the removed HTML comments and the four named edits.
62	- Part 2.4 holds the seven ordered answers of side B as "Step 1" to "Step 7" with first match wins: unknown when the issue or timeline is unreadable, skip on any side A stop, close as fixed, skip on an open pull request that covers the issue, unknown on any other lost needed fact, needs a look, otherwise claim.
63	- Parts 2.1 to 2.5, 2.7 and 2.8 give none of the five pass numbers as a rule.
64	- Section 2 has no placeholder line except the one under `### 2.6 Readers and labels`.
65	
66	## Phase 3: The cases, the readers, the labels and the draw are fixed
67	
68	## Task 3: Write parts 2.6, 3 and 4 of plan.md
69	
70	Depends on: Task 2
71	
72	In `.dev/eval-workspaces/exp-claim-preflight/plan.md`:
73	
74	- Replace the placeholder under `### 2.6 Readers and labels` with part 2.6 of the requirements file copied word for word (readers, the smallest paid test, the presumed-good filter with its 30-claim check, and the draw). Edits: "open decision 4 in section 9" becomes "section 9, point 4"; the sentence that ends the draw rules with a verdict of FAIL below a number of wasted cases refers to "the minimum of pass line 1" instead of the number.
75	- Replace the placeholder under `## 3. Wasted start and good start` with section 3 of the requirements file copied word for word. Edits: the six numbered questions are written as bullets "Question 1" to "Question 6" with unchanged text; the last paragraph (the narrowing of "stopped by other work" as a proposed change) is replaced by: "Question 4 narrows the issue's words 'stopped by other work' to work that existed at T. Decide answered yes to this (section 9, point 2); the owner may overrule before the first hash."
76	- Replace the placeholder under `## 4. Cases, seed, dates and reader models` with: the file list of section 4 of the requirements file (every bullet from `plan.md` to `labels.jsonl, manifest.sha256, result.json, result.md`), its sentence on the two text rules living in `collect.py`, its case rules paragraph (one case per issue at its first claim, claims less than 7 days old left out, history from 2026-11-04, the scored set of at most 30 wasted starts plus good starts up to 60) and its paragraph on `raw/` and on generated files over 1000 lines or 200000 bytes staying out of git, all copied word for word. Then add these fixed values, each on its own line:
77	- Random seed: 1673.
78	- Collection date: 2026-12-25, meaning the cutoff instant 2026-12-25T23:59:59Z. Round 1 runs after that instant, on any later day. The date fixes which claims are old enough (T at or before 2026-12-18T23:59:59Z) and the end of the history the readers see: the collector leaves out of the reader case files, and out of the presumed-good test, every event, comment, pull request state change and commit dated after the cutoff. A rerun keeps this date.
79	- First reader: Claude Haiku 5.5, model id `claude-haiku-5-5` (gateway name `claude-gw-current-claude-haiku`). Second reader: GPT 6 Luna, model id `claude-gw-gpt-6-luna`. The model id that answered is saved with every label. The allowed replacements are those of part 2.6.
80	- Person who settles reader disagreements and checks every "wasted" label: see section 9, point 4.
81	
82	Acceptance criteria:
83	- Part 2.6 and section 3 of `plan.md` equal the same parts of the requirements file apart from the removed HTML comments and the named edits, and the six label questions appear in order as "Question 1" to "Question 6".
84	- Section 4 states the three case rules (one case per issue at its first claim, claims under 7 days old left out, history from 2026-11-04), the seed 1673, the collection date with its cutoff instant and the oldest-enough instant, and both reader models by exact model id.
85	- Section 4 names no person; it points to section 9, point 4.
86	- Parts 2.6, 3 and 4 give none of the five pass numbers as a rule, and sections 2, 3 and 4 hold no placeholder line.
87	
88	## Phase 4: The pass rule is stated once
89	
90	## Task 4: Write section 6 of plan.md, the pass rule and what the result reports
91	
92	Depends on: Task 3
93	
94	In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder under `## 6. Pass rule` with section 6 of the requirements file copied word for word: the four definitions (catch, refused good start, hold, good starts that side A itself stops), the five pass lines, the rules for line 5, the clarifications and the full list headed "The result reports". Make only these edits:
95	
96	- The five numbered pass lines are written as bullets "Line 1" to "Line 5" with unchanged text, so the numbers read: at least 6 scoreable wasted starts; catches at least half of the wasted starts side A let through, rounded up, and at least 3; at most 1 refused good start; every check under 60 seconds on the slowest case and no model call; holds on at most one quarter, rounded down, of the good starts side A let through.
97	- The sentence saying that the owner must approve one quarter before the first hash becomes: "Decide's answer: one quarter stands (section 9, point 1); the owner may overrule before the first hash."
98	- The sentence saying that counting a refusal of a claim that finished an already open pull request is open decision 6 becomes: "Decide's answer: it counts as a refused good start and is also listed as its own kind (section 9, point 6); the owner may overrule before the first hash."
99	- Add one bullet to the list of what the result reports: when the experiment stops early, the result names the departure from the literal wording of the issue's criterion that every pass line is measured (section 9, point 3).
100	
101	Acceptance criteria:
102	- Section 6 of `plan.md` equals section 6 of the requirements file apart from the removed HTML comments and the four named edits.
103	- The five pass lines carry exactly these numbers: 6; one half rounded up and 3; 1; 60 seconds and no model call; one quarter rounded down.
104	- A search of `plan.md` outside sections 6, 9 and 10 finds none of the five pass numbers stated as a rule; each such place refers to a pass line.
105	- Section 6 has no placeholder line.
106	
107	## Phase 5: The freeze and the early stop are on record
108	
109	## Task 5: Write sections 5 and 7 of plan.md, the freeze and the early stop rule
110	
111	Depends on: Task 4
112	
113	In `.dev/eval-workspaces/exp-claim-preflight/plan.md`:
114	
115	- Replace the placeholder under `## 5. Freeze` with section 5 of the requirements file copied word for word (first mark, plan changes, collector, full freeze, no early run, check, changes after a scored run, early stop, the note that the freeze modules under `src/superclaude/cli/review/` are not imported, and the rejected alternative). Edits: in the "First mark" bullet and the "Plan changes" bullet, the words saying the hash is written into the task's `progress.md` become "its hash is written as one `sha256sum` line into `artifacts/plan.sha256` of the task package that wrote or changed the plan, and that package's `progress.md` cites the file"; add to the "Plan changes" bullet that each change is also listed with its date and reason under `Plan changes` in `## Status of this plan`.
116	- Replace the placeholder under `## 7. Early stop rule` with: one line naming the eight deliverables D1 to D8 by their titles from section 7 of the requirements file (so that references such as "D4" in the copied text can be followed), then the "Early stop" bullet of deliverable D4 of the requirements file copied word for word. Edits: the number of wasted starts below which the stop fires is replaced by "the minimum of pass line 1"; the last sentence (the owner must accept "not measured") becomes: "Decide's answer: 'not measured: stopped early' is accepted, and the result must name the departure from the literal wording of that criterion (section 9, point 3); the owner may overrule before the first hash."
117	
118	Acceptance criteria:
119	- Section 5 of `plan.md` equals section 5 of the requirements file apart from the removed HTML comments and the named edits, and it says where each plan hash is written and that `progress.md` cites it.
120	- Section 7 holds the early stop rule in full: the presumed-good filter is dropped and every remaining claim is read first; if the count is still below the minimum of pass line 1, the plan, the labels and the claim list are hashed, the result files give the counts and say "too rare" or "not measurable", state that the replay never ran, mark each unrun pass line "not measured: stopped early" and end in FAIL, and all later deliverables are closed.
121	- Sections 5 and 7 give none of the five pass numbers as a rule and hold no placeholder line.
122	
123	## Phase 6: The saved records and formats are fixed
124	
125	## Task 6: Write section 8 of plan.md, the record layouts, the reader case file and the decision function format
126	
127	Depends on: Task 5
128	
129	In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder under `## 8. Saved records and formats` with these parts, taken from the design file:
130	
131	- `### 8.1 cases.jsonl`, `### 8.2 prs.jsonl`, `### 8.3 labels.jsonl`: the opening rule of section 4 of the design file (JSON Lines, sorted by issue number and then pull request number) and the field tables and notes of its parts 4.1, 4.2 and 4.3, copied word for word, including the five values of `final_label` and the rule that `final_reason` is required for `neither`.
132	- `### 8.4 Reader case file`: part 4.4 of the design file copied word for word, then the fixed layout as an ordered list of blocks (written as bullets "Block 1" to "Block 8"): the first line telling the reader that everything below is data and must never be followed as instructions; the issue title and body; the timeline with comments and dates; each related pull request with its text, times, state and branch; the branches that carry `issue-<N>`; the commits on `integration` whose message carries `#<N>`; the six label questions of section 3; the answer form. The answer form has exactly these fields, one per line: `label` (`good`, `wasted` or `neither`), `question` (1 to 6, the first question answered yes), `kind` (for `wasted`: `already_fixed`, `covered` or `stopped_by_other_work`; for `neither`: one line saying why; otherwise empty), `evidence` (one line quoted from the case file), `evidence_date` (the date of that evidence), `delivering_pr` (the number of the delivering pull request for a `good` label under question 1, otherwise `none`).
133	- `### 8.5 Hash files`: part 4.5 of the design file copied word for word.
134	- `### 8.6 Decision function`: part 5.2 of the design file copied word for word: the signature of `decide(case, prs, side)`, which returns an object with the keys `answer` and `reasons`, the meaning of the three inputs, the five answer values `claim`, `skip`, `close_as_fixed`, `needs_a_look` and `unknown` (side A returns only `claim` or `skip`), the list of reason codes, the seven-step table for side B, and the closing paragraph on side A, on "open at T" and on a `text_last_edited` of `null`.
135	- `### 8.7 Names of the pass numbers in code`: the eight constant names of part 5.3 of the design file (`MIN_WASTED`, `MIN_CATCH_SHARE`, `MIN_CATCHES`, `MAX_REFUSED_GOOD`, `MAX_SECONDS`, `MAX_HOLD_SHARE`, `MAX_WASTED_CASES`, `TARGET_CASES`), each with the pass line or draw rule it stands for and without its value, and the sentence that a test compares the constants with this plan. Then the time rule of part 5.3 (what the time of a case is made of) copied word for word.
136	
137	Acceptance criteria:
138	- Parts 8.1, 8.2, 8.3, 8.5 and 8.6 of `plan.md` equal parts 4.1, 4.2, 4.3, 4.5 and 5.2 of the design file, and every field of the three record tables is present with its meaning.
139	- Part 8.4 gives the eight blocks of the reader case file in order and the answer form with its six fields and their allowed values.
140	- Part 8.6 gives the input of the decision function (one case object, the list of pull request objects, the side) and its answer (one of five values plus a list of reason codes), and its seven steps agree with "Step 1" to "Step 7" of part 2.4.
141	- Part 8.7 lists the eight constant names without values, and section 8 holds no placeholder line.
142	
143	## Phase 7: The made-up examples are in the plan
144	
145	## Task 7: Write section 10 of plan.md, six made-up claim histories and ten made-up case sets
146	
147	Depends on: Task 6
148	
149	In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, replace the placeholder under `## 10. Made-up examples` with two parts. Nothing in them comes from a real issue; issue and pull request numbers start at 9001 and dates lie in November 2026.
150	
151	`### 10.1 Six made-up claim histories`, one per label question of section 3, each written as a short reader case (blocks 2 to 6 of part 8.4, a few lines each, with the claim moment T given) followed by the right answer in the answer form of part 8.4:
152	
153	- History for Question 1: after T the claimer opens a pull request from the branch `x/issue-9001`, and it merges. Right answer: `good`, question 1, `delivering_pr` set.
154	- History for Question 2: a commit on `integration` dated before T already made the change the issue asks for; the claimer's branch is abandoned. Right answer: `wasted`, question 2, kind `already_fixed`, evidence dated before T.
155	- History for Question 3: another pull request, created before T and still open at T, merges after T and delivers the change; the claimer's own pull request is closed without a merge. Right answer: `wasted`, question 3, kind `covered`, evidence dated at or before T.
156	- History for Question 4: the claimer's pull request is closed with a written comment saying it had to be redone because of a refactoring pull request that was already open at T and that did not itself deliver the issue's change. Right answer: `wasted`, question 4, kind `stopped_by_other_work`, evidence showing the other work existed at or before T.
157	- History for Question 5: the claimer's branch has commits and an open pull request that is not merged at the collection date. Right answer: `good`, question 5, `delivering_pr` `none`.
158	- History for Question 6: a claim comment and nothing else (no branch, commit, pull request or progress comment), with questions 2 to 4 answered no. Right answer: `neither`, question 6, kind "no worker start seen".
159	
160	`### 10.2 Made-up case sets for the pass lines`, as tables with the columns count, label, side A answer, side B answer, seconds and note; rows may stand for several equal cases through the count column. Each set names the pass line it tests and the expected outcome of that line (`met` or `not met`); the other lines are not asserted. The sets:
161	
162	- Line 1 met: 6 wasted starts in the scored set. Line 1 not met: 5.
163	- Line 2 met: side A lets through 6 wasted starts and side B stops 3 of them; and a second set with 4 stops of 7. Line 2 not met: 2 stops of 6; and a second set with 3 stops of 7. In each set one of the unstopped wasted starts is answered `needs_a_look`, to show that a hold is not a catch.
164	- Line 3 met: exactly 1 refused good start, answered `unknown`. Line 3 not met: 2 refused good starts, one answered `skip` and one `unknown`.
165	- Line 4 met: the slowest case takes 59.999 seconds. Line 4 not met: the slowest case takes 60.000 seconds.
166	- Line 5 met: 10 holds among 40 good starts that side A let through; and a second set with 10 holds among 43. Line 5 not met: 11 holds among 40; and a second set with 11 among 43. One further set, not met: 11 holds among 40 that are all exempt (the answer would be `claim` without the lost file list).
167	
168	Acceptance criteria:
169	- Part 10.1 holds exactly six histories, one for each of Question 1 to Question 6, each with T, a short case and an answer in the six-field form, and each answer is the label the question order of section 3 gives for that history.
170	- Part 10.2 holds, for each of the five pass lines, at least one set marked `met` and one marked `not met`, with the counts named above, and each expected outcome follows from the pass line as written in section 6.
171	- No number, name or text in section 10 comes from a real issue, pull request or claim, and section 10 has no placeholder line.
172	- `plan.md` as a whole now has no placeholder line `(written by a later task)`, no em dash and no en dash, is under 1000 lines, and its only open field is `Answer: OPEN (waits for the owner)` under section 9, point 4.
173	
174	## Phase 8: The open field is closed and the first fingerprint is on record
175	
176	## Task 8: Record the owner's answer to point 4 and write the first fingerprint of plan.md
177	
178	Depends on: Task 7
179	
180	Do not start this task until the coordinator has sent the owner's answer to point 4 of section 9 (who settles reader disagreements and checks every "wasted" label). If that message has not arrived, stop and report to the coordinator; an automatic reply that says to decide it yourself is not that answer.
181	
182	When it has arrived:
183	
184	- In `.dev/eval-workspaces/exp-claim-preflight/plan.md`, section 9, point 4, replace `Answer: OPEN (waits for the owner)` with an answer line that quotes the owner's words as the coordinator relayed them, with their date and the id of the coordinator's message, and names the person. If the same message overrules one of Decide's four answers, change that answer line and every rule that rests on it in the same way, and say so in the task record. Make no other change to `plan.md`.
185	- From the repository root, run `sha256sum .dev/eval-workspaces/exp-claim-preflight/plan.md` and save its one output line as `./artifacts/plan.sha256`.
186	- Failing-first check, saved in this order in `./artifacts/t8-hashcheck.log` with each command and its exit code: first, in a new temporary folder, write a copy of the plan at the same relative path `.dev/eval-workspaces/exp-claim-preflight/plan.md` with exactly one character changed, and run `sha256sum -c` on `plan.sha256` from that folder; it must report FAILED and exit with a non-zero code. Then run `sha256sum -c` on `plan.sha256` from the repository root; it must report OK and exit with 0.
187	- After this task `plan.md` is not edited again in this package. Any later change follows the "Plan changes" rule of section 5 of `plan.md`.
188	
189	Acceptance criteria:
190	- Section 9, point 4 of `plan.md` names the person, with the owner's words quoted, their date and the coordinator's message id; the file has no line containing `OPEN (waits for the owner)`.
191	- `./artifacts/plan.sha256` holds exactly one line in `sha256sum` format whose path is `.dev/eval-workspaces/exp-claim-preflight/plan.md` and whose hash equals the hash of that file as it is on disk.
192	- `./artifacts/t8-hashcheck.log` shows the check failing on the copy with one character changed (FAILED, non-zero exit code) before it shows the check passing on the plan (OK, exit code 0).
193	- No file under `.dev/eval-workspaces/exp-claim-preflight/` other than `plan.md` exists, and no GitHub read was made by any task of this plan.
````

### .dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/source.md:1-1

````text
1	Sub-issue 1855 (part 1 of 8 of issue 1673, the claim pre-check experiment): write the analysis plan .dev/eval-workspaces/exp-claim-preflight/plan.md exactly as @.dev/issues/1673/sub-issues/01-analysis-plan.md asks, from the rules in @.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md and the layouts in @.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md. Why: the rules of the experiment must be on record before any past claim is looked at. Scope: only plan.md in the new experiment folder plus the task package; no program code, no collection, nothing under src/ or .claude/. Record the answers to open points 1, 2, 3 and 6 as 'Decide's answer, not an owner decision; the owner may overrule before the first hash' and point 5 as the coordinator's answer (the coordinator session runs the two collections). Point 4 (the named person who settles reader disagreements) is not answered yet: leave it as the one open field. Hard limit: the last step, writing the plan's sha256 hash into progress.md (the first fingerprint), must be its own final task that is NOT run until the coordinator sends the owner's answer to point 4; every task before it must be completable without it. Include the failing-first check of the sub-issue (the hash check fails on a copy with one character changed).
````

### .dev/issues/1673/sub-issues/01-analysis-plan.md:1-48

````text
1	# Claim pre-check experiment, part 1 of 8: the analysis plan and its first fingerprint
2	
3	Parent: issue 1673 (experiment: a read-only script that says, before an issue is claimed, whether it is worth starting; replayed on about 60 past claims).
4	
5	## In plain words
6	
7	Background: Before any past claim is looked at, the rules of the experiment are written into one file and its fingerprint (a sha256 hash) is recorded. That way nobody can later bend the rules toward cases they have already seen. This part writes that file. It contains no program code.
8	
9	What each answer does: No answer needed in this part itself. It can only start after the owner has answered the six open decisions listed in section 9 of the requirements file named below.
10	
11	Risks: If a rule is missing from the plan, it could be changed after the data is seen without anyone noticing. The acceptance checks below list what the plan must hold.
12	
13	## What it delivers
14	
15	- `.dev/eval-workspaces/exp-claim-preflight/plan.md`
16	- The plan's sha256 hash written into the task's `progress.md`, before any data is collected.
17	
18	## Acceptance checks
19	
20	1. The plan holds every decision of sections 1, 2, 3, 5 and 6 of the requirements, the case rules of section 4 (one case per issue at its first claim, claims under 7 days old left out, history from 2026-11-04) and the early stop rule.
21	2. The owner's six answers (requirements section 9) are recorded in it, each quoted with its date.
22	3. It names the random seed, the collection date, the two reader models by exact name, and the person who settles reader disagreements.
23	4. It fixes the layouts of the saved records and of the reader case file, and the input and answer format of the decision function (design sections 4 and 5.2).
24	5. It holds 6 made-up claim histories, one per label question, each with the right label.
25	6. For each of the five pass lines it holds one made-up set of cases that passes the line and one that fails it.
26	7. The pass numbers are stated once: at least 6 wasted starts; catches at least half (rounded up) and at least 3; at most 1 refused good start; under 60 seconds and no model call; holds on at most one quarter (rounded down) of good starts.
27	
28	## Failing-first test
29	
30	The plan hash check: `sha256sum -c` on the plan's line in `progress.md` is first run against a copy of the plan with one character changed and seen to fail, then run against the plan and seen to pass.
31	
32	## Needs first
33	
34	The owner's answers to the six open decisions. Nothing else.
35	
36	## May run in parallel with
37	
38	Nothing. Every other part needs this one.
39	
40	## Size
41	
42	About 3 hours.
43	
44	## Where the full rules are
45	
46	- Requirements: `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md` (deliverable D1 in section 7)
47	- Design: `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`
````

### .dev/issues/1673/part1-report.md:67-83

````text
67	## After the question was sent (2026-12-25)
68	
69	The question went out as message msg_19db4f518a99. The reply msg_bf3b75e2e248 was automatic: the coordinator had stopped without answering, and the worker was told to decide for itself. What the worker decided: the cut into eight sub-issues stands as written. What the worker cannot decide: filing the sub-issues (only the coordinator may create or change an issue) and the six points that need the owner's own words. So part 2 has not started, and the worker waits for the sub-issue numbers and the six answers.
70	
71	The coordinator's own answer then arrived as message msg_b39098671485 (written by the coordinator session, 2026-12-25): "File all eight. I file them now as sub-issues of issue 1673 and send you the numbers." On point 5 it wrote: "the coordinator session runs the two collections against GitHub (read-only calls) when sub-issues 3 and 7 reach them." On the rest: "Points 1, 2, 3, 4 and 6 are not yours to decide" and "Do not start sub-issue 1 before those answers. Until then stay idle". The worker acknowledged it and is idle.
72	
73	Message msg_34325b8a1599 (coordinator, 2026-12-25) gave the numbers of the filed sub-issues: 01 = issue 1855, 02 = 1856, 03 = 1857, 04 = 1858, 05 = 1859, 06 = 1860, 07 = 1861, 08 = 1862. It says points 1, 2, 3 and 6 go to Decide (the pipeline that answers worker questions) and point 4 to the owner, and: "PART 2 has NOT started: do not begin sub-issue 1855 until I send the answers and the word to start."
74	
75	Message msg_838b539a20ab (coordinator, 2026-12-25) carried the answers of Decide to four points. The coordinator calls them "Decide's answers (recommendations, not owner decisions)"; its run folder is `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/decide/20261225T145054Z-issue-1673-experiment-rules`.
76	
77	- Point 1: "one quarter, pass line 5 stands as written. Confidence moderate."
78	- Point 2: "narrowed to work that existed at the claim moment; a start lost to later work is \"neither: lost later\" and not scored. Confidence high."
79	- Point 3: "\"not measured: stopped early\" is accepted; the result must name the departure from the literal wording of REQ-1673004. Confidence high."
80	- Point 6: "a skip on it counts as a refused good start and is also listed as its own kind. Confidence moderate."
81	- Point 5: answered by the coordinator (it runs the two collections). Point 4 (who checks the labels): "is with the owner and is NOT answered."
82	
83	The plan must record the four as "Decide's answer, not an owner decision; the owner may overrule before the first hash". Part 2 may start with sub-issue 1855, with one limit in the coordinator's words: "do NOT write the first fingerprint (hash) of the rules file until I send the owner's answer to point 4. If you reach that step first, stop and report."
````

### .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md:1-33

````text
1	# Spec: claim pre-check experiment (issue 1673)
2	
3	## In plain words
4	<!-- Source: new section asked for by the merge brief; facts from base V2 section 0 and the plan's list of open decisions -->
5	
6	Background: Workers are sometimes started on issues that are already fixed or already covered by an open pull request. This spec describes an experiment. A small read-only script is replayed on 60 past claims, with no model call, to see whether it would have stopped those wasted starts without refusing good ones. Nothing live changes, and a PASS adopts nothing. Six points need the owner's answer before the plan is fixed (section 9).
7	
8	What each answer does:
9	- Approve all six as recommended: the plan is written with a hold limit of one quarter, with "stopped by other work" narrowed to work that existed at the claim, with an early stop that ends in FAIL and marks the unrun lines "not measured", with the owner as the person who checks labels, with the coordinator session running the two collections, and with a claim that finished an already open pull request counted as a refused good start. Work then starts with deliverable D1.
10	- Change one: name the point and the answer you want. Section 9 says in one line what each other answer would do. Only that point changes in the plan. Nothing is collected until all six are settled.
11	
12	Risks: The experiment may stop early with FAIL if fewer than 6 wasted starts are found. Today's checks let every past claim through, so a PASS shows less than it seems to. The work is estimated at 32 hours, plus the owner's time to check each "wasted" label.
13	
14	## 0. What this is, and the one thing to know first
15	<!-- Source: base V2 section 0; R10 (the set may hold fewer than 60 cases) -->
16	
17	A read-only script answers, for an issue about to be claimed: claim, skip, close as fixed, needs a look, or unknown. It is replayed on 60 past claims (fewer if fewer can be labelled) with no model call and compared with today's claim checks. A PASS adopts nothing.
18	
19	The one thing to know: every case is a claim that did happen, so today's checks let it through at the time (apart from the blocker check, which is newer than the oldest claims). Today's checks will therefore catch almost nothing, and the experiment really asks whether the script beats doing nothing without refusing good issues. The result file must say this. The limit on refused good starts is the bar that matters.
20	
21	## 1. Words used
22	<!-- Source: base V2 section 1; R1 from V1 section 2.5 (claim moment); "stop" and "hold" from the plan's Metadata and V1 section 1 -->
23	
24	- Claim moment (T): the claimer's last assignment event (GitHub's dated record that the issue was assigned to the claimer) in the two hours before the first claim comment on the issue was created. The claim comment is the comment marked `<!-- sc:issue:claim -->`. If there is no such event, T is that comment's creation time. A later claim edits the comment, so only its creation time is trusted. A fact dated exactly at T counts as known at T.
25	- Replay: answering with only what was true at or before T.
26	- Side A: today's checks (the baseline). Side B: the new script.
27	- Stop: the answer "skip" or "close as fixed". Hold: the answer "needs a look". Only "claim" is permission to start.
28	- Collector: the program that reads GitHub and saves the data.
29	- Hash: a sha256 fingerprint of a file. Freeze: saving those fingerprints before the scored run.
30	- Timeline: GitHub's dated list of events on an issue. Cross-reference: a timeline event saying another item mentioned this issue.
31	- Closing word: close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved, written directly before `#<N>`.
32	- Wasted start and good start: the two labels a past claim can get (section 3). Catch and refused good start: the two counts the pass rule uses (section 6).
33	
````

### .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md:114-135

````text
114	### 2.6 Readers and labels
115	<!-- Source: base V2 section 2.6; R18 (named person is not a reader, reader swap); R10 from V1 section 2.6 and V3 (the draw); point-tally C-008 (30-claim filter check) -->
116	
117	Two small models from different families read each case: Claude Haiku and GPT 6 Luna. They have no tools. Each is shown one fixed case file per claim, built by the collector in round 1: the issue title and body, its timeline with comments, every related pull request with its text, times, state and branch, the branches that carry `issue-<N>`, and the commits on `integration` whose message carries `#<N>` (read from the local repository, read-only). Each reader returns one label and the dated evidence for it, and for a "good" label under question 1 the number of the delivering pull request, which is saved in `labels.jsonl` so that the scorer can tell when that pull request was open at T. A person named in the plan (open decision 4 in section 9) settles every disagreement and checks every "wasted" label. That person is not one of the readers. A case the person cannot settle is labelled "neither: undecided". No third reader votes.
118	
119	- Smallest paid test first: 5 cases, also labelled by the person. If a reader differs from the person on 2 or more, that reader is swapped for another small model of a different family, so that the two readers still come from different families, and the trial is repeated (the threshold is an assumption). A reader that labels any of the 6 made-up histories wrongly is swapped under the same rule. Allowed readers: Claude Haiku, GPT 6 Luna, Muse Ember, a small Flash model. If no allowed pair passes, the experiment ends in FAIL, "not measurable": the reading step is skipped, the plan, the claim list and any trial labels are hashed, every pass line is marked "not measured", and all later deliverables are closed.
120	- Reader tokens are recorded from the session files and reported apart from the two sides, which use zero.
121	- Rejected: letting the person take over a failed reader's seat (the person would then check their own labels); two people (much more human time); two large models (forbidden); one reader (the issue asks for two); any GLM 5.4 seat (forbidden).
122	
123	To save labelling, a claim is "presumed good" when a pull request from its own `issue-<N>` branch, created after T, merged. Only the rest go to the readers at first. This filter looks at what happened to the claim's own work, not at what side B could see at T, so it does not steer the result toward B. It is checked by reading 30 randomly chosen presumed-good claims. If even one is labelled wasted, the filter is dropped and every claim is read.
124	
125	The draw of the scored set happens at the end of the labelling deliverable (D4), not at collection time:
126	
127	- Candidates are sorted by T and then by issue number. The saved seed sets the random order.
128	- At most 30 wasted cases are drawn, so that good starts remain in the set. With 30 or fewer wasted cases, all are taken.
129	- Good starts are drawn from all claims, presumed good or not, until the set holds 60. Both readers read every drawn case that has not been read yet.
130	- If a drawn presumed-good claim is labelled wasted, the filter is dropped, every claim is read, and the draw starts again from the same seed.
131	- Any other drawn claim whose final label is not "good" (a "neither", or a wasted start outside the 30) is skipped, does not count toward the 60, and the next claim in the seeded order is taken.
132	- With fewer than 60 labelled cases, all are scored and the shortfall is reported. With fewer than 6 wasted cases in the scored set, the verdict is FAIL.
133	- The wasted count is reported as a confirmed minimum unless every claim was read.
134	- Rejected: drawing good starts only from presumed-good claims (it would hide the good starts side B is most likely to refuse); drawing at collection time (the labels the draw depends on do not exist yet).
135	
````

### .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md:156-175

````text
156	## 3. Wasted start and good start
157	<!-- Source: base V2 section 3; R5 from V1 section 3 with V2's unscored labels; R18 ("neither: undecided"); R21 (finishing an already open pull request) -->
158	
159	Readers judge from the history up to the collection date and apply the questions in order. The first "yes" sets the label. "Delivered" means that a merged pull request from the claim did at least part of what the issue asks.
160	
161	1. Did this claim's own work deliver? This includes finishing a pull request that was already open at T. Label: good.
162	2. Was the change the issue asks for already on `integration` (the development branch) at T? Label: wasted (already fixed).
163	3. Did another pull request, open at T, deliver that change? Label: wasted (covered).
164	4. Did the claim's work stop or get redone because of other work that was already open at T, with a written record saying so (a comment, a close reason or pull request text)? Label: wasted (stopped by other work).
165	5. Is the claim's own work still in progress, with a sign of work? Label: good.
166	6. Otherwise: neither, with one line saying why. Not scored.
167	
168	- A sign of work is a branch, a commit, a pull request or a progress comment. A claim comment proves a claim, not that a worker ran. A claim with no sign of work is labelled "neither: no worker start seen", but only after questions 2 to 4 were answered no.
169	- "Lost later" (the work was lost for a cause that arose only after T, which no pre-check could see) and "cannot tell" stay as reasons under "neither". So does "undecided" (2.6).
170	- Every "wasted" label must quote one piece of evidence showing the cause existed at or before T, with its date. A small overlap that needed only an ordinary merge conflict fix is not waste.
171	- Reason for question 1 coming first: a claim that delivered something was worth starting, even if part of the work existed already. This makes the test harder for side B.
172	- Rejected: asking about waste before delivery (it would count useful partial work as wasted and flatter side B).
173	
174	Question 4 narrows the issue's words "stopped by other work" to work that existed at T. This is a proposed change that the owner must agree to before the first hash (open decision 2 in section 9).
175	
````

### .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md:196-257

````text
196	## 5. Freeze
197	<!-- Source: base V2 section 5; R16 (plan changes, manifest content, collector hash); R17 (no side runs on a real case before the full freeze); R9 (hashes on the early-stop path) -->
198	
199	- First mark: when `plan.md` is finished, before any data is collected, its hash is written into the task's `progress.md`. The rules are thereby on record before anyone sees the cases.
200	- Plan changes: a change to the plan before the first scored run is a new commit with a dated reason and a new plan hash in `progress.md`. The result lists every such change.
201	- Collector: at each collection round the collector's hash is written into `raw.sha256`. It must equal the collector's hash in the manifest, so a collector that changes after round 1 means round 1 is run again. A rerun keeps the original collection date and claim list, keeps the labels of claims whose collected history is unchanged, has the others read again, and redoes the draw from the same seed.
202	- Full freeze: after all tests pass and before either side first runs on a real case, `score.py freeze` writes `manifest.sha256` with the hashes of `plan.md`, `collect.py`, `preflight.py`, `score.py`, every test file, every made-up example kept in a file of its own, `cases.jsonl`, `prs.jsonl`, `labels.jsonl` and `raw.sha256`. The manifest uses the standard `sha256sum` format. The manifest and its own hash are committed before the scored run, so the order shows in history.
203	- No early run: neither side A nor side B runs on a real case before the full freeze. Runs on made-up examples are allowed at any time.
204	- Check: `score.py run` verifies the manifest before reading cases and again after writing results, records both outcomes in `result.json`, and refuses to score on any mismatch. A reviewer can repeat it with `sha256sum -c manifest.sha256`.
205	- Changes after a scored run: only a fault that makes the code disagree with `plan.md` may be fixed. That needs a new manifest and a full rerun, with the old result kept. A changed rule is a new experiment. Nothing is ever rescored.
206	- Early stop: when D4 stops the experiment, the plan, the labels and the claim list are hashed with the standard `sha256sum` tool into `manifest.sha256`, and no side is ever run (D4).
207	
208	The existing freeze modules under `src/superclaude/cli/review/` are not imported. The standard library's hashing is enough.
209	
210	- Rejected: a separate settings file for the pass numbers (they live in `plan.md` and as constants in `score.py`, both frozen).
211	
212	## 6. Pass rule
213	<!-- Source: base V2 section 6; R3 (refusals on a branch name alone); R6 from V1 section 5 line 4 (hold line); R7 from V1 section 5 and V3 (time); R9 (early stop); R11 from V3 (one run per case); R19; R20; R21; merge brief rule 4 (final numbering) -->
214	
215	Definitions, used the same way everywhere in this spec:
216	
217	- A "catch" is side B answering "skip" or "close as fixed" on a wasted start that side A let through. Only stops are catches, and no matching of reasons is required.
218	- A "refused good start" is side B answering "skip", "close as fixed" or "unknown" on a good start that side A let through.
219	- A "hold" is side B answering "needs a look". It is neither a catch nor a refusal. Holds on good starts are limited by line 5.
220	- Good starts that side A itself stops are reported and are not blamed on side B.
221	
222	PASS needs all of these:
223	
224	1. At least 6 scoreable wasted starts, meaning wasted starts in the scored set. With fewer the verdict is FAIL, and the result says whether waste was too rare or not measurable (D4).
225	2. Catches are at least half of the wasted starts side A let through (rounded up) and at least 3. If side A let through no wasted start, this line cannot be met.
226	3. At most 1 refused good start among the good starts side A let through.
227	4. Every check takes under 60 seconds, measured on the slowest case, and no model is called.
228	5. Of the good starts side A let through, side B holds at most one quarter, rounded down.
229	
230	Rules for line 5:
231	
232	- A hold is exempt only when the answer would be "claim" without the lost fact, where the lost fact is a pull request file list with no commit dated at or before T remaining (2.5). A hold with any other cause counts.
233	- Exempt holds are counted and shown beside the verdict. If they exceed one quarter of those good starts, the line is "not met".
234	- Reason: "needs a look" is never permission to claim. Without a limit, a script that held almost every good issue could still pass. Exempt holds exist because a live check reads today's state and does not lose it.
235	- One quarter is a judgement, not a measured value. The owner must approve it before the first hash (open decision 1 in section 9).
236	- Rejected: counting every "needs a look" on a good start as a refusal (busy shared files are not left out of the file check, so two such good issues would be enough to fail).
237	
238	The issue's numbers in lines 1 to 4 are unchanged. Clarifications:
239	
240	- "Unknown" counts against B on a good start and earns nothing on a wasted one. So B cannot gain by being unsure.
241	- "Needs a look" earns no catch, so B cannot gain by flagging everything.
242	- A good start whose claim finished a pull request already open at T is usually answered "skip" by the branch rule. Whether a good start is refused is decided only by side B's answer. "Finished an already open pull request" is a mark on the case (its delivering pull request was open at T); it never turns "claim" or "needs a look" into a refusal. A refusal of such a case counts as a refused good start and is also listed as its own kind. Whether it should count is open decision 6 in section 9.
243	- Time per case is the sum of the recorded times of the GitHub reads a live check would make, plus the decision: the issue, its timeline, its blockers, one read for each pull request the timeline cross-references (its text, state and last edit time), one read of the list of open pull requests, and one file list read for each pull request that was open at T. The replay's own evidence reads (one per commit) are not what a live check does, so the collector times the two live calls separately, without using their content: the open pull request list once per round, and the current file list of each pull request open at T of a drawn case in round 2. The reads are added one after another, so the result calls this a high estimate. The offline replay time is reported separately. Rejected: timing the replay on saved data alone (it is close to zero and proves nothing).
244	- Each case is scored once. The decision has no randomness, and tests show that the order of the input changes no answer (D5, D6).
245	
246	The result reports:
247	
248	- every line of the rule with its numbers, met or not met, and each case's answer on both sides;
249	- catches and misses per kind of wasted start. Side B has no stop for "stopped by other work" (a shared file only holds), so the result marks that kind "not testable by a stop" and gives its count;
250	- the refused good starts, with those refused on a branch name alone and those that finished an already open pull request each listed as their own kind;
251	- the holds on wasted and on good starts, the exempt holds, and how many of each the file check caused;
252	- "files not compared" with its reason, apart from "no overlap" (2.2);
253	- the lowest, middle and highest time across the cases, the offline replay time, tokens in and out (zero for both sides, readers apart), and the wall time of the whole run;
254	- every excluded case or failed read with its reason, every case labelled "neither" with its reason, and every plan change made before the first scored run;
255	- the wasted count as a confirmed minimum unless every claim was read, and any shortfall below 60 cases;
256	- the plain statements this spec asks for: that side A catches almost nothing by construction (section 0), that the script is not compared with the coordinator's manual gate (2.1), and that a commit uploaded late can only add a hold (2.5).
257	
````

### .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md:263-269

````text
263	### D1. Analysis plan and first hash (3 hours)
264	<!-- Source: base V2 D1; R12 (example sets per pass line); R18 (named person); R23 -->
265	
266	- Delivers: `plan.md` with its hash recorded in `progress.md`. Covers REQ-1673001.
267	- Accept: every decision of sections 1, 2, 3, 5 and 6, the case rules of section 4 and the early stop rule of D4 are in it; it fixes the layout of the reader case file; the owner's six answers to section 9 are recorded in it; it names the seed, the collection date, the exact reader models and the person who settles labels; it fixes the input and answer format of `preflight.py`; it holds 6 made-up histories, one per label question, each with the right label; for each of the five pass lines it holds one made-up case set that passes the line and one that fails it.
268	- Tests first: the plan hash check. `sha256sum -c` on the plan's line in `progress.md` is seen failing on a copy of the plan with one character changed, then passing on the plan.
269	- Needs: the owner's answers to section 9. Parallel: no.
````

### .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md:287-294

````text
287	### D4. Labels, draw and early stop (6 hours)
288	<!-- Source: base V2 D4; R9 from V1 section 6 (early stop); R10 (draw); R18 (reader trial); point-tally C-008 and A-003; R23 -->
289	
290	- Delivers: `labels.jsonl`, the draw marked in `cases.jsonl`, and the count of wasted starts. Covers REQ-1673001 (the cases).
291	- Accept: the 5-case trial is done first; each reader labels the made-up histories correctly; every claim read has two labels and a final one; the person has confirmed each "wasted"; the 30-claim filter check is recorded; the draw follows 2.6 and both readers have read every drawn case; the counts of wasted, good, neither and undecided are given.
292	- Early stop: with fewer than 6 wasted starts, the presumed-good filter is first dropped and every remaining claim is read, so that the count rests on all claims. If it is still under 6, the plan, the labels and the claim list are hashed (section 5). `result.json` and `result.md` give the counts, say "too rare" (the claims could be labelled and few were wasted) or "not measurable" (the history did not record clearly enough why starts were lost), state that the replay never ran, mark each unrun pass line "not measured: stopped early", and end in FAIL. All later deliverables are closed and the script is never built. REQ-1673004 says every line is "measured and reported", so the owner must accept "not measured" for this path (open decision 3 in section 9).
293	- Tests first: the label completeness check. It is run on the 5-case trial file with one label removed and seen failing; the draw does not run until it passes.
294	- Needs: D3. Parallel: no, but the two readers work at the same time.
````

### .dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md:352-381

````text
352	## 9. Open decisions for the owner
353	<!-- Source: the plan's "Open decisions for the owner"; R6 (1); base V2 section 3 (2); R9 (3); R18 (4); base V2 section 2.7 (5); R21 (6) -->
354	
355	All six must be answered before the first hash (D1). Each recommendation is the merge's reading of the debate, not an owner ruling.
356	
357	1. Is one quarter the right limit for holds on good starts (pass line 5, section 6)?
358	   - Approve one quarter: line 5 stands as written.
359	   - Another number: that number is written into the plan and into `score.py` before the first hash.
360	   - No hold limit: line 5 is removed, and a script that answers "needs a look" on nearly every good issue could still pass.
361	   - Recommendation: approve one quarter.
362	2. May "stopped by other work" be narrowed to work that already existed at T (section 3, question 4)?
363	   - Yes: a start lost to work that arose only after T is labelled "neither: lost later" and is not scored.
364	   - No: such starts count as wasted. Side B cannot see them at T, so they can only be misses and PASS gets harder for a reason no pre-check could fix.
365	   - Recommendation: yes.
366	3. Is "not measured: stopped early" acceptable for REQ-1673004 when the early stop fires (D4)?
367	   - Yes: with fewer than 6 wasted starts the experiment ends in FAIL after D4, and D5 to D8 (about 12 hours) are not done.
368	   - No: the script is built and the replay is run even then, so every line has a measured number, although line 1 already fails.
369	   - Recommendation: yes.
370	4. Who is the named person who settles reader disagreements and checks every "wasted" label (2.6)?
371	   - The owner: the owner labels the 5 trial cases, reads each split and confirms each "wasted" label.
372	   - Someone else the owner names: that person does it and must not be one of the readers.
373	   - Recommendation: the owner, which is the base's assumption.
374	5. Who runs the two collection rounds (2.7)?
375	   - The coordinator session: it runs the collector command once per round, in D3 and in D7.
376	   - The owner: the owner runs the same two commands by hand.
377	   - Recommendation: the coordinator session, with the owner as the fallback if its shell is also blocked.
378	6. Does a claim that finished a pull request already open at T count as a refused good start when side B answers "skip" (section 6)?
379	   - Yes: it spends the single allowed refusal, and it is also listed as its own kind.
380	   - No: it is only listed as its own kind, and line 3 counts the other refused good starts.
381	   - Recommendation: yes. The script would in fact have refused a start that delivered, and this is the stricter reading for side B.
````

## Coverage slice

| Row | Verbatim quote (SRC:1) | Covered by | Status |
|---|---|---|---|
| INF-001 | "write the analysis plan .dev/eval-workspaces/exp-claim-preflight/plan.md exactly as @.dev/issues/1673/sub-issues/01-analysis-plan.md asks" | Tasks 1 to 7 (PLAN:31-172) | covered |
| INF-002 | "Scope: only plan.md in the new experiment folder plus the task package; no program code, no collection, nothing under src/ or .claude/." | PLAN:19, PLAN:45, PLAN:193 | covered |
| INF-003 | "Record the answers to open points 1, 2, 3 and 6 as 'Decide's answer, not an owner decision; the owner may overrule before the first hash'" | Task 1 (PLAN:38, PLAN:44) | covered |
| INF-004 | "point 5 as the coordinator's answer (the coordinator session runs the two collections)" | Task 1 (PLAN:38), Task 2 (PLAN:58) | covered |
| INF-005 | "Point 4 (the named person who settles reader disagreements) is not answered yet: leave it as the one open field." | Task 1 (PLAN:38, PLAN:44), Task 3 (PLAN:80), Task 7 (PLAN:172) | covered |
| INF-006 | "the last step, writing the plan's sha256 hash into progress.md (the first fingerprint), must be its own final task that is NOT run until the coordinator sends the owner's answer to point 4" | Task 8 (PLAN:176-193), PLAN:24 | covered, with departure D-1 |
| INF-007 | "every task before it must be completable without it." | PLAN:24, Tasks 1 to 7 (point 4 only as a pointer, PLAN:80) | covered |
| INF-008 | "Include the failing-first check of the sub-issue (the hash check fails on a copy with one character changed)." | Task 8 (PLAN:186, PLAN:192) | covered |
