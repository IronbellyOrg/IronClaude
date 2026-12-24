4ec9491cc2058b5fdf22bca2b0c23c6ee0b6e9d1
Review one task for spec compliance.

Task brief: ## Task 4: Stop a roles-only cycle when the role list cannot be read

Depends on: Task 2

Implement `./source.md` section 3.4 in `_Cycle._steps` of `cycle.py`. Use the `_LastResult` wrapper and `github.rate_limit_wait` the way `_login_step` does, and `record.set_next_permitted` to store the wait. Today a failed role read only writes the `approver_roles_unreadable` warning and the cycle goes on.

Covers: REQ-1715002, REQ-1715003

Acceptance criteria:
- T4.AC1: On a roles-only config, every role-read failure except a rate limit writes the existing warning, runs `_sweep`, then ends with exit 3 and reason `approvers_unreadable`: no issue is looked for and nothing is launched.
- T4.AC2: A rate-limited role read with a reset header stores that time, ends with exit 5 and the reason `rate_limit_wait` returns (`rate_limited` or `rate_limit_clamped`), writes one warning whose `wait_s` is the same wait, looks for no issue and launches nothing.
- T4.AC3: After either stop, the next cycle with a good read (after the stored wait) approves the same issue; unreadable role data is never counted as approval.
- T4.AC4: A config with a list behaves as today: warning, cycle continues, listed ids approve.
- T4.AC5: A dry run follows the same path, so `first_run` and `once --dry-run` see the same result.
- T4.AC6: `uv run pytest tests/issue_watch` passes, with new tests in `test_cycle.py` for the cases above.
- T4.AC7: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 4ec9491cc2058b5fdf22bca2b0c23c6ee0b6e9d1
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 2f6885811..a9b3910d2 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -1271,32 +1271,49 @@ class _Cycle:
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
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index e3864a04f..b785cd796 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -11417,3 +11417,75 @@ def test_the_launch_account_on_a_roles_only_config_needs_its_own_role(
     world.issue(9, events=_ev(world, approver=OWN_ID))
     res, _ = _run(tmp_path, tmp_state, world)
     assert (res.launched_issue == 9) is launched
+
+
+# -- a roles-only cycle with no readable role list (issue 1715) --------------------
+
+
+def _cannot_list_roster():
+    return command_result(
+        stderr=load_fixture("gh_stderr_http_403_plain.json")["stderr"], returncode=1
+    )
+
+
+def _roles_only_world(gh_world, tmp_path):
+    world, roles = _roles_world(
+        gh_world, tmp_path, maintain=[_ROLE_ONLY], approvers_file=None
+    )
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    return world, roles
+
+
+@pytest.mark.parametrize("dry_run", [False, True])
+@pytest.mark.parametrize(
+    ("failure", "code", "reason"),
+    [
+        (_unreadable_roster, 3, "approvers_unreadable"),
+        (_cannot_list_roster, 3, "approvers_unreadable"),
+        (_rate_limited_roster, 5, "rate_limited"),
+    ],
+)
+def test_a_roles_only_cycle_stops_when_the_role_list_cannot_be_read(
+    tmp_path, tmp_state, gh_world, failure, code, reason, dry_run
+):
+    world, roles = _roles_only_world(gh_world, tmp_path)
+    roles.fail = failure()
+    res, deps = _run(tmp_path, tmp_state, world, dry_run=dry_run)
+    assert (res.exit_code, res.reason) == (code, reason)
+    assert res.launched_issue is None and res.would_launch is None
+    assert deps.launcher.calls == []
+    assert _decisions(res.lines) == []  # no issue was looked for
+    assert not [a for a in world.gh_argvs if any("/events" in x for x in a)]
+    (warning,) = _roles_warnings(res.lines)
+    waits = code == 5
+    assert warning.get("wait_s") == (120 if waits else None)
+    stored = tmp_state.load().next_permitted_at
+    if waits and not dry_run:
+        assert stored == world.clock.now() + timedelta(seconds=120)
+    else:
+        assert stored is None
+    # a good read after the wait approves the same issue
+    roles.fail = None
+    world.clock.advance(121)
+    res, _ = _run(tmp_path, tmp_state, world, dry_run=dry_run)
+    assert res.would_launch == 9 if dry_run else res.launched_issue == 9
+
+
+def test_a_clamped_role_wait_is_stored_and_reported_as_clamped(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_only_world(gh_world, tmp_path)
+    roles.fail = role_reply(
+        {"message": "API rate limit exceeded"},
+        ["Retry-After: 99999"],
+        status="HTTP/2.0 403 Forbidden",
+        returncode=1,
+        stderr=_ROLE_RATE_STDERR,
+    )
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (res.exit_code, res.reason) == (5, "rate_limit_clamped")
+    (warning,) = _roles_warnings(res.lines)
+    assert warning["wait_s"] == 3600
+    assert tmp_state.load().next_permitted_at == world.clock.now() + timedelta(
+        seconds=3600
+    )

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
