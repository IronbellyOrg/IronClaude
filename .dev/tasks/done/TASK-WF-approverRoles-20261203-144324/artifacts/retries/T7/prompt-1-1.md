e198cd6896a40392ba192fa377d4ac1fe414f20d
Review one task for spec compliance.

Task brief: ## Task 7: Move the `stage-status` plan-approval route onto the snapshot

Depends on: Task 1, Task 2, Task 5

Edit `src/superclaude/cli/issue_pipeline/stage_predicates.py`, `src/superclaude/cli/issue_pipeline/cli.py`, `tests/issue_pipeline/test_stage_predicates.py` and `tests/issue_pipeline/test_stage_status.py`. Source sections: 3.2 (pipeline verbs), 4.4, FR-005, FR-008, FR-011, FR-016, FR-024, DD-3, part 3 (FR-024 keys); AC-024.1, AC-024.2.

- `stage_predicates.py`: `_is_allowed_actor(account_id, snapshot) -> Verdict` (about lines 131-139) returns `predicates.verdict(snapshot, account_id)`; `ChannelResult` (about lines 73-78) gains trailing defaulted fields `approver_source: str | None = None` and `approver_detail: str | None = None`; `_label_channel` (about lines 146-189), `_comment_channel` (about lines 192-224) and `evaluate` (about lines 246-304) take `snapshot` instead of `approvers` and use the verdict. Every deny keeps today's channel reasons (`actor-not-allowed`, `author-not-allowed`); the verdict reason goes to `approver_detail`, the source to `approver_source`. Import `Verdict`, `ApproverSnapshot` and `verdict` from `superclaude.cli.issue_watch.predicates` only.
- `cli.py` (pipeline): `_load_stage_inputs(config_path)` (about lines 512-525) returns `(label, policy, repo)` where `policy` is `cycle.approver_policy(config, cycle.validate_approvers(config.approvers_file, allow_empty=config.approver_roles), launch_ids=frozenset({config.owner_account_id}) if set else frozenset())`; it no longer subtracts exclusions. `_stage_status` (about lines 563-603) takes the policy and reads `gh.user` as today (about line 574). It then builds the snapshot once, in a variable named `approver_snap` (the name `snapshot` already holds the issue re-read there, about line 577), with `github.approver_snapshot(policy, runner, roles_timeout, now=...)`, where `roles_timeout = github.bounded_timeout_for(_timeout, now, github.ROLE_READ_TOTAL_S)` is one total budget of 60 s across all pages of both reads (today `_timeout`, about lines 528-529, returns 60 s for each call). `_stage_status` and `claim_status` accept an optional `now: Callable[[], datetime] | None = None`, defaulting to the current UTC time, so tests can inject a clock. `_channel` (about lines 532-539) adds `approver_source` and `approver_detail`.
- The result dict gains the FR-024 keys (merged requirements, lines 405-412): `approver_role_state` (`off`, `ok`, `unreadable` or `rate_limited`), `approver_evidence_read_at` (UTC string, or null when the state is `off` or unreadable), `role_read_kind` only when the state is `unreadable` or `rate_limited`, `launch_account` (`known`, or `unknown` when `owner_account_id` is unset) and the fixed note `approver_evidence` with the value `verb_snapshot`. The exit code and every existing key are unchanged.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T7.AC1: With the rule off, a role-only actor is refused on both channels with `actor-not-allowed` and `author-not-allowed`; with the rule on and a readable roster the same actor is accepted on both channels with `approver_source` `role`.
T7.AC2: AC-024.1 for this verb: with a readable roster the output holds `approver_role_state: ok`, an ISO time in `approver_evidence_read_at` and `approver_evidence: verb_snapshot`.
T7.AC3: AC-024.2 for this verb: with the list call failing as a plain 403 the output holds `approver_role_state: unreadable` and `role_read_kind: cannot_list` (design R-5 renames the requirement's word `failed`), and the verb exits 0.
T7.AC4: With an unreadable roster a role-only actor is refused with today's reason and `approver_detail` `roles_unreadable`, and a static actor is accepted.
T7.AC5: An excluded id is refused on both channels whatever its role or file membership. `_load_stage_inputs` no longer returns a bare `frozenset[int]` of approvers.
T7.AC6: A fake runner whose scripted replies are callables that advance an injected `FakeClock` by 35 s per call (callable replies are supported by `FakeRunner`, `conftest.py:95-111`; the clock is `conftest.py:73-76`): the second page call gets at most the 25 s left of the 60 s total (assert `FakeRunner.timeouts == [60, 25]` for two calls), a call that times out gives `gh_timeout`, and a third call that never starts because the total is spent gives `budget_exhausted`; the snapshot is unreadable in both cases.
T7.AC7: `stage-status` with `owner_account_id` unset prints `"launch_account": "unknown"`. Existing tests in `tests/issue_pipeline/test_stage_predicates.py` and `tests/issue_pipeline/test_stage_status.py` are updated to build `ApproverSnapshot.static(...)` and to expect the new additive keys; assertions on every existing key stay.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: e198cd6896a40392ba192fa377d4ac1fe414f20d
Diff against the start snapshot: (reviewed tree e5d12109e92edde70747acfc25338d2f22a0c972; touched files: src/superclaude/cli/issue_pipeline/cli.py, src/superclaude/cli/issue_pipeline/stage_predicates.py, tests/issue_pipeline/test_stage_predicates.py, tests/issue_pipeline/test_stage_status.py)
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 00a80fe16..b407ab149 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -10,12 +10,13 @@ import hashlib
 import json
 import os
 from collections.abc import Callable
+from datetime import datetime, timezone
 from pathlib import Path
 from typing import Any
 
 import click
 
-from superclaude.cli.issue_watch import cycle, record
+from superclaude.cli.issue_watch import cycle, predicates, record
 from superclaude.cli.issue_watch import github as gh
 from superclaude.cli.issue_watch.runner import Runner, SubprocessRunner
 
@@ -509,18 +510,28 @@ def advance_command(
 # --- stage-status: read-only -------------------------------------------------
 
 
-def _load_stage_inputs(config_path: Path) -> tuple[str, frozenset[int], str]:
-    """The approval label, the approver ids and the repo of the watcher's configuration.
+def _load_stage_inputs(
+    config_path: Path,
+) -> tuple[str, predicates.ApproverPolicy, str]:
+    """The approval label, the approver policy and the repo of the watcher's configuration.
 
     The repo is the config's ``repo`` key, or ``IronbellyOrg/IronClaude`` when it is absent.
-    The approver ids are the approvers file minus the config's
-    ``approval_excluded_ids``, the same set the watcher uses (``issue_watch/cycle.py``),
-    so an excluded id approves on neither channel.
+    The policy is the watcher's own (``cycle.approver_policy``): the approvers file, the
+    config's ``approval_excluded_ids`` (an excluded id approves on neither channel), the
+    launch account and the role rule. The role read itself happens in ``_stage_status``.
     """
     config = cycle.load_config(config_path)
+    static_ids = cycle.validate_approvers(
+        config.approvers_file, allow_empty=config.approver_roles
+    )
+    launch_ids = (
+        frozenset({config.owner_account_id})
+        if config.owner_account_id is not None
+        else frozenset()
+    )
     return (
         config.approval_label,
-        cycle.validate_approvers(config.approvers_file) - config.approval_excluded_ids,
+        cycle.approver_policy(config, static_ids, launch_ids=launch_ids),
         config.repo,
     )
 
@@ -536,6 +547,8 @@ def _channel(result: stage_predicates.ChannelResult) -> dict[str, Any]:
         "evidence_id": result.evidence_id,
         "actor_id": result.actor_id,
         "actor_is_host_login": result.actor_is_host_login,
+        "approver_source": result.approver_source,
+        "approver_detail": result.approver_detail,
     }
 
 
@@ -564,12 +577,14 @@ def _stage_status(
     issue: int,
     runner: Runner,
     label: str,
-    approvers: frozenset[int],
+    policy: predicates.ApproverPolicy,
     approvals_dir: Path | None,
     plan_dir: Path | None,
     plan_names: list[str],
     repo: str,
+    clock_now: Callable[[], datetime] | None = None,
 ) -> dict[str, Any]:
+    clock_now = clock_now or (lambda: datetime.now(timezone.utc))
     budget = gh.CallBudget()
     login = gh.user(runner, _timeout)
     if login.value is None:
@@ -590,6 +605,9 @@ def _stage_status(
     else:
         latest = stage_predicates.latest_plan_reply(evidence.value.comments, host)
         now = latest.plan_marker.plan_hash if latest and latest.plan_marker else None
+    # One role read per verb run, one total budget across both lists and all pages.
+    roles_timeout = gh.bounded_timeout_for(_timeout, clock_now, gh.ROLE_READ_TOTAL_S)
+    approver_snap = gh.approver_snapshot(policy, runner, roles_timeout, now=clock_now())
     status = stage_predicates.evaluate(
         issue,
         evidence.value.comments,
@@ -598,11 +616,11 @@ def _stage_status(
         plan_hash_now=now,
         host_login=host,
         assignees=snapshot.value.assignees,
-        approvers=approvers,
+        snapshot=approver_snap,
         approval_label=label,
     )
     adoption, evidence_count, row_state = _row_facts(approvals_dir, issue, status.key)
-    return {
+    result: dict[str, Any] = {
         "issue": issue,
         "state": status.state,
         "plan_reason": status.plan_reason,
@@ -621,7 +639,16 @@ def _stage_status(
         "adoption_state": adoption,
         "row_state": row_state,
         "row_evidence_count": evidence_count,
+        "approver_role_state": approver_snap.role_state,
+        "approver_evidence_read_at": predicates.format_utc(approver_snap.read_at)
+        if approver_snap.read_at is not None
+        else None,
+        "launch_account": "known" if policy.launch_ids else "unknown",
+        "approver_evidence": "verb_snapshot",
     }
+    if approver_snap.role_state in ("unreadable", "rate_limited"):
+        result["role_read_kind"] = approver_snap.role_read_kind
+    return result
 
 
 class _StatusRefused(Exception):
@@ -712,7 +739,7 @@ def stage_status_command(
     if config_path is None:
         config_path = _config_for_repo(repo) or Path(_DEFAULT_CONFIG)
     try:
-        label, approvers, config_repo = _load_stage_inputs(config_path.expanduser())
+        label, policy, config_repo = _load_stage_inputs(config_path.expanduser())
     except cycle.ConfigError as exc:
         click.echo(f"refused:{exc.reason}")
         raise SystemExit(_EXIT_CONFIG) from None
@@ -726,7 +753,7 @@ def stage_status_command(
             issue,
             _make_runner(),
             label,
-            approvers,
+            policy,
             approvals_dir,
             plan_dir,
             list(plan_files),
diff --git a/src/superclaude/cli/issue_pipeline/stage_predicates.py b/src/superclaude/cli/issue_pipeline/stage_predicates.py
index 551b48db7..e66fa3e6a 100644
--- a/src/superclaude/cli/issue_pipeline/stage_predicates.py
+++ b/src/superclaude/cli/issue_pipeline/stage_predicates.py
@@ -40,7 +40,14 @@ from collections.abc import Collection, Iterable
 from dataclasses import dataclass
 from datetime import datetime
 
-from superclaude.cli.issue_watch.predicates import CommentEdit, EditEvidence, LabelEvent
+from superclaude.cli.issue_watch.predicates import (
+    ApproverSnapshot,
+    CommentEdit,
+    EditEvidence,
+    LabelEvent,
+    Verdict,
+    verdict,
+)
 
 STATUS_EVENT = "project_v2_item_status_changed"
 STAGE = "plan"
@@ -76,6 +83,8 @@ class ChannelResult:
     evidence_id: int | None = None  # label event id or comment id
     actor_id: int | None = None
     actor_is_host_login: bool = False
+    approver_source: str | None = None  # the verdict source: role, static or none
+    approver_detail: str | None = None  # the verdict reason, a closed word
 
 
 @dataclass(frozen=True)
@@ -128,15 +137,15 @@ def latest_plan_reply(
     return max(candidates, key=lambda c: (c.created_at, c.id), default=None)
 
 
-def _is_allowed_actor(account_id: int | None, approvers: Collection[int]) -> bool:
+def _is_allowed_actor(account_id: int | None, snapshot: ApproverSnapshot) -> Verdict:
     """The one approver policy, for the label and the comment channel.
 
-    Allowed means the numeric account id is in the approvers set. An assignee, a
+    The verdict of the approver snapshot for the numeric account id. An assignee, a
     login string or a match with the host login is not enough: the assignee set is
     read at check time, so it would make an old comment valid once its author is
     later assigned.
     """
-    return account_id is not None and account_id in approvers
+    return verdict(snapshot, account_id)
 
 
 def _edit_of(edits: EditEvidence, comment_id: int) -> CommentEdit | None:
@@ -147,7 +156,7 @@ def _label_channel(
     reply: CommentFact,
     events: Iterable[LabelEvent],
     approval_label: str,
-    approvers: Collection[int],
+    snapshot: ApproverSnapshot,
     host_login: str,
 ) -> tuple[ChannelResult, bool]:
     relevant = sorted(
@@ -177,13 +186,25 @@ def _label_channel(
         return ChannelResult(False, "label-removed", latest.id, latest.actor_id), True
     if latest.actor_type != "User":
         return ChannelResult(False, "actor-not-user", latest.id, latest.actor_id), False
-    if not _is_allowed_actor(latest.actor_id, approvers):
+    allowed = _is_allowed_actor(latest.actor_id, snapshot)
+    if not allowed.allowed:
         return ChannelResult(
-            False, "actor-not-allowed", latest.id, latest.actor_id
+            False,
+            "actor-not-allowed",
+            latest.id,
+            latest.actor_id,
+            approver_source=allowed.source,
+            approver_detail=allowed.reason,
         ), False
     return (
         ChannelResult(
-            True, "ok", latest.id, latest.actor_id, latest.actor_login == host_login
+            True,
+            "ok",
+            latest.id,
+            latest.actor_id,
+            latest.actor_login == host_login,
+            allowed.source,
+            allowed.reason,
         ),
         False,
     )
@@ -193,21 +214,26 @@ def _comment_channel(
     reply: CommentFact,
     comments: Iterable[CommentFact],
     edits: EditEvidence,
-    approvers: Collection[int],
+    snapshot: ApproverSnapshot,
     host_login: str,
 ) -> ChannelResult:
     assert reply.plan_marker is not None
     first_reason: str | None = (
         None  # why the latest candidate failed, when none is accepted
     )
+    first_verdict: Verdict | None = None  # the verdict behind first_reason, if any
     for comment in sorted(comments, key=lambda c: (c.created_at, c.id), reverse=True):
         if comment.approval_form is None:
             continue
         # Every other commenter is ignored: the repository is public.
-        if comment.author_type != "User" or not _is_allowed_actor(
-            comment.author_id, approvers
-        ):
-            first_reason = first_reason or "author-not-allowed"
+        allowed = (
+            _is_allowed_actor(comment.author_id, snapshot)
+            if comment.author_type == "User"
+            else None
+        )
+        if allowed is None or not allowed.allowed:
+            if first_reason is None:
+                first_reason, first_verdict = "author-not-allowed", allowed
             continue
         failure = _comment_failure(comment, reply, edits)
         if failure is not None:
@@ -219,8 +245,15 @@ def _comment_channel(
             comment.id,
             comment.author_id,
             comment.author_login == host_login,
+            allowed.source,
+            allowed.reason,
         )
-    return ChannelResult(False, first_reason or "no-comment")
+    return ChannelResult(
+        False,
+        first_reason or "no-comment",
+        approver_source=first_verdict.source if first_verdict else None,
+        approver_detail=first_verdict.reason if first_verdict else None,
+    )
 
 
 def _comment_failure(
@@ -252,13 +285,13 @@ def evaluate(
     plan_hash_now: str | None,
     host_login: str,
     assignees: Collection[str],
-    approvers: Collection[int],
+    snapshot: ApproverSnapshot,
     approval_label: str,
 ) -> StageStatus:
     """Apply the rules to one issue's evidence and return a closed result.
 
     ``assignees`` only feeds the ``assignee_is_host_login`` diagnostic; it never
-    approves (``_is_allowed_actor``: the numeric id must be in ``approvers``).
+    approves (``_is_allowed_actor``: the numeric id must pass the ``snapshot``).
     """
     comments = tuple(comments)
     events = tuple(events)
@@ -272,10 +305,8 @@ def evaluate(
         return _closed_plan("plan-reply-edited", reply.id)
     marker = reply.plan_marker
     changed = plan_hash_now is None or plan_hash_now != marker.plan_hash
-    label, revoked = _label_channel(
-        reply, events, approval_label, approvers, host_login
-    )
-    comment = _comment_channel(reply, comments, edits, approvers, host_login)
+    label, revoked = _label_channel(reply, events, approval_label, snapshot, host_login)
+    comment = _comment_channel(reply, comments, edits, snapshot, host_login)
     status_seen = any(
         e.event == STATUS_EVENT and e.created_at > reply.created_at for e in events
     )
diff --git a/tests/issue_pipeline/test_stage_predicates.py b/tests/issue_pipeline/test_stage_predicates.py
index a76bec99a..a9130f738 100644
--- a/tests/issue_pipeline/test_stage_predicates.py
+++ b/tests/issue_pipeline/test_stage_predicates.py
@@ -13,6 +13,8 @@ import pytest
 from superclaude.cli.issue_pipeline import approval_line
 from superclaude.cli.issue_pipeline import stage_predicates as sp
 from superclaude.cli.issue_watch.predicates import (
+    ApproverPolicy,
+    ApproverSnapshot,
     CommentEdit,
     EditEvidence,
     LabelEvent,
@@ -24,6 +26,7 @@ HOST = "host-login"
 OWNER = "owner-login"
 OWNER_ID = 111
 APPROVER_ID = 222
+ROLE_ID = 333  # holds maintain or admin, not in the approvers file
 LABEL = "plan-approved"
 H_A = "a" * 64
 H_B = "b" * 64
@@ -107,8 +110,9 @@ def run(
     plan_hash_now=H_A,
     assignees=(OWNER,),
     approvers=frozenset({OWNER_ID}),
+    snapshot: ApproverSnapshot | None = None,
 ) -> sp.StageStatus:
-    """Evaluate with the owner (``OWNER_ID``) as a listed approver; pass ``approvers=`` to change that."""
+    """Evaluate with the owner (``OWNER_ID``) as a listed approver; pass ``approvers=`` or ``snapshot=`` to change that."""
     return sp.evaluate(
         9,
         comments,
@@ -117,7 +121,7 @@ def run(
         plan_hash_now=plan_hash_now,
         host_login=HOST,
         assignees=assignees,
-        approvers=approvers,
+        snapshot=ApproverSnapshot.static(approvers) if snapshot is None else snapshot,
         approval_label=LABEL,
     )
 
@@ -202,7 +206,7 @@ def test_recorded_files_load_and_a_plan_less_issue_has_no_plan_reply() -> None:
         plan_hash_now=None,
         host_login="ironbelly",
         assignees=("ironbelly",),
-        approvers=frozenset(),
+        snapshot=ApproverSnapshot.static(frozenset()),
         approval_label=LABEL,
     )
     assert (status.state, status.approved, status.key) == ("no-plan-reply", False, None)
@@ -348,9 +352,81 @@ def test_a_matching_login_with_another_account_id_is_not_enough() -> None:
 
 
 def test_the_policy_needs_a_numeric_id_in_the_approvers_set() -> None:
-    assert sp._is_allowed_actor(OWNER_ID, {OWNER_ID}) is True
-    assert sp._is_allowed_actor(OWNER_ID, set()) is False
-    assert sp._is_allowed_actor(None, {OWNER_ID}) is False
+    listed = ApproverSnapshot.static({OWNER_ID})
+    assert sp._is_allowed_actor(OWNER_ID, listed).allowed is True
+    assert (
+        sp._is_allowed_actor(OWNER_ID, ApproverSnapshot.static(set())).allowed is False
+    )
+    unusable = sp._is_allowed_actor(None, listed)
+    assert (unusable.allowed, unusable.reason) == (False, "invalid_actor")
+
+
+def _role_snapshot(
+    role_ids=frozenset(), state="ok", excluded=frozenset(), static=frozenset()
+) -> ApproverSnapshot:
+    policy = ApproverPolicy(
+        "o/r", frozenset(static), frozenset(excluded), frozenset(), role_rule="on"
+    )
+    return ApproverSnapshot(
+        policy,
+        role_ids=frozenset(role_ids) if state == "ok" else None,
+        role_state=state,
+    )
+
+
+def test_a_role_only_actor_is_refused_with_the_rule_off_and_accepted_with_it_on() -> (
+    None
+):
+    comments = [plan_reply(10, 0), approving(11, 2, uid=ROLE_ID)]
+    events = [label_event(1, 2, uid=ROLE_ID)]
+    off = run(comments, events, approvers=frozenset({OWNER_ID}))
+    assert off.label.reason == "actor-not-allowed" and not off.label.accepted
+    assert off.comment.reason == "author-not-allowed" and not off.comment.accepted
+    assert (off.label.approver_source, off.label.approver_detail) == (
+        "none",
+        "not_member",
+    )
+    assert off.comment.approver_detail == "not_member"
+    on = run(comments, events, snapshot=_role_snapshot({ROLE_ID}))
+    assert on.label.accepted and on.comment.accepted and on.approved
+    assert (on.label.approver_source, on.comment.approver_source) == ("role", "role")
+
+
+def test_an_unreadable_roster_refuses_a_role_only_actor_and_keeps_a_static_one() -> (
+    None
+):
+    snap = _role_snapshot(state="unreadable", static={OWNER_ID})
+    role_only = run(
+        [plan_reply(10, 0), approving(11, 2, uid=ROLE_ID)],
+        [label_event(1, 2, uid=ROLE_ID)],
+        snapshot=snap,
+    )
+    assert role_only.label.reason == "actor-not-allowed"
+    assert role_only.comment.reason == "author-not-allowed"
+    assert role_only.label.approver_detail == "roles_unreadable"
+    assert role_only.comment.approver_detail == "roles_unreadable"
+    static = run(
+        [plan_reply(10, 0), approving(11, 2)], [label_event(1, 2)], snapshot=snap
+    )
+    assert static.label.accepted and static.comment.accepted
+    assert static.label.approver_source == "static"
+
+
+def test_an_excluded_id_is_refused_on_both_channels_whatever_its_role_or_file() -> None:
+    snap = _role_snapshot(
+        {ROLE_ID, OWNER_ID}, excluded={ROLE_ID, OWNER_ID}, static={OWNER_ID}
+    )
+    for uid in (ROLE_ID, OWNER_ID):
+        status = run(
+            [plan_reply(10, 0), approving(11, 2, uid=uid)],
+            [label_event(1, 2, uid=uid)],
+            snapshot=snap,
+        )
+        assert status.label.reason == "actor-not-allowed"
+        assert status.comment.reason == "author-not-allowed"
+        assert status.label.approver_detail == "excluded"
+        assert status.comment.approver_detail == "excluded"
+        assert not status.approved
 
 
 def test_comment_before_the_plan_reply_does_not_count() -> None:
@@ -397,7 +473,7 @@ def test_missing_edit_evidence_fails_closed() -> None:
         plan_hash_now=H_A,
         host_login=HOST,
         assignees=(OWNER,),
-        approvers=frozenset({OWNER_ID}),
+        snapshot=ApproverSnapshot.static(frozenset({OWNER_ID})),
         approval_label=LABEL,
     )
     assert status.comment.reason == "edit-unknown" and not status.approved
@@ -561,7 +637,7 @@ def _run_field(comments, events) -> sp.StageStatus:
         plan_hash_now=H_A,
         host_login=HOST,
         assignees=(OWNER,),
-        approvers=frozenset({APPROVER_ID}),
+        snapshot=ApproverSnapshot.static(frozenset({APPROVER_ID})),
         approval_label=FIELD_LABEL,
     )
 
diff --git a/tests/issue_pipeline/test_stage_status.py b/tests/issue_pipeline/test_stage_status.py
index 1f876d481..20c7be4ce 100644
--- a/tests/issue_pipeline/test_stage_status.py
+++ b/tests/issue_pipeline/test_stage_status.py
@@ -6,6 +6,7 @@ import json
 import re
 import shutil
 import subprocess
+from datetime import datetime, timezone
 from pathlib import Path
 
 import pytest
@@ -15,7 +16,9 @@ from superclaude.cli.issue_pipeline import approval_record, plan_hash, reads
 from superclaude.cli.issue_pipeline import cli as cli_mod
 from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
 from superclaude.cli.issue_watch import github as gh
+from superclaude.cli.issue_watch.predicates import ApproverPolicy
 from superclaude.cli.issue_watch.runner import CommandResult
+from tests.issue_watch.conftest import FakeClock
 
 pytestmark = pytest.mark.skipif(
     shutil.which("jq") is None, reason="jq is needed to run the projections"
@@ -50,8 +53,20 @@ EXPECTED_KEYS = {
     "adoption_state",
     "row_state",
     "row_evidence_count",
+    "approver_role_state",
+    "approver_evidence_read_at",
+    "launch_account",
+    "approver_evidence",
+}
+CHANNEL_KEYS = {
+    "accepted",
+    "reason",
+    "evidence_id",
+    "actor_id",
+    "actor_is_host_login",
+    "approver_source",
+    "approver_detail",
 }
-CHANNEL_KEYS = {"accepted", "reason", "evidence_id", "actor_id", "actor_is_host_login"}
 VOCAB = {
     "no-plan-reply",
     "plan-reply-invalid",
@@ -114,6 +129,10 @@ class World:
         self.field_nodes: list[dict] = []  # G8 nodes: the Approved field events (R35)
         self.edited: dict[int, str] = {}
         self.argvs: list[list[str]] = []
+        self.timeouts: list[float] = []
+        # collaborator-list replies by permission: rows (one page), a CommandResult or
+        # a callable (argv) -> CommandResult; unset means the call is not scripted.
+        self.roles: dict[str, object] = {}
         self._next = 100
 
     def _id(self) -> int:
@@ -203,10 +222,22 @@ class World:
 
     def run(self, argv, timeout, *, cwd=None) -> CommandResult:
         self.argvs.append(list(argv))
+        self.timeouts.append(timeout)
         named = self.named_repo(argv)
         assert named in (None, self.repo), (
             f"{named} was read from the {self.repo} world"
         )
+        if any(a.endswith("/collaborators") for a in argv):
+            permission = next(a[11:] for a in argv if a.startswith("permission="))
+            reply = self.roles[permission]
+            if callable(reply):
+                return reply(argv)
+            if isinstance(reply, CommandResult):
+                return reply
+            return ok(
+                "HTTP/2.0 200 OK\ncontent-type: application/json\n\n"
+                + json.dumps(reply)
+            )
         if argv[:3] == ["gh", "api", "graphql"] and "timelineItems" in argv[4]:
             # The Approved field events (R35): none in these tests.
             return ok(
@@ -299,12 +330,15 @@ def invoke(
     label: str = LABEL,
     repo: str = REPO,
     config_repo: str | None = None,
+    policy: ApproverPolicy | None = None,
 ):
+    if policy is None:
+        policy = ApproverPolicy(repo, frozenset(approvers), frozenset(), frozenset())
     monkeypatch.setattr(cli_mod, "_make_runner", lambda: world)
     monkeypatch.setattr(
         cli_mod,
         "_load_stage_inputs",
-        lambda path: (label, approvers, config_repo or repo),
+        lambda path: (label, policy, config_repo or repo),
     )
     return CliRunner().invoke(
         issue_pipeline_group,
@@ -313,7 +347,11 @@ def invoke(
 
 
 def assert_closed(out: dict) -> None:
-    assert set(out) == EXPECTED_KEYS
+    # role_read_kind appears only when the roster could not be read
+    assert set(out) - {"role_read_kind"} == EXPECTED_KEYS
+    assert ("role_read_kind" in out) == (
+        out["approver_role_state"] in ("unreadable", "rate_limited")
+    )
     assert set(out["approvals"]) == {"label", "comment"}
     for channel in out["approvals"].values():
         assert set(channel) == CHANNEL_KEYS
@@ -339,6 +377,7 @@ def status(
     plan_dir: Path,
     *extra: str,
     approvers=frozenset({APPROVER_ID}),
+    policy: ApproverPolicy | None = None,
 ) -> dict:
     result = invoke(
         world,
@@ -349,6 +388,7 @@ def status(
         "plan.md",
         *extra,
         approvers=approvers,
+        policy=policy,
     )
     assert result.exit_code == 0, result.output
     out = json.loads(result.output)
@@ -832,12 +872,17 @@ def test_load_stage_inputs_removes_the_excluded_ids_from_the_approvers_file(
 ) -> None:
     config = _write_config(tmp_path, approval_excluded_ids=[222])
     (tmp_path / "approvers").write_text("111\n222\n")  # the file keeps its 0600 mode
-    _label, approvers, repo = cli_mod._load_stage_inputs(config)
-    assert approvers == frozenset({111}) and repo == REPO
+    _label, policy, repo = cli_mod._load_stage_inputs(config)
+    # the file keeps both ids; the exclusion is the policy's, applied by the verdict
+    assert policy.static_ids == frozenset({111, 222}) and repo == REPO
+    assert policy.excluded_ids == frozenset({222})
+    assert not isinstance(policy, frozenset)
     (tmp_path / "plain").mkdir()  # no exclusions: both ids stay
     plain = _write_config(tmp_path / "plain")
     (tmp_path / "plain" / "approvers").write_text("111\n222\n")
-    assert cli_mod._load_stage_inputs(plain)[1] == frozenset({111, 222})
+    plain_policy = cli_mod._load_stage_inputs(plain)[1]
+    assert plain_policy.static_ids == frozenset({111, 222})
+    assert plain_policy.excluded_ids == frozenset() and plain_policy.role_rule == "off"
 
 
 def test_an_excluded_id_in_the_approvers_file_approves_on_neither_channel(
@@ -877,3 +922,210 @@ def test_a_repo_that_matches_the_configs_is_accepted(
     result = _stage_cli(world, monkeypatch, config, "--repo", OTHER.lower())
     assert result.exit_code == 0, result.output
     assert world.argvs
+
+
+# --- approver roles on the plan-approval route (issue 753, Task 7) ----------------------
+
+ROLE_ID = 999  # holds maintain on the repository; not in the approvers file
+ROLE_POLICY = ApproverPolicy(
+    REPO, frozenset({APPROVER_ID}), frozenset(), frozenset(), role_rule="on"
+)
+ROLE_FAIL_403 = CommandResult(
+    ("gh",),
+    1,
+    "",
+    "gh: Must have push access to view repository collaborators. (HTTP 403)\n",
+    False,
+    None,
+    0.0,
+)
+INCLUDE_HEAD = "HTTP/2.0 200 OK\ncontent-type: application/json\n\n"
+
+
+def _holder(uid: int, role: str = "maintain") -> dict:
+    return {
+        "id": uid,
+        "type": "User",
+        "role_name": role,
+        "permissions": {"admin": role == "admin", "maintain": role == "maintain"},
+    }
+
+
+def _role_world(plan_dir: Path, uid: int = ROLE_ID, **roles: object) -> World:
+    """An approval by account ``uid`` on both channels; ``roles`` scripts the roster."""
+    world = World()
+    world.plan_reply(plan_sha(plan_dir))
+    world.comment("approved", T1, login="role-user", uid=uid)
+    world.label("labeled", T1, login="role-user", uid=uid)
+    world.roles = {"maintain": [_holder(ROLE_ID)], "admin": []} | roles
+    return world
+
+
+def test_a_role_only_actor_is_refused_with_the_rule_off_and_accepted_with_it_on(
+    monkeypatch, plan_dir: Path
+) -> None:
+    off = status(_role_world(plan_dir), monkeypatch, plan_dir)
+    assert off["approved"] is False
+    assert off["approvals"]["comment"]["reason"] == "author-not-allowed"
+    assert off["approvals"]["label"]["reason"] == "actor-not-allowed"
+    assert off["approver_role_state"] == "off"
+    world = _role_world(plan_dir)
+    on = status(world, monkeypatch, plan_dir, policy=ROLE_POLICY)
+    assert on["approved"] is True
+    for channel in ("comment", "label"):
+        assert on["approvals"][channel]["accepted"] is True
+        assert on["approvals"][channel]["approver_source"] == "role"
+    assert any(a[4].endswith("/collaborators") for a in world.argvs if len(a) > 4)
+
+
+def test_a_readable_roster_is_reported_with_its_read_time(
+    monkeypatch, plan_dir: Path
+) -> None:
+    out = status(_role_world(plan_dir), monkeypatch, plan_dir, policy=ROLE_POLICY)
+    assert out["approver_role_state"] == "ok"
+    assert out["approver_evidence"] == "verb_snapshot"
+    assert re.fullmatch(
+        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", out["approver_evidence_read_at"]
+    )
+    assert "role_read_kind" not in out
+
+
+def test_a_plain_403_on_the_list_is_unreadable_cannot_list_and_exits_zero(
+    monkeypatch, plan_dir: Path
+) -> None:
+    world = _role_world(plan_dir, maintain=ROLE_FAIL_403)
+    result = invoke(
+        world,
+        monkeypatch,
+        "--plan-dir",
+        str(plan_dir),
+        "--plan-file",
+        "plan.md",
+        policy=ROLE_POLICY,
+    )
+    assert result.exit_code == 0, result.output
+    out = json.loads(result.output)
+    assert_closed(out)
+    assert out["approver_role_state"] == "unreadable"
+    assert out["role_read_kind"] == "cannot_list"
+    assert out["approver_evidence_read_at"] is None
+    assert out["approver_evidence"] == "verb_snapshot"
+
+
+def test_an_unreadable_roster_refuses_a_role_only_actor_and_keeps_a_static_one(
+    monkeypatch, plan_dir: Path
+) -> None:
+    refused = status(
+        _role_world(plan_dir, maintain=ROLE_FAIL_403),
+        monkeypatch,
+        plan_dir,
+        policy=ROLE_POLICY,
+    )
+    assert refused["approved"] is False
+    assert refused["approvals"]["comment"]["reason"] == "author-not-allowed"
+    assert refused["approvals"]["label"]["reason"] == "actor-not-allowed"
+    for channel in ("comment", "label"):
+        assert refused["approvals"][channel]["approver_detail"] == "roles_unreadable"
+    kept = status(
+        _role_world(plan_dir, uid=APPROVER_ID, maintain=ROLE_FAIL_403),
+        monkeypatch,
+        plan_dir,
+        policy=ROLE_POLICY,
+    )
+    assert kept["approved"] is True
+    assert kept["approvals"]["label"]["approver_source"] == "static"
+
+
+def test_an_excluded_id_is_refused_on_both_channels_whatever_its_role_or_file(
+    monkeypatch, plan_dir: Path
+) -> None:
+    policy = ApproverPolicy(
+        REPO,
+        frozenset({APPROVER_ID, ROLE_ID}),
+        frozenset({APPROVER_ID, ROLE_ID}),
+        frozenset(),
+        role_rule="on",
+    )
+    for uid in (ROLE_ID, APPROVER_ID):
+        out = status(
+            _role_world(plan_dir, uid=uid), monkeypatch, plan_dir, policy=policy
+        )
+        assert out["approved"] is False
+        assert out["approvals"]["comment"]["reason"] == "author-not-allowed"
+        assert out["approvals"]["label"]["reason"] == "actor-not-allowed"
+        assert out["approvals"]["label"]["approver_detail"] == "excluded"
+        assert out["approvals"]["comment"]["approver_detail"] == "excluded"
+
+
+def _two_page_world(plan_dir: Path, clock: FakeClock, second: CommandResult) -> World:
+    """Page 1 of the maintain list is full; ``second`` answers page 2. Each call costs 35 s."""
+
+    def page(argv) -> CommandResult:
+        clock.advance(35)
+        if int(next(a[5:] for a in argv if a.startswith("page="))) != 1:
+            return second
+        rows = [_holder(i) for i in range(1, gh.PAGE_SIZE + 1)]
+        return ok(INCLUDE_HEAD + json.dumps(rows))
+
+    world = World()
+    world.plan_reply(plan_sha(plan_dir))
+    world.roles = {"maintain": page, "admin": []}
+    return world
+
+
+def _role_timeouts(world: World) -> list[float]:
+    return [
+        t
+        for argv, t in zip(world.argvs, world.timeouts)
+        if any(a.endswith("/collaborators") for a in argv)
+    ]
+
+
+def _run_status(world: World, clock: FakeClock, plan_dir: Path) -> dict:
+    return cli_mod._stage_status(
+        ISSUE,
+        world,
+        LABEL,
+        ROLE_POLICY,
+        None,
+        plan_dir,
+        ["plan.md"],
+        REPO,
+        clock_now=clock.now,
+    )
+
+
+def test_the_role_read_has_one_total_of_sixty_seconds_across_its_pages(
+    plan_dir: Path,
+) -> None:
+    clock = FakeClock(datetime(2026, 12, 3, 12, 0, 0, tzinfo=timezone.utc))
+    timed_out = CommandResult(("gh",), None, "", "", True, None, 0.0)
+    world = _two_page_world(plan_dir, clock, timed_out)
+    out = _run_status(world, clock, plan_dir)
+    assert _role_timeouts(world) == [60, 25]  # the second page gets what is left
+    assert out["approver_role_state"] == "unreadable"
+    assert out["role_read_kind"] == "gh_timeout"
+
+
+def test_a_third_call_after_the_total_is_spent_never_starts(plan_dir: Path) -> None:
+    clock = FakeClock(datetime(2026, 12, 3, 12, 0, 0, tzinfo=timezone.utc))
+    full_page_two = ok(
+        INCLUDE_HEAD
+        + json.dumps([_holder(i) for i in range(1001, 1001 + gh.PAGE_SIZE)])
+    )
+    world = _two_page_world(plan_dir, clock, full_page_two)
+    out = _run_status(world, clock, plan_dir)
+    assert _role_timeouts(world) == [60, 25]  # no third call was made
+    assert out["approver_role_state"] == "unreadable"
+    assert out["role_read_kind"] == "budget_exhausted"
+
+
+def test_stage_status_with_no_owner_account_id_prints_launch_account_unknown(
+    monkeypatch, plan_dir: Path
+) -> None:
+    world = World()
+    world.plan_reply(plan_sha(plan_dir))
+    assert status(world, monkeypatch, plan_dir)["launch_account"] == "unknown"
+    known = ApproverPolicy(REPO, frozenset({APPROVER_ID}), frozenset(), frozenset({1}))
+    out = status(world, monkeypatch, plan_dir, policy=known)
+    assert out["launch_account"] == "known"

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep floor over src and tests): the diff changes stage_predicates._is_allowed_actor (now returns a Verdict), ChannelResult (two new defaulted fields), _label_channel, _comment_channel and evaluate (take snapshot instead of approvers), and in issue_pipeline/cli.py _load_stage_inputs (returns a policy), _stage_status, _channel and the stage-status result keys. Dependents not in the diff: src/superclaude/cli/issue_pipeline/claim_status.py (own membership path, moved by plan Task 8), tests/issue_pipeline/test_stage_predicates.py and test_stage_status.py are in the diff; tests/issue_pipeline/test_claim_status.py unaffected. docs/designs/issue-watcher-status-pipelines.md describes these (plan Task 15).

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
