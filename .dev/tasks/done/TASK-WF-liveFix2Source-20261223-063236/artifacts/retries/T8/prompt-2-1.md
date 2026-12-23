117822fa09817a415c749a2d04461a23ddc868bd
Review one task for spec compliance.

Task brief:
## Task 8: Update the guides, the command text and the worker contract

Depends on: Task 6
Depends on: Task 7

Change the class count to nine and describe `working` from the log and `live but silent` in `docs/user-guide/orchestrator-mode.md` (lines 65 and 74), `docs/user-guide/commands.md` (lines 910 and 918), `docs/user-guide/flags.md` (line 308) and `src/superclaude/commands/sweep.md` (line 14). In `src/superclaude/core/WORKER-CONTRACT.md` (line 155) say that a wake whose row moves to `live but silent` is the same inspection prompt as `quiet`, never a stall verdict. Refresh the local dev copies with `make sync-dev`. Write the limits for the pull request body to `./artifacts/t8-pr-limits.md`.

Acceptance criteria:
- T8.AC1: `grep -rnE "(8|eight) classes" docs src/superclaude plugins` prints nothing about the sweep.
- T8.AC2: `./artifacts/t8-pr-limits.md` states every limit: a silent session with no Orca row, a doubtful join, or an unsettled row Orca does not call live is not reported silent; a command longer than the limit reads `live but silent`; a follow-up Dispatch in a reused terminal shows on the earlier row; the first scan may announce several silent rows; a silent row that leaves the window wakes once more; a known row (not held) that is unread sends no wake for its change, including a `live but silent` row with an unreadable contract or a transcript changed during the read (F-03); `make check-plugin-mirror` does not exist and was not run.
- T8.AC3: The guides state the first of those limits.
- T8.AC4: `make verify-sync`, `make lint` and `uv run pytest tests/sweep tests/coord_watch tests/observe` pass, and no `.claude/` file is staged.
- T8.AC5: Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:155

Coordinator addition to this task (authorized without a new plan review): a Medium finding of the plan's re-review that cannot be fixed in code goes into the limits list with its effect. F-06 is stated there for both cases (a watcher not yet seeded stores every row without a wake; a seeded one announces a stored row only after a second scan). The list also carries limits found by the reviews of Tasks 2, 5 and 6. The check outputs of this task are saved as `t8-sync.log`, `t8-lint.log` and `t8-test.log` in the package's `artifacts/` folder.

Global constraints:

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

Start sha: 117822fa09817a415c749a2d04461a23ddc868bd
Diff against the start snapshot:
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index 368a94f9d..44515bfdf 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -62,7 +62,7 @@ superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <di
 **What you get:**
 
 - A report at `<root>/.dev/sweeps/<YYYYMMDD-HHMMSS>-sweep.md` ending with `Report complete`. Thirteen sections, in this order: header, source coverage, waiting on a person (a), asks waiting for the owner, waiting on a person (b), could not determine, retained problems, sessions, worktrees, historical, shift brief, what could not be determined, and a footer. The asks section is always printed. It lists each open terminal ask (a worker terminal whose last turn ends in a `DECISION NEEDED:` line, or that stops at a pending interactive selection) with its age, whether it is past the 10 minute delivery limit, and the question printed word for word; with none found it says so and adds that this is not an all-clear. The header says which source the Run ids came from when they came from the Run ledger, and shows `Last complete ask scan: <time>` (with a lapse line when that time is older than the delivery limit) once an ask scan is recorded.
-- Every session lands in one of eight classes: `waiting on a person`, `stalled (proved)`, `fenced`, `working`, `finished`, `idle`, `person session (active)` and `could not determine`.
+- Every session lands in one of nine classes: `waiting on a person`, `stalled (proved)`, `fenced`, `working`, `finished`, `idle`, `person session (active)`, `could not determine` and `live but silent`.
 - One JSON object on standard output with the schema version, scope, window, rows, worktrees, `summary` and `report_path`.
 - Exit codes: `0` published; `1` internal error or publish failure (message starts with `[sweep <stage>]`); `2` usage error, nothing written.
 
@@ -71,7 +71,8 @@ superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <di
 **Limits to read before you trust a count:**
 
 - `stalled (proved)` and `fenced` are never observed yet, so a zero there means nothing. The counts carry the mark `(not observed in Phase 1)`.
-- `working` is produced. A session is `working` when Orca reports its liveness as live and its outcome as in progress, and its agent-wait field is present and empty (the field names were captured from a running worker on 2026-11-16). A worker that does not meet all four conditions, for example one whose evidence is missing, reads `could not determine`. What a non-empty agent-wait value means was never captured, so that case is UNVERIFIED: such a session is classed as waiting on a person by an earlier rule, not as `working`.
+- `working` comes first from the session's own log: the session replied, or one of its helpers wrote its log, within the last 45 minutes. This holds whatever Orca says about the job, with two exceptions: after Orca has closed a job the reply must be more than 60 seconds later than the close, and a session with no Orca row that a person started stays a person session. Waiting on a person and the other earlier rules still come first. A session is also `working` when Orca reports its liveness as live and its outcome as in progress, its agent-wait field is present and empty (the field names were captured from a running worker on 2026-11-16), and the log does not show it silent. What a non-empty agent-wait value means was never captured, so that case is UNVERIFIED: such a session is classed as waiting on a person by an earlier rule, not as `working`.
+- `live but silent` is a worker with an Orca row and a readable log whose last reply (or job start, when no reply was read) is more than 45 minutes old, and that either Orca calls live while it is not finished, or replied again after its job closed, inside the sweep window. It is a request to look, never a stall verdict: one command that runs longer than 45 minutes reads the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job still open that Orca does not call live is not reported silent.
 - `Safe to close` and `Removable` never say `yes`. `Next inspection` and the other advisory columns are observations, not advice. You or the coordinator decides.
 - Remote hosts are never scanned, so every total is a lower bound.
 - A transcript up to 4 MiB is read whole. A larger one is read backward from its end, 1 MiB at a time, until a person's reply is found, and stops at 32 MiB. A session that is cut with no person's reply found is `Ask coverage unknown` and keeps the ask scan from being complete, unless it has been idle past the window and no Orca worker joins it: then it is listed in `ask_coverage.excluded_rows` and does not count against `complete`.
@@ -97,7 +98,7 @@ New since 6.1.0. A worker's `return-contract.yaml` lives in its worktree, and th
 - **Before removing the worktree**, the coordinator runs `superclaude contract keep --check --root <coordinator checkout> --dispatch <dispatch id>` and removes the worktree only when it exits `0`. A pass is necessary and not sufficient: only the sweep can test the run id and the dispatch window.
 - **Exempt:** a child worker that was never admitted, or a discarded experiment, has no kept copy.
 
-The option table is in [CLI groups](cli-groups.md#superclaude-contract). The sweep lists settled workers whose contract it could not read under "Settled workers with no contract read".
+The option table is in [CLI groups](cli-groups.md#superclaude-contract). The sweep lists settled workers whose contract it could not read, and that match no other class, under "Settled workers with no contract read".
 
 ## `/sc:coordinator`: opening the coordinator session
 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 44f588ddb..de6931e95 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -907,7 +907,7 @@ An unknown flag, a flag with no value (`--fast` is the one flag that takes none)
 
 **What you get:**
 
-- One report, `<root>/.dev/sweeps/<YYYYMMDD-HHMMSS>-sweep.md`, ending with `Report complete`. It has thirteen sections: header, source coverage, waiting on a person (a), asks waiting for the owner (always printed), waiting on a person (b), could not determine, retained problems, sessions, worktrees, historical, shift brief, what could not be determined, and a footer. Every session lands in one of eight classes (waiting on a person, stalled (proved), fenced, working, finished, idle, person session (active), could not determine). Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine, and having no readable contract never makes a worker finished or safe to close; the one exception is a worker whose Orca body starts with `guard refused:`, which is classed finished by its own rule and is not in that group. The sessions table also states `Safe to close`, `Removable` and `Next inspection`; these are observations, not advice, and the coordinator or person decides.
+- One report, `<root>/.dev/sweeps/<YYYYMMDD-HHMMSS>-sweep.md`, ending with `Report complete`. It has thirteen sections: header, source coverage, waiting on a person (a), asks waiting for the owner (always printed), waiting on a person (b), could not determine, retained problems, sessions, worktrees, historical, shift brief, what could not be determined, and a footer. Every session lands in one of nine classes (waiting on a person, stalled (proved), fenced, working, finished, idle, person session (active), could not determine, live but silent). Workers that settled in Orca, have no readable contract and match no other rule (such as `working` or `live but silent`) are listed under "Settled workers with no contract read" inside could not determine, and having no readable contract never makes a worker finished or safe to close; the one exception is a worker whose Orca body starts with `guard refused:`, which is classed finished by its own rule and is not in that group. The sessions table also states `Safe to close`, `Removable` and `Next inspection`; these are observations, not advice, and the coordinator or person decides.
 - One JSON object on standard output (schema version, scope, window, `orca_available`, sources, rows, worktrees, `summary` and `report_path`).
 - Exit codes: `0` the report was published; `1` an internal error or a publish failure (the message starts with `[sweep <stage>]`); `2` a usage error, with nothing written.
 - A chat reply that prints the session counts and the report path. It follows the normal reply format, except for the one narrowly defined reply that an assigned coordinator session sends after a successful run (see the sweep chat-summary exception in the `pragmatic` output style).
@@ -915,7 +915,8 @@ An unknown flag, a flag with no value (`--fast` is the one flag that takes none)
 **Phase 1 limits (read these before you trust a count):**
 
 - The classes `stalled (proved)` and `fenced` are never observed in Phase 1, so a zero there means nothing. The counts carry the mark `(not observed in Phase 1)`.
-- The class `working` is produced only when four conditions all hold for a worker: Orca's liveness verdict is `live`, its outcome is `in_progress`, its `agentWait` field is present, and that field is null. The names of those fields were captured from a running worker on 2026-11-16 (`classify.py`, `_rule_working`). What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried. A worker that does not meet all four conditions falls through to the later rules and often reads `could not determine`.
+- A session is `working` when its own log shows a reply (its own or a helper's) in the last 45 minutes, whatever Orca says about its job; after Orca has closed the job the reply must be more than 60 seconds later than the close, and a session with no Orca row that a person started stays a person session. A worker is also `working` when Orca's liveness verdict is `live`, its outcome is `in_progress`, its `agentWait` field is present and null, and the log does not show it silent. The names of those fields were captured from a running worker on 2026-11-16 (`classify.py`, `_rule_working`). What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried.
+- `live but silent` is a worker with an Orca row and a readable log whose last reply (or job start, when no reply was read) is more than 45 minutes old, and that either Orca calls live while it is not finished, or replied again after its job closed, inside the sweep window. It asks for an inspection and never states a stall. A silent session with no Orca row, a doubtful join between a row and its log, or a job still open that Orca does not call live is not reported silent.
 - `Safe to close` and `Removable` never say `yes`.
 - Remote hosts are never scanned, so every total is a lower bound.
 - During an Orca outage on an exit 0 run, the report states the outage, but the coordinator's short chat reply prints the counts and the path alone.
diff --git a/docs/user-guide/flags.md b/docs/user-guide/flags.md
index babbeaf93..346a41acc 100644
--- a/docs/user-guide/flags.md
+++ b/docs/user-guide/flags.md
@@ -305,7 +305,7 @@ A missing or malformed version (a leading `v` included), an unknown or repeated
 | `--root` | The checkout root; it also decides which project is read | Folder holding `.git` (default: found by walking up from the current folder) |
 | `--output` | The report folder | `<root>/.dev/sweeps/` or a folder below it (the default) |
 
-It only reads. The report has 13 sections and puts every session in one of 8 classes; see [the commands reference](commands.md#scsweep---read-only-run-worktree-and-session-report). It is for a coordinator or a person, never a dispatched worker.
+It only reads. The report has 13 sections and puts every session in one of 9 classes; see [the commands reference](commands.md#scsweep---read-only-run-worktree-and-session-report). It is for a coordinator or a person, never a dispatched worker.
 
 ### Worktrees Command Flags (`/sc:worktrees`)
 
diff --git a/src/superclaude/commands/sweep.md b/src/superclaude/commands/sweep.md
index f9b73f715..5010a6f55 100644
--- a/src/superclaude/commands/sweep.md
+++ b/src/superclaude/commands/sweep.md
@@ -11,7 +11,7 @@ allowed-tools: Skill
 
 # /sc:sweep: Read-only Report on Orca Runs, Worktrees and Sessions
 
-Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of eight classes (for example working, waiting on a person, idle, finished, stalled (proved), or could not determine), lists what waits on a person and why, and lists every source it could not read. Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder `<root>/.dev/sweeps/` it also rewrites `latest.json` in place with the same JSON (the file `superclaude observe` reads; the old content is first copied to `latest.json.bak`, so a tab kept open on the file follows it) and deletes its own reports older than one hour.
+Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of nine classes (for example working, waiting on a person, idle, finished, stalled (proved), live but silent, or could not determine), lists what waits on a person and why, and lists every source it could not read. A session whose own log shows a reply in the last 45 minutes is `working` even when Orca says its job is over (the reply must then be more than 60 seconds later than the close), except a session with no Orca row that a person started, which stays a person session; waiting on a person and the other earlier rules still come first. A worker that has not replied for longer, and that Orca calls live while it is not finished or that replied again after its job closed (inside the sweep window), is `live but silent`: a request to look, never a stall verdict. A silent session with no Orca row, a doubtful join between a row and its log, or a job still open that Orca does not call live is not reported silent. Workers that settled in Orca, have no readable contract and match no other rule (such as `working` or `live but silent`) are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder `<root>/.dev/sweeps/` it also rewrites `latest.json` in place with the same JSON (the file `superclaude observe` reads; the old content is first copied to `latest.json.bak`, so a tab kept open on the file follows it) and deletes its own reports older than one hour.
 
 The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides. In Phase 1 the classes stalled (proved) and fenced are not observed, so a zero count there means nothing; the report says so.
 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 93b430b60..7c9e55355 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -152,7 +152,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - Deadline W is `max(10 min, 2 x the observed median heartbeat interval)`, or the worker's declared `expect_silence_min`, capped at 45 minutes.
 - A semantic change is a substantive change of the progress token, the contract file or the transcript content. A message arrival or a repeated identical read is not one.
 - Starting values: startup grace 10 minutes; a read-only probe after 10 minutes with no semantic change; a named state or an L5 report by 15 minutes after the last semantic change; an unreachable report after 10 minutes of continuous `unverifiable`.
-- Background runs: when a worker says it waits on a background run, the coordinator checks on each later wake that the process still runs and when the output file the worker named last changed (a `stat` of that file and a process check), not the screen text. This read-only check is an L1 probe and the one stated exception to the sentence of WC-11 that the liveness `stat` reads only the worker's own contract path and report directory; it covers only the output file the worker said it waits on and the process check. A `[SWEEP-CHANGE]` wake whose change shows `progress` moving to `quiet` is an inspection prompt for that check (one L1 probe), never a stall verdict, because only Orca's stall proofs make a worker stalled; a wake that shows `progress` moving back to `advancing` needs no action.
+- Background runs: when a worker says it waits on a background run, the coordinator checks on each later wake that the process still runs and when the output file the worker named last changed (a `stat` of that file and a process check), not the screen text. This read-only check is an L1 probe and the one stated exception to the sentence of WC-11 that the liveness `stat` reads only the worker's own contract path and report directory; it covers only the output file the worker said it waits on and the process check. A `[SWEEP-CHANGE]` wake whose change shows `progress` moving to `quiet` is an inspection prompt for that check (one L1 probe), never a stall verdict, because only Orca's stall proofs make a worker stalled; a wake that shows `progress` moving back to `advancing` needs no action. A wake whose row moves to `live but silent` is the same inspection prompt as `quiet`, never a stall verdict.
 
 **Terminal asks (S14).** A worker terminal whose last turn ends in an ask block that starts with a `DECISION NEEDED:` line (WC-20), or that stops at a pending interactive selection (an `AskUserQuestion` with no result yet), and whose ask id has no later answer, is state S14. It applies to every open worker terminal, with or without a Dispatch, including a session a person started.
 
diff --git a/.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md b/.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md
new file mode 100644
index 000000000..33565c98e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md
@@ -0,0 +1,15 @@
+## Known limits
+
+- A silent session with no Orca row, a doubtful join between a row and its log, or an unsettled row Orca does not call live is not reported silent.
+- A single command that runs longer than 45 minutes reads `live but silent`.
+- A follow-up Dispatch in a reused terminal shows on the earlier row.
+- The first scan after this change may announce several silent rows. A watcher that has not seeded yet stores every row without a wake, silent ones included, so a worker already silent at that first scan is not announced until it changes. A watcher that is already seeded announces at once a silent row it never stored, and a row it did store only after a second scan confirms the change.
+- A silent row that leaves the sweep window wakes once more.
+- A session on a closed job that replied again and then rests for more than 45 minutes reads `live but silent` and wakes, once for each such rest; only a session with no job moves between `working` and `could not determine` without a wake as a matter of course.
+- A known row (not held) that is unread sends no wake for its change, including a still-open task's `live but silent` row with an unreadable contract or a transcript that changed during the read.
+- A state file written before this change does not say which rows were settled, so a settled row whose class differs on the first scan after the upgrade can wake once.
+- A log over 4 MiB whose read end holds no reply reads `live but silent` even while one of its helpers is writing.
+- After a finished worker's worktree is removed its row can read `live but silent` if Orca still calls it live (how often it does is unverified); the watcher sends no wake for that.
+- The report still works out the age of a question from the time the scan started, so a question written during the scan shows an unknown age.
+- A change recorded without a wake can be undone when an older unsent watcher message is accepted on resend; a worker that was silent, replied and went silent again in that moment is then not announced a second time (found by reading, not reproduced).
+- `make check-plugin-mirror` does not exist and was not run.

Codegraph context
index_state=error access=none checked_at=2026-12-23T06:43:00Z projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1599 worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md b/.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md
index 0a1470fa0..33565c98e 100644
--- a/.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md
+++ b/.dev/tasks/to-do/TASK-WF-liveFix2Source-20261223-063236/artifacts/t8-pr-limits.md
@@ -3,7 +3,7 @@
 - A silent session with no Orca row, a doubtful join between a row and its log, or an unsettled row Orca does not call live is not reported silent.
 - A single command that runs longer than 45 minutes reads `live but silent`.
 - A follow-up Dispatch in a reused terminal shows on the earlier row.
-- The first scan may announce several silent rows. A watcher that has not seeded yet stores every row without a wake, silent ones included, so a worker already silent at that first scan is not announced until it changes. A watcher that is already seeded announces a stored row only after a second scan confirms the change.
+- The first scan after this change may announce several silent rows. A watcher that has not seeded yet stores every row without a wake, silent ones included, so a worker already silent at that first scan is not announced until it changes. A watcher that is already seeded announces at once a silent row it never stored, and a row it did store only after a second scan confirms the change.
 - A silent row that leaves the sweep window wakes once more.
 - A session on a closed job that replied again and then rests for more than 45 minutes reads `live but silent` and wakes, once for each such rest; only a session with no job moves between `working` and `could not determine` without a wake as a matter of course.
 - A known row (not held) that is unread sends no wake for its change, including a still-open task's `live but silent` row with an unreadable contract or a transcript that changed during the read.
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 015ad6cbe..de6931e95 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -907,7 +907,7 @@ An unknown flag, a flag with no value (`--fast` is the one flag that takes none)
 
 **What you get:**
 
-- One report, `<root>/.dev/sweeps/<YYYYMMDD-HHMMSS>-sweep.md`, ending with `Report complete`. It has thirteen sections: header, source coverage, waiting on a person (a), asks waiting for the owner (always printed), waiting on a person (b), could not determine, retained problems, sessions, worktrees, historical, shift brief, what could not be determined, and a footer. Every session lands in one of nine classes (waiting on a person, stalled (proved), fenced, working, finished, idle, person session (active), could not determine, live but silent). Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine, and having no readable contract never makes a worker finished or safe to close; the one exception is a worker whose Orca body starts with `guard refused:`, which is classed finished by its own rule and is not in that group. The sessions table also states `Safe to close`, `Removable` and `Next inspection`; these are observations, not advice, and the coordinator or person decides.
+- One report, `<root>/.dev/sweeps/<YYYYMMDD-HHMMSS>-sweep.md`, ending with `Report complete`. It has thirteen sections: header, source coverage, waiting on a person (a), asks waiting for the owner (always printed), waiting on a person (b), could not determine, retained problems, sessions, worktrees, historical, shift brief, what could not be determined, and a footer. Every session lands in one of nine classes (waiting on a person, stalled (proved), fenced, working, finished, idle, person session (active), could not determine, live but silent). Workers that settled in Orca, have no readable contract and match no other rule (such as `working` or `live but silent`) are listed under "Settled workers with no contract read" inside could not determine, and having no readable contract never makes a worker finished or safe to close; the one exception is a worker whose Orca body starts with `guard refused:`, which is classed finished by its own rule and is not in that group. The sessions table also states `Safe to close`, `Removable` and `Next inspection`; these are observations, not advice, and the coordinator or person decides.
 - One JSON object on standard output (schema version, scope, window, `orca_available`, sources, rows, worktrees, `summary` and `report_path`).
 - Exit codes: `0` the report was published; `1` an internal error or a publish failure (the message starts with `[sweep <stage>]`); `2` a usage error, with nothing written.
 - A chat reply that prints the session counts and the report path. It follows the normal reply format, except for the one narrowly defined reply that an assigned coordinator session sends after a successful run (see the sweep chat-summary exception in the `pragmatic` output style).
@@ -916,7 +916,7 @@ An unknown flag, a flag with no value (`--fast` is the one flag that takes none)
 
 - The classes `stalled (proved)` and `fenced` are never observed in Phase 1, so a zero there means nothing. The counts carry the mark `(not observed in Phase 1)`.
 - A session is `working` when its own log shows a reply (its own or a helper's) in the last 45 minutes, whatever Orca says about its job; after Orca has closed the job the reply must be more than 60 seconds later than the close, and a session with no Orca row that a person started stays a person session. A worker is also `working` when Orca's liveness verdict is `live`, its outcome is `in_progress`, its `agentWait` field is present and null, and the log does not show it silent. The names of those fields were captured from a running worker on 2026-11-16 (`classify.py`, `_rule_working`). What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried.
-- `live but silent` is a worker with an Orca row and a readable log whose last reply (or job start, when no reply was read) is more than 45 minutes old, and that either Orca calls live while it is not finished, or replied again after its job closed, inside the sweep window. It asks for an inspection and never states a stall. A silent session with no Orca row, a doubtful join between a row and its log, or an unfinished job Orca does not call live is not reported silent.
+- `live but silent` is a worker with an Orca row and a readable log whose last reply (or job start, when no reply was read) is more than 45 minutes old, and that either Orca calls live while it is not finished, or replied again after its job closed, inside the sweep window. It asks for an inspection and never states a stall. A silent session with no Orca row, a doubtful join between a row and its log, or a job still open that Orca does not call live is not reported silent.
 - `Safe to close` and `Removable` never say `yes`.
 - Remote hosts are never scanned, so every total is a lower bound.
 - During an Orca outage on an exit 0 run, the report states the outage, but the coordinator's short chat reply prints the counts and the path alone.
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index 34fc7fe46..44515bfdf 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -72,7 +72,7 @@ superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <di
 
 - `stalled (proved)` and `fenced` are never observed yet, so a zero there means nothing. The counts carry the mark `(not observed in Phase 1)`.
 - `working` comes first from the session's own log: the session replied, or one of its helpers wrote its log, within the last 45 minutes. This holds whatever Orca says about the job, with two exceptions: after Orca has closed a job the reply must be more than 60 seconds later than the close, and a session with no Orca row that a person started stays a person session. Waiting on a person and the other earlier rules still come first. A session is also `working` when Orca reports its liveness as live and its outcome as in progress, its agent-wait field is present and empty (the field names were captured from a running worker on 2026-11-16), and the log does not show it silent. What a non-empty agent-wait value means was never captured, so that case is UNVERIFIED: such a session is classed as waiting on a person by an earlier rule, not as `working`.
-- `live but silent` is a worker with an Orca row and a readable log whose last reply (or job start, when no reply was read) is more than 45 minutes old, and that either Orca calls live while it is not finished, or replied again after its job closed, inside the sweep window. It is a request to look, never a stall verdict: one command that runs longer than 45 minutes reads the same. A silent session with no Orca row, a doubtful join between a row and its log, or an unfinished job Orca does not call live is not reported silent.
+- `live but silent` is a worker with an Orca row and a readable log whose last reply (or job start, when no reply was read) is more than 45 minutes old, and that either Orca calls live while it is not finished, or replied again after its job closed, inside the sweep window. It is a request to look, never a stall verdict: one command that runs longer than 45 minutes reads the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job still open that Orca does not call live is not reported silent.
 - `Safe to close` and `Removable` never say `yes`. `Next inspection` and the other advisory columns are observations, not advice. You or the coordinator decides.
 - Remote hosts are never scanned, so every total is a lower bound.
 - A transcript up to 4 MiB is read whole. A larger one is read backward from its end, 1 MiB at a time, until a person's reply is found, and stops at 32 MiB. A session that is cut with no person's reply found is `Ask coverage unknown` and keeps the ask scan from being complete, unless it has been idle past the window and no Orca worker joins it: then it is listed in `ask_coverage.excluded_rows` and does not count against `complete`.
@@ -98,7 +98,7 @@ New since 6.1.0. A worker's `return-contract.yaml` lives in its worktree, and th
 - **Before removing the worktree**, the coordinator runs `superclaude contract keep --check --root <coordinator checkout> --dispatch <dispatch id>` and removes the worktree only when it exits `0`. A pass is necessary and not sufficient: only the sweep can test the run id and the dispatch window.
 - **Exempt:** a child worker that was never admitted, or a discarded experiment, has no kept copy.
 
-The option table is in [CLI groups](cli-groups.md#superclaude-contract). The sweep lists settled workers whose contract it could not read under "Settled workers with no contract read".
+The option table is in [CLI groups](cli-groups.md#superclaude-contract). The sweep lists settled workers whose contract it could not read, and that match no other class, under "Settled workers with no contract read".
 
 ## `/sc:coordinator`: opening the coordinator session
 
diff --git a/src/superclaude/commands/sweep.md b/src/superclaude/commands/sweep.md
index 5835c30ed..5010a6f55 100644
--- a/src/superclaude/commands/sweep.md
+++ b/src/superclaude/commands/sweep.md
@@ -11,7 +11,7 @@ allowed-tools: Skill
 
 # /sc:sweep: Read-only Report on Orca Runs, Worktrees and Sessions
 
-Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of nine classes (for example working, waiting on a person, idle, finished, stalled (proved), live but silent, or could not determine), lists what waits on a person and why, and lists every source it could not read. A session whose own log shows a reply in the last 45 minutes is `working` even when Orca says its job is over (the reply must then be more than 60 seconds later than the close); waiting on a person and the other earlier rules still come first. A worker that Orca calls live, or that replied again after its job closed, and that has not replied for longer is `live but silent`: a request to look, never a stall verdict. A silent session with no Orca row, a doubtful join between a row and its log, or an unfinished job Orca does not call live is not reported silent. Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder `<root>/.dev/sweeps/` it also rewrites `latest.json` in place with the same JSON (the file `superclaude observe` reads; the old content is first copied to `latest.json.bak`, so a tab kept open on the file follows it) and deletes its own reports older than one hour.
+Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of nine classes (for example working, waiting on a person, idle, finished, stalled (proved), live but silent, or could not determine), lists what waits on a person and why, and lists every source it could not read. A session whose own log shows a reply in the last 45 minutes is `working` even when Orca says its job is over (the reply must then be more than 60 seconds later than the close), except a session with no Orca row that a person started, which stays a person session; waiting on a person and the other earlier rules still come first. A worker that has not replied for longer, and that Orca calls live while it is not finished or that replied again after its job closed (inside the sweep window), is `live but silent`: a request to look, never a stall verdict. A silent session with no Orca row, a doubtful join between a row and its log, or a job still open that Orca does not call live is not reported silent. Workers that settled in Orca, have no readable contract and match no other rule (such as `working` or `live but silent`) are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder `<root>/.dev/sweeps/` it also rewrites `latest.json` in place with the same JSON (the file `superclaude observe` reads; the old content is first copied to `latest.json.bak`, so a tab kept open on the file follows it) and deletes its own reports older than one hour.
 
 The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides. In Phase 1 the classes stalled (proved) and fenced are not observed, so a zero count there means nothing; the report says so.
 
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/sweep.md:14 anchor=src/superclaude/cli/sweep/classify.py:343 chk=n,y,n,n family=guide-overclaim fix=add the exception for a session a person started that has no Orca row first=A1 origin=new: The command text says any session with a reply in the last 45 minutes is `working`. A person's own session is excluded in the code and reads `person session (active)`.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/sweep.md:14 anchor=src/superclaude/cli/sweep/classify.py:439 chk=n,y,n,n family=guide-overclaim fix=say a live worker is silent only while it is not finished first=A1 origin=new: The command text says a worker Orca calls live that has not replied for over 45 minutes is `live but silent`. A finished worker that Orca still calls live, and that never replied after its job closed, reads `finished`.
F1.3 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:910 anchor=src/superclaude/cli/sweep/classify.py:601 chk=n,y,n,n family=no-contract-group fix=say the group holds only settled rows no other rule classes, in the three places first=A1 origin=new: The text says settled workers with no readable contract are listed in that group inside `could not determine`. A settled worker that replied again after its job closed is now `working` or `live but silent`, so it is not in the group.
Saved-probe re-check hit locations (may be empty):
docs/user-guide/orchestrator-mode.md:75
docs/user-guide/commands.md:919
src/superclaude/commands/sweep.md:14
src/superclaude/commands/sweep.md:14
src/superclaude/commands/sweep.md:14
docs/user-guide/orchestrator-mode.md:101
docs/user-guide/commands.md:910
src/superclaude/commands/sweep.md:14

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
