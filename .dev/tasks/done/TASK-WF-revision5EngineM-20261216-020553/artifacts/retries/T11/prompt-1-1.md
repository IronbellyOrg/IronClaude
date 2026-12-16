02718366204e3f3d256312e09c0b49ccf4fa17ef
Review one task for spec compliance.

Task brief: ## Task 11: Update the user guides

Depends on: Task 3

Files: `docs/user-guide/orchestrator-mode.md` (the table row for `superclaude asks`, about line 15, and the bullets "The safety net", "Installing it" and "Seeing a lapse", about lines 85 to 87; check `tests/skills/test_implement_unattended.py` line 831, which lists this file in a diff check, before removing lines), `docs/user-guide/cli-groups.md` (the rows for `install-net` and `net-status`, about lines 120 to 123, and the stale lines 22 and 115).

The bullets say: the safety net is the `asks` module of the engine tick, due every 5 minutes, with no paid session; no job needs installing; `superclaude asks retire-net` (with `--dry-run`) removes the old Orca job if one is still there and is safe to run again; and `superclaude asks net-status` is described by the net-status statement of the Constraints. The table rows list `relay`, `retire-net` (`--dry-run`) and `net-status`; line 22 ("keep the ask safety net installed") and line 115 ("keeps the recurring job that does the relaying in place") are rewritten.

Acceptance criteria:
- A search of both files finds none of these phrases: `install-net`, `--workspace` for the asks group, `--reuse-session`, "creates the recurring Orca automation", "keep the ask safety net installed", "keeps the recurring job"; the task note records each search and its result (no test reads these guides).
- `uv run pytest tests/skills/test_implement_unattended.py tests/docs tests/cli -q -k "cli_groups or orchestrator or registration or unattended"` passes, and `uv run superclaude asks --help` (run by a test through `CliRunner`) lists exactly the three commands the table names.

AC ids (source order): T11.AC1, T11.AC2
Global constraints: ## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
Start sha: 02718366204e3f3d256312e09c0b49ccf4fa17ef
Diff against the start snapshot: --- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -12,7 +12,7 @@
 | Worker session | Orca starts it for a Task | Runs one IronClaude command and reports with a contract file and a `worker_done` message | Its own report directory, plus any project files its command is allowed to edit (for example `/sc:implement`, or the auto-fix list of `/sc:cleanup`); a local commit only when the brief grants it |
 | `superclaude observe` | You | Read-only dashboard of the workers and the coordinator's questions | Only the record and snapshot files you ask for |
 | `/sc:sweep` (`superclaude sweep run`) | The coordinator or you | One read-only report on a Run, its worktrees and sessions | One dated report file (and, in the default folder, `latest.json` and its backup `latest.json.bak`; it removes its own reports older than one hour) |
-| `superclaude asks` (master only) | The coordinator, or a recurring Orca job | Relays the questions worker terminals leave open, and keeps that job installed (see [Ask relay](#ask-relay)) | The ask ledger file, one status message per ask to the Run, and the time of the last complete scan in the Run ledger; `install-net` creates the Orca job |
+| `superclaude asks` (master only) | The coordinator, or the engine tick (no paid session) | Relays the questions worker terminals leave open, and removes the old Orca job if one is left (see [Ask relay](#ask-relay)) | The ask ledger file, one status message per ask to the Run, and the time of the last complete scan in the Run ledger; `retire-net` removes the old Orca job |
 | `superclaude contract keep` (master only) | The coordinator | Keeps a worker's return contract before its worktree is removed (see [Keeping the return contract](#keeping-the-return-contract)) | `<root>/.dev/run-contracts/<dispatch id>/` |
 | `/sc:closeout` | The coordinator or you | Settles a pull request that already merged: the issue and the worker's Orca task | Comments and a close on GitHub; updates the task |
 
@@ -82,9 +82,9 @@
 Master only. A worker sometimes stops and waits for a person: its last turn ends in a `DECISION NEEDED:` line, or it sits at an interactive question with no answer yet. That is a terminal ask. The sweep finds them (the "asks waiting for the owner" section above), and the ask relay passes each one to the coordinator so it reaches you within 10 minutes.
 
 - **What it does.** `superclaude asks relay --send` runs the sweep, then sends each ask that has not been relayed to the Run's inbox once, as a `status` message with the subject `Ask relay` whose first line is `[ASK-RELAY] <ask id>`. The coordinator shows that message to you word for word and never answers it by assumption: only your own answer settles an ask. A session you started yourself is never messaged; its ask goes to you only.
-- **The safety net.** A recurring Orca automation named `ironclaude-ask-net` runs every 5 minutes. Its precheck is `superclaude asks relay --check`, which starts the paid agent only when there is an unrelayed ask, when ask coverage is unknown, or when the scan failed. It never reads a failed scan as "nothing to relay".
-- **Installing it.** `superclaude asks install-net --workspace <the coordinator's worktree selector>` creates the automation if it is not there. It needs your go in chat first; the command does not ask. `--dry-run` prints the Orca command and creates nothing. Run again after the job was deleted, it creates a new one; an existing job that is disabled is reported, not switched on.
-- **Seeing a lapse.** `superclaude asks net-status` says whether the automation exists and when the last complete scan was, and exits `1` when the job is missing, disabled or the last scan is older than 10 minutes. The sweep report prints the same lapse in its header and footer, and [`superclaude observe`](observer.md) shows the relay's last complete scan in the row detail.
+- **The safety net.** The relay is the `asks` module of the engine tick (`superclaude engine tick`), due every 5 minutes together with the sweep. It runs the same work as `asks relay --send` on the tick's own scan, with no paid Claude session and no model. It never reads a failed scan as "nothing to relay". `superclaude asks relay --check` and `--send` remain commands a person can run.
+- **Nothing to install.** No job needs creating. The tick itself is started by the host's cron line, which you or an operator put in place (see the [Sweep Engine runbook](../developer-guide/sweep-engine-runbook.md)). If an old Orca automation named `ironclaude-ask-net` is still there, `superclaude asks retire-net` removes it (`--dry-run` only lists it; it is safe to run again). Run it only after the engine build that holds the relay is installed and `superclaude engine status` shows `asks` with a recent complete scan; before that, the old job is the only relay.
+- **Seeing a lapse.** `superclaude asks net-status` prints whether an old job is still listed (`legacy_job`), whether it is enabled, and when the last complete scan was. It exits `0` only when the Orca list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 10 minutes old or less. Otherwise it exits `1`: an old job that is on, a scan older than 10 minutes, no scan recorded, or an Orca list it could not read. A missing old job is the normal state, not a lapse. The sweep report prints the same lapse in its header and footer, and [`superclaude observe`](observer.md) shows the relay's last complete scan in the row detail.
 
 The option tables are in [CLI groups](cli-groups.md#superclaude-asks). The rules the coordinator follows are in `~/.claude/WORKER-CONTRACT.md`, section "Terminal asks (S14)" and "Ask safety net".
 

--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -19,7 +19,7 @@
 | `recommend` | Operator only (called by the `sc-recommend` skill) | Deterministic helpers behind the `sc-recommend` skill (lookup cache, telemetry, eval). | [commands reference](commands.md) (`/sc:recommend`) |
 | `sweep` | Operator only | Read-only sweep of Orca Runs, worktrees and sessions; `sweep ledger` builds the Run ledger it reads. | [below](#superclaude-sweep), `/sc:sweep` in the [commands reference](commands.md), [Orchestrator mode guide](orchestrator-mode.md), [Run ledger](run-ledger.md) |
 | `observe` | Operator only | Read-only terminal dashboard for Orca workers and coordinator questions. | [below](#superclaude-observe), [Observer guide](observer.md) |
-| `asks` (master only) | Operator only | Relay open worker asks to the coordinator and keep the ask safety net installed. | [below](#superclaude-asks), [Orchestrator mode guide](orchestrator-mode.md#ask-relay) |
+| `asks` (master only) | Operator only | Relay open worker asks to the coordinator, and remove the old ask-net Orca job. | [below](#superclaude-asks), [Orchestrator mode guide](orchestrator-mode.md#ask-relay) |
 | `contract` (master only) | Operator only | Keep a worker's return contract before its worktree is removed. | [below](#superclaude-contract), [Orchestrator mode guide](orchestrator-mode.md#keeping-the-return-contract) |
 | `issue-watch` | Operator only | Poll GitHub for approved issues and start one Orca claim session each. | [below](#superclaude-issue-watch), [design](../designs/issue-watcher.md) |
 | `issue-pipeline` | Operator only | Approval core for a coordinator-started plan-writing worker. | [below](#superclaude-issue-pipeline-and-superclaude-review) |
@@ -112,15 +112,15 @@
 
 ## `superclaude asks`
 
-Master only. Operator only. It relays the questions that worker terminals leave open, and keeps the recurring job that does the relaying in place. What the relay is and how it reaches the coordinator is in the [Ask relay](orchestrator-mode.md#ask-relay) section of the Orchestrator mode guide.
+Master only. Operator only. It relays the questions that worker terminals leave open (the engine tick runs the same relay on its own, with no paid session), and removes the old recurring Orca job if one is left. What the relay is and how it reaches the coordinator is in the [Ask relay](orchestrator-mode.md#ask-relay) section of the Orchestrator mode guide.
 
 | Subcommand | What it does | Options |
 |---|---|---|
-| `relay` | Scans the sweep for open asks. `--check` is the precheck; `--send` relays each unrelayed ask once. Pass one of the two, or it is a usage error. | `--check`, `--send`, `--ledger TEXT` (ask ledger file), `--run TEXT` (Orca Run id to scan and send to; default: the Run bound to this terminal) |
-| `install-net` | Creates the recurring Orca automation when it is absent. It needs the owner's go in chat first; the command itself does not ask. | `--workspace TEXT` (required: the coordinator's worktree selector, for example `path:/x`), `--dry-run` (print the Orca command, create nothing) |
-| `net-status` | Says whether the automation exists and when the last complete scan was. | none |
+| `relay` | Scans the sweep for open asks. `--check` is a manual precheck; `--send` relays each unrelayed ask once. Pass one of the two, or it is a usage error. | `--check`, `--send`, `--ledger TEXT` (ask ledger file), `--run TEXT` (Orca Run id to scan and send to; default: the Run bound to this terminal) |
+| `retire-net` | Removes the old recurring Orca automation (`ironclaude-ask-net`) if it is still listed. Safe to run again. Run it only after the engine build that holds the relay is installed and `engine status` shows `asks` with a recent complete scan. | `--dry-run` (list what it would remove, remove nothing) |
+| `net-status` | Says whether an old job is still listed, whether it is enabled, and when the last complete scan was. | none |
 
-Exit codes, read from the code: `relay --check` exits `0` when the relay agent should run (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. `install-net` exits `1` only when its status is `failed` (its statuses are `exists`, `created`, `would-create` and `failed`). `net-status` exits `0` only when the automation exists, is not disabled and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record also exits `1`). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
+Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
 
 ## `superclaude contract`
 

--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -726,6 +726,18 @@
     assert set(commands.asks_group.commands) == {"relay", "retire-net", "net-status"}
 
 
+def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names():
+    """Issue 1399: `superclaude asks --help` (through the real main group) lists the three commands the
+    user guides name, and no `install-net`."""
+    from superclaude.cli.main import main
+
+    result = CliRunner().invoke(main, ["asks", "--help"])
+    assert result.exit_code == 0, result.output
+    block = result.output.split("Commands:", 1)[1]
+    names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
+    assert names == ["net-status", "relay", "retire-net"]
+
+
 def test_net_status_reports_a_leftover_job_and_a_lapsed_scan():
     status = net.net_status(FakeOrca([]), NOW - timedelta(minutes=20), NOW)
     assert (status["engine_module"], status["legacy_job"], status["lapsed"]) == (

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
