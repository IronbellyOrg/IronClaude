6312313440d81af44c22254c74f6d3d20f3a5fcf
Review one task for spec compliance.

Task brief: Task 2 (id T2) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 54 to 72; Read them. The AC ids T2.AC1 to T2.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 67 to 72), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 6312313440d81af44c22254c74f6d3d20f3a5fcf
Diff against the start snapshot: The saved output of 'git diff 6312313440d81af44c22254c74f6d3d20f3a5fcf 6bfb6fc053f59f02976135d16daf5d565bcd6735' (start snapshot against the tree under review) for the touched files is the file /tmp/ic919/diff-T2-5.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added the sections '## Coverage: command files' and '## Asking places in command files'); and in .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md, t2-read-b01.md, t2-read-b02.md, t2-read-b03.md, t2-places.tsv, t2-dispositions.tsv, read-check.py, set-dispositions.py, t2-dispositions-r1.tsv, t2-dispositions-r2.tsv, t2-dispositions-r3.tsv. You may Read the current files at those paths. No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files).
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index 6f906a0ba..3b24fe230 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -250,5 +250,5 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/commands/business-panel.md | 67 | review of Task 2 | P-32 |
 | src/superclaude/commands/explain.md | 104 | review of Task 2 | ruled out: a rule that refuses the interactive format when no person is present; neither this line nor any other line of the file shows a question or a set of decisions |
 | src/superclaude/core/RESEARCH_CONFIG.md | 19 | review of Task 2 | P-31 |
-| src/superclaude/core/RESEARCH_CONFIG.md | 20 | review of Task 2 | P-31 |
+| src/superclaude/core/RESEARCH_CONFIG.md | 20 | review of Task 2 | P-34 |
 | src/superclaude/modes/MODE_Business_Panel.md | 99 | review of Task 2 | P-32 |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r3.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r3.tsv
new file mode 100644
index 000000000..f765c6a1e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r3.tsv
@@ -0,0 +1 @@
+src/superclaude/core/RESEARCH_CONFIG.md	20	P-34
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 5d19242d6..e9a7874e8 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -50,6 +50,7 @@ Risks: This list could be read as permission to call Decide everywhere. It is no
 Among the commands and skills, one step calls Decide today: the coordinator's watch step, in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. The call is on line 27, which tells a helper agent to "run `/sc:decide` on the printed `request.json` through the Skill tool" for a question from a worker session (a separate Claude session doing one piece of work). Not every such question gets a call. That file sets the conditions, from line 12 on, and they are not summarised here.
 
 The rule that says which questions a Decide answer may be sent for is in `src/superclaude/core/WORKER-CONTRACT.md`, line 166 (the paragraph that starts "Decide on a relayed Dispatch question"; a Dispatch question is one that a worker sends to the coordinator through Orca, the tool that starts and messages the worker sessions). It says a Decide answer is "a recommendation, not a settlement of the ask", and that a ruling, a plan approval, a permission prompt, a merge, a push or another outward action stays with the person.
+
 ## Coverage: command files
 
 One row per command file. "Asks itself" lists the entries of the next section that belong to the command; each entry names the file and line where its question is written. "Hands over to" names the skill folder the command file activates; the asking places of the skills are listed in their own section. A command file that hands over to a skill can still have entries of its own.
@@ -91,7 +92,7 @@ One row per command file. "Asks itself" lists the entries of the next section th
 | `src/superclaude/commands/release-split.md` | P-17 | `src/superclaude/skills/sc-release-split-protocol` |
 | `src/superclaude/commands/release-testing.md` | P-18 | `src/superclaude/skills/sc-release-testing-protocol` |
 | `src/superclaude/commands/release.md` | never asks the user anything | `src/superclaude/skills/sc-release-protocol` |
-| `src/superclaude/commands/research.md` | P-31 | nothing |
+| `src/superclaude/commands/research.md` | P-31, P-34 | nothing |
 | `src/superclaude/commands/spec-panel-stoprule.md` | P-22, P-23 | `src/superclaude/skills/sc-spec-panel-stoprule-protocol` |
 | `src/superclaude/commands/spec-panel.md` | P-19, P-20, P-21 | nothing |
 | `src/superclaude/commands/swarm-wizard.md` | P-24, P-25, P-26 | `src/superclaude/skills/sc-swarm-wizard-protocol` |
@@ -235,20 +236,20 @@ Several command files state a stop that the skill they hand over to carries out.
 
 - Command: `/sc:iteration-plan`, which plans one iteration of a team.
 - File and step: `src/superclaude/commands/iteration-plan.md`, "/sc:iteration-plan: Plan the Next Iteration", line 14 (also line 58).
-- What is asked: the run "ends with an approval brief for the person", which shows the plan for approval.
+- What is asked: the run "ends with an approval brief for the person", which shows the plan for approval, and then waits for the approver's exact approval line (`src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md`, line 8).
 - Kind of answer: something only the owner may settle.
 - Gain: the plan is already checked by a fresh reviewer, so a further recommendation adds little.
 - Cost: one more model run on a long pipeline.
 - Decide setting: the deeper runs of issue 1720, if any.
 
-### P-14: the waits of an iteration planning run
+### P-14: a blocking finding still open after the second review of an iteration plan
 
 - Command: `/sc:iteration-plan`.
-- File and step: `src/superclaude/commands/iteration-plan.md`, "Boundaries", line 57 (also line 50).
-- What is asked: each time the run waits for the person it ends with one line that starts `DECISION NEEDED:` and holds the question. The command file does not list the waits; the skill does.
-- Kind of answer: something only the owner (here the approver) may settle. The two waits the skill's reference files name are the approval wait of P-13 and the wait when the plan review still has a blocking finding, where `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md` (line 11) says "only the approver decides".
-- Gain: the question is already written in one line, so a recommendation could be attached to it mechanically.
-- Cost: one model run per wait, for an answer that stays the approver's.
+- File and step: `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, "Wave 9: The plan review", line 11. The command file gives only the general form of a wait, one line that starts `DECISION NEEDED:` (`src/superclaude/commands/iteration-plan.md`, lines 50 and 57).
+- What is asked: when the one repeat review still leaves a blocking finding, the run refuses to go on and says "only the approver decides". The printed line gives the two ways on: change the plan, which starts a new review, or leave it unapproved (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py`, lines 25 to 27).
+- Kind of answer: something only the owner (here the approver) may settle.
+- Gain: the finding comes with a quote and evidence, so Decide could weigh whether it justifies changing the plan.
+- Cost: one model run at a stop that comes only after two reviews, for an answer that stays the approver's.
 - Decide setting: the basic setting, as advice only.
 
 ### P-15: the one clarifying question of the recommender
@@ -344,7 +345,7 @@ Several command files state a stop that the skill they hand over to carries out.
 ### P-24: the goal and the target of a swarm review
 
 - Command: `/sc:swarm-wizard`, a guided setup of a review by many small agents.
-- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", lines 28 and 29.
+- File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", lines 28 and 29 (also line 31, for a missing target).
 - What is asked: what to review and why, and which file or path, when the person did not pass them: "otherwise the wizard asks".
 - Kind of answer: a matter of fact that only the person knows.
 - Gain: none. These are the person's inputs.
@@ -355,7 +356,7 @@ Several command files state a stop that the skill they hand over to carries out.
 
 - Command: `/sc:swarm-wizard`.
 - File and step: `src/superclaude/commands/swarm-wizard.md`, "Required Input", line 31.
-- What is asked: the wizard must stop "and ask (do not guess)" when the goal fits two kinds of review, the target is missing or too small, or a real run was asked for without its connection settings.
+- What is asked: the wizard must stop "and ask (do not guess)" when the goal fits two kinds of review, the target that was given is too small, or a real run was asked for without its connection settings. The same line also names a missing target; that question belongs to P-24.
 - Kind of answer: a choice between stated options, or a missing fact.
 - Gain: for the choice between two kinds of review, a recommendation with a reason would help a newcomer.
 - Cost: the file says "do not guess"; a Decide answer taken as the answer would be the guess it forbids.
@@ -411,15 +412,15 @@ Several command files state a stop that the skill they hand over to carries out.
 - Cost: removal cannot be undone, so a recommendation must never count as the yes.
 - Decide setting: the basic setting, as advice only.
 
-### P-31: clarifying questions and plan confirmation of a research run
+### P-31: clarifying questions before a research run
 
 - Command: `/sc:research`, a web research run.
-- File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", lines 19 and 20. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
-- What is asked: with the intent strategy the run puts up to 3 clarifying questions to the person before it starts (line 19: `clarification: true, max_questions: 3, execution: after_clarification`). With the unified strategy it shows its plan and starts only after a confirmation (line 20: `plan_presentation: true, execution: after_confirmation`). The settings name unified as the default (line 7: `planning_strategy: unified`); the command file says the strategy is selected by complexity (`src/superclaude/commands/research.md`, line 40).
-- Kind of answer: a matter of fact that only the person knows (what they want to learn), and for the plan a choice between stated options (go or change).
-- Gain: small. The questions exist to collect the person's intent; for the plan, a check that it covers the question could help.
+- File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", line 19. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
+- What is asked: with the intent strategy the run puts up to 3 clarifying questions to the person before it starts (`clarification: true, max_questions: 3, execution: after_clarification`).
+- Kind of answer: a matter of fact that only the person knows (what they want to learn).
+- Gain: none worth the call. The questions exist to collect the person's intent.
 - Cost: a guessed intent sends a long research run after the wrong question.
-- Decide setting: the quick mode of issue 1140, for the plan confirmation only.
+- Decide setting: none is suitable; the quick mode of issue 1140 at most.
 
 ### P-32: the question-driven mode of the business panel
 
@@ -440,3 +441,13 @@ Several command files state a stop that the skill they hand over to carries out.
 - Gain: high. The findings are already verified, so a recommendation can carry that evidence.
 - Cost: one model run per such stop. The levels above 1 apply fixes without this question, so the gain is limited to runs a person chose to keep in hand.
 - Decide setting: the basic setting.
+
+### P-34: confirm the plan of a research run
+
+- Command: `/sc:research`.
+- File and step: `src/superclaude/core/RESEARCH_CONFIG.md`, "Default Settings", line 20. The command lists the flag `--strategy` at `src/superclaude/commands/research.md`, line 25.
+- What is asked: with the unified strategy the run shows its plan and starts only after a confirmation (`plan_presentation: true, execution: after_confirmation`). The settings name unified as the default (line 7: `planning_strategy: unified`); the command file says the strategy is selected by complexity (`src/superclaude/commands/research.md`, line 40).
+- Kind of answer: a choice between stated options (go or change).
+- Gain: small. A check that the plan covers the question could help.
+- Cost: one model run before each confirmation, on a plan the person reads anyway.
+- Decide setting: the quick mode of issue 1140.
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:95 anchor=src/superclaude/commands/research.md:124 chk=n,y,n,n family=missed-asking-place fix=Add a ledger row and an entry for the research command's clarifying questions and plan confirmation, and change its coverage row first=A1 origin=new: The list says `/sc:research` "never asks the user anything". The command file says only the planning-only strategy runs without clarification, so its other two strategies do ask. `src/superclaude/core/RESEARCH_CONFIG.md:19-20` shows up to 3 questions for one and a plan to confirm for the other.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:65 anchor=src/superclaude/core/WORKER-CONTRACT.md:14 chk=n,y,n,n family=missed-asking-place fix=Add a ledger row and an entry for the business panel's question-driven (Socratic) mode and change its coverage row; check `explain.md`'s interactive format the same way first=A1 origin=new: The list says `/sc:business-panel` "never asks the user anything". The worker rules name its Socratic mode as one of the flags that "exist to involve a person", and `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md:39` describes "progressive questioning based on user responses".
F1.3 sev=blocking trigger=B1 ac=T2.AC5 at=docs/designs/decide-call-sites.md:248 anchor="Every entry has all the fields listed in Constraints" chk=y,n,n,n family=missing-field fix=State one of the three kinds of answer for entry P-14 (the waits of an iteration planning run), or split it into one entry per wait and leave out the approval wait already entered as P-13 first=A1 origin=new: The kind-of-answer field reads "depends on the wait; the skill's entries say which". That names none of the three kinds and points to entries that are not in the file. The entry also covers every wait, including the approval wait that P-13 (the approval brief) already lists (`src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md:8`).
F1.4 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:325 anchor=src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:3 chk=n,y,n,n family=wrong-source-summary fix=Say that a separate grader model decides which findings block and a script computes the verdict first=A1 origin=new: Entry P-22 says this review variant's findings "are graded by a script". The skill says a blind grader agent decides whether each claim blocks; the script computes the verdict.
F1.5 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:207 anchor=src/superclaude/commands/coordinator.md:43 chk=n,y,n,n family=wrong-source-summary fix=Add the exception to entry P-10: the coordinator does not wait for a typed go on the owner's own pull requests under standing order O5 (the owner's standing permission to merge them) first=A1 origin=new: Entry P-10 (the typed go before a merge) says the coordinator waits for the go, with no exception. The cited line makes that exception, and it changes how often this stop reaches the owner, which matters for ranking.
F2.1 sev=blocking trigger=B1 ac=T2.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:438 anchor="a Read of that line shows the question or the set of decisions the entry describes" chk=y,n,n,n family=cited-line-shows-no-question fix=For P-33 cite a line that shows a question or a set of decisions; if no line does, remove the entry, restore the coverage row for `explain.md` to "never asks the user anything", and give its ledger row a ruled-out reason. For P-31 name `src/superclaude/core/RESEARCH_CONFIG.md` lines 19-20 as the file and step, because those lines show the clarifying questions and the plan confirmation covers="Every entry names a file and a step with a line number, and a Read of that line shows the question or the set of decisions the entry describes" first=A2 origin=fix-induced: The entry for the explain command's interactive format (P-33) cites `explain.md` line 104. That line only says the format is refused when no person is present, and shows no question and no decision. The entry itself says "The file does not list the questions". The entry for the research command (P-31) has a weaker form of the same fault: line 124 implies that some clarification exists, but shows neither the questions nor the plan confirmation.
F2.2 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:413 anchor=src/superclaude/commands/pr-submit.md:58 chk=n,y,n,n family=false-preamble-claim fix=Narrow the sentence so it covers only the entries it is true for, or say that these four were added after the review and drop the reason first=A2 origin=fix-induced: The note above the last four entries says that in each one the command names the stop only through a flag or mode it refuses when no person is present, "so the entry cites that line". This is false for the pull request entry (P-34). Line 58 of `pr-submit.md` describes the option that freezes the pull request's head, and that command file refuses no flag for absent-person runs. It is also wrong for the business panel entry (P-32), which cites line 67, while the refusal is on line 103.
F3.1 sev=blocking trigger=B4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:437 anchor="every issue number or internal name is explained where it first appears" chk=n,n,n,y family=unexplained-internal-name fix=Replace "a frozen-head run" with plain words, for example "a run on a pull request whose commits must not change (the option `--frozen-head`)" covers="The file is plain English for a reader who has not seen this work: every issue number or internal name is explained where it first appears" first=A3 origin=new: The rewritten entry about the "fix these?" question (P-33) uses "a frozen-head run". The document never says what that is, and this is its only appearance.
F4.1 sev=blocking trigger=B4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-919/docs/designs/decide-call-sites.md:249 anchor="one entry per stop" chk=n,n,n,y family=duplicate-entry fix=Make entry P-14 cover only the wait when the plan review still has a blocking finding (title, "What is asked" and "Kind of answer"), cite `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md` line 11 as its step, and leave the approval wait to P-13 alone covers="one entry per stop, with the fields listed in Constraints" first=A3 origin=late: The approval wait of an iteration planning run is entered twice. P-13 (the approval brief) is that stop, and P-14 (the waits of an iteration planning run) includes it again ("the approval wait of P-13") together with a second, different stop. A ranking would count the approval stop twice.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:205, docs/designs/decide-call-sites.md:209, docs/designs/decide-call-sites.md:438, src/superclaude/commands/business-panel.md:103, src/superclaude/commands/explain.md:104, src/superclaude/commands/research.md:124, src/superclaude/commands/pr-submit.md:58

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
