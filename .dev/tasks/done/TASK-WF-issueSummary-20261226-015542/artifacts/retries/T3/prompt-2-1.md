9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
Review one task for spec compliance.

Task brief: Task 3 (id T3) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 76 to 94; Read them. The AC ids T3.AC1 to T3.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 89 to 94), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
Diff against the start snapshot: The saved output of 'git diff 9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77 a3de4feb7c9eee8ba5e2ab538127d177b07839e3' (start snapshot against the tree under review) for the touched files is the file /tmp/ic919/diff-T3-2.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added the sections '## Coverage: skill folders' and '## Asking places in skills', and one sentence naming the skill file in the File and step field of the command entries P-1, P-4, P-5, P-6, P-8, P-9, P-10, P-11 and P-29); and in .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md, t3-read-b01.md to t3-read-b21.md, t3-places.tsv, t3-dispositions.tsv, t3-dispositions-r1.tsv (read-check.py and set-dispositions.py in the same folder are unchanged tools of Task 1). You may Read the current files at those paths. No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index 1f17b48ea..719a906da 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -140,12 +140,12 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 135 | DECISION NEEDED; --interactive; helper | P-5 |
 | src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 279 | --interactive | ruled out: passes the flag on to the debate skill; the pauses there are entry P-1 |
 | src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 284 | --interactive | ruled out: passes the flag on to the debate skill; the pauses there are entry P-1 |
-| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 329 | helper | ruled out: next steps or commands printed as a suggestion; nothing is asked and nothing waits |
-| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 402 | helper | ruled out: the refusal of a removed flag value; the run ends and the person types the command again; no answer is waited for |
+| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 329 | helper | P-66 |
+| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 402 | helper | P-67 |
 | src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 434 | helper | P-6 |
 | src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md | 99 | --interactive | ruled out: passes the flag on to the debate skill; the pauses there are entry P-1 |
 | src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md | 101 | --interactive | ruled out: passes the flag on to the debate skill; the pauses there are entry P-1 |
-| src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md | 155 | helper | ruled out: next steps or commands printed as a suggestion; nothing is asked and nothing waits |
+| src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md | 155 | helper | P-66 |
 | src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md | 42 | helper | P-5 |
 | src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md | 43 | helper | P-5 |
 | src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md | 44 | helper | P-5 |
@@ -316,23 +316,23 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-coordinator-protocol/refs/watch.md | 38 | outstanding decisions; helper | P-50 |
 | src/superclaude/skills/sc-coordinator-protocol/templates/escalation.md | 13 | helper | P-49 |
 | src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md | 17 | helper | P-48 |
-| src/superclaude/skills/sc-crash-recovery/SKILL.md | 19 | helper | ruled out: a rule that the report lists every piece of work; nothing is asked and nothing waits |
+| src/superclaude/skills/sc-crash-recovery/SKILL.md | 19 | helper | P-65 |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 35 | helper | P-51 |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 37 | helper | P-52 |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 56 | confirm before; helper | P-53 |
-| src/superclaude/skills/sc-crash-recovery/SKILL.md | 91 | helper | ruled out: next steps or commands printed as a suggestion; nothing is asked and nothing waits |
-| src/superclaude/skills/sc-crash-recovery/SKILL.md | 95 | helper | ruled out: next steps or commands printed as a suggestion; nothing is asked and nothing waits |
+| src/superclaude/skills/sc-crash-recovery/SKILL.md | 91 | helper | P-65 |
+| src/superclaude/skills/sc-crash-recovery/SKILL.md | 95 | helper | P-65 |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 129 | helper | P-54 |
-| src/superclaude/skills/sc-crash-recovery/SKILL.md | 132 | confirm before; helper | ruled out: advice printed in the report (confirm before resuming); nothing is asked and nothing waits |
+| src/superclaude/skills/sc-crash-recovery/SKILL.md | 132 | confirm before; helper | ruled out: one piece of advice printed in the report (confirm before resuming); it shows no set of options or decisions |
 | src/superclaude/skills/sc-crash-recovery/SKILL.md | 141 | helper | P-55 |
 | src/superclaude/skills/sc-crash-recovery/refs/pipelines.md | 35 | helper | P-61 |
-| src/superclaude/skills/sc-crash-recovery/refs/report-template.md | 71 | helper | ruled out: next steps or commands printed as a suggestion; nothing is asked and nothing waits |
+| src/superclaude/skills/sc-crash-recovery/refs/report-template.md | 71 | helper | P-65 |
 | src/superclaude/skills/sc-crash-recovery/refs/report-template.md | 101 | helper | P-54 |
 | src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py | 71 | input( | ruled out: the search term matched a function name or a call in code; no prompt is shown |
 | src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py | 107 | input( | ruled out: the search term matched a function name or a call in code; no prompt is shown |
 | src/superclaude/skills/sc-decide-protocol/refs/stages.md | 88 | helper | P-56 |
 | src/superclaude/skills/sc-decide-protocol/templates/card.json | 68 | helper | ruled out: a field of the card template; the showing of the card is entry P-56 |
-| src/superclaude/skills/sc-git-protocol/refs/branch.md | 36 | helper | ruled out: the command prints the lines the person may type and ends; nothing waits, and the stop those lines can reach is entry P-30 |
+| src/superclaude/skills/sc-git-protocol/refs/branch.md | 36 | helper | P-64 |
 | src/superclaude/skills/sc-git-protocol/refs/submodule.md | 48 | DECISION NEEDED; STOP and ask; helper | P-57 |
 | src/superclaude/skills/sc-git-protocol/refs/submodule.md | 55 | helper | P-58 |
 | src/superclaude/skills/sc-git-protocol/scripts/vcs.py | 90 | helper | P-59 |
@@ -390,9 +390,9 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py | 834 | helper | P-63 |
 | src/superclaude/skills/sc-issue-protocol/templates/draft-notes.md | 3 | helper | ruled out: says how an empty list is written; the question the notes feed is entry P-11 |
 | src/superclaude/skills/sc-issue-protocol/templates/draft-notes.md | 13 | helper | P-11 |
-| src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md | 9 | helper | ruled out: a placeholder line of a document header; it names answers only when the filled document asks something, and the template itself asks nothing |
-| src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md | 57 | helper | ruled out: a template field for other approaches, marked there as a suggestion and not a decision |
-| src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md | 17 | helper | ruled out: a placeholder line of a document header; it names answers only when the filled document asks something, and the template itself asks nothing |
+| src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md | 9 | helper | ruled out: a line of a record of flags that were already decided by the user or a worker; issues are posted without an approval (SKILL.md line 102), so the record puts no open decision to a person |
+| src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md | 57 | helper | ruled out: a field of an issue body that lists approaches for whoever later plans the work; the template calls the pick a suggestion, and the command puts no decision to its user here |
+| src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md | 17 | helper | P-68 |
 | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 24 | DECISION NEEDED; helper | ruled out: the general rule on the form of any ask; the single stops are entries P-46, P-60 and P-62 |
 | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 28 | DECISION NEEDED; helper | P-60 |
 | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 37 | DECISION NEEDED; helper | P-46 |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-dispositions-r1.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-dispositions-r1.tsv
new file mode 100644
index 000000000..6edce8d29
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t3-dispositions-r1.tsv
@@ -0,0 +1,12 @@
+src/superclaude/skills/sc-git-protocol/refs/branch.md	36	P-64
+src/superclaude/skills/sc-crash-recovery/SKILL.md	19	P-65
+src/superclaude/skills/sc-crash-recovery/SKILL.md	91	P-65
+src/superclaude/skills/sc-crash-recovery/SKILL.md	95	P-65
+src/superclaude/skills/sc-crash-recovery/refs/report-template.md	71	P-65
+src/superclaude/skills/sc-crash-recovery/SKILL.md	132	ruled out: one piece of advice printed in the report (confirm before resuming); it shows no set of options or decisions
+src/superclaude/skills/sc-brainstorm-protocol/SKILL.md	329	P-66
+src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md	155	P-66
+src/superclaude/skills/sc-brainstorm-protocol/SKILL.md	402	P-67
+src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md	17	P-68
+src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md	9	ruled out: a line of a record of flags that were already decided by the user or a worker; issues are posted without an approval (SKILL.md line 102), so the record puts no open decision to a person
+src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md	57	ruled out: a field of an issue body that lists approaches for whoever later plans the work; the template calls the pick a suggestion, and the command puts no decision to its user here
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index e25172487..090b2cbab 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -463,20 +463,20 @@ One row per skill folder. The second column lists every entry with a stop writte
 | `src/superclaude/skills/sc-adversarial-protocol` | P-1 |
 | `src/superclaude/skills/sc-auggie-review-protocol` | P-4, P-39, P-40, P-41 |
 | `src/superclaude/skills/sc-bare-review` | never asks the user anything |
-| `src/superclaude/skills/sc-brainstorm-protocol` | P-5, P-6 |
+| `src/superclaude/skills/sc-brainstorm-protocol` | P-5, P-6, P-66, P-67 |
 | `src/superclaude/skills/sc-cleanup-audit-protocol` | P-42 |
 | `src/superclaude/skills/sc-cli-eval-protocol` | P-8, P-9, P-43, P-44 |
 | `src/superclaude/skills/sc-closeout-protocol` | P-45 |
 | `src/superclaude/skills/sc-coordinator-protocol` | P-10, P-46, P-47, P-48, P-49, P-50. The watch step in `refs/watch.md` already calls Decide (see "Decide today"); that call is not a new entry. |
-| `src/superclaude/skills/sc-crash-recovery` | P-51, P-52, P-53, P-54, P-55, P-61 |
+| `src/superclaude/skills/sc-crash-recovery` | P-51, P-52, P-53, P-54, P-55, P-61, P-65 |
 | `src/superclaude/skills/sc-decide-protocol` | P-56 |
-| `src/superclaude/skills/sc-git-protocol` | P-57, P-58, P-59 |
+| `src/superclaude/skills/sc-git-protocol` | P-57, P-58, P-59, P-64 |
 | `src/superclaude/skills/sc-graph-protocol` | never asks the user anything |
 | `src/superclaude/skills/sc-handoff-protocol` | never asks the user anything |
 | `src/superclaude/skills/sc-impact-protocol` | never asks the user anything |
 | `src/superclaude/skills/sc-implement-protocol` | P-59, P-60, P-61 |
 | `src/superclaude/skills/sc-init-lite-protocol` | never asks the user anything |
-| `src/superclaude/skills/sc-issue-protocol` | P-11, P-29, P-46, P-60, P-62, P-63 |
+| `src/superclaude/skills/sc-issue-protocol` | P-11, P-29, P-46, P-60, P-62, P-63, P-68 |
 
 ## Asking places in skills
 
@@ -498,7 +498,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: none. The stop belongs to the session tool, a script that names, lists and resumes Claude sessions and can clean up old saved ones.
 - File and step: `src/superclaude/skills/ccsession-tag/session_keep.py`, function `confirm_delete`, line 1111. The tool's guide describes the same wait (`src/superclaude/skills/ccsession-tag/README.md`, line 339).
-- What is asked: before the clean-up deletes anything it prints what will go and asks: "Type %d to delete them, anything else cancels: " (the number is the count of things to delete).
+- What is asked: before the clean-up deletes anything it prints what will go and asks: "Type %d to delete them, anything else cancels: " (the number is the count of things to delete). With the flag `--yes` the clean-up deletes without asking (line 1089); when no terminal can answer and that flag is absent, it deletes nothing.
 - Kind of answer: something only the owner may settle.
 - Gain: none. The prompt is a guard against deleting by accident, and a script asks it, with no model in the loop.
 - Cost: a Decide answer here would remove the guard, and a deletion cannot be undone.
@@ -508,7 +508,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: none. The stop belongs to the session tool of entry P-35.
 - File and step: `src/superclaude/skills/ccsession-tag/ccsession`, function `ask_session_name`, line 2299. The guide states when it is asked (`src/superclaude/skills/ccsession-tag/README.md`, "The one question rule", line 433).
-- What is asked: when Claude is started with no task, no name and nothing to resume, the script lists the saved sessions and asks "Session name" with a hint; the person types a name or presses Enter for an automatic one.
+- What is asked: when Claude is started with no task, no name and nothing to resume, and someone can answer at a terminal, the script lists the saved sessions and asks "Session name" with a hint; the person types a name or presses Enter for an automatic one.
 - Kind of answer: a matter of fact (what the person wants to call the session, or which one to resume).
 - Gain: none. Only the person knows what they are about to work on, and an empty answer already gives a name.
 - Cost: a model run before every start of a session, with nothing to judge.
@@ -638,7 +638,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 11 (also lines 22, 31, 33 and 34).
-- What is asked: every question a worker sends is shown to the person first, "word for word". Some of these questions also get the Decide call described under "Decide today"; the others stay with the person: line 34 names a ruling (the person's recorded acceptance of a failed task), a plan approval, a permission prompt and every outward action.
+- What is asked: every question a worker sends is shown to the person first, "word for word". What happens next depends on the class of the question, in the table from line 14 on. A question of fact gets no Decide run: the coordinator looks the answer up and replies with a cited source (line 16). An open decision gets the Decide call described under "Decide today" (line 18). Line 34 keeps with the person a ruling (the person's recorded acceptance of a failed task), a plan approval, a permission prompt and every outward action.
 - Kind of answer: all three kinds occur; the class of the question is recorded with it.
 - Gain: already taken where the rules allow it. Widening the call to the kinds that line 34 keeps with the person would break the rule file named under "Decide today".
 - Cost: none beyond today's call, unless it is widened.
@@ -648,7 +648,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 38.
-- What is asked: the coordinator shows the person the list of decisions that still wait for an answer, and prints right after it the Decide answers that were prepared and not yet sent.
+- What is asked: the coordinator shows the person the list of decisions that still wait for an answer, and prints right after it the Decide answers the owner has not yet seen: the answers already sent to a worker and, under their own heading, the answers that were prepared and not sent.
 - Kind of answer: all three kinds occur, one per listed decision.
 - Gain: high. The list is where the person's waiting questions pile up; a Decide recommendation beside each open one would let the person answer faster.
 - Cost: one run per listed decision each time the list is shown, unless answers are kept; the questions that only the owner may settle gain nothing.
@@ -783,3 +783,55 @@ Each entry is one stop and has the same fields as the entries of the command sec
 - Gain: small. Decide could check the report's numbers before the owner reads it.
 - Cost: one model run for a report that is written once.
 - Decide setting: the basic setting, as advice only.
+
+The next five entries were added after an independent review of this section. Each is a step that shows a person a set of options or open decisions and does not wait for the answer.
+
+### P-64: the clean-up lines a person may choose from
+
+- Command: `/sc:git` (its `branch cleanup` step).
+- File and step: `src/superclaude/skills/sc-git-protocol/refs/branch.md`, "cleanup", line 36 (the table follows on lines 38 to 43).
+- What is asked: the step prints four lines of `/sc:worktrees` (list, archive, retire and prune), each with what it does, and stops: "The person chooses and types the line". The step types none of them itself.
+- Kind of answer: a choice between stated options.
+- Gain: Decide could check which working copies are merged and recommend one of the four lines.
+- Cost: one model run; two of the lines remove working copies, and that removal has its own yes of the person (entry P-30).
+- Decide setting: the basic setting, as advice only.
+
+### P-65: the work found after a crash and the next commands to choose from
+
+- Command: none (the skill of entry P-51).
+- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 4: Synthesize the report (sequential)", line 91 (also lines 19 and 95, and `refs/report-template.md`, line 71).
+- What is asked: the report lists every piece of work it found ("The user picks where to focus", line 19) and ends with numbered commands for going on, each marked as safe or as one to read first; "the user decides what to fire" (line 95). The skill runs none of them.
+- Kind of answer: a choice between stated options.
+- Gain: high. After a crash the person faces several pieces of work at once, and a recommended order with reasons would save the most time here.
+- Cost: one model run per report; a command marked for review changes state, so a recommendation must never run it.
+- Decide setting: the basic setting, as advice only.
+
+### P-66: design or implement next, after a brainstorm
+
+- Command: `/sc:brainstorm`.
+- File and step: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, the section on the hand-over at the end of a run (its heading starts "Wave 4"), line 329 (also `refs/handoff-routing.md`, line 155).
+- What is asked: with no hand-over chosen, the run prints its results and suggests two next commands for the person to choose between: `/sc:design` on the written proposal, or `/sc:implement` "for direct execution". Then it exits.
+- Kind of answer: a choice between stated options.
+- Gain: Decide could judge from the proposal whether it is small enough to implement directly.
+- Cost: one model run at the end of a run that already used many.
+- Decide setting: the basic setting.
+
+### P-67: choose another hand-over when a removed one is asked for
+
+- Command: `/sc:brainstorm`.
+- File and step: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, "5. Error Handling Matrix", line 402.
+- What is asked: the hand-over value `task` was removed. A run that is given it stops, and the "User must choose `design` or `none`" and start the command again.
+- Kind of answer: a choice between stated options.
+- Gain: none. The person types the command again with the value they want.
+- Cost: one model run for a typing matter.
+- Decide setting: the quick mode of issue 1140, if any.
+
+### P-68: the decisions an issue summary leaves open
+
+- Command: `/sc:issue` (with `--claim`, it writes a summary of the claimed issue for the person and for the worker).
+- File and step: `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`, "In plain words", line 17.
+- What is asked: the summary's opening section has "one line per decision the summary leaves open, saying what each answer would do", or the words "No answer needed." when none is open.
+- Kind of answer: all three kinds occur, one per open decision.
+- Gain: high. These are the decisions a person meets first when work on an issue starts, and a recommendation beside each one could be written when the summary is.
+- Cost: one run per open decision at every claim.
+- Decide setting: the basic setting for questions of fact and stated choices; decisions that only the owner may settle gain nothing.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:641 anchor=src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:16 chk=n,y,n,n family=claim-overstated fix=Say that questions of fact are looked up and answered by the coordinator with a cited source, without a Decide run; only the kinds the rules name stay with the person. first=A1 origin=new: Entry P-49 (a worker's question shown to the person) says some questions get a Decide call and "the others stay with the person". Line 16 of the watch file says that for a question of fact the coordinator looks the answer up and replies itself.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:651 anchor=src/superclaude/cli/asks/decide_commands.py:1077 chk=n,y,n,n family=claim-overstated fix=Say it prints the Decide answers already sent that the owner has not yet seen, then under a separate heading any that were routed but not sent. first=A1 origin=new: Entry P-50 (showing the outstanding decisions) says the coordinator then prints "the Decide answers that were prepared and not yet sent". The command mainly lists answers that were sent (lines 1077-1080); unsent ones are only an extra section under their own heading.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:501 anchor=src/superclaude/skills/ccsession-tag/session_keep.py:1089 chk=n,y,n,n family=claim-overstated fix=Add that with the `--yes` flag it deletes without asking, and that without a terminal and without that flag it deletes nothing. first=A1 origin=new: Entry P-35 (typed number before saved sessions are deleted) says "before the clean-up deletes anything it prints what will go and asks". With `--yes`, line 1089 returns go-ahead with no question.
F1.4 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:335 anchor="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give this row an entry, and add its id to the sc-git-protocol coverage row. covers=An asking place is a step that does one of two things first=A1 origin=new: the second is putting a set of decisions to the user: `src/superclaude/skills/sc-git-protocol/refs/branch.md:36` prints a table of four cleanup commands and says "The person chooses and types the line". It was ruled out partly because "nothing waits", which the definition says does not matter.
F1.5 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:324 anchor="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give the crash-recovery "suggested next actions" rows (SKILL.md 91 and 95, and report-template.md 71) one entry and add its id to the coverage row; recheck the other rows ruled out with the same reason. covers=whether or not the text words a question or says to wait first=A1 origin=new: `src/superclaude/skills/sc-crash-recovery/SKILL.md:91-95` prints a numbered list of next commands and says "the user decides what to fire". It was ruled out because "nothing is asked and nothing waits".
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:466, docs/designs/decide-call-sites.md:471, docs/designs/decide-call-sites.md:473, docs/designs/decide-call-sites.md:479, docs/designs/decide-call-sites.md:497, docs/designs/decide-call-sites.md:507, docs/designs/decide-call-sites.md:637, docs/designs/decide-call-sites.md:647, docs/designs/decide-call-sites.md:789, docs/designs/decide-call-sites.md:799, docs/designs/decide-call-sites.md:809, docs/designs/decide-call-sites.md:819, docs/designs/decide-call-sites.md:829, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:143, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:144, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:148, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:319, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:323, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:324, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:326, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:329, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:335, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:393, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:394, .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:395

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
