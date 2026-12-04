7a8a017207d0bc8554e34ab697e5216360af0580
Review one task for spec compliance.

Task brief: 
T2 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 2: Create the ten wave refs as declared scaffolding

Depends on: Task 1

Create `src/superclaude/skills/sc-coordinator-protocol/refs/` with ten files, one per wave of the wave table in Task 3: `orca-guide.md` (wave 0), `wake.md` (1), `start-worker.md` (2), `plan-approval.md` (3), `chain.md` (4), `watch.md` (5), `pull-request.md` (6), `merge-gate.md` (7), `closeout.md` (8), `return-contract.md` (9). Each file holds: a heading with the wave number and name, a "Scaffolding" line saying the body is owned by the named issue (wave 0: 785; waves 1 to 8: the nearest of 786, 788 to 795, 799 to 801 that the issue 716 review assigns, else "a later child of 716"; wave 9: 716 review), the wave's commands (from SPEC lines 140 to 158 and the verbs of FR-26), its template (`templates/entry.md`, `templates/escalation.md`, `templates/handoff.md` or `none`) and its ending check in one sentence. Template use: wave 5 writes `templates/escalation.md`, wave 8 writes `templates/handoff.md`, wave 9 writes `templates/entry.md`, the other waves name `none`. Each ref stays under 25 lines (S04-F8: `SKILL.md` keeps no wave body, refs hold the detail).

Acceptance criteria:
T2.AC1: Ten files exist at the listed paths, each starting with a `# Wave <n>` heading and each containing the words `Scaffolding` and an issue number.
T2.AC2: Wave 0's ref states that it only provides the slot for issue 785 and does not itself say to load Orca's skill (accuracy check row 4).
T2.AC3: No ref contains a command to approve a permission prompt, `gh pr merge`, an interrupt, a tag or a publish.
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: 7a8a017207d0bc8554e34ab697e5216360af0580
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/chain.md b/src/superclaude/skills/sc-coordinator-protocol/refs/chain.md
new file mode 100644
index 000000000..b45e4fd07
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/chain.md
@@ -0,0 +1,8 @@
+# Wave 4: Hand the worker its chain
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: give the worker the ordered commands it runs, built from the coordinator's own template, naming the filed plan.
+Commands: `superclaude coordinator plan-check` (SPEC FR-61; verb not built yet).
+Template: none
+Ends when: the worker holds a chain that names the filed plan and nothing else.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md b/src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md
new file mode 100644
index 000000000..9dc985fac
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md
@@ -0,0 +1,8 @@
+# Wave 8: Closeout and hand-back
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: settle the merged pull request, and hand work that is not done back for a new approval.
+Commands: `/sc:closeout`, `superclaude coordinator audit`, `superclaude coordinator handback` (SPEC lines 157 to 158 and FR-35; verbs not built yet).
+Template: `templates/handoff.md`
+Ends when: closeout ran only under a go that names the close, and every not-done issue is handed back with a written hand-back that needs the person's re-approval.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md b/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
new file mode 100644
index 000000000..c90395ef0
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md
@@ -0,0 +1,8 @@
+# Wave 7: Merge gate
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: prepare and check the gate, show its output to the person, and wait; the coordinator holds no standing permission to merge.
+Commands: `superclaude coordinator merge-gate`, `superclaude coordinator merge` (SPEC FR-26 and SEC-01; verbs not built yet, marked as such).
+Template: none
+Ends when: the gate output has been shown and the person's typed go for that one pull request is recorded; without it nothing merges.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md b/src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md
new file mode 100644
index 000000000..db76f6f28
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md
@@ -0,0 +1,9 @@
+# Wave 0: Orca guide slot
+
+Scaffolding: this file is a placeholder. The wave body is owned by issue 785.
+
+Purpose: reserve the place where the coordinator learns Orca's own orchestration commands before it acts.
+This ref only provides the slot for issue 785. It does not itself say to load Orca's skill; issue 785 writes that step.
+Commands: none in this skeleton; issue 785 names them.
+Template: none
+Ends when: Orca's orchestration guide has been read and its commands are known (the check is written by issue 785).
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md b/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md
new file mode 100644
index 000000000..2133354c7
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md
@@ -0,0 +1,8 @@
+# Wave 3: Plan approval
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: let the person approve or change the worker's plan before the worker edits anything; the approval is recorded, never assumed.
+Commands: `superclaude coordinator plan-check`, `superclaude coordinator state` (SPEC line 150; verbs not built yet).
+Template: none
+Ends when: the person's approval is recorded from the person's own answer, and only then is the worker told to go on.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md b/src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md
new file mode 100644
index 000000000..b293bfb8c
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md
@@ -0,0 +1,8 @@
+# Wave 6: Pull request
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: open the pull request through the person's session and watch the reviews; the coordinator never asks a worker to do it.
+Commands: `/sc:pr-submit --monitor 3` (run in a person-opened top-level session, never a worker), `superclaude coordinator state` (SPEC lines 154 to 156).
+Template: none
+Ends when: the person's typed go is recorded, the pull request is open on the fork and its review watch is armed.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md b/src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md
new file mode 100644
index 000000000..1d352467d
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md
@@ -0,0 +1,8 @@
+# Wave 9: Return contract
+
+Scaffolding: this file is a placeholder. The wave body is owned by issue 716 (its closing review).
+
+Purpose: write the work report entry and print one machine-readable result last, also after a stop.
+Commands: `superclaude coordinator report-entry` (SPEC FR-26; verb built on master).
+Template: `templates/entry.md`
+Ends when: the entry file is complete and one result is printed that says what was done, what is left and what waits on a person.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md b/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md
new file mode 100644
index 000000000..8418815f8
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md
@@ -0,0 +1,8 @@
+# Wave 2: Start the worker
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: start one supervised worker for one issue and check that its launch was bound.
+Commands: `orca orchestration worker-start`, `superclaude coordinator state` (SPEC lines 144 to 149).
+Template: none
+Ends when: the worker is running and its pending launch file is gone; otherwise the coordinator stops and escalates.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/wake.md b/src/superclaude/skills/sc-coordinator-protocol/refs/wake.md
new file mode 100644
index 000000000..487e02aad
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/wake.md
@@ -0,0 +1,8 @@
+# Wave 1: Wake and adopt
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: read each wake, save the per-issue state, then answer it, and adopt the claim files of the issue.
+Commands: `superclaude coordinator wake-check`, `superclaude coordinator state`, `superclaude coordinator wake-ack` (verbs of SPEC FR-26; not built yet).
+Template: none
+Ends when: the state of the issue is saved and the ack is written after it, never before.
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
new file mode 100644
index 000000000..a5893fa7e
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
@@ -0,0 +1,8 @@
+# Wave 5: Watch the worker
+
+Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+
+Purpose: read the worker's reports and questions, answer by rule, and escalate to the person when no rule fits.
+Commands: `superclaude coordinator answer-check`, `superclaude coordinator escalate`, `orca orchestration` check and wait (SPEC FR-26, FR-37; verbs not built yet).
+Template: `templates/escalation.md`
+Ends when: every worker question is answered by rule or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
