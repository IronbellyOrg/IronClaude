8154886c7988ed4e1fef034ee58d621da911c103
Review one task for spec compliance.

Task brief: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1734)
## Task 1: Compare the list as read today with what role approval leaves

In `_roster_read_lines` of `src/superclaude/cli/issue_watch/cycle.py`, the gain and loss loop judges `before` with the role rule off and `after` with it on, both over the same list, so nobody can ever lose. Keep `before` as it is. Judge `after` against a second snapshot: the same role read, with a policy built by the existing `approver_policy` function from an empty list when `config.approvers_source` is set (the old shared list, which role approval drops) and from `static_ids` otherwise, with the role rule `on`. `config.approvers_source` is already None once roles are on, so such a config is unchanged. Leave the first snapshot in place for the `no_approver_evidence` and launch-account warnings. Update the comment above the loop. Add the test to `tests/issue_watch/test_cli.py` beside the source-mode tests, and write it before the code change so it is seen to fail.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- A new test uses an old-shared-list config with roles off and `check-config --roles`, with five accounts: listed with the role (no gain or loss line), listed without the role (one loss line), listed, without the role and in `approval_excluded_ids` (no line), a role holder who is not listed (one gain line), and the launch account, listed and holding the role (a gain line by default, no line when `approval_launch_account_allowed` is false). It asserts both count lines for both settings, and it failed on the loss line before the code change.
- `test_check_config_roles_reports_who_gains_authority__t_cfgcmd` in `tests/issue_watch/test_cli.py` and the first-run test in `tests/issue_watch/test_first_run.py` that expects `approver_loses_authority_count: 0` pass unchanged.
- The callers `roster_report` (the only caller of `_roster_read_lines`), `check_config_command` in `src/superclaude/cli/issue_watch/cli.py` and `first_run` in `src/superclaude/cli/issue_watch/first_run.py` need no change, and the warning lines they print are the same as before.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325
- `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py -q` passes.

AC ids:
T1.AC1: A new test uses an old-shared-list config with roles off and `check-config --roles`, with five accounts: listed with the role (no gain or loss line), listed without the role (one loss line), listed, without the role and in `approval_excluded_ids` (no line), a role holder who is not listed (one gain line), and the launch account, listed and holding the role (a gain line by default, no line when `approval_launch_account_allowed` is false). It asserts both count lines for both settings, and it failed on the loss line before the code change.
T1.AC2: `test_check_config_roles_reports_who_gains_authority__t_cfgcmd` in `tests/issue_watch/test_cli.py` and the first-run test in `tests/issue_watch/test_first_run.py` that expects `approver_loses_authority_count: 0` pass unchanged.
T1.AC3: The callers `roster_report` (the only caller of `_roster_read_lines`), `check_config_command` in `src/superclaude/cli/issue_watch/cli.py` and `first_run` in `src/superclaude/cli/issue_watch/first_run.py` need no change, and the warning lines they print are the same as before.
T1.AC4: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325
T1.AC5: `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py -q` passes.
Global constraints: ## Constraints

- Change only `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/dispatch.py`, files under `tests/issue_watch/` and `docs/designs/issue-watcher-setup.md`.
- Change no approval rule and do not edit `src/superclaude/cli/issue_watch/predicates.py`. Add no per-project entry anywhere.
- Keep the report's line names, order and format, and keep every reason code.
- Change no wording that an existing test pins.
- Meaning of the loss report, as sent by the coordinator on 2026-12-24 (it reports Decide's recommendation with high confidence; it is not an owner decision): "a real before-and-after. Change only _roster_read_lines in cycle.py, not predicates.py, and keep the output lines and their format. Before = roles off with the list as it is read today. After = for a config on the old shared list, roles on and no list; for a local file, roles on and the list kept; build it with the existing approver_policy function. Keep this separate from the no_approver_evidence check, which is about the config as it is now."
Start sha: 8154886c7988ed4e1fef034ee58d621da911c103
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 3b910d54e..1849f322f 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -797,13 +797,22 @@ def _roster_read_lines(
             lines.append(f"approvers_file_ids_without_role: {len(missing)}")
             lines.extend(f"approvers_file_id_without_role: {i}" for i in missing)
         # Gains and losses come from the one membership function: the same role
-        # ids judged once with the rule off and once with it on.
+        # ids judged once with the rule off over today's list, and once with it on
+        # over the list that stays. Role approval drops the retired source list.
         off = replace(snap, policy=replace(policy, role_rule="off"))
+        kept = frozenset() if config.approvers_source is not None else static_ids
+        on = replace(
+            snap,
+            policy=replace(
+                approver_policy(config, kept, launch_ids=_owner_ids(config)),
+                role_rule="on",
+            ),
+        )
         gains: list[int] = []
         loses: list[int] = []
         for i in sorted(static_ids | holders):
             before = predicates.verdict(off, i).allowed
-            after = predicates.verdict(snap, i).allowed
+            after = predicates.verdict(on, i).allowed
             if after and not before:
                 gains.append(i)
             elif before and not after:
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 0eb927c83..4d2b42a13 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -696,6 +696,39 @@ def test_check_config_source_mode_refuses_with_the_reasons_exit__issue900(
     assert_fallback(invalid.output, "approvers_invalid")
 
 
+@pytest.mark.parametrize(
+    ("launch_allowed", "gains"), [(True, ["12", "1001"]), (False, ["12"])]
+)
+def test_check_config_roles_names_who_stops_approving_with_the_old_list(
+    tmp_path, config, monkeypatch, launch_allowed, gains
+):
+    """Role approval drops the retired list, so a listed person without a role loses."""
+    path = write_config(
+        tmp_path / "source.json",
+        config,
+        approvers_file=_DROP,
+        approvers_source=SRC_DICT,
+        approval_excluded_ids=[13],
+        owner_account_id=1001,
+        approval_launch_account_allowed=launch_allowed,
+    )
+    runner = _roles_runner(monkeypatch, holders=[11, 12, 1001])
+    runner.script[tuple(github.argv_approvers_source(**SRC_DICT))] = approvers_reply(
+        "11\n99\n13\n1001\n", SRC_COMMIT
+    )
+    result = _check(tmp_path, path, "--roles")
+    assert result.exit_code == 0, result.output
+    lines = result.output.splitlines()
+    assert [x for x in lines if x.startswith("approver_loses_authority")] == [
+        "approver_loses_authority_count: 1",
+        "approver_loses_authority: 99",
+    ]
+    assert [x for x in lines if x.startswith("approver_gains_authority")] == [
+        f"approver_gains_authority_count: {len(gains)}",
+        *[f"approver_gains_authority: {ident}" for ident in gains],
+    ]
+
+
 def test_check_config_file_mode_prints_no_source_lines__issue900(
     tmp_path, config, config_file
 ):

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
