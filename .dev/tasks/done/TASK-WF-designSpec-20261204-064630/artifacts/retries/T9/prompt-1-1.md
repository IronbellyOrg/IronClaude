fb95fb7d56e32159830678fcc865d65850022863
Review one task for spec compliance.

Task brief: ## Task 9: Add the full-chain live-test record section

Depends on: Task 6

In `docs/designs/issue-watcher-live-test.md` add a section "Full-chain live test (issue 770)" after the existing retry parts and before `Not observed`. It holds the procedure of source section 10 and the table of seven rows (cron tick, claim, listing, adoption, run worker, result, complete), each with the evidence to record and the verdict `Not observed`, plus the statements that Parts A and B cover only launch and replay and that closed issues 755, 590, 761 and 450 are not evidence, and that if no scheduled wake exists the wake is started by hand and the cron-tick row is not met (issue 757 owns the schedule). Leave every existing section unchanged.

Acceptance criteria:
- The section lists all seven rows with their evidence sources (cron job id and audit cycle line; `dispatch.json` entry and audit decision line; the `pending-list` output of the first wake that showed the row; the `adopt-create` and `adopt-mark` results; the `worker-start` receipt with Dispatch and Run ids read from Orca; the `files` row and the rename to `result.done`; the printed closed word of `issue-pipeline complete` and the result comment marker) and every verdict reads `Not observed`.
- The file's existing sections and its first-paragraph statement that the live test has not been run are unchanged.
- Full regression for the plan: `uv run pytest tests/issue_pipeline tests/issue_watch tests/skills tests/cli tests/sweep -q` passes, `make lint` is clean, and after `make sync-dev` the command `make verify-sync` passes.

AC ids (source order):
T9.AC1: The section lists all seven rows with their evidence sources (cron job id and audit cycle line; `dispatch.json` entry and audit decision line; the `pending-list` output of the first wake that showed the row; the `adopt-create` and `adopt-mark` results; the `worker-start` receipt with Dispatch and Run ids read from Orca; the `files` row and the rename to `result.done`; the printed closed word of `issue-pipeline complete` and the result comment marker) and every verdict reads `Not observed`.
T9.AC2: The file's existing sections and its first-paragraph statement that the live test has not been run are unchanged.
T9.AC3: Full regression for the plan: `uv run pytest tests/issue_pipeline tests/issue_watch tests/skills tests/cli tests/sweep -q` passes, `make lint` is clean, and after `make sync-dev` the command `make verify-sync` passes.
Global constraints: ## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.
Start sha: fb95fb7d56e32159830678fcc865d65850022863
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-live-test.md b/docs/designs/issue-watcher-live-test.md
index d4e9d06f9..ce96c6878 100644
--- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -133,6 +133,33 @@ U2: PASS (normal launch, 2026-12-02 19:28 to 19:30 UTC, disposable issue 1098, n
 
 Still NOT RUN: U5, U9 and U11 (they need the Orca restart, planned for the end of the work; the owner said wait). The retry gate `AUTO_RETRY_ALLOWED` stays False: it needs a recorded PASS for U1, U2 and U9; U1 and U2 now have one, and only U9 is missing. Nothing in this record opens it.
 
+## Full-chain live test (issue 770)
+
+**Not run.** This section is the record that is ready to receive the full-chain run: cron tick, claim, listing, adoption, Run worker, result and `issue-pipeline complete`. No row below has been observed, so every verdict reads `Not observed` until a run produces the evidence named for it.
+
+What the earlier parts do and do not cover:
+
+- Parts A and B above cover only the launch and the replay of a launch. They say nothing about the listing, the adoption, a worker run, a result file or the completion.
+- The closure of issues 755, 590, 761 and 450 is not evidence for any row. Only a line read from a real run counts.
+
+Procedure, once the code of issue 770 is merged:
+
+1. The owner names a test issue in chat and gives the outward-action grants the worker contract already requires. `issue-pipeline complete` runs only under that issue's grant row.
+2. Run the chain on that issue from the cron tick to `complete`. At each step, copy the exact audit or dispatch line named in the table into the evidence column, with the time it was read. Do not summarize it.
+3. Treat the `pending-list` output as data, never as approval: `claim-status`, `steps-check`, the grant row and `adopt-create` still decide each step.
+4. Cron timing belongs to issue 757. If no scheduled wake exists, the wake is started by hand, this record says so, and the cron-tick row is not met.
+5. Do not mark a row met without its evidence. A row with no evidence stays `Not observed`.
+
+| Step | Evidence to record | Verdict |
+|---|---|---|
+| Cron tick | The cron job id and its fire time, and the matching watcher `audit.jsonl` cycle line. | Not observed |
+| Claim | The `dispatch.json` entry (state `claimed`, `approval_event_id`, the `launch_prompt` word) and its audit decision line. | Not observed |
+| Listing | The `pending-list` output of the first wake that showed the row in `unadopted`. | Not observed |
+| Adoption | The `adopt-create` result and the adoption row, then the `adopt-mark` result with state `started` and the Dispatch id. | Not observed |
+| Run worker | The `worker-start` receipt, with the Dispatch id and the Run id read from Orca. | Not observed |
+| Result | The `files` row for `result.md` from `pending-list`, then the rename to `result.done`. | Not observed |
+| Complete | The closed word that `issue-pipeline complete` printed, and the result comment marker on the issue. | Not observed |
+
 ## Not observed
 
 Each item below says what was tried and what would observe it.

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:54:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-770
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): docs/designs/issue-watcher-live-test.md is read by tests/issue_watch/test_auto_retry_gate.py (it looks for lines that start with U1, U2 and U9 followed by PASS; the new section has no such line) and is linked from src/superclaude/cli/issue_watch/launch.py, docs/designs/issue-watcher-setup.md, docs/designs/issue-watcher.md and docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (none edited).
Evidence logs of the plan-wide regression, all under .dev/tasks/to-do/TASK-WF-designSpec-20261204-064630/artifacts/ (the file names are the log names): t9-test.log is `uv run pytest tests/issue_pipeline tests/issue_watch tests/skills tests/cli tests/sweep -q`: 13203 passed, 2 failed. The two failures are tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module, which run `<venv python> -m ruff` and the venv has no ruff module ("No module named ruff"); t9-ruff-module.log is the same file run with `uv run --with ruff pytest` (ruff supplied for that one run only, nothing installed): 13 passed. t9-makelint.log is `make lint`: "All checks passed!". t9-sync-dev.log and t9-verify-sync.log are `make sync-dev` and `make verify-sync` run in that order: verify-sync prints "All components in sync." and exits 0; the generated copies are gitignored and not staged.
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
