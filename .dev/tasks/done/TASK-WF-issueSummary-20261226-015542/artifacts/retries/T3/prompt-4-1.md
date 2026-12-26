9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
Review one task for spec compliance.

Task brief: Task 3 (id T3) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 76 to 94; Read them. The AC ids T3.AC1 to T3.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 89 to 94), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77
Diff against the start snapshot: The saved output of 'git diff 9ec3fcf7f9ff4df4e45f9583c493128adc4e2a77 7847dae7d88889462730b7eb229c3cd699b8a763' (start snapshot against the tree under review) for the touched files is the file /tmp/ic919/diff-T3-4.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added the sections '## Coverage: skill folders' and '## Asking places in skills', and one sentence naming the skill file in the File and step field of the command entries P-1, P-4, P-5, P-6, P-8, P-9, P-10, P-11 and P-29); and in .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md, t3-read-b01.md to t3-read-b21.md, t3-places.tsv, t3-dispositions.tsv, t3-dispositions-r1.tsv, t3-dispositions-r2.tsv, t3-claims.md (read-check.py and set-dispositions.py in the same folder are unchanged tools of Task 1). You may Read the current files at those paths. No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 1b1546fad..ad83bdd64 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -395,7 +395,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-29: offer the repair chain after a diagnosis
 
 - Command: `/sc:troubleshoot`.
-- File and step: `src/superclaude/commands/troubleshoot.md`, "CRITICAL BOUNDARIES", line 214 (also lines 54, 71, 79, 192 and 209). The skill of `/sc:issue` writes this step, with its offer, into the next steps of a claimed bug (`src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16).
+- File and step: `src/superclaude/commands/troubleshoot.md`, "CRITICAL BOUNDARIES", line 214 (also lines 54, 71, 79, 192 and 209). The skill of `/sc:issue` names this step, with its offer, in the default chains it suggests for a bug (`src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16; line 7 says the final pick is made elsewhere).
 - What is asked: with the flag `--fix`, after the report the run offers to have a repair plan written; line 209 says in capitals that fixes need the flag and the user's explicit confirmation.
 - Kind of answer: a choice between stated options (yes or no).
 - Gain: the report states its confidence in the cause, so Decide could say whether it is strong enough to plan a repair.
@@ -480,7 +480,7 @@ One row per skill folder. The second column lists every entry with a stop writte
 
 ## Asking places in skills
 
-Each entry is one stop and has the same fields as the entries of the command section. A stop that was already entered for a command file gets no second entry: its command entry names the skill's file as well, and the table below says where the skill holds it. Where a step has a separate form for runs with nobody present, the entry describes the run with a person.
+Each entry is one stop and has the same fields as the entries of the command section. A stop that was already entered for a command file gets no second entry: its command entry names the skill's file as well, and the table below says where the skill holds it. Where a step has a separate form for runs with nobody present, the entry describes the run with a person. Where a source sets several conditions or exceptions, the entry points to their lines and does not repeat them.
 
 | Entry | Where the skill holds the same stop |
 |---|---|
@@ -492,93 +492,93 @@ Each entry is one stop and has the same fields as the entries of the command sec
 | P-9 | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the section on confirming the run (its heading starts "W3"), line 143 |
 | P-10 | `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md`, "Wave 7: Merge gate", line 8 |
 | P-11 | `src/superclaude/skills/sc-issue-protocol/refs/create.md`, the section on the contradiction question (its heading starts "Contradiction prompt rule"), line 129 |
-| P-29 | `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16, which write the `/sc:troubleshoot` step with its offer into the next steps of a claimed bug |
+| P-29 | `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, lines 14 to 16, which name the `/sc:troubleshoot` step, with its offer, in the default chains suggested for a bug |
 
 ### P-35: the typed number before saved sessions are deleted
 
-- Command: none. The stop belongs to the session tool, a script that names, lists and resumes Claude sessions and can clean up old saved ones.
-- File and step: `src/superclaude/skills/ccsession-tag/session_keep.py`, function `confirm_delete`, line 1111. The tool's guide describes the same wait (`src/superclaude/skills/ccsession-tag/README.md`, line 339).
-- What is asked: before the clean-up deletes anything it prints what will go and asks: "Type %d to delete them, anything else cancels: " (the number is the count of things to delete). With the flag `--yes` the clean-up deletes without asking (line 1089); when no terminal can answer and that flag is absent, it deletes nothing.
+- Command: none. The stop belongs to the session tool, a script in the folder `src/superclaude/skills/ccsession-tag`.
+- File and step: `src/superclaude/skills/ccsession-tag/session_keep.py`, function `confirm_delete`, line 1111. The tool's guide describes the same wait (`src/superclaude/skills/ccsession-tag/README.md`, lines 337 to 340).
+- What is asked: when the clean-up is run with `--apply` (line 1221) and there is something to delete (line 1089), it prints what will go and asks: "Type %d to delete them, anything else cancels: " (line 1111; the number is the count of things to delete). With the flag `--yes` it deletes without asking (lines 1075 and 1089). When standard input is not a terminal and that flag is absent, it deletes nothing (lines 1091 to 1096).
 - Kind of answer: something only the owner may settle.
-- Gain: none. The prompt is a guard against deleting by accident, and a script asks it, with no model in the loop.
-- Cost: a Decide answer here would remove the guard, and a deletion cannot be undone.
+- Gain: none. The prompt is a guard against deleting by accident.
+- Cost: a Decide answer here would remove the guard.
 - Decide setting: the basic setting, and only as advice shown beside the prompt.
 
 ### P-36: the name of a new session
 
 - Command: none. The stop belongs to the session tool of entry P-35.
-- File and step: `src/superclaude/skills/ccsession-tag/ccsession`, function `ask_session_name`, line 2299. The guide states when it is asked (`src/superclaude/skills/ccsession-tag/README.md`, "The one question rule", line 433).
-- What is asked: when Claude is started with no task, no name and nothing to resume, and someone can answer at a terminal, the script lists the saved sessions and asks "Session name" with a hint; the person types a name or presses Enter for an automatic one. No answer within the time limit (30 seconds by default, guide lines 445 and 512) also gives an automatic name. A launch in a folder named `Coordinator`, with no name and no resume option, is not asked when the repository has a network `origin` address (guide line 469); without such an address the launch is handled as if that rule did not exist (guide lines 549 to 551).
+- File and step: `src/superclaude/skills/ccsession-tag/ccsession`, the session-name question, line 2299. The guide states when it is asked (`src/superclaude/skills/ccsession-tag/README.md`, "The one question rule", line 433).
+- What is asked: the script asks "Session name" with a hint and reads one typed line (line 2299). The guide says when it is asked (lines 433 to 435) and lists what each kind of launch does in a table (lines 461 to 470); those conditions are not repeated here. What an empty answer does depends on the caller (guide lines 445 and 651).
 - Kind of answer: a matter of fact (what the person wants to call the session, or which one to resume).
-- Gain: none. Only the person knows what they are about to work on, and an empty answer already gives a name.
-- Cost: a model run before every start of a session, with nothing to judge.
+- Gain: none. Only the person knows what they are about to work on.
+- Cost: a model run before a session starts, with nothing to judge.
 - Decide setting: the quick mode of issue 1140, if any.
 
 ### P-37: alternatives and questions at middling confidence
 
-- Command: none. The stop belongs to the skill `confidence-check`, which scores how sure the session is before it starts to implement something.
+- Command: none. The stop belongs to the skill `confidence-check`.
 - File and step: `src/superclaude/skills/confidence-check/SKILL.md`, "Confidence Score Calculation", line 120.
-- What is asked: when the total score is at least 0.70 and below 0.90, the session is to "Present alternatives, ask questions".
+- What is asked: for a total score of at least 0.70 that is below 0.90 the score table says: "Present alternatives, ask questions" (line 120; line 119 covers 0.90 and above).
 - Kind of answer: a choice between stated options.
-- Gain: the alternatives are already written out, so a recommendation with reasons is cheap to add.
-- Cost: one model run per check. With the basic setting the same session that was unsure answers itself, which adds nothing.
+- Gain: a recommendation with reasons could be added to the alternatives.
+- Cost: one model run per check.
 - Decide setting: the deeper runs of issue 1720.
 
 ### P-38: more context at low confidence
 
 - Command: none. The stop belongs to the skill `confidence-check` of entry P-37.
 - File and step: `src/superclaude/skills/confidence-check/SKILL.md`, "Confidence Score Calculation", line 121.
-- What is asked: when the total score is below 0.70 the session is to "STOP - Request more context" from the person.
-- Kind of answer: a matter of fact (the missing background).
-- Gain: small. Decide could look for the missing facts in the files before the person is asked.
-- Cost: the session scored low because it could not find those facts, so a second look often finds nothing.
+- What is asked: for a total score below 0.70 the score table says: "STOP - Request more context" (line 121).
+- Kind of answer: a matter of fact (the missing context).
+- Gain: small. Decide could look for the missing context in the files before the person is asked.
+- Cost: one model run that may not find the missing context.
 - Decide setting: the basic setting.
 
 ### P-39: go on or rework the plan after its review, in the repair chain of a code review
 
 - Command: `/sc:auggie-review`. The chain is the one that entry P-4 offers.
-- File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 476. The reference file gives the wording of the question (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 98 and 99).
-- What is asked: when the review of the repair plan flags issues, the run is to "ask the user whether to refactor or accept-as-is". The reference file asks in both cases: when the review reports no significant concerns the run still asks whether to go on to carrying the plan out or to rework the plan first (line 98), and when it reports concerns it asks whether to rework the plan or to override and go on (line 99).
+- File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 476. The reference file words the question (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 98 and 99).
+- What is asked: when the review of the repair plan flags issues, the run is to "ask the user whether to refactor or accept-as-is" (line 476). The reference file words a question for each of the two results of that review (lines 98 and 99).
 - Kind of answer: a choice between stated options.
-- Gain: the review's findings are on file, so Decide could say which of them justify a rework.
-- Cost: one model run, in a chain that has already run a design, a plan and a review.
+- Gain: Decide could say which of the review's findings justify a rework.
+- Cost: one model run.
 - Decide setting: the basic setting.
 
 ### P-40: the sign-off before the repair plan is carried out
 
 - Command: `/sc:auggie-review`.
-- File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 477. The reference file says the skill then waits for the person's word that the work is done (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, line 111).
-- What is asked: the run is to "Wait for explicit user sign-off"; the person then runs the plan personally, because "the skill does NOT auto-execute".
+- File and step: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, "Wave 4: Post & Handoff", line 477. The reference file has the text the person is shown (`src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, lines 109 to 112).
+- What is asked: the run is to "Wait for explicit user sign-off"; "the user runs" the plan, and "the skill does NOT auto-execute" (line 477).
 - Kind of answer: something only the owner may settle.
 - Gain: none. The step exists so that a person starts the change.
-- Cost: a Decide answer cannot stand in for the sign-off, so a call would only add a run.
+- Cost: a Decide answer cannot stand in for the sign-off.
 - Decide setting: the basic setting, as advice only.
 
 ### P-41: how to go on when the check after the repair fails
 
 - Command: `/sc:auggie-review`.
 - File and step: `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md`, the section on the check after the plan was carried out (its heading starts "Phase E"), line 135.
-- What is asked: when that check fails, the run is to "ask the user how to proceed (re-run Phase D? Open a new review? Bail?)". Phase D is the carrying out of the plan.
+- What is asked: when that check fails, the run is to "ask the user how to proceed (re-run Phase D? Open a new review? Bail?)" (line 135). Phase D is the carrying out of the plan (its heading is on line 102).
 - Kind of answer: a choice between stated options.
-- Gain: the failed check lists its reasons, so Decide could match them to one of the three ways on.
-- Cost: one model run for a stop that is rare.
+- Gain: Decide could match the reported issues to one of the three ways on.
+- Cost: one model run.
 - Decide setting: the basic setting.
 
 ### P-42: the files of an audit that need a person's decision
 
-- Command: `/sc:cleanup-audit`, which audits a repository for files that can be deleted, moved or merged.
-- File and step: `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, "Requires Decision (needs human judgment)", line 28 (also line 111). The first scan collects the same kind of item under "Need Decision" (`src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md`, line 53).
-- What is asked: the section of the report lists two things for a person to decide: files to merge, with the overlap and a recommended file to keep (line 30), and files to review, each with the reason it is uncertain (line 31). The run does not wait for the answers.
-- Kind of answer: a choice between stated options (keep, delete or merge, file by file).
-- Gain: high. Each item is a small question with evidence in the repository, and there can be many of them.
-- Cost: one Decide run per item, or one run over the whole list; a wrong answer that is followed deletes a file.
-- Decide setting: the basic setting for a first recommendation; the deeper runs of issue 1720 for items that would delete something.
+- Command: `/sc:cleanup-audit`.
+- File and step: `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md`, "Requires Decision (needs human judgment)", line 28.
+- What is asked: the section of the report template lists two kinds of item for a person to decide: files to merge, each with the overlap and a recommended file to keep (line 30), and files to review, each with the reason it is uncertain (line 31).
+- Kind of answer: a choice between stated options (item by item).
+- Gain: Decide could give a first recommendation for each item.
+- Cost: one Decide run per item, or one run over the whole list; a wrong answer that is followed could change the wrong file.
+- Decide setting: the basic setting.
 
 ### P-43: create a suite or run one
 
 - Command: `/sc:cli-eval`.
-- File and step: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, "Required (STOP if missing)", line 39 (also line 210).
-- What is asked: when the first word after the command is neither `create` nor `run`, the run is to "STOP and ask" which of the two is wanted.
+- File and step: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, "Required (STOP if missing)", line 39.
+- What is asked: the first argument selects `create` or `run`, and the run is to "STOP and ask if neither is present" (line 39). Line 40 says what happens under `--unattended`.
 - Kind of answer: a choice between stated options.
 - Gain: none. The person knows which of the two they meant.
 - Cost: one model run to guess an intention.
@@ -587,90 +587,90 @@ Each entry is one stop and has the same fields as the entries of the command sec
 ### P-44: go on when a source document of the test tools is missing or was moved
 
 - Command: `/sc:cli-eval`.
-- File and step: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the section on the first step, which loads the current documents (its heading starts "Wave 0"), line 56 (also line 211).
-- What is asked: when the loader reports a missing or moved source, the run is to "surface it and confirm with the user before proceeding".
-- Kind of answer: a choice between stated options (go on without the source, or stop).
-- Gain: Decide could check whether the document moved to a new path and say so with the path.
-- Cost: one model run for a stop that is rare.
+- File and step: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the section on the first step (its heading starts "Wave 0"), line 56.
+- What is asked: when the loader reports a missing or moved source, the run is to "surface it and confirm with the user before proceeding" (lines 56 and 57).
+- Kind of answer: a choice between stated options (yes or no to going on).
+- Gain: Decide could check whether the document moved to a new path.
+- Cost: one model run.
 - Decide setting: the basic setting.
 
 ### P-45: the one question when it cannot be told whether an issue is done
 
-- Command: `/sc:closeout`, which settles an issue after its pull request was merged.
-- File and step: `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`, "The three words", line 28. The script prints the question (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, lines 913 and 971).
-- What is asked: when the check still cannot tell whether the issue's criteria were delivered, it writes what could not be settled and "the one question for a person".
-- Kind of answer: a matter of fact (whether a named criterion was delivered).
-- Gain: high. The question is about evidence in merged pull requests and files, which a second look can often settle with a citation.
-- Cost: one model run per unclear issue; a wrong "done" closes an issue with work still open.
-- Decide setting: the deeper runs of issue 1720, because the basic setting would repeat the check that just failed to tell.
+- Command: `/sc:closeout`.
+- File and step: `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`, "The three words", line 28.
+- What is asked: the verdict `unclear_escalate` is for use "only after all of the investigation above, when you still cannot tell", and it fills "the one question for a person" (line 28).
+- Kind of answer: a matter of fact (whether a criterion was delivered).
+- Gain: Decide could check the criterion against the merged files again. Where the criterion cannot be checked from files, it would add nothing.
+- Cost: one model run per unclear issue.
+- Decide setting: the deeper runs of issue 1720.
 
 ### P-46: approve a worker's plan
 
-- Command: `/sc:issue` writes the prompt the worker session runs under, and `/sc:coordinator` handles the approval.
+- Command: `/sc:issue` (the prompt it writes for a worker) and `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "For stages other than", line 37. The coordinator's side is `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`, "Wave 3: Plan approval", line 8.
-- What is asked: at the level `worktree`, for stages other than `plan` and `implement` (lines 35 to 39), the worker prints the path of its plan, ends its message with "DECISION NEEDED: approve the plan at <path>?" and waits. The coordinator sends the worker on by itself when the plan passed its review; when the review is missing or its repair gave up, "the person's own answer is recorded first". The coordinator's file calls itself a placeholder (line 3).
+- What is asked: at the level `worktree` (line 35), "For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists", the worker prints the path of its plan, ends its message with "DECISION NEEDED: approve the plan at <path>?" and waits (line 37). When the coordinator sends the worker on by itself and when the person is asked is in line 8 of the coordinator's file, which calls itself a placeholder (line 3).
 - Kind of answer: something only the owner may settle.
-- Gain: a summary of the plan and of its review could shorten the person's reading in the cases that still reach them.
-- Cost: the rule file named under "Decide today" keeps a plan approval with the person, so a Decide answer can never be the approval.
+- Gain: a summary of the plan and of its review could shorten the person's reading.
+- Cost: a Decide answer cannot be the approval: line 34 of the watch file (entry P-49) keeps a plan approval with the person.
 - Decide setting: the basic setting, as advice only.
 
 ### P-47: the go that names a close
 
 - Command: `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, "Wave 8: Closeout and hand-back", line 8.
-- What is asked: the settling of a merged pull request runs "only under a go that names the close". The same line makes one exception, the owner's own pull requests under the standing permission that entry P-10 describes. The file calls itself a placeholder (line 3).
+- What is asked: the wave ends when "closeout ran only under a go that names the close (or, on the owner's own pull requests, under standing order O5)" (line 8). The file calls itself a placeholder (line 3).
 - Kind of answer: something only the owner may settle.
 - Gain: small. Decide could say whether the merged work covers the issue before the person gives the go.
-- Cost: a close is an outward action that stays with the person, so the call adds a run and settles nothing.
+- Cost: a Decide answer cannot be the go that the line asks for, so the call is advice only.
 - Decide setting: the basic setting, as advice only.
 
 ### P-48: a new approval before handed-back work restarts
 
 - Command: `/sc:coordinator`.
-- File and step: `src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md`, "Approval needed before the work restarts", line 17. The step that uses the template is `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, line 5.
-- What is asked: work that is not done is handed back in a written record, and that record has a section for the approval the person must give before the work starts again.
+- File and step: `src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md`, "Approval needed before the work restarts", line 17. The wave that uses the template is `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md`, line 5.
+- What is asked: the hand-back template has a section headed "Approval needed before the work restarts" (line 17). The closeout wave hands "work that is not done back for a new approval" (`refs/closeout.md`, line 5); that file calls itself a placeholder (line 3).
 - Kind of answer: something only the owner may settle.
-- Gain: Decide could propose what the restart should cover, from the list of what remains.
-- Cost: one model run per hand-back; the approval itself stays with the person.
+- Gain: Decide could propose what the restart should cover, from the template's section "What remains" (line 13).
+- Cost: one model run per hand-back; a Decide answer cannot be the approval.
 - Decide setting: the basic setting, as advice only.
 
 ### P-49: a worker's question shown to the person
 
 - Command: `/sc:coordinator`.
-- File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 11 (also lines 22, 31, 33 and 34).
-- What is asked: a question that a worker relays is shown to the person first, "word for word". What happens next depends on the class of the question, in the table from line 14 on. A question of fact gets no Decide run: the coordinator looks the answer up and replies with a cited source (line 16). An open decision gets the Decide call described under "Decide today" (line 18). A question like one the owner answered before (line 17) and a high-stakes question (line 19) also get one Decide run. A question that only the owner may settle gets no Decide run (line 20). Line 34 keeps with the person a ruling (the person's recorded acceptance of a failed task), a plan approval, a permission prompt and every outward action.
-- Kind of answer: all three kinds occur; the class of the question is recorded with it.
-- Gain: already taken where the rules allow it. Widening the call to the kinds that line 34 keeps with the person would break the rule file named under "Decide today".
-- Cost: none beyond today's call, unless it is widened.
-- Decide setting: the basic setting, which is what the watch step uses today.
+- File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 11.
+- What is asked: a question that a worker relays is shown to the person first, "word for word" (line 11). What happens next is set by the class table (lines 14 to 20) and the rules under it (lines 22 to 38), which are not repeated here. Line 34 names what stays with the person.
+- Kind of answer: all three kinds occur; the class of the question is its ledger category (line 12).
+- Gain: already taken where the rules allow it.
+- Cost: none beyond today's call.
+- Decide setting: the basic setting (line 23 names the one configuration that runs).
 
 ### P-50: the showing of the outstanding decisions
 
 - Command: `/sc:coordinator`.
 - File and step: `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, "Wave 5: Watch the worker", line 38.
-- What is asked: the coordinator shows the person the list of decisions that still wait for an answer, and prints right after it a list of Decide answers: every sent answer whose question is still open, however old, the answers sent since the previous report to the owner and, under their own heading, the answers that were routed but have no recorded send.
-- Kind of answer: all three kinds occur, one per listed decision.
-- Gain: high. The list is where the person's waiting questions pile up; a Decide recommendation beside each open one would let the person answer faster.
-- Cost: one run per listed decision each time the list is shown, unless answers are kept; the questions that only the owner may settle gain nothing.
-- Decide setting: the basic setting for questions of fact and stated choices; the quick mode of issue 1140 would suit a list that is shown often.
+- What is asked: whenever the coordinator shows the outstanding decisions, it prints the output of `superclaude asks decide sent` right after them (line 38). That output "lists routed answers that have no recorded send under their own heading" (line 38).
+- Kind of answer: all three kinds may occur, one per listed decision.
+- Gain: high. A recommendation beside each open decision could let the person answer faster.
+- Cost: one run per listed decision that has had none. Line 10 makes a newly relayed question the trigger of a run, "never the outstanding list", so a call here needs that rule changed.
+- Decide setting: the basic setting.
 
 ### P-51: a project path that does not exist
 
-- Command: none. The stop belongs to the skill `sc-crash-recovery`, which reports what was in progress in a project after a crash.
+- Command: none. The stop belongs to the skill `sc-crash-recovery`, which calls itself diagnostic (line 95).
 - File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Input validation (STOP conditions)", line 35.
-- What is asked: when the given project path is not an existing folder, the skill is to "Tell the user the path is invalid and ask them to clarify".
+- What is asked: when a project path was given that "does not resolve to an existing directory", the skill is to "Tell the user the path is invalid and ask them to clarify" (line 35).
 - Kind of answer: a matter of fact (the right path).
-- Gain: small. Decide could suggest a nearby folder name when the path looks like a typing error.
-- Cost: one model run for a typing error the person corrects in seconds.
+- Gain: small. Decide could suggest a nearby folder name.
+- Cost: one model run for a path the person can correct.
 - Decide setting: the quick mode of issue 1140, if any.
 
 ### P-52: go on with a project that looks untouched
 
 - Command: none (the skill of entry P-51).
 - File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Input validation (STOP conditions)", line 37.
-- What is asked: when the project has none of the usual work folders and no recent session logs, the skill is to tell the person so and "ask whether they want to continue anyway".
+- What is asked: the line is a warning, not a stop: when the resolved path "has no `.dev/`, no `.git/`, no `.superclaude/`, and no recent session logs", the skill is to "Tell the user the project looks untouched; ask whether they want to continue anyway" (line 37).
 - Kind of answer: a choice between stated options (yes or no).
-- Gain: none. Going on costs little, and the person knows whether the path was meant.
+- Gain: none. The person knows whether the path was meant.
 - Cost: one model run for a yes or no.
 - Decide setting: the quick mode of issue 1140, if any.
 
@@ -678,7 +678,7 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: none (the skill of entry P-51).
 - File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 1: Resolve scope (sequential, fast)", line 56.
-- What is asked: with the flag `--all` the skill says how many projects it will sweep and is to "Confirm before launching if there are more than 6 projects", because the sweep starts many helper agents.
+- What is asked: with `--all` the skill is to "Confirm before launching if there are more than 6 projects" (line 56).
 - Kind of answer: a choice between stated options (yes or no).
 - Gain: none. The question is about what the person is willing to spend.
 - Cost: one model run for a yes or no.
@@ -687,10 +687,10 @@ Each entry is one stop and has the same fields as the entries of the command sec
 ### P-54: conflicting signals left for the person
 
 - Command: none (the skill of entry P-51).
-- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Edge cases (data-level)", line 129. The report template has the place for them (`src/superclaude/skills/sc-crash-recovery/refs/report-template.md`, line 101).
-- What is asked: when two records disagree (a task marked done whose file still lies with the open ones), the report shows the conflict and takes no side: "the user will decide". The run does not wait for the answer.
+- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Edge cases (data-level)", line 129.
+- What is asked: for conflicting signals the skill is to "surface the conflict explicitly. Do not pick a side; the user will decide" (line 129).
 - Kind of answer: a matter of fact (which record is right).
-- Gain: high. Which record is right can usually be checked against the files and the history, and Decide could cite that evidence.
+- Gain: high. Decide could check the conflicting records against the files and the history and cite what it finds.
 - Cost: one model run per conflict.
 - Decide setting: the basic setting.
 
@@ -698,9 +698,9 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: none (the skill of entry P-51).
 - File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Tool-failure fallbacks", line 141.
-- What is asked: when the code search service does not answer, the skill is to "offer the user the option to run a Grep-based fallback" (a plain text search for the markers of unfinished work).
+- What is asked: when the codebase search is unreachable, the skill is to "offer the user the option to run a Grep-based fallback" (line 141).
 - Kind of answer: a choice between stated options (yes or no).
-- Gain: none. The fallback is cheap and safe, so the offer could simply be taken.
+- Gain: none. The offer is a yes or no.
 - Cost: one model run for a yes or no.
 - Decide setting: the quick mode of issue 1140, if any.
 
@@ -708,170 +708,168 @@ Each entry is one stop and has the same fields as the entries of the command sec
 
 - Command: `/sc:decide`.
 - File and step: `src/superclaude/skills/sc-decide-protocol/refs/stages.md`, "Running the pipeline", line 88.
-- What is asked: a Decide run ends in cards, one per decision, and "A person sees `views/<id>.md`, one card at a time".
-- Kind of answer: all three kinds occur, one per card.
-- Gain: none. The card is the result of a Decide call, so a second call on it would go in a circle.
+- What is asked: in the full pipeline "A person sees `views/<id>.md`, one card at a time" (line 88). The skill says "Only `v0` runs for now" (`src/superclaude/skills/sc-decide-protocol/SKILL.md`, line 15); the table under it names the configurations that run the full pipeline (line 22).
+- Kind of answer: all three kinds may occur, one per card.
+- Gain: none. The card is itself the result of a Decide run.
 - Cost: a second run for every card.
-- Decide setting: the basic setting, which produces the card today; no further call is useful.
+- Decide setting: the deeper runs of issue 1720; no further call on a card is useful.
 
 ### P-57: commits on no branch in a repository kept inside another
 
-- Command: `/sc:git`, which runs routine Git work with checks around it.
+- Command: `/sc:git`.
 - File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 48.
-- What is asked: when a submodule (a repository kept inside another repository) has new commits that sit on no branch, an update would lose them, and the run is to "Stop and ask", printing the command that would keep them.
-- Kind of answer: something only the owner may settle (what to do with the commits). The file prints one way on, the command that keeps them on a new branch; the update of that path is refused (lines 40 and 48).
-- Gain: Decide could check whether the commits already exist elsewhere and recommend accordingly.
-- Cost: one model run; a wrong recommendation that is followed loses work.
+- What is asked: for a submodule (a repository kept inside another) whose "HEAD is detached and on no branch, so an update would orphan commits", the run is to "Stop and ask" and to print a command "as the way to keep them" (line 48).
+- Kind of answer: something only the owner may settle (what to do with the commits).
+- Gain: Decide could check whether the commits already exist elsewhere.
+- Cost: one model run; a wrong recommendation that is followed could lose work.
 - Decide setting: the basic setting, as advice only.
 
 ### P-58: the person repeats the address a submodule is cloned from
 
 - Command: `/sc:git`.
 - File and step: `src/superclaude/skills/sc-git-protocol/refs/submodule.md`, "Preflight, for every path before any write", line 55.
-- What is asked: for a submodule that is not yet initialized, the run prints the address it would clone from, and the update "runs only when the person's line repeats that displayed text, byte for byte".
+- What is asked: for a row with "`update.needs_url` true (an uninitialized module)" the run prints the address the update would clone from, and "The update runs only when the person's line repeats that displayed text, byte for byte" (line 55).
 - Kind of answer: something only the owner may settle.
-- Gain: none. The repeat is a guard against fetching code from an address nobody looked at.
+- Gain: none. The repeat is a guard.
 - Cost: a Decide answer here would remove the guard.
 - Decide setting: the basic setting, and only as advice on whether the address is the expected one.
 
 ### P-59: the owner's choice after a commit step stops
 
-- Command: `/sc:implement`, which carries out a written plan task by task; the stop occurs when it is asked to commit each finished task. The helper scripts are those of `/sc:git`.
-- File and step: `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, "Owner resolution", line 89 (also lines 79, 86 and 100). The scripts name the stop at `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, line 90.
-- What is asked: when a commit was refused or its state is unclear, "the STOP message waits for the person" and ends with the question and the offered choices. When the check of the stopped commit succeeds, `abandon` (give the commit attempt up) is offered, and `adopt` (keep the commit that exists) only when the check lists it. A refused check offers no choice and prints its reason (line 86). A run with nobody present asks nothing (line 98).
+- Command: `/sc:implement` (its commit step). The scripts of `/sc:git` name the same stop.
+- File and step: `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, "Owner resolution", line 89 (also lines 79 and 86). The scripts name the stop at `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, line 90.
+- What is asked: for an unsettled stop of the commit step (line 79 names the states, "flagged run or not"), "the STOP message waits for the person" and ends with the question and the offered choices (line 89). Which of `abandon` and `adopt` is offered, and when nothing is offered, is in line 86 and is not repeated here. Under `--unattended` the stop "asks nothing" (line 98).
 - Kind of answer: something only the owner may settle.
 - Gain: Decide could explain the offered choices against the state the check printed.
-- Cost: the answer is recorded with the person's own words, so a Decide answer cannot be the answer.
+- Cost: line 93 counts "Only the person's own reply", so a Decide answer cannot be the answer.
 - Decide setting: the basic setting, as advice only.
 
 ### P-60: fix, ruling or resume after a task fails its review for good
 
-- Command: `/sc:implement`. The prompt that `/sc:issue` writes for a worker tells the worker how to pass the same stop on.
-- File and step: `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, "Halt table", line 247 (also `refs/retry.md`, lines 14 and 127). The worker's side is `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "Ruling halt:", line 28.
-- What is asked: when a task still fails its review after the allowed repairs, the run halts and prints its three ways on: `fix`, `ruling` or `resume`. A ruling is the person's recorded acceptance of the task as it stands.
+- Command: `/sc:implement`. The prompt that `/sc:issue` writes for a worker says how the worker passes the stop on.
+- File and step: `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, "Halt table", line 247. The worker's side is `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the paragraph that starts "Ruling halt:", line 28.
+- What is asked: for a terminal halt the table names three ways on: `fix`, `ruling` or `resume` (line 247). What counts as a ruling is in line 254 and is not repeated here.
 - Kind of answer: something only the owner may settle.
 - Gain: Decide could weigh the open findings and say which of the three ways on fits.
-- Cost: line 34 of the watch file (entry P-49) keeps a ruling with the person, so only the choice between fix and resume could ever follow a Decide answer.
-- Decide setting: the deeper runs of issue 1720, because the halt comes after several reviews by the session's own helpers.
+- Cost: line 34 of the watch file (entry P-49) keeps a ruling with the person, so on that choice Decide can only advise.
+- Decide setting: the deeper runs of issue 1720.
 
 ### P-61: confirm that an interrupted archive run has stopped
 
-- Command: `/sc:implement`. The crash recovery skill of entry P-51 points to the same stop.
-- File and step: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, "Recovery (explicit, never automatic)", line 86 (also `scripts/archive_workspace.py`, line 297, and `src/superclaude/skills/sc-crash-recovery/refs/pipelines.md`, line 35).
-- What is asked: a marker left by an interrupted move of a finished plan folder "always stops". It is cleared "Only after the operator confirms the original run has stopped".
-- Kind of answer: a matter of fact (whether the earlier run is still alive).
+- Command: `/sc:implement`. The skill of entry P-51 points to the same stop.
+- File and step: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, "Recovery (explicit, never automatic)", line 86 (also `src/superclaude/skills/sc-crash-recovery/refs/pipelines.md`, line 35).
+- What is asked: an existing marker of an archive run "always stops"; the way to clear it starts "Only after the operator confirms the original run has stopped" (line 86).
+- Kind of answer: a matter of fact (whether the earlier run has stopped).
 - Gain: Decide could look for a live process and for recent writes and report what it sees.
-- Cost: a wrong "stopped" lets two runs move the same folder, which can lose files.
+- Cost: a wrong "stopped" removes the guard while the earlier run may still be working.
 - Decide setting: the basic setting, as advice only.
 
 ### P-62: the open blockers when the plan check refuses a push
 
 - Command: `/sc:issue` (the prompt it writes for a worker).
-- File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, the numbered step 5 that checks the plan packages, line 54.
-- What is asked: the step exists when the claim was made with `--submit` (line 48). Before a push a script checks the plan packages the branch touches. When it refuses, the worker does not push and ends its final message "with a `DECISION NEEDED:` line that names the open blocker ids" and the commit it stopped at.
-- Kind of answer: something only the owner may settle (repair the plan, or accept it as it stands).
+- File and step: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, step 5 of the block for `--submit`, line 54.
+- What is asked: in the block for a claim made with `--submit` (line 48), step 5 runs a check of "the plan packages this branch touches"; "If it exits 1, do not push", and the worker is to end its final message "with a `DECISION NEEDED:` line that names the open blocker ids" (line 54).
+- Kind of answer: something only the owner may settle (what to do about the open blockers).
 - Gain: Decide could read the open findings and say whether each still holds.
-- Cost: the check exists to stop unreviewed plans from being published, so a Decide answer must not open it.
+- Cost: a Decide answer must not open a push that the check refused.
 - Decide setting: the deeper runs of issue 1720.
 
 ### P-63: the owner's answer to the trial report of an outside scoring model
 
-- Command: `/sc:issue` (a trial that runs beside its check for duplicate issues).
+- Command: `/sc:issue` (a trial script in its skill folder).
 - File and step: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `report_text`, line 834.
-- What is asked: the trial report on Jev, an outside model that scores issues beside the duplicate check, tells its reader what each answer does ("yes, no, or change and retest") and says: "The owner alone decides".
+- What is asked: the report of a trial of "an outside scoring model, Jev" (line 831) names the answers "yes, no, or change and retest" and says "The owner alone decides" (line 834).
 - Kind of answer: something only the owner may settle.
 - Gain: small. Decide could check the report's numbers before the owner reads it.
-- Cost: one model run for a report that is written once.
+- Cost: one model run per report.
 - Decide setting: the basic setting, as advice only.
 
-Entries P-64 to P-72 are steps that show a person a set of options or open decisions without waiting for a typed answer.
-
 ### P-64: the clean-up lines a person may choose from
 
-- Command: `/sc:git` (its `branch cleanup` step).
+- Command: `/sc:git` (the `cleanup` step of its branch file).
 - File and step: `src/superclaude/skills/sc-git-protocol/refs/branch.md`, "cleanup", line 36 (the table follows on lines 38 to 43).
-- What is asked: when the checkout has the clean-up script (line 35), the step prints four lines of `/sc:worktrees` (list, archive, retire and prune), each with what it does, and stops: "The person chooses and types the line". The step types none of them itself.
+- What is asked: when the checkout has the clean-up script (lines 34 and 35), the step is to "print this route and stop. The person chooses and types the line; this command types none of them" (line 36). The route is a table of four `/sc:worktrees` lines, each with what it does (lines 40 to 43).
 - Kind of answer: a choice between stated options.
-- Gain: Decide could check which working copies are merged and recommend one of the four lines.
-- Cost: one model run; two of the lines remove working copies. Typing such a line with `--apply` is itself the person's consent, and no second question follows; the separate yes of entry P-30 is for the case where the coordinator runs the removal (`src/superclaude/commands/worktrees.md`, line 42).
+- Gain: Decide could recommend one of the four lines.
+- Cost: one model run; two of the lines remove worktrees (lines 42 and 43).
 - Decide setting: the basic setting, as advice only.
 
 ### P-65: the work found after a crash and the next commands to choose from
 
 - Command: none (the skill of entry P-51).
-- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 4: Synthesize the report (sequential)", line 91 (also lines 19 and 95, and `refs/report-template.md`, line 71).
-- What is asked: the report lists the pieces of work it found ("The user picks where to focus", line 19) and ends with numbered commands for going on, each marked as safe or as one to read first; "the user decides what to fire" (line 95). The skill runs none of them by itself. When the person then names one, it runs with the normal approval (line 97).
+- File and step: `src/superclaude/skills/sc-crash-recovery/SKILL.md`, "Step 4: Synthesize the report (sequential)", line 91 (also lines 19 and 95).
+- What is asked: the report is to end with a block of "Suggested next actions": "numbered, copy-pasteable shell commands", each marked `SAFE` or `REVIEW` (line 91). "The user picks where to focus" (line 19), and "the user decides what to fire" (line 95). The skill is not to run the commands itself (line 95); line 97 says what happens when the person names one.
 - Kind of answer: a choice between stated options.
-- Gain: high. After a crash the person faces several pieces of work at once, and a recommended order with reasons would save the most time here.
-- Cost: one model run per report; a command marked for review changes state, so a recommendation must never run it.
+- Gain: high. A recommended order with reasons could save the person time after a crash.
+- Cost: one model run per report; a recommendation must never run a command marked `REVIEW`.
 - Decide setting: the basic setting, as advice only.
 
 ### P-66: design or implement next, after a brainstorm
 
 - Command: `/sc:brainstorm`.
-- File and step: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, the section on the hand-over at the end of a run (its heading starts "Wave 4"), line 329 (also `refs/handoff-routing.md`, line 155).
-- What is asked: with no hand-over chosen, the run prints its results and suggests two next commands for the person to choose between: `/sc:design` on the written proposal, or `/sc:implement` "for direct execution". Then it exits.
+- File and step: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, the section on the hand-over at the end of a run (its heading starts "Wave 4"), line 329.
+- What is asked: for the hand-over value `none`, the default, the last wave is to "Suggest text-only next steps": `/sc:design` on the merged requirements file, "or /sc:implement for direct execution"; then "Exit" (line 329).
 - Kind of answer: a choice between stated options.
-- Gain: Decide could judge from the proposal whether it is small enough to implement directly.
-- Cost: one model run at the end of a run that already used many.
+- Gain: Decide could judge from the requirements whether they are small enough to implement directly.
+- Cost: one model run.
 - Decide setting: the basic setting.
 
 ### P-67: choose another hand-over when a removed one is asked for
 
 - Command: `/sc:brainstorm`.
 - File and step: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, "5. Error Handling Matrix", line 402.
-- What is asked: the hand-over value `task` was removed. A run that is given it stops, and the "User must choose `design` or `none`" and start the command again.
+- What is asked: for the removed hand-over value `task` the matrix says `STOP` and "User must choose `design` or `none`" (line 402).
 - Kind of answer: a choice between stated options.
-- Gain: none. The person types the command again with the value they want.
-- Cost: one model run for a typing matter.
+- Gain: none. The person knows which value they want.
+- Cost: one model run for a choice of two values.
 - Decide setting: the quick mode of issue 1140, if any.
 
 ### P-68: the decisions an issue summary leaves open
 
-- Command: `/sc:issue` (with `--claim`, it writes a summary of the claimed issue for the person and for the worker).
+- Command: `/sc:issue` (the template of its issue summary).
 - File and step: `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`, "In plain words", line 17.
-- What is asked: the summary's opening section has "one line per decision the summary leaves open, saying what each answer would do", or a line saying that nothing is open.
-- Kind of answer: all three kinds occur, one per open decision.
-- Gain: high. These are the decisions a person meets first when work on an issue starts, and a recommendation beside each one could be written when the summary is.
-- Cost: one run per open decision at every claim.
-- Decide setting: the basic setting for questions of fact and stated choices; decisions that only the owner may settle gain nothing.
+- What is asked: the summary's opening section has "one line per decision the summary leaves open, saying what each answer would do", or a line saying that none is open (line 17).
+- Kind of answer: all three kinds may occur, one per open decision.
+- Gain: high. A recommendation beside each open decision could be written when the summary is.
+- Cost: one run per open decision.
+- Decide setting: the basic setting.
 
 ### P-69: the ways on when a session of that name is already running
 
 - Command: none. The message is printed by the launcher script of the session tool of entry P-35.
 - File and step: `src/superclaude/skills/ccsession-tag/ccsession-orca`, the check that refuses a second live copy, line 226 (the message starts on line 225). The guide describes it (`src/superclaude/skills/ccsession-tag/README.md`, "The Coordinator folder: COORD-<RepoName>", lines 563 to 566).
-- What is asked: a launch in a folder named `Coordinator`, with no name and no resume option, uses the name `COORD-<RepoName>` (guide line 469), but only when the repository has a network `origin` address; without one the rule is skipped and no such check runs (guide lines 549 to 551, launcher lines 205 to 207). When the check finds a session of that name running, the launcher starts no second copy and prints three ways on: go to that terminal, end the old process if it is stale and start again, or use another name. It then exits (line 227) without reading an answer. A list of running sessions that cannot be read does not block the launch (lines 219 and 220).
+- What is asked: the launcher can give a launch in a folder named `Coordinator` a fixed name. Its own comment lists the cases in which it does (lines 198 to 207), and they are not repeated here. When a session of that name is found running, the launcher starts no second copy and prints three ways on: go to that terminal, end the old process if it is stale and start again, or use another name (lines 225 and 226). It then exits (line 227) without reading an answer.
 - Kind of answer: a choice between stated options.
-- Gain: small. Decide could check whether the old process is stale and say so.
+- Gain: small. Decide could check whether the old process is stale.
 - Cost: a wrong "stale" that is followed ends a live session.
 - Decide setting: the basic setting, as advice only.
 
 ### P-70: how to keep saved sessions longer
 
-- Command: none. The line is printed by the session tool of entry P-35 after its lists of sessions (`src/superclaude/skills/ccsession-tag/ccsession`, line 2442).
+- Command: none. The line comes from the session tool of entry P-35 (`src/superclaude/skills/ccsession-tag/ccsession`, function `retention_warning`, lines 2178 to 2190).
 - File and step: `src/superclaude/skills/ccsession-tag/retention.py`, function `check`, line 150.
-- What is asked: when Claude Code would delete saved sessions sooner than the tool's minimum and no setting for it is in place, the tool prints one line that offers two ways to change that: run the tool's installer, or add the setting to the settings file by hand. It does not wait. When the setting exists and is too low, or a managed settings file sets it, the line gives one piece of advice (lines 135 to 137 and 144), and when the value is long enough or cannot be read the tool prints no such line (lines 153 and 154).
+- What is asked: for the case "not set, so Claude Code's default applies" (line 148) the function builds a line of advice with two ways: run the tool's installer, or add the setting to the settings file (lines 150 and 151). The other cases, and when no line is returned, are in the same function (lines 123 to 159) and are not repeated here. The tool prints the returned line and reads no answer (`ccsession`, lines 2188 to 2190).
 - Kind of answer: a choice between stated options.
-- Gain: none. Both ways lead to the same setting.
+- Gain: none. Both ways aim at the same value.
 - Cost: one model run for a line of settings.
 - Decide setting: the quick mode of issue 1140, if any.
 
 ### P-71: the flags of a new issue that the person may change
 
-- Command: `/sc:issue` (with `--create`, which files a new issue).
+- Command: `/sc:issue` (the record of the flags that its `--create` path writes).
 - File and step: `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`, "In plain words", line 9. The step that writes the record is `src/superclaude/skills/sc-issue-protocol/refs/create.md`, the section on settling the flags (its heading starts "Wave 2"), line 71.
-- What is asked: the record of the chosen flags (mode, type, issue type and complexity) has "one line per flag the person may change, saying what changing it would do". The run does not wait: the issue is filed with the person's flags when the person gave them, else with the worker's choice (`refs/create.md`, line 71).
+- What is asked: the record of the flags has "one line per flag the person may change, saying what changing it would do", or a line saying that the flags are settled (line 9). How the issue is filed is in `refs/create.md`, line 71.
 - Kind of answer: a choice between stated options (keep or change each flag).
-- Gain: small. Decide could check the worker's choice of flags against the issue text.
+- Gain: small. Decide could check the chosen flags against the issue text.
 - Cost: one model run per new issue.
 - Decide setting: the quick mode of issue 1140, if any.
 
 ### P-72: the other approaches listed in a new feature issue
 
-- Command: `/sc:issue` (with `--create`, for a feature issue written from this template).
+- Command: `/sc:issue` (a template of a feature issue).
 - File and step: `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md`, "Alternatives Considered", line 57.
-- What is asked: the section of the issue body lists other approaches, "each with one reason for and one against", names the recommended one and says that the pick is "a suggestion, not a decision"; it may instead read "Not known yet". The run does not wait for a choice.
+- What is asked: the section is to hold "Other approaches, each with one reason for and one against", to say which one is recommended and "that the pick is a suggestion, not a decision", or to read "Not known yet" (line 57).
 - Kind of answer: a choice between stated options.
 - Gain: Decide could test the suggested pick against the reasons listed for the others.
-- Cost: one model run per such issue, before the design work weighs the approaches again.
+- Cost: one model run per such issue.
 - Decide setting: the basic setting.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:641 anchor=src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:16 chk=n,y,n,n family=claim-overstated fix=Say that questions of fact are looked up and answered by the coordinator with a cited source, without a Decide run; only the kinds the rules name stay with the person. first=A1 origin=new: Entry P-49 (a worker's question shown to the person) says some questions get a Decide call and "the others stay with the person". Line 16 of the watch file says that for a question of fact the coordinator looks the answer up and replies itself.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:651 anchor=src/superclaude/cli/asks/decide_commands.py:1077 chk=n,y,n,n family=claim-overstated fix=Say it prints the Decide answers already sent that the owner has not yet seen, then under a separate heading any that were routed but not sent. first=A1 origin=new: Entry P-50 (showing the outstanding decisions) says the coordinator then prints "the Decide answers that were prepared and not yet sent". The command mainly lists answers that were sent (lines 1077-1080); unsent ones are only an extra section under their own heading.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:501 anchor=src/superclaude/skills/ccsession-tag/session_keep.py:1089 chk=n,y,n,n family=claim-overstated fix=Add that with the `--yes` flag it deletes without asking, and that without a terminal and without that flag it deletes nothing. first=A1 origin=new: Entry P-35 (typed number before saved sessions are deleted) says "before the clean-up deletes anything it prints what will go and asks". With `--yes`, line 1089 returns go-ahead with no question.
F1.4 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:335 anchor="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give this row an entry, and add its id to the sc-git-protocol coverage row. covers=An asking place is a step that does one of two things first=A1 origin=new: the second is putting a set of decisions to the user: `src/superclaude/skills/sc-git-protocol/refs/branch.md:36` prints a table of four cleanup commands and says "The person chooses and types the line". It was ruled out partly because "nothing waits", which the definition says does not matter.
F1.5 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md:324 anchor="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give the crash-recovery "suggested next actions" rows (SKILL.md 91 and 95, and report-template.md 71) one entry and add its id to the coverage row; recheck the other rows ruled out with the same reason. covers=whether or not the text words a question or says to wait first=A1 origin=new: `src/superclaude/skills/sc-crash-recovery/SKILL.md:91-95` prints a numbered list of next commands and says "the user decides what to fire". It was ruled out because "nothing is asked and nothing waits".
F2.1 sev=blocking trigger=B4 ac=scope at=docs/designs/decide-call-sites.md:833 anchor="the file nowhere says \"No answer needed\"" chk=n,n,n,y family=banned-phrase fix=Reword the new entry about issue summaries so it does not quote the template's phrase, for example "or a line saying that nothing is open". covers="and the file nowhere says \"No answer needed\"" first=A2 origin=fix-induced: The new entry P-68 (the decisions an issue summary leaves open) quotes "No answer needed." The plan forbids that phrase anywhere in the file (plan line 47), and the final checks repeat the ban (plan line 142).
F2.2 sev=blocking trigger=B4 ac=scope at=PKG/artifacts/places-ledger.md:104 anchor="whether or not the text words a question or says to wait" chk=n,n,n,y family=ruled-out-against-definition fix=Give the session launcher's "already running" message (`ccsession-orca` line 226) and the guide line describing it (ledger line 96) one entry, and add its id to that folder's coverage row. covers="it shows a person two or more open decisions, options or findings to choose among, approve or rule on, whether or not the text words a question or says to wait" first=A2 origin=late: The message gives the person a choice: go to the other terminal, end the stale process and start again, or use another name. It was ruled out because "no answer is read", which the plan's definition says does not matter.
F2.3 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:741 anchor=src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:86 chk=n,y,n,n family=claim-overstated fix=Say that `abandon` (give up the commit attempt) is offered whenever the check itself succeeds, and that a refused check offers no choice. first=A2 origin=late: The entry about a stopped commit step (P-59) says `abandon` is offered "always". The source says a refused check "offers nothing".
F3.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:511 anchor=src/superclaude/skills/ccsession-tag/ccsession-orca:206 chk=n,y,n,n family=claim-overstated fix=Say that a launch in a `Coordinator` folder skips the question only when the repository has a network `origin` address (guide lines 549 to 551), and add the same condition to the matching sentence at line 843. first=A3 origin=new: The entry about naming a new session (P-36) says flatly that "A launch in a folder named `Coordinator` is not asked". When the repository has no network `origin` address, the launcher skips the Coordinator rule and asks as usual. The entry about an already-running session (P-69) leaves out the same condition.
F3.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:651 anchor=src/superclaude/cli/asks/decide_commands.py:1025 chk=n,y,n,n family=claim-incomplete fix=Say it prints every sent answer whose question is still open, however old, plus answers recorded since the previous report, and then under their own heading the routed answers with no recorded send. first=A3 origin=new: The entry about showing the outstanding decisions (P-50) describes the sent answers as only "the answers sent since the previous report to the owner". The command also prints every older sent answer whose question is still open. This wording is new in this attempt.
F4.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:853 anchor=src/superclaude/skills/ccsession-tag/retention.py:93 chk=n,y,n,n family=claim-overstated fix=Say no line is printed when the value is long enough or is not a whole number, and that a missing, unreadable or damaged settings file counts as "not set", so the two-way line is printed first=A3 origin=late: The entry on keeping saved sessions longer (P-70) says that when the value "cannot be read the tool prints no such line". That is wrong for a settings file that cannot be read or parsed. The tool then assumes Claude Code's default of 30 days and prints the line (retention.py lines 146-159). I confirmed this by running the check on an empty input file with managed settings pointed at a missing folder.
F4.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:843 anchor=src/superclaude/skills/ccsession-tag/ccsession-orca:209 chk=n,y,n,n family=claim-overstated fix=Add that the name is also not used in print mode, with a chosen --session-id, with CCSESSION_AUTOSTART=0, or on a launch that starts no session (guide lines 483 to 486) first=A3 origin=late: The entry on an already running session (P-69) says a launch in a `Coordinator` folder with no name and no resume option uses the name `COORD-<RepoName>`, limited only by the repository address. The launcher also skips that name in the other cases listed in the fix.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:398, docs/designs/decide-call-sites.md:495, docs/designs/decide-call-sites.md:501, docs/designs/decide-call-sites.md:511, docs/designs/decide-call-sites.md:521, docs/designs/decide-call-sites.md:531, docs/designs/decide-call-sites.md:541, docs/designs/decide-call-sites.md:551, docs/designs/decide-call-sites.md:561, docs/designs/decide-call-sites.md:571, docs/designs/decide-call-sites.md:581, docs/designs/decide-call-sites.md:591, docs/designs/decide-call-sites.md:601, docs/designs/decide-call-sites.md:611, docs/designs/decide-call-sites.md:621, docs/designs/decide-call-sites.md:631, docs/designs/decide-call-sites.md:641, docs/designs/decide-call-sites.md:651, docs/designs/decide-call-sites.md:661, docs/designs/decide-call-sites.md:671, docs/designs/decide-call-sites.md:681, docs/designs/decide-call-sites.md:691, docs/designs/decide-call-sites.md:701, docs/designs/decide-call-sites.md:711, docs/designs/decide-call-sites.md:721, docs/designs/decide-call-sites.md:731, docs/designs/decide-call-sites.md:741, docs/designs/decide-call-sites.md:751, docs/designs/decide-call-sites.md:761, docs/designs/decide-call-sites.md:771, docs/designs/decide-call-sites.md:781, docs/designs/decide-call-sites.md:791, docs/designs/decide-call-sites.md:801, docs/designs/decide-call-sites.md:811, docs/designs/decide-call-sites.md:821, docs/designs/decide-call-sites.md:831, docs/designs/decide-call-sites.md:841, docs/designs/decide-call-sites.md:851, docs/designs/decide-call-sites.md:861, docs/designs/decide-call-sites.md:871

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
