e66ca101828ba8eab05cb617ce20def156ce9d4c
Review one task for spec compliance.

Task brief: 
T1 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 1: Create the three stub-first output templates

Create `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md`, `templates/escalation.md` and `templates/handoff.md`, modelled on `src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md` and `result.md`. Each template starts with a first line `Status: incomplete`, then every section header the output will have, each followed by a `<!-- fill -->` placeholder, so a kill after the stub write leaves a readable partial file. The last line of each is a `Status: complete` instruction comment stating that the writer changes the first line only after every section is filled. Entry is the work report entry (SPEC FR-26 verb `report-entry`), escalation is the person-facing escalation (SPEC FR-37), handoff is the hand-back of a not-done issue (SPEC FR-35). Source rows: S04-F10.

Acceptance criteria:
T1.AC1: The three files exist at the paths above, each begins with `Status: incomplete` and holds at least three section headers.
T1.AC2: No template contains an absolute path, an em or en dash, or the word "deployed".
T1.AC3: Task 2 and Task 3 name each template, so the template-naming test of Task 6 can pass.
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: e66ca101828ba8eab05cb617ce20def156ce9d4c
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-coordinator-protocol/templates/entry.md b/src/superclaude/skills/sc-coordinator-protocol/templates/entry.md
new file mode 100644
index 000000000..91b601c5b
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/templates/entry.md
@@ -0,0 +1,25 @@
+Status: incomplete
+
+# Work report entry
+
+## Entry key
+
+<!-- fill -->
+
+## Issue
+
+<!-- fill -->
+
+## Pull request
+
+<!-- fill -->
+
+## Outcome
+
+<!-- fill -->
+
+## Open items
+
+<!-- fill -->
+
+<!-- Stub first: copy this file, then fill one section at a time. Change the first line to "Status: complete" only after every section above is filled. A file whose first line still says "Status: incomplete" is a partial file: finish it in place, never start a second one. -->
diff --git a/src/superclaude/skills/sc-coordinator-protocol/templates/escalation.md b/src/superclaude/skills/sc-coordinator-protocol/templates/escalation.md
new file mode 100644
index 000000000..ee4eaeddb
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/templates/escalation.md
@@ -0,0 +1,21 @@
+Status: incomplete
+
+# Escalation to the person
+
+## What happened
+
+<!-- fill -->
+
+## Where it stopped
+
+<!-- fill -->
+
+## What the person must decide
+
+<!-- fill -->
+
+## What each answer does
+
+<!-- fill -->
+
+<!-- Stub first: copy this file, then fill one section at a time. Change the first line to "Status: complete" only after every section above is filled. A file whose first line still says "Status: incomplete" is a partial file: finish it in place, never start a second one. -->
diff --git a/src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md b/src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md
new file mode 100644
index 000000000..5bdc223d0
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/templates/handoff.md
@@ -0,0 +1,21 @@
+Status: incomplete
+
+# Hand-back of work that is not done
+
+## Issue
+
+<!-- fill -->
+
+## What was delivered
+
+<!-- fill -->
+
+## What remains
+
+<!-- fill -->
+
+## Approval needed before the work restarts
+
+<!-- fill -->
+
+<!-- Stub first: copy this file, then fill one section at a time. Change the first line to "Status: complete" only after every section above is filled. A file whose first line still says "Status: incomplete" is a partial file: finish it in place, never start a second one. -->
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
