38672f7426315603624a9a82127275979c0e4bf6
Review one task for spec compliance.

Task brief: ## Task 3: Add the context observations and the launch-code facts

Depends on: Task 2

In `docs/designs/issue-watcher-live-test.md` add the section "Context observations (not live-test rows)": a table built from the filtered loop of Task 1, run again at write time, with columns folder, number of processes, start times (UTC), and the distribution of the `--dangerously-skip-permissions` token count per process (how many processes carry it zero, one, two or more times). State above the table that folder names are cwd only and prove no session kind, that the table gives no verdict to any kind, and report what the read showed for the other mode tokens (the second count of the loop) as it was. If a count is not one, say so; if the cause of a double token is not known, say that it is UNVERIFIED.

Then add the section "Launch code that sets the argv" with two facts. First, `launch_argv` in `src/superclaude/cli/issue_watch/launch.py` builds a 12-element argv with no permission flag, and `retry_argv` makes it 14 (read the current line ranges at write time; 145 to 166 and 169 to 182 at planning). Second, the claim launcher in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (the `argv = ["orca", "agent", "launch", "--agent", "claude", "--worktree"]` block near line 2013) builds `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt "[sc-launch:v1:<nonce>] Read .dev/issues/<N>/launch-prompt.md and follow it." --json` with no permission flag. Say that this section is mechanism and not a verdict source, and that the poll launch's mode therefore comes from Orca's Claude command, its environment, `CC_CLAUDE_FLAGS` and Claude Code settings, as `docs/designs/issue-watcher-setup.md` section 14.2 says.

Acceptance criteria:
- The process total in the table equals the number of lines `pgrep -x claude` printed at write time, and the zero, one, two and more counts add up to that total (any distribution is acceptable).
- The line numbers written for `launch_argv`, `retry_argv` and the claim launcher block match a fresh Read of those two files at write time.
- The section states "not a verdict source", and the context table is never cited as evidence in the permission-mode table of Task 2.
- No raw argv, environment value, token value or `--settings` JSON content appears: `grep -nE -- 'sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|[A-Z_]*(TOKEN|SECRET|PASSWORD|API_KEY)=|Bearer [A-Za-z0-9._-]{8,}|^[[:space:]]*([0-9]+[[:space:]]+)?([^ ]*/)?claude --' docs/designs/issue-watcher-live-test.md` prints nothing (it flags key and token shapes, secret assignments, and a line that starts with a pasted `claude --` argv).

AC ids (source order, one per acceptance bullet):
T3.AC1: The process total in the table equals the number of lines `pgrep -x claude` printed at write time, and the zero, one, two and more counts add up to that total (any distribution is acceptable).
T3.AC2: The line numbers written for `launch_argv`, `retry_argv` and the claim launcher block match a fresh Read of those two files at write time.
T3.AC3: The section states "not a verdict source", and the context table is never cited as evidence in the permission-mode table of Task 2.
T3.AC4: No raw argv, environment value, token value or `--settings` JSON content appears: `grep -nE -- 'sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|[A-Z_]*(TOKEN|SECRET|PASSWORD|API_KEY)=|Bearer [A-Za-z0-9._-]{8,}|^[[:space:]]*([0-9]+[[:space:]]+)?([^ ]*/)?claude --' docs/designs/issue-watcher-live-test.md` prints nothing (it flags key and token shapes, secret assignments, and a line that starts with a pasted `claude --` argv).
Global constraints: ## Constraints

- Documentation only. No file under `src/` or `tests/` changes, and no refusal, flag or check for a second approver is built.
- No commit, no push. Do not stage `.dev/issues/`. Staging `.dev/tasks` follows the repo rule.
- The only file this plan creates or edits in the repo is `docs/designs/issue-watcher-live-test.md` (plus the package's own `./artifacts/` files). Gate text in `docs/designs/issue-watcher-setup.md` (sections 8.5, 8.6, 14.1, 14.2, 15) is not edited.
- The verdict rule is copied from `docs/designs/issue-watcher-setup.md` section 14.1.2 and is not weakened. A verdict is never taken from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. The token `--allow-dangerously-skip-permissions` is not bypass. A row for one session kind never covers another kind.
- Read process arguments only through the filtered commands of Task 1, which print counts and non-secret fields and nothing else. Never print or store a raw process argv, a process environment, a token value, or the content of a `--settings` argument. The elided quote `--settings {...}` taken from `docs/designs/issue-pipeline-fu1.md` is allowed; real `--settings` JSON content is not.
- Process facts are time-bound. The executor reads them at write time and writes what it sees with the UTC time. The figures in `./source.md` section 3 are planning-time readings that already moved (25 processes at 21:14 UTC and 32 at 21:27 UTC on 2026-12-01) and are used only if the executor cannot read.
- The final report of the run that executes this plan, not the file, carries the six-item list of issue text that conflicts with the owner's decision and the request that the coordinator ask the owner to amend it (`./source.md` section 7, with item 3 as corrected in Revision 1).
- Plain English, no em dashes. Mark every row that was not observed `unobserved` and say what was tried and what would observe it.
Start sha: 38672f7426315603624a9a82127275979c0e4bf6
Diff against the start snapshot: --- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -50,3 +50,36 @@
 - An observation that is not a row. At 06:07:57Z six live `claude` argv lines held the claim launcher's marker `[sc-launch:v1:` (folders issue-997, issue-819, issue-725, issue-772, issue-998 and issue-1057). Each carries `--dangerously-skip-permissions` twice and no other mode token. They were started by the launcher of the claim skill itself. Whether any of them counts as the `hand` or the `poll` launch of section 14.1.2, and which terminal each belongs to, is not demonstrated here, so no row above was changed. It is for the owner and the coordinator to decide whether such a read can stand as a `claim` row.
 
 Section 14.2 of the runbook (line 660) says each kind needs a `hand` row of `default`, or of `bypass (at launch)` or `other: <mode>` together with the owner's acceptance for that kind. Rows 1, 2 and 4 give no mode pass: row 1 has no recorded acceptance, and rows 2 and 4 are `unobserved`. Row 3 is the poll row; it cannot exist before the watcher's first real poll launch.
+
+## Context observations (not live-test rows)
+
+This table was built from a second run of the filtered loop of "What was read and how", at 2026-12-02T06:10:18Z. Folder names are the working folder of the process only and prove no session kind. This table gives no verdict to any kind and is never cited as evidence in the permission-mode table above. Start times are UTC, written month-day and time, all in 2026.
+
+| Folder | Processes | Start times (UTC) | Flag count 0 / 1 / 2 or more | Processes with a non-zero other-token count |
+|---|---|---|---|---|
+| Coordinator | 15 | 12-01 18:20:50; 12-01 18:20:50; 12-01 18:20:50; 12-01 18:20:52; 12-01 18:20:55; 12-01 18:25:03; 12-01 18:25:43; 12-01 18:26:23; 12-01 18:27:00; 12-02 00:37:51; 12-02 04:21:42; 12-02 05:11:14; 12-02 05:16:13; 12-02 05:17:15; 12-02 06:08:58 | 0 / 8 / 7 | 1 |
+| Ironeye | 1 | 12-01 19:23:16 | 0 / 1 / 0 | 0 |
+| issue-1057 | 1 | 12-02 05:47:54 | 0 / 0 / 1 | 0 |
+| issue-718 | 1 | 12-01 21:22:49 | 0 / 1 / 0 | 0 |
+| issue-725 | 1 | 12-02 05:20:42 | 0 / 0 / 1 | 0 |
+| issue-755-runuse | 2 | 12-01 21:53:29; 12-02 04:04:51 | 0 / 0 / 2 | 0 |
+| issue-772 | 1 | 12-02 05:20:55 | 0 / 0 / 1 | 0 |
+| issue-818 | 2 | 12-01 21:14:04; 12-01 21:14:59 | 0 / 1 / 1 | 0 |
+| issue-819 | 1 | 12-02 05:19:28 | 0 / 0 / 1 | 0 |
+| issue-950 | 1 | 12-01 21:24:14 | 0 / 1 / 0 | 0 |
+| issue-998 | 1 | 12-02 05:30:12 | 0 / 0 / 1 | 0 |
+
+What the read showed, as it was:
+
+- 27 processes. None had a flag count of 0, 12 had it once, and 15 had it two or more times (the count of processes the loop printed equals the count `pgrep -x claude` gave at that time, 27). The earlier read of this session (30 processes at 2026-12-02T06:05:55Z) and the planning-time reads (25 and 32 on 2026-12-01) differ, so process counts change within minutes.
+- One process (folder Coordinator) had a non-zero other-token count. A count-only check of each other token on that process showed the bare word `plan` once and zero of `--permission-mode`, `--allow-dangerously-skip-permissions`, `bypassPermissions`, `acceptEdits` and `dontAsk`. So no other mode flag was seen. What that word is (for example an ordinary word inside a prompt) is UNVERIFIED, because the argv was not printed.
+- Some processes carry the bypass token twice. The cause is UNVERIFIED: reading it would need the ccsession or Orca source, which is not an acceptable verdict source.
+
+## Launch code that sets the argv
+
+This section is mechanism, not a verdict source. It says what the code builds, and a mode is never taken from the code.
+
+- `launch_argv` in `src/superclaude/cli/issue_watch/launch.py` (lines 145 to 166) builds a 12-element argv: `orca`, `agent`, `launch`, `--agent`, the agent name, `--worktree`, `path:<worktree>`, `--surface`, `terminal`, `--prompt`, the prompt, `--json`. It has no permission flag. `retry_argv` (lines 169 to 182) puts `--retry-launch <id>` before `--json`, which makes it 14 elements.
+- The claim launcher in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (lines 2012 to 2016; the `argv = ["orca", "agent", "launch", "--agent", "claude", "--worktree"]` block starts at line 2013) builds `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt "[sc-launch:v1:<nonce>] Read .dev/issues/<N>/launch-prompt.md and follow it." --json`. It has no permission flag.
+
+Because neither launch adds a permission flag, the mode of a poll launch comes from Orca's Claude command, its environment, `CC_CLAUDE_FLAGS` and Claude Code settings, as section 14.2 of the runbook says.
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-read-time.txt b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-read-time.txt
new file mode 100644
index 000000000..40b9b7c9b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-read-time.txt
@@ -0,0 +1 @@
+2026-12-02T06:10:18Z
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-process-read.txt b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-process-read.txt
new file mode 100644
index 000000000..3c6d61918
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-process-read.txt
@@ -0,0 +1,27 @@
+Coordinator	Tue Dec  1 18:20:50 2026	1	0
+Coordinator	Tue Dec  1 18:20:50 2026	1	0
+Coordinator	Tue Dec  1 18:20:50 2026	1	0
+Coordinator	Tue Dec  1 18:20:52 2026	1	0
+Coordinator	Tue Dec  1 18:20:55 2026	1	0
+Coordinator	Tue Dec  1 18:25:03 2026	2	0
+Coordinator	Tue Dec  1 18:25:43 2026	2	0
+Coordinator	Tue Dec  1 18:26:23 2026	2	0
+Coordinator	Tue Dec  1 18:27:00 2026	2	0
+Ironeye	Tue Dec  1 19:23:16 2026	1	0
+issue-755-runuse	Wed Dec  2 04:04:51 2026	2	0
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
+issue-718	Tue Dec  1 21:22:49 2026	1	0
+issue-950	Tue Dec  1 21:24:14 2026	1	0
+Coordinator	Wed Dec  2 06:08:58 2026	1	0
+issue-755-runuse	Tue Dec  1 21:53:29 2026	2	0
+Coordinator	Wed Dec  2 00:37:51 2026	1	0
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-other-tokens.txt b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-other-tokens.txt
new file mode 100644
index 000000000..e6f22afc2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-other-tokens.txt
@@ -0,0 +1 @@
+Coordinator	permission-mode=0 allow-dangerously=0 bypassPermissions=0 acceptEdits=0 plan=1 dontAsk=0
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-checks.log b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-checks.log
new file mode 100644
index 000000000..bd420da59
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t3-checks.log
@@ -0,0 +1,40 @@
+## T3 acceptance checks 2026-12-02T06:10:53Z
+# AC1 totals
+loop lines printed: 27
+sum of Processes column: 27
+flag count 0/1/2+ in table: 0 / 12 / 15 (sum 27)
+per-folder row sums equal their Processes:
+ok  Coordinator  15 15
+ok  Ironeye  1 1
+ok  issue-1057  1 1
+ok  issue-718  1 1
+ok  issue-725  1 1
+ok  issue-755-runuse  2 2
+ok  issue-772  1 1
+ok  issue-818  2 2
+ok  issue-819  1 1
+ok  issue-950  1 1
+ok  issue-998  1 1
+# AC2 line numbers (fresh read)
+launch.py:145: def launch_argv(orca: str, worktree: Path | str, prompt: str) -> list[
+launch.py:153:     return [
+launch.py:166:     ]
+launch.py:169: def retry_argv(
+launch.py:182:     return [*argv[:-1], "--retry-launch", operation_id, argv[-1]]
+orca_worktree.py:2012:     text = f"Read .dev/issues/{number}/launch-prompt.md and follow it."
+orca_worktree.py:2013:     argv = ["orca", "agent", "launch", "--agent", "claude", "--worktree"]
+orca_worktree.py:2015:     marked = argv + [f"[sc-launch:v1:{nonce}] {text}", "--json"]
+orca_worktree.py:2016:     res = run(marked)
+# AC3 wording
+1
+context table cited inside the permission-mode section (lines between the headings), expect 0:
+0
+# AC4 token and secret checks
+      3 --allow-dangerously-skip-permissions
+      4 --dangerously-skip-permissions
+      1 --settings
+check A:
+check B:
+secrets:
+em dashes: 0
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
