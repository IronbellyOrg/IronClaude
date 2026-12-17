2d8416ade98b19518134959a81e8806f1fa50094
Review one task for spec compliance.

Task brief: ## Task 5: Write the per-gate decision, then apply the selected form of the brainstorm gate

Depends on: Task 3, Task 4

Covers: REQ-1272001

First, before any product edit, read `.dev/issues/1272/eval/runner/layer-m-results.json` and `.dev/issues/1272/eval/runner/host-reads.md`; both are written by the named runner (this is the wait of source section 7.1, folded into this task). Apply the adoption rule of `.dev/issues/1272/eval-report.md` (source section 6.8) and fill the decision section of that report: one entry per gate (brainstorm, design, workflow gate, pull-request table), each full form, one-liner or NO ADOPTION, with the cells and the rule that decided it. The real-host line (GR) is kept whatever the outcome. Then edit `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` per source section 5.1, in the form the brainstorm entry selects. For the full form the four edits of section 5.1 apply: the table block in the seed-brief template between the success-criteria and open-questions sections, the new step 5a, the Wave 3 restore text after the copy, and the Edit permission row. For the one-liner this file takes none of the four edits (the one-liner goes into the design command in Task 6, and into the question bank in Task 10). For NO ADOPTION nothing changes and the report says so.

Acceptance criteria:
[T5.AC1] Both runner files exist, name the runner and carry session or transcript ids; if either is absent the task ends blocked, the decision section stays scaffolding and the skill file is unchanged.
[T5.AC2] The decision section holds one entry for each of the four gates, each full form, one-liner or NO ADOPTION, with the cells and the adoption rule that decided it, written from the two runner files.
[T5.AC3] When the brainstorm entry is full form: when this task ends, the report's modification time is earlier than that of the skill file (the comparison saved in `./artifacts/t5-order.log` is the evidence for this check, and later edits of the report do not change it, finding B1); the template block, step 5a, the Wave 3 restore sentence and the Edit permission row are present with the wording of source section 5.1, and the frontmatter `adversarial_status` handling and the return-contract block are unchanged (a diff check shows no removed contract line, logged in `./artifacts/t5-diff.log`).
[T5.AC4] When the brainstorm entry is full form: the gate raises a blank or "assumed" id-source cell as a HIGH open item and does not accept it as a validated source; the step 5a wording says so, with the rule that an unread source is never written.
[T5.AC5] When the entry is one-liner or NO ADOPTION: the skill file is unchanged (`git diff --stat` of the file is empty, logged in `./artifacts/t5-unchanged.log`) and the report says which.
[T5.AC6] In every branch the text "**Invoke**: `Skill sc-adversarial-protocol`" is still present, and these tests pass: `uv run pytest tests/skills/test_brainstorm_protocol.py tests/adversarial/test_scoring_contract_376.py tests/skills/test_primitive_dual_surface_lookup.py tests/skills/test_codegraph_adoption.py tests/skills/test_tier2_tavily_consistency.py -q` (log in `./artifacts/t5-tests.log`).
[T5.AC7] When an edit is made, the inserted wording holds no `src/superclaude/` lookup path (Grep output in `./artifacts/t5-grep.log`).
(AC ids: T5.AC1, T5.AC2, T5.AC3, T5.AC4, T5.AC5, T5.AC6, T5.AC7)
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
Start sha: 2d8416ade98b19518134959a81e8806f1fa50094
Diff against the start snapshot: The full diff (unified, every added file in full) is saved at /tmp/ironclaude-batch.CtXrv7uD/rev/T5-1-1.diff; read the whole file. Touched files: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t5-blocked.log. Context from the executor: The executor found that both runner files named by the task are absent (`.dev/issues/1272/eval/runner/layer-m-results.json` and `host-reads.md`; the folder does not exist; see `t5-blocked.log` in the package artifacts folder .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/). The plan's Constraints forbid any task from writing under `.dev/issues/1272/eval/runner/`, so the executor wrote nothing else: the diff is the log only, the decision section of `.dev/issues/1272/eval-report.md` is unchanged and the skill file is unchanged. Judge each AC against the live files as written; do not give credit for a decision the files do not hold.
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
