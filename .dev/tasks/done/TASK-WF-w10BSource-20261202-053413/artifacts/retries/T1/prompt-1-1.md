2103cd78d3ddfad92892859bc28163b0c1313341
Review one task for spec compliance.

Task brief: ## Task 1: Record the start commit and create the record file with its header, verdict rule and method

Before any edit, write the output of `git rev-parse HEAD` to `./artifacts/start-commit.txt`. Then create `docs/designs/issue-watcher-live-test.md` with a title and a header paragraph that says: this is a partial record written from read-only observation at the date and time of the read; the live test of `docs/designs/issue-watcher-setup.md` section 14.1 has NOT been run; so the gates of sections 8.5 and 14.2 stay closed. Do not state the value of `enabled`. Add the section "What the verdict means" that restates the five verdicts (`bypass (at launch)`, `default`, `other: <mode>`, `conflict`, `unobserved`) and the never-take-a-verdict-from list, copied from section 14.1.2 of the runbook (lines 637 to 645) and checked against it.

Add the section "What was read and how". It names the commands used, exactly as they were run: the process read below, `orca terminal list --json`, `orca --version` and `claude --version`. The process read is this filtered loop, which prints one line per process and never the argv:

```text
for pid in $(pgrep -x claude); do printf '%s\t%s\t%s\t%s\n' "$(readlink /proc/$pid/cwd | awk -F/ '{print $NF}')" "$(ps -o lstart= -p $pid)" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cx -- '--dangerously-skip-permissions')" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cxE -- '--permission-mode|--allow-dangerously-skip-permissions|bypassPermissions|acceptEdits|plan|dontAsk')"; done
```

State in the section that the `ps` output is consumed inside the command and never reaches the terminal, that no environment was read, that only the folder name, start time and the two token counts were kept, and that `orca terminal list` carries no process id so no process is tied to a terminal. Write the Orca and Claude Code versions read at write time.

Acceptance criteria:
- `docs/designs/issue-watcher-live-test.md` exists, and its first screen says in plain words that the live test has not run and the gates stay closed. The file does not state the value of `enabled`.
- `./artifacts/start-commit.txt` holds a 40-character commit id equal to `git rev-parse HEAD` at the start of the run, and a later `git merge-base --is-ancestor` of that id and `HEAD` succeeds.
- The five verdict names appear exactly as in section 14.1.2, and the text `--allow-dangerously-skip-permissions is not bypass` is stated. The never-take-a-verdict-from list in the file has the same seven items as line 645 of the runbook, checked by reading both.
- The distinct tokens of the file are listed by `grep -oE -- '--[A-Za-z-]*(dangerously-skip-permissions|settings)' docs/designs/issue-watcher-live-test.md | sort | uniq -c`, and the list holds only `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions` and `--settings` (with the elided `{...}` form only), each without `=` or a value. A second check, `grep -nE -- '--(allow-)?dangerously-skip-permissions=|--settings=' docs/designs/issue-watcher-live-test.md`, prints nothing, and `grep -nE -- '--settings[[:space:]=]*.?\{' docs/designs/issue-watcher-live-test.md | grep -vE -- '--settings \{\.\.\.\}'` prints nothing, so no flag carries `=` and no `--settings` JSON content appears, while prose that only names a flag passes.
- The versions written equal the output of `orca --version` and `claude --version` run at write time.

AC ids (source order, one per acceptance bullet):
T1.AC1: `docs/designs/issue-watcher-live-test.md` exists, and its first screen says in plain words that the live test has not run and the gates stay closed. The file does not state the value of `enabled`.
T1.AC2: `./artifacts/start-commit.txt` holds a 40-character commit id equal to `git rev-parse HEAD` at the start of the run, and a later `git merge-base --is-ancestor` of that id and `HEAD` succeeds.
T1.AC3: The five verdict names appear exactly as in section 14.1.2, and the text `--allow-dangerously-skip-permissions is not bypass` is stated. The never-take-a-verdict-from list in the file has the same seven items as line 645 of the runbook, checked by reading both.
T1.AC4: The distinct tokens of the file are listed by `grep -oE -- '--[A-Za-z-]*(dangerously-skip-permissions|settings)' docs/designs/issue-watcher-live-test.md | sort | uniq -c`, and the list holds only `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions` and `--settings` (with the elided `{...}` form only), each without `=` or a value. A second check, `grep -nE -- '--(allow-)?dangerously-skip-permissions=|--settings=' docs/designs/issue-watcher-live-test.md`, prints nothing, and `grep -nE -- '--settings[[:space:]=]*.?\{' docs/designs/issue-watcher-live-test.md | grep -vE -- '--settings \{\.\.\.\}'` prints nothing, so no flag carries `=` and no `--settings` JSON content appears, while prose that only names a flag passes.
T1.AC5: The versions written equal the output of `orca --version` and `claude --version` run at write time.
Global constraints: ## Constraints

- Documentation only. No file under `src/` or `tests/` changes, and no refusal, flag or check for a second approver is built.
- No commit, no push. Do not stage `.dev/issues/`. Staging `.dev/tasks` follows the repo rule.
- The only file this plan creates or edits in the repo is `docs/designs/issue-watcher-live-test.md` (plus the package's own `./artifacts/` files). Gate text in `docs/designs/issue-watcher-setup.md` (sections 8.5, 8.6, 14.1, 14.2, 15) is not edited.
- The verdict rule is copied from `docs/designs/issue-watcher-setup.md` section 14.1.2 and is not weakened. A verdict is never taken from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. The token `--allow-dangerously-skip-permissions` is not bypass. A row for one session kind never covers another kind.
- Read process arguments only through the filtered commands of Task 1, which print counts and non-secret fields and nothing else. Never print or store a raw process argv, a process environment, a token value, or the content of a `--settings` argument. The elided quote `--settings {...}` taken from `docs/designs/issue-pipeline-fu1.md` is allowed; real `--settings` JSON content is not.
- Process facts are time-bound. The executor reads them at write time and writes what it sees with the UTC time. The figures in `./source.md` section 3 are planning-time readings that already moved (25 processes at 21:14 UTC and 32 at 21:27 UTC on 2026-12-01) and are used only if the executor cannot read.
- The final report of the run that executes this plan, not the file, carries the six-item list of issue text that conflicts with the owner's decision and the request that the coordinator ask the owner to amend it (`./source.md` section 7, with item 3 as corrected in Revision 1).
- Plain English, no em dashes. Mark every row that was not observed `unobserved` and say what was tried and what would observe it.
Start sha: 2103cd78d3ddfad92892859bc28163b0c1313341
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-live-test.md b/docs/designs/issue-watcher-live-test.md
new file mode 100644
index 000000000..1abbd2b6c
--- /dev/null
+++ b/docs/designs/issue-watcher-live-test.md
@@ -0,0 +1,34 @@
+# Issue watcher live-test record (partial, read-only observation)
+
+This is a partial record, written from read-only observation on 2026-12-02 at about 06:05 UTC. **The live test of `docs/designs/issue-watcher-setup.md` section 14.1 has NOT been run.** So the gates of sections 8.5 and 14.2 of that runbook stay closed, and this file passes none of them. It only starts the permission-mode table of section 14.1.2 with what could be read without running a test, and it marks every row that could not be read as `unobserved`.
+
+## What the verdict means
+
+Each row of the permission-mode table has exactly one verdict, as section 14.1.2 of the runbook defines them:
+
+- `bypass (at launch)`: the argv of the live `claude` process (for example `ps -o args= -p <pid>`) holds the token `--dangerously-skip-permissions` or the token pair `--permission-mode bypassPermissions`, or the in-session indicator shows bypass. It says nothing about later changes.
+- `default`: only an explicit in-session observation of default mode on that session, or a raw hook payload of that session that holds `permission_mode: "default"`.
+- `other: <mode>`: an explicit other mode read from the argv or the indicator, for example `acceptEdits` or `plan`.
+- `conflict`: two sources you read disagree. Record both values and pick neither.
+- `unobserved`: no acceptable source was read. Say what was tried.
+
+Never take a verdict from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. Match tokens exactly: `--allow-dangerously-skip-permissions` is not bypass. Do not read the process environment, because it can carry auth tokens; both ccsession knobs (`CCSESSION_PERMISSIONS`, `CC_CLAUDE_FLAGS`) end up on the argv. A row for one session kind never covers another kind.
+
+## What was read and how
+
+The commands used, exactly as they were run:
+
+- the filtered process read below;
+- `orca terminal list --json` (terminal handle, worktree path and title only);
+- `orca --version`;
+- `claude --version`.
+
+The process read is this filtered loop. It prints one line per process (folder name, start time, and two counts) and never the argv:
+
+```text
+for pid in $(pgrep -x claude); do printf '%s\t%s\t%s\t%s\n' "$(readlink /proc/$pid/cwd | awk -F/ '{print $NF}')" "$(ps -o lstart= -p $pid)" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cx -- '--dangerously-skip-permissions')" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cxE -- '--permission-mode|--allow-dangerously-skip-permissions|bypassPermissions|acceptEdits|plan|dontAsk')"; done
+```
+
+The `ps` output is consumed inside the command and never reaches the terminal. No process environment was read. Only the folder name, the start time and the two token counts were kept. `orca terminal list` carries no process id, so no process is tied to a terminal.
+
+Versions read at write time: Orca CLI 1.4.245-aidev02.5fa1a6608658; Claude Code 2.1.334.
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/start-commit.txt b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/start-commit.txt
new file mode 100644
index 000000000..50206c4f0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/start-commit.txt
@@ -0,0 +1 @@
+51fc6270156bf7cb090c991ecc562a51bb6bcb80
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-read-time.txt b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-read-time.txt
new file mode 100644
index 000000000..85dd31da9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-read-time.txt
@@ -0,0 +1 @@
+2026-12-02T06:05:55Z
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-process-read.txt b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-process-read.txt
new file mode 100644
index 000000000..dc5d2f391
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-process-read.txt
@@ -0,0 +1,30 @@
+Coordinator	Tue Dec  1 18:20:50 2026	1	0
+Coordinator	Tue Dec  1 18:20:50 2026	1	0
+Coordinator	Tue Dec  1 18:20:50 2026	1	0
+Coordinator	Tue Dec  1 18:20:52 2026	1	0
+Coordinator	Tue Dec  1 18:20:55 2026	1	0
+issue-549-rpanel	Tue Dec  1 18:21:24 2026	1	0
+Coordinator	Tue Dec  1 18:25:03 2026	2	0
+Coordinator	Tue Dec  1 18:25:43 2026	2	0
+Coordinator	Tue Dec  1 18:26:23 2026	2	0
+Coordinator	Tue Dec  1 18:27:00 2026	2	0
+Ironeye	Tue Dec  1 19:23:16 2026	1	0
+issue-755-runuse	Wed Dec  2 04:04:51 2026	2	0
+issue-997	Wed Dec  2 04:07:37 2026	2	0
+issue-997	Wed Dec  2 04:17:21 2026	2	0
+Coordinator	Wed Dec  2 04:21:42 2026	1	0
+Coordinator	Wed Dec  2 05:11:14 2026	2	1
+Coordinator	Wed Dec  2 05:16:13 2026	2	0
+Coordinator	Wed Dec  2 05:17:15 2026	2	0
+issue-819	Wed Dec  2 05:19:28 2026	2	0
+issue-725	Wed Dec  2 05:20:42 2026	2	0
+issue-772	Wed Dec  2 05:20:55 2026	2	0
+issue-998	Wed Dec  2 05:30:12 2026	2	0
+issue-1057	Wed Dec  2 05:47:54 2026	2	0
+issue-818	Tue Dec  1 21:14:04 2026	2	0
+issue-818	Tue Dec  1 21:14:59 2026	1	0
+issue-695	Tue Dec  1 21:22:19 2026	1	0
+issue-718	Tue Dec  1 21:22:49 2026	1	0
+issue-950	Tue Dec  1 21:24:14 2026	1	0
+issue-755-runuse	Tue Dec  1 21:53:29 2026	2	0
+Coordinator	Wed Dec  2 00:37:51 2026	1	0
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-checks.log b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-checks.log
new file mode 100644
index 000000000..a7fe1348e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t1-checks.log
@@ -0,0 +1,27 @@
+## T1 acceptance checks 2026-12-02T06:06:29Z
+# AC1 file exists + first screen
+exists
+has NOT been run
+stay closed
+enabled mentioned: 0
+# AC2 start commit
+41
+51fc6270156bf7cb090c991ecc562a51bb6bcb80
+is-ancestor ok
+# AC3 verdict names + never list
+bypass (at launch): 1
+`default`: 2
+other: <mode>: 1
+`conflict`: 1
+`unobserved`: 2
+1
+never-list sentence present: 1
+# AC4 token list
+      2 --allow-dangerously-skip-permissions
+      2 --dangerously-skip-permissions
+check A (must be empty):
+check B (must be empty):
+# AC5 versions
+orca: 1.4.245-aidev02.5fa1a6608658
+claude: 2.1.334 (Claude Code)
+34:Versions read at write time: Orca CLI 1.4.245-aidev02.5fa1a6608658; Claude Code 2.1.334.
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
