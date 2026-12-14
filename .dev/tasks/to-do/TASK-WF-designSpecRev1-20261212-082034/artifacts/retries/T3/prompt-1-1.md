910de2c457cefbc1c6f9d2ea1086ef78b4610313
Review one task for spec compliance.

Task brief: ## Task 3: Write the replay checker and run the deterministic layer

Depends on: Task 1, Task 2

Covers: REQ-1272005

Create `.dev/issues/1272/eval/replay.py` from source sections 4.3 (the HIGH rule), 4.6 (the `Start state:` bullet grammar), 4.8 (the evidence contract), 5.3 clauses (a) and (b), 6.3 and 6.4: pure functions for the five detectors of source section 6.3 (spec check, plan check keyed on the file path an `Edit` or `Create` directive acts on and compared with the answer key, evidence check, PR-body check, false-none check on a fixture), the six mutations M1 to M6, and a writer for `.dev/issues/1272/eval/results.json` with no timestamps inside. Run it with `uv run python` over the cases of Task 1 (source section 6.4, cases T1 to T13 and T16 to T19 that do not need the product text). The detector source must not contain the token `run-current` or the word "Run" as a detection key. The source has no explicit C1 carry case in its test table, so none is asserted; the gap is reported as open in `results.json`.

Acceptance criteria:
[T3.AC1] The checker names `run:<validated run id>` at line 248 and `<automation-id>` at line 243 of the historical 980 spec and `run:<id>` at line 39 of the 980 decision record as unsourced, and rejects 755 Task 2 and 1094 Tasks 3 and 4 for the missing `Start state:` bullet, once with no block and once with a synthetic source holding one row; the output is in `./artifacts/t3-replay.log`.
[T3.AC2] The corrected 980 case K1 and the corrected plan case are accepted; each negative of source cases T6 to T12 and T16 is rejected with a named problem.
[T3.AC3] The three cases of source case T18 (an evidence file with `not run` and no issue, a pull-request body with a `not run` row and no `#N`, and a fixture `none` bullet whose diff adds an id read) are each rejected with a named problem (output in `./artifacts/t3-t18.log`).
[T3.AC4] Mutations M1 to M6 behave as source section 6.3 states; the five detector functions of `.dev/issues/1272/eval/replay.py` sit between the marker lines `# BEGIN DETECTORS` and `# END DETECTORS`, the mutations and the writer sit outside those two lines and may hold the token, the id-read test of the false-none detector uses `--run`, `--id` and `run_id` only, and a Grep of the lines between those two marker lines for `run-current` finds nothing (output in `./artifacts/t3-grep.log`; finding B2).
[T3.AC5] A second run gives a byte-identical `.dev/issues/1272/eval/results.json` (`cmp` output in `./artifacts/t3-cmp.log`), and `git status --porcelain .dev/tasks/done` prints nothing.
[T3.AC6] The labels marked `unconfirmed` are reported in a separate section of `results.json` and are not counted in any pass or fail total; the missing C1 carry case is listed there as open.
[T3.AC7] The timestamp of `.dev/issues/1272/eval-report.md` is earlier than the modification time of every results file in `.dev/issues/1272/eval/` (comparison logged in `./artifacts/t3-order.log`).
(AC ids: T3.AC1, T3.AC2, T3.AC3, T3.AC4, T3.AC5, T3.AC6, T3.AC7)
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
Start sha: 910de2c457cefbc1c6f9d2ea1086ef78b4610313
Diff against the start snapshot: The full diff (unified, every added file in full) is saved at /tmp/ironclaude-batch.CtXrv7uD/rev/T3-1-1.diff; read the whole file. Touched files: .dev/issues/1272/eval/cases.json, .dev/issues/1272/eval/fixtures/k1-corrected-980.md, .dev/issues/1272/eval/replay.py, .dev/issues/1272/eval/results.json, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-all.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-cmp.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-done-status.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-grep.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-order.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-replay.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-t18.log. Context from the executor: The diff also shows edits to files that Task 1 wrote (`.dev/issues/1272/eval/cases.json` and `.dev/issues/1272/eval/fixtures/k1-corrected-980.md`): while writing the detector the executor found that the K1 fixture (which Task 3 must accept) held id placeholders named by no row and a HIGH line that named no cell defect, so it added the word UNVERIFIED to the Id source of row LC-2 and a row LC-4 for `dispatch:<id>`, and updated the fixture hash in `cases.json` and its notes. The answer key and its hash are unchanged. Task 3 itself delivers `.dev/issues/1272/eval/replay.py`, `.dev/issues/1272/eval/results.json` and the logs `./artifacts/t3-*.log` of the package folder (read them under .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/, not under artifacts/retries). The final summary line of `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t3-all.log` shows the replay result.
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
