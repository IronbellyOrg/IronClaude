da5296a8f47d631b2dcdc697730bde6531868049
Review one task for spec compliance.

Task brief: ## Task 3: Add the regression tests for the new default and the Implement re-arm path

Depends on: Task 1

Add tests that fail on the old code.
- In `tests/issue_watch/test_cycle.py` (next to the config tests at about line 1128 and using `make_config` and `ApproverSnapshot` from `tests/issue_watch/conftest.py` and `superclaude.cli.issue_watch.predicates`): one parametrized test over the config built with the key absent, the key `False` and an excluded launch account. With the key absent and a launch account id that holds maintain or admin (`approver_roles=True`, `role_state="ok"`, `role_ids` holding the id), `verdict` returns allowed with source `role`; with `approval_launch_account_allowed=False` it returns `launch_account`; with the id also in `approval_excluded_ids` it returns `excluded` even with the key absent.
- In the same file, near the Status-mover tests (about lines 6374-6452, which use `_world`, `_claimed_run`, `_run`, `_decisions`): a re-arm test where the key is absent, `approver_roles=True`, the roster read by the fake world (see `role_reply` in `tests/issue_watch/conftest.py`) lists the launch account as admin, and the newest Project Status move to `Implement` was made by the launch account's id. It must end `launched` and leave `rearmed == {9: CYCLE_NOW}`. A second case with `approval_launch_account_allowed=False` must end `implement_mover_unauthorized` and leave the store untouched, as `test_a_move_not_made_by_an_approver_ends_implement_mover_unauthorized_and_leaves_the_store__i891` (about line 6412) does. Read `_Cycle._rearm` (`cycle.py` about line 1527) first: the advance-marker check (`implement_coordinator_move`) runs before the Status-mover check, so the watcher's own moves are still skipped.
- If the fake world cannot serve a roster for that path, cover the re-arm verdict one level down instead: add a table test of `predicates.implement_mover` in `tests/issue_watch/test_predicates.py` with a default-built `ApproverPolicy`, and say in the test docstring that `cycle._Cycle._rearm` passes `self.snapshot` to it unchanged.

Acceptance criteria:
T3.AC1: Each new test fails when the three defaults are put back to `False` (check by temporarily reverting the defaults in a scratch run, then restoring them).
T3.AC2: The default test asserts three outcomes: key absent and role held gives allowed through source `role`; explicit `false` gives reason `launch_account`; an excluded id gives reason `excluded`.
T3.AC3: The re-arm test asserts the key-absent case launches and re-arms, and the explicit-false case ends `implement_mover_unauthorized` with no store change.
Global constraints: ## Constraints

- The owner decided this in chat on 2026-12-12 and 2026-12-13; there is no GitHub issue. Do not reopen the decisions in the source.
- Stay in scope: no other approver rule, no change to the approvers list file, no edit of any config under ~/.config/superclaude, no other project's config.
- Run every Python command through `uv run`; never use bare python or pip. Never stage or commit anything under `.claude/`. `.dev/tasks/` is always staged (`git add .dev/tasks`); `.dev/issues/` is never staged.
- Line numbers in this plan come from the checkout on 2026-12-13 and may have moved; re-read each file before editing.
- No primitive under src/superclaude/{skills,agents,commands,hooks,templates} changes in this plan, so `make sync-dev` is not needed.
Start sha: da5296a8f47d631b2dcdc697730bde6531868049
Diff against the start snapshot: diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 2cdfa71a3..7ad4834b3 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -9778,6 +9778,89 @@ def test_a_changed_credential_builds_a_fresh_snapshot__t_iso(
     assert len(_role_calls(world)) == 4  # a second read, not the first snapshot
 
 
+@pytest.mark.parametrize(
+    ("over", "expect"),
+    [
+        pytest.param({}, (True, "allowed", "role"), id="key-absent-role-held"),
+        pytest.param(
+            {"approval_launch_account_allowed": False},
+            (False, "launch_account", "none"),
+            id="explicit-false-opts-out",
+        ),
+        pytest.param(
+            {"approval_excluded_ids": frozenset({OWN_ID})},
+            (False, "excluded", "none"),
+            id="excluded-id-still-refused",
+        ),
+        pytest.param(
+            {"approver_roles": False},
+            (False, "not_member", "none"),
+            id="role-rule-off-no-role-approval",
+        ),
+    ],
+)
+def test_the_launch_account_approves_through_its_role_by_default__t_launchrole(
+    tmp_path, over, expect
+):
+    """The key absent: a launch account holding maintain or admin approves; ``false`` opts out."""
+    config = make_config(tmp_path, **{"approver_roles": True, **over})
+    policy = cycle.approver_policy(
+        config, frozenset({4242}), launch_ids=frozenset({OWN_ID})
+    )
+    snapshot = ApproverSnapshot(policy, role_ids=frozenset({OWN_ID}), role_state="ok")
+    got = verdict(snapshot, OWN_ID)
+    assert (got.allowed, got.reason, got.source) == expect
+
+
+def _launch_account_mover_world(gh_world, tmp_path, **config_over):
+    """Issue 9 approved by 4242; the launch account (a maintain holder) moves it to Implement.
+
+    The default status event is a User move by ``OWN_ID``, the world's launch account,
+    and the approvers file lists only 4242, so ``OWN_ID`` can approve only through its role.
+    """
+    config = make_config(tmp_path, approver_roles=True, **config_over)
+    config.approvers_file.write_text("4242\n", encoding="utf-8")
+    config.approvers_file.chmod(0o600)
+    world = gh_world(config=config)
+    _Roles(world, maintain=[OWN_ID])
+    world.issue(
+        9,
+        items=[{"status": "Implement", "pipeline": "Worktree"}],
+        markers=[_mark(_T_MARK)],
+        events=_ev(world, approver=4242),
+    )
+    return world
+
+
+def test_a_launch_account_move_to_implement_re_arms_by_default__t_launchrole(
+    tmp_path, tmp_state, gh_world
+):
+    """The Implement re-arm judges the Status mover with the same verdict (``implement_mover``)."""
+    world = _launch_account_mover_world(gh_world, tmp_path)
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+    assert tmp_state.load().rearmed == {9: CYCLE_NOW}
+
+
+def test_a_launch_account_move_to_implement_is_refused_after_the_opt_out__t_launchrole(
+    tmp_path, tmp_state, gh_world
+):
+    world = _launch_account_mover_world(
+        gh_world, tmp_path, approval_launch_account_allowed=False
+    )
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [
+        (9, "implement_mover_unauthorized")
+    ]
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+    assert tmp_state.load().rearmed == {}
+
+
 def test_a_replayed_approval_keeps_the_fail_closed_answer__t_replay(
     tmp_path, tmp_state, gh_world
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
