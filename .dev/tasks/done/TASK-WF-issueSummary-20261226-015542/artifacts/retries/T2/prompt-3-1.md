6312313440d81af44c22254c74f6d3d20f3a5fcf
Review one task for spec compliance.

Task brief: Task 2 (id T2) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 54 to 72; Read them. The AC ids T2.AC1 to T2.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 67 to 72), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 6312313440d81af44c22254c74f6d3d20f3a5fcf
Diff against the start snapshot: The saved output of 'git diff 6312313440d81af44c22254c74f6d3d20f3a5fcf ba196bd41c4a23956967c67603742b63eb577daf' (start snapshot against the tree under review) for the touched files is the file /tmp/ic919/diff-T2-3.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added the sections '## Coverage: command files' and '## Asking places in command files'); and in .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md, t2-read-b01.md, t2-read-b02.md, t2-read-b03.md, t2-places.tsv, t2-dispositions.tsv, read-check.py, set-dispositions.py, t2-dispositions-r1.tsv, t2-dispositions-r2.tsv. You may Read the current files at those paths. No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files).
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index e77a8a78d..6f906a0ba 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -20,8 +20,8 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/commands/brainstorm.md | 155 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
 | src/superclaude/commands/brainstorm.md | 178 | helper | P-6 |
 | src/superclaude/commands/business-panel.md | 129 | user approval | ruled out: a rule about what the command will not do (act on decisions without approval); the stop of this file is its question-driven mode, entry P-32 |
-| src/superclaude/commands/cleanup.md | 22 | --interactive | ruled out: the usage line that only lists the flag; the file does not say what the flag asks, and its approval stop is entry P-7 |
-| src/superclaude/commands/cleanup.md | 86 | --interactive | ruled out: a usage example that only shows the flag; the file does not say what the flag asks |
+| src/superclaude/commands/cleanup.md | 22 | --interactive | ruled out: the usage line that only lists the flag; what the flag adds is described in entry P-7 |
+| src/superclaude/commands/cleanup.md | 86 | --interactive | ruled out: a usage example that only shows the flag; what the flag adds is described in entry P-7 |
 | src/superclaude/commands/cleanup.md | 105 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
 | src/superclaude/commands/cleanup.md | 133 | helper | P-7 |
 | src/superclaude/commands/cleanup.md | 142 | prompt user; helper | P-7 |
@@ -43,7 +43,7 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/commands/iteration-plan.md | 50 | DECISION NEEDED | P-14 |
 | src/superclaude/commands/iteration-plan.md | 57 | DECISION NEEDED; helper | P-14 |
 | src/superclaude/commands/iteration-plan.md | 58 | helper | P-13 |
-| src/superclaude/commands/pr-submit.md | 58 | y/n | P-34 |
+| src/superclaude/commands/pr-submit.md | 58 | y/n | P-33 |
 | src/superclaude/commands/recommend.md | 48 | helper | P-15 |
 | src/superclaude/commands/reflect.md | 208 | yes / no | ruled out: an example inside a code block; the offer it shows is entry P-16 (line 302) |
 | src/superclaude/commands/reflect.md | 223 | yes / no | ruled out: an example inside a code block; the offer it shows is entry P-16 (line 302) |
@@ -248,4 +248,7 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | 124 | DECISION NEEDED |  |
 | src/superclaude/commands/research.md | 124 | review of Task 2 | P-31 |
 | src/superclaude/commands/business-panel.md | 67 | review of Task 2 | P-32 |
-| src/superclaude/commands/explain.md | 104 | review of Task 2 | P-33 |
+| src/superclaude/commands/explain.md | 104 | review of Task 2 | ruled out: a rule that refuses the interactive format when no person is present; neither this line nor any other line of the file shows a question or a set of decisions |
+| src/superclaude/core/RESEARCH_CONFIG.md | 19 | review of Task 2 | P-31 |
+| src/superclaude/core/RESEARCH_CONFIG.md | 20 | review of Task 2 | P-31 |
+| src/superclaude/modes/MODE_Business_Panel.md | 99 | review of Task 2 | P-32 |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r2.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r2.tsv
new file mode 100644
index 000000000..68d2e6756
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r2.tsv
@@ -0,0 +1,7 @@
+src/superclaude/commands/explain.md	104	ruled out: a rule that refuses the interactive format when no person is present; neither this line nor any other line of the file shows a question or a set of decisions
+src/superclaude/commands/pr-submit.md	58	P-33
+src/superclaude/core/RESEARCH_CONFIG.md	19	P-31	review of Task 2
+src/superclaude/core/RESEARCH_CONFIG.md	20	P-31	review of Task 2
+src/superclaude/modes/MODE_Business_Panel.md	99	P-32	review of Task 2
+src/superclaude/commands/cleanup.md	22	ruled out: the usage line that only lists the flag; what the flag adds is described in entry P-7
+src/superclaude/commands/cleanup.md	86	ruled out: a usage example that only shows the flag; what the flag adds is described in entry P-7
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 85e72bbdc..9a94001f8 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -50,10 +50,9 @@ Risks: This list could be read as permission to call Decide everywhere. It is no
 Among the commands and skills, one step calls Decide today: the coordinator's watch step, in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. The call is on line 27, which tells a helper agent to "run `/sc:decide` on the printed `request.json` through the Skill tool" for a question from a worker session (a separate Claude session doing one piece of work). Not every such question gets a call. That file sets the conditions, from line 12 on, and they are not summarised here.
 
 The rule that says which questions a Decide answer may be sent for is in `src/superclaude/core/WORKER-CONTRACT.md`, line 166 (the paragraph that starts "Decide on a relayed Dispatch question"; a Dispatch question is one that a worker sends to the coordinator through Orca, the tool that starts and messages the worker sessions). It says a Decide answer is "a recommendation, not a settlement of the ask", and that a ruling, a plan approval, a permission prompt, a merge, a push or another outward action stays with the person.
-
 ## Coverage: command files
 
-One row per command file. "Asks itself" lists the entries of the next section whose asking place is written in the command file itself. "Hands over to" names the skill folder the command file activates; the asking places of the skills are listed in their own section. A command file that hands over to a skill can still have entries of its own.
+One row per command file. "Asks itself" lists the entries of the next section that belong to the command; each entry names the file and line where its question is written. "Hands over to" names the skill folder the command file activates; the asking places of the skills are listed in their own section. A command file that hands over to a skill can still have entries of its own.
 
 | Command file | Asks itself | Hands over to |
 |---|---|---|
@@ -71,7 +70,7 @@ One row per command file. "Asks itself" lists the entries of the next section wh
 | `src/superclaude/commands/decide.md` | never asks the user anything | `src/superclaude/skills/sc-decide-protocol` |
 | `src/superclaude/commands/design.md` | never asks the user anything | nothing |
 | `src/superclaude/commands/document.md` | never asks the user anything | nothing |
-| `src/superclaude/commands/explain.md` | P-33 | nothing |
+| `src/superclaude/commands/explain.md` | never asks the user anything | nothing |
 | `src/superclaude/commands/git.md` | never asks the user anything | `src/superclaude/skills/sc-git-protocol` |
 | `src/superclaude/commands/graph.md` | never asks the user anything | `src/superclaude/skills/sc-graph-protocol` |
 | `src/superclaude/commands/handoff.md` | never asks the user anything | `src/superclaude/skills/sc-handoff-protocol` |
@@ -84,7 +83,7 @@ One row per command file. "Asks itself" lists the entries of the next section wh
 | `src/superclaude/commands/iteration-plan.md` | P-13, P-14 | `src/superclaude/skills/sc-iteration-plan-protocol` |
 | `src/superclaude/commands/pm.md` | never asks the user anything | `src/superclaude/skills/sc-pm-protocol` |
 | `src/superclaude/commands/post-release.md` | never asks the user anything | `src/superclaude/skills/sc-post-release-protocol` |
-| `src/superclaude/commands/pr-submit.md` | P-34 | `src/superclaude/skills/sc-pr-submit-protocol` |
+| `src/superclaude/commands/pr-submit.md` | P-33 | `src/superclaude/skills/sc-pr-submit-protocol` |
 | `src/superclaude/commands/recommend.md` | P-15 | `src/superclaude/skills/sc-recommend` |
 | `src/superclaude/commands/reflect.md` | P-16 | `src/superclaude/skills/sc-reflect-protocol` |
 | `src/superclaude/commands/release-pipeline.md` | never asks the user anything | `src/superclaude/skills/sc-release-pipeline-protocol` |
@@ -104,6 +103,8 @@ One row per command file. "Asks itself" lists the entries of the next section wh
 | `src/superclaude/commands/workflow.md` | never asks the user anything | `src/superclaude/skills/sc-workflow-protocol` |
 | `src/superclaude/commands/worktrees.md` | P-30 | nothing |
 
+`/sc:explain` has an interactive format (`src/superclaude/commands/explain.md`, line 22), and the worker rules list it among the flags that "exist to involve a person" (`src/superclaude/core/WORKER-CONTRACT.md`, line 14). It has no entry because no line of the command file shows a question or a set of decisions.
+
 ## Asking places in command files
 
 Each entry is one stop. Its fields are: the command; the file and the step (the heading the line sits under, and the line number); what is asked; the kind of answer (a matter of fact, a choice between stated options, or something only the owner may settle); what a Decide call would gain; what it would cost; and the Decide setting it needs. Three settings are named. The basic setting is the single-model setting that runs today. The deeper runs are the multi-model settings that issue 1720 is to switch back on. The quick mode is the short, cheap run asked for in issue 1140 (a request for a quick Decide mode, still open); it does not run today either.
@@ -174,7 +175,7 @@ Several command files state a stop that the skill they hand over to carries out.
 
 - Command: `/sc:cleanup`, which removes dead code and unused files.
 - File and step: `src/superclaude/commands/cleanup.md`, "AUTO-FIX VS APPROVAL-REQUIRED", lines 142 to 144 (also line 133).
-- What is asked: the person is prompted before code is removed that has any usage path, affects a public interface, or that the session is unsure about.
+- What is asked: the person is prompted before code is removed that has any usage path, affects a public interface, or that the session is unsure about. With the flag `--interactive` the command also "asks before complex changes" (`src/superclaude/core/HOW-WE-WORK.md`, line 163).
 - Kind of answer: a choice between stated options (remove or keep), resting on facts in the code.
 - Gain: high. Whether code is still used can be checked in the repository, so Decide could bring evidence with its recommendation.
 - Cost: a wrong recommendation that is followed deletes code that is in use.
@@ -410,13 +411,11 @@ Several command files state a stop that the skill they hand over to carries out.
 - Cost: removal cannot be undone, so a recommendation must never count as the yes.
 - Decide setting: the basic setting, as advice only.
 
-The next four entries were added after an independent review of this section. In each, the command file names the stop only through a flag or a mode that it refuses when no person is present, so the entry cites that line.
-
 ### P-31: clarifying questions and plan confirmation of a research run
 
 - Command: `/sc:research`, a web research run.
-- File and step: `src/superclaude/commands/research.md`, "Unattended mode", line 124 (the flag is on line 25).
-- What is asked: line 124 says "Only `--strategy planning` runs without clarification". With `--strategy intent` the run first asks the person clarifying questions, and with `--strategy unified` it shows its plan and waits for a confirmation (`src/superclaude/core/RESEARCH_CONFIG.md`, lines 19 and 20).
+- File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", lines 19 and 20. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
+- What is asked: with the intent strategy the run puts up to 3 clarifying questions to the person before it starts (line 19: `clarification: true, max_questions: 3, execution: after_clarification`). With the unified strategy it shows its plan and starts only after a confirmation (line 20: `plan_presentation: true, execution: after_confirmation`). The settings name unified as the default (line 7: `planning_strategy: unified`); the command file says the strategy is selected by complexity (`src/superclaude/commands/research.md`, line 40).
 - Kind of answer: a matter of fact that only the person knows (what they want to learn), and for the plan a choice between stated options (go or change).
 - Gain: small. The questions exist to collect the person's intent; for the plan, a check that it covers the question could help.
 - Cost: a guessed intent sends a long research run after the wrong question.
@@ -425,29 +424,19 @@ The next four entries were added after an independent review of this section. In
 ### P-32: the question-driven mode of the business panel
 
 - Command: `/sc:business-panel`, a discussion of a business document by a panel of expert roles.
-- File and step: `src/superclaude/commands/business-panel.md`, "Mode Commands", line 67 (also lines 44 and 103).
-- What is asked: `--mode socratic` runs a "Question-driven exploration": the panel puts questions to the person. The command file does not say in so many words that it waits for the answers; line 103 refuses the mode when no person is present, and the worker rules (`src/superclaude/core/WORKER-CONTRACT.md`, line 14) list it among the flags that "exist to involve a person".
+- File and step: `src/superclaude/modes/MODE_Business_Panel.md`, "Phase 3: SOCRATIC INQUIRY (Question-Driven Exploration)", line 99 (also lines 106 to 110 and 309). The command lists the mode at `src/superclaude/commands/business-panel.md`, line 67.
+- What is asked: in this mode the panel must "Present questions for user reflection and response" (line 99). The example output shows such a question, "Before concluding innovation, what job is it hired to do?" (line 107), and the output template holds the line "[Await user responses]" (line 309).
 - Kind of answer: a matter of fact that only the person knows (their own thinking about the business).
 - Gain: none. The mode exists to make the person think; an answer from a model defeats it.
 - Cost: a model answering teaching questions for the person.
 - Decide setting: none is suitable.
 
-### P-33: the interactive format of an explanation
-
-- Command: `/sc:explain`, which explains code or a concept.
-- File and step: `src/superclaude/commands/explain.md`, "Unattended mode", line 104 (the flag is on line 22).
-- What is asked: `--format interactive` turns the explanation into an exchange with the person (line 62: "interactive exploration"). The file does not list the questions; line 104 refuses the format when no person is present, and the worker rules (`src/superclaude/core/WORKER-CONTRACT.md`, line 14) list it among the flags that "exist to involve a person".
-- Kind of answer: a matter of fact that only the person knows (what they want explained next).
-- Gain: none. The exchange is the product.
-- Cost: a model answering for the learner.
-- Decide setting: none is suitable.
-
-### P-34: "fix these?" after the reviews of a pull request
+### P-33: "fix these?" after the reviews of a pull request
 
 - Command: `/sc:pr-submit`, which opens a pull request and handles the automatic reviewers' findings.
-- File and step: `src/superclaude/commands/pr-submit.md`, "Options", line 58 (also line 36).
-- What is asked: line 58 names the question "fix these? y/n", which a run that only proposes fixes (`--monitor 1`, line 36: "propose (no edits)") puts to the person after it has verified the findings. The command file names the question only where it says when it is replaced; the step itself is in the skill.
+- File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Wave / Phase Structure (refs are LAZY-loaded per wave, never pre-loaded)", the Wave 4 bullet, line 359. The command file names the same question at `src/superclaude/commands/pr-submit.md`, line 58, where it says what a frozen-head run does in its place.
+- What is asked: at `--monitor 1`, once the findings are verified, the run must `PROPOSE "fix these? y/n" and apply NO edits`.
 - Kind of answer: a choice between stated options (yes or no).
-- Gain: high. The findings are already verified and graded, so a recommendation can carry that evidence, and the stop comes on every such run.
-- Cost: a yes leads to edits and, at the higher levels, a push; the higher levels already fix without asking, so the gain is limited to runs a person chose to keep in hand.
+- Gain: high. The findings are already verified, so a recommendation can carry that evidence.
+- Cost: one model run per such stop. The levels above 1 apply fixes without this question, so the gain is limited to runs a person chose to keep in hand.
 - Decide setting: the basic setting.
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:95 anchor=src/superclaude/commands/research.md:124 chk=n,y,n,n family=missed-asking-place fix=Add a ledger row and an entry for the research command's clarifying questions and plan confirmation, and change its coverage row first=A1 origin=new: The list says `/sc:research` "never asks the user anything". The command file says only the planning-only strategy runs without clarification, so its other two strategies do ask. `src/superclaude/core/RESEARCH_CONFIG.md:19-20` shows up to 3 questions for one and a plan to confirm for the other.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:65 anchor=src/superclaude/core/WORKER-CONTRACT.md:14 chk=n,y,n,n family=missed-asking-place fix=Add a ledger row and an entry for the business panel's question-driven (Socratic) mode and change its coverage row; check `explain.md`'s interactive format the same way first=A1 origin=new: The list says `/sc:business-panel` "never asks the user anything". The worker rules name its Socratic mode as one of the flags that "exist to involve a person", and `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md:39` describes "progressive questioning based on user responses".
F1.3 sev=blocking trigger=B1 ac=T2.AC5 at=docs/designs/decide-call-sites.md:248 anchor="Every entry has all the fields listed in Constraints" chk=y,n,n,n family=missing-field fix=State one of the three kinds of answer for entry P-14 (the waits of an iteration planning run), or split it into one entry per wait and leave out the approval wait already entered as P-13 first=A1 origin=new: The kind-of-answer field reads "depends on the wait; the skill's entries say which". That names none of the three kinds and points to entries that are not in the file. The entry also covers every wait, including the approval wait that P-13 (the approval brief) already lists (`src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md:8`).
F1.4 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:325 anchor=src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:3 chk=n,y,n,n family=wrong-source-summary fix=Say that a separate grader model decides which findings block and a script computes the verdict first=A1 origin=new: Entry P-22 says this review variant's findings "are graded by a script". The skill says a blind grader agent decides whether each claim blocks; the script computes the verdict.
F1.5 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:207 anchor=src/superclaude/commands/coordinator.md:43 chk=n,y,n,n family=wrong-source-summary fix=Add the exception to entry P-10: the coordinator does not wait for a typed go on the owner's own pull requests under standing order O5 (the owner's standing permission to merge them) first=A1 origin=new: Entry P-10 (the typed go before a merge) says the coordinator waits for the go, with no exception. The cited line makes that exception, and it changes how often this stop reaches the owner, which matters for ranking.
F2.1 sev=blocking trigger=B1 ac=T2.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:438 anchor="a Read of that line shows the question or the set of decisions the entry describes" chk=y,n,n,n family=cited-line-shows-no-question fix=For P-33 cite a line that shows a question or a set of decisions; if no line does, remove the entry, restore the coverage row for `explain.md` to "never asks the user anything", and give its ledger row a ruled-out reason. For P-31 name `src/superclaude/core/RESEARCH_CONFIG.md` lines 19-20 as the file and step, because those lines show the clarifying questions and the plan confirmation covers="Every entry names a file and a step with a line number, and a Read of that line shows the question or the set of decisions the entry describes" first=A2 origin=fix-induced: The entry for the explain command's interactive format (P-33) cites `explain.md` line 104. That line only says the format is refused when no person is present, and shows no question and no decision. The entry itself says "The file does not list the questions". The entry for the research command (P-31) has a weaker form of the same fault: line 124 implies that some clarification exists, but shows neither the questions nor the plan confirmation.
F2.2 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:413 anchor=src/superclaude/commands/pr-submit.md:58 chk=n,y,n,n family=false-preamble-claim fix=Narrow the sentence so it covers only the entries it is true for, or say that these four were added after the review and drop the reason first=A2 origin=fix-induced: The note above the last four entries says that in each one the command names the stop only through a flag or mode it refuses when no person is present, "so the entry cites that line". This is false for the pull request entry (P-34). Line 58 of `pr-submit.md` describes the option that freezes the pull request's head, and that command file refuses no flag for absent-person runs. It is also wrong for the business panel entry (P-32), which cites line 67, while the refusal is on line 103.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:204, docs/designs/decide-call-sites.md:208, src/superclaude/commands/business-panel.md:103, src/superclaude/commands/explain.md:104, src/superclaude/commands/research.md:124, src/superclaude/commands/pr-submit.md:58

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
