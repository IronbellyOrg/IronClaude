085f747b0473c2704cf0580a33336c511cb3824b
Review one task for spec compliance.

Task brief: ## Task 12: Report and migrate an existing job that still starts fresh sessions

Depends on: Task 11

In `src/superclaude/cli/asks/net.py` make `install_net` (:77) report the existing job's `reuseSession` value and return the new status `needs-migration` (with the job's `enabled` value and the observed `reuseSession` value) when that value is false or the row has no such key (the rule below settles the other cases). First read one real `orca automations list --json` reply to confirm the field names `reuseSession` and `enabled`; the rule is that a listed row with no `reuseSession` key counts as not reused (`source.md:347` of the original source). One guard narrows it: when no row of the whole reply carries a `reuseSession` key, the reply never reports the field and a keyless row cannot be told from a reused job, so `install_net` keeps returning `exists` and the command output says the field is not reported; when at least one row of the reply carries the key, a keyless row is a not-reused job. A `null` or non-boolean value is unknown, not false: it returns `needs-migration` carrying that observed value, and `--migrate` reports it and leaves the job alone. The `exists` dict stays `{"status": "exists", "enabled": ...}` and only for a row whose `reuseSession` is true; `needs-migration` carries `status`, `enabled` and the observed `reuseSession`. The fake Orca of `tests/asks/test_asks.py` is changed to store `reuseSession` and `enabled` from the create argv, so the created-then-`exists` assertions (:563-566) keep their dict; `test_a_disabled_job_is_reported_not_switched_on` (:594-597, its row has no `reuseSession` key) is rewritten with this rule: its row carries `reuseSession: true` and still shows a disabled job is reported and not switched on, and a second case with a keyless row beside a row that carries the key expects `needs-migration`. Never edit or enable the job from `install_net`. Add `superclaude asks install-net --migrate` to `install_net_command` in `src/superclaude/cli/asks/commands.py` (:135-146): it reads the old row's `id`, `enabled` and `reuseSession` first, creates the new job with `create_args(workspace, enabled=<old value>)` (so a disabled job stays disabled; a job whose `enabled` or `id` key is missing, or whose `reuseSession` is null or not a boolean, is reported and left alone), checks it with `list_automations`, and only then removes the old job by its recorded id; when the create or the check fails it stops with the old job intact and reports `failed` with the exact create argv; when the list already holds two rows with the job's name it creates nothing and reports their ids, so a second `--migrate` run never creates a third job; and it runs only after the owner's go in chat (state this in the command help, as the command does today for first creation). First read `orca automations --help` to find the verb that removes or edits an automation (the paid harness in `tests/paid/harness.py` uses `automations remove`); if no verb exists, stop at the `needs-migration` report and print that the job must be removed by hand; do not invent a verb. Likewise, if Orca cannot hold two jobs with one name (read this once from that help and one list reply), stop at `needs-migration` and print the manual steps.

Settle the policy and inventory pins in this task: add the exact removal argv, and a second create template for the disabled variant of `create_args`, to `ASK_CONTROL` in `src/superclaude/cli/asks/policy.py`; change `tests/engine/test_allowlist_asks.py` so the create-template test expects the two templates (:106-108) and the refused list no longer treats the now-allowed removal argv as refused (:123) while still refusing a variant of it; add a row for each new runner call site to the `CALLS` table of `tests/engine/test_callsite_inventory.py` (:62); and read `test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` (:484) and make it true again (the harness removal argv must not become admitted by a policy the harness bypasses on purpose, so use a different argv shape or update that test's expectation, whichever the test's own text allows). The create and its check come before the removal, so no step can lose the job, and no recovery path runs `install_net`'s default creation for a job that was off.

Covers: REQ-1399004

Acceptance criteria:
- `tests/asks/test_asks.py` has tests showing: `install_net` returns `needs-migration` for a listed job with `reuseSession: false`, returns `needs-migration` with the observed value for a row with no `reuseSession` key (beside a row that carries it), with `null` and with a non-boolean value, returns `exists` for one with `reuseSession: true`, returns `exists` with the not-reported note for a reply where no row carries the key, and never calls `automations create` or any edit for an existing job.
- With `--migrate` and the fake Orca, a job with `reuseSession: false` is recreated with `--reuse-session` and its `enabled` value is not changed to true; a disabled job stays disabled; a job with no `enabled` key is not recreated and is reported.
- A failed create, and a failed check, leave the old job in place and give `failed` with the create argv; a disabled job stays disabled after a failed run and after a successful run; a second `--migrate` run after a successful one creates and removes nothing and the fake still holds one job (tests with the fake).
- Only the argv in the policy runs (the policy test and `uv run pytest tests/engine/ -v` pass), and the tests for `install_net` that existed before (`test_install_creates_the_job_once_and_is_a_no_op_when_it_exists`, `test_a_deleted_job_is_defined_again_for_the_next_run`, `test_dry_run_creates_nothing_and_a_failed_list_never_creates`, `test_a_disabled_job_is_reported_not_switched_on`) still pass, the last one in the form rewritten above and the others with their expected dict unchanged.
- The test list does not include a "two scheduled runs add no second session" test, because the schedule is Orca's and a fake cannot run it; only the argv pin and the `needs-migration` status are tested.

AC ids (source order): T12.AC1, T12.AC2, T12.AC3, T12.AC4, T12.AC5
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 085f747b0473c2704cf0580a33336c511cb3824b
Diff against the start snapshot: --- a/src/superclaude/cli/asks/net.py
+++ b/src/superclaude/cli/asks/net.py
@@ -84,18 +84,56 @@
     return next((r for r in rows if r.get("name") == NET_NAME), None)
 
 
+NOT_REPORTED_NOTE = "orca automations list does not report reuseSession, so whether the job reuses its session is not known"
+
+
+def reuse_state(rows: list[dict], job: dict) -> str:
+    """``reused``, ``not-reused``, ``unknown`` or ``not-reported`` for the listed job ``job``.
+
+    A ``reuseSession`` of true is ``reused`` and false is ``not-reused``; null or any other value is
+    ``unknown`` (never read as false). A job row with no such key is ``not-reused`` when another row of
+    the same reply carries the key, because the reply then does report the field; when no row of the
+    reply carries it, the field is ``not-reported`` and a keyless row cannot be told from a reused job.
+    """
+    if "reuseSession" in job:
+        value = job["reuseSession"]
+        if value is True:
+            return "reused"
+        return "not-reused" if value is False else "unknown"
+    if any("reuseSession" in row for row in rows):
+        return "not-reused"
+    return "not-reported"
+
+
 def install_net(runner: Runner, workspace: str, dry_run: bool = False) -> dict:
     """Create the job when it is absent. Returns ``{"status": ...}``.
 
-    ``exists`` (nothing changed), ``created``, ``would-create`` (dry run) or ``failed``. An
-    existing job that is disabled is reported (``enabled`` false), never switched on here.
+    ``exists`` (nothing changed), ``created``, ``would-create`` (dry run), ``needs-migration`` (the job
+    exists but does not reuse its session: ``enabled`` and the observed ``reuseSession`` are reported) or
+    ``failed``. An existing job is never edited, removed or switched on here; ``migrate_net`` replaces
+    one that needs migration. A reply that reports no ``reuseSession`` on any row gives ``exists`` with a
+    note saying the field is not reported.
     """
     try:
-        existing = find_net(list_automations(runner))
+        rows = list_automations(runner)
     except RuntimeError as exc:
         return {"status": "failed", "reason": str(exc)}
+    existing = find_net(rows)
     if existing is not None:
-        return {"status": "exists", "enabled": existing.get("enabled")}
+        state = reuse_state(rows, existing)
+        if state == "reused":
+            return {"status": "exists", "enabled": existing.get("enabled")}
+        if state == "not-reported":
+            return {
+                "status": "exists",
+                "enabled": existing.get("enabled"),
+                "note": NOT_REPORTED_NOTE,
+            }
+        return {
+            "status": "needs-migration",
+            "enabled": existing.get("enabled"),
+            "reuseSession": existing.get("reuseSession"),
+        }
     argv = create_args(workspace)
     if dry_run:
         return {"status": "would-create", "argv": argv}
@@ -109,6 +147,108 @@
     return {"status": "created"}
 
 
+def _failed(reason: str, **more: object) -> dict:
+    return {"status": "failed", "reason": reason, **more}
+
+
+def migrate_net(runner: Runner, workspace: str, dry_run: bool = False) -> dict:
+    """Replace the existing job, when it does not reuse its session, by one that does.
+
+    The order never loses the job: the new job is created first with the old job's ``enabled`` value (a
+    disabled job stays disabled), checked in a second list, and only then is the old job removed by its
+    recorded id. Statuses: ``up-to-date``, ``absent``, ``would-migrate`` (dry run), ``migrated``,
+    ``left-alone`` (the row has no usable ``id``, ``enabled`` or ``reuseSession``), ``duplicates`` (two
+    rows share the name: nothing is created, so a second run never makes a third) and ``failed`` (the old
+    job stays unless the removal step says otherwise; ``argv`` is the exact create command).
+    """
+    try:
+        rows = list_automations(runner)
+    except RuntimeError as exc:
+        return _failed(str(exc))
+    named = [r for r in rows if r.get("name") == NET_NAME]
+    if not named:
+        return {"status": "absent"}
+    if len(named) > 1:
+        return {"status": "duplicates", "ids": [r.get("id") for r in named]}
+    old = named[0]
+    state = reuse_state(rows, old)
+    if state == "reused":
+        return {"status": "up-to-date", "enabled": old.get("enabled")}
+    if state in ("unknown", "not-reported"):
+        why = (
+            NOT_REPORTED_NOTE
+            if state == "not-reported"
+            else f"reuseSession is {old.get('reuseSession')!r}, neither true nor false"
+        )
+        return {"status": "left-alone", "reason": why}
+    old_id, enabled = old.get("id"), old.get("enabled")
+    if not (isinstance(old_id, str) and old_id) or not isinstance(enabled, bool):
+        return {
+            "status": "left-alone",
+            "reason": "the job row has no usable id or enabled value",
+        }
+    argv = create_args(workspace, enabled=enabled)
+    if dry_run:
+        return {
+            "status": "would-migrate",
+            "old_id": old_id,
+            "enabled": enabled,
+            "argv": argv,
+        }
+    try:
+        code, out = runner(argv)
+        data = json.loads(out)
+    except (OSError, subprocess.SubprocessError, ValueError):
+        return _failed(
+            "orca automations create did not answer; the old job is intact", argv=argv
+        )
+    if code != 0 or not isinstance(data, dict) or data.get("ok") is not True:
+        return _failed(
+            "orca automations create was refused; the old job is intact", argv=argv
+        )
+    try:
+        after = list_automations(runner)
+    except RuntimeError as exc:
+        return _failed(
+            f"{exc}; the new job could not be checked, the old job is intact", argv=argv
+        )
+    fresh = [r for r in after if r.get("name") == NET_NAME and r.get("id") != old_id]
+    if (
+        len(fresh) != 1
+        or not isinstance(fresh[0].get("id"), str)
+        or reuse_state(after, fresh[0]) != "reused"
+        or fresh[0].get("enabled") is not enabled
+    ):
+        return _failed(
+            "the new job did not check out; the old job is intact",
+            argv=argv,
+            new_ids=[r.get("id") for r in fresh],
+        )
+    new_id = fresh[0]["id"]
+    try:
+        removed, _ = runner(["automations", "remove", old_id])
+    except (OSError, subprocess.SubprocessError):
+        removed = 1
+    try:
+        left = [
+            r.get("id") for r in list_automations(runner) if r.get("name") == NET_NAME
+        ]
+    except RuntimeError:
+        left = [old_id, new_id]
+    if removed != 0 or old_id in left or new_id not in left:
+        return _failed(
+            "the new job exists but the old job could not be removed; remove it by hand",
+            old_id=old_id,
+            new_id=new_id,
+        )
+    return {
+        "status": "migrated",
+        "old_id": old_id,
+        "new_id": new_id,
+        "enabled": enabled,
+    }
+
+
 def net_status(runner: Runner, last_scan: datetime | None, now: datetime) -> dict:
     """Whether the job exists and is enabled, and whether the last complete scan is recent."""
     out: dict = {

--- a/src/superclaude/cli/asks/policy.py
+++ b/src/superclaude/cli/asks/policy.py
@@ -24,11 +24,18 @@
 ASK_READ_ORCA = Policy((("orchestration", "run-list", "--json"),))
 ASK_READ_GIT = Policy((("remote", "get-url", "origin"),))  # the arguments after ``git``
 
-# Control plane: the two ``automations`` calls of ``net``. The create shape is built from
-# ``net.create_args`` so the two cannot drift; the workspace is one token that is not a flag.
+# Control plane: the ``automations`` calls of ``net``. The two create shapes (job on, job off) are
+# built from ``net.create_args`` so they cannot drift; the workspace is one token that is not a
+# flag. The removal of ``net.migrate_net`` names one automation id and carries no ``--json``, so
+# it is not the argv of the paid harness's own removal (which adds ``--json`` and uses no policy).
 ASK_CONTROL = Policy(
-    (("automations", "list", "--json"), tuple(net.create_args("<workspace>"))),
-    {"<workspace>": r"[^-].*"},
+    (
+        ("automations", "list", "--json"),
+        tuple(net.create_args("<workspace>")),
+        tuple(net.create_args("<workspace>", enabled=False)),
+        ("automations", "remove", "<id>"),
+    ),
+    {"<workspace>": r"[^-].*", "<id>": r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}"},
 )
 
 # Send: ``relay.orca_send``. Subject and body are free text (newlines allowed); the target is one Run.

--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -139,11 +139,27 @@
     help="The coordinator's worktree selector, e.g. path:/x.",
 )
 @click.option("--dry-run", is_flag=True, help="Print the Orca command; create nothing.")
-def install_net_command(workspace: str, dry_run: bool) -> None:
-    """Create the recurring Orca automation when it is absent. Needs the owner's go in chat first."""
-    result = net.install_net(control_runner, workspace, dry_run)
+@click.option(
+    "--migrate",
+    is_flag=True,
+    help="Replace an existing job that still starts a fresh session per run by one that reuses "
+    "its session: create the new job (same enabled value), check it, then remove the old one by its id. "
+    "Needs the owner's go in chat first.",
+)
+def install_net_command(workspace: str, dry_run: bool, migrate: bool) -> None:
+    """Create the recurring Orca automation when it is absent. Needs the owner's go in chat first.
+
+    An existing job that does not reuse its session is reported as `needs-migration`; it is never
+    edited here. `--migrate` replaces it (see that option).
+    """
+    if migrate:
+        result = net.migrate_net(control_runner, workspace, dry_run)
+        bad = result["status"] in ("failed", "duplicates")
+    else:
+        result = net.install_net(control_runner, workspace, dry_run)
+        bad = result["status"] == "failed"
     click.echo(json.dumps(result, indent=1))
-    sys.exit(0 if result["status"] != "failed" else 1)
+    sys.exit(1 if bad else 0)
 
 
 @asks_group.command("net-status")

--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -538,24 +538,59 @@
 class FakeOrca:
     """An Orca whose automation list a test can change between calls."""
 
-    def __init__(self, rows):
+    def __init__(
+        self,
+        rows,
+        fail_create=False,
+        hide_new=False,
+        fail_remove=False,
+        no_listed_reuse=False,
+    ):
         self.rows = rows
         self.calls: list[list[str]] = []
+        self.fail_create, self.hide_new = fail_create, hide_new
+        self.fail_remove, self.no_listed_reuse = fail_remove, no_listed_reuse
+        self.serial = 0
 
     def __call__(self, args):
         self.calls.append(args)
         if args[:2] == ["automations", "list"]:
-            return 0, json.dumps(
-                {"ok": True, "result": {"automations": list(self.rows)}}
-            )
+            rows = list(self.rows)
+            if self.no_listed_reuse:
+                rows = [
+                    {k: v for k, v in r.items() if k != "reuseSession"} for r in rows
+                ]
+            return 0, json.dumps({"ok": True, "result": {"automations": rows}})
         if args[:2] == ["automations", "create"]:
-            self.rows.append({"name": args[args.index("--name") + 1], "enabled": True})
+            if self.fail_create:
+                return 1, ""
+            self.serial += 1
+            if not self.hide_new:
+                self.rows.append(
+                    {
+                        "id": f"auto_new{self.serial}",
+                        "name": args[args.index("--name") + 1],
+                        "enabled": "--disabled" not in args,
+                        "reuseSession": "--reuse-session" in args,
+                    }
+                )
+            return 0, json.dumps({"ok": True, "result": {}})
+        if args[:2] == ["automations", "remove"]:
+            if self.fail_remove:
+                return 1, ""
+            self.rows[:] = [r for r in self.rows if r.get("id") != args[2]]
             return 0, json.dumps({"ok": True, "result": {}})
         return 1, ""
 
     def creates(self):
         return [c for c in self.calls if c[:2] == ["automations", "create"]]
 
+    def removes(self):
+        return [c for c in self.calls if c[:2] == ["automations", "remove"]]
+
+    def edits(self):
+        return [c for c in self.calls if c[:2] == ["automations", "edit"]]
+
 
 def test_install_creates_the_job_once_and_is_a_no_op_when_it_exists():
     orca = FakeOrca([])
@@ -608,11 +643,208 @@
 
 
 def test_a_disabled_job_is_reported_not_switched_on():
-    orca = FakeOrca([{"name": net.NET_NAME, "enabled": False}])
+    orca = FakeOrca([{"name": net.NET_NAME, "enabled": False, "reuseSession": True}])
     assert net.install_net(orca, "path:/x") == {"status": "exists", "enabled": False}
+    assert orca.creates() == [] and orca.edits() == []
+    # a keyless row beside a row that does carry the key is a job that does not reuse its session
+    orca = FakeOrca(
+        [
+            {"id": "a", "name": net.NET_NAME, "enabled": False},
+            {"id": "b", "name": "other", "enabled": True, "reuseSession": True},
+        ]
+    )
+    assert net.install_net(orca, "path:/x") == {
+        "status": "needs-migration",
+        "enabled": False,
+        "reuseSession": None,
+    }
+    assert orca.creates() == [] and orca.edits() == [] and orca.removes() == []
+
+
+JOB = {"id": "auto_old", "name": net.NET_NAME, "enabled": False, "reuseSession": False}
+
+
+def old_job(**over):
+    return {**JOB, **over}
+
+
+def test_install_net_reports_needs_migration_and_changes_nothing():
+    for row, seen in (
+        (old_job(), False),  # reuseSession false
+        (old_job(reuseSession=None), None),  # null is unknown, not false
+        (old_job(reuseSession="no"), "no"),  # a non-boolean is unknown too
+    ):
+        orca = FakeOrca([row])
+        assert net.install_net(orca, "path:/x") == {
+            "status": "needs-migration",
+            "enabled": False,
+            "reuseSession": seen,
+        }
+        assert orca.creates() == [] and orca.removes() == [] and orca.edits() == []
+
+
+def test_install_net_exists_when_the_job_reuses_its_session_and_notes_an_unreported_field():
+    assert net.install_net(
+        FakeOrca([old_job(reuseSession=True, enabled=True)]), "p:/x"
+    ) == {
+        "status": "exists",
+        "enabled": True,
+    }
+    unreported = FakeOrca([{"id": "a", "name": net.NET_NAME, "enabled": True}])
+    got = net.install_net(unreported, "path:/x")
+    assert got["status"] == "exists" and got["enabled"] is True
+    assert "not report" in got["note"]
+    assert unreported.creates() == []
+
+
+# --- install-net --migrate --------------------------------------------------------------------
+
+
+def names(orca):
+    return [r for r in orca.rows if r.get("name") == net.NET_NAME]
+
+
+def test_migrate_recreates_the_job_with_reuse_and_keeps_a_disabled_job_disabled():
+    orca = FakeOrca([old_job(enabled=False)])
+    out = net.migrate_net(orca, "path:/x")
+    assert (
+        out["status"] == "migrated"
+        and out["old_id"] == "auto_old"
+        and out["enabled"] is False
+    )
+    [create] = orca.creates()
+    assert (
+        "--reuse-session" in create
+        and "--disabled" in create
+        and "--enabled" not in create
+    )
+    assert [r["id"] for r in names(orca)] == [out["new_id"]]
+    assert names(orca)[0]["enabled"] is False and names(orca)[0]["reuseSession"] is True
+    assert orca.removes() == [["automations", "remove", "auto_old"]]
+    # the create and its check come before the removal
+    verbs = [c[1] for c in orca.calls]
+    assert verbs.index("create") < verbs.index("remove")
+    assert verbs[verbs.index("create") + 1] == "list"
+
+
+def test_migrate_keeps_an_enabled_job_enabled_and_never_edits():
+    orca = FakeOrca([old_job(enabled=True)])
+    assert net.migrate_net(orca, "path:/x")["status"] == "migrated"
+    assert "--enabled" in orca.creates()[0] and "--disabled" not in orca.creates()[0]
+    assert orca.edits() == []
+
+
+def test_migrate_treats_a_keyless_job_beside_a_keyed_one_as_not_reused():
+    orca = FakeOrca(
+        [
+            {"id": "auto_old", "name": net.NET_NAME, "enabled": False},
+            {"id": "x", "name": "other", "enabled": True, "reuseSession": True},
+        ]
+    )
+    assert net.migrate_net(orca, "path:/x")["status"] == "migrated"
+    assert [r["id"] for r in orca.rows if r["name"] == net.NET_NAME] == ["auto_new1"]
+
+
+def test_migrate_leaves_a_job_with_no_enabled_or_id_or_a_null_reuse_alone():
+    for row in (
+        {"id": "a", "name": net.NET_NAME, "reuseSession": False},  # no enabled key
+        {"name": net.NET_NAME, "enabled": True, "reuseSession": False},  # no id
+        old_job(reuseSession=None),
+        old_job(reuseSession="no"),
+    ):
+        orca = FakeOrca([row])
+        out = net.migrate_net(orca, "path:/x")
+        assert out["status"] == "left-alone", out
+        assert orca.creates() == [] and orca.removes() == []
+
+
+def test_migrate_with_a_reply_that_reports_no_reuse_field_leaves_the_job_alone():
+    orca = FakeOrca([old_job(reuseSession=False)], no_listed_reuse=True)
+    out = net.migrate_net(orca, "path:/x")
+    assert out["status"] == "left-alone" and "not report" in out["reason"]
     assert orca.creates() == []
 
 
+def test_a_failed_create_leaves_the_old_job_and_reports_the_argv():
+    orca = FakeOrca([old_job()], fail_create=True)
+    out = net.migrate_net(orca, "path:/x")
+    assert out["status"] == "failed" and out["argv"] == net.create_args(
+        "path:/x", enabled=False
+    )
+    assert [r["id"] for r in names(orca)] == ["auto_old"] and orca.removes() == []
+
+
+def test_a_failed_check_leaves_the_old_job_and_removes_nothing():
+    orca = FakeOrca(
+        [old_job()], hide_new=True
+    )  # the create is accepted but no new row shows
+    out = net.migrate_net(orca, "path:/x")
+    assert out["status"] == "failed" and out["argv"][:2] == ["automations", "create"]
+    assert [r["id"] for r in names(orca)] == ["auto_old"] and orca.removes() == []
+
+
+def test_a_failed_removal_reports_both_ids_and_keeps_a_disabled_job_disabled():
+    orca = FakeOrca([old_job()], fail_remove=True)
+    out = net.migrate_net(orca, "path:/x")
+    assert (
+        out["status"] == "failed"
+        and out["old_id"] == "auto_old"
+        and out["new_id"] == "auto_new1"
+    )
+    assert all(r["enabled"] is False for r in names(orca))
+    # a second run finds two jobs under the name, creates nothing and names them
+    again = net.migrate_net(orca, "path:/x")
+    assert again == {"status": "duplicates", "ids": ["auto_old", "auto_new1"]}
+    assert len(orca.creates()) == 1
+
+
+def test_a_second_migrate_after_a_successful_one_creates_and_removes_nothing():
+    orca = FakeOrca([old_job()])
+    assert net.migrate_net(orca, "path:/x")["status"] == "migrated"
+    creates, removes = len(orca.creates()), len(orca.removes())
+    again = net.migrate_net(orca, "path:/x")
+    assert again["status"] == "up-to-date"
+    assert (len(orca.creates()), len(orca.removes())) == (creates, removes)
+    assert len(names(orca)) == 1
+
+
+def test_migrate_dry_run_creates_and_removes_nothing_and_a_missing_job_is_absent():
+    orca = FakeOrca([old_job(enabled=True)])
+    out = net.migrate_net(orca, "path:/x", dry_run=True)
+    assert out["status"] == "would-migrate" and out["argv"] == net.create_args(
+        "path:/x"
+    )
+    assert orca.creates() == [] and orca.removes() == []
+    assert net.migrate_net(FakeOrca([]), "path:/x") == {"status": "absent"}
+    assert net.migrate_net(lambda a: (1, "not json"), "path:/x")["status"] == "failed"
+
+
+def test_the_migrate_command_runs_through_the_control_policy(monkeypatch):
+    orca = FakeOrca([old_job(enabled=True)])
+    monkeypatch.setattr(commands, "control_runner", orca)
+    result = CliRunner().invoke(
+        commands.asks_group, ["install-net", "--workspace", "path:/x", "--migrate"]
+    )
+    assert result.exit_code == 0, result.output
+    assert json.loads(result.output)["status"] == "migrated"
+    help_text = (
+        CliRunner().invoke(commands.asks_group, ["install-net", "--help"]).output
+    )
+    assert "--migrate" in help_text and "owner's go" in help_text
+
+
+def test_the_migrate_command_exits_1_for_a_failed_or_duplicate_result(monkeypatch):
+    for orca, status in (
+        (FakeOrca([old_job()], fail_create=True), "failed"),
+        (FakeOrca([old_job(), old_job(id="auto_2")]), "duplicates"),
+    ):
+        monkeypatch.setattr(commands, "control_runner", orca)
+        result = CliRunner().invoke(
+            commands.asks_group, ["install-net", "--workspace", "path:/x", "--migrate"]
+        )
+        assert result.exit_code == 1 and json.loads(result.output)["status"] == status
+
+
 def test_net_status_reports_a_missing_job_and_a_lapsed_scan():
     status = net.net_status(FakeOrca([]), NOW - timedelta(minutes=20), NOW)
     assert (status["installed"], status["lapsed"]) == (False, True)

--- a/tests/engine/test_allowlist_asks.py
+++ b/tests/engine/test_allowlist_asks.py
@@ -105,8 +105,42 @@
 
 def test_the_create_template_is_built_from_net_create_args():
     created = [t for t in CONTROL.templates if t[1] == "create"]
-    assert created == [tuple(net.create_args("<workspace>"))]
-    assert "--reuse-session" in created[0] and "--fresh-session" not in created[0]
+    assert created == [
+        tuple(net.create_args("<workspace>")),  # the job on
+        tuple(net.create_args("<workspace>", enabled=False)),  # the job off
+    ]
+    assert all("--reuse-session" in t and "--fresh-session" not in t for t in created)
+    assert "--enabled" in created[0] and "--disabled" in created[1]
+
+
+@pytest.mark.parametrize(
+    "argv",
+    [
+        net.create_args("id:abc", enabled=False),
+        ["automations", "remove", "auto_1"],
+        ["automations", "remove", "0b7e-41"],
+    ],
+)
+def test_the_control_policy_accepts_the_disabled_create_and_the_removal_by_id(argv):
+    check(CONTROL, argv)
+
+
+@pytest.mark.parametrize(
+    "argv",
+    [
+        ["automations", "remove", "auto_1", "--json"],  # the harness's own shape
+        ["automations", "remove", "--id", "auto_1"],
+        ["automations", "remove", "-rf"],  # an id that is a flag
+        ["automations", "remove", ""],
+        ["automations", "remove"],
+        ["automations", "remove", "a b"],
+        ["automations", "remove", "auto_1", "auto_2"],
+        ["automations", "edit", "auto_1", "--enabled"],
+    ],
+)
+def test_a_variant_of_the_removal_or_an_edit_is_refused(argv):
+    with pytest.raises(ArgvRejected):
+        check(CONTROL, argv)
 
 
 def test_the_old_fresh_session_create_is_refused():

--- a/tests/engine/test_callsite_inventory.py
+++ b/tests/engine/test_callsite_inventory.py
@@ -62,6 +62,12 @@
 CALLS = {
     ("asks/net.py", "list_automations", "runner", 1): "control",
     ("asks/net.py", "install_net", "runner", 1): "control",
+    (
+        "asks/net.py",
+        "migrate_net",
+        "runner",
+        2,
+    ): "control",  # the create and the removal
     ("asks/relay.py", "discover_project_run", "read_runner", 1): "read",
     ("asks/relay.py", "orca_send", "send_runner", 1): "send",
     ("asks/relay.py", "origin_repo_name", "subprocess.run", 1): "git",
@@ -347,6 +353,41 @@
         check(CONTROL, argv)
 
 
+def test_the_migration_calls_fit_the_control_policy():
+    rows = [
+        {
+            "id": "auto_old",
+            "name": net.NET_NAME,
+            "enabled": False,
+            "reuseSession": False,
+        }
+    ]
+
+    def reply(argv):
+        if argv[1] == "create":
+            rows.append(
+                {
+                    "id": "auto_new",
+                    "name": net.NET_NAME,
+                    "enabled": "--disabled" not in argv,
+                    "reuseSession": True,
+                }
+            )
+        if argv[1] == "remove":
+            rows[:] = [r for r in rows if r["id"] != argv[2]]
+        return {"ok": True, "result": {"automations": list(rows)}}
+
+    seen, runner = recorder(reply)
+
+    assert net.migrate_net(runner, "path:/x/coordinator")["status"] == "migrated"
+
+    assert [a[1] for a in seen] == ["list", "create", "list", "remove", "list"]
+    for argv in seen:
+        check(CONTROL, argv)
+    assert seen[1] == net.create_args("path:/x/coordinator", enabled=False)
+    assert seen[3] == ["automations", "remove", "auto_old"]
+
+
 def test_the_run_ledger_calls_fit_the_run_ledger_policy():
     def reply(argv):
         verb = argv[1] if argv[0] == "orchestration" else "worktree"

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
