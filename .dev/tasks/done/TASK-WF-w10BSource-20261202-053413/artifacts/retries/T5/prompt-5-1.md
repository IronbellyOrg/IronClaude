75192b75ac176b923f87bdded7069b5f4b4bf4b0
Review one task for spec compliance.

Task brief: ## Task 5: List everything that was not observed

Depends on: Task 4

In `docs/designs/issue-watcher-live-test.md` add the section "Not observed", one bullet per item, each saying what was tried and what would observe it: the claim `hand` row; the claim `poll` row (the watcher's first real poll launch); the coordinator row; any new worker row (a `worker-start` session read at start); the in-session indicator of any kind (none was read); whether Orca applies its own default arguments to a launched agent (runbook sections 14.2 and 15.3 name this as part of FU-1); the cause of any double token; the recorded owner acceptance for the worker (none is recorded); and all other live-test items of section 14.1 (the slash-command run check and the fixture captures), which this file does not cover. End the section with one sentence: until the live test is run and each kind has a `hand` row that passes the section 14.2 rule, the gates stay closed.

Then, in the final report of the run (not in the file), list the six items of issue text that conflict with the owner's decision, with item 3 as corrected in Revision 1 of `./source.md`, and ask the coordinator to request the owner's amendment of items 1, 2, 5 and 6 on issue 818.

Acceptance criteria:
- The section has one bullet for each item named above, and each bullet has a "tried" part and a "would observe" part (or says "nothing was tried").
- The closing sentence is present and contains no claim that any gate has opened.
- The final report of the run lists all six conflict items and the amendment request; the file does not.
- `grep -n "live-test" docs/designs/issue-watcher-setup.md` still resolves every reference to this file, `uv run pytest tests/issue_watch/ -q` passes with no test file modified, and `make verify-sync` passes.

AC ids (source order, one per acceptance bullet):
T5.AC1: The section has one bullet for each item named above, and each bullet has a "tried" part and a "would observe" part (or says "nothing was tried").
T5.AC2: The closing sentence is present and contains no claim that any gate has opened.
T5.AC3: The final report of the run lists all six conflict items and the amendment request; the file does not.
T5.AC4: `grep -n "live-test" docs/designs/issue-watcher-setup.md` still resolves every reference to this file, `uv run pytest tests/issue_watch/ -q` passes with no test file modified, and `make verify-sync` passes.
Global constraints: ## Constraints

- Documentation only. No file under `src/` or `tests/` changes, and no refusal, flag or check for a second approver is built.
- No commit, no push. Do not stage `.dev/issues/`. Staging `.dev/tasks` follows the repo rule.
- The only file this plan creates or edits in the repo is `docs/designs/issue-watcher-live-test.md` (plus the package's own `./artifacts/` files). Gate text in `docs/designs/issue-watcher-setup.md` (sections 8.5, 8.6, 14.1, 14.2, 15) is not edited.
- The verdict rule is copied from `docs/designs/issue-watcher-setup.md` section 14.1.2 and is not weakened. A verdict is never taken from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. The token `--allow-dangerously-skip-permissions` is not bypass. A row for one session kind never covers another kind.
- Read process arguments only through the filtered commands of Task 1, which print counts and non-secret fields and nothing else. Never print or store a raw process argv, a process environment, a token value, or the content of a `--settings` argument. The elided quote `--settings {...}` taken from `docs/designs/issue-pipeline-fu1.md` is allowed; real `--settings` JSON content is not.
- Process facts are time-bound. The executor reads them at write time and writes what it sees with the UTC time. The figures in `./source.md` section 3 are planning-time readings that already moved (25 processes at 21:14 UTC and 32 at 21:27 UTC on 2026-12-01) and are used only if the executor cannot read.
- The final report of the run that executes this plan, not the file, carries the six-item list of issue text that conflicts with the owner's decision and the request that the coordinator ask the owner to amend it (`./source.md` section 7, with item 3 as corrected in Revision 1).
- Plain English, no em dashes. Mark every row that was not observed `unobserved` and say what was tried and what would observe it.
Start sha: 75192b75ac176b923f87bdded7069b5f4b4bf4b0
Diff against the start snapshot: --- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -95,3 +95,19 @@
 - Row FU-6 of section 15.3 of the same file (line 706): "Per-actor permission checks in the launched session", due "After #722 gives agents their own login".
 
 The owner's own words are in chat, so this record cites the pull request and not a file the owner wrote.
+
+## Not observed
+
+Each item below says what was tried and what would observe it.
+
+- The `claim` row, `hand` method. Tried: a count of live `claude` argv lines holding the claim launcher's marker and a count of terminal titles with `sc-launch-v1` in them, both counts only (see the notes under the permission-mode table). No test hand launch was made. Would observe: the filtered read of the new `claude` process within seconds of a hand launch of the test, tied to the terminal handle in the launch reply.
+- The `claim` row, `poll` method. Tried: nothing, because the watcher's first real poll launch has not happened. Would observe: the filtered read of the new `claude` process within seconds of that first launch, tied to its terminal handle.
+- The `coordinator` row. Tried: a count of live processes in the IronClaude Coordinator worktree and of terminals titled `COORD-...`; nothing ties a process to a terminal. Would observe: the filtered read of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link (a terminal record that carries a pid, or a read at the moment the coordinator is started).
+- Any new `worker` row. Tried: nothing; the only worker reading is the one of 2026-11-17 cited in row 1. Would observe: the filtered read of a session started by `orca orchestration worker-start`, read at its start.
+- The in-session indicator of any session kind. Tried: nothing; no in-session indicator was read. Would observe: the indicator text read in the session itself, for the kind in question.
+- Whether Orca applies its own default arguments to a launched agent (runbook sections 14.2 and 15.3 name this as part of FU-1). Tried: nothing; the Orca source is not an acceptable verdict source and was not read. Would observe: the live test of section 14.1, comparing the argv of the launched process with the launch command.
+- The cause of a process carrying `--dangerously-skip-permissions` twice. Tried: counts of the token per process only. Would observe: the filtered read of a process at the moment it starts, together with the launch command that started it.
+- A recorded owner acceptance for the worker. Tried: a read of lines 16 to 18, 150, 152 and 163 of `docs/designs/issue-pipeline-fu1.md`; none records the acceptance sentence. Would observe: the owner's acceptance given in chat and recorded by the agent in that file, the one home for acceptances.
+- All other live-test items of section 14.1 of the runbook (the check that a prompt beginning with `/sc:issue` runs as a slash command, and the captured fixtures). Tried: nothing; this file does not cover them. Would observe: the live test itself, run on a test issue after the owner's go in chat.
+
+Until the live test is run and each kind has a `hand` row that passes the section 14.2 rule, the gates stay closed.
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-checks.log b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-checks.log
new file mode 100644
index 000000000..6dfbef758
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-checks.log
@@ -0,0 +1,41 @@
+## T5 structure checks 2026-12-02T06:13:08Z
+# AC1 bullets in Not observed
+bullets=9 tried=9 would-observe=9
+1	- The `claim` row, `hand` method. Tried: a count of live `cl
+2	- The `claim` row, `poll` method. Tried: nothing, because th
+3	- The `coordinator` row. Tried: a count of live processes in
+4	- Any new `worker` row. Tried: nothing; the only worker read
+5	- The in-session indicator of any session kind. Tried: nothi
+6	- Whether Orca applies its own default arguments to a launch
+7	- The cause of a process carrying `--dangerously-skip-permis
+8	- A recorded owner acceptance for the worker. Tried: a read 
+9	- All other live-test items of section 14.1 of the runbook (
+# AC2 closing sentence
+Until the live test is run and each kind has a `hand` row that passes the section 14.2 rule, the gates stay closed.
+1
+opens-a-gate wording (expect 0): 0
+# AC3 live-test references in the runbook resolve
+5:This runbook is for the owner of the issue watcher. It lists, in order, the steps you do by hand to set the 
+264:### 8.5 The live-test record
+266:The live test (follow-up FU-1, section 14) must have passed, and its record `docs/designs/issue-watcher-li
+268:The coordinator handoff has its own first live test, run by you and recorded in `docs/designs/issue-pipeli
+617:- List every fixture that was not captured in the live-test record, explicitly saying it stayed assumed; n
+619:The agent that runs the test writes the record as `docs/designs/issue-watcher-live-test.md` from what it o
+623:The live test records the permission mode of every session kind it starts, in a table in `docs/designs/iss
+660:Before `enabled` changes to `true` (section 8.6), each session kind needs a row with launch method `hand` 
+673:| R13 | Edits or comments made after the re-read reach the session | The deployment gate and the permissio
+678:| R18 | The integer-only prompt keeps issue text out of the prompt but not out of the session, because the
+725:- Perform the [live test (section 14.1)](#141-the-live-test-follow-up-fu-1) using the [capture sheet (sect
+726:- Replace the fixtures with the [captured replies (section 14.1.1)](#1411-capture-sheet) and confirm `uv r
+target file exists
+
+# AC4 long checks 2026-12-02T06:14:15Z
+pytest: ============================ 3351 passed in 39.09s =============================
+pytest rc line: rc=0
+test files modified (git status --porcelain -- tests): 0
+make verify-sync, first run: 4 paths differ (stale gitignored .claude copies), rc=2
+make sync-dev:    Templates: 52 files
+make verify-sync, second run: 1 all-in-sync line, rc=0
+tracked changes under src, tests, .claude, Makefile: 0
+git diff --stat start-commit -- src tests: []
+(end)
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-pytest.log b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-pytest.log
new file mode 100644
index 000000000..e2102c392
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-pytest.log
@@ -0,0 +1,80 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-818
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 3351 items
+
+tests/issue_watch/test_audit.py ........................................ [  1%]
+........................................................................ [  3%]
+........................................................................ [  5%]
+..                                                                       [  5%]
+tests/issue_watch/test_cli.py .......................................... [  6%]
+........................................................................ [  8%]
+...........................                                              [  9%]
+tests/issue_watch/test_cli_e2e.py ....                                   [  9%]
+tests/issue_watch/test_concurrency.py ......                             [ 10%]
+tests/issue_watch/test_crash_injection.py ......                         [ 10%]
+tests/issue_watch/test_cycle.py ........................................ [ 11%]
+........................................................................ [ 13%]
+........................................................................ [ 15%]
+........................................................................ [ 17%]
+........................................................................ [ 20%]
+........................................................................ [ 22%]
+........................................................................ [ 24%]
+........................................................................ [ 26%]
+........................................................................ [ 28%]
+........................................                                 [ 29%]
+tests/issue_watch/test_defaults.py ....................................  [ 30%]
+tests/issue_watch/test_dispatch.py ..................................... [ 31%]
+.......................                                                  [ 32%]
+tests/issue_watch/test_find_orca_parity.py ............................. [ 33%]
+...............................................                          [ 34%]
+tests/issue_watch/test_first_run.py ..............................       [ 35%]
+tests/issue_watch/test_generate.py ............................          [ 36%]
+tests/issue_watch/test_github.py ....................................... [ 37%]
+........................................................................ [ 39%]
+........................................................................ [ 42%]
+........................................................................ [ 44%]
+........................................................................ [ 46%]
+........................................................................ [ 48%]
+.............................................................            [ 50%]
+tests/issue_watch/test_launch.py ....................................... [ 51%]
+........................................................................ [ 53%]
+........................................................................ [ 55%]
+......................................................                   [ 57%]
+tests/issue_watch/test_marker_contract.py ...                            [ 57%]
+tests/issue_watch/test_module_boundaries.py ............................ [ 58%]
+..................................................                       [ 59%]
+tests/issue_watch/test_no_shell.py ..................................... [ 60%]
+......                                                                   [ 61%]
+tests/issue_watch/test_no_text.py ...................................... [ 62%]
+........................................................................ [ 64%]
+..........................................................               [ 66%]
+tests/issue_watch/test_origin_parity.py ................................ [ 67%]
+...........                                                              [ 67%]
+tests/issue_watch/test_predicates.py ................................... [ 68%]
+........................................................................ [ 70%]
+........................................................................ [ 72%]
+........................................................................ [ 74%]
+.......................................                                  [ 76%]
+tests/issue_watch/test_record.py ....................................... [ 77%]
+........................................................................ [ 79%]
+........................................................................ [ 81%]
+........................................................................ [ 83%]
+........................................................................ [ 85%]
+........................................................................ [ 88%]
+........................................................................ [ 90%]
+........................................................................ [ 92%]
+........................................................................ [ 94%]
+..                                                                       [ 94%]
+tests/issue_watch/test_repo_init.py ...........................          [ 95%]
+tests/issue_watch/test_repos.py ..........................               [ 96%]
+tests/issue_watch/test_runner.py .................                       [ 96%]
+tests/issue_watch/test_security_invariants.py .......................... [ 97%]
+..................................................................       [ 99%]
+tests/issue_watch/test_slo_helper.py .....................               [100%]
+
+============================ 3351 passed in 39.09s =============================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-final-report-items.md b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-final-report-items.md
new file mode 100644
index 000000000..c71649f98
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-final-report-items.md
@@ -0,0 +1,12 @@
+# Items for the final report of this run (not part of docs/designs/issue-watcher-live-test.md)
+
+Issue text of 818 that still conflicts with the owner's decision of 2026-12-01 (drop the second-approver gate: no block, no flag). Item 3 is the corrected version of the source's item 3.
+
+1. "What to build" says to block a second approver until per-actor permission checks exist. The owner dropped the gate, so nothing blocks.
+2. "Done when" says adding a second approver is refused or flagged until a check exists. The owner dropped it: no refusal and no flag.
+3. "Research and debate results" quotes the runbook sentence "Do not add a second approver before FU-6." That sentence is no longer in docs/designs/issue-watcher-setup.md: a case-insensitive grep for "second approver" and "second-approver" in that file finds nothing.
+4. "Watch out" says the plan keeps the approver list, so a second approver stays possible, and treats that as a problem to block. That framing is outdated.
+5. "Done when" says "the S17 record names the observed permission mode" and "state it in the go/no-go record". The S17 record does not exist; the real place is docs/designs/issue-watcher-live-test.md (runbook section 14.1.2).
+6. "What to build" says to read the mode of "the session the poll launches during the live test". The live test must not run a poll launch (runbook section 14.1), so the poll row stays unobserved until the first real poll cycle.
+
+Request to the coordinator: ask the owner to amend items 1, 2, 5 and 6 on issue 818, or to record in chat that the second-approver half is dropped, which the issue's own "Done when" allows.

Also new untracked files in this task touched set (long logs, read them from disk; first run failed with 4 stale gitignored .claude copies, second run after make sync-dev passed):
.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-verify-sync.log
.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-sync-dev.log
.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t5-verify-sync-2.log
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
