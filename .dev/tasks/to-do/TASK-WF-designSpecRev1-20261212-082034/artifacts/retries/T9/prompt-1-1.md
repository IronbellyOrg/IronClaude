8c7887060b38bc804399aa8f4aa32f65796b71fa
Review one task for spec compliance.

Task brief: ## Task 9: Add the start-state rule and the delivery-evidence carve-out to the three template copies

Depends on: Task 8

Covers: REQ-1272002, REQ-1272003

Edit `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` and `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` identically, per source section 5.3, when the workflow-gate entry of the decision section selects the full form: the start-state authoring rule inserted after the `Covers:` rule, and the replacement of the "no separate verify tasks" line with the version that adds the narrow exception. When the entry selects the one-liner or NO ADOPTION, the three copies stay unchanged and the report says so. This task needs the owner scope go (the plugin mirror); with the Constraints line unreplaced it ends blocked before editing.

Acceptance criteria:
[T9.AC1] The three copies are byte-identical in every branch (`cmp` output in `./artifacts/t9-cmp.log`); for the one-liner and NO ADOPTION they equal their parent text.
[T9.AC2] For the full form the comment keeps the words `executor-owned`, `./artifacts/` and `repo-relative`; the carve-out says a final task that runs the shipped command unchanged in a start state named by the Source's `## Launch contexts` block is delivery evidence, changes no file outside `./artifacts/`, and the bans on generic verification-only tasks, plan checkboxes and status fields remain.
[T9.AC3] `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/unit/test_cli_install.py -q` passes (log in `./artifacts/t9-tests.log`).
(AC ids: T9.AC1, T9.AC2, T9.AC3)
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
Start sha: 8c7887060b38bc804399aa8f4aa32f65796b71fa
Diff against the start snapshot: The full diff (unified, every added file in full; the runner's own folder .dev/issues/1272/eval/runner/ is left out of it, read the runner files directly) is saved at /tmp/ironclaude-batch.J4LXCXHE/rev/T9-1-1.diff; read the whole file. Touched files: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t9-cmp.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t9-tests.log. Context from the executor: The workflow gate entry of the decision section (`.dev/issues/1272/eval-report.md` line 71) is NO ADOPTION, so the executor edited none of the three template copies. As for Task 8, the executor read the go requirement ("needs the owner scope go ... with the Constraints line unreplaced it ends blocked before editing") as applying only where an edit of a go-gated file is due; here no file is edited. The AC for NO ADOPTION asks that the three copies equal their parent text and are byte-identical. Logs are in the package artifacts folder .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/ (t9-cmp.log, t9-tests.log).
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
