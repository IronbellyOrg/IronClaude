c48b463bffef3854fe8c08460eb6e67d9930ec69
Review one task for spec compliance.

Task brief: ## Task 2: Update the existing tests that pin the old default

Depends on: Task 1

Edit these files so they describe the new default; each existing refusal test either passes the explicit opt-out (`launch_by_role=False` on `ApproverPolicy`, or `approval_launch_account_allowed=False` on the config) or changes its expectation to the new result.
- `tests/issue_watch/test_cycle.py`: `test_load_config_launch_account_allowed_values__t_cfg` (about line 1128) must expect `True` for the absent key, `True` for explicit `true` and `False` for explicit `false`; `test_approver_policy_fields__t_cfg` (about line 1183) must pass `approval_launch_account_allowed=False` for the opted-out half and expect `launch_by_role is True` for the plain config (about line 1202); `test_approver_policy_source_mode_drops_the_launch_account_from_the_list__issue900` (about line 1483) and `test_policy_with_launch_account_drops_a_live_host_id_in_source_mode_only__issue900` (about line 1523) pin reason `launch_account` and need either a config with `approval_launch_account_allowed=False` or the reason `not_member` (the launch account is dropped from the list and has no role rule on); `test_approver_policy_source_mode_leaves_the_role_route_to_an_opted_in_host__issue900` (about line 1496) no longer needs the opt-in override and may be renamed.
- `tests/issue_watch/test_cli.py`: delete `test_check_config_launch_account_warning_names_its_path__t_cfgcmd` (about line 597), which asserts the dropped `role_opt_in` line; the `static_list` warning stays covered by `test_check_config_warns_when_an_approver_is_the_launch_account__r33` (about line 394). Add one assertion in a test that sets `owner_account_id` with the key absent that `role_opt_in` is not in the output.
- `tests/issue_pipeline/test_membership_parity.py`: the row `launch_account_admin_not_listed` (about line 94) builds the policy through `policy_of`, which uses the default; with the default now true its `on` expectation becomes `ALLOWED_ROLE` and its `off` expectation `NOT_MEMBER`. Add a second row or an explicit `launch_by_role=False` variant of `policy_of` so the opt-out refusal (`launch_account`) stays in the table for every consumer the file runs (`verdict`, `approval_of`, `implement_mover`, `stage_predicates.evaluate`, `claim_status`).
- Run `uv run pytest tests/issue_watch tests/issue_pipeline -q` and fix every other failure that comes from the flipped default. The files that build an `ApproverPolicy` or name the `launch_account` reason are `tests/issue_pipeline/test_claim_status.py`, `tests/issue_pipeline/test_stage_predicates.py`, `tests/issue_pipeline/test_stage_status.py`, `tests/issue_watch/test_github.py`, `tests/issue_watch/test_predicates.py` (its `_snap` helper defaults `launch_by_role=False` on purpose and its table row at about line 1112 may stay), `tests/issue_watch/test_first_run.py` and `tests/issue_watch/test_security_invariants.py`; the printed `launch_account: known|unknown` status lines are unchanged and their tests need no edit.

Acceptance criteria:
T2.AC1: `uv run pytest tests/issue_watch tests/issue_pipeline -q` has no failure that comes from the flipped default, and no test asserts a `role_opt_in` line as present.
T2.AC2: The parity table in `tests/issue_pipeline/test_membership_parity.py` still holds a row where the launch account is refused with reason `launch_account` under an explicit opt-out, for both role rule settings, and a row where it is allowed through its role by default.
T2.AC3: No edited test weakens the excluded-id or approval-before-trigger checks: `tests/issue_watch/test_predicates.py` and `tests/issue_watch/test_cycle.py` tests for `excluded` and `approval_before_trigger` pass unmodified.
Global constraints: ## Constraints

- The owner decided this in chat on 2026-12-12 and 2026-12-13; there is no GitHub issue. Do not reopen the decisions in the source.
- Stay in scope: no other approver rule, no change to the approvers list file, no edit of any config under ~/.config/superclaude, no other project's config.
- Run every Python command through `uv run`; never use bare python or pip. Never stage or commit anything under `.claude/`. `.dev/tasks/` is always staged (`git add .dev/tasks`); `.dev/issues/` is never staged.
- Line numbers in this plan come from the checkout on 2026-12-13 and may have moved; re-read each file before editing.
- No primitive under src/superclaude/{skills,agents,commands,hooks,templates} changes in this plan, so `make sync-dev` is not needed.
Start sha: c48b463bffef3854fe8c08460eb6e67d9930ec69
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_membership_parity.py b/tests/issue_pipeline/test_membership_parity.py
index 4b6445916..a979c7a3d 100644
--- a/tests/issue_pipeline/test_membership_parity.py
+++ b/tests/issue_pipeline/test_membership_parity.py
@@ -64,6 +64,7 @@ class Row:
     admin: tuple[int, ...] = ()
     write: tuple[int, ...] = ()
     readable: bool = True
+    launch_by_role: bool = True  # the default; False is the explicit opt-out
     on: Expect = (False, "not_member", "none")
     off: Expect = (False, "not_member", "none")
 
@@ -96,6 +97,15 @@ ROWS = [
         1,
         frozenset({11}),
         admin=(1,),
+        on=ALLOWED_ROLE,
+        off=NOT_MEMBER,
+    ),
+    Row(
+        "launch_account_admin_opted_out",
+        1,
+        frozenset({11}),
+        admin=(1,),
+        launch_by_role=False,
         on=(False, "launch_account", "none"),
         off=(False, "launch_account", "none"),
     ),
@@ -141,12 +151,16 @@ def expected(row: Row, rule: str) -> Expect:
     return row.on if rule == "on" else row.off
 
 
-def policy_of(static: frozenset[int], rule: str) -> ApproverPolicy:
-    return ApproverPolicy("o/r", static, EXCLUDED, LAUNCH, role_rule=rule)
+def policy_of(
+    static: frozenset[int], rule: str, launch_by_role: bool = True
+) -> ApproverPolicy:
+    return ApproverPolicy(
+        "o/r", static, EXCLUDED, LAUNCH, role_rule=rule, launch_by_role=launch_by_role
+    )
 
 
 def snapshot_of(row: Row, rule: str) -> ApproverSnapshot:
-    policy = policy_of(row.static, rule)
+    policy = policy_of(row.static, rule, row.launch_by_role)
     if rule == "off":
         return ApproverSnapshot(policy)
     if not row.readable:
@@ -340,7 +354,14 @@ def claim_world(
         if permission == "maintain" and not row.readable:
             reply = ROLE_FAIL_403
         world.runner.script[argv] = reply
-    policy = ApproverPolicy(cfg.repo, row.static, EXCLUDED, LAUNCH, role_rule=rule)
+    policy = ApproverPolicy(
+        cfg.repo,
+        row.static,
+        EXCLUDED,
+        LAUNCH,
+        role_rule=rule,
+        launch_by_role=row.launch_by_role,
+    )
     inputs = claim_status.ClaimInputs(
         cfg.trigger_label, cfg.approval_label, policy, cfg.project_id, FIXED_NOW
     )
@@ -368,7 +389,12 @@ def test_claim_status_agrees(tmp_path, row: Row, rule: str) -> None:
 
 def test_the_rule_off_changes_only_the_role_dependent_rows() -> None:
     changed = {r.name for r in ROWS if r.on != r.off}
-    assert changed == {"maintain", "admin", "maintain_roster_unreadable"}
+    assert changed == {
+        "maintain",
+        "admin",
+        "launch_account_admin_not_listed",
+        "maintain_roster_unreadable",
+    }
     assert all(r.off[2] != "role" for r in ROWS)
 
 
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 44f8c9707..587dcbf24 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -594,21 +594,17 @@ def test_check_config_plain_403_on_the_list_is_token_cannot_list__t_cfgcmd(
     assert "approver_roles_read: token cannot list" in result.output.splitlines()
 
 
-def test_check_config_launch_account_warning_names_its_path__t_cfgcmd(
+def test_check_config_prints_no_role_opt_in_warning__t_cfgcmd(
     tmp_path, config, config_file
 ):
+    """The launch account approves through its role by default, so that is not a warning."""
     config.approvers_file.write_text("7654321\n", "utf-8")
-    write_config(
-        config_file,
-        config,
-        owner_account_id=1001,
-        approval_launch_account_allowed=True,
-    )
-    result = _check(tmp_path, config_file)
-    assert result.exit_code == 0, result.output
-    lines = result.output.splitlines()
-    assert "warning: approver_is_launch_account (role_opt_in)" in lines
-    assert "warning: approver_is_launch_account (static_list)" not in lines
+    for extra in ({}, {"approval_launch_account_allowed": True}):
+        write_config(config_file, config, owner_account_id=1001, **extra)
+        result = _check(tmp_path, config_file)
+        assert result.exit_code == 0, result.output
+        assert "role_opt_in" not in result.output
+        assert "approver_is_launch_account" not in result.output
 
 
 # --- check-config in source mode (issue 900, Task 8) ---
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index cbbfe5bca..2cdfa71a3 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -1127,9 +1127,11 @@ def test_load_config_rejects_a_bad_launch_account_allowed__t_cfg(tmp_path, value
 
 def test_load_config_launch_account_allowed_values__t_cfg(tmp_path):
     absent = cycle.load_config(_write_config(tmp_path))
-    assert absent.approval_launch_account_allowed is False
+    assert absent.approval_launch_account_allowed is True  # the default
     on = _write_config(tmp_path, approval_launch_account_allowed=True)
     assert cycle.load_config(on).approval_launch_account_allowed is True
+    off = _write_config(tmp_path, approval_launch_account_allowed=False)
+    assert cycle.load_config(off).approval_launch_account_allowed is False  # opt-out
 
 
 def test_load_config_unknown_key_is_still_refused_with_the_new_keys__t_cfg(tmp_path):
@@ -1186,7 +1188,7 @@ def test_approver_policy_fields__t_cfg(tmp_path):
         repo="octo/repo",
         approval_excluded_ids=frozenset({9}),
         approver_roles=True,
-        approval_launch_account_allowed=True,
+        approval_launch_account_allowed=False,
     )
     policy = cycle.approver_policy(config, frozenset({1, 2}), launch_ids=frozenset({3}))
     assert policy.repo == "octo/repo"
@@ -1194,12 +1196,12 @@ def test_approver_policy_fields__t_cfg(tmp_path):
     assert policy.excluded_ids == frozenset({9})
     assert policy.launch_ids == frozenset({3})
     assert policy.role_rule == "on"
-    assert policy.launch_by_role is True
+    assert policy.launch_by_role is False  # the explicit opt-out
     plain = cycle.approver_policy(
         make_config(tmp_path), frozenset(), launch_ids=frozenset()
     )
     assert plain.role_rule == "off"
-    assert plain.launch_by_role is False
+    assert plain.launch_by_role is True  # the default
 
 
 def test_validate_setup_reasons_exit_2__fr027():
@@ -1483,8 +1485,9 @@ def test_load_approvers_failed_cache_write_only_loses_the_fallback__issue900(tmp
 def test_approver_policy_source_mode_drops_the_launch_account_from_the_list__issue900(
     tmp_path,
 ):
+    config = replace(_src_config(tmp_path), approval_launch_account_allowed=False)
     policy = cycle.approver_policy(
-        _src_config(tmp_path), frozenset({1001, 2002}), launch_ids=frozenset({2002})
+        config, frozenset({1001, 2002}), launch_ids=frozenset({2002})
     )
     assert policy.static_ids == frozenset({1001})
     snapshot = ApproverSnapshot(policy)
@@ -1493,12 +1496,10 @@ def test_approver_policy_source_mode_drops_the_launch_account_from_the_list__iss
     assert (host.allowed, host.reason) == (False, "launch_account")
 
 
-def test_approver_policy_source_mode_leaves_the_role_route_to_an_opted_in_host__issue900(
+def test_approver_policy_source_mode_leaves_the_role_route_to_the_launch_host_by_default__issue900(
     tmp_path,
 ):
-    config = replace(
-        _src_config(tmp_path, roles=True), approval_launch_account_allowed=True
-    )
+    config = _src_config(tmp_path, roles=True)
     policy = cycle.approver_policy(
         config, frozenset({1001, 2002}), launch_ids=frozenset({2002})
     )
@@ -1525,7 +1526,9 @@ def test_policy_with_launch_account_drops_a_live_host_id_in_source_mode_only__is
 ):
     listed = frozenset({1001, 2002})
     source = cycle.approver_policy(
-        _src_config(tmp_path), listed, launch_ids=frozenset()
+        replace(_src_config(tmp_path), approval_launch_account_allowed=False),
+        listed,
+        launch_ids=frozenset(),
     )  # no owner_account_id: nothing is dropped yet
     assert source.static_ids == listed
     live = source.with_launch_account(2002)
@@ -9757,7 +9760,12 @@ def test_two_hosts_never_share_a_snapshot__t_iso(tmp_path, tmp_state, gh_world):
 def test_a_changed_credential_builds_a_fresh_snapshot__t_iso(
     tmp_path, tmp_state, gh_world
 ):
-    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY, 1002])
+    world, _ = _roles_world(
+        gh_world,
+        tmp_path,
+        maintain=[_ROLE_ONLY, 1002],
+        approval_launch_account_allowed=False,  # so the new launch account is refused
+    )
     world.issue(9, events=_ev(world, approver=1002))
     res, _ = _run(tmp_path, tmp_state, world)
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]  # a role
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
