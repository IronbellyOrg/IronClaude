f20579ae697b9e183ba980251f714840dbd78819
Review one task for spec compliance.

Task brief: ## Task 14: Add the cross-consumer parity matrix and the single-membership-path scan

Depends on: Task 7, Task 8, Task 9, Task 11, Task 12

Create `tests/issue_pipeline/test_membership_parity.py` and `tests/issue_watch/test_membership_single_path.py`. Source sections: 8 (T-PAR table, T-ONE), FR-003, AC-003.1, AC-008.1, AC-009.1, part 3 (R2-03, R2-04); T-PAR, T-ONE, T-OFF.

- The parity test builds one roles-on, readable snapshot (`owner_account_id` 1 as launch account, excluded {9}) and runs this actor table through `predicates.approval_of`, `predicates.implement_mover`, `predicates.verdict`, the `stage_predicates` label channel and comment channel, and `claim_status` (scripted `FakeRunner`), asserting the same allow or deny and the same verdict reason: 11 static only gives allowed with source `static`; 12 maintain gives allowed `role`; 13 admin gives allowed `role`; 14 with role name `write` gives `not_member`; 9 static and admin gives `excluded`; 1 launch account with admin and not listed gives `launch_account`; 1 hand-listed gives allowed `static`; 12 with an unreadable roster gives `roles_unreadable`; 11 with an unreadable roster gives allowed `static`; 12 with the rule off gives `not_member`. Every one of these rows is also run with the rule off, where only the role-dependent rows change (rows with a role-only actor give `not_member`).
- The invalid-id rows (`True`, 0, -5, `None`) are run as typed inputs through `approval_of`, `implement_mover`, `verdict` and the stage channels, each giving `invalid_actor`; for `claim_status` they are asserted as refused at parse time with `ClaimRefused`, because `_pos_int` and `_event` reject them before any verdict (`github.py:657-660`, `github.py:852-855`). Bots and deleted actors are refused by each consumer's own type checks before the verdict.
- The scan test parses every module under `src/superclaude/cli/issue_watch/` and `src/superclaude/cli/issue_pipeline/` with `ast` and fails on a comparison `x in approvers` and on a subtraction whose right operand is `config.approval_excluded_ids` anywhere except `predicates.py`. Prove it fails on a synthetic source, as `tests/issue_watch/test_module_boundaries.py` does. It is a heuristic guard.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T14.AC1: The parity test passes for every row, with the rule on and with it off, and fails if any one consumer is changed to keep a private membership test (demonstrated by a synthetic negative in the scan test).
T14.AC2: The scan finds nothing in the current tree (so `roster_report` and the cycle contain no such expression) and fails on the synthetic sources `if actor in approvers:` and `ids = file_ids - config.approval_excluded_ids`.
T14.AC3: The whole of `tests/issue_watch` and `tests/issue_pipeline` and `make lint` pass.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: f20579ae697b9e183ba980251f714840dbd78819
Diff against the start snapshot: (reviewed tree df8daf469bd079b6c512ec40a758d47444b14dad; touched files: tests/issue_pipeline/test_membership_parity.py, tests/issue_watch/test_membership_single_path.py)
diff --git a/tests/issue_pipeline/test_membership_parity.py b/tests/issue_pipeline/test_membership_parity.py
new file mode 100644
index 000000000..4b6445916
--- /dev/null
+++ b/tests/issue_pipeline/test_membership_parity.py
@@ -0,0 +1,433 @@
+"""Issue 753, plan Task 14: every approval consumer decides through one membership path.
+
+One actor table is run through ``predicates.verdict``, ``predicates.approval_of``,
+``predicates.implement_mover``, the label and comment channels of
+``stage_predicates.evaluate`` and ``claim_status.claim_status`` (scripted ``FakeRunner``).
+Each must give the same allow or deny and the same verdict reason, with the role rule on
+and with it off. Invalid ids give ``invalid_actor`` in the typed consumers and are refused
+at parse time by ``claim_status``. The single-path scan is in
+``tests/issue_watch/test_membership_single_path.py``.
+"""
+
+from __future__ import annotations
+
+from dataclasses import dataclass
+
+import pytest
+
+from superclaude.cli.issue_pipeline import claim_status, stage_predicates
+from superclaude.cli.issue_pipeline.stage_predicates import CommentFact, PlanMarker
+from superclaude.cli.issue_watch import github as gh
+from superclaude.cli.issue_watch import predicates
+from superclaude.cli.issue_watch.predicates import (
+    ApproverPolicy,
+    ApproverSnapshot,
+    CommentEdit,
+    EditEvidence,
+    LabelEvent,
+    StatusEvent,
+)
+from tests.issue_watch.conftest import (
+    CYCLE_NOW,
+    FIXED_NOW,
+    OWN_LOGIN,
+    T_APPROVED,
+    T_TRIGGER,
+    FakeClock,
+    GhWorld,
+    default_events,
+    label_event,
+    make_config,
+    result,
+    role_reply,
+)
+
+EXCLUDED = frozenset({9})
+LAUNCH = frozenset({1})
+N = 9
+PROJECT = "PVT_parity"
+PLAN_HASH = "a" * 64
+ROLE_FAIL_403 = result(
+    stderr="gh: Must have push access to view repository collaborators. (HTTP 403)\n",
+    returncode=1,
+)
+
+Expect = tuple[bool, str, str]  # allowed, verdict reason, verdict source
+
+
+@dataclass(frozen=True)
+class Row:
+    name: str
+    actor: int
+    static: frozenset[int]
+    maintain: tuple[int, ...] = ()
+    admin: tuple[int, ...] = ()
+    write: tuple[int, ...] = ()
+    readable: bool = True
+    on: Expect = (False, "not_member", "none")
+    off: Expect = (False, "not_member", "none")
+
+    @property
+    def role_ids(self) -> frozenset[int]:
+        return frozenset({*self.maintain, *self.admin})
+
+
+ALLOWED_STATIC: Expect = (True, "allowed", "static")
+ALLOWED_ROLE: Expect = (True, "allowed", "role")
+NOT_MEMBER: Expect = (False, "not_member", "none")
+
+ROWS = [
+    Row("static_only", 11, frozenset({11}), on=ALLOWED_STATIC, off=ALLOWED_STATIC),
+    Row(
+        "maintain", 12, frozenset({11}), maintain=(12,), on=ALLOWED_ROLE, off=NOT_MEMBER
+    ),
+    Row("admin", 13, frozenset({11}), admin=(13,), on=ALLOWED_ROLE, off=NOT_MEMBER),
+    Row("write_role", 14, frozenset({11}), maintain=(12,), write=(14,)),
+    Row(
+        "excluded_static_and_admin",
+        9,
+        frozenset({9}),
+        admin=(9,),
+        on=(False, "excluded", "none"),
+        off=(False, "excluded", "none"),
+    ),
+    Row(
+        "launch_account_admin_not_listed",
+        1,
+        frozenset({11}),
+        admin=(1,),
+        on=(False, "launch_account", "none"),
+        off=(False, "launch_account", "none"),
+    ),
+    Row(
+        "launch_account_hand_listed",
+        1,
+        frozenset({1}),
+        admin=(1,),
+        on=ALLOWED_STATIC,
+        off=ALLOWED_STATIC,
+    ),
+    Row(
+        "maintain_roster_unreadable",
+        12,
+        frozenset({11}),
+        maintain=(12,),
+        readable=False,
+        on=(False, "roles_unreadable", "none"),
+        off=NOT_MEMBER,
+    ),
+    Row(
+        "static_roster_unreadable",
+        11,
+        frozenset({11}),
+        readable=False,
+        on=ALLOWED_STATIC,
+        off=ALLOWED_STATIC,
+    ),
+]
+CASES = [
+    pytest.param(r, rule, id=f"{r.name}-{rule}") for r in ROWS for rule in ("on", "off")
+]
+BAD_IDS = [
+    pytest.param(True, id="True"),
+    pytest.param(0, id="0"),
+    pytest.param(-5, id="-5"),
+    pytest.param(None, id="None"),
+]
+INVALID: Expect = (False, "invalid_actor", "none")
+
+
+def expected(row: Row, rule: str) -> Expect:
+    return row.on if rule == "on" else row.off
+
+
+def policy_of(static: frozenset[int], rule: str) -> ApproverPolicy:
+    return ApproverPolicy("o/r", static, EXCLUDED, LAUNCH, role_rule=rule)
+
+
+def snapshot_of(row: Row, rule: str) -> ApproverSnapshot:
+    policy = policy_of(row.static, rule)
+    if rule == "off":
+        return ApproverSnapshot(policy)
+    if not row.readable:
+        return ApproverSnapshot(
+            policy, role_state="unreadable", role_read_kind="cannot_list"
+        )
+    return ApproverSnapshot(
+        policy, role_ids=row.role_ids, role_state="ok", read_at=CYCLE_NOW
+    )
+
+
+def invalid_snapshot() -> ApproverSnapshot:
+    return ApproverSnapshot(
+        policy_of(frozenset({11}), "on"),
+        role_ids=frozenset({12}),
+        role_state="ok",
+    )
+
+
+def label_events(actor: object, **over: object) -> list[LabelEvent]:
+    kw = dict(actor_login="p", actor_type="User")
+    kw.update(over)
+    return [
+        LabelEvent(1, "labeled", "t", 2001, "author", "User", T_TRIGGER),
+        LabelEvent(2, "labeled", "a", actor, created_at=T_APPROVED, **kw),  # type: ignore[arg-type]
+    ]
+
+
+def approve(snap: ApproverSnapshot, actor: object, **over: object):
+    return predicates.approval_of(
+        label_events(actor, **over),
+        labels_now=["t", "a"],
+        trigger_label="t",
+        approval_label="a",
+        snapshot=snap,
+        store_created_at=FIXED_NOW,
+    )
+
+
+def status_event(actor: object, **over: object) -> StatusEvent:
+    kw: dict[str, object] = dict(
+        created_at=T_APPROVED,
+        status="Implement",
+        previous_status="In review",
+        automated=False,
+        actor_id=actor,
+        actor_type="User",
+        actor_login="p",
+        project_id=PROJECT,
+    )
+    kw.update(over)
+    return StatusEvent(**kw)  # type: ignore[arg-type]
+
+
+def mover(snap: ApproverSnapshot, actor: object, **over: object):
+    return predicates.implement_mover([status_event(actor, **over)], PROJECT, snap)
+
+
+REPLY = CommentFact(
+    50,
+    OWN_LOGIN,
+    1001,
+    "User",
+    FIXED_NOW,
+    None,
+    None,
+    None,
+    PlanMarker("rec", PLAN_HASH),
+)
+EDITS = EditEvidence(
+    FIXED_NOW,
+    None,
+    (
+        CommentEdit(50, OWN_LOGIN, FIXED_NOW, None),
+        CommentEdit(60, "p", T_APPROVED, None),
+    ),
+)
+
+
+def stage(snap: ApproverSnapshot, actor: object, channel: str, **over: object):
+    """The ``label`` or ``comment`` channel result of ``evaluate`` for one actor."""
+    if channel == "label":
+        kw = dict(actor_login="p", actor_type="User")
+        kw.update(over)
+        events = [LabelEvent(2, "labeled", "a", actor, created_at=T_APPROVED, **kw)]  # type: ignore[arg-type]
+        comments = [REPLY]
+    else:
+        kw = dict(author_login="p", author_type="User")
+        kw.update(over)
+        events = []
+        comments = [
+            REPLY,
+            CommentFact(
+                60,
+                created_at=T_APPROVED,
+                author_id=actor,
+                approval_form="short",  # type: ignore[arg-type]
+                approval_record_id=None,
+                approval_hash=None,
+                plan_marker=None,
+                **kw,
+            ),  # type: ignore[arg-type]
+        ]
+    status = stage_predicates.evaluate(
+        N,
+        comments,
+        events,
+        EDITS,
+        plan_hash_now=PLAN_HASH,
+        host_login=OWN_LOGIN,
+        assignees=(),
+        snapshot=snap,
+        approval_label="a",
+    )
+    return getattr(status, channel)
+
+
+# --- the table through every consumer ------------------------------------------------
+
+
+@pytest.mark.parametrize(("row", "rule"), CASES)
+def test_verdict(row: Row, rule: str) -> None:
+    v = predicates.verdict(snapshot_of(row, rule), row.actor)
+    assert (v.allowed, v.reason, v.source) == expected(row, rule)
+
+
+@pytest.mark.parametrize(("row", "rule"), CASES)
+def test_approval_of_agrees(row: Row, rule: str) -> None:
+    allowed, reason, source = expected(row, rule)
+    res = approve(snapshot_of(row, rule), row.actor)
+    assert res.approved is allowed
+    assert res.approver_detail == reason
+    assert res.approver_source == (source if allowed else None)
+
+
+@pytest.mark.parametrize(("row", "rule"), CASES)
+def test_implement_mover_agrees(row: Row, rule: str) -> None:
+    allowed, reason, source = expected(row, rule)
+    res = mover(snapshot_of(row, rule), row.actor)
+    assert (res.reason is None) is allowed
+    assert res.verdict is not None
+    assert (res.verdict.allowed, res.verdict.reason, res.verdict.source) == (
+        allowed,
+        reason,
+        source,
+    )
+    if not allowed:
+        assert res.reason == predicates.IMPLEMENT_MOVER_UNAUTHORIZED
+
+
+@pytest.mark.parametrize("channel", ["label", "comment"])
+@pytest.mark.parametrize(("row", "rule"), CASES)
+def test_stage_channels_agree(row: Row, rule: str, channel: str) -> None:
+    allowed, reason, source = expected(row, rule)
+    res = stage(snapshot_of(row, rule), row.actor, channel)
+    assert res.accepted is allowed
+    assert res.approver_detail == reason
+    assert res.approver_source == source
+
+
+def claim_world(
+    tmp_path, row: Row, rule: str, actor: object, **config_over: object
+) -> tuple[GhWorld, claim_status.ClaimInputs]:
+    cfg = make_config(tmp_path, **config_over)
+    approval = label_event(
+        2, "labeled", cfg.approval_label, T_APPROVED, actor_id=actor, actor_login="p"
+    )
+    world = GhWorld(FakeClock(CYCLE_NOW), cfg).issue(
+        N, events=[default_events(cfg)[0], approval]
+    )
+
+    def holder(uid: int, role: str) -> dict:
+        return {
+            "id": uid,
+            "type": "User",
+            "role_name": role,
+            "permissions": {
+                "admin": role == "admin",
+                "maintain": role in ("admin", "maintain"),
+            },
+        }
+
+    lists = {
+        "maintain": [holder(u, "maintain") for u in row.maintain]
+        + [holder(u, "write") for u in row.write],
+        "admin": [holder(u, "admin") for u in row.admin],
+    }
+    for permission, rows in lists.items():
+        argv = tuple(gh.argv_role_holders(cfg.repo, permission, 1))
+        reply = role_reply(rows, ["content-type: application/json"], argv=argv)
+        if permission == "maintain" and not row.readable:
+            reply = ROLE_FAIL_403
+        world.runner.script[argv] = reply
+    policy = ApproverPolicy(cfg.repo, row.static, EXCLUDED, LAUNCH, role_rule=rule)
+    inputs = claim_status.ClaimInputs(
+        cfg.trigger_label, cfg.approval_label, policy, cfg.project_id, FIXED_NOW
+    )
+    return world, inputs
+
+
+def run_claim(
+    world: GhWorld, inputs: claim_status.ClaimInputs
+) -> claim_status.ClaimStatus:
+    return claim_status.claim_status(
+        N, world.runner, inputs, world.config.repo, lambda: 10.0, now=lambda: CYCLE_NOW
+    )
+
+
+@pytest.mark.parametrize(("row", "rule"), CASES)
+def test_claim_status_agrees(tmp_path, row: Row, rule: str) -> None:
+    allowed, reason, source = expected(row, rule)
+    world, inputs = claim_world(tmp_path, row, rule, row.actor)
+    out = run_claim(world, inputs)
+    assert (out.approval == claim_status.ACCEPTED) is allowed
+    assert out.approver_detail == reason
+    assert out.approver_source == (source if allowed else None)
+    assert not world.runner.unexpected, world.runner.unexpected
+
+
+def test_the_rule_off_changes_only_the_role_dependent_rows() -> None:
+    changed = {r.name for r in ROWS if r.on != r.off}
+    assert changed == {"maintain", "admin", "maintain_roster_unreadable"}
+    assert all(r.off[2] != "role" for r in ROWS)
+
+
+# --- invalid ids ----------------------------------------------------------------------
+
+
+@pytest.mark.parametrize("bad", BAD_IDS)
+def test_invalid_ids_give_invalid_actor_in_every_typed_consumer(bad: object) -> None:
+    snap = invalid_snapshot()
+    v = predicates.verdict(snap, bad)
+    assert (v.allowed, v.reason, v.source) == INVALID
+    res = approve(snap, bad)
+    assert res.approved is False and res.approver_detail == "invalid_actor"
+    mv = mover(snap, bad)
+    assert (
+        mv.reason == predicates.IMPLEMENT_MOVER_UNAUTHORIZED and mv.verdict is not None
+    )
+    assert mv.verdict.reason == "invalid_actor"
+    for channel in ("label", "comment"):
+        ch = stage(snap, bad, channel)
+        assert ch.accepted is False and ch.approver_detail == "invalid_actor"
+
+
+@pytest.mark.parametrize("bad", BAD_IDS)
+def test_claim_status_refuses_invalid_ids_at_parse_time(tmp_path, bad: object) -> None:
+    # a real (REST) approval label: ``_event`` needs a positive int actor id for every row
+    world, inputs = claim_world(
+        tmp_path, ROWS[0], "on", bad, approval_label="plan-approved"
+    )
+    with pytest.raises(claim_status.ClaimRefused):
+        run_claim(world, inputs)
+
+
+def test_claim_status_field_event_with_no_actor_id_is_invalid_actor(tmp_path) -> None:
+    """The Approved field path maps a null ``databaseId`` to 0, so the verdict refuses it."""
+    world, inputs = claim_world(tmp_path, ROWS[0], "on", None)
+    out = run_claim(world, inputs)
+    assert out.approval != claim_status.ACCEPTED
+    assert out.approver_detail == "invalid_actor"
+
+
+@pytest.mark.parametrize(
+    "over",
+    [
+        pytest.param({"actor_type": "Bot", "actor_login": "x[bot]"}, id="bot"),
+        pytest.param({"actor_type": None, "actor_login": None}, id="deleted"),
+    ],
+)
+def test_bots_and_deleted_actors_are_refused_before_the_verdict(over: dict) -> None:
+    snap = invalid_snapshot()
+    res = approve(snap, 11, **over)
+    assert res.approved is False and res.approver_detail is None
+    mv = mover(snap, 11, **over)
+    assert mv.reason == predicates.IMPLEMENT_MOVER_UNAUTHORIZED and mv.verdict is None
+    label = stage(snap, 11, "label", **over)
+    assert label.accepted is False and label.approver_detail is None
+    comment_over = {
+        "author_type": over["actor_type"],
+        "author_login": over["actor_login"],
+    }
+    comment = stage(snap, 11, "comment", **comment_over)
+    assert comment.accepted is False and comment.approver_detail is None
diff --git a/tests/issue_watch/test_membership_single_path.py b/tests/issue_watch/test_membership_single_path.py
new file mode 100644
index 000000000..8fb9b12b8
--- /dev/null
+++ b/tests/issue_watch/test_membership_single_path.py
@@ -0,0 +1,81 @@
+"""Issue 753, plan Task 14 (T-ONE): approver membership has one code path.
+
+Outside ``predicates.py`` no module of ``issue_watch`` or ``issue_pipeline`` may test
+``x in approvers`` or subtract ``config.approval_excluded_ids`` from a set: those are the
+two private membership tests the snapshot replaced. The scan is a heuristic guard; it is
+proven to fail on synthetic sources so it cannot pass vacuously.
+"""
+
+from __future__ import annotations
+
+import ast
+from pathlib import Path
+
+import pytest
+
+SRC = Path(__file__).resolve().parents[2] / "src/superclaude/cli"
+PACKAGES = ("issue_watch", "issue_pipeline")
+ALLOWED = {SRC / "issue_watch" / "predicates.py"}
+
+
+def _name(node: ast.expr) -> str | None:
+    if isinstance(node, ast.Name):
+        return node.id
+    if isinstance(node, ast.Attribute):
+        return node.attr
+    return None
+
+
+def violations(source: str) -> list[tuple[int, str]]:
+    """Line and kind of every private membership test in ``source``."""
+    found: list[tuple[int, str]] = []
+    for node in ast.walk(ast.parse(source)):
+        if isinstance(node, ast.Compare):
+            for op, right in zip(node.ops, node.comparators):
+                if isinstance(op, (ast.In, ast.NotIn)) and _name(right) == "approvers":
+                    found.append((node.lineno, "in approvers"))
+        elif (
+            isinstance(node, (ast.BinOp, ast.AugAssign))
+            and isinstance(node.op, ast.Sub)
+            and _name(node.right if isinstance(node, ast.BinOp) else node.value)
+            == "approval_excluded_ids"
+        ):
+            found.append((node.lineno, "- approval_excluded_ids"))
+    return found
+
+
+def modules() -> list[Path]:
+    files = [p for pkg in PACKAGES for p in sorted((SRC / pkg).rglob("*.py"))]
+    return [p for p in files if p not in ALLOWED]
+
+
+def test_the_scan_sees_the_packages() -> None:
+    names = {p.name for p in modules()}
+    assert {"cycle.py", "github.py", "claim_status.py", "stage_predicates.py"} <= names
+
+
+def test_no_module_outside_predicates_tests_membership_itself() -> None:
+    bad = [
+        f"{p.relative_to(SRC.parent.parent.parent)}:{line} {kind}"
+        for p in modules()
+        for line, kind in violations(p.read_text("utf-8"))
+    ]
+    assert bad == []
+
+
+@pytest.mark.parametrize(
+    ("source", "kind"),
+    [
+        ("if actor in approvers:\n    pass\n", "in approvers"),
+        ("if actor not in self.approvers:\n    pass\n", "in approvers"),
+        ("ids = file_ids - config.approval_excluded_ids\n", "- approval_excluded_ids"),
+        ("ids -= config.approval_excluded_ids\n", "- approval_excluded_ids"),
+    ],
+)
+def test_the_scan_fails_on_a_private_membership_test(source: str, kind: str) -> None:
+    assert [k for _, k in violations(source)] == [kind]
+
+
+def test_the_scan_ignores_unrelated_code() -> None:
+    source = "for a in approvers:\n    pass\nx = a - b\ny = 1 in other\n"
+    assert violations(source) == []

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: task creates two new test files and changes no source; no symbols changed, so there are no dependents to list. The tests read predicates.approval_of/implement_mover/verdict, stage_predicates.evaluate and claim_status.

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
