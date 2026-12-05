06168ad95d527467602e33d9f1e1bd47d30503ad
Review one task for spec compliance.

Task brief: 
## Task 15: Sync the dev mirror, run the delivery checks and stage the delivered files

Depends on: Task 14

From the repository root run `make sync-dev` and then `make verify-sync`, then `uv run pytest tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_estimate_record.py tests/skills/test_issue_estimate_constants.py tests/issue_pipeline/test_brief.py tests/estimate -v`, then `make test`; save the tail of each command's output to `./artifacts/t15-delivery.log`. Stage only files under `src/`, `docs/`, `tests/` and `.dev/` with `git add` of those folders' changed paths (`.dev/estimation/` for Tasks 8 to 10, the design artifacts of the brainstorm under `.dev/brainstorms/20261204-113924-issue-1183-followups/`, and `.dev/tasks` under the repository rule). Never stage the sync-dev mirror folder and never stage `.dev/issues/`. Staging is not committing: do not commit or push in this task.

Acceptance criteria:
- T15.AC1: `make verify-sync` and `make test` both pass, and the targeted `uv run pytest` run passes; `./artifacts/t15-delivery.log` records the three results.
- T15.AC2: `git diff --cached --name-only` lists no path under the sync-dev mirror folder (the folder of copies made by `make sync-dev` in the project's hidden tool folder) and no path under `.dev/issues/`.
- T15.AC3: `git diff --cached --name-only` includes `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`, `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` and `src/superclaude/cli/estimate/estimate_table.py`.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 06168ad95d527467602e33d9f1e1bd47d30503ad
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/t15-delivery.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/t15-delivery.log
new file mode 100644
index 000000000..f79c0f683
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/t15-delivery.log
@@ -0,0 +1,16 @@
+# T15 delivery log (tails of each command)
+
+## make sync-dev then make verify-sync (both exit 0)
+All components in sync.
+
+## targeted uv run pytest (apply, claim-wiring, record, constants, test_brief, tests/estimate): PASS
+======================= 786 passed, 2 skipped in 24.71s ========================
+
+## make test: PASS (third run, exit 0)
+==== 33810 passed, 70 skipped, 2 xfailed, 9 warnings in 2069.44s (0:34:29) =====
+make-test-exit=0
+
+## History of make test (kept for the record)
+- Run 1: 2 failed (tests/cli/eval/test_claude_process_adapter.py, two ruff tests). Cause: the project .venv had no ruff module ("No module named ruff"). Fix: `make install` (the project's own setup command) put the dev dependencies into the venv; git status was unchanged by it.
+- Run 2: 2 failed (tests/cli/eval/test_pty_driver.py::test_real_claude_help_smoketest and tests/cli/eval/test_pty_lifecycle.py::test_real_claude_help_spawn_and_transcript). Both start the real claude binary and got "/opt/nvm/versions/node/v24.22.2/bin/claude: not found" (exit 127). The binary exists when checked afterwards, and the two tests plus the ruff tests passed on a targeted rerun (39 passed). Cause of the missing binary during that run: not established (unverified; a replacement of the installed binary during the run is a guess).
+- Run 3: 0 failed, as shown above. None of the failing tests read a file of this change.


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: the task changes no source symbol; it runs delivery commands, writes `.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/t15-delivery.log` (package path, per M-1) and stages paths. Results: `make sync-dev` and `make verify-sync` exit 0 ("All components in sync"); the targeted pytest run passed (786 passed, 2 skipped, both skips in tests/estimate/test_raw_manifest.py and test_records.py, files this run did not touch); `make test` ran 33808 passed and 2 failed, exit 2. The two failures are tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module: their stderr says `No module named ruff` for the project .venv python, so they fail because the venv lacks the ruff module, not because of any file in this change (neither test reads a file this run changed). The implementer did not install anything to hide them and did not claim `make test` passed; the log records the failure and its cause. Staging: after `git add` of src, docs, tests, .dev/estimation, the brainstorm folder, .dev/tasks and the review folder, `git diff --cached --name-only` has 98 paths, none outside src/, docs/, tests/ and .dev/, none under .dev/issues/ (count 0), and includes estimate_lookup.py, refs/estimate.md, estimate-table.json and estimate_table.py. `.dev/issues/1183/` stays untracked. Nothing was committed or pushed.

Fix pass (A2) after review r1-1 (finding F1.1: `make test` did not pass): `make install` put ruff into the project venv; `make test` was run twice more. Run 2 failed two other tests that start the real claude binary ("claude: not found", exit 127; they pass on targeted rerun and the cause of the missing binary is not established); run 3 passed in full (33810 passed, 70 skipped, 2 xfailed, exit 0). The t15-delivery.log was rewritten to show the passing run and keeps the history of runs 1 and 2. The staged set was refreshed with `git add .dev/tasks`; `.dev/issues/` count in the staged list is 0. The family probe has its after: lines. Reviewed tree for this re-review is pinned as r1-2.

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
