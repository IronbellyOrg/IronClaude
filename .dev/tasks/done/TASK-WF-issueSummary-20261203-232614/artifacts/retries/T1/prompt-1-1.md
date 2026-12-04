62f86876adcf9f452606b9b4f860a13bc8cc522f
Review one task for spec compliance.

Task brief: T1 = "Task 1: Add the Allowed Orca commands table to the coordinator skill". Body: Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`: insert a new section `## Allowed Orca commands` after the sentence that ends the `## Waves` table ("The wave names are labels ...") and before `## Stub-first output files`. Open it with a short rule: every Orca command named anywhere in the skill folder must be a row of this table; a found command matches a row when it starts with the row's words; `orca` and `orca-ide` are read as the same command; a lowercase `orca` followed by a space starts a command in text, so prose says "Orca"; denied commands are kept in the test, not written out in skill text; Run verbs added by issue 786 become rows when they land. The table has the columns `Command`, `Run by`, `Where` and `Condition`, with two rows: `orca skills get orchestration` (coordinator, Wave 0 and `scripts/load-guide.sh`, no condition) and `orca orchestration worker-start` (coordinator, Wave 2 and `refs/start-worker.md`, only after Wave 0 succeeded). Keep the section after the Wave 0 heading so `check_ordering` in `tests/skills/test_coordinator_startup_contract.py` still sees no dispatch verb before it. Edit `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` line 6: replace the partial command "`orca orchestration` check and wait" with plain wording ("Orca's check and wait verbs of the orchestration family"), keeping "Scaffolding", the owning-issue line and the template line, so the scan never reads an incomplete command.
AC ids and text:
T1.AC1: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` has a `## Allowed Orca commands` table of exactly two data rows, stays under 200 lines, and contains no write verb of `WRITE_VERB_RE`, no `src/superclaude/` path and no occurrence of "interrupt" (case-insensitive) outside `## Will Not Do`; the existing Will Not Do bullets stay (B1).
T1.AC2: `refs/watch.md` no longer contains a lowercase `orca` followed by a space, still has "Scaffolding" and at most 25 lines.
T1.AC3: `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_coordinator_guide_load.py tests/skills/test_coordinator_return_contract.py tests/commands/test_coordinator_command.py -q` passes unchanged, which keeps `check_file_table`, `check_wave_table`, `check_refs`, `check_text_rules`, `check_ordering` and `check_boundaries` green.
T1.AC4: `make sync-dev` followed by `make verify-sync` passes, and `git status --short` shows nothing staged under `.claude`.
Global constraints: ## Constraints of the plan: (1) Owner option C only: one table and one scan. No per-step command lists, no `refuse(argv)` function, no change to the runtime launch guard, the observer or the sweep lists, and no wave body is built. (2) The check is static text lint. A pass does not prove that a live worker or owner approval exists; runtime identity stays with the worker contract and the guards. (3) Reuse the readers of `tests/skills/test_coordinator_protocol.py` (`_skill_md`, `_section`, `_files`, the `check_codes` text-reading pattern and the copy-and-break negative tests). Do not add a second scanner module. (4) `src/superclaude/core/WORKER-CONTRACT.md` lets the coordinator type one copy with `orca terminal send` under its idle-prompt rules (A1b, A3). No wave body of the skill uses it today (Wave 5 is scaffolding), so the deny entry rejects every `terminal send` in the skill folder until the wave that builds it adds a narrower form and its table row. (5) Edit only `src/superclaude/` and `tests/`; run `make sync-dev` and stage nothing under `.claude`. (6) Do not add a bullet to `## Will Do` or `## Will Not Do` in the skill: `tests/commands/test_coordinator_command.py` requires them to equal the command's bullets.
Start sha: 62f86876adcf9f452606b9b4f860a13bc8cc522f
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -69,6 +69,15 @@ (after line 70, "The wave names are labels taken from the plan flow; ...")
+## Allowed Orca commands
+
+Every Orca command named anywhere in this skill folder (this file, `refs/`, `templates/` and `scripts/`) must be a row of this table, and a test checks it. A command found in text matches a row when it starts with the row's words. `orca` and `orca-ide` count as the same command. A command in text is a lowercase `orca` followed by a space, so prose says "Orca". The short deny list is kept in the test, not written out here. Run commands that issue 786 adds become rows when they land.
+
+| Command | Run by | Where | Condition |
+|---|---|---|---|
+| `orca skills get orchestration` | coordinator | Wave 0 and `scripts/load-guide.sh` | none |
+| `orca orchestration worker-start` | coordinator | Wave 2 and `refs/start-worker.md` | only after Wave 0 succeeded |
+
(followed by the unchanged line "## Stub-first output files")
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
@@ -3,6 +3,6 @@ line 6
-Commands: `superclaude coordinator answer-check`, `superclaude coordinator escalate`, `orca orchestration` check and wait (SPEC FR-26, FR-37; verbs not built yet).
+Commands: `superclaude coordinator answer-check`, `superclaude coordinator escalate`, Orca's check and wait verbs of the orchestration family (SPEC FR-26, FR-37; verbs not built yet).
(no other file changed; the live files are in the working tree, read them for line numbers)
Codegraph context: index_state: fresh; checked_at: 2026-12-03T23:48:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-787; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-787. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff (Grep/Read floor, Q2b): tests/skills/test_coordinator_protocol.py (check_file_table, check_wave_table, check_skill_md and check_text_rules read SKILL.md and the folder), tests/skills/test_coordinator_startup_contract.py (check_ordering), tests/commands/test_coordinator_command.py (check_boundaries).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
