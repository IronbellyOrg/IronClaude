6a49239b3dd63622dd4daa0d4dff4e45ef7ef2b4
Review one task for spec compliance.

Task brief: ## Task 1: Replace the ask-net job code with the idempotent removal and the status line

Files: `src/superclaude/cli/asks/net.py`, `src/superclaude/cli/asks/policy.py` (the `ASK_CONTROL` part), `src/superclaude/cli/asks/commands.py` (the `retire-net` and `net-status` commands and the comment above `CHECK_BUDGET_S`).

`net.py` keeps `NET_NAME`, `PRECHECK_TIMEOUT_S` (the time budget of the manual `asks relay --check`, read by `commands.CHECK_BUDGET_S`), `STALE_AFTER_S` (600 s), `Runner`, `list_automations`, `find_net`, and holds `retire_net(runner, dry_run)` and `net_status(runner, last_scan, now)`. `create_args`, `install_net`, `migrate_net`, `reuse_state`, `TRIGGER`, `PRECHECK`, `PROMPT`, `MODEL_NOTE`, `MODEL_NOTE_STATUSES` and `NOT_REPORTED_NOTE` do not exist. `retire_net` removes every job named `NET_NAME` with `automations remove <id>`, one call per id; it answers `absent` when none is listed, `would-remove` with the ids on a dry run, `removed` with the ids after a second list shows none left, and `failed` (with a `reason`) for an unreadable list, a row without a usable id, a failed second list, or a job still listed. A job is removed, never switched off. `net_status` and the `net-status` command follow the net-status statement of the Constraints: `net_status` looks at every listed job of the name (not only the first, so a disabled job listed before an enabled one cannot hide it), sets `enabled` and `legacy_job` as the statement says, and sets `problem` when the list cannot be read; the command exits 0 only under the statement's rule, so an unreadable list exits 1. In `policy.py`, `ASK_CONTROL` holds exactly `automations list --json` and `automations remove <id>` with the id pattern `[A-Za-z0-9][A-Za-z0-9_-]{0,127}`, and `policy.py` no longer imports `net`. In `commands.py`, `install-net` is replaced by `retire-net [--dry-run]` (exit 1 only when the result is `failed`), and `relay --check` and `--send` stay as commands a person can run.

Acceptance criteria:
- `net` has none of the removed names (`create_args`, `install_net`, `migrate_net`, `reuse_state`, `TRIGGER`, `PRECHECK`, `PROMPT`, `MODEL_NOTE`) and `commands.asks_group.commands` holds exactly `relay`, `retire-net` and `net-status` (pinned by the tests of Task 6; `uv run pytest tests/asks -q` passes once Task 6 has updated them).
- `retire_net` run twice on a fake Orca with one job removes it on the first run and reports `absent` with no removal call on the second; a fake whose removal fails reports `failed` naming the job ids still listed.
- `net_status` on a fake list of two jobs of the name, a disabled one listed first and an enabled one second, reports `enabled` true, and the `net-status` command exits 1 for it; on an unreadable list it reports `legacy_job` null with `problem` and exits 1 (both rows are added to the exit-code tests by Task 6).
- `ASK_CONTROL.templates` is exactly the list and the removal, and an `automations create` argv, `automations edit` and `automations remove <id> --json` are refused by `check`.
- The dependents `asks/commands.py` (`control_runner`, `retire_net_command`, `net_status_command`), `engine/registry.py` and the callers of `net.STALE_AFTER_S` and `net.NET_NAME` still import and run. The one contract test that reads `net.TRIGGER` and `net.PRECHECK` (`test_contract_names_the_safety_net_job_as_the_installer_defines_it` in `tests/skills/test_worker_contract.py`) is expected to fail from this task until Task 8 rewrites it; it is the only test of its folder allowed to do so.

AC ids (source order): T1.AC1, T1.AC2, T1.AC3, T1.AC4, T1.AC5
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
Start sha: 6a49239b3dd63622dd4daa0d4dff4e45ef7ef2b4
Diff against the start snapshot: --- a/src/superclaude/cli/asks/net.py
+++ b/src/superclaude/cli/asks/net.py
@@ -92,7 +92,9 @@
     """Whether an old job is still listed, and whether the last complete scan is recent.
 
     ``legacy_job`` is ``present`` or ``absent`` (null when the list could not be read, with a
-    ``problem``). The scan time is the one ``relay.send`` records in the Run ledger.
+    ``problem``). ``enabled`` looks at every listed job of the name: true when any is enabled, false
+    when every one is disabled, null when none is listed or a job's state is unknown. The scan time is
+    the one ``relay.send`` records in the Run ledger.
     """
     out: dict = {
         "engine_module": "asks",
@@ -102,12 +104,16 @@
         "lapsed": None,
     }
     try:
-        found = find_net(list_automations(runner))
+        jobs = [r for r in list_automations(runner) if r.get("name") == NET_NAME]
     except RuntimeError as exc:
         out["problem"] = str(exc)
     else:
-        out["legacy_job"] = "absent" if found is None else "present"
-        out["enabled"] = None if found is None else found.get("enabled")
+        out["legacy_job"] = "present" if jobs else "absent"
+        states = [j.get("enabled") for j in jobs]
+        if any(s is True for s in states):
+            out["enabled"] = True
+        elif states and all(s is False for s in states):
+            out["enabled"] = False
     if last_scan is not None:
         out["last_scan_at"] = last_scan.isoformat()
         out["lapsed"] = (now - last_scan).total_seconds() > STALE_AFTER_S

--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -150,13 +150,19 @@
 
 @asks_group.command("net-status")
 def net_status_command() -> None:
-    """Say whether the old automation is still listed and when the last complete scan was; exit 1 on a lapse."""
+    """Say whether the old automation is still listed and when the last complete scan was.
+
+    Exit 0 only when the Orca list was read, no old job that is enabled or of unknown state is listed,
+    and a complete scan is recorded that is 10 minutes old or less. Exit 1 otherwise, an unreadable
+    list included (a leftover paid job cannot be called absent when it cannot be seen).
+    """
     result = net.net_status(
         control_runner, run_ledger.last_scan(run_ledger.ledger_path(None)), _now()
     )
     click.echo(json.dumps(result, indent=1))
     # a leftover job that is switched off does no harm; one that is on runs beside the module
+    listed = result["legacy_job"]
     healthy = (
-        result["legacy_job"] != "present" or result["enabled"] is False
+        listed == "absent" or (listed == "present" and result["enabled"] is False)
     ) and result["lapsed"] is False
     sys.exit(0 if healthy else 1)

--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -548,7 +548,9 @@
     def __call__(self, args):
         self.calls.append(args)
         if args[:2] == ["automations", "list"]:
-            return 0, json.dumps({"ok": True, "result": {"automations": list(self.rows)}})
+            return 0, json.dumps(
+                {"ok": True, "result": {"automations": list(self.rows)}}
+            )
         if args[:2] == ["automations", "remove"]:
             if self.fail_remove:
                 return 1, ""
@@ -571,7 +573,9 @@
     orca = FakeOrca([job(), {"id": "auto_other", "name": "other", "enabled": True}])
     assert net.retire_net(orca) == {"status": "removed", "ids": ["auto_old"]}
     assert orca.removes() == [["automations", "remove", "auto_old"]]
-    assert [r["id"] for r in orca.rows] == ["auto_other"]  # another job is never touched
+    assert [r["id"] for r in orca.rows] == [
+        "auto_other"
+    ]  # another job is never touched
     assert net.retire_net(orca) == {"status": "absent"}
     assert len(orca.removes()) == 1  # the second run removed nothing
 
@@ -651,21 +655,42 @@
     assert never["lapsed"] is None and never["last_scan_at"] is None
     unreadable = net.net_status(lambda a: (1, ""), NOW, NOW)
     assert unreadable["legacy_job"] is None and "problem" in unreadable
+    # every job of the name counts: a disabled job listed first does not hide an enabled one
+    two = net.net_status(
+        FakeOrca([job("a", enabled=False), job("b")]), NOW - timedelta(minutes=3), NOW
+    )
+    assert (two["legacy_job"], two["enabled"]) == ("present", True)
+    off = net.net_status(FakeOrca([job(enabled=False)]), NOW, NOW)
+    assert off["enabled"] is False
 
 
 @pytest.mark.parametrize(
     ("rows", "scan_age_min", "exit_code"),
     [
         ([], 3, 0),  # no old job, a recent scan
-        ([job()], 3, 1),  # an old job that is on would start a session beside the module
+        (
+            [job()],
+            3,
+            1,
+        ),  # an old job that is on would start a session beside the module
         ([job(enabled=False)], 3, 0),  # an old job that is off does no harm
         ([], 20, 1),  # the last complete scan is over the delivery limit
         ([], None, 1),  # no complete scan was ever recorded
+        # a disabled job listed before an enabled one cannot hide it (every job of the name counts)
+        ([job("a", enabled=False), job("b")], 3, 1),
+        ([job("a", enabled=False), job("b", enabled=False)], 3, 0),
+        ([job(enabled=None)], 3, 1),  # a job of unknown state is not called harmless
+        (
+            "unreadable",
+            3,
+            1,
+        ),  # a leftover paid job cannot be called absent when it cannot be seen
     ],
 )
 def test_net_status_exit_code(monkeypatch, rows, scan_age_min, exit_code):
     when = None if scan_age_min is None else NOW - timedelta(minutes=scan_age_min)
-    monkeypatch.setattr(commands, "orca_runner", FakeOrca(list(rows)))
+    orca = (lambda argv: (1, "")) if rows == "unreadable" else FakeOrca(list(rows))
+    monkeypatch.setattr(commands, "orca_runner", orca)
     monkeypatch.setattr(commands.run_ledger, "last_scan", lambda path: when)
     monkeypatch.setattr(commands, "_now", lambda: NOW)
     result = CliRunner().invoke(commands.asks_group, ["net-status"])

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
