6312313440d81af44c22254c74f6d3d20f3a5fcf
Review one task for spec compliance.

Task brief: Task 2 (id T2) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 54 to 72; Read them. The AC ids T2.AC1 to T2.AC6 are the six bullets under its 'Acceptance criteria:' line (plan lines 67 to 72), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 6312313440d81af44c22254c74f6d3d20f3a5fcf
Diff against the start snapshot: The saved output of 'git diff 6312313440d81af44c22254c74f6d3d20f3a5fcf e4df17ae13e52565d63755912c0260fcf4a2c071' (start snapshot against the tree under review) for the touched files is the file /tmp/ic919/diff-T2-2.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task added the sections '## Coverage: command files' and '## Asking places in command files'); and in .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/ : places-ledger.md, t2-read-b01.md, t2-read-b02.md, t2-read-b03.md, t2-places.tsv, t2-dispositions.tsv, read-check.py, set-dispositions.py, t2-dispositions-r1.tsv. You may Read the current files at those paths. No tracked file changed: 'git status --short -- src/superclaude plugins' printed nothing. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol (the task adds text to one Markdown file and evidence files).
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
index 90b1d0680..e77a8a78d 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/places-ledger.md
@@ -19,7 +19,7 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/commands/brainstorm.md | 60 | --interactive; helper | P-5 |
 | src/superclaude/commands/brainstorm.md | 155 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
 | src/superclaude/commands/brainstorm.md | 178 | helper | P-6 |
-| src/superclaude/commands/business-panel.md | 129 | user approval | ruled out: a rule about what the command will not do (act on decisions without approval); the file names no step that asks |
+| src/superclaude/commands/business-panel.md | 129 | user approval | ruled out: a rule about what the command will not do (act on decisions without approval); the stop of this file is its question-driven mode, entry P-32 |
 | src/superclaude/commands/cleanup.md | 22 | --interactive | ruled out: the usage line that only lists the flag; the file does not say what the flag asks, and its approval stop is entry P-7 |
 | src/superclaude/commands/cleanup.md | 86 | --interactive | ruled out: a usage example that only shows the flag; the file does not say what the flag asks |
 | src/superclaude/commands/cleanup.md | 105 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
@@ -43,7 +43,7 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/commands/iteration-plan.md | 50 | DECISION NEEDED | P-14 |
 | src/superclaude/commands/iteration-plan.md | 57 | DECISION NEEDED; helper | P-14 |
 | src/superclaude/commands/iteration-plan.md | 58 | helper | P-13 |
-| src/superclaude/commands/pr-submit.md | 58 | y/n | ruled out: the line describes an option under which the question "fix these? y/n" is replaced and not asked; the question itself is a step of the skill the command hands over to |
+| src/superclaude/commands/pr-submit.md | 58 | y/n | P-34 |
 | src/superclaude/commands/recommend.md | 48 | helper | P-15 |
 | src/superclaude/commands/reflect.md | 208 | yes / no | ruled out: an example inside a code block; the offer it shows is entry P-16 (line 302) |
 | src/superclaude/commands/reflect.md | 223 | yes / no | ruled out: an example inside a code block; the offer it shows is entry P-16 (line 302) |
@@ -246,3 +246,6 @@ One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` wi
 | src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md | 177 | DECISION NEEDED |  |
 | src/superclaude/skills/sc-validate-tests-protocol/SKILL.md | 456 | user approval |  |
 | src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | 124 | DECISION NEEDED |  |
+| src/superclaude/commands/research.md | 124 | review of Task 2 | P-31 |
+| src/superclaude/commands/business-panel.md | 67 | review of Task 2 | P-32 |
+| src/superclaude/commands/explain.md | 104 | review of Task 2 | P-33 |
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/set-dispositions.py b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/set-dispositions.py
index fac2cc309..675bcfbf4 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/set-dispositions.py
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/set-dispositions.py
@@ -18,10 +18,14 @@ want = {}
 for raw in pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").split("\n"):
     if not raw.strip():
         continue
-    f, n, d = raw.split("\t")
+    f, n, d, *found = raw.split("\t")  # a 4th column (found by) adds the row when the ledger has none
     assert re.fullmatch(r"P-\d+", d) or re.match(r"ruled out: \S", d), raw
     assert "|" not in d, raw
     want[(f, int(n))] = d
+    if found and not any(l.startswith(f"| {f} | {int(n)} |") for l in lines):
+        while lines and lines[-1] == "":
+            lines.pop()
+        lines += [f"| {f} | {int(n)} | {found[0]} |  |", ""]
 seen = set()
 out = []
 for l in lines:
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r1.tsv b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r1.tsv
new file mode 100644
index 000000000..968852e8e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t2-dispositions-r1.tsv
@@ -0,0 +1,5 @@
+src/superclaude/commands/research.md	124	P-31	review of Task 2
+src/superclaude/commands/business-panel.md	67	P-32	review of Task 2
+src/superclaude/commands/business-panel.md	129	ruled out: a rule about what the command will not do (act on decisions without approval); the stop of this file is its question-driven mode, entry P-32
+src/superclaude/commands/explain.md	104	P-33	review of Task 2
+src/superclaude/commands/pr-submit.md	58	P-34
diff --git a/docs/designs/decide-call-sites.md b/docs/designs/decide-call-sites.md
index 3c12f7ff8..85e72bbdc 100644
--- a/docs/designs/decide-call-sites.md
+++ b/docs/designs/decide-call-sites.md
@@ -62,7 +62,7 @@ One row per command file. "Asks itself" lists the entries of the next section wh
 | `src/superclaude/commands/analyze.md` | never asks the user anything | nothing |
 | `src/superclaude/commands/auggie-review.md` | P-4 | `src/superclaude/skills/sc-auggie-review-protocol` |
 | `src/superclaude/commands/brainstorm.md` | P-5, P-6 | `src/superclaude/skills/sc-brainstorm-protocol` |
-| `src/superclaude/commands/business-panel.md` | never asks the user anything | nothing |
+| `src/superclaude/commands/business-panel.md` | P-32 | nothing |
 | `src/superclaude/commands/cleanup-audit.md` | never asks the user anything | `src/superclaude/skills/sc-cleanup-audit-protocol` |
 | `src/superclaude/commands/cleanup.md` | P-7 | nothing |
 | `src/superclaude/commands/cli-eval.md` | P-8, P-9 | `src/superclaude/skills/sc-cli-eval-protocol` |
@@ -71,7 +71,7 @@ One row per command file. "Asks itself" lists the entries of the next section wh
 | `src/superclaude/commands/decide.md` | never asks the user anything | `src/superclaude/skills/sc-decide-protocol` |
 | `src/superclaude/commands/design.md` | never asks the user anything | nothing |
 | `src/superclaude/commands/document.md` | never asks the user anything | nothing |
-| `src/superclaude/commands/explain.md` | never asks the user anything | nothing |
+| `src/superclaude/commands/explain.md` | P-33 | nothing |
 | `src/superclaude/commands/git.md` | never asks the user anything | `src/superclaude/skills/sc-git-protocol` |
 | `src/superclaude/commands/graph.md` | never asks the user anything | `src/superclaude/skills/sc-graph-protocol` |
 | `src/superclaude/commands/handoff.md` | never asks the user anything | `src/superclaude/skills/sc-handoff-protocol` |
@@ -84,7 +84,7 @@ One row per command file. "Asks itself" lists the entries of the next section wh
 | `src/superclaude/commands/iteration-plan.md` | P-13, P-14 | `src/superclaude/skills/sc-iteration-plan-protocol` |
 | `src/superclaude/commands/pm.md` | never asks the user anything | `src/superclaude/skills/sc-pm-protocol` |
 | `src/superclaude/commands/post-release.md` | never asks the user anything | `src/superclaude/skills/sc-post-release-protocol` |
-| `src/superclaude/commands/pr-submit.md` | never asks the user anything | `src/superclaude/skills/sc-pr-submit-protocol` |
+| `src/superclaude/commands/pr-submit.md` | P-34 | `src/superclaude/skills/sc-pr-submit-protocol` |
 | `src/superclaude/commands/recommend.md` | P-15 | `src/superclaude/skills/sc-recommend` |
 | `src/superclaude/commands/reflect.md` | P-16 | `src/superclaude/skills/sc-reflect-protocol` |
 | `src/superclaude/commands/release-pipeline.md` | never asks the user anything | `src/superclaude/skills/sc-release-pipeline-protocol` |
@@ -92,7 +92,7 @@ One row per command file. "Asks itself" lists the entries of the next section wh
 | `src/superclaude/commands/release-split.md` | P-17 | `src/superclaude/skills/sc-release-split-protocol` |
 | `src/superclaude/commands/release-testing.md` | P-18 | `src/superclaude/skills/sc-release-testing-protocol` |
 | `src/superclaude/commands/release.md` | never asks the user anything | `src/superclaude/skills/sc-release-protocol` |
-| `src/superclaude/commands/research.md` | never asks the user anything | nothing |
+| `src/superclaude/commands/research.md` | P-31 | nothing |
 | `src/superclaude/commands/spec-panel-stoprule.md` | P-22, P-23 | `src/superclaude/skills/sc-spec-panel-stoprule-protocol` |
 | `src/superclaude/commands/spec-panel.md` | P-19, P-20, P-21 | nothing |
 | `src/superclaude/commands/swarm-wizard.md` | P-24, P-25, P-26 | `src/superclaude/skills/sc-swarm-wizard-protocol` |
@@ -204,7 +204,7 @@ Several command files state a stop that the skill they hand over to carries out.
 
 - Command: `/sc:coordinator`, which sets a session up as the coordinator of worker sessions.
 - File and step: `src/superclaude/commands/coordinator.md`, "Boundaries", line 43.
-- What is asked: the coordinator shows the output of the merge check and waits "for the person's typed go".
+- What is asked: the coordinator shows the output of the merge check and waits "for the person's typed go". The same line makes one exception: the owner's own pull requests "under standing order O5" (a standing permission the owner gave the coordinator to merge them), where no go is waited for.
 - Kind of answer: something only the owner may settle.
 - Gain: a summary of the merge check with a recommendation could shorten the owner's reading.
 - Cost: a merge is an outward action; the rule file named under "Decide today" keeps it with the person, so a Decide answer can never stand in for the go.
@@ -245,10 +245,10 @@ Several command files state a stop that the skill they hand over to carries out.
 - Command: `/sc:iteration-plan`.
 - File and step: `src/superclaude/commands/iteration-plan.md`, "Boundaries", line 57 (also line 50).
 - What is asked: each time the run waits for the person it ends with one line that starts `DECISION NEEDED:` and holds the question. The command file does not list the waits; the skill does.
-- Kind of answer: depends on the wait; the skill's entries say which.
+- Kind of answer: something only the owner (here the approver) may settle. The two waits the skill's reference files name are the approval wait of P-13 and the wait when the plan review still has a blocking finding, where `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md` (line 11) says "only the approver decides".
 - Gain: the question is already written in one line, so a recommendation could be attached to it mechanically.
-- Cost: one model run per wait.
-- Decide setting: the basic setting.
+- Cost: one model run per wait, for an answer that stays the approver's.
+- Decide setting: the basic setting, as advice only.
 
 ### P-15: the one clarifying question of the recommender
 
@@ -322,7 +322,7 @@ Several command files state a stop that the skill they hand over to carries out.
 
 ### P-22: which release a technical design covers (stop-rule variant)
 
-- Command: `/sc:spec-panel-stoprule`, the variant of the panel review whose findings are graded by a script.
+- Command: `/sc:spec-panel-stoprule`, the variant of the panel review in which a separate grader agent decides which findings block and a script computes the verdict.
 - File and step: `src/superclaude/commands/spec-panel-stoprule.md`, "Behavioral Flow", line 45.
 - What is asked: the same question as P-19, in the same words.
 - Kind of answer: a matter of fact.
@@ -409,3 +409,45 @@ Several command files state a stop that the skill they hand over to carries out.
 - Gain: a check that the working copy is merged and holds nothing unsaved could be shown with the question.
 - Cost: removal cannot be undone, so a recommendation must never count as the yes.
 - Decide setting: the basic setting, as advice only.
+
+The next four entries were added after an independent review of this section. In each, the command file names the stop only through a flag or a mode that it refuses when no person is present, so the entry cites that line.
+
+### P-31: clarifying questions and plan confirmation of a research run
+
+- Command: `/sc:research`, a web research run.
+- File and step: `src/superclaude/commands/research.md`, "Unattended mode", line 124 (the flag is on line 25).
+- What is asked: line 124 says "Only `--strategy planning` runs without clarification". With `--strategy intent` the run first asks the person clarifying questions, and with `--strategy unified` it shows its plan and waits for a confirmation (`src/superclaude/core/RESEARCH_CONFIG.md`, lines 19 and 20).
+- Kind of answer: a matter of fact that only the person knows (what they want to learn), and for the plan a choice between stated options (go or change).
+- Gain: small. The questions exist to collect the person's intent; for the plan, a check that it covers the question could help.
+- Cost: a guessed intent sends a long research run after the wrong question.
+- Decide setting: the quick mode of issue 1140, for the plan confirmation only.
+
+### P-32: the question-driven mode of the business panel
+
+- Command: `/sc:business-panel`, a discussion of a business document by a panel of expert roles.
+- File and step: `src/superclaude/commands/business-panel.md`, "Mode Commands", line 67 (also lines 44 and 103).
+- What is asked: `--mode socratic` runs a "Question-driven exploration": the panel puts questions to the person. The command file does not say in so many words that it waits for the answers; line 103 refuses the mode when no person is present, and the worker rules (`src/superclaude/core/WORKER-CONTRACT.md`, line 14) list it among the flags that "exist to involve a person".
+- Kind of answer: a matter of fact that only the person knows (their own thinking about the business).
+- Gain: none. The mode exists to make the person think; an answer from a model defeats it.
+- Cost: a model answering teaching questions for the person.
+- Decide setting: none is suitable.
+
+### P-33: the interactive format of an explanation
+
+- Command: `/sc:explain`, which explains code or a concept.
+- File and step: `src/superclaude/commands/explain.md`, "Unattended mode", line 104 (the flag is on line 22).
+- What is asked: `--format interactive` turns the explanation into an exchange with the person (line 62: "interactive exploration"). The file does not list the questions; line 104 refuses the format when no person is present, and the worker rules (`src/superclaude/core/WORKER-CONTRACT.md`, line 14) list it among the flags that "exist to involve a person".
+- Kind of answer: a matter of fact that only the person knows (what they want explained next).
+- Gain: none. The exchange is the product.
+- Cost: a model answering for the learner.
+- Decide setting: none is suitable.
+
+### P-34: "fix these?" after the reviews of a pull request
+
+- Command: `/sc:pr-submit`, which opens a pull request and handles the automatic reviewers' findings.
+- File and step: `src/superclaude/commands/pr-submit.md`, "Options", line 58 (also line 36).
+- What is asked: line 58 names the question "fix these? y/n", which a run that only proposes fixes (`--monitor 1`, line 36: "propose (no edits)") puts to the person after it has verified the findings. The command file names the question only where it says when it is replaced; the step itself is in the skill.
+- Kind of answer: a choice between stated options (yes or no).
+- Gain: high. The findings are already verified and graded, so a recommendation can carry that evidence, and the stop comes on every such run.
+- Cost: a yes leads to edits and, at the higher levels, a push; the higher levels already fix without asking, so the gain is limited to runs a person chose to keep in hand.
+- Decide setting: the basic setting.
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:95 anchor=src/superclaude/commands/research.md:124 chk=n,y,n,n family=missed-asking-place fix=Add a ledger row and an entry for the research command's clarifying questions and plan confirmation, and change its coverage row first=A1 origin=new: The list says `/sc:research` "never asks the user anything". The command file says only the planning-only strategy runs without clarification, so its other two strategies do ask. `src/superclaude/core/RESEARCH_CONFIG.md:19-20` shows up to 3 questions for one and a plan to confirm for the other.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:65 anchor=src/superclaude/core/WORKER-CONTRACT.md:14 chk=n,y,n,n family=missed-asking-place fix=Add a ledger row and an entry for the business panel's question-driven (Socratic) mode and change its coverage row; check `explain.md`'s interactive format the same way first=A1 origin=new: The list says `/sc:business-panel` "never asks the user anything". The worker rules name its Socratic mode as one of the flags that "exist to involve a person", and `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md:39` describes "progressive questioning based on user responses".
F1.3 sev=blocking trigger=B1 ac=T2.AC5 at=docs/designs/decide-call-sites.md:248 anchor="Every entry has all the fields listed in Constraints" chk=y,n,n,n family=missing-field fix=State one of the three kinds of answer for entry P-14 (the waits of an iteration planning run), or split it into one entry per wait and leave out the approval wait already entered as P-13 first=A1 origin=new: The kind-of-answer field reads "depends on the wait; the skill's entries say which". That names none of the three kinds and points to entries that are not in the file. The entry also covers every wait, including the approval wait that P-13 (the approval brief) already lists (`src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md:8`).
F1.4 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:325 anchor=src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:3 chk=n,y,n,n family=wrong-source-summary fix=Say that a separate grader model decides which findings block and a script computes the verdict first=A1 origin=new: Entry P-22 says this review variant's findings "are graded by a script". The skill says a blind grader agent decides whether each claim blocks; the script computes the verdict.
F1.5 sev=blocking trigger=B2 ac=scope at=docs/designs/decide-call-sites.md:207 anchor=src/superclaude/commands/coordinator.md:43 chk=n,y,n,n family=wrong-source-summary fix=Add the exception to entry P-10: the coordinator does not wait for a typed go on the owner's own pull requests under standing order O5 (the owner's standing permission to merge them) first=A1 origin=new: Entry P-10 (the typed go before a merge) says the coordinator waits for the go, with no exception. The cited line makes that exception, and it changes how often this stop reaches the owner, which matters for ranking.
Saved-probe re-check hit locations (may be empty): docs/designs/decide-call-sites.md:203, docs/designs/decide-call-sites.md:207, src/superclaude/commands/business-panel.md:103, src/superclaude/commands/explain.md:104, src/superclaude/commands/research.md:124, src/superclaude/commands/pr-submit.md:58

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
