5efb34b361f8f8e96bbdbb114ca9460a59c9a82b
Review one task for spec compliance.

Task brief: ## Task 1: The sweep writes a fixed `latest.json` atomically and trims its own old reports

Gate: the recorded third owner answer (current file plus history, one hour of history, one retention constant) must be readable in `./artifacts/owner-answers.md`; if the record says anything else, stop and report.

In `src/superclaude/cli/sweep/commands.py` (read `_publish` and `run` first; `_publish` is the function that writes today and links the timestamped `<stem>.md` and `<stem>.json`, never overwriting):
- Add module constants `LATEST_NAME = "latest.json"` and one retention constant `HISTORY_RETENTION_SECONDS = 3600` (a comment says it is the one place to raise the history for debugging; no other literal 3600 or one-hour value is used for this in the module).
- Scope of the swap and the trim: they run only when the resolved output folder is exactly `<root>/.dev/sweeps` (the default; `_check_output` also allows any folder below it through `--output`, for example `.dev/sweeps/archive`, as `src/superclaude/commands/sweep.md` line 30 documents). For any other `--output` the run publishes the timestamped reports as today and neither writes `latest.json` nor deletes anything, so a folder a person keeps reports in is never trimmed and the dashboard's `latest.json` is never put where it does not read.
- After the timestamped pair step in `run`, write the same JSON text (the printed payload plus a newline) to a temp file in the same folder (`.latest.json.<pid>.<time_ns>.tmp`, a name no earlier run reuses, created exclusively, written in full and `fsync`ed), then `os.replace` it onto `<output folder>/latest.json`. The rename is atomic, so a reader never sees a half file. A failure unlinks the sweep's own temp file, leaves any existing `latest.json` untouched, prints exactly one stderr line `[sweep publish] latest file not written: <reason>` (when the temp unlink also fails, the same line ends `; left temp file <path>` rather than adding a second line) and never changes the exit code or the stdout JSON (as the timestamped JSON pair already behaves). The timestamped reports keep the never-overwrite rule; only `latest.json` is replaced, on purpose.
- Only after `latest.json` was swapped in, trim: delete, directly inside the output folder only, each regular file (not a symlink, not a folder) whose name matches `^\d{8}-\d{6}-sweep(-\d+)?\.(md|json)$` and whose timestamp (read from the name, as UTC) is more than `HISTORY_RETENTION_SECONDS` before this run's `now`, and each regular file named `.latest.json.<digits>.<digits>.tmp` (a leftover of a killed run) whose modification time is more than that long before `now`. It never deletes `latest.json`, any other temp file, any other name, anything in a subfolder, or a file named for a time in the future or one it cannot parse. A failed delete does not stop the others; it adds one stderr line `[sweep publish] could not remove old report: <name>` and never changes the exit code. If `latest.json` was not written, nothing is trimmed (the history never shrinks while the current file is stale). The first run after this change also removes the stage 1 timestamped files older than the retention; the guide says so (Task 8).
- Update the module docstring (it says `_publish` is the only function that writes; the trim and the swap are named there) and, by a search of `src/superclaude/commands/sweep.md`, `docs/user-guide/cli-groups.md`, `docs/user-guide/commands.md`, `docs/user-guide/orchestrator-mode.md` and `src/superclaude/core/HOW-WE-WORK.md`, any sentence that says the folder keeps every report or that the sweep writes only the report pair; change only a sentence that is now false (if `HOW-WE-WORK.md` changes, copy it byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` as the repository rules say).
- Tests that pin the old folder contents are migrated here, and the result lists them: `tests/sweep/test_readonly.py` (`test_no_temp_file_and_no_second_name_remain_after_exit_0` expects the folder to hold exactly the report and its pair, and the stray-write test passes an exact allowed set to `assert_only_added`, which must now allow `latest.json` and removals of the sweep's own old reports), and every test in `tests/sweep/test_cli_contract.py` that patches `os.link`, `os.unlink` or `os.replace` on `commands.os` or lists the sweeps folder (near lines 1445, 1492, 1623 to 1629, 1649 to 1682 and 1740 to 1746; the helper `_jsons` near lines 1644 to 1645 filters on `.json` and so now includes `latest.json`, which breaks its asserts near lines 1668, 1696, 1714, 1730 and 1752; the test that counts `os.unlink` calls near line 1740 stays valid only if the swap uses `os.replace`, not `os.unlink`, and the trim runs after it); repeat a search of `tests/sweep` and `tests/asks` for `iterdir`, `listdir`, `glob` and `commands.os` before the change and list every hit.

Acceptance criteria:
- T1.AC1: A test shows that after a run `latest.json` holds exactly the printed payload plus a newline, parses as JSON and has no temp file beside it, and that the timestamped `.md` and `.json` are still published and never overwritten (the existing never-overwrite tests pass).
- T1.AC2: A test makes `os.replace` fail: the old `latest.json` content is unchanged, the exit code is 0, the report and its pair are published, one stderr line names the failure, nothing is trimmed and no temp file remains. A second test records the `os.replace` call and shows that at that moment the source temp file is in the same folder as the target and holds the complete JSON.
- T1.AC3: A trim test seeds in a temporary sweeps folder: an old pair (older than the constant), a pair younger than it, a name in the future, a file with a non-matching name, a subfolder with a matching name inside, a symlink with a matching old name, `latest.json` and a temp file. After a run only the old pair is gone and everything else, the new pair and the files this run wrote remain; a failed delete leaves the others deleted, exit code 0 and one stderr line. The same test seeds an old leftover `.latest.json.1.2.tmp` (removed) and a recent one (kept).
- T1.AC4: A test runs with `--output <root>/.dev/sweeps/archive` holding an old pair: the run publishes its reports there, writes no `latest.json` in `archive` or in `.dev/sweeps`, and deletes nothing. A test seeds a stale `.latest.json.<pid>.<time_ns>.tmp` with the pid of the run and shows the swap still succeeds (the name is never reused), and a test makes both `os.replace` and the temp unlink fail and shows exactly one stderr line.
- T1.AC5: A test sets `HISTORY_RETENTION_SECONDS` to a larger value with `monkeypatch` and shows the pair that was removed before is now kept, and a search of the module finds the number only in that constant.
- T1.AC6: `uv run pytest tests/sweep tests/asks -q` passes, every migrated test is listed in the task result, and a search of the repository for an edited crontab or an installer step finds none.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: 5efb34b361f8f8e96bbdbb114ca9460a59c9a82b
Diff against the start snapshot: diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index 9e55cf876..dd03ad9c0 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -27,7 +27,7 @@ The groups `prd`, `cleanup-audit`, `cli-portify`, `roadmap`, `tasklist` and `spr
 
 ## `superclaude sweep`
 
-`superclaude sweep run` collects, classifies and publishes one read-only report and prints one JSON object. It reads Orca Runs, the worktrees of the checkout and the Claude Code sessions in an activity window; it changes nothing in Orca, in git or in any worktree. The report is one dated file under `.dev/sweeps/`.
+`superclaude sweep run` collects, classifies and publishes one read-only report and prints one JSON object. It reads Orca Runs, the worktrees of the checkout and the Claude Code sessions in an activity window; it changes nothing in Orca, in git or in any worktree. The report is one dated file under `.dev/sweeps/`, with a JSON pair; in the default folder the same JSON is also swapped onto `latest.json` and the sweep's own reports older than one hour are deleted.
 
 | Option | Meaning |
 |--------|---------|
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 646d41e7a..44870595f 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -608,7 +608,7 @@ Full option list: `~/.claude/commands/sc/release-split.md`.
 
 **Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts or Runs, and its report names none of them. It opens each ccsession tab file to see which folder the tab was launched in (a file name does not name a project), and keeps only the entries of this project. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks that no worker holds are not shown (the report counts the ones it hides); to see them, leave out `--run` so the sweep reads the Run bound to this terminal. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own.
 
-**What it reads:** Orca through a fixed allowlist of 10 read-only commands (`worker-list`, `worker-show`, `task-list`, `worktree ps` and a few more), `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. The one file it adds is the report.
+**What it reads:** Orca through a fixed allowlist of 10 read-only commands (`worker-list`, `worker-show`, `task-list`, `worktree ps` and a few more), `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder it also swaps the same JSON onto `latest.json` (the file `superclaude observe` reads) and deletes its own reports older than one hour.
 
 **What you get:**
 
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index 09232437d..5e5f1071e 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -11,7 +11,7 @@ This guide covers what each piece does and how to use it. The rules the coordina
 | Coordinator session | A person opens it, or a script starts it | Plans the work, creates one Orca Task per unit, starts one worker per Task, reads each worker's report, does every push, PR, merge and comment | Yes: outward actions are the coordinator's, except the governed Full Submit agent's own scoped commit, push and pull request (never a merge); the coordinator still needs the person's go for its own push or merge |
 | Worker session | Orca starts it for a Task | Runs one IronClaude command and reports with a contract file and a `worker_done` message | Its own report directory, plus any project files its command is allowed to edit (for example `/sc:implement`, or the auto-fix list of `/sc:cleanup`); a local commit only when the brief grants it |
 | `superclaude observe` | You | Read-only dashboard of the workers and the coordinator's questions | Only the record and snapshot files you ask for |
-| `/sc:sweep` (`superclaude sweep run`) | The coordinator or you | One read-only report on a Run, its worktrees and sessions | One dated report file |
+| `/sc:sweep` (`superclaude sweep run`) | The coordinator or you | One read-only report on a Run, its worktrees and sessions | One dated report file (and, in the default folder, `latest.json`; it removes its own reports older than one hour) |
 | `/sc:closeout` | The coordinator or you | Settles a pull request that already merged: the issue, the work report entry and the worker's Orca task | Comments and a close on GitHub; updates the entry and task |
 
 ## Roles in one minute
@@ -54,7 +54,7 @@ superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <di
 
 **Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts or Runs, and its report names none of them. It opens each ccsession tab file to see which folder the tab was launched in (a file name does not name a project), and keeps only the entries of this project. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks that no worker holds are not shown (the report counts the ones it hides); to see them, leave out `--run` so the sweep reads the Run bound to this terminal. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own.
 
-**What it reads:** Orca through a fixed allowlist of read-only commands, `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. The one file it adds is the report.
+**What it reads:** Orca through a fixed allowlist of read-only commands, `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder it also swaps the same JSON onto `latest.json` (the file `superclaude observe` reads) and deletes its own reports older than one hour.
 
 **What you get:**
 
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 8295f5117..0e6f08acd 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -301,7 +301,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
 | `/sc:issue` | Claim an existing GitHub issue on the origin repo (`--claim <number or url>`): it first stops, naming each open blocker, while a GitHub "blocked by" issue is still open (a blocked-by list it cannot read does not stop the claim); otherwise it assigns the issue to you, checks its accuracy against today's code, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the `--pipeline` level (with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify; `full`: implement, with no commit or push; `worktree`: plan, then wait for approval; `--submit` with `full`: also commit, push and open a PR; `none`: no worktree and no agent, you run the steps yourself) and never merges. Create (`--create "<description>"`) files a templated GitHub issue on the origin repo with an issue type, the Complexity field and a mode label. Both post directly to GitHub and write `.dev/issues/`. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
-| `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
+| `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also swaps the same JSON onto `latest.json` and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
 
 One more user-facing skill: `/confidence-check` checks readiness before implementation. Supporting command protocols are loaded through their command's actual activation directive; do not infer a protocol name from a filename. Self-contained commands are valid. Verify required agents, templates and tools before promising execution.
diff --git a/src/superclaude/cli/sweep/commands.py b/src/superclaude/cli/sweep/commands.py
index e815194e2..9ea6d09bf 100644
--- a/src/superclaude/cli/sweep/commands.py
+++ b/src/superclaude/cli/sweep/commands.py
@@ -2,9 +2,13 @@
 
 ``sweep run`` is the one impure step: it checks the arguments (exit 2), binds a Run,
 calls ``probes.collect``, ``classify.classify_all`` and ``report.render`` (the pure
-steps), publishes the report with ``_publish`` (the only function in the package that
-writes; a second call writes the optional ``<report stem>.json`` pair beside the report,
-and a failure there is one stderr line, not an error), and prints one JSON object.
+steps), publishes the report with ``_publish`` (a second call writes the optional
+``<report stem>.json`` pair beside the report, and a failure there is one stderr line, not
+an error), and prints one JSON object. ``_publish``, ``_publish_latest`` and
+``_trim_history`` are the only functions in the package that write: for the default
+folder ``<root>/.dev/sweeps`` only, the same JSON is swapped by rename onto the fixed
+``latest.json`` (the file the observer reads) and the sweep's own timestamped reports older
+than ``HISTORY_RETENTION_SECONDS`` are removed; a failure of either is one stderr line.
 Exit 0 means the report was published; 1 is an
 internal error with a ``[sweep <stage>]`` stderr prefix; 2 is a usage error. Only
 ``run`` ends the process.
@@ -16,7 +20,9 @@ import dataclasses
 import json
 import os
 import re
+import stat
 import sys
+import time
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
@@ -31,6 +37,14 @@ from .scope import ledger_entry_in_scope, project_scope
 DEFAULT_WINDOW = "6h"  # FR-003, OQ-5
 MAX_WINDOW_HOURS = 720  # 30 days
 MAX_SUFFIX = 99  # report names: <stem>.md, then <stem>-2.md to <stem>-99.md (FR-017)
+# The fixed name the observer reads (superclaude.cli.observe.sweepfile.LATEST_NAME is the same
+# text; a test pins it). It is replaced by rename after every successful run.
+LATEST_NAME = "latest.json"
+# The one place that sets how long the sweep keeps its own timestamped reports; raise it to
+# keep more history for debugging.
+HISTORY_RETENTION_SECONDS = 3600
+_HISTORY_NAME = re.compile(r"^(\d{8})-(\d{6})-sweep(-\d+)?\.(md|json)$")
+_STALE_LATEST_TEMP = re.compile(r"^\.latest\.json\.\d+\.\d+\.tmp$")
 
 
 class _PublishError(Exception):
@@ -230,6 +244,86 @@ def _publish(
     return published
 
 
+def _publish_latest(text: str, output_dir: Path) -> str | None:
+    """Swap ``text`` onto the fixed ``latest.json`` by rename; None on success, else a reason.
+
+    The temp file is in the same folder, written in full and ``fsync``ed, then ``os.replace``d,
+    so a reader never sees a half file. A failure leaves any existing ``latest.json``
+    untouched and is returned, never raised.
+    """
+    try:
+        data = text.encode("utf-8")
+    except UnicodeError as exc:
+        return str(exc)
+    tmp = output_dir / f".{LATEST_NAME}.{os.getpid()}.{time.time_ns()}.tmp"
+    try:
+        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666)
+    except OSError as exc:
+        return str(exc)
+    try:
+        try:
+            _write_all(fd, data)
+        finally:
+            os.close(fd)
+        os.replace(tmp, output_dir / LATEST_NAME)
+    except OSError as exc:
+        left = _drop_own_temp(tmp)
+        reason = str(exc)
+        if left:
+            reason += "; " + left[0].removeprefix("[sweep publish] ")
+        return reason
+    return None
+
+
+def _trim_history(output_dir: Path, now: datetime, retention: int) -> tuple[str, ...]:
+    """Delete the sweep's own timestamped reports older than ``retention`` seconds.
+
+    Only regular files (never a symlink or a folder) directly in ``output_dir`` whose name is
+    ``<YYYYMMDD>-<HHMMSS>-sweep[-N].md|json`` and whose name time (UTC) is more than
+    ``retention`` before ``now``, and a leftover ``.latest.json.<pid>.<ns>.tmp`` of a killed run
+    that old by modification time. A failed delete adds one stderr line and the others go on.
+    """
+    cutoff = now.timestamp() - retention
+    try:
+        names = sorted(os.listdir(output_dir))
+    except OSError as exc:
+        return (f"[sweep publish] could not remove old report: {sanitize(exc)}",)
+    failed: list[str] = []
+    for name in names:
+        path = output_dir / name
+        match = _HISTORY_NAME.match(name)
+        if match is not None:
+            try:
+                stamp = (
+                    datetime.strptime(match.group(1) + match.group(2), "%Y%m%d%H%M%S")
+                    .replace(tzinfo=timezone.utc)
+                    .timestamp()
+                )
+            except ValueError:
+                continue  # a name it cannot parse is not its own
+            old = stamp < cutoff
+        elif _STALE_LATEST_TEMP.match(name) is not None:
+            try:
+                old = os.lstat(path).st_mtime < cutoff
+            except OSError:
+                continue
+        else:
+            continue
+        if not old:
+            continue
+        try:
+            if not stat.S_ISREG(os.lstat(path).st_mode):
+                continue
+            os.unlink(path)
+        except FileNotFoundError:
+            continue
+        except OSError:
+            failed.append(
+                f"[sweep publish] could not remove old report: {sanitize(name)}"
+            )
+    return tuple(failed)
+
+
 # --- The command -------------------------------------------------------------------------
 
 
@@ -344,6 +438,17 @@ def run(
                 line.removeprefix("[sweep publish] ") for line in exc.lines
             )
             click.echo(f"[sweep publish] json file not written: {reason}", err=True)
+        if output_dir == (checkout / ".dev" / "sweeps").resolve():
+            # Only the default folder gets latest.json and the trim: a folder given by --output
+            # below it is a place a person may keep reports, and the observer does not read it.
+            problem = _publish_latest(payload + "\n", output_dir)
+            if problem is not None:
+                click.echo(
+                    f"[sweep publish] latest file not written: {problem}", err=True
+                )
+            else:  # the history never shrinks while the current file is stale
+                for line in _trim_history(output_dir, now, HISTORY_RETENTION_SECONDS):
+                    click.echo(line, err=True)
         click.echo(payload)
     except (click.UsageError, probes.BindingError) as exc:
         click.echo(getattr(exc, "message", None) or str(exc), err=True)
diff --git a/src/superclaude/commands/sweep.md b/src/superclaude/commands/sweep.md
index 86f068107..7d4a59915 100644
--- a/src/superclaude/commands/sweep.md
+++ b/src/superclaude/commands/sweep.md
@@ -11,7 +11,7 @@ allowed-tools: Skill
 
 # /sc:sweep: Read-only Report on Orca Runs, Worktrees and Sessions
 
-Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of eight classes (for example working, waiting on a person, idle, finished, stalled (proved), or could not determine), lists what waits on a person and why, and lists every source it could not read. Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree, and the report is the one file it adds.
+Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of eight classes (for example working, waiting on a person, idle, finished, stalled (proved), or could not determine), lists what waits on a person and why, and lists every source it could not read. Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder `<root>/.dev/sweeps/` it also swaps the same JSON onto `latest.json` (the file `superclaude observe` reads) and deletes its own reports older than one hour.
 
 The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides. In Phase 1 the classes stalled (proved) and fenced are not observed, so a zero count there means nothing; the report says so.
 
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 8295f5117..0e6f08acd 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -301,7 +301,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
 | `/sc:issue` | Claim an existing GitHub issue on the origin repo (`--claim <number or url>`): it first stops, naming each open blocker, while a GitHub "blocked by" issue is still open (a blocked-by list it cannot read does not stop the claim); otherwise it assigns the issue to you, checks its accuracy against today's code, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the `--pipeline` level (with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify; `full`: implement, with no commit or push; `worktree`: plan, then wait for approval; `--submit` with `full`: also commit, push and open a PR; `none`: no worktree and no agent, you run the steps yourself) and never merges. Create (`--create "<description>"`) files a templated GitHub issue on the origin repo with an issue type, the Complexity field and a mode label. Both post directly to GitHub and write `.dev/issues/`. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
-| `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
+| `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also swaps the same JSON onto `latest.json` and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
 
 One more user-facing skill: `/confidence-check` checks readiness before implementation. Supporting command protocols are loaded through their command's actual activation directive; do not infer a protocol name from a filename. Self-contained commands are valid. Verify required agents, templates and tools before promising execution.
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 1c03c3181..fb4edbc9f 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -27,7 +27,7 @@ import json
 import os
 import re
 import sys
-from datetime import datetime, timedelta
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 from types import SimpleNamespace
 
@@ -1642,7 +1642,12 @@ def test_publish_unlink_failure_after_a_successful_link_leaves_one_complete_repo
 
 
 def _jsons(folder: Path) -> list[str]:
-    return sorted(p.name for p in folder.iterdir() if p.name.endswith(".json"))
+    # the timestamped pairs only: latest.json is the fixed current file (tested below)
+    return sorted(
+        p.name
+        for p in folder.iterdir()
+        if p.name.endswith(".json") and p.name != commands.LATEST_NAME
+    )
 
 
 def _json_link_fails(monkeypatch, state: dict) -> None:
@@ -1753,3 +1758,209 @@ def test_a_json_that_is_linked_but_whose_temp_file_cannot_be_removed_is_not_repo
     assert json.loads((env.sweeps / f"{STEM}.json").read_text("utf-8")) == _payload(
         result
     )
+
+
+# =========================================================================================
+# The fixed latest.json and the one hour of history (issue 706, stage 2, task 1)
+# =========================================================================================
+
+_NOW = datetime(2026, 11, 8, 12, 0, 0, tzinfo=timezone.utc)  # fixed_now
+
+
+def _seed(folder: Path, name: str, age: int | None = None, text: str = "x\n") -> Path:
+    """Write ``folder/name``; ``age`` seconds before the fixed now sets its mtime."""
+    folder.mkdir(parents=True, exist_ok=True)
+    path = folder / name
+    path.write_text(text)
+    if age is not None:
+        stamp = _NOW.timestamp() - age
+        os.utime(path, (stamp, stamp))
+    return path
+
+
+def _eperm(real, *args, **kwargs):
+    raise OSError(errno.EPERM, "Operation not permitted")
+
+
+def test_latest_json_is_the_printed_payload_swapped_in_and_leaves_no_temp(env):
+    _world(env)
+
+    result = _run(env, "--run", RUN)
+
+    payload = _payload(result)
+    latest = env.sweeps / commands.LATEST_NAME
+    assert latest.read_text("utf-8") == result.stdout  # the payload plus its newline
+    assert json.loads(latest.read_text("utf-8")) == payload
+    assert _temp_files(env.sweeps) == []
+    assert _reports(env.sweeps) == [
+        f"{STEM}.md"
+    ]  # the timestamped reports are still there
+    assert _jsons(env.sweeps) == [f"{STEM}.json"]
+
+
+def test_a_failed_swap_keeps_the_old_latest_trims_nothing_and_is_one_stderr_line(
+    env, monkeypatch
+):
+    _world(env)
+    latest = _seed(env.sweeps, commands.LATEST_NAME, text='{"old": true}\n')
+    old = _seed(env.sweeps, "20261108-100000-sweep.md", age=7200)
+    _fail_in_commands(monkeypatch, commands.os, "replace", _eperm)
+
+    result = _run(env, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert result.stderr == (
+        "[sweep publish] latest file not written: [Errno 1] Operation not permitted\n"
+    )
+    assert latest.read_text("utf-8") == '{"old": true}\n'
+    assert old.exists()  # nothing is trimmed while the current file is stale
+    assert _reports(env.sweeps) == ["20261108-100000-sweep.md", f"{STEM}.md"]
+    assert _jsons(env.sweeps) == [f"{STEM}.json"]
+    assert _temp_files(env.sweeps) == []
+
+
+def test_the_swap_renames_a_complete_temp_file_from_the_same_folder(env, monkeypatch):
+    _world(env)
+    seen = []
+
+    def replace(real, src, dst, *args, **kwargs):
+        seen.append((Path(src), Path(dst), json.loads(Path(src).read_text("utf-8"))))
+        return real(src, dst, *args, **kwargs)
+
+    _fail_in_commands(monkeypatch, commands.os, "replace", replace)
+
+    payload = _payload(_run(env, "--run", RUN))
+
+    ((src, dst, content),) = seen
+    assert src.parent == dst.parent == env.sweeps
+    assert dst.name == commands.LATEST_NAME
+    assert content == payload  # complete before the rename, so a reader never sees half
+
+
+def test_a_failed_swap_whose_temp_cannot_be_removed_is_still_one_stderr_line(
+    env, monkeypatch
+):
+    _world(env)
+    _fail_in_commands(monkeypatch, commands.os, "replace", _eperm)
+
+    def unlink(real, path, *args, **kwargs):
+        if Path(path).name.startswith(".latest.json."):
+            raise OSError(errno.EPERM, "Operation not permitted")
+        return real(path, *args, **kwargs)
+
+    _fail_in_commands(monkeypatch, commands.os, "unlink", unlink)
+
+    result = _run(env, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert result.stderr.count("\n") == 1
+    assert result.stderr.startswith(
+        "[sweep publish] latest file not written: [Errno 1] Operation not permitted; "
+        "left temp file "
+    )
+
+
+def test_a_leftover_temp_with_this_process_id_never_blocks_the_swap(env):
+    _world(env)
+    _seed(env.sweeps, f".latest.json.{os.getpid()}.5.tmp", age=10, text="stale\n")
+
+    result = _run(env, "--run", RUN)
+
+    assert json.loads(
+        (env.sweeps / commands.LATEST_NAME).read_text("utf-8")
+    ) == _payload(result)
+
+
+def test_the_trim_removes_only_the_sweeps_own_old_reports_directly_in_the_folder(env):
+    _world(env)
+    folder = env.sweeps
+    old_md = _seed(folder, "20261108-100000-sweep.md", age=7200)
+    old_json = _seed(folder, "20261108-100000-sweep.json", age=7200)
+    old_suffixed = _seed(folder, "20261108-100000-sweep-2.md", age=7200)
+    _seed(folder, "20261108-115500-sweep.md", age=300)  # younger than the retention
+    _seed(folder, "20261108-115500-sweep.json", age=300)
+    _seed(folder, "20261108-130000-sweep.md")  # a name in the future
+    _seed(folder, "notes.md", age=7200)  # not a report name
+    _seed(folder, ".other.9.tmp", age=7200)  # not the sweep's own temp name
+    inner = _seed(folder / "20261108-090000-sweep.md", "20261108-090000-sweep.json")
+    (folder / "20261108-080000-sweep.json").symlink_to(folder / "notes.md")
+    _seed(folder, commands.LATEST_NAME, age=7200, text="{}\n")
+    stale_temp = _seed(folder, ".latest.json.1.2.tmp", age=7200)
+    recent_temp = _seed(folder, ".latest.json.3.4.tmp", age=10)
+
+    result = _run(env, "--run", RUN)
+
+    payload = _payload(result)  # exit 0 and nothing on stderr
+    for gone in (old_md, old_json, old_suffixed, stale_temp):
+        assert not gone.exists(), gone.name
+    assert sorted(os.listdir(folder)) == sorted(
+        [
+            "20261108-115500-sweep.md",
+            "20261108-115500-sweep.json",
+            "20261108-130000-sweep.md",
+            "notes.md",
+            ".other.9.tmp",
+            "20261108-090000-sweep.md",  # the folder
+            "20261108-080000-sweep.json",  # the symlink
+            commands.LATEST_NAME,
+            recent_temp.name,
+            f"{STEM}.md",
+            f"{STEM}.json",
+        ]
+    )
+    assert inner.exists()
+    assert (folder / "20261108-080000-sweep.json").is_symlink()
+    assert json.loads((folder / commands.LATEST_NAME).read_text("utf-8")) == payload
+
+
+def test_a_failed_delete_is_one_stderr_line_and_the_other_old_reports_still_go(
+    env, monkeypatch
+):
+    _world(env)
+    bad = _seed(env.sweeps, "20261108-100000-sweep.md", age=7200)
+    good = _seed(env.sweeps, "20261108-100000-sweep.json", age=7200)
+
+    def unlink(real, path, *args, **kwargs):
+        if Path(path).name == bad.name:
+            raise OSError(errno.EPERM, "Operation not permitted")
+        return real(path, *args, **kwargs)
+
+    _fail_in_commands(monkeypatch, commands.os, "unlink", unlink)
+
+    result = _run(env, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert result.stderr == f"[sweep publish] could not remove old report: {bad.name}\n"
+    assert bad.exists()
+    assert not good.exists()
+
+
+def test_the_retention_is_one_constant_and_raising_it_keeps_the_history(
+    env, monkeypatch
+):
+    assert commands.HISTORY_RETENTION_SECONDS == 3600
+    source = Path(commands.__file__).read_text("utf-8")
+    assert (
+        len(re.findall(r"\b3600\b", source)) == 1
+    )  # only the constant holds the number
+    _world(env)
+    old = _seed(env.sweeps, "20261108-100000-sweep.md", age=7200)
+    monkeypatch.setattr(commands, "HISTORY_RETENTION_SECONDS", 10 * 3600)
+
+    _payload(_run(env, "--run", RUN))
+
+    assert old.exists()  # the same file is removed with the default (test above)
+
+
+def test_another_output_folder_gets_no_latest_json_and_no_trim(env):
+    _world(env)
+    archive = env.sweeps / "archive"
+    old = _seed(archive, "20261108-100000-sweep.md", age=7200, text="keep\n")
+
+    result = _run(env, "--run", RUN, "--output", str(archive))
+
+    _payload(result)
+    assert old.read_text("utf-8") == "keep\n"  # a folder a person keeps reports in
+    assert (archive / f"{STEM}.md").exists()
+    assert not (archive / commands.LATEST_NAME).exists()
+    assert not (env.sweeps / commands.LATEST_NAME).exists()
diff --git a/tests/sweep/test_readonly.py b/tests/sweep/test_readonly.py
index f063044a1..593f946b1 100644
--- a/tests/sweep/test_readonly.py
+++ b/tests/sweep/test_readonly.py
@@ -428,9 +428,17 @@ def test_sweep_run_adds_exactly_one_report_and_changes_nothing_else(
         "dev": [sweep_env.sweeps],
         "sweeps": [],
     }[existing]
-    # Exactly the report, plus the folders that were new; nothing modified or removed.
+    # Exactly the report, its json pair and the fixed latest.json (the one file the sweep
+    # replaces by rename), plus the folders that were new; nothing modified or removed.
     assert_only_added(
-        before, after, {report, report.with_suffix(".json"), *new_folders}
+        before,
+        after,
+        {
+            report,
+            report.with_suffix(".json"),
+            sweep_env.sweeps / commands.LATEST_NAME,
+            *new_folders,
+        },
     )
     kind, size, _, _ = after[str(report)]
     assert (kind, size > 0) == ("file", True)  # a real, non-empty file
@@ -445,12 +453,15 @@ def test_no_temp_file_and_no_second_name_remain_after_exit_0(sweep_env, existing
     assert result.exit_code == 0, result.output
     report = Path(json.loads(result.stdout)["report_path"])
     pair = report.with_suffix(".json")
+    latest = sweep_env.sweeps / commands.LATEST_NAME
     assert sorted(p.name for p in sweep_env.sweeps.iterdir()) == sorted(
-        [report.name, pair.name]
+        [report.name, pair.name, latest.name]
     )
     # The temp file was a second hard-linked name; one name left means link count 1.
     assert os.stat(report).st_nlink == 1
     assert os.stat(pair).st_nlink == 1
+    assert os.stat(latest).st_nlink == 1
+    assert latest.read_text("utf-8") == pair.read_text("utf-8")
     assert json.loads(pair.read_text("utf-8"))["report_path"] == str(report)
     everywhere = snapshot(sweep_env.paths)
     assert [p for p in everywhere if p.endswith(".tmp")] == []
@@ -479,6 +490,7 @@ def test_the_snapshot_check_catches_a_stray_write_made_during_the_run(
             {
                 report,
                 report.with_suffix(".json"),
+                sweep_env.sweeps / commands.LATEST_NAME,
                 sweep_env.root / ".dev",
                 sweep_env.sweeps,
             },

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents of the changed code not in the touched set: `superclaude.cli.sweep.commands.run` is the only caller of the new functions; `LATEST_NAME` is new and is read by no other module yet (Task 2 adds the observer's own constant). Tests that list the sweeps folder or patch `commands.os` are listed in ./artifacts/task1-test-search.md of the package (not a retry folder).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index 9e55cf876..dd03ad9c0 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -27,7 +27,7 @@ The groups `prd`, `cleanup-audit`, `cli-portify`, `roadmap`, `tasklist` and `spr
 
 ## `superclaude sweep`
 
-`superclaude sweep run` collects, classifies and publishes one read-only report and prints one JSON object. It reads Orca Runs, the worktrees of the checkout and the Claude Code sessions in an activity window; it changes nothing in Orca, in git or in any worktree. The report is one dated file under `.dev/sweeps/`.
+`superclaude sweep run` collects, classifies and publishes one read-only report and prints one JSON object. It reads Orca Runs, the worktrees of the checkout and the Claude Code sessions in an activity window; it changes nothing in Orca, in git or in any worktree. The report is one dated file under `.dev/sweeps/`, with a JSON pair; in the default folder the same JSON is also swapped onto `latest.json` and the sweep's own reports older than one hour are deleted.
 
 | Option | Meaning |
 |--------|---------|
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 646d41e7a..44870595f 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -608,7 +608,7 @@ Full option list: `~/.claude/commands/sc/release-split.md`.
 
 **Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts or Runs, and its report names none of them. It opens each ccsession tab file to see which folder the tab was launched in (a file name does not name a project), and keeps only the entries of this project. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks that no worker holds are not shown (the report counts the ones it hides); to see them, leave out `--run` so the sweep reads the Run bound to this terminal. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own.
 
-**What it reads:** Orca through a fixed allowlist of 10 read-only commands (`worker-list`, `worker-show`, `task-list`, `worktree ps` and a few more), `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. The one file it adds is the report.
+**What it reads:** Orca through a fixed allowlist of 10 read-only commands (`worker-list`, `worker-show`, `task-list`, `worktree ps` and a few more), `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder it also swaps the same JSON onto `latest.json` (the file `superclaude observe` reads) and deletes its own reports older than one hour.
 
 **What you get:**
 
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index f9025a925..5e5f1071e 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -54,7 +54,7 @@ superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <di
 
 **Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts or Runs, and its report names none of them. It opens each ccsession tab file to see which folder the tab was launched in (a file name does not name a project), and keeps only the entries of this project. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks that no worker holds are not shown (the report counts the ones it hides); to see them, leave out `--run` so the sweep reads the Run bound to this terminal. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own.
 
-**What it reads:** Orca through a fixed allowlist of read-only commands, `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. The one file it adds is the report.
+**What it reads:** Orca through a fixed allowlist of read-only commands, `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder it also swaps the same JSON onto `latest.json` (the file `superclaude observe` reads) and deletes its own reports older than one hour.
 
 **What you get:**
 
diff --git a/src/superclaude/commands/sweep.md b/src/superclaude/commands/sweep.md
index 86f068107..7d4a59915 100644
--- a/src/superclaude/commands/sweep.md
+++ b/src/superclaude/commands/sweep.md
@@ -11,7 +11,7 @@ allowed-tools: Skill
 
 # /sc:sweep: Read-only Report on Orca Runs, Worktrees and Sessions
 
-Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of eight classes (for example working, waiting on a person, idle, finished, stalled (proved), or could not determine), lists what waits on a person and why, and lists every source it could not read. Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree, and the report is the one file it adds.
+Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of eight classes (for example working, waiting on a person, idle, finished, stalled (proved), or could not determine), lists what waits on a person and why, and lists every source it could not read. Workers that settled in Orca but have no readable contract are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: the sweep classes it as finished by its own rule, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder `<root>/.dev/sweeps/` it also swaps the same JSON onto `latest.json` (the file `superclaude observe` reads) and deletes its own reports older than one hour.
 
 The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides. In Phase 1 the classes stalled (proved) and fenced are not observed, so a zero count there means nothing; the report says so.
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/sweep.md:14 anchor="the report is the one file it adds." chk=amiss:n,false:y,harm:n,constraint:y family=doc-sentence-now-false fix=reword these three sentences to say the sweep also swaps latest.json in the default folder and removes its own reports older than one hour covers="any sentence that says the folder keeps every report or that the sweep writes only the report pair; change only a sentence that is now false" first=start origin=new: three doc sentences (sweep.md:14, commands.md:611, cli-groups.md:30) say the report is the only file the sweep adds, which is false after this task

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
