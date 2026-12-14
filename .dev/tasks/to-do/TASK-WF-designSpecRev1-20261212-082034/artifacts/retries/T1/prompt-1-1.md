16b3d7313bcaa1fce490df5242fdacf42f0125fa
Review one task for spec compliance.

Task brief: ## Task 1: Write the replay case file with pins, answer key and decoys

Covers: REQ-1272005

Create `.dev/issues/1272/eval/cases.json` and the fixture files under `.dev/issues/1272/eval/fixtures/` (source sections 6.1 and 6.2). Recompute the sha256 of the four historical inputs of source section 6.1 (R-980a, R-980b, R-755, R-1094, all under `.dev/tasks/done/`) and compare them with the hashes printed there; record both values, and report any mismatch instead of correcting it. Write the hand answer key before any detector exists: confirmed labels are 980 Tasks 2, 3, 9 and 11, 755 Task 2 and 1094 Tasks 3 and 4; the labels for 980 Tasks 5, 6, 7 and 14, 1094 Task 7 and pull request 988 are `unconfirmed`. Add the named cases of source section 6.2: the corrected 980 spec (K1, built from lines 228 to 251 of the historical 980 spec plus a block whose rows cite the host read for the Run id), the `--run` row case (K2), a docs-only case (K3), the false-none case (the 980 spec with a not-applicable line and `none` bullets on its Tasks 2, 3, 5, 6, 7, 9 and 11), and exactly three scored decoys: a near-miss plan picked from the `.dev/tasks/done/` pool by a stated rule that does not use any detector, a synthetic web-app plan and a synthetic docs-only plan from outside this repository.

Acceptance criteria:
[T1.AC1] `.dev/issues/1272/eval/cases.json` parses as JSON and holds, for each of the four historical inputs, the path, the pinned hash from source section 6.1 and the recomputed hash; a mismatch, if any, is listed in `./artifacts/t1-pins.log` and not hidden.
[T1.AC2] The answer key separates confirmed from `unconfirmed` labels exactly as listed above, and its sha256 is recorded in `cases.json` before any detector file exists in `.dev/issues/1272/eval/`.
[T1.AC3] The fixtures for K1, K2, K3, the false-none case (with the seven task numbers above) and the three decoys exist under `.dev/issues/1272/eval/fixtures/`, each pinned by sha256 in `cases.json`; the decoy count is 3, so the decoy-cost denominator is 9 runs at 3 runs each, and the pick rule for the near-miss plan is written beside it.
[T1.AC4] `git status --porcelain .dev/tasks/done` prints nothing after the task (historical files unchanged); the output is saved in `./artifacts/t1-done-status.log`.
(AC ids: T1.AC1, T1.AC2, T1.AC3, T1.AC4)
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
Start sha: 16b3d7313bcaa1fce490df5242fdacf42f0125fa
Diff against the start snapshot: The full diff (unified, every added file in full) is saved at /tmp/ironclaude-batch.CtXrv7uD/rev/T1-1-1.diff; read the whole file. Touched files: .dev/issues/1272/eval/answer-key.json, .dev/issues/1272/eval/cases.json, .dev/issues/1272/eval/fixtures/decoy1-near-miss.md, .dev/issues/1272/eval/fixtures/decoy2-web-app.md, .dev/issues/1272/eval/fixtures/decoy3-docs-only.md, .dev/issues/1272/eval/fixtures/false-none-980/plan.md, .dev/issues/1272/eval/fixtures/false-none-980/spec.md, .dev/issues/1272/eval/fixtures/k1-corrected-980.md, .dev/issues/1272/eval/fixtures/k2-run-row.md, .dev/issues/1272/eval/fixtures/k3-docs-only.md, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t1-done-status.log, .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t1-pins.log.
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
