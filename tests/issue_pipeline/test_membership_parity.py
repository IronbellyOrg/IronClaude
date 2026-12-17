"""Issue 753, plan Task 14: every approval consumer decides through one membership path.

One actor table is run through ``predicates.verdict``, ``predicates.approval_of``,
``predicates.implement_mover``, the label and comment channels of
``stage_predicates.evaluate`` and ``claim_status.claim_status`` (scripted ``FakeRunner``).
Each must give the same allow or deny and the same verdict reason, with the role rule on
and with it off. Invalid ids give ``invalid_actor`` in the typed consumers and are refused
at parse time by ``claim_status``. The single-path scan is in
``tests/issue_watch/test_membership_single_path.py``.
"""

from __future__ import annotations

from dataclasses import dataclass

import pytest

from superclaude.cli.issue_pipeline import claim_status, stage_predicates
from superclaude.cli.issue_pipeline.stage_predicates import CommentFact, PlanMarker
from superclaude.cli.issue_watch import github as gh
from superclaude.cli.issue_watch import predicates
from superclaude.cli.issue_watch.predicates import (
    ApproverPolicy,
    ApproverSnapshot,
    CommentEdit,
    EditEvidence,
    LabelEvent,
    StatusEvent,
)
from tests.issue_watch.conftest import (
    CYCLE_NOW,
    FIXED_NOW,
    OWN_LOGIN,
    T_APPROVED,
    T_TRIGGER,
    FakeClock,
    GhWorld,
    default_events,
    label_event,
    make_config,
    result,
    role_reply,
)

EXCLUDED = frozenset({9})
LAUNCH = frozenset({1})
N = 9
PROJECT = "PVT_parity"
PLAN_HASH = "a" * 64
ROLE_FAIL_403 = result(
    stderr="gh: Must have push access to view repository collaborators. (HTTP 403)\n",
    returncode=1,
)

Expect = tuple[bool, str, str]  # allowed, verdict reason, verdict source


@dataclass(frozen=True)
class Row:
    name: str
    actor: int
    static: frozenset[int]
    maintain: tuple[int, ...] = ()
    admin: tuple[int, ...] = ()
    write: tuple[int, ...] = ()
    readable: bool = True
    launch_by_role: bool = True  # the default; False is the explicit opt-out
    on: Expect = (False, "not_member", "none")
    off: Expect = (False, "not_member", "none")

    @property
    def role_ids(self) -> frozenset[int]:
        return frozenset({*self.maintain, *self.admin})


ALLOWED_STATIC: Expect = (True, "allowed", "static")
ALLOWED_ROLE: Expect = (True, "allowed", "role")
NOT_MEMBER: Expect = (False, "not_member", "none")

ROWS = [
    Row("static_only", 11, frozenset({11}), on=ALLOWED_STATIC, off=ALLOWED_STATIC),
    Row(
        "maintain", 12, frozenset({11}), maintain=(12,), on=ALLOWED_ROLE, off=NOT_MEMBER
    ),
    Row("admin", 13, frozenset({11}), admin=(13,), on=ALLOWED_ROLE, off=NOT_MEMBER),
    Row("write_role", 14, frozenset({11}), maintain=(12,), write=(14,)),
    Row(
        "excluded_static_and_admin",
        9,
        frozenset({9}),
        admin=(9,),
        on=(False, "excluded", "none"),
        off=(False, "excluded", "none"),
    ),
    Row(
        "launch_account_admin_not_listed",
        1,
        frozenset({11}),
        admin=(1,),
        on=ALLOWED_ROLE,
        off=NOT_MEMBER,
    ),
    Row(
        "launch_account_admin_opted_out",
        1,
        frozenset({11}),
        admin=(1,),
        launch_by_role=False,
        on=(False, "launch_account", "none"),
        off=(False, "launch_account", "none"),
    ),
    Row(
        "launch_account_hand_listed",
        1,
        frozenset({1}),
        admin=(1,),
        on=ALLOWED_STATIC,
        off=ALLOWED_STATIC,
    ),
    Row(
        "maintain_roster_unreadable",
        12,
        frozenset({11}),
        maintain=(12,),
        readable=False,
        on=(False, "roles_unreadable", "none"),
        off=NOT_MEMBER,
    ),
    Row(
        "static_roster_unreadable",
        11,
        frozenset({11}),
        readable=False,
        on=ALLOWED_STATIC,
        off=ALLOWED_STATIC,
    ),
]
CASES = [
    pytest.param(r, rule, id=f"{r.name}-{rule}") for r in ROWS for rule in ("on", "off")
]
BAD_IDS = [
    pytest.param(True, id="True"),
    pytest.param(0, id="0"),
    pytest.param(-5, id="-5"),
    pytest.param(None, id="None"),
]
INVALID: Expect = (False, "invalid_actor", "none")


def expected(row: Row, rule: str) -> Expect:
    return row.on if rule == "on" else row.off


def policy_of(
    static: frozenset[int], rule: str, launch_by_role: bool = True
) -> ApproverPolicy:
    return ApproverPolicy(
        "o/r", static, EXCLUDED, LAUNCH, role_rule=rule, launch_by_role=launch_by_role
    )


def snapshot_of(row: Row, rule: str) -> ApproverSnapshot:
    policy = policy_of(row.static, rule, row.launch_by_role)
    if rule == "off":
        return ApproverSnapshot(policy)
    if not row.readable:
        return ApproverSnapshot(
            policy, role_state="unreadable", role_read_kind="cannot_list"
        )
    return ApproverSnapshot(
        policy, role_ids=row.role_ids, role_state="ok", read_at=CYCLE_NOW
    )


def invalid_snapshot() -> ApproverSnapshot:
    return ApproverSnapshot(
        policy_of(frozenset({11}), "on"),
        role_ids=frozenset({12}),
        role_state="ok",
    )


def label_events(actor: object, **over: object) -> list[LabelEvent]:
    kw = dict(actor_login="p", actor_type="User")
    kw.update(over)
    return [
        LabelEvent(1, "labeled", "t", 2001, "author", "User", T_TRIGGER),
        LabelEvent(2, "labeled", "a", actor, created_at=T_APPROVED, **kw),  # type: ignore[arg-type]
    ]


def approve(snap: ApproverSnapshot, actor: object, **over: object):
    return predicates.approval_of(
        label_events(actor, **over),
        labels_now=["t", "a"],
        trigger_label="t",
        approval_label="a",
        snapshot=snap,
        store_created_at=FIXED_NOW,
    )


def status_event(actor: object, **over: object) -> StatusEvent:
    kw: dict[str, object] = dict(
        created_at=T_APPROVED,
        status="Implement",
        previous_status="In review",
        automated=False,
        actor_id=actor,
        actor_type="User",
        actor_login="p",
        project_id=PROJECT,
    )
    kw.update(over)
    return StatusEvent(**kw)  # type: ignore[arg-type]


def mover(snap: ApproverSnapshot, actor: object, **over: object):
    return predicates.implement_mover([status_event(actor, **over)], PROJECT, snap)


REPLY = CommentFact(
    50,
    OWN_LOGIN,
    1001,
    "User",
    FIXED_NOW,
    None,
    None,
    None,
    PlanMarker("rec", PLAN_HASH),
)
EDITS = EditEvidence(
    FIXED_NOW,
    None,
    (
        CommentEdit(50, OWN_LOGIN, FIXED_NOW, None),
        CommentEdit(60, "p", T_APPROVED, None),
    ),
)


def stage(snap: ApproverSnapshot, actor: object, channel: str, **over: object):
    """The ``label`` or ``comment`` channel result of ``evaluate`` for one actor."""
    if channel == "label":
        kw = dict(actor_login="p", actor_type="User")
        kw.update(over)
        events = [LabelEvent(2, "labeled", "a", actor, created_at=T_APPROVED, **kw)]  # type: ignore[arg-type]
        comments = [REPLY]
    else:
        kw = dict(author_login="p", author_type="User")
        kw.update(over)
        events = []
        comments = [
            REPLY,
            CommentFact(
                60,
                created_at=T_APPROVED,
                author_id=actor,
                approval_form="short",  # type: ignore[arg-type]
                approval_record_id=None,
                approval_hash=None,
                plan_marker=None,
                **kw,
            ),  # type: ignore[arg-type]
        ]
    status = stage_predicates.evaluate(
        N,
        comments,
        events,
        EDITS,
        plan_hash_now=PLAN_HASH,
        host_login=OWN_LOGIN,
        assignees=(),
        snapshot=snap,
        approval_label="a",
    )
    return getattr(status, channel)


# --- the table through every consumer ------------------------------------------------


@pytest.mark.parametrize(("row", "rule"), CASES)
def test_verdict(row: Row, rule: str) -> None:
    v = predicates.verdict(snapshot_of(row, rule), row.actor)
    assert (v.allowed, v.reason, v.source) == expected(row, rule)


@pytest.mark.parametrize(("row", "rule"), CASES)
def test_approval_of_agrees(row: Row, rule: str) -> None:
    allowed, reason, source = expected(row, rule)
    res = approve(snapshot_of(row, rule), row.actor)
    assert res.approved is allowed
    assert res.approver_detail == reason
    assert res.approver_source == (source if allowed else None)


@pytest.mark.parametrize(("row", "rule"), CASES)
def test_implement_mover_agrees(row: Row, rule: str) -> None:
    allowed, reason, source = expected(row, rule)
    res = mover(snapshot_of(row, rule), row.actor)
    assert (res.reason is None) is allowed
    assert res.verdict is not None
    assert (res.verdict.allowed, res.verdict.reason, res.verdict.source) == (
        allowed,
        reason,
        source,
    )
    if not allowed:
        assert res.reason == predicates.IMPLEMENT_MOVER_UNAUTHORIZED


@pytest.mark.parametrize("channel", ["label", "comment"])
@pytest.mark.parametrize(("row", "rule"), CASES)
def test_stage_channels_agree(row: Row, rule: str, channel: str) -> None:
    allowed, reason, source = expected(row, rule)
    res = stage(snapshot_of(row, rule), row.actor, channel)
    assert res.accepted is allowed
    assert res.approver_detail == reason
    assert res.approver_source == source


def claim_world(
    tmp_path, row: Row, rule: str, actor: object, **config_over: object
) -> tuple[GhWorld, claim_status.ClaimInputs]:
    cfg = make_config(tmp_path, **config_over)
    approval = label_event(
        2, "labeled", cfg.approval_label, T_APPROVED, actor_id=actor, actor_login="p"
    )
    world = GhWorld(FakeClock(CYCLE_NOW), cfg).issue(
        N, events=[default_events(cfg)[0], approval]
    )

    def holder(uid: int, role: str) -> dict:
        return {
            "id": uid,
            "type": "User",
            "role_name": role,
            "permissions": {
                "admin": role == "admin",
                "maintain": role in ("admin", "maintain"),
            },
        }

    lists = {
        "maintain": [holder(u, "maintain") for u in row.maintain]
        + [holder(u, "write") for u in row.write],
        "admin": [holder(u, "admin") for u in row.admin],
    }
    for permission, rows in lists.items():
        argv = tuple(gh.argv_role_holders(cfg.repo, permission, 1))
        reply = role_reply(rows, ["content-type: application/json"], argv=argv)
        if permission == "maintain" and not row.readable:
            reply = ROLE_FAIL_403
        world.runner.script[argv] = reply
    policy = ApproverPolicy(
        cfg.repo,
        row.static,
        EXCLUDED,
        LAUNCH,
        role_rule=rule,
        launch_by_role=row.launch_by_role,
    )
    inputs = claim_status.ClaimInputs(
        cfg.trigger_label, cfg.approval_label, policy, cfg.project_id, FIXED_NOW
    )
    return world, inputs


def run_claim(
    world: GhWorld, inputs: claim_status.ClaimInputs
) -> claim_status.ClaimStatus:
    return claim_status.claim_status(
        N, world.runner, inputs, world.config.repo, lambda: 10.0, now=lambda: CYCLE_NOW
    )


@pytest.mark.parametrize(("row", "rule"), CASES)
def test_claim_status_agrees(tmp_path, row: Row, rule: str) -> None:
    allowed, reason, source = expected(row, rule)
    world, inputs = claim_world(tmp_path, row, rule, row.actor)
    out = run_claim(world, inputs)
    assert (out.approval == claim_status.ACCEPTED) is allowed
    assert out.approver_detail == reason
    assert out.approver_source == (source if allowed else None)
    assert not world.runner.unexpected, world.runner.unexpected


def test_the_rule_off_changes_only_the_role_dependent_rows() -> None:
    changed = {r.name for r in ROWS if r.on != r.off}
    assert changed == {
        "maintain",
        "admin",
        "launch_account_admin_not_listed",
        "maintain_roster_unreadable",
    }
    assert all(r.off[2] != "role" for r in ROWS)


# --- invalid ids ----------------------------------------------------------------------


@pytest.mark.parametrize("bad", BAD_IDS)
def test_invalid_ids_give_invalid_actor_in_every_typed_consumer(bad: object) -> None:
    snap = invalid_snapshot()
    v = predicates.verdict(snap, bad)
    assert (v.allowed, v.reason, v.source) == INVALID
    res = approve(snap, bad)
    assert res.approved is False and res.approver_detail == "invalid_actor"
    mv = mover(snap, bad)
    assert (
        mv.reason == predicates.IMPLEMENT_MOVER_UNAUTHORIZED and mv.verdict is not None
    )
    assert mv.verdict.reason == "invalid_actor"
    for channel in ("label", "comment"):
        ch = stage(snap, bad, channel)
        assert ch.accepted is False and ch.approver_detail == "invalid_actor"


@pytest.mark.parametrize("bad", BAD_IDS)
def test_claim_status_refuses_invalid_ids_at_parse_time(tmp_path, bad: object) -> None:
    # a real (REST) approval label: ``_event`` needs a positive int actor id for every row
    world, inputs = claim_world(
        tmp_path, ROWS[0], "on", bad, approval_label="plan-approved"
    )
    with pytest.raises(claim_status.ClaimRefused):
        run_claim(world, inputs)


def test_claim_status_field_event_with_no_actor_id_is_invalid_actor(tmp_path) -> None:
    """The Approved field path maps a null ``databaseId`` to 0, so the verdict refuses it."""
    world, inputs = claim_world(tmp_path, ROWS[0], "on", None)
    out = run_claim(world, inputs)
    assert out.approval != claim_status.ACCEPTED
    assert out.approver_detail == "invalid_actor"


@pytest.mark.parametrize(
    "over",
    [
        pytest.param({"actor_type": "Bot", "actor_login": "x[bot]"}, id="bot"),
        pytest.param({"actor_type": None, "actor_login": None}, id="deleted"),
    ],
)
def test_bots_and_deleted_actors_are_refused_before_the_verdict(over: dict) -> None:
    snap = invalid_snapshot()
    res = approve(snap, 11, **over)
    assert res.approved is False and res.approver_detail is None
    mv = mover(snap, 11, **over)
    assert mv.reason == predicates.IMPLEMENT_MOVER_UNAUTHORIZED and mv.verdict is None
    label = stage(snap, 11, "label", **over)
    assert label.accepted is False and label.approver_detail is None
    comment_over = {
        "author_type": over["actor_type"],
        "author_login": over["actor_login"],
    }
    comment = stage(snap, 11, "comment", **comment_over)
    assert comment.accepted is False and comment.approver_detail is None
