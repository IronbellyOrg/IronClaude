6df0e8a523b590cbb999f9021152a18727a4aca8
Review one task for spec compliance.

Task brief: Task 11: Make the sweep re-arm itself and make a lapsed sweep visible (depends on Task 7). Edit `src/superclaude/core/WORKER-CONTRACT.md` ("The sweep", near line 129, and the never-stop-polling rule near line 324): the coordinator's polling of every open worker session is a recurring scheduled job of the coordinator, defined in the contract and created by the file or command that Task 1 settles (M2), that runs the sweep and re-creates itself after every expiry (not a Monitor held in one session's memory), runs at least as often as the delivery limit needs, and its last-run time is written into the sweep report footer. Edit `src/superclaude/cli/sweep/report.py` `_footer` (near line 562) and `_header` (near line 189) to print the time of the previous sweep when known and a line "last sweep older than the delivery limit" when it is, so a lapsed monitor shows in the report and on the dashboard. Reuse the existing `src/superclaude/cli/sweep/ledger.py` for the previous-sweep time; read it first and add no new file.
Acceptance criteria:
- T11.AC1: The contract states the re-arm rule and the report shows the lapse line in a test where the previous sweep is older than the limit and omits it where it is not (new cases in `tests/sweep/test_report.py`).
- T11.AC2: A test simulates an expiry of the scheduled job and shows that its re-create step defines a new job for the next run; removing the re-create step makes the test fail (M2).
- T11.AC3: `uv run pytest tests/sweep tests/skills/test_worker_contract.py -q` passes.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the owner ruled on 2026-12-02 ("980 Decision: Go with A", `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md` section 9) that the relay command with its ask ledger and the installer are added as named parts of this task, because the chosen job (an Orca automation with a precheck) needs something to run and to create it; the plan file is hash-pinned, so they are carried here. They are: the new untracked package `src/superclaude/cli/asks/` (`store.py` the ask ledger with its own lock, `relay.py` the precheck and the relay, `net.py` the installer and status, `commands.py` the `superclaude asks` group, `__init__.py`), its registration in `src/superclaude/cli/main.py`, and its tests in the new untracked `tests/asks/test_asks.py` (read these files in full). An Orca automation recurs by itself and never expires, so "re-creates itself after every expiry" is met as: Orca re-runs it with no session, and `install-net` is idempotent and defines the job again when it was deleted; the test for that is `test_a_deleted_job_is_defined_again_for_the_next_run`. "Previous sweep time" is the time of the last complete scan by the relay, stored in the existing run ledger (`last_scan_at`, with `last_scan`, `record_scan` and a carry-over in `merge_hook_entries` in `src/superclaude/cli/sweep/ledger.py`; no new state file); the sweep only reads it, so the sweep stays read-only. Two exact-key pins were updated for the additive JSON key `safety_net` (tests/sweep/test_cli_contract.py, 13 to 14 keys). `locked` in ledger.py gained a `lock_name` argument (default unchanged) so the ask ledger takes `asks.lock`. Evidence logs: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t11-test.log` (tests/sweep, tests/skills/test_worker_contract.py, tests/asks), `.../artifacts/t11-report-cases.log` and `.../artifacts/t11-mutation.log` (the re-create step removed from install_net fails two named tests, then a byte-identical revert).
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 6df0e8a523b590cbb999f9021152a18727a4aca8
Diff against the start snapshot: Diff against the start snapshot (tracked files this task changed):
```diff
diff --git a/src/superclaude/cli/main.py b/src/superclaude/cli/main.py
index 55e702451..2109469ff 100644
--- a/src/superclaude/cli/main.py
+++ b/src/superclaude/cli/main.py
@@ -586,6 +586,10 @@ from superclaude.cli.sweep import sweep_group  # noqa: E402,I001  # intentional:
 
 main.add_command(sweep_group, name="sweep")
 
+from superclaude.cli.asks import asks_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
+
+main.add_command(asks_group, name="asks")
+
 
 from superclaude.cli.review import review_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
 
diff --git a/src/superclaude/cli/sweep/commands.py b/src/superclaude/cli/sweep/commands.py
index 5b3626ca1..07e690eb5 100644
--- a/src/superclaude/cli/sweep/commands.py
+++ b/src/superclaude/cli/sweep/commands.py
@@ -278,7 +278,10 @@ def run(
                     ) from None
                 runs = tuple(entry["id"] for entry in data["runs"])
                 run_source = ledger.source_line(data, now)
-        ctx = SweepContext(now, span, now - span, checkout, runs, run_source)
+        last_scan = ledger.last_scan(
+            ledger.ledger_path(None)
+        )  # read only; None if unknown
+        ctx = SweepContext(now, span, now - span, checkout, runs, run_source, last_scan)
         stage = "collect"
         collected = probes.collect(ctx, runs, checkout, budget)
         stage = "classify"
diff --git a/src/superclaude/cli/sweep/ledger.py b/src/superclaude/cli/sweep/ledger.py
index 8eab02e9b..7bbec3b90 100644
--- a/src/superclaude/cli/sweep/ledger.py
+++ b/src/superclaude/cli/sweep/ledger.py
@@ -434,13 +434,19 @@ def read_ledger(path: Path) -> dict | None:
 
 
 @contextlib.contextmanager
-def locked(path: Path, timeout: float = LOCK_TIMEOUT_SECONDS) -> Iterator[None]:
-    """Exclusive ``flock`` on the sidecar ``run-ledger.lock``; ``LockTimeout`` after ``timeout`` s."""
+def locked(
+    path: Path, timeout: float = LOCK_TIMEOUT_SECONDS, lock_name: str = LOCK_NAME
+) -> Iterator[None]:
+    """Exclusive ``flock`` on the sidecar ``run-ledger.lock``; ``LockTimeout`` after ``timeout`` s.
+
+    ``lock_name`` picks another sidecar in the same folder: the ask ledger of issue 980 takes
+    its own lock (``asks.lock``) and so never waits on this ledger's.
+    """
     # Imported here, not at module level: ``main`` imports this module for every command, so a
     # platform without fcntl must still import the CLI.
     import fcntl  # shortcut: fcntl is Linux and macOS only, add msvcrt locking if Windows is ever needed
 
-    lock_file = Path(path).parent / LOCK_NAME
+    lock_file = Path(path).parent / lock_name
     lock_file.parent.mkdir(parents=True, exist_ok=True)
     with open(lock_file, "a") as handle:
         deadline = time.monotonic() + timeout
@@ -506,7 +512,42 @@ def merge_hook_entries(
             by_id[entry["id"]] = runs[-1]
         elif "hook_added" not in existing["reasons"]:
             existing["reasons"].append("hook_added")
-    return {**new_ledger, "runs": runs, "counts": compute_counts(runs)}
+    merged = {**new_ledger, "runs": runs, "counts": compute_counts(runs)}
+    carried = (current_ledger or {}).get(LAST_SCAN_KEY)
+    if carried is not None and LAST_SCAN_KEY not in merged:
+        merged[LAST_SCAN_KEY] = (
+            carried  # a rebuild never erases the safety net's last scan
+        )
+    return merged
+
+
+LAST_SCAN_KEY = "last_scan_at"
+
+
+def last_scan(path: Path) -> datetime | None:
+    """When the ask safety net last finished a complete scan (issue 980), or None.
+
+    The time lives in the run ledger under ``last_scan_at``: a missing ledger, a missing key or
+    a value that does not parse gives None and never raises. Only ``superclaude asks relay``
+    writes it (``record_scan``); the sweep itself only reads it, so the sweep stays read-only.
+    """
+    data = read_ledger(path)
+    return parse_time(data.get(LAST_SCAN_KEY)) if data is not None else None
+
+
+def record_scan(path: Path, when: datetime) -> bool:
+    """Write ``last_scan_at``; True when written, False when there is no readable ledger.
+
+    Takes the lock and keeps ``generated_at`` unchanged, as ``add_run`` does. It never creates
+    a ledger: an empty one would tell the sweep that no Run is worth reading.
+    """
+    with locked(path):
+        data = read_ledger(path)
+        if data is None:
+            return False
+        data[LAST_SCAN_KEY] = iso_utc(when)
+        write_atomic(path, data)
+    return True
 
 
 def add_run(path: Path, run_id: str, now: datetime | None = None) -> bool:
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 06743b6f9..3f2ad23ee 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -116,6 +116,9 @@ class SweepContext:
     runs: tuple[str, ...]
     # Header line saying where the Run ids came from (the Run ledger); None for --run or a bound Run.
     run_source: str | None = None
+    # When the ask safety net last finished a complete scan (the run ledger's ``last_scan_at``,
+    # issue 980); None when none is recorded. The report prints it and flags a lapse.
+    last_scan_at: datetime | None = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 26d22a2fd..fa6ac2f51 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -12,6 +12,11 @@ in the transcript tails read, oldest first, one entry per ask id. Keys: ``ask_id
 shown), ``record_time``, ``age_seconds``, ``past_limit`` (True when older than the 10 minute
 delivery limit of WORKER-CONTRACT.md S14, None when the age is unknown), ``moved_on``,
 ``multi_select`` and ``alias``. The dashboard of issues 409 and 716 reads this key.
+
+JSON v1 key ``safety_net`` (issue 980, additive): ``last_scan_at`` (when ``superclaude asks
+relay`` last finished a complete scan, None when none is recorded), ``limit_seconds`` (the
+delivery limit) and ``lapsed`` (True when the last scan is older than the limit, None when it
+is unknown), so a lapsed monitor shows on the dashboard as well as in the report.
 """
 
 from __future__ import annotations
@@ -71,6 +76,14 @@ ASKS_LIMIT_LINE = (
     "yes when the ask is older than that. Seen is not resolved: the sweep does not know "
     "whether an ask was relayed."
 )
+LAPSE_LINE = (
+    "Safety net lapsed: last sweep older than the delivery limit (last complete ask scan "
+    "{when}, {age} ago; limit 10 minutes)"
+)
+NO_SCAN_LINE = (
+    "Safety net: no complete ask scan is recorded (it is not installed, or no run "
+    "ledger exists to hold the time)."
+)
 SAFE_TO_CLOSE_LINE = (
     "Safe to close never prints yes in Phase 1: each cell gives the terminal value, "
     "the worktree value and, in parentheses, the reason for both."
@@ -209,6 +222,31 @@ def _worktrees_line(result: SweepResult) -> str | None:
 # --- Sections (DESIGN 7.5, in order) ----------------------------------------------------
 
 
+def _scan_age_s(ctx: SweepContext) -> int | None:
+    """Seconds since the ask safety net last finished a complete scan; None when unknown or in the future."""
+    if ctx.last_scan_at is None:
+        return None
+    seconds = int((ctx.now - ctx.last_scan_at).total_seconds())
+    return seconds if seconds >= 0 else None
+
+
+def _lapse_line(ctx: SweepContext) -> str | None:
+    """The lapse line when the last complete scan is older than the delivery limit, else None."""
+    age = _scan_age_s(ctx)
+    if age is None or age <= ASK_DELIVERY_LIMIT_S:
+        return None
+    return LAPSE_LINE.format(when=_iso(ctx.last_scan_at), age=_age_text(age))
+
+
+def _scan_lines(ctx: SweepContext) -> list[str]:
+    """Header lines for the safety net: the last scan time when known, then the lapse line."""
+    if ctx.last_scan_at is None:
+        return []
+    lines = [f"Last complete ask scan: {_iso(ctx.last_scan_at)}"]
+    lapse = _lapse_line(ctx)
+    return lines + ([lapse] if lapse else [])
+
+
 def _header(result: SweepResult, ctx: SweepContext) -> str:
     summary = result.summary
     shown, total = summary["visible"], summary["total"]
@@ -225,6 +263,7 @@ def _header(result: SweepResult, ctx: SweepContext) -> str:
         f"{len(result.worktrees)} . sessions {shown}/{total} "
         f"(lower bound: remote hosts not scanned) . window {_window_text(ctx.window)}",
         *([sanitize(ctx.run_source)] if ctx.run_source is not None else []),
+        *_scan_lines(ctx),
         f"Orca binary: {sanitize(result.orca_binary)}",
         f"Sources: {sources or 'none'}",
         "Messages coverage: partial",
@@ -332,6 +371,8 @@ def _asks(result: SweepResult, ctx: SweepContext) -> str:
         out.append(ASKS_NONE)
     unknown = sorted(r.row.row_id for r in result.rows if r.row.ask_coverage_unknown)
     out += ["", ASKS_LIMIT_LINE]
+    if ctx.last_scan_at is None:
+        out.append(NO_SCAN_LINE)
     if unknown:
         out.append(
             "Ask coverage unknown (tail cut, no assistant record in it): "
@@ -670,7 +711,12 @@ def _not_determined(result: SweepResult, ctx: SweepContext) -> str:
 
 def _footer(result: SweepResult, ctx: SweepContext) -> str:
     listing = [f"- {sanitize(s.name)}: {sanitize(s.coverage)}" for s in result.sources]
-    return "\n".join(["Inspection only.", *listing, "Report complete"])
+    lapse = _lapse_line(
+        ctx
+    )  # repeated here so the end of the report shows a lapsed net
+    return "\n".join(
+        ["Inspection only.", *([lapse] if lapse else []), *listing, "Report complete"]
+    )
 
 
 SECTIONS = (
@@ -844,5 +890,12 @@ def to_json(
             "total": summary["total"],
             "total_is_lower_bound": summary["total_is_lower_bound"],
         },
+        "safety_net": {
+            "last_scan_at": _iso(ctx.last_scan_at),
+            "limit_seconds": ASK_DELIVERY_LIMIT_S,
+            "lapsed": None
+            if _scan_age_s(ctx) is None
+            else _lapse_line(ctx) is not None,
+        },
         "report_path": report_path,  # the real path: json.dumps escapes it, and Read needs it as is
     }
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 9d6a5070f..eb3412d04 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -144,6 +144,13 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - **What counts as answered.** A selection is answered by its own `tool_result`. A marker ask stops being pending only when a later human user record (not a `tool_result`, not an injected system record) appears; the coordinator then records "reply observed; no longer pending; never approved", because approval is only the WC-17 check. A worker's own later message, a coordinator message, elapsed time and a bare `continue` settle nothing. A pending ask is re-reported every 15 minutes.
 - **Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt, and the marker words inside a quote, a code fence or a tool result. They show on a screen read as plain `❯ <text>`, so a screen read never opens or settles an ask; it may only add context to one the transcript opened.
 
+**Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes (`*/5 * * * *`, which is more often than the 10 minute delivery limit needs), and never a Monitor or a wait held in one session's memory.
+
+- **Created once, by command.** `superclaude asks install-net --workspace <the coordinator's worktree selector>` creates it, and only after the owner's go in chat. The command is idempotent: it creates the job only when none by that name exists, so running it again after the job was deleted defines a new job for the next run.
+- **It re-arms itself.** Orca runs the job on its own schedule, so no session re-arms it after an expiry. What can lapse is the job itself (deleted, disabled, or Orca closed), and that is made visible, not hidden.
+- **The precheck never reads a failure as nothing to relay.** `superclaude asks relay --check` exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing. The agent the job starts runs `superclaude asks relay --send`: it relays each ask once to the Run's inbox as an escalation whose first line is `[ASK-RELAY] <ask id>` (S14), and it records the time of a complete scan in the run ledger.
+- **A lapse shows.** The `/sc:sweep` report prints `Last complete ask scan: <time>` and, when that time is older than the 10 minute delivery limit, the line `last sweep older than the delivery limit`, in its header and its footer; its JSON carries the same under `safety_net`, so the dashboard shows it. Every coordinator start and wake runs `superclaude asks net-status`; when it reports the job missing, disabled or the last scan older than 10 minutes, the coordinator reports the lapse to the person and, with the owner's go, runs `install-net`.
+
 | State | Trigger | Response |
 |---|---|---|
 | S0 starting | No progress token or transcript 10 minutes after start | L1, then L2 "begin your brief", then L5 by 15 minutes |
@@ -334,7 +341,7 @@ For N input Tasks feeding one merge Task (for example N `/sc:troubleshoot` worke
 
 ### WC-16. Coordinator loop
 
-The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
+The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep": polling of every open worker session for asks is a recurring Orca automation that re-creates nothing by memory, and it does not depend on this pass, on a wait that expired, or on one coordinator session staying open. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A `cap_reached` row in the report is a trigger for one L1 probe under S13, repeated only after 15 minutes or a semantic change, and never proof of a stall. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The one exception is the read-only peer question of WC-18, which a coordinator sends to another project's open coordinator and which is not sweep-driven monitoring. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
 
 ### WC-18. Peer coordinator question (read-only)
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 999974342..2cbb20400 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -274,6 +274,19 @@ RULE_PHRASES = {
             "**Never an ask:** a grey suggestion, the startup placeholder, text typed into the prompt",
         ],
     ),
+    "ask-safety-net": (
+        "**Ask safety net (issue 980, decision 4).**",
+        [
+            "**Ask safety net (issue 980, decision 4).** Polling of every open worker session for asks is a recurring Orca automation named `ironclaude-ask-net`, run every 5 minutes (`*/5 * * * *`",
+            "and never a Monitor or a wait held in one session's memory",
+            "so running it again after the job was deleted defines a new job for the next run",
+            "Orca runs the job on its own schedule, so no session re-arms it after an expiry",
+            "exits 1 only when a complete scan found nothing",
+            "the line `last sweep older than the delivery limit`",
+            "Every coordinator start and wake runs `superclaude asks net-status`",
+            'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"',
+        ],
+    ),
     "ask-claimed-session": (
         "**Asks from a claimed session (issue 980).**",
         [
@@ -1594,6 +1607,20 @@ def test_marker_check_fails_when_the_literal_is_dropped_from_a_contract_rule(
         _check_rule(_contract(), rule)
 
 
+def test_contract_names_the_safety_net_job_as_the_installer_defines_it():
+    """The job name, schedule and precheck the contract states are the installer's."""
+    from superclaude.cli.asks import net
+
+    text = _contract()
+    assert f"`{net.NET_NAME}`" in text
+    assert f"`{net.TRIGGER}`" in text
+    assert f"`{net.PRECHECK}`" in text
+    assert "`superclaude asks install-net --workspace" in text
+    assert (
+        net.STALE_AFTER_S == 10 * 60
+    )  # the 10 minutes the contract states for a lapse
+
+
 def test_contract_delivery_limit_equals_the_sweep_constant():
     """The 10 minutes the contract states (and the 15 degraded) are the report's limits."""
     from superclaude.cli.sweep import report
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index ac9ba5279..22a1e33fd 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -974,6 +974,12 @@ GOLDEN_V1 = {
             "alias": (str, type(None)),
         }
     ],
+    # Issue 980, additive: the ask safety net's last complete scan, for the dashboard.
+    "safety_net": {
+        "last_scan_at": (str, type(None)),
+        "limit_seconds": int,
+        "lapsed": (bool, type(None)),
+    },
     "summary": {
         "counts": {name: int for name in CLASSES},
         "bound_reached": int,
@@ -1011,7 +1017,7 @@ def _misfits(value: object, spec: object, path: str = "$") -> list[str]:
     return []
 
 
-def test_golden_v1_top_level_key_set_is_thirteen_keys_with_schema_version_1(env):
+def test_golden_v1_top_level_key_set_is_fourteen_keys_with_schema_version_1(env):
     _captured_world(env)
 
     payload = _payload(_run(env, "--run", CAPTURED_RUN))
@@ -1028,10 +1034,11 @@ def test_golden_v1_top_level_key_set_is_thirteen_keys_with_schema_version_1(env)
         "worktrees",
         "waiting",
         "asks",  # issue 980: added after the first twelve; the schema version stays 1
+        "safety_net",  # issue 980: the ask safety net's last scan
         "summary",
         "report_path",
     }
-    assert len(payload) == 13
+    assert len(payload) == 14
     assert payload["schema_version"] == 1
     assert type(payload["schema_version"]) is int
 
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index 2a000c9c6..87e111fe1 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -689,6 +689,58 @@ def test_one_ask_held_by_two_rows_is_one_entry_and_oldest_asks_come_first(ctx):
     assert len(report.to_json(result, ctx, "/r.md")["asks"]) == 2
 
 
+LAPSE = "last sweep older than the delivery limit"
+
+
+def with_scan(ctx: SweepContext, minutes_ago: float | None) -> SweepContext:
+    when = None if minutes_ago is None else ctx.now - timedelta(minutes=minutes_ago)
+    return replace(ctx, last_scan_at=when)
+
+
+def test_lapsed_net_shows_the_scan_time_and_the_lapse_line_in_header_and_footer(ctx):
+    old = with_scan(ctx, 20)  # older than the 10 minute delivery limit
+    result = result_of(old)
+    text = report.render(result, old)
+    assert "Last complete ask scan: 2026-11-08T11:40:00Z" in header_block(text)
+    assert LAPSE in header_block(text)
+    footer = text.split("Inspection only.", 1)[1]
+    assert LAPSE in footer and footer.rstrip().endswith("Report complete")
+    safety = report.to_json(result, old, "/r.md")["safety_net"]
+    assert safety == {
+        "last_scan_at": "2026-11-08T11:40:00Z",
+        "limit_seconds": 600,
+        "lapsed": True,
+    }
+
+
+@pytest.mark.parametrize("minutes_ago", [0, 5, 10])
+def test_a_scan_inside_the_limit_prints_the_time_and_no_lapse_line(ctx, minutes_ago):
+    fresh = with_scan(ctx, minutes_ago)
+    result = result_of(fresh)
+    text = report.render(result, fresh)
+    assert "Last complete ask scan:" in header_block(text)
+    assert LAPSE not in text
+    assert report.to_json(result, fresh, "/r.md")["safety_net"]["lapsed"] is False
+
+
+def test_an_unknown_or_future_scan_time_gives_no_lapse_line(ctx):
+    unknown = with_scan(ctx, None)
+    text = report.render(result_of(unknown), unknown)
+    assert "Last complete ask scan" not in text and LAPSE not in text
+    assert report.NO_SCAN_LINE in block(text, ASKS)
+    assert report.to_json(result_of(unknown), unknown, "/r.md")["safety_net"] == {
+        "last_scan_at": None,
+        "limit_seconds": 600,
+        "lapsed": None,
+    }
+    future = with_scan(ctx, -30)
+    assert LAPSE not in report.render(result_of(future), future)
+    assert (
+        report.to_json(result_of(future), future, "/r.md")["safety_net"]["lapsed"]
+        is None
+    )
+
+
 def test_ask_text_is_sanitized_and_coverage_unknown_is_listed(ctx):
     hostile = an_ask(question="go | [x](http://e) \x1b[31mred\x1b[0m")
     unknown = crow("transcript:S9", UNKNOWN, "fallback", ask_coverage_unknown=True)
```
Untracked files in the touched set (read their full current contents): src/superclaude/cli/asks/__init__.py, commands.py, net.py, relay.py, store.py and tests/asks/__init__.py, tests/asks/test_asks.py.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents (Grep, leads): `ledger.locked` is called by add_run, the ledger command and the new asks store (default lock name unchanged); `SweepContext` is built in commands.run and in test builders by keyword or with the first six positional arguments (the new last field has a default); `report.render` and `to_json` read ctx.last_scan_at.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
