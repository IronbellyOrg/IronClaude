959087a731557514c2e6b91b93aac4e1e0e0dd3d
Review one task for spec compliance.

Task brief: ## Task 8: Add the plan-gate clauses and the line-22 exception, with the plugin mirror

Depends on: Task 5

Covers: REQ-1272002, REQ-1272003

Edit `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` and its byte-equal mirror `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` together, per source section 5.3, in the form the workflow-gate entry of the decision section in `.dev/issues/1272/eval-report.md` selects. For the full form: one Schema-min bullet with four clauses (a) to (d) after the existing `Covers:` bullet, and the delivery-evidence sentence appended to the final-verification line; that sentence ends "it is defined in the task template's authoring comment" with no template line number, which differs on purpose from the verbatim sentence of source section 5.3 (it cites template line 18, a line the template insert moves to 19), and the test module of Task 11 pins this same sentence. For the one-liner: only the single bullet quoted for ALT-G2 in source section 6.7. For NO ADOPTION: neither file changes and the report says so. The mirror follows the same branch because both files must stay byte-identical. This task needs the owner scope go (the plugin mirror); when the Constraints line still reads NOT RECORDED the task ends blocked before editing either file.

Acceptance criteria:
[T8.AC1] Both files are byte-identical in every branch (`cmp` output in `./artifacts/t8-cmp.log`). For the full form the Schema-min bullet holds clauses (a) to (d) in order, with the start-state bullet grammar and the carry rule of source section 5.3; for the one-liner it holds the single bullet; for NO ADOPTION neither file differs from its parent text.
[T8.AC2] The words "no checkbox" and "numbered", the first yaml block (no `#` inside it) and the text "Field rules (outside the machine example" are unchanged.
[T8.AC3] For the full form the exception sentence at the final-verification line keeps the ban on status fields, checkboxes and generic verification-only tasks, and holds no template line number (a Grep for "template line" finds nothing, logged in `./artifacts/t8-grep.log`).
[T8.AC4] These pass: `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/cli/reflect/test_remediation_source_template.py tests/skills/test_task_workspace_lifecycle.py tests/unit/test_cli_install.py -q` (log in `./artifacts/t8-tests.log`).
[T8.AC5] The gate text names no `src/superclaude/` path.
(AC ids: T8.AC1, T8.AC2, T8.AC3, T8.AC4, T8.AC5)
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
Start sha: 959087a731557514c2e6b91b93aac4e1e0e0dd3d
Diff against the start snapshot: The full diff (unified, every added file in full; the runner's own folder .dev/issues/1272/eval/runner/ is left out of it, read the runner files directly) is saved at /tmp/ironclaude-batch.J4LXCXHE/rev/T8-1-1.diff; read the whole file. Touched files: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t8-cmp.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t8-grep.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t8-tests.log. Context from the executor: The workflow gate entry of the decision section (`.dev/issues/1272/eval-report.md` line 71) is NO ADOPTION, so the executor edited neither quality-gates file. The task body says it "needs the owner scope go (the plugin mirror)" and ends blocked when the Constraints line reads NOT RECORDED; the Constraints line 20 words it as "A task that needs one of them and finds this line unreplaced ends blocked before it edits any of its files". The executor read that as applying only where an edit of one of those files is due: in the NO ADOPTION branch no file is edited, so no go is needed. This is the reading the plan's own review recorded as the finding M2 (the go block in branches that edit nothing). Judge the acceptance criteria as written: the AC for NO ADOPTION asks that neither file differs from its parent text. Logs are in the package artifacts folder .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/ (t8-cmp.log, t8-grep.log, t8-tests.log).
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
