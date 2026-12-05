f791197169e1cc31343eca928d05f588f6a32be8
Review one task for spec compliance.

Task brief: ## Task 10: Add the hand-over sentence only if issue 1209 has already landed, then run the regression group

Depends on: Task 1, Task 6, Task 8, Task 9

Condition: check whether the change of issue 1209 is on the branch this work is based on (its result block names the terminal the closeout closed, and `src/superclaude/commands/closeout.md` no longer carries "Release, stop, abandon or message a worker or its Dispatch." unchanged). If it is not, make no edit and write in the pull request description that the hand-over sentence is pending and that the pull request of issue 1209, if it lands second, adds it. If it is, edit `src/superclaude/core/WORKER-CONTRACT.md`: add one sentence to the Terminal settlement sub-bullet saying that the coordinator reads the terminal outcome in the closeout result block first, records a terminal already `released` there as `terminal-released` with the note observed released, and releases only what the closeout did not; add that phrase to `_PM_PHRASES` under `settlement_scope`. Do not edit the closeout command, its skill or its tests in either case. Last, before the commit, run the 15 contract-reading test files by path.

Acceptance criteria:
- With issue 1209 not landed, `git diff` shows no change to the contract or tests from this task, and the pull request description says why. With issue 1209 landed, the sentence occurs once in the Terminal settlement line, its phrase is in `_PM_PHRASES`, and `uv run pytest tests/skills/test_worker_contract.py -q` passes.
- `uv run pytest tests/commands/test_worktrees_command.py tests/core/test_how_we_work_routing_table.py tests/issue_pipeline/test_brief.py tests/issue_pipeline/test_start_fault.py tests/paid/test_harness.py tests/skills/test_api_error_detection_run.py tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_implement_commit_rules.py tests/skills/test_issue_handoff_agreement.py tests/skills/test_issue_protocol.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_run_use_procedure.py tests/sweep/test_asks.py tests/sweep/test_report.py -q` passes against the recorded baseline of 1190 passed and 2 xfailed, and its result is copied into the pull request description.

AC ids in source order: T10.AC1, T10.AC2
Global constraints: ## Constraints

- Owner decision of 2026-12-04 (section 0 of the source wins over every later section, and "Revision 1" at the end of the source adds the corrections of the failed first review): a standing order, no separate yes per terminal. Release happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending. Every other closeout result keeps the terminal. The coordinator tells the owner afterwards in one line per pull request.
- The owner's word was "closes". The plan reads it as Orca's release operation (reread, release once, readback), never the terminal close command. No task may add the close command, stop or abandon. If the owner meant the close command, this plan must be revised before it is run.
- Issue 1209 (the closeout command itself closes the terminal) owns the closeout side. This plan must not edit `src/superclaude/commands/closeout.md` or `src/superclaude/skills/sc-closeout-protocol/`. This plan owns only the coordinator side: the two new sub-bullets, the line 446 clauses, the Never entry, the O9 order, the tests and the design document.
- Only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/designs/issue-closeout-coordinator-route.md` are edited, plus evidence files under `./artifacts/`. Nothing under `.claude/` is touched; `core/` is not synced there.
- Each new contract sub-bullet is one line, indented two spaces, because `_post_merge_block()` in `tests/skills/test_worker_contract.py` ends the block at the next line that starts with `- **` at column 0. The block must not contain the text "terminal send", and `continue.md` must keep occurring exactly once.
- Installed Orca release syntax is not verified. The contract names the operation by role and tells the coordinator to read the installed help; no task writes an Orca command line into the contract or a test.
- Commands use UV: `uv run pytest ...`, `make lint`, `make verify-sync`.
Start sha: f791197169e1cc31343eca928d05f588f6a32be8
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/hand-over.md b/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/hand-over.md
new file mode 100644
index 000000000..331962ee1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/hand-over.md
@@ -0,0 +1,12 @@
+# Issue 1209 hand-over check (Task 10)
+
+Checked 2026-12-05 after `git fetch origin integration`.
+
+- `src/superclaude/commands/closeout.md:76` still reads "- Release, stop, abandon or message a worker or its Dispatch." in this worktree, and `origin/integration` still has that line (count 1). The command file names no terminal outcome in its result block. No commit message on this branch or on `origin/integration` mentions 1209.
+- Conclusion: the change of issue 1209 has not landed. No edit was made to `src/superclaude/core/WORKER-CONTRACT.md` or `tests/skills/test_worker_contract.py` for this task, and nothing was changed in the closeout command, its skill or its tests.
+
+Text for the pull request description (the executor copies it when it opens the pull request):
+
+> The hand-over sentence is pending. Issue 1209 (the closeout command itself closes the terminal) has not landed. If the pull request of issue 1209 lands second, it adds one sentence to the Terminal settlement sub-bullet saying that the coordinator reads the terminal outcome in the closeout result block first, records a terminal already `released` there as `terminal-released` with the note observed released, and releases only what the closeout did not, and it adds that phrase to `_PM_PHRASES` under `settlement_scope`.
+
+Regression group (15 contract-reading test files, run by path before any commit): see `./artifacts/regression.log`: 1190 passed, 2 xfailed, the same as the recorded baseline.
diff --git a/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/regression.log b/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/regression.log
new file mode 100644
index 000000000..b036f93de
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designRegen-20261205-001301/artifacts/regression.log
@@ -0,0 +1,46 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 1192 items
+
+tests/commands/test_worktrees_command.py ...................             [  1%]
+tests/core/test_how_we_work_routing_table.py ........................... [  3%]
+........................................................................ [  9%]
+......................                                                   [ 11%]
+tests/issue_pipeline/test_brief.py ..................................... [ 14%]
+........................................................................ [ 20%]
+........................................................................ [ 26%]
+..                                                                       [ 27%]
+tests/issue_pipeline/test_start_fault.py ..                              [ 27%]
+tests/paid/test_harness.py .................................             [ 30%]
+tests/skills/test_api_error_detection_run.py ..
+detected at +10 min after the error (first sweep at or after W=10; sweeps every 5 min; transcript age 10 min >= 5)
+......................... [ 32%]
+...............                                                          [ 33%]
+tests/skills/test_coordinator_protocol.py .............................. [ 36%]
+..............                                                           [ 37%]
+tests/skills/test_coordinator_startup_contract.py ..............         [ 38%]
+tests/skills/test_implement_commit_rules.py .................x......x... [ 40%]
+.................                                                        [ 42%]
+tests/skills/test_issue_handoff_agreement.py .........                   [ 42%]
+tests/skills/test_issue_protocol.py .................................... [ 45%]
+........................................................................ [ 52%]
+........................................................................ [ 58%]
+........................................................................ [ 64%]
+........................................................................ [ 70%]
+....................................................                     [ 74%]
+tests/skills/test_launch_prompt_handoff.py ............................. [ 76%]
+........................................................................ [ 82%]
+..........                                                               [ 83%]
+tests/skills/test_run_use_procedure.py ................................. [ 86%]
+..                                                                       [ 86%]
+tests/sweep/test_asks.py ....................................            [ 89%]
+tests/sweep/test_report.py ............................................. [ 93%]
+........................................................................ [ 99%]
+.....                                                                    [100%]
+
+======================= 1190 passed, 2 xfailed in 7.98s ========================
+rc=0


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:59Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task changes no code symbol (markdown, test tables or a design document); Q2b ran on the Grep/Read floor and lists none.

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
