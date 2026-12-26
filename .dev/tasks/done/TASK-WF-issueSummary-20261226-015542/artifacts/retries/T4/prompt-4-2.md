abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
Review one task for spec compliance.

Task brief: Task 4 (id T4) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 96 to 108; Read them (Task 4 refers to Tasks 2 and 3 of the same plan, lines 59 to 94). The AC ids T4.AC1 to T4.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 103 to 108), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
Diff against the start snapshot: The saved output of 'git diff abaa3f3ce58fb12b41eba561c2fe1af47129e2d2 9ab4b025a7f8506c7de05a554b1400d421394e9a' (start snapshot against the tree under review) for the delivery file, the ledger, the dispositions and the claims file is /tmp/ic919/diff-T4-4b.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added 19 rows to the table of '## Coverage: skill folders', 15 rows to the table at the top of '## Asking places in skills' that says where a skill holds the stop of an earlier command entry, and the entries P-73 to P-129 at the end of the file); and in /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md (rows of the 19 folders added and given dispositions), t4-read-b01.md to t4-read-b18.md (the helpers' answers, new files, not in the diff file), t4-places.tsv, t4-dispositions.tsv, t4-dispositions-r3.tsv (the ledger changes of this attempt, new rows found by a full read of the three release skills), t4-claims.md (one row per sentence of the new entries with its source line). read-check.py and set-dispositions.py in the same folder are unchanged tools of Task 1. You may Read the current files at those paths. The 19 folders hold 213 tracked files (git ls-files). No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files). This is the third attempt: the delivery file was rebuilt from the task's start. It also changed, in the command table of '## Coverage: command files', the rows of release-prep.md and sweep.md and one sentence of that table's introduction; the 'File and step' line of the command entries P-12, P-13, P-15, P-16, P-17, P-18, P-23, P-24, P-25, P-26, P-27 and P-28; and it added one paragraph under the skill coverage table. After the third review a local repair changed the 'File and step' line of entry P-29, the 'File and step' and 'What is asked' lines of entry P-118, the pr-submit rows of both coverage tables and the last sentence of the command table's introduction, and added entry P-125 and six ledger rows (found by 'review r3-1' or 'probe-3-1'). This is the fourth attempt. It kept the text of the third attempt and then: wrote artifacts/t4-messages.tsv (one row per message on the lines cited by the entries that group several messages: its words, how many ways on it names, and whether the entry quotes it, points to it or leaves it out); changed sentences of the entries P-87, P-88, P-96, P-97, P-98, P-100, P-106, P-110, P-116, P-118 and P-119; added the entries P-126, P-127 and P-128 and their ids in three rows of the skill coverage table; and added twenty ledger rows (found by 'full read, attempt 4', listed in artifacts/t4-dispositions-r4.tsv). After the fourth review a local repair added two sentences to entry P-62 (its 'File and step' and 'What is asked' lines), added entry P-129, put P-62 and P-129 into the coverage row of the pull request skill, set the ledger rows of lines 347 and 455 of that skill's SKILL.md to P-62 and P-129, and added two ledger rows (found by 'review r4-1').
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index ceadfd168..500edffbc 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -676,8 +676,8 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 447 | full read, attempt 4 | P-119 |
 | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 348 | full read, attempt 4 | P-126 |
 | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 439 | full read, attempt 4 | P-126 |
-| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 455 | full read, attempt 4 | ruled out: the row names the status the run ends with and says that nothing is changed automatically; it puts no question and names no way on |
-| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 347 | full read, attempt 4 | ruled out: the plan check refuses and the run halts, naming each refused package and key; the line puts no question and names no way on |
+| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 455 | full read, attempt 4 | P-129 |
+| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 347 | full read, attempt 4 | P-62 |
 | src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md | 321 | full read, attempt 4 | P-118 |
 | src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md | 14 | full read, attempt 4 | P-118 |
 | src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md | 121 | full read, attempt 4 | ruled out: the halt message names one way to run without the guard and prints one command; it puts no question and names no second way on |
@@ -688,3 +688,5 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md | 104 | full read, attempt 4 | P-106 |
 | src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md | 35 | full read, attempt 4 | P-128 |
 | src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md | 219 | full read, attempt 4 | P-110 |
+| src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md | 52 | review r4-1 | P-129 |
+| src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md | 83 | review r4-1 | P-129 |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
index 78a5424e3..a066f5e58 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-claims.md
@@ -1,4 +1,4 @@
-# Task 4: one row per sentence of entries P-73 to P-128
+# Task 4: one row per sentence of entries P-73 to P-129 (and the two sentences added to entry P-62)
 
 Kinds: a = the question or options, quoted or closely worded from the cited line; b = the trigger of the question, in the source's terms; c = a pointer to source lines; d = this list's own judgement (no new fact about the source unless a line is cited).
 
@@ -486,3 +486,15 @@ Kinds: a = the question or options, quoted or closely worded from the cited line
 | P-128 | Gain | this is a set of open decisions with a stated effect per answer, a form Decide can read (as in entry P-88). | d |  |
 | P-128 | Cost | one model run per report. | d |  |
 | P-128 | Decide setting | the basic setting. | d |  |
+| P-62 | File and step | The pull request skill runs the same check at `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, the bullet "Wave 0 plan gate", line 347. | c | SKILL.md:347 |
+| P-62 | What is asked | In a pull request run a refusal of the same check halts the run before anything is created (line 347 of that file); line 353 says that such a refusal "would stop the run with `plan_gate_refused` for a person to decide". | a | SKILL.md:347,353 |
+| P-129 | Command | `/sc:pr-submit` (see entry P-33). | c | entry P-33 |
+| P-129 | File and step | `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`, "5.1 States and terminals", line 52, and "5.2 The ordinal as a capability ceiling (transition table, NOT nested ifs)", line 83. The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has the halt in line 455. | c | the lines it names |
+| P-129 | What is asked | the run ends in the state `HALT_HUMAN` when "a `needs_human_decision` finding short-circuited" (line 52). | a | state-machine.md:52 |
+| P-129 | What is asked | The rule holds "even at L3 (FR-4.4)" (line 83). | a | state-machine.md:83 |
+| P-129 | What is asked | The error table says of it: "`terminal_halted`; no auto-mutation (override, FR-4.4)" (`SKILL.md`, line 455). | a | SKILL.md:455 |
+| P-129 | What is asked | The text puts no question and names no ways on; it leaves the finding to a person. | d |  |
+| P-129 | Kind of answer | something only the owner may settle. | d |  |
+| P-129 | Gain | Decide could read the finding and say what speaks for each answer. | d |  |
+| P-129 | Cost | the skill lets no level of the run pass this halt, so a Decide answer can only be advice. | d |  |
+| P-129 | Decide setting | the basic setting, as advice only. | d |  |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r4.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r4.tsv
index 35dfa2013..8f50a3b5e 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r4.tsv
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-dispositions-r4.tsv
@@ -6,8 +6,6 @@ src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	446	P-119	full read, attem
 src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	447	P-119	full read, attempt 4
 src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	348	P-126	full read, attempt 4
 src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	439	P-126	full read, attempt 4
-src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	455	ruled out: the row names the status the run ends with and says that nothing is changed automatically; it puts no question and names no way on	full read, attempt 4
-src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	347	ruled out: the plan check refuses and the run halts, naming each refused package and key; the line puts no question and names no way on	full read, attempt 4
 src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md	321	P-118	full read, attempt 4
 src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md	14	P-118	full read, attempt 4
 src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md	121	ruled out: the halt message names one way to run without the guard and prints one command; it puts no question and names no second way on	full read, attempt 4
@@ -18,3 +16,7 @@ src/superclaude/skills/sc-release-testing-protocol/SKILL.md	157	P-100	full read,
 src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md	104	P-106	full read, attempt 4
 src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md	35	P-128	full read, attempt 4
 src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md	219	P-110	full read, attempt 4
+src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	455	P-129	full read, attempt 4
+src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	347	P-62	full read, attempt 4
+src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md	52	P-129	review r4-1
+src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md	83	P-129	review r4-1
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-messages.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-messages.tsv
index e1402ee9b..53b54b5d3 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-messages.tsv
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t4-messages.tsv
@@ -77,3 +77,7 @@ P-126	src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	439	1	a refusal from
 P-127	src/superclaude/skills/sc-release-testing-protocol/SKILL.md	80	1	the owner merges the prep pull request, or fixes the leg its line names in a fix pull request into the development branch	2 or more	quoted
 P-127	src/superclaude/skills/sc-release-testing-protocol/SKILL.md	128	1	Show the line and its `next:` text in plain words; nothing is promoted	0	pointed to
 P-128	src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md	35	1	one line per decision the report leaves to a person, saying what each answer would do	2 or more	quoted
+P-62	src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	353	1	a refusal would stop the run with `plan_gate_refused` for a person to decide	0	quoted
+P-129	src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md	52	1	a `needs_human_decision` finding short-circuited	0	quoted
+P-129	src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md	83	1	`needs_human_decision` => `HALT_HUMAN`, even at L3 (FR-4.4)	0	quoted
+P-129	src/superclaude/skills/sc-pr-submit-protocol/SKILL.md	455	1	`terminal_halted`; no auto-mutation (override, FR-4.4)	0	quoted
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 5db85af89..d34b07217 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -481,7 +481,7 @@ One row per skill folder. The second column lists every entry with a stop writte
 | `src/superclaude/skills/sc-iteration-plan-protocol` | P-13, P-14 |
 | `src/superclaude/skills/sc-pm-protocol` | P-75 |
 | `src/superclaude/skills/sc-post-release-protocol` | P-76, P-77, P-78, P-79 |
-| `src/superclaude/skills/sc-pr-submit-protocol` | P-33, P-80, P-118, P-119, P-122, P-125, P-126 |
+| `src/superclaude/skills/sc-pr-submit-protocol` | P-33, P-62, P-80, P-118, P-119, P-122, P-125, P-126, P-129 |
 | `src/superclaude/skills/sc-recommend` | P-15, P-81, P-82, P-83, P-84, P-85, P-86 |
 | `src/superclaude/skills/sc-reflect-protocol` | P-16, P-87, P-88, P-89, P-90, P-91 |
 | `src/superclaude/skills/sc-release-pipeline-protocol` | P-18 |
@@ -803,8 +803,8 @@ Each entry is one stop and has the same fields as the entries of the command sec
 ### P-62: the open blockers when the plan check refuses a push
 
 - Command: `/sc:issue` (the prompt it writes for a worker).
-- File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, step 5 of the block for `--submit`, line 54.
-- What is asked: in the block for a claim made with `--submit` (line 48), step 5 runs a check of "the plan packages this branch touches"; "If it exits 1, do not push", and the worker is to end its final message "with a `DECISION NEEDED:` line that names the open blocker ids" (line 54).
+- File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, step 5 of the block for `--submit`, line 54. The pull request skill runs the same check at `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, the bullet "Wave 0 plan gate", line 347.
+- What is asked: in the block for a claim made with `--submit` (line 48), step 5 runs a check of "the plan packages this branch touches"; "If it exits 1, do not push", and the worker is to end its final message "with a `DECISION NEEDED:` line that names the open blocker ids" (line 54). In a pull request run a refusal of the same check halts the run before anything is created (line 347 of that file); line 353 says that such a refusal "would stop the run with `plan_gate_refused` for a person to decide".
 - Kind of answer: something only the owner may settle (what to do about the open blockers).
 - Gain: Decide could read the open findings and say whether each still holds.
 - Cost: a Decide answer must not open a push that the check refused.
@@ -1469,3 +1469,13 @@ Each entry is one stop and has the same fields as the entries of the command sec
 - Gain: this is a set of open decisions with a stated effect per answer, a form Decide can read (as in entry P-88).
 - Cost: one model run per report.
 - Decide setting: the basic setting.
+
+### P-129: a review finding that needs a person's decision in a pull request run
+
+- Command: `/sc:pr-submit` (see entry P-33).
+- File and step: `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`, "5.1 States and terminals", line 52, and "5.2 The ordinal as a capability ceiling (transition table, NOT nested ifs)", line 83. The error table of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` has the halt in line 455.
+- What is asked: the run ends in the state `HALT_HUMAN` when "a `needs_human_decision` finding short-circuited" (line 52). The rule holds "even at L3 (FR-4.4)" (line 83). The error table says of it: "`terminal_halted`; no auto-mutation (override, FR-4.4)" (`SKILL.md`, line 455). The text puts no question and names no ways on; it leaves the finding to a person.
+- Kind of answer: something only the owner may settle.
+- Gain: Decide could read the finding and say what speaks for each answer.
+- Cost: the skill lets no level of the run pass this halt, so a Decide answer can only be advice.
+- Decide setting: the basic setting, as advice only.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:502 anchor=docs/designs/decide-call-sites.md:228 anchor="one entry naming both files where a place is the same stop as an earlier entry" chk=n,y,n,y family=same-stop-both-files fix=add the skill file to the "File and step" line of P-12, P-15, P-16, P-17, P-18, P-23, P-24, P-25, P-26, P-27 and P-28, as P-1 to P-11 already do first=A1 origin=new: the section says of an already entered stop that "its command entry names the skill's file as well". For these 11 entries, whose table rows Task 4 added under that sentence, the command entry names no skill file (line 228, for P-12, names only `commands/iteration-clickup.md`).
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:487 anchor=src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:79 chk=n,y,n,n family=coverage-never-asks fix=give the `sc-release-pipeline-protocol` row the id P-18 (the same stop, shown again by the pipeline), add its file to that entry and add a ledger row first=A1 origin=new: the row says "never asks the user anything", but the skill runs release testing in the same session and its result step says "Keep testing's decision question last on escalation" (line 62 also says "Preserve its escalation for the person"). So the pipeline does put that question to the person. The helper answered "none" for the file (`artifacts/t4-read-b12.md`), so there is no ledger row and the wording of T4.AC3 is still met.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:1054 anchor=src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md:69 chk=n,y,n,n family=citation-same-sentence fix=say that lines 69 and 177 state the same choice in other words first=A1 origin=new: P-87 says the same sentence is in `deviation-taxonomy.md` line 70, and that `remediation-handoff.md` "holds it in lines 69 and 177". Line 70 does hold it. Line 69 reads "Drift items need a per-item backfill-or-revert decision" and line 177 is a table row, so neither holds that sentence.
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:626 anchor=src/superclaude/skills/sc-release-protocol/SKILL.md:91 chk=n,y,n,n family=disposition-reason fix=give line 91 an entry (or a true reason for ruling it out), and add a row for line 93, which is the real wait for a hand merge first=A2 origin=fix-induced: The row for line 91 says it is a wait for a person to merge or approve a pull request, with "no options are shown". Both are false. Line 91 is about a temporary checkout that failed, and it shows the owner two ways on ("switch the project folder to another branch, or remove a checkout someone else made"). That is the same form as the stops entered as P-98 and P-112.
F2.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:500 anchor=src/superclaude/skills/sc-release-protocol/SKILL.md:32 chk=n,y,n,n family=ledger-completeness-claim fix=add the missing rows, or delete the sentence "The places ledger rules out each such line with its reason." first=A2 origin=fix-induced: The sentence is false. These waits for a merge have no ledger row: `sc-release-protocol/SKILL.md` lines 32 and 93, `sc-release-prep-protocol/SKILL.md` line 67, and `sc-release-pipeline-protocol/SKILL.md` line 52.
F2.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:488 anchor=src/superclaude/skills/sc-release-prep-protocol/SKILL.md:94 chk=n,y,n,n family=coverage-never-asks fix=give the stop `E-DOCS-COMMIT` (the documentation commit failed) an entry and a ledger row, or rule it out with a reason that also fits P-74, P-98 and P-112 first=A2 origin=late: The coverage row says the release-prep skill "never asks the user anything". This stop's printed next step shows the person two ways on ("fix what the hook names and commit them ..., or run `/sc:release-prep X.Y.Z` again"). The list counts such two-way stop messages as asking places elsewhere; applying that rule here is my reading.
F3.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:398 anchor=docs/designs/decide-call-sites.md:398 anchor="one entry naming both files where a place is the same stop as an earlier entry" chk=n,y,n,y family=same-stop-both-files fix=add `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 588, to the "File and step" line of P-29 first=A3 origin=late: line 504 says of an already entered stop that "its command entry names the skill's file as well" and line 530 says the troubleshoot skill holds P-29, but the P-29 entry (lines 395 to 403) names only `commands/troubleshoot.md` and the issue skill's `chains.md`, never a file of the troubleshoot skill. P-29 was not among the entries F1.1 listed; those are all fixed.
F3.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:109 anchor="one entry per stop not ruled out" chk=n,n,n,y family=missed-stop fix=add ledger rows for lines 109 and 53 and give each an entry id (P-118 or a new entry) or a true reason for ruling it out first=A3 origin=late: line 109 stops a level 2 run and prints "Review it, then run `git commit` yourself and push; or `git merge --abort`", two ways on shown to a person, the same form the file enters as P-118 and P-119; line 53 is the message for a conflict that halts the run, which says the merge "needs a human decision" and shows both sides per file (the table row at line 306 only points to it). Neither line has a ledger row or is named by any entry; P-118 cites only line 194 and lines 299 to 326. The helper answer (`artifacts/t4-read-b08.md`, lines 49 to 53) listed only line 45.
F4.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:1377 anchor=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:361 chk=n,y,n,n family=entry-count-omits-message fix=change "three messages" to four, add the quote "Publish those commits yourself if you want them on the PR, otherwise drop them" (line 361), and add its row to t4-claims.md first=A3 origin=late: entry P-119 (what to do with a fix that was not pushed) says "three messages to the operator name two ways on", but lines 361 and 362 hold four. The missing one is the stop where the fix commit sits on top of other local commits that are not on the pull request. The latest repair did not introduce this.
F5.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:679 anchor="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" chk=n,n,n,y family=missed-stop fix=give the pull request tool's halt on a finding that needs a human decision an entry, add its id to the sc-pr-submit-protocol coverage row, set ledger line 679 to that id, and add ledger rows for lines 52 and 83 of refs/state-machine.md first=A4 origin=new: The list has no entry for the stop where the pull request tool halts because a review finding needs a person's decision, even at its highest autonomy level (src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md:52 and :83; src/superclaude/pr_submit/fsm.py:1338-1339). Its error table row (SKILL.md:455) is ruled out as putting no question and naming no way on, which the definition does not require, and the two state-machine lines have no ledger row. The list does enter a stop with no question and no way on (entry P-126, a commit the evidence check refuses).
F5.2 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:680 anchor="one entry naming both files where a place is the same stop as an earlier entry" chk=n,n,n,y family=same-stop-both-files fix=give ledger line 680 the id P-62, name line 347 of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md in that entry or in the table of where skills hold earlier stops, and add P-62 to the sc-pr-submit-protocol coverage row first=A4 origin=new: The pull request tool's plan check (SKILL.md:347) runs the same gate command as the stop already entered as P-62 (the open blockers when the plan check refuses a push; src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:54). Its ledger row rules it out as putting no question and naming no way on, but SKILL.md:353 says the refusal stops the run "for a person to decide", and line 347 names the owner's publish-ok record as what can lift it.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:484, docs/designs/decide-call-sites.md:803, docs/designs/decide-call-sites.md:1473, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:679, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:680, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:691, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:692

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
