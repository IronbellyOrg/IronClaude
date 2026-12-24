4518944aa2669b7de68e62fb51d40df8aedea8d3
Review one task for spec compliance.

Task brief: ## Task 3: Report roles-only approvers and warn when nobody can approve

Depends on: Task 2

Implement `./source.md` section 3.3 in `roster_report` and `_roster_read_lines` of `cycle.py`. These lines are printed by `check-config` (`cli.py`) and copied into `first-run.txt` by `first_run.py`.

Covers: REQ-1715002

Acceptance criteria:
- T3.AC1: On a roles-only config the first line is `approvers: maintain and admin role holders only` in place of the `static_ids` line, and the two lines about listed ids without a role are not printed. Configs with a list print what they print today, except the warning change below.
- T3.AC2: `warning: no_approver_evidence` is printed when `predicates.verdict` allows none of the listed ids and role holders together, judged with the config's own roles setting (not the forced-on copy that `check-config --roles` uses), also when no role read is made. A local list holding only ids from `approval_excluded_ids` with roles off gives the warning.
- T3.AC3: A local list with a usable id gives no such warning when the role read fails.
- T3.AC4: On a roles-only config, `warning: approver_is_launch_account (role)` is printed when the role list is readable, `owner_account_id` is set and that account can approve by role; it is not printed when the account is excluded, when `approval_launch_account_allowed` is false, or when it holds only write.
- T3.AC5: `uv run pytest tests/issue_watch` passes, with new tests in `test_cycle.py` or `test_cli.py` for each case above.
- T3.AC6: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 4518944aa2669b7de68e62fb51d40df8aedea8d3
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index c063dc230..a9b3910d2 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -722,7 +722,9 @@ def roster_report(
         "approvers_source" if config.approvers_source is not None else "approvers_file"
     )
     lines = [
-        f"{where} static_ids: {len(static_ids)}",
+        "approvers: maintain and admin role holders only"
+        if config.roles_only
+        else f"{where} static_ids: {len(static_ids)}",
         f"approver_roles: {'on' if roles_on else 'off'}",
     ]
     if owner is None:
@@ -738,9 +740,30 @@ def roster_report(
         lines.extend(
             _roster_read_lines(config, static_ids, runner, timeout_for, clock, warnings)
         )
+    else:
+        policy = approver_policy(config, static_ids, launch_ids=_owner_ids(config))
+        if not _anyone_approves(
+            config, predicates.ApproverSnapshot(policy), static_ids
+        ):
+            warnings.append("warning: no_approver_evidence")
     return lines + warnings
 
 
+def _owner_ids(config: Config) -> frozenset[int]:
+    """The launch account named by the config, as a set."""
+    owner = config.owner_account_id
+    return frozenset() if owner is None else frozenset({owner})
+
+
+def _anyone_approves(
+    config: Config, snap: predicates.ApproverSnapshot, ids: frozenset[int]
+) -> bool:
+    """True when one of ``ids`` may approve under the config's own roles setting."""
+    rule = "on" if config.approver_roles else "off"
+    own = replace(snap, policy=replace(snap.policy, role_rule=rule))
+    return any(predicates.verdict(own, i).allowed for i in ids)
+
+
 def _roster_read_lines(
     config: Config,
     static_ids: frozenset[int],
@@ -752,9 +775,9 @@ def _roster_read_lines(
     """The lines of one role read; appends its warnings to ``warnings``."""
     clock = clock or SystemClock()
     owner = config.owner_account_id
-    launch_ids = frozenset() if owner is None else frozenset({owner})
     policy = replace(
-        approver_policy(config, static_ids, launch_ids=launch_ids), role_rule="on"
+        approver_policy(config, static_ids, launch_ids=_owner_ids(config)),
+        role_rule="on",
     )
     snap = github.approver_snapshot(
         policy,
@@ -768,9 +791,10 @@ def _roster_read_lines(
     lines: list[str] = []
     if readable:
         lines.append(f"approver_roles_read: readable ({len(holders)} holders)")
-        missing = sorted(i for i in static_ids if i not in holders)
-        lines.append(f"approvers_file_ids_without_role: {len(missing)}")
-        lines.extend(f"approvers_file_id_without_role: {i}" for i in missing)
+        if not config.roles_only:
+            missing = sorted(i for i in static_ids if i not in holders)
+            lines.append(f"approvers_file_ids_without_role: {len(missing)}")
+            lines.extend(f"approvers_file_id_without_role: {i}" for i in missing)
         # Gains and losses come from the one membership function: the same role
         # ids judged once with the rule off and once with it on.
         off = replace(snap, policy=replace(policy, role_rule="off"))
@@ -792,14 +816,20 @@ def _roster_read_lines(
             lines.append("approver_roles_read: token cannot list")
         else:
             lines.append(f"approver_roles_read: unreadable ({kind})")
-        lines.append(f"approvers_file_ids_without_role: unknown ({kind})")
+        if not config.roles_only:
+            lines.append(f"approvers_file_ids_without_role: unknown ({kind})")
         lines.append(f"transition: incomplete ({kind})")
-    if not static_ids and (
-        not readable or not any(predicates.verdict(snap, i).allowed for i in holders)
-    ):
+    if not _anyone_approves(config, snap, static_ids | holders):
         warnings.append("warning: no_approver_evidence")
     if config.approver_roles and not readable:
         warnings.append("warning: approver_roles_on_unreadable")
+    if (
+        config.roles_only
+        and readable
+        and owner is not None
+        and predicates.verdict(snap, owner).allowed
+    ):
+        warnings.append("warning: approver_is_launch_account (role)")
     return lines
 
 
@@ -1241,32 +1271,49 @@ class _Cycle:
             raise _Stop("origin_mismatch")
         self._load_source_approvers()
         # One role read per cycle, in memory only. A failed read leaves a snapshot
-        # that denies a role-only actor; it never stops the cycle (FR-018).
+        # that denies a role-only actor; with a list the cycle goes on (FR-018), and
+        # a roles-only config stops after the sweep (issue 1715).
         launch_ids = frozenset(
             i for i in (self.account_id, self.deps.config.owner_account_id) if i
         )
         policy = approver_policy(
             self.deps.config, self.approvers, launch_ids=launch_ids
         )
+        capture = _LastResult(self.deps.runner)
         self.snapshot = github.approver_snapshot(
             policy,
-            self.deps.runner,
+            capture,
             github.bounded_timeout_for(
                 self._tf_shared, self.now, github.ROLE_READ_TOTAL_S
             ),
             now=self.now(),
         )
         snap = self.snapshot
+        stop: str | None = None
+        wait: datetime | None = None
         if snap.policy.role_rule == "on" and snap.role_state in (
             "unreadable",
             "rate_limited",
         ):
+            wait_s = snap.wait_s if snap.role_state == "rate_limited" else None
+            if self.deps.config.roles_only:
+                # no list to fall back on: nobody could be approved
+                stop = "approvers_unreadable"
+                if snap.role_state == "rate_limited" and capture.last is not None:
+                    now = self.now()
+                    wait, stop = github.rate_limit_wait(capture.last, now)
+                    wait_s = int((wait - now).total_seconds())
             self._warn(
                 github.ROLE_UNREADABLE_REASON,
                 role_read_kind=snap.role_read_kind,
-                wait_s=snap.wait_s if snap.role_state == "rate_limited" else None,
+                wait_s=wait_s,
             )
         self._sweep()
+        if stop is not None:
+            if wait is not None:
+                assert self.doc is not None
+                self._set(record.set_next_permitted(self.doc, wait))
+            raise _Stop(stop)
         issues = self._discover()
         by_number = {i.number: i for i in issues}
         if self.dry_run:
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index d80e95497..0eb927c83 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -3247,3 +3247,143 @@ def test_check_config_on_a_roles_only_config(
     note = "note: approvers_source ignored (retired IronClaude list)"
     assert (note in result.output.splitlines()) is (source is not _DROP)
     assert not [a for a, _ in runner.calls if any("object(expr" in x for x in a)]
+
+
+# --- the approver lines of check-config without a list (issue 1715) ----------------
+
+
+def _roles_only_lines(
+    tmp_path, config, config_file, monkeypatch, *, holders=(), failure=None, **keys
+) -> list[str]:
+    write_config(config_file, config, approvers_file=_DROP, approver_roles="on", **keys)
+    _roles_runner(monkeypatch, holders=holders, failure=failure)
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    return result.output.splitlines()
+
+
+def test_roles_only_lines_say_who_approves(
+    tmp_path, config, config_file, monkeypatch
+) -> None:
+    lines = _roles_only_lines(tmp_path, config, config_file, monkeypatch, holders=[12])
+    assert "approvers: maintain and admin role holders only" in lines
+    assert not [x for x in lines if "static_ids" in x or "without_role" in x]
+    assert "warning: no_approver_evidence" not in lines
+
+
+def test_roles_only_unreadable_roster_warns_and_names_no_list(
+    tmp_path, config, config_file, monkeypatch
+) -> None:
+    failure = command_result(stderr="boom", returncode=1)
+    lines = _roles_only_lines(
+        tmp_path, config, config_file, monkeypatch, failure=failure
+    )
+    assert "warning: no_approver_evidence" in lines
+    assert not [x for x in lines if "without_role" in x]
+
+
+@pytest.mark.parametrize(
+    ("holders", "keys", "warned"),
+    [
+        ([1001], {}, True),
+        ([1001], {"approval_excluded_ids": [1001]}, False),
+        ([1001], {"approval_launch_account_allowed": False}, False),
+        ([], {}, False),  # write access only
+    ],
+)
+def test_roles_only_launch_account_warning(
+    tmp_path, config, config_file, monkeypatch, holders, keys, warned
+) -> None:
+    lines = _roles_only_lines(
+        tmp_path,
+        config,
+        config_file,
+        monkeypatch,
+        holders=holders,
+        owner_account_id=1001,
+        **keys,
+    )
+    assert ("warning: approver_is_launch_account (role)" in lines) is warned
+    assert ("warning: no_approver_evidence" in lines) is not warned
+
+
+def test_a_list_of_excluded_ids_with_roles_off_warns_without_a_role_read(
+    tmp_path, config, config_file
+) -> None:
+    config.approvers_file.write_text("7\n", "utf-8")
+    write_config(config_file, config, approval_excluded_ids=[7])
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    assert "warning: no_approver_evidence" in result.output.splitlines()
+
+
+def test_a_usable_list_gives_no_evidence_warning_when_the_role_read_fails(
+    tmp_path, config, config_file, monkeypatch
+) -> None:
+    write_config(config_file, config, approver_roles="on")
+    _roles_runner(monkeypatch, failure=command_result(stderr="boom", returncode=1))
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    assert "warning: no_approver_evidence" not in result.output
+    assert "approvers_file_ids_without_role: unknown" in result.output
+
+
+def test_the_evidence_warning_ignores_the_forced_on_roles_of_the_roles_flag(
+    tmp_path, config, config_file, monkeypatch
+) -> None:
+    config.approvers_file.write_text("7\n", "utf-8")
+    write_config(config_file, config, approval_excluded_ids=[7])  # roles off
+    _roles_runner(monkeypatch, holders=[12])  # 12 could approve only with roles on
+    result = _check(tmp_path, config_file, "--roles")
+    assert result.exit_code == 0, result.output
+    assert "warning: no_approver_evidence" in result.output.splitlines()
+
+
+# -- a refused config is loud (issue 1715) -----------------------------------------
+
+
+@pytest.mark.parametrize("waiting", [False, True])
+@pytest.mark.parametrize("reason", ["config_invalid", "config_unreadable"])
+def test_run_all_is_unhealthy_when_a_config_is_refused(
+    run_all, reason, waiting
+) -> None:
+    from superclaude.cli.issue_watch import dispatch
+
+    invoke, _ = run_all
+    res = invoke(
+        result=dispatch.SweepResult(
+            ok=True,
+            skipped=(dispatch.Skipped("B", reason),),
+            waiting_until=datetime(2026, 12, 24, tzinfo=timezone.utc)
+            if waiting
+            else None,
+        )
+    )
+    assert res.exit_code == 1, res.output
+    assert res.output.strip().endswith("sweep: unhealthy (a config was refused)")
+
+
+@pytest.mark.parametrize("reason", ["not_enabled", "no_project", "foreign_owner"])
+def test_run_all_stays_clean_for_a_skip_that_is_not_a_refusal(run_all, reason) -> None:
+    from superclaude.cli.issue_watch import dispatch
+
+    invoke, _ = run_all
+    res = invoke(
+        result=dispatch.SweepResult(ok=True, skipped=(dispatch.Skipped("B", reason),))
+    )
+    assert res.exit_code == 0 and res.output.strip().endswith("sweep: clean")
+
+
+def test_run_all_reports_a_sweep_error_before_a_refused_config(run_all) -> None:
+    from superclaude.cli.issue_watch import dispatch
+
+    invoke, _ = run_all
+    res = invoke(
+        result=dispatch.SweepResult(
+            ok=False,
+            error="list_failed",
+            skipped=(dispatch.Skipped("B", "config_invalid"),),
+        )
+    )
+    assert res.exit_code == 1
+    assert res.output.strip().endswith("sweep: error list_failed")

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
