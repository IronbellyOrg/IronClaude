f6a6a0d47db337664cdcec629c06577442b42c20
Review one task for spec compliance.

Task brief: 
T3 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 3: Create SKILL.md with the file table, the wave table and the boundary lists

Depends on: Task 1, Task 2

Create `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` modelled on `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: frontmatter (`name: sc:coordinator-protocol`, a one-sentence description, `allowed-tools: Read, Write, Edit, Bash`), a `## Files of this skill` table (rows written as `| \`path\` | loaded or used |`, skill-relative, one row per file of Tasks 1 and 2 plus `SKILL.md` is not listed, as in closeout), a `## Waves` section holding a table with the columns Wave, Name, Ref, Commands, Template, Ends when (rows 0 to 9, the ref column naming `refs/<name>.md`, the template column a `templates/<name>.md` path or `none`, every row a non-empty ending check), one line saying each ref is read only when the session reaches that wave, a stub-first rule (write the template copy first with `Status: incomplete`, fill sections one by one, change the status last), `## Will Do` and `## Will Not Do` lists drawn from SPEC FR-24 to FR-26 and the constraints above, and a short `## Error handling` table (STOP code, when, what the session does next) holding only codes this skeleton can name, prefixed `E-COORD-`. The text names the command file `~/.claude/commands/sc/coordinator.md` and states that the Activation section is there. Under 200 lines. Source rows: S04-F5, S04-F8, S04-F12, issue done-when.

Acceptance criteria:
T3.AC1: `SKILL.md` lists every file under the skill folder (except itself) in the file table and every wave 0 to 9 in the wave table with an existing ref, a template or `none`, and an ending check.
T3.AC2: Each of the three templates is named by at least one wave row, and each wave row that names a template is one that writes a file. The writing waves are 5 (`templates/escalation.md`), 8 (`templates/handoff.md`) and 9 (`templates/entry.md`); every other row names `none` (M3).
T3.AC3: `SKILL.md` contains no `src/superclaude/` path and no standing-merge, standing-close or interrupt instruction.
T3.AC4: The `E-COORD-` codes in the error table are the only `E-` tokens in the skill folder.
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: f6a6a0d47db337664cdcec629c06577442b42c20
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
new file mode 100644
index 000000000..905516e4e
--- /dev/null
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -0,0 +1,85 @@
+---
+name: sc:coordinator-protocol
+description: "Behavioral protocol skeleton for /sc:coordinator: the long-running session of one project that plans work, starts one worker per Task and reads each worker's report. This version holds the layout only: a file table, a table of numbered waves whose refs are read one at a time, and three stub-first output templates; the wave bodies arrive with later items."
+allowed-tools: Read, Write, Edit, Bash
+---
+
+<!-- Extended metadata (for documentation, not parsed):
+category: workflow
+complexity: advanced
+mcp-servers: []
+-->
+
+# /sc:coordinator protocol
+
+The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation section that makes the session load this skill before any other output; the project `.claude/commands/sc/coordinator.md` copy serves a dev checkout. This skill is a skeleton: it fixes the layout of the coordinator's runtime workflow and leaves each wave's body to a later item. Every ref below says so in its own text.
+
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-coordinator-protocol/` when installed; the project `.claude/skills/sc-coordinator-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.
+
+## Files of this skill
+
+| Path (skill-relative) | Loaded or used |
+|---|---|
+| `refs/orca-guide.md` | wave 0 only: the slot where Orca's own orchestration guide is learned |
+| `refs/wake.md` | wave 1 only: read the wake, save the state, then answer it |
+| `refs/start-worker.md` | wave 2 only: start one worker for one issue |
+| `refs/plan-approval.md` | wave 3 only: the person's approval of the worker's plan |
+| `refs/chain.md` | wave 4 only: the chain of commands handed to the worker |
+| `refs/watch.md` | wave 5 only: answer worker questions by rule or escalate |
+| `refs/pull-request.md` | wave 6 only: open the pull request through the person's session and watch it |
+| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go |
+| `refs/closeout.md` | wave 8 only: settle the merged pull request, hand back work that is not done |
+| `refs/return-contract.md` | wave 9 only: write the report entry and print the result |
+| `templates/entry.md` | wave 9: the stub of the work report entry |
+| `templates/escalation.md` | wave 5: the stub of an escalation to the person |
+| `templates/handoff.md` | wave 8: the stub of a hand-back of work that is not done |
+
+## Waves
+
+Run the waves in order. Each ref is read only when the session reaches that wave; no wave body lives in this file. The commands named in a wave row are the planned ones; a verb marked "not built" in its ref does not exist yet.
+
+| Wave | Name | Ref | Commands | Template | Ends when |
+|---|---|---|---|---|---|
+| 0 | Orca guide slot | `refs/orca-guide.md` | none yet (issue 785 names them) | none | Orca's orchestration guide has been read and its commands are known |
+| 1 | Wake and adopt | `refs/wake.md` | `superclaude coordinator wake-check`, `state`, `wake-ack` | none | the issue state is saved and the ack is written after it |
+| 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
+| 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the person's own approval is recorded, then the worker goes on |
+| 4 | Hand the worker its chain | `refs/chain.md` | `superclaude coordinator plan-check` | none | the worker holds a chain that names the filed plan |
+| 5 | Watch the worker | `refs/watch.md` | `superclaude coordinator answer-check`, `escalate` | `templates/escalation.md` | every worker question is answered by rule or sits in a filed escalation |
+| 6 | Pull request | `refs/pull-request.md` | `/sc:pr-submit --monitor 3` in a person-opened session, `superclaude coordinator state` | none | the person's go is recorded and the pull request is open and watched |
+| 7 | Merge gate | `refs/merge-gate.md` | `superclaude coordinator merge-gate`, `merge` | none | the gate output is shown and the person's typed go for that one pull request is recorded |
+| 8 | Closeout and hand-back | `refs/closeout.md` | `/sc:closeout`, `superclaude coordinator audit`, `handback` | `templates/handoff.md` | closeout ran only under a go that names the close and every not-done issue is handed back for re-approval |
+| 9 | Return contract | `refs/return-contract.md` | `superclaude coordinator report-entry` | `templates/entry.md` | the entry is complete and one result is printed last |
+
+The wave names are labels taken from the plan flow; a later item may rename a wave as long as its row still names an existing ref, a template or `none`, and an ending check.
+
+## Stub-first output files
+
+Every output file (entry, escalation, hand-back) is written as a copy of its template first, with the first line `Status: incomplete` and every section header in place. The session fills the sections one by one and changes the first line to `Status: complete` last. A kill leaves a readable partial file whose first line says it is incomplete; a re-run finishes that file in place and never starts a second one.
+
+## Error handling
+
+| Code | When | What the session does next |
+|---|---|---|
+| `E-COORD-NOT-A-PERSON-SESSION` | the session was started as a worker by Orca | stop before any wave and print that the coordinator is never a worker |
+| `E-COORD-REF-MISSING` | a ref named in the wave table cannot be read at its wave | stop at that wave, name the file and escalate |
+| `E-COORD-TEMPLATE-MISSING` | a template named in the wave table cannot be read when its wave writes a file | stop at that wave, name the file and escalate |
+
+## Will Do
+
+- Plan the work of one project, create one Orca Task per unit of work and start one worker per Task.
+- Read each worker's report, answer it by rule or escalate it to the person.
+- Read each wave's ref only when the session reaches that wave.
+- Write each output file as a stub from its template first, then fill it section by section.
+- Show the merge gate output and wait for the person's typed go.
+- Print one result last, also after a stop.
+
+## Will Not Do
+
+- Treat an assignment as the trigger to start work.
+- Hold a standing permission to merge or to close an issue.
+- Restart work that was handed back without a new approval from the person.
+- Interrupt a worker or answer any of its permission prompts.
+- Tag or publish a release.
+- Run as a worker.
+- Read or relay the sessions of another project.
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
