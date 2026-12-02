ef2c1f1652247fa54f1a5a90e0d18df8c3dba1dc
Review one task for spec compliance.

Task brief: ## Task 2: Write the permission-mode table with one row per session kind

Depends on: Task 1

In `docs/designs/issue-watcher-live-test.md` add the section "Permission-mode table" with the seven fields of section 14.1.2 as columns: session kind; session id or association; timestamp with timezone; launch method; evidence reference; acceptance reference; verdict. Write four rows.

Row 1: kind `worker`, method `hand`, session `unavailable`, timestamp "2026-11-17, date only; time and timezone not recorded", evidence "argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}`" quoted from the `RECORDED: a` line of `docs/designs/issue-pipeline-fu1.md` (section 6, near line 152; find the line number at write time), verdict `bypass (at launch)`. Its acceptance reference reads "none recorded": line 18 of that file is the sentence the owner is told to send (with `#<N>` still in it), lines 150, 152 and 163 say only that the acceptance "is given in chat" and that the steps were run on the owner's instruction, and none of them records the acceptance sentence. Add a note under the table saying that, so the worker row gives no section 14.2 mode pass until the owner's acceptance for the worker is recorded in that file.

Row 2: `claim`, `hand`, verdict `unobserved`. Tried: a count of live `claude` argv lines holding `[sc-launch:v1:` or `launch-prompt.md and follow it` (use `grep -c`, counts only), and the terminal list. Would observe: `ps -o args=` of the new claude within seconds of a hand launch, filtered as in Task 1, tied to the terminal handle in the launch reply.

Row 3: `claim`, `poll`, verdict `unobserved`. It cannot exist before the watcher's first real poll launch, and waits for that cycle.

Row 4: `coordinator`, `hand`, verdict `unobserved`. State the number of live processes whose folder is the IronClaude Coordinator worktree at write time and that nothing ties any of them to `COORD-<RepoName>`, and what would observe it: the argv of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link.

After the table add a short paragraph of the section 14.2 rule from line 660 of the runbook: each kind needs a `hand` row of `default`, or of `bypass (at launch)` or `other` with the owner's acceptance for that kind. Rows 2 and 4 are `unobserved`, so they give no pass, and row 1 gives none while its acceptance reference is "none recorded".

Acceptance criteria:
- The table has exactly four rows, each with all seven fields filled, and every verdict is one of the five allowed verdicts.
- Row 1's evidence text matches the `RECORDED: a` line of `docs/designs/issue-pipeline-fu1.md` word for word (checked with grep against that file). Its acceptance reference is "none recorded", and `sed -n '16,18p;150p;152p;163p'` on that file shows no recorded acceptance sentence.
- Row 1's timestamp field says "date only; time and timezone not recorded".
- Rows 2, 3 and 4 each name what was tried and what would observe them, and none claims a mode.
- The closing paragraph says rows 1, 2 and 4 give no mode pass and does not say any gate has opened.

AC ids (source order, one per acceptance bullet):
T2.AC1: The table has exactly four rows, each with all seven fields filled, and every verdict is one of the five allowed verdicts.
T2.AC2: Row 1's evidence text matches the `RECORDED: a` line of `docs/designs/issue-pipeline-fu1.md` word for word (checked with grep against that file). Its acceptance reference is "none recorded", and `sed -n '16,18p;150p;152p;163p'` on that file shows no recorded acceptance sentence.
T2.AC3: Row 1's timestamp field says "date only; time and timezone not recorded".
T2.AC4: Rows 2, 3 and 4 each name what was tried and what would observe them, and none claims a mode.
T2.AC5: The closing paragraph says rows 1, 2 and 4 give no mode pass and does not say any gate has opened.
Global constraints: ## Constraints

- Documentation only. No file under `src/` or `tests/` changes, and no refusal, flag or check for a second approver is built.
- No commit, no push. Do not stage `.dev/issues/`. Staging `.dev/tasks` follows the repo rule.
- The only file this plan creates or edits in the repo is `docs/designs/issue-watcher-live-test.md` (plus the package's own `./artifacts/` files). Gate text in `docs/designs/issue-watcher-setup.md` (sections 8.5, 8.6, 14.1, 14.2, 15) is not edited.
- The verdict rule is copied from `docs/designs/issue-watcher-setup.md` section 14.1.2 and is not weakened. A verdict is never taken from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. The token `--allow-dangerously-skip-permissions` is not bypass. A row for one session kind never covers another kind.
- Read process arguments only through the filtered commands of Task 1, which print counts and non-secret fields and nothing else. Never print or store a raw process argv, a process environment, a token value, or the content of a `--settings` argument. The elided quote `--settings {...}` taken from `docs/designs/issue-pipeline-fu1.md` is allowed; real `--settings` JSON content is not.
- Process facts are time-bound. The executor reads them at write time and writes what it sees with the UTC time. The figures in `./source.md` section 3 are planning-time readings that already moved (25 processes at 21:14 UTC and 32 at 21:27 UTC on 2026-12-01) and are used only if the executor cannot read.
- The final report of the run that executes this plan, not the file, carries the six-item list of issue text that conflicts with the owner's decision and the request that the coordinator ask the owner to amend it (`./source.md` section 7, with item 3 as corrected in Revision 1).
- Plain English, no em dashes. Mark every row that was not observed `unobserved` and say what was tried and what would observe it.
Start sha: ef2c1f1652247fa54f1a5a90e0d18df8c3dba1dc
Diff against the start snapshot: --- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -32,3 +32,21 @@
 The `ps` output is consumed inside the command and never reaches the terminal. No process environment was read. Only the folder name, the start time and the two token counts were kept. `orca terminal list` carries no process id, so no process is tied to a terminal.
 
 Versions read at write time: Orca CLI 1.4.245-aidev02.5fa1a6608658; Claude Code 2.1.334.
+
+## Permission-mode table
+
+One row per session kind and method, with the seven fields of section 14.1.2 of the runbook. Times are UTC (the host clock zone is UTC). No row is a pass for the gate of section 14.2.
+
+| Session kind | Session id or association | Timestamp with timezone | Launch method | Evidence reference | Acceptance reference | Verdict |
+|---|---|---|---|---|---|---|
+| `worker` | unavailable | 2026-11-17, date only; time and timezone not recorded | `hand` | argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}`, quoted from the `RECORDED: a` line (line 152) of `docs/designs/issue-pipeline-fu1.md` | none recorded (see the first note below the table) | `bypass (at launch)` |
+| `claim` | unavailable | 2026-12-02T06:07:57Z | `hand` | Tried: a count (counts only, nothing else printed) of live `claude` argv lines holding `[sc-launch:v1:` and of lines holding `launch-prompt.md and follow it`, and `orca terminal list --json` (no process id in it). No test launch was made, so no argv of a test hand launch was read. Would observe: the filtered read of the new `claude` process within seconds of a hand launch of the test, tied to the terminal handle in the launch reply | none | `unobserved` |
+| `claim` | unavailable | not applicable, the row cannot exist yet | `poll` | Tried: nothing. The watcher's first real poll launch has not happened. Would observe: the filtered read of the new `claude` process within seconds of that first launch, tied to its terminal handle | none | `unobserved` |
+| `coordinator` | unavailable | 2026-12-02T06:08:25Z | `hand` | Tried: a count of live processes whose folder is the IronClaude Coordinator worktree (8) and of terminals whose title starts with `COORD-` (2); nothing ties any process to `COORD-<RepoName>`. Would observe: the filtered read of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link (a terminal record that carries a pid, or a read at the moment the coordinator is started) | none | `unobserved` |
+
+Notes on the table:
+
+- Row 1, acceptance reference. Line 18 of `docs/designs/issue-pipeline-fu1.md` is the sentence the owner is told to send, and it still holds `#<N>`. Lines 150, 152 and 163 say only that the acceptance "is given in chat" and that the steps were run on the owner's instruction. None of them records the acceptance sentence, so the reference is "none recorded". Row 1 gives no mode pass until the owner's acceptance for the worker is recorded in that file, which section 14.2 names as the one home for acceptances.
+- An observation that is not a row. At 06:07:57Z six live `claude` argv lines held the claim launcher's marker `[sc-launch:v1:` (folders issue-997, issue-819, issue-725, issue-772, issue-998 and issue-1057). Each carries `--dangerously-skip-permissions` twice and no other mode token. They were started by the launcher of the claim skill itself. Whether any of them counts as the `hand` or the `poll` launch of section 14.1.2, and which terminal each belongs to, is not demonstrated here, so no row above was changed. It is for the owner and the coordinator to decide whether such a read can stand as a `claim` row.
+
+Section 14.2 of the runbook (line 660) says each kind needs a `hand` row of `default`, or of `bypass (at launch)` or `other: <mode>` together with the owner's acceptance for that kind. Rows 1, 2 and 4 give no mode pass: row 1 has no recorded acceptance, and rows 2 and 4 are `unobserved`. Row 3 is the poll row; it cannot exist before the watcher's first real poll launch.
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t2-reads.log b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t2-reads.log
new file mode 100644
index 000000000..a02821515
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t2-reads.log
@@ -0,0 +1,27 @@
+T2 reads 2026-12-02T06:07:57Z
+# fu1 lines
+152:RECORDED: a argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}` (permission checks off
+> I accept, for test issue #<N> only, that the plan-writing worker runs with permission ch
+The agent that runs the test replaces each `PENDING:` line below with `RECORDED: <letter> <measured value>`, a
+RECORDED: a argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}` (permission chec
+RUN BY OWNER: ironbelly (steps a to j run by an agent on the owner's chat instruction; k posted and edited by 
+# claim-marker counts (counts only)
+processes=30 lines-with-[sc-launch:v1:=6 lines-with-launch-prompt-text=6
+# terminals with sc-launch-v1 in title (count)
+jq: error (at <stdin>:614): null (null) and string ("sc-launch-v1") cannot have their containment checked
+# Coordinator-worktree processes
+8
+# COORD title terminals
+jq: error (at <stdin>:614): startswith() requires string inputs
+# T2 reads, part 2 2026-12-02T06:08:25Z
+# terminals with sc-launch-v1 in title
+9
+# terminals whose title starts with COORD-
+2
+# processes whose argv holds the claim marker: folder, start, flag count, other-mode word count (counts only)
+issue-997	Wed Dec  2 04:07:37 2026	2	0
+issue-819	Wed Dec  2 05:19:28 2026	2	0
+issue-725	Wed Dec  2 05:20:42 2026	2	0
+issue-772	Wed Dec  2 05:20:55 2026	2	0
+issue-998	Wed Dec  2 05:30:12 2026	2	0
+issue-1057	Wed Dec  2 05:47:54 2026	2	0
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t2-checks.log b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t2-checks.log
new file mode 100644
index 000000000..a0e5f7652
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t2-checks.log
@@ -0,0 +1,38 @@
+## T2 acceptance checks 2026-12-02T06:09:06Z
+# AC1 table rows and fields (cells per row, expect 7)
+row `worker` cells=7
+row `claim` cells=7
+row `claim` cells=7
+row `coordinator` cells=7
+rows: 4
+verdict cells:
+      1  `bypass (at launch)` 
+      3  `unobserved` 
+# AC2 row1 evidence vs fu1 RECORDED a line
+in fu1: 1
+in record: 1
+row1 acceptance ref none recorded: 1
+fu1 lines 16-18,150,152,163 (first 100 chars each):
+Copy this sentence into your own message, replace `<N>`, and send it before precondition a:
+
+> I accept, for test issue #<N> only, that the plan-writing worker runs with permission checks off a
+The agent that runs the test replaces each `PENDING:` line below with `RECORDED: <letter> <measured 
+RECORDED: a argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}` (permi
+RUN BY OWNER: ironbelly (steps a to j run by an agent on the owner's chat instruction; k posted and 
+fu1 lines naming an acceptance sentence with a real issue number: 0
+# AC3 row1 timestamp
+1
+# AC4 rows 2-4 tried / would observe
+claim` | unavailable | 2026-12-02T06:07:57Z: tried=1 would=1
+claim` | unavailable | not applicable: tried=1 would=1
+coordinator`: tried=1 would=1
+# AC5 closing paragraph
+1
+# file-wide token and secret checks
+      2 --allow-dangerously-skip-permissions
+      4 --dangerously-skip-permissions
+      1 --settings
+check A:
+check B:
+secrets:
+(end)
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
