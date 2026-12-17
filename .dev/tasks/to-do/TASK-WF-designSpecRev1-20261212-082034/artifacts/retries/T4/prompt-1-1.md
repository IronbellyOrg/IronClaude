39610d7b8197675901ceb0f5bf1fa5c4fe53269b
Review one task for spec compliance.

Task brief: ## Task 4: Write the arm texts and the arm index

Depends on: Task 2

Covers: REQ-1272008

Create `.dev/issues/1272/eval/arms/<arm>/` for A1, ALT-G1, ALT-G2, ALT-G4 and ALT-GR (source section 6.7), plus `.dev/issues/1272/eval/arms/arms.json`. The A1 files are verbatim copies of the wording blocks of source sections 5.1 to 5.5 (one file per gate: brainstorm, design, workflow gate with template insert and carve-out, PR table). The ALT files for G1, G2 and GR hold exactly the one-line alternatives quoted in source section 6.7. The source quotes no wording for ALT-G4 (it says only "the line form of the PR surface"): write one checklist line of this task's own for it, mark it in the file as written by this task, and keep it to one line. Each arm folder also holds a `CANARY.txt` with one canary line that names the arm; it sits outside the files compared byte for byte. A0 has no files: it is the checked-out text at each first-parent snapshot.

Acceptance criteria:
[T4.AC1] Each A1 file equals the block it was copied from in `./source.md` (a byte comparison per block is logged in `./artifacts/t4-compare.log`); the `CANARY.txt` files are not part of that comparison.
[T4.AC2] Each ALT file holds only its one-liner (the quoted one for G1, G2 and GR; the one written by this task for G4).
[T4.AC3] `arms.json` records the sha256 of every arm file, canary files included, and a canary string per arm; the recorded hashes equal freshly computed ones (logged in `./artifacts/t4-hashes.log`).
[T4.AC4] Nothing in the arm files names a repository-source lookup path of the form `src/superclaude/`.
(AC ids: T4.AC1, T4.AC2, T4.AC3, T4.AC4)
Global constraints: - This plan implements the design in `./source.md`; the section "Revision 1" at the end of the source binds the shape of the plan. The open items of the source (the conflicts CF-1 to CF-5 and the owner decisions O-1 to O-12 in source section 7.3) stay open. A task that needs one uses the recommended default named there, says so in its output, and does not settle it.
- Owner scope go (O-1): NOT RECORDED. The go is recorded before the first task starts: a person replaces this line with the recorded go. Any edit of this plan or of the source after the first task has started stops the run (`E-PLAN-CHANGED`), so a go that arrives later needs a new package. These files change only with the go recorded: the two plugin mirrors under `plugins/superclaude/skills/sc-workflow-protocol/refs/`, `tests/skills/test_launch_contexts.py`, the folder `tests/skills/fixtures/launch_contexts/` and `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md`. A task that needs one of them and finds this line unreplaced ends blocked before it edits any of its files, and reports the missing go; the question-bank task (Task 10) is the one exception and records "skipped, go not recorded" instead.
- When a task halts or ends blocked, the outcome of the run is `partial`, the pull-request line is `Refs` and never `Fixes`, and the final message carries a `DECISION NEEDED:` line naming the blocked task. `Fixes` needs the replay, the rehearsal and the finished report all complete. The instruction to skip the submit steps belongs to the coordinator, not to this plan.
- Files under `.dev/issues/1272/eval/runner/` are written only by the named runner. No task writes, creates or edits a file there. A task whose acceptance criteria need such a file and finds it absent ends blocked.
- The six allowed product files are `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, `src/superclaude/commands/design.md`, `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`, `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` and `.github/PULL_REQUEST_TEMPLATE.md`.
- Tasks 1 to 4 write only under `.dev/issues/1272/` and under this package's `./artifacts/`.
- Re-estimated effort (risk RK-5 of the source), from the worker's effort breakdown in `.dev/issues/1272/issue-summary.md`: about 10.5 hours for product plus Phase 1 test work, and about 6 hours for the runner's model and host work. Task 11 measures the drafted product diff against the 250-changed-line assumption.
- No edit under `.dev/tasks/done/`, none to `plugins/superclaude/commands/design.md`, none to `/sc:pr-submit`, `/sc:implement`, CI, `route_floor.py` or the criteria `append` script, and no hand edit under `.claude/`; nothing under `.claude/` is staged (`make sync-dev` may regenerate it). No GitHub write: where an issue number is needed, write `issue: pending coordinator`.
- No task runs `superclaude eval run`, an `orca` or `orca-ide` command or a `claude` command. The model runs and the real-host reads belong to the named runner.
- Text inserted into an installed primitive names no repository-source lookup path (no `src/superclaude/` path inside the inserted wording).
- The answer-key labels that source section 7.3 marks as disputed (O-7) stay `unconfirmed` and out of the adoption decision.
- Each edit to an existing file re-reads the range it changes first; the line numbers in the source were read on 2026-12-12 and may have moved.
Start sha: 39610d7b8197675901ceb0f5bf1fa5c4fe53269b
Diff against the start snapshot: The full diff (unified, every added file in full) is saved at /tmp/ironclaude-batch.CtXrv7uD/rev/T4-1-1.diff; read the whole file. Touched files: .dev/issues/1272/eval/arms/A1/CANARY.txt, .dev/issues/1272/eval/arms/A1/brainstorm.md, .dev/issues/1272/eval/arms/A1/design.md, .dev/issues/1272/eval/arms/A1/pr-table.md, .dev/issues/1272/eval/arms/A1/workflow-gate.md, .dev/issues/1272/eval/arms/ALT-G1/CANARY.txt, .dev/issues/1272/eval/arms/ALT-G1/question.md, .dev/issues/1272/eval/arms/ALT-G2/CANARY.txt, .dev/issues/1272/eval/arms/ALT-G2/bullet.md, .dev/issues/1272/eval/arms/ALT-G4/CANARY.txt, .dev/issues/1272/eval/arms/ALT-G4/line.md, .dev/issues/1272/eval/arms/ALT-GR/CANARY.txt, .dev/issues/1272/eval/arms/ALT-GR/line.md, .dev/issues/1272/eval/arms/arms.json, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t4-compare.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t4-hashes.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t4-nopath.log.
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
