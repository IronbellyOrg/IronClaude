17e647d83bd2e903ef492f043852328f12040154
Review one task for spec compliance.

Task brief: ## Task 2: Mark Wave 9 as built in SKILL.md and the 782 layout test

Depends on: Task 1

In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, change the sentence "Wave 0 is built; every other wave's body is left to a later item" so it says waves 0 and 9 are built (issues 785 and 784), and update the Wave 9 row's ending check only if it no longer matches the ref. In `tests/skills/test_coordinator_protocol.py` set `BUILT_WAVES = {0, 9}` and extend its comment; the scaffold assertions then apply to the other eight refs only. Run `make sync-dev`.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_coordinator_guide_load.py -v` passes.
- `make verify-sync` exits 0.

Global constraints: - This branch is stacked on the branch of pull request 1124 (issue 782), which already holds the coordinator skill layout: Wave 9 is a row of the wave table in `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its ref `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` is a scaffold. Edit that ref and that row; add no second final wave and no new template file.
- The 782 layout test `tests/skills/test_coordinator_protocol.py` binds the layout: every template is named by a wave and listed in `WRITING_WAVES`, a scaffold ref is at most 25 lines and says "Scaffolding", a built ref is at most 60 lines (`BUILT_WAVES`, `MAX_BUILT_REF_LINES`), each ref names an owning issue (`issue NNN`), carries a `Template:` line equal to its wave-table cell, and uses no dash characters (en or em), no git or gh write verb, no `src/superclaude/` path and no `E-` token missing from the SKILL.md error table. Keep every one of those rules.
- The block is a separate coordinator block in the closeout style (`src/superclaude/skills/sc-closeout-protocol/templates/result.md`). It is not the FR-26 JSON verb schema and not a copy of the closeout fields (no verdict, merge_commit, audit, entry or task keys).
- Do not add a `round` field (waits for issue 799) or a `Run id` field (waits for issue 786).
- The stop code is the one issue 783 defines; until it lands, name the codes already in the SKILL.md error table (`E-COORD-NO-GUIDE`, `E-COORD-NOT-A-PERSON-SESSION`, `E-COORD-REF-MISSING`, `E-COORD-TEMPLATE-MISSING`) and say the list is provisional.
- Edit only `src/superclaude/` and `tests/`. Run `make sync-dev` and stage the `src/` side only, never anything under `.claude/`. Installed primitives never name `src/superclaude/...` paths; use `~/.claude/skills/sc-coordinator-protocol/...` in skill text.
Start sha: 17e647d83bd2e903ef492f043852328f12040154
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index 0891cbcbe..525247914 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:coordinator-protocol
-description: "Behavioral protocol skeleton for /sc:coordinator: the long-running session of one project that plans work, starts one worker per Task and reads each worker's report. This version holds the layout (a file table, a table of numbered waves whose refs are read one at a time, three stub-first output templates) and the built Wave 0, which loads the running Orca's own orchestration guide and stops if it cannot be read; the other wave bodies arrive with later items."
+description: "Behavioral protocol skeleton for /sc:coordinator: the long-running session of one project that plans work, starts one worker per Task and reads each worker's report. This version holds the layout (a file table, a table of numbered waves whose refs are read one at a time, three stub-first output templates) the built Wave 0, which loads the running Orca's own orchestration guide and stops if it cannot be read, and the built result block of Wave 9; the other wave bodies arrive with later items."
 allowed-tools: Read, Write, Edit, Bash
 ---
 
@@ -12,7 +12,7 @@ mcp-servers: []
 
 # /sc:coordinator protocol
 
-The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation section that makes the session load this skill before any other output; the project `.claude/commands/sc/coordinator.md` copy serves a dev checkout. This skill fixes the layout of the coordinator's runtime workflow. Wave 0 is built; every other wave's body is left to a later item, and its ref says so in its own text.
+The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation section that makes the session load this skill before any other output; the project `.claude/commands/sc/coordinator.md` copy serves a dev checkout. This skill fixes the layout of the coordinator's runtime workflow. Waves 0 and 9 are built (the guide loader, and the result block printed last); every other wave's body is left to a later item, and its ref says so in its own text.
 
 `<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-coordinator-protocol/` when installed; the project `.claude/skills/sc-coordinator-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.
 
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
index 2d457837c..2c7bdfa46 100644
--- a/tests/skills/test_coordinator_protocol.py
+++ b/tests/skills/test_coordinator_protocol.py
@@ -24,8 +24,8 @@ WRITING_WAVES = {
 }
 WAVE_COUNT = 10
 MAX_REF_LINES = 25
-# Waves whose body is built (issue 785 built wave 0); every other ref is a short scaffold.
-BUILT_WAVES = {0}
+# Waves whose body is built (issue 785 built wave 0, issue 784 built the wave 9 result block); every other ref is a short scaffold.
+BUILT_WAVES = {0, 9}
 MAX_BUILT_REF_LINES = 60
 MAX_SKILL_LINES = 200
 


Codegraph context
index_state: not-fresh
checked_at: see artifacts/codegraph.md
worktree_root: this worktree
projectPath: this worktree
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependents outside the diff were found beyond the tests named in the plan.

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
