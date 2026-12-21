"""Task 4: stage predicates for the approval label and the ``approved`` comment."""

from __future__ import annotations

import json
import re
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.issue_pipeline import approval_line
from superclaude.cli.issue_pipeline import stage_predicates as sp
from superclaude.cli.issue_watch.predicates import (
    ApproverPolicy,
    ApproverSnapshot,
    CommentEdit,
    EditEvidence,
    LabelEvent,
    parse_utc,
)

RECORDED = Path(__file__).parent / "fixtures" / "recorded"
HOST = "host-login"
OWNER = "owner-login"
OWNER_ID = 111
APPROVER_ID = 222
ROLE_ID = 333  # holds maintain or admin, not in the approvers file
LABEL = "plan-approved"
H_A = "a" * 64
H_B = "b" * 64
BASE = datetime(2026, 11, 16, 10, 0, 0, tzinfo=timezone.utc)


def at(minutes: int) -> datetime:
    return BASE + timedelta(minutes=minutes)


def rid(h: str, issue: int = 9) -> str:
    return approval_line.record_id(issue, h)


def plan_reply(cid: int, minutes: int, h: str = H_A) -> sp.CommentFact:
    return sp.CommentFact(
        cid, HOST, 1, "User", at(minutes), None, None, None, sp.PlanMarker(rid(h), h)
    )


def approving(
    cid: int,
    minutes: int,
    text: str = "approved",
    *,
    login: str = OWNER,
    uid: int = OWNER_ID,
    kind: str = "User",
) -> sp.CommentFact:
    form, record, digest = approval_line.parse(text)
    return sp.CommentFact(
        cid,
        login,
        uid,
        kind,
        at(minutes),
        None if form == "none" else form,
        record,
        digest,
        None,
    )


def label_event(
    eid: int,
    minutes: int,
    event: str = "labeled",
    *,
    login: str = OWNER,
    uid: int = OWNER_ID,
    kind: str = "User",
) -> LabelEvent:
    return LabelEvent(eid, event, LABEL, uid, login, kind, at(minutes))


def status_event(eid: int, minutes: int) -> LabelEvent:
    return LabelEvent(eid, sp.STATUS_EVENT, None, 5, "bot", "Bot", at(minutes))


def edits_for(
    *comments: sp.CommentFact, edited: dict[int, int] | None = None
) -> EditEvidence:
    edited = edited or {}
    rows = tuple(
        CommentEdit(
            c.id,
            c.author_login,
            c.created_at,
            at(edited[c.id]) if c.id in edited else None,
        )
        for c in comments
    )
    return EditEvidence(at(-60), None, rows)


def run(
    comments,
    events=(),
    *,
    edited=None,
    plan_hash_now=H_A,
    assignees=(OWNER,),
    approvers=frozenset({OWNER_ID}),
    snapshot: ApproverSnapshot | None = None,
) -> sp.StageStatus:
    """Evaluate with the owner (``OWNER_ID``) as a listed approver; pass ``approvers=`` or ``snapshot=`` to change that."""
    return sp.evaluate(
        9,
        comments,
        events,
        edits_for(*comments, edited=edited),
        plan_hash_now=plan_hash_now,
        host_login=HOST,
        assignees=assignees,
        snapshot=ApproverSnapshot.static(approvers) if snapshot is None else snapshot,
        approval_label=LABEL,
    )


# --- real recorded files ------------------------------------------------------


def _recorded(name: str):
    return json.loads((RECORDED / name).read_text())


def _facts_from_raw_comments(raw: list[dict]) -> list[sp.CommentFact]:
    marker = re.compile(
        r"<!-- sc:stage:plan id=(ap-[1-9][0-9]*-plan-[0-9a-f]{12}) plan=([0-9a-f]{64}) -->"
    )
    facts = []
    for c in raw:
        form, record, digest = approval_line.parse(c["body"])
        found = marker.search(c["body"])
        facts.append(
            sp.CommentFact(
                c["id"],
                c["user"]["login"],
                c["user"]["id"],
                c["user"]["type"],
                parse_utc(c["created_at"]),
                None if form == "none" else form,
                record,
                digest,
                sp.PlanMarker(found.group(1), found.group(2)) if found else None,
            )
        )
    return facts


def _events_from_raw(raw: list[dict]) -> list[LabelEvent]:
    return [
        LabelEvent(
            e["id"],
            e["event"],
            (e.get("label") or {}).get("name"),
            (e.get("actor") or {}).get("id"),
            (e.get("actor") or {}).get("login"),
            (e.get("actor") or {}).get("type"),
            parse_utc(e["created_at"]),
        )
        for e in raw
    ]


def _edits_from_raw(raw: dict) -> EditEvidence:
    issue = raw["data"]["repository"]["issue"]
    nodes = issue["comments"]["nodes"]
    last = lambda v: parse_utc(v) if v else None  # noqa: E731
    return EditEvidence(
        parse_utc(issue["createdAt"]),
        last(issue["lastEditedAt"]),
        tuple(
            CommentEdit(
                n["databaseId"],
                (n["author"] or {}).get("login"),
                parse_utc(n["createdAt"]),
                last(n["lastEditedAt"]),
            )
            for n in nodes
        ),
    )


def test_recorded_files_load_and_a_plan_less_issue_has_no_plan_reply() -> None:
    comments = _facts_from_raw_comments(_recorded("comments-page1.json"))
    events = _events_from_raw(_recorded("events-page1.json"))
    edits = _edits_from_raw(_recorded("edits-page1.json"))
    assert (
        comments and events and edits.comments
    )  # real fields were found under the names used here
    status = sp.evaluate(
        452,
        comments,
        events,
        edits,
        plan_hash_now=None,
        host_login="ironbelly",
        assignees=("ironbelly",),
        snapshot=ApproverSnapshot.static(frozenset()),
        approval_label=LABEL,
    )
    assert (status.state, status.approved, status.key) == ("no-plan-reply", False, None)
    assert {e.actor_type for e in events} == {
        "Bot",
        "User",
    }  # the Bot/User field name is the real one


def test_recorded_comments_join_the_recorded_edits_by_database_id() -> None:
    comments = _facts_from_raw_comments(_recorded("comments-page1.json"))
    edits = _edits_from_raw(_recorded("edits-page1.json"))
    assert {c.id for c in comments} == {e.database_id for e in edits.comments}


# --- rules, one test each ------------------------------------------------------


def test_no_plan_reply_yet() -> None:
    status = run([approving(1, 5)])
    assert (status.state, status.plan_reason, status.key) == (
        "no-plan-reply",
        "no-plan-reply",
        None,
    )


def test_plan_reply_and_no_approval_is_awaiting() -> None:
    status = run([plan_reply(10, 0)])
    assert status.state == "awaiting-approval" and not status.approved
    assert status.key == (9, "plan", H_A) and status.record_id == rid(H_A)
    assert (status.label.reason, status.comment.reason) == ("no-label", "no-comment")


def test_the_plan_reply_is_the_latest_host_comment_with_the_marker() -> None:
    other = replace(
        plan_reply(11, 3), author_login="someone-else"
    )  # not the host login: ignored
    status = run([plan_reply(10, 0), plan_reply(12, 2, H_B), other], plan_hash_now=H_B)
    assert status.plan_reply_id == 12 and status.plan_hash == H_B


def test_label_channel_accepts_after_the_plan_reply() -> None:
    status = run([plan_reply(10, 0)], [label_event(1, 2)])
    assert (status.state, status.label.accepted, status.label.reason) == (
        "approved",
        True,
        "ok",
    )
    assert status.label.evidence_id == 1 and status.label.actor_id == OWNER_ID


def test_label_by_an_approver_id_is_accepted() -> None:
    event = label_event(1, 2, login="approver-login", uid=APPROVER_ID)
    status = run([plan_reply(10, 0)], [event], approvers=frozenset({APPROVER_ID}))
    assert status.label.accepted


def test_comment_channel_accepts_the_short_and_the_long_form() -> None:
    assert run([plan_reply(10, 0), approving(11, 2)]).comment.accepted
    long_text = f"approved {rid(H_A)} plan-sha256={H_A}"
    assert run([plan_reply(10, 0), approving(11, 2, long_text)]).comment.accepted


def test_label_and_comment_for_the_same_plan_give_the_same_key() -> None:
    by_label = run([plan_reply(10, 0)], [label_event(1, 2)])
    by_comment = run([plan_reply(10, 0), approving(11, 2)])
    both = run([plan_reply(10, 0), approving(11, 2)], [label_event(1, 3)])
    assert by_label.key == by_comment.key == both.key == (9, "plan", H_A)
    assert both.label.accepted and both.comment.accepted and both.state == "approved"


def test_an_approval_for_plan_version_a_is_ignored_once_plan_reply_b_exists() -> None:
    comments = [plan_reply(10, 0, H_A), approving(11, 2), plan_reply(12, 5, H_B)]
    status = run(comments, [label_event(1, 3)], plan_hash_now=H_B)
    assert status.plan_hash == H_B and status.key == (9, "plan", H_B)
    assert not status.label.accepted and status.label.reason == "label-before-plan"
    assert (
        not status.comment.accepted and status.comment.reason == "comment-before-plan"
    )
    assert status.state == "awaiting-approval"


# --- one negative per clause ---------------------------------------------------


def test_bot_author_is_ignored_on_both_channels() -> None:
    bot_comment = approving(11, 2, login=OWNER, kind="Bot")
    status = run([plan_reply(10, 0), bot_comment], [label_event(1, 2, kind="Bot")])
    assert not status.comment.accepted and status.comment.reason == "author-not-allowed"
    assert not status.label.accepted and status.label.reason == "actor-not-user"


def test_a_commenter_who_is_neither_assignee_nor_approver_is_ignored() -> None:
    stranger = approving(11, 2, login="stranger", uid=999)
    status = run(
        [plan_reply(10, 0), stranger], [label_event(1, 2, login="stranger", uid=999)]
    )
    assert (status.comment.accepted, status.comment.reason) == (
        False,
        "author-not-allowed",
    )
    assert (status.label.accepted, status.label.reason) == (False, "actor-not-allowed")


def test_an_assignee_who_is_not_a_listed_approver_is_refused_on_both_channels() -> None:
    comments = [plan_reply(10, 0), approving(11, 2)]
    events = [label_event(1, 2)]
    refused = run(comments, events, assignees=(OWNER,), approvers=frozenset())
    assert (refused.comment.accepted, refused.comment.reason) == (
        False,
        "author-not-allowed",
    )
    assert (refused.label.accepted, refused.label.reason) == (
        False,
        "actor-not-allowed",
    )
    assert refused.approved is False
    listed = run(comments, events, assignees=(), approvers=frozenset({OWNER_ID}))
    assert listed.comment.accepted and listed.label.accepted and listed.approved


def test_a_comment_by_a_later_assigned_user_is_not_accepted() -> None:
    late = approving(11, 2, login="late-assignee", uid=777)
    comments = [plan_reply(10, 0), late]
    # The comment was made before the author was assigned; the assignee set is read now.
    assigned_now = run(comments, assignees=("late-assignee",), approvers=frozenset())
    assert not assigned_now.comment.accepted and not assigned_now.approved
    assert assigned_now.comment.reason == "author-not-allowed"
    # The same evidence with the id in the approvers set is accepted, so the refusal
    # above is the rule and not a broken fixture.
    listed = run(comments, assignees=(), approvers=frozenset({777}))
    assert listed.comment.accepted and listed.approved


def test_a_matching_login_with_another_account_id_is_not_enough() -> None:
    other_account = approving(11, 2, login=OWNER, uid=999)
    status = run(
        [plan_reply(10, 0), other_account], [label_event(1, 2, login=OWNER, uid=999)]
    )
    assert status.comment.reason == "author-not-allowed" and not status.comment.accepted
    assert status.label.reason == "actor-not-allowed" and not status.label.accepted


def test_the_policy_needs_a_numeric_id_in_the_approvers_set() -> None:
    listed = ApproverSnapshot.static({OWNER_ID})
    assert sp._is_allowed_actor(OWNER_ID, listed).allowed is True
    assert (
        sp._is_allowed_actor(OWNER_ID, ApproverSnapshot.static(set())).allowed is False
    )
    unusable = sp._is_allowed_actor(None, listed)
    assert (unusable.allowed, unusable.reason) == (False, "invalid_actor")


def _role_snapshot(
    role_ids=frozenset(), state="ok", excluded=frozenset(), static=frozenset()
) -> ApproverSnapshot:
    policy = ApproverPolicy(
        "o/r", frozenset(static), frozenset(excluded), frozenset(), role_rule="on"
    )
    return ApproverSnapshot(
        policy,
        role_ids=frozenset(role_ids) if state == "ok" else None,
        role_state=state,
    )


def test_a_role_only_actor_is_refused_with_the_rule_off_and_accepted_with_it_on() -> (
    None
):
    comments = [plan_reply(10, 0), approving(11, 2, uid=ROLE_ID)]
    events = [label_event(1, 2, uid=ROLE_ID)]
    off = run(comments, events, approvers=frozenset({OWNER_ID}))
    assert off.label.reason == "actor-not-allowed" and not off.label.accepted
    assert off.comment.reason == "author-not-allowed" and not off.comment.accepted
    assert (off.label.approver_source, off.label.approver_detail) == (
        "none",
        "not_member",
    )
    assert off.comment.approver_detail == "not_member"
    on = run(comments, events, snapshot=_role_snapshot({ROLE_ID}))
    assert on.label.accepted and on.comment.accepted and on.approved
    assert (on.label.approver_source, on.comment.approver_source) == ("role", "role")


def test_an_unreadable_roster_refuses_a_role_only_actor_and_keeps_a_static_one() -> (
    None
):
    snap = _role_snapshot(state="unreadable", static={OWNER_ID})
    role_only = run(
        [plan_reply(10, 0), approving(11, 2, uid=ROLE_ID)],
        [label_event(1, 2, uid=ROLE_ID)],
        snapshot=snap,
    )
    assert role_only.label.reason == "actor-not-allowed"
    assert role_only.comment.reason == "author-not-allowed"
    assert role_only.label.approver_detail == "roles_unreadable"
    assert role_only.comment.approver_detail == "roles_unreadable"
    static = run(
        [plan_reply(10, 0), approving(11, 2)], [label_event(1, 2)], snapshot=snap
    )
    assert static.label.accepted and static.comment.accepted
    assert static.label.approver_source == "static"


def test_an_excluded_id_is_refused_on_both_channels_whatever_its_role_or_file() -> None:
    snap = _role_snapshot(
        {ROLE_ID, OWNER_ID}, excluded={ROLE_ID, OWNER_ID}, static={OWNER_ID}
    )
    for uid in (ROLE_ID, OWNER_ID):
        status = run(
            [plan_reply(10, 0), approving(11, 2, uid=uid)],
            [label_event(1, 2, uid=uid)],
            snapshot=snap,
        )
        assert status.label.reason == "actor-not-allowed"
        assert status.comment.reason == "author-not-allowed"
        assert status.label.approver_detail == "excluded"
        assert status.comment.approver_detail == "excluded"
        assert not status.approved


def test_comment_before_the_plan_reply_does_not_count() -> None:
    status = run([approving(11, 1), plan_reply(10, 2)])
    assert (
        not status.comment.accepted and status.comment.reason == "comment-before-plan"
    )


def test_equal_timestamps_do_not_count_as_after() -> None:
    status = run([plan_reply(10, 2), approving(11, 2)], [label_event(1, 2)])
    assert not status.comment.accepted and not status.label.accepted


def test_a_long_form_for_an_older_hash_after_a_newer_plan_reply_is_refused() -> None:
    old_long = f"approved {rid(H_A)} plan-sha256={H_A}"
    status = run(
        [plan_reply(10, 0, H_A), plan_reply(12, 1, H_B), approving(11, 2, old_long)],
        plan_hash_now=H_B,
    )
    assert status.comment.reason == "hash-mismatch" and not status.comment.accepted


def test_wrong_hash_in_the_long_form() -> None:
    wrong = f"approved {rid(H_A)} plan-sha256={H_B}"
    assert (
        run([plan_reply(10, 0), approving(11, 2, wrong)]).comment.reason
        == "hash-mismatch"
    )


def test_edited_approving_comment_does_not_count() -> None:
    status = run([plan_reply(10, 0), approving(11, 2)], edited={11: 4})
    assert not status.comment.accepted and status.comment.reason == "comment-edited"


def test_missing_edit_evidence_fails_closed() -> None:
    comments = [plan_reply(10, 0), approving(11, 2)]
    status = sp.evaluate(
        9,
        comments,
        (),
        EditEvidence(at(-60), None, edits_for(comments[0]).comments),
        plan_hash_now=H_A,
        host_login=HOST,
        assignees=(OWNER,),
        snapshot=ApproverSnapshot.static(frozenset({OWNER_ID})),
        approval_label=LABEL,
    )
    assert status.comment.reason == "edit-unknown" and not status.approved


def test_edited_plan_reply_is_unusable_even_when_the_host_login_wrote_it() -> None:
    status = run([plan_reply(10, 0), approving(11, 2)], edited={10: 1})
    assert (status.state, status.plan_reason, status.approved) == (
        "plan-reply-invalid",
        "plan-reply-edited",
        False,
    )


def test_plan_files_changed_after_the_reply() -> None:
    status = run(
        [plan_reply(10, 0), approving(11, 2)], [label_event(1, 3)], plan_hash_now=H_B
    )
    assert (status.state, status.plan_reason, status.approved) == (
        "plan-changed",
        "plan-changed",
        False,
    )
    assert run([plan_reply(10, 0)], plan_hash_now=None).state == "plan-changed"


def test_label_applied_then_removed_is_a_revocation() -> None:
    status = run(
        [plan_reply(10, 0)], [label_event(1, 2), label_event(2, 4, "unlabeled")]
    )
    assert (status.state, status.label_revoked, status.label.reason) == (
        "revoked",
        True,
        "label-removed",
    )


def test_a_removal_in_the_same_second_as_the_label_is_a_revocation() -> None:
    status = run(
        [plan_reply(10, 0)], [label_event(1, 2), label_event(1, 2, "unlabeled")]
    )
    assert (status.state, status.label.reason) == ("revoked", "label-removed")


def test_a_comment_approval_stands_when_the_label_is_removed() -> None:
    status = run(
        [plan_reply(10, 0), approving(11, 2)],
        [label_event(1, 2), label_event(2, 4, "unlabeled")],
    )
    assert status.approved and status.label_revoked and status.state == "approved"


def test_label_applied_again_after_removal_counts_again() -> None:
    events = [label_event(1, 2), label_event(2, 3, "unlabeled"), label_event(3, 4)]
    assert run([plan_reply(10, 0)], events).label.accepted


def test_deleting_an_approving_comment_is_not_a_revocation() -> None:
    gone = run(
        [plan_reply(10, 0)]
    )  # the comment no longer exists: the predicates see no approval, no revoke signal
    assert gone.state == "awaiting-approval" and not gone.label_revoked


@pytest.mark.parametrize(
    "text",
    [
        "approved.",
        "> approved",
        "I approved",
        "approved, thanks",
        "not approved",
    ],
)
def test_comment_text_that_is_not_an_approval_form_never_approves(
    text: str,
) -> None:
    assert not run([plan_reply(10, 0), approving(11, 2, text)]).comment.accepted


@pytest.mark.parametrize(
    "text",
    ["approved ", " approved", "approved\n", " approved\n", "Approved", "APPROVED"],
)
def test_the_short_form_in_any_case_with_surrounding_whitespace_approves(
    text: str,
) -> None:
    assert run([plan_reply(10, 0), approving(11, 2, text)]).comment.accepted


# --- Status move and host-login flags ------------------------------------------


def test_label_with_no_status_move_is_accepted_with_status_seen_false() -> None:
    status = run([plan_reply(10, 0)], [label_event(1, 2)])
    assert status.approved and status.status_seen is False


def test_label_with_a_status_move_reports_status_seen_true_and_the_same_key() -> None:
    plain = run([plan_reply(10, 0)], [label_event(1, 2)])
    moved = run([plan_reply(10, 0)], [label_event(1, 2), status_event(2, 3)])
    assert moved.approved and moved.status_seen is True and moved.key == plain.key


def test_a_status_move_before_the_plan_reply_is_not_seen_and_never_approves_alone() -> (
    None
):
    status = run([plan_reply(10, 5)], [status_event(2, 3)])
    assert status.status_seen is False and not status.approved
    assert run([plan_reply(10, 0)], [status_event(2, 3)]).approved is False


def test_the_host_login_flag_is_set_and_the_approval_is_still_accepted() -> None:
    by_label = run(
        [plan_reply(10, 0)], [label_event(1, 2, login=HOST)], assignees=(HOST,)
    )
    assert (
        by_label.approved
        and by_label.label.actor_is_host_login
        and by_label.assignee_is_host_login
    )
    by_comment = run(
        [plan_reply(10, 0), approving(11, 2, login=HOST)], assignees=(HOST,)
    )
    assert by_comment.approved and by_comment.comment.actor_is_host_login
    plain = run([plan_reply(10, 0)], [label_event(1, 2)])
    assert not plain.label.actor_is_host_login and not plain.assignee_is_host_login


# --- claim-time approval (plan Task 11, R29, R35) ----------------------------------

FIELD_LABEL = "issue-field:Approved"


def _claim_time_event(tmp_path: Path, minutes: int) -> LabelEvent:
    """The `Approved` field event the watcher kept in dispatch.json at claim time."""
    stamp = at(minutes).strftime("%Y-%m-%dT%H:%M:%SZ")
    path = tmp_path / "dispatch.json"
    path.write_text(
        json.dumps(
            {
                "9": {
                    "state": "claimed",
                    "approver_id": APPROVER_ID,
                    "approval_event_id": 4242,
                    "approved_at": stamp,
                }
            }
        )
    )
    entry = json.loads(path.read_text())["9"]
    return LabelEvent(
        entry["approval_event_id"],
        "labeled",
        FIELD_LABEL,
        entry["approver_id"],
        "approver-login",
        "User",
        parse_utc(entry["approved_at"]),
    )


def _run_field(comments, events) -> sp.StageStatus:
    return sp.evaluate(
        9,
        comments,
        events,
        edits_for(*comments),
        plan_hash_now=H_A,
        host_login=HOST,
        assignees=(OWNER,),
        snapshot=ApproverSnapshot.static(frozenset({APPROVER_ID})),
        approval_label=FIELD_LABEL,
    )


def test_a_claim_time_approval_dated_before_the_plan_reply_gives_label_before_plan(
    tmp_path: Path,
) -> None:
    claim = _claim_time_event(tmp_path, 0)
    status = _run_field([plan_reply(10, 5)], [claim])
    assert status.approved is False and status.state == "awaiting-approval"
    assert (status.label.accepted, status.label.reason) == (False, "label-before-plan")


def test_an_approval_dated_after_the_plan_reply_is_accepted_even_with_a_claim_time_one(
    tmp_path: Path,
) -> None:
    claim = _claim_time_event(tmp_path, 0)
    fresh = replace(claim, id=4243, created_at=at(8))
    status = _run_field([plan_reply(10, 5)], [claim, fresh])
    assert status.approved is True and status.label.reason == "ok"
    assert status.label.evidence_id == 4243 and status.label.actor_id == APPROVER_ID
