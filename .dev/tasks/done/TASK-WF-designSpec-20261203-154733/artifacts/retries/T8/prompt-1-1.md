2864c4909dbd864d4dca78409939e62321d4a63e
Review one task for spec compliance.

Task brief: ## Task 8: Make 20 minutes the stale default and document the cron line

Depends on: Task 1, Task 2, Task 6

Gate: the recorded answers of Q4 (a scheduled job every 10 minutes, a stale limit of 20 minutes), Q6 and Q7 (the keys) and the third answer (`latest.json`, one hour of history) must be readable in `./artifacts/owner-answers.md`; if the record says anything else, stop and report.

In `src/superclaude/cli/observe/commands.py`, give `--sweep-max-age` the default 1200 seconds (the option is a `FloatRange(min=0, min_open=True)`; a larger number still raises the limit and 0 stays refused), pass it through `Options` to the collector and `build_view` as stage 1 does, and keep the `build_view` default of None so the no-limit path stays testable. Only the click option takes the new default: the `Options.sweep_max_age` dataclass field stays `None`, so tests that build `Options(...)` and call `execute` keep their meaning. The existing test `tests/observe/test_commands.py` that invokes the command with only `--once` and asserts `(seen[0].sweep_dir, seen[0].sweep_max_age) == (None, None)` (near lines 899 to 902) is migrated to expect 1200 for the click path. The option's help text ("no limit when not given", near `commands.py` line 524) is updated to name the 1200-second default. No recorded golden file changes. In `docs/user-guide/observer.md`, add a section "Keeping the sweep file fresh" that gives the cron line for `superclaude sweep run --root <checkout>` every 10 minutes wrapped in `flock -n` with its own lock file `sweep-run.cron.lock` and log file `sweep-run.cron.log` under `${XDG_STATE_HOME:-~/.local/state}/superclaude/` (the ledger job uses `run-ledger.cron.lock` and `run-ledger.cron.log` at lines 21 to 26 of `run-ledger.md`, so the two jobs never share a lock and `flock -n` never makes one silently skip the other; the pattern of the crontab section in `docs/user-guide/run-ledger.md`; read it first, and copy its explicit `PATH` line that holds the folder of the Orca CLI shim and of `superclaude`, since `sweep run` calls Orca under cron), says the dashboard reads the fixed file `latest.json` in the sweep folder (written by atomic rename after every successful run) and never scans the folder, says the sweep keeps one hour of timestamped reports and removes its own older ones after each successful run (the retention is one constant in the sweep code, to be raised for debugging), that the first run after the upgrade also removes the older timestamped files, and that until the first `sweep run` after the upgrade the dashboard shows no sweep file, says the entry is not installed by this change and that on the owner's host on 2026-12-03 the crontab ran only `superclaude sweep ledger`, says the 20-minute default is two intervals, says the limit cannot be switched off and can be raised with `--sweep-max-age`, and lists the new keys `r`, `w` and `x`. The guide also says plainly that the observer reads the sweep file and never runs the sweep; that `sweep run` finds its checkout from the current folder (`--root` help in `src/superclaude/cli/sweep/commands.py`), which a cron job does not have, so the cron line names the checkout with `--root <checkout>` (the ledger pattern in `run-ledger.md` needs no checkout and has none); that the observer finds the sweep folder only when run inside that checkout or when given `--sweep-dir <checkout>/.dev/sweeps`; and that without `--run` a cron job has no terminal-bound Run and uses the Run ledger, so the ledger job must exist first (read the `--run` and ledger fallback in `src/superclaude/cli/sweep/commands.py` near lines 293 to 312, not the observer's `commands.py`, before writing the sentence). No crontab is edited and no other docs file changes.

Acceptance criteria:
- T8.AC1: `tests/observe/test_commands.py` shows, through the click command, the option's default is 1200 seconds when the option is not given, an explicit value overrides it, and 0 is refused; the migrated test passes, and the help text names the default.
- T8.AC2: A test shows a good read older than 20 minutes is labelled stale and one younger is not, through the click command with no option given.
- T8.AC3: `docs/user-guide/observer.md` holds the new section with the cron line (including `--root <checkout>`), the `flock -n` wrapper with the distinct `sweep-run.cron.lock` and `sweep-run.cron.log` names, the 10-minute and 20-minute figures, the sentences about the checkout, `--sweep-dir` and the Run ledger, the new keys `r`, `w` and `x`, the `PATH` line, the sentences about `latest.json`, the one-hour history and the first run after the upgrade, and the sentence that the entry is not installed here; a search of the repository for an edited crontab or an installer step finds none.
- T8.AC4: `uv run pytest tests/observe -q` passes and the recorded release-1 goldens are unchanged.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: 2864c4909dbd864d4dca78409939e62321d4a63e
Diff against the start snapshot: diff --git a/docs/user-guide/observer.md b/docs/user-guide/observer.md
index 46ff2a8b1..50baf2fcf 100644
--- a/docs/user-guide/observer.md
+++ b/docs/user-guide/observer.md
@@ -95,6 +95,7 @@ If the height is too small for the desk, the desk is replaced by a one-line noti
 | `j` / `k` (or Down / Up) | Move the selection through the worker rows. The selection follows the worker, not the line number, when rows reorder. |
 | `Enter` | Open the inspector for the selected worker: every id in full, wrapped, and `unknown (absent in source)` for any field Orca did not send. |
 | `d` / `u` (in the inspector) | Scroll down and up. A line says `n more fields below (d)`. |
+| `r` / `w` / `x` (in the inspector, when the sweep group is shown) | `r` opens or closes the sweep's recommendation text for the row, `w` the watcher state (the ask relay's last complete scan and whether delivery was on time when the sweep ran), `x` closes both. Both are closed by default and stay as you set them when you move to another row. |
 | `Esc` | Close the inspector (or clear the selected question). |
 | `/` | Filter rows by text. `Enter` applies, counts show filtered against global totals (`k of n`). |
 | `h` | Show or hide historical rows. |
@@ -127,6 +128,24 @@ The shown key list is shortened to the most used keys; the others still work.
 
 The record and the snapshot hold ids, times and counts. They never hold question text, message bodies, prompts, tokens or secrets.
 
+## Keeping the sweep file fresh
+
+The observer shows facts from the sweep (`superclaude sweep run`, see [Orchestrator mode](orchestrator-mode.md)) in the row detail: the sweep's class and rule, its evidence, its own "next inspection" sentence and the state of the ask relay. It only **reads** one local file and never runs the sweep.
+
+- **The file.** Every successful `sweep run` swaps the same JSON it prints onto `latest.json` in the sweep folder by rename, so the observer never reads a half file. The observer opens only that file and never lists the folder, so the folder's size does not matter. Until the first `sweep run` after you upgrade there is no `latest.json`, and the screen says so.
+- **History.** The sweep keeps one hour of its own timestamped reports in that folder and deletes its own older ones after each successful run. The hour is one constant in the sweep code, `HISTORY_RETENTION_SECONDS`, which can be raised when you want more history for debugging. The first run after the upgrade also removes the older timestamped files. This applies to the default folder `<checkout>/.dev/sweeps` only; a folder given with `--output` is never trimmed and gets no `latest.json`.
+- **Where the observer looks.** In the sweep folder of the checkout it runs in (`.dev/sweeps` of the nearest parent folder), or in the folder you give with `--sweep-dir <checkout>/.dev/sweeps`. A replay (`--fixture`) reads only its own fixture file.
+- **How old is too old.** The sweep line shows the file's age and says `stale` once it is older than `--sweep-max-age`. The default is 1200 seconds (20 minutes), two intervals of the schedule below. The limit cannot be switched off (0 is refused); give a larger number to raise it.
+- **The schedule.** Nothing in this change installs a crontab. On the owner's host on 2026-12-03 the crontab ran only `superclaude sweep ledger`. To keep the file fresh, add a job that runs the sweep every 10 minutes. It follows the pattern of the ledger job in the [Run ledger guide](run-ledger.md), with its own lock and log file so the two jobs never make each other skip a run, and the same explicit `PATH` (the folder of `superclaude` and of the Orca CLI shim, because the sweep calls Orca):
+
+```text
+PATH=<folder of superclaude>:<folder of the Orca CLI shim>:/usr/local/bin:/usr/bin:/bin
+3-59/10 * * * * flock -n "$HOME/.local/state/superclaude/sweep-run.cron.lock" superclaude sweep run --root <checkout> >> "$HOME/.local/state/superclaude/sweep-run.cron.log" 2>&1
+```
+
+- **`--root` is needed.** `sweep run` finds its checkout from the current folder, and a cron job has none, so the line names the checkout.
+- **A Run is needed.** Without `--run`, a cron job has no terminal-bound Run and reads the Run ledger instead, so the ledger job (`superclaude sweep ledger`) must exist first; without it the sweep stops with `run "superclaude sweep ledger" first`.
+
 ## What the screen will not tell you
 
 The observer is built so that missing data is shown as missing:
diff --git a/src/superclaude/cli/observe/commands.py b/src/superclaude/cli/observe/commands.py
index 7a15e54a8..fee7189ff 100644
--- a/src/superclaude/cli/observe/commands.py
+++ b/src/superclaude/cli/observe/commands.py
@@ -99,6 +99,10 @@ subject and n and p select a question; it is not written to the record or snapsh
 """
 
 
+# Only the click option takes this default (the ``Options`` field stays None, and so does
+# ``build_view``'s, so the no-limit path stays testable): two intervals of the 10 minute sweep job.
+SWEEP_MAX_AGE_DEFAULT = 1200.0
+
 # -- the real clock ------------------------------------------------------------------------------
 
 
@@ -520,8 +524,11 @@ def _check_run(
     "--sweep-max-age",
     "sweep_max_age",
     type=click.FloatRange(min=0, min_open=True),
-    default=None,
-    help="Seconds after which the sweep file counts as stale; no limit when not given.",
+    default=SWEEP_MAX_AGE_DEFAULT,
+    show_default=True,
+    help="Seconds after which the sweep file counts as stale. The default, 1200 (20 minutes), "
+    "is two intervals of the 10 minute sweep job; raise it with a larger number (0 is "
+    "refused, so the limit cannot be switched off).",
 )
 @click.pass_context
 def observe_group(
diff --git a/tests/observe/test_commands.py b/tests/observe/test_commands.py
index a60975810..58c5af530 100644
--- a/tests/observe/test_commands.py
+++ b/tests/observe/test_commands.py
@@ -899,9 +899,55 @@ def test_sweep_options_are_optional_and_parse(monkeypatch):
     assert CliRunner().invoke(observe_group, ["--once"]).exit_code == 0
     args = ["--once", "--sweep-dir", "/x/y", "--sweep-max-age", "90"]
     assert CliRunner().invoke(observe_group, args).exit_code == 0
-    assert (seen[0].sweep_dir, seen[0].sweep_max_age) == (None, None)
+    # through the click command the limit defaults to 1200 seconds (two intervals of the 10
+    # minute sweep job); an explicit value overrides it and 0 is refused
+    assert (seen[0].sweep_dir, seen[0].sweep_max_age) == (None, 1200.0)
     assert (seen[1].sweep_dir, seen[1].sweep_max_age) == ("/x/y", 90.0)
     assert CliRunner().invoke(observe_group, ["--sweep-max-age", "0"]).exit_code == 2
+    # the Options dataclass keeps the no-limit default, so direct callers keep their meaning
+    assert Options().sweep_max_age is None
+    # the help names the default
+    helped = CliRunner().invoke(observe_group, ["--help"]).output
+    assert "1200" in " ".join(helped.split())
+
+
+@pytest.mark.parametrize(
+    "age, state",
+    [(1100, "ok"), (1300, "stale")],
+)
+def test_a_read_older_than_twenty_minutes_is_stale_with_no_option_given(
+    fake_clock, argv_log, tmp_path, monkeypatch, age, state
+):
+    seen = []
+    monkeypatch.setattr(
+        commands, "execute", lambda options, deps=None: seen.append(options) or 0
+    )
+    args = ["--once", "--sweep-dir", str(tmp_path)]  # no --sweep-max-age
+    assert CliRunner().invoke(observe_group, args).exit_code == 0
+    end = fake_clock.wall() - age
+    stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(end))
+    (tmp_path / "latest.json").write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "observed_at": stamp,
+                "collected": {"start": stamp, "end": stamp},
+                "scope": {"runs": ["run-0"]},
+                "rows": [],
+            }
+        ),
+        encoding="utf-8",
+    )
+    deps = deps_for(
+        fake_clock,
+        runner=FakeRunner(
+            argv_log, [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))]
+        ),
+        discover=FakeDiscover(argv_log, "/opt/fake/tool"),
+    )
+    code, text = once(seen[0], deps)  # the Options the click command built
+    assert code == 0 and seen[0].sweep_max_age == 1200.0
+    assert f"sweepState={state}" in text
 
 
 def test_with_neither_option_and_no_sweeps_folder_the_state_is_not_configured(

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents: the click option's value goes only into `Options.sweep_max_age` (commands.py); `Options` itself, `build_view` and `Collector` defaults stay None, so tests that build them directly keep their meaning (a search of tests/observe for `sweep_max_age`, `--sweep-max-age` and `show_sweep` finds only test_collector.py, test_commands.py and test_sweep_labels.py, which pass the limit explicitly). A search of the repository for an edited crontab or installer step finds none: the cron line is documentation only (grep over src and scripts for `sweep run` near crontab returns nothing). The ledger fallback sentences were checked against src/superclaude/cli/sweep/commands.py lines 293 to 312, the `--root` help at lines 257 to 261, and the pattern of docs/user-guide/run-ledger.md (lock and log names there are `run-ledger.cron.lock` and `run-ledger.cron.log`).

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
