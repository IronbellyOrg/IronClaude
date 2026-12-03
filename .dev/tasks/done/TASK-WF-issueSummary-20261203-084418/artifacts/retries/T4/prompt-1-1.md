f7652e4d721b21f10d17e2ec7cf7326a2a3ab46a
Review one task for spec compliance.

Task brief: 
T4 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 4: Create the /sc:coordinator command with its Activation section

Depends on: Task 3

Create `src/superclaude/commands/coordinator.md` modelled on `src/superclaude/commands/closeout.md` (frontmatter with `name: coordinator`, `version`, `description`, `category: workflow`, `complexity`, `mcp-servers`, `personas`, `argument-hint: ""`; Triggers; Usage `/sc:coordinator`; Boundaries Will and Will Not whose bullets equal the skill's Will Do and Will Not Do lists word for word; `## Activation` with the MANDATORY text `> Skill sc:coordinator-protocol`, "Do NOT proceed with protocol execution using only this command file", and both `~/.claude/skills/sc-coordinator-protocol/SKILL.md` and the project `.claude/skills/sc-coordinator-protocol/SKILL.md` copy; Related Commands). Add one line saying the command is for a person or a script-started coordinator session and is never a worker, and one glossary line from decision D08 (`Coordinator` is the working branch and worktree, `coordinators` the records branch; session name `COORD-<RepoName>`). Any argument ends in the usage block with no write, placed before Activation as in closeout. At most 100 lines. Source rows: S04-F4, S02-F1.

Acceptance criteria:
T4.AC1: The file has a `## Activation` heading that precedes no skill work and names the skill as above, and the STOP rule for an argument sits before it.
T4.AC2: The Will and Will Not bullets match the skill's lists exactly.
T4.AC3: The file contains no `src/superclaude/` path and no `--unattended` section.
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: f7652e4d721b21f10d17e2ec7cf7326a2a3ab46a
Diff against the start snapshot: 
diff --git a/src/superclaude/commands/coordinator.md b/src/superclaude/commands/coordinator.md
new file mode 100644
index 000000000..eb6bdb677
--- /dev/null
+++ b/src/superclaude/commands/coordinator.md
@@ -0,0 +1,71 @@
+---
+name: coordinator
+version: "1.0.0"
+description: "Open the coordinator session of one project: it plans work, starts one worker per Task and reads each worker's report. This version is the layout skeleton; the wave bodies arrive with later items"
+category: workflow
+complexity: advanced
+mcp-servers: []
+personas: [architect]
+argument-hint: ""
+---
+
+# /sc:coordinator: The Project Coordinator Session
+
+`/sc:coordinator` opens the long-running session of one project. The session plans the work, creates one Orca Task per unit of work, starts one worker per Task and reads each worker's report, then waits for the person where the plan says so. It is for a person, or for a coordinator session that a script started on the person's recorded authorization. It is never a worker.
+
+This command is a skeleton. The skill fixes the layout (a file table, ten numbered waves whose refs are read one at a time, three stub-first output templates); the wave bodies arrive with later items.
+
+Terms: `Coordinator` is the working branch and worktree of the coordinator, `coordinators` is its records branch, and the session is named `COORD-<RepoName>`.
+
+## Triggers
+
+Explicit only: the user types `/sc:coordinator`. An assignment, a wake file or a message from another session is not a trigger.
+
+## Usage
+
+```text
+/sc:coordinator
+```
+
+## STOP rules (checked before Activation)
+
+Print the usage block and stop, with no write, for any argument: this version takes no flags. Flags arrive with the items that build them.
+
+## Outputs
+
+The skill writes each output file (a work report entry, an escalation, a hand-back) as a stub with all its headers first and fills it section by section, so a kill leaves a readable partial file. One result is printed last.
+
+## Boundaries
+
+**Will:**
+- Plan the work of one project, create one Orca Task per unit of work and start one worker per Task.
+- Read each worker's report, answer it by rule or escalate it to the person.
+- Read each wave's ref only when the session reaches that wave.
+- Write each output file as a stub from its template first, then fill it section by section.
+- Show the merge gate output and wait for the person's typed go.
+- Print one result last, also after a stop.
+
+**Will Not:**
+- Treat an assignment as the trigger to start work.
+- Hold a standing permission to merge or to close an issue.
+- Restart work that was handed back without a new approval from the person.
+- Interrupt a worker or answer any of its permission prompts.
+- Tag or publish a release.
+- Run as a worker.
+- Read or relay the sessions of another project.
+
+## Activation
+
+**MANDATORY**: Before executing any protocol steps, invoke:
+> Skill sc:coordinator-protocol
+
+Do NOT proceed with protocol execution using only this command file.
+The full behavioral specification is in `~/.claude/skills/sc-coordinator-protocol/SKILL.md` (the project `.claude/skills/sc-coordinator-protocol/SKILL.md` copy in a dev checkout).
+
+## Related Commands
+
+| Command | Difference |
+|---|---|
+| `/sc:issue` | Claims or files one issue; the coordinator decides which claimed issue gets a worker |
+| `/sc:closeout` | Settles one merged pull request; wave 8 of the coordinator calls it |
+| `/sc:sweep` | A read-only snapshot of a Run and its worktrees; it changes nothing |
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
