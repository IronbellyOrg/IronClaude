0630bf0c578d109e9b6e73020155bea587494d09
Review one task for spec compliance.

Task brief: ## Task 5: Add the `approvers` step to the first run

Depends on: Task 3

Implement `./source.md` section 3.5 in `first_run.py`: after the `roster_report` lines and before the trigger label step, fail when those lines hold `warning: no_approver_evidence`. Add `"approvers"` to `first_run.STEPS` after `"config"`.

Covers: REQ-1715002

Acceptance criteria:
- T5.AC1: A refused role list (403) or a timeout on a roles-only config fails the step `approvers` with reason `approvers_unreadable`, and so does a rate-limited read; the config stays `enabled: false` and no trigger label is created.
- T5.AC2: An empty role list, a role list holding only the launch account with `approval_launch_account_allowed` false, and a local list holding only excluded ids each fail the step with reason `no_approver_evidence`. The launch-account case needs `owner_account_id` in the config, which generated configs always hold.
- T5.AC3: The step passes when the launch account is the only admin and the opt-out is not set, and when a local list has a usable id although the role read fails.
- T5.AC4: `dispatch.run_sweep` retries a failed `approvers` step hourly like the other later steps, not on every sweep as it does for `config`.
- T5.AC5: A config that is already enabled still runs no first run.
- T5.AC6: `test_first_run.py:192-196` lists an account other than the launch account (its only listed id today is the launch account, which is dropped), and the rule is not weakened to keep it green.
- T5.AC7: `uv run pytest tests/issue_watch` passes; the step lists asserted in `test_first_run.py` include `approvers`.
- T5.AC8: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 0630bf0c578d109e9b6e73020155bea587494d09
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/first_run.py b/src/superclaude/cli/issue_watch/first_run.py
index d00b435db..122a6e708 100644
--- a/src/superclaude/cli/issue_watch/first_run.py
+++ b/src/superclaude/cli/issue_watch/first_run.py
@@ -5,12 +5,14 @@ fixed list of checks all pass, in this order:
 
 1. ``config``: the platform, ``cycle.load_config`` and ``cycle.validate_setup`` (the logic of
    ``check-config``);
-2. ``label``: the trigger label exists on the repository (created through ``repo_init``);
-3. ``init_state``: the state directory and store exist (a store that already exists is kept, never
+2. ``approvers``: the approver lines of ``cycle.roster_report`` do not say that nobody can
+   approve (``no_approver_evidence``);
+3. ``label``: the trigger label exists on the repository (created through ``repo_init``);
+4. ``init_state``: the state directory and store exist (a store that already exists is kept, never
    re-initialised);
-4. ``dry_run``: one dry-run cycle exits 0 (the logic of ``once --dry-run``);
-5. ``lock``: while the store lock is held, a second cycle ends with exit 75;
-6. ``restart``: the state document reloads, a second dry-run exits 0, and ``dispatch.json`` is
+5. ``dry_run``: one dry-run cycle exits 0 (the logic of ``once --dry-run``);
+6. ``lock``: while the store lock is held, a second cycle ends with exit 75;
+7. ``restart``: the state document reloads, a second dry-run exits 0, and ``dispatch.json`` is
    byte-for-byte what it was before the first dry-run.
 
 When every step passes the config is rewritten with ``enabled: true`` (an atomic replace that
@@ -44,7 +46,15 @@ REPORT_FILE = "first-run.txt"
 _FAILED_HEAD = re.compile(r"first-run: failed ([a-z_]+):")
 LOCK_HELD_EXIT = 75
 
-STEPS = ("config", "label", "init_state", "dry_run", "lock", "restart")
+STEPS = (
+    "config",
+    "approvers",
+    "label",
+    "init_state",
+    "dry_run",
+    "lock",
+    "restart",
+)
 
 
 @dataclass(frozen=True)
@@ -256,7 +266,16 @@ def first_run(
         )
     )
 
-    # 2. the trigger label (created when missing) and the Approved field (reported only)
+    # 2. approvers: a watcher nobody can approve for is never switched on
+    if "warning: no_approver_evidence" in lines:
+        unread = "warning: approver_roles_on_unreadable" in lines
+        reason = "approvers_unreadable" if unread else "no_approver_evidence"
+        step = Step("approvers", False, reason)
+        steps.append(step)
+        return done(step)
+    steps.append(Step("approvers", True))
+
+    # 3. the trigger label (created when missing) and the Approved field (reported only)
     # the config's own trigger label is the one the cycle reads, whatever the default is now
     own = replace(defaults, trigger_label=config.trigger_label)
     label = repo_init.ensure_trigger_label(config.repo, own, runner)
@@ -271,7 +290,7 @@ def first_run(
         return done(step)
     steps.append(Step("label", True, label))
 
-    # 3. the state directory and store; an existing store is kept, never re-initialised
+    # 4. the state directory and store; an existing store is kept, never re-initialised
     try:
         record.init_state(config.state_dir, now())
         steps.append(Step("init_state", True, "created"))
diff --git a/tests/issue_watch/test_dispatch.py b/tests/issue_watch/test_dispatch.py
index ea25268fb..6fa0904dc 100644
--- a/tests/issue_watch/test_dispatch.py
+++ b/tests/issue_watch/test_dispatch.py
@@ -796,7 +796,7 @@ def test_a_dry_run_sweep_makes_no_retry_and_changes_no_file(world, monkeypatch)
     assert (path.read_bytes(), report.read_bytes(), report.stat().st_mtime) == before
 
 
-@pytest.mark.parametrize("step", ["label", "dry_run", "restart"])
+@pytest.mark.parametrize("step", ["approvers", "label", "dry_run", "restart"])
 def test_a_failure_past_the_config_step_waits_an_hour_before_the_retry(
     world, monkeypatch, step
 ) -> None:
diff --git a/tests/issue_watch/test_first_run.py b/tests/issue_watch/test_first_run.py
index d5e1b551f..8716ce328 100644
--- a/tests/issue_watch/test_first_run.py
+++ b/tests/issue_watch/test_first_run.py
@@ -77,6 +77,7 @@ def _config(tmp_path: Path, *, approvers=(11, 22), worktree=True, **extra) -> Pa
     }
     if "approvers_source" in raw:  # source mode: exactly one of the two keys
         del raw["approvers_file"]
+    raw = {k: v for k, v in raw.items() if v is not None}  # None drops a key
     path = tmp_path / "cfg" / "IronClaude.json"
     path.write_text(json.dumps(raw))
     path.chmod(0o600)
@@ -191,6 +192,7 @@ SOURCE = {
 
 def test_a_source_mode_first_run_passes_step_one_with_a_good_list(tmp_path) -> None:
     h = Harness(tmp_path, approvers_source=SOURCE)
+    h.world.approvers_text = "11\n"  # an account other than the launch account
     out = h.run()
     assert out.status == "enabled" and out.enabled and h.enabled()
     assert [(s.name, s.ok) for s in out.steps] == [(n, True) for n in first_run.STEPS]
@@ -641,3 +643,93 @@ def test_failed_step_takes_the_newer_of_the_two_report_locations(tmp_path) -> No
     os.utime(old, (3_000_000, 3_000_000))
     found = first_run.failed_step(h.path)
     assert found is not None and found[0] == "config"
+
+
+# -- the approvers step: nobody can approve, nothing is switched on (issue 1715) ----
+
+
+def _role_lists(h: Harness, *, maintain=(), admin=(), reply=None) -> None:
+    for permission, ids in (("maintain", maintain), ("admin", admin)):
+        argv = tuple(github.argv_role_holders(REPO, permission, 1))
+        rows = [
+            {
+                "login": f"user-{i}",
+                "id": i,
+                "type": "User",
+                "role_name": permission,
+                "permissions": {"admin": permission == "admin", "maintain": True},
+            }
+            for i in ids
+        ]
+        h.world.runner.script[argv] = reply or role_reply(
+            rows, ["Content-Type: application/json"], argv=argv
+        )
+
+
+def _assert_stopped_at_approvers(h: Harness, out, reason: str) -> None:
+    assert out.status == "failed" and not h.enabled()
+    assert [(s.name, s.ok, s.reason) for s in out.steps] == [
+        ("config", True, "ok"),
+        ("approvers", False, reason),
+    ]
+    assert h.report.read_text().startswith(f"first-run: failed approvers: {reason}")
+    assert h.router.created == []  # no trigger label
+    assert first_run.failed_step(h.path)[0] == "approvers"
+
+
+def _roles_only(tmp_path, **extra) -> Harness:
+    return Harness(tmp_path, approvers_file=None, approver_roles="on", **extra)
+
+
+@pytest.mark.parametrize(
+    "reply",
+    [
+        result(returncode=1, stderr="gh: Must have push access (HTTP 403)"),
+        result(timed_out=True),
+        role_reply(
+            {"message": "API rate limit exceeded"},
+            ["Retry-After: 120"],
+            status="HTTP/2.0 403 Forbidden",
+            returncode=1,
+            stderr="gh: API rate limit exceeded (HTTP 403)",
+        ),
+    ],
+    ids=["403", "timeout", "rate_limited"],
+)
+def test_an_unreadable_role_list_fails_the_approvers_step(tmp_path, reply) -> None:
+    h = _roles_only(tmp_path)
+    _role_lists(h, reply=reply)
+    _assert_stopped_at_approvers(h, h.run(), "approvers_unreadable")
+
+
+@pytest.mark.parametrize(
+    ("extra", "admin"),
+    [({}, ()), ({"approval_launch_account_allowed": False}, (LAUNCH_ID,))],
+    ids=["empty_list", "launch_account_opted_out"],
+)
+def test_nobody_who_can_approve_fails_the_approvers_step(
+    tmp_path, extra, admin
+) -> None:
+    h = _roles_only(tmp_path, **extra)
+    _role_lists(h, admin=admin)
+    _assert_stopped_at_approvers(h, h.run(), "no_approver_evidence")
+
+
+def test_a_list_of_excluded_ids_only_fails_the_approvers_step(tmp_path) -> None:
+    h = Harness(tmp_path, approval_excluded_ids=[11, 22])
+    _assert_stopped_at_approvers(h, h.run(), "no_approver_evidence")
+
+
+def test_the_launch_account_as_only_admin_passes_the_approvers_step(tmp_path) -> None:
+    h = _roles_only(tmp_path)
+    _role_lists(h, admin=(LAUNCH_ID,))
+    out = h.run()
+    assert out.status == "enabled" and h.enabled()
+    assert [s.name for s in out.steps] == list(first_run.STEPS)
+
+
+def test_a_usable_local_id_passes_though_the_role_read_fails(tmp_path) -> None:
+    h = Harness(tmp_path, approver_roles="on")
+    _role_lists(h, reply=result(returncode=1, stderr="boom"))
+    out = h.run()
+    assert out.status == "enabled" and h.enabled()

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
F1.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
