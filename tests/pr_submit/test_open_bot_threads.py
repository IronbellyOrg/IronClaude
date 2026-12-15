"""``open_bot_threads``: bot threads the run has not closed in a complete poll snapshot (issue 1047, Codex findings).

``codex_security_review`` reads comments and ignores threads, so a Medium-or-higher thread that
Codex's security review posts after the code review must reach the final release another way, and
``isResolved`` alone is not trusted: the PR opener can resolve any conversation. A bot thread is
closed only when it is resolved AND the run recorded resolving it.
Every case is a literal payload in this file: no fixture file, no network, nothing written.
"""

from __future__ import annotations

import pytest

from superclaude.pr_submit import (
    DetectionContract,
    fresh_poll_evidence,
    open_bot_threads,
)

CONTRACT = DetectionContract.load()
CODEX = "chatgpt-codex-connector"
AUGMENT = "augmentcode[bot]"

P2_BODY = (
    "<!-- codex-security-review-finding:v1 -->\n\n### Codex Security Review\n\n"
    "**![P2 Badge](https://img.shields.io/badge/P2-yellow?style=flat) Security: a finding**\n"
)


def thread(login: str, *, resolved: bool = False, body: str = P2_BODY, tid: str = "t1"):
    return {
        "id": tid,
        "isResolved": resolved,
        "isOutdated": False,
        "path": "src/x.py",
        "line": 3,
        "comments": {
            "nodes": [
                {
                    "databaseId": 1,
                    "author": {"login": login},
                    "body": body,
                    "path": "src/x.py",
                    "line": 3,
                }
            ]
        },
    }


def snapshot(*threads, **flags) -> dict:
    base = {"comments_ok": True, "reviews_ok": True, "threads_ok": True}
    return {**base, **flags, "threads": list(threads)}


def count(payload, closed=()):
    return open_bot_threads(payload, CONTRACT, dispositioned_thread_ids=closed)


def test_a_new_open_codex_thread_is_counted():
    assert count(snapshot(thread(CODEX))) == 1


def test_an_open_augment_thread_is_counted_too():
    assert count(snapshot(thread(AUGMENT))) == 1


def test_open_threads_of_both_reviewers_add_up():
    two = snapshot(thread(CODEX, tid="a"), thread(AUGMENT, tid="b"))
    assert count(two) == 2


def test_a_thread_this_run_resolved_and_a_persons_thread_are_not_counted():
    mixed = snapshot(
        thread(CODEX, resolved=True, tid="a"),
        thread("octocat", tid="b"),
    )
    assert count(mixed, closed=["a"]) == 0


def test_a_bot_thread_resolved_without_a_run_log_record_is_still_counted():
    """The PR opener can resolve a late security-review thread: isResolved is not trusted."""
    late = snapshot(thread(CODEX, resolved=True, tid="late"))
    assert count(late) == 1
    assert count(late, closed=["some-other-thread"]) == 1
    assert count(late, closed=["late"]) == 0


def test_a_thread_the_run_closed_but_someone_reopened_is_counted_again():
    assert count(snapshot(thread(CODEX, resolved=False, tid="a")), closed=["a"]) == 1


def test_no_threads_in_a_complete_snapshot_is_zero():
    assert count(snapshot()) == 0


@pytest.mark.parametrize("flag", ["comments_ok", "reviews_ok", "threads_ok"])
def test_an_incomplete_snapshot_is_unknown(flag):
    assert count(snapshot(thread(CODEX), **{flag: False})) is None


def test_a_missing_flag_a_missing_thread_list_or_a_bad_payload_is_unknown():
    no_flag = snapshot(thread(CODEX))
    del no_flag["threads_ok"]
    assert count(no_flag) is None
    assert count({**snapshot(), "threads": None}) is None
    assert count({"comments_ok": True, "reviews_ok": True, "threads_ok": True}) is None
    assert count("not a payload") is None


# --- fresh_poll_evidence: both final-release values from one call --------------------

HEAD = "6d8411702fcf0269c79a3ecaec1360fef3853fc0"
MARKER = (
    '<!-- codex-security-review:v1 {"headSha":"%s","status":"completed"} -->' % HEAD
)


def poll(*threads, **flags) -> dict:
    marker = {"author": {"login": CODEX}, "body": MARKER}
    return {**snapshot(*threads, **flags), "head_sha": HEAD, "comments": [marker]}


def evidence(payload, logged=0, closed=()):
    return fresh_poll_evidence(
        payload,
        CONTRACT,
        current_head_sha=HEAD,
        logged_unanswered=logged,
        dispositioned_thread_ids=closed,
    )


def test_one_call_gives_the_marker_answer_and_the_open_thread_count():
    assert evidence(poll()) == ("answered", 0)
    assert evidence(poll(thread(CODEX))) == ("answered", 1)


def test_a_late_thread_resolved_by_someone_else_still_holds_through_the_one_call():
    resolved = poll(thread(CODEX, resolved=True, tid="late"))
    assert evidence(resolved) == ("answered", 1)
    assert evidence(resolved, closed=["late"]) == ("answered", 0)


def test_the_closed_thread_ids_are_required():
    with pytest.raises(TypeError):
        fresh_poll_evidence(poll(), CONTRACT, current_head_sha=HEAD)  # type: ignore[call-arg]


def test_the_larger_of_the_logged_and_the_open_count_wins():
    assert evidence(poll(thread(CODEX)), logged=3) == ("answered", 3)
    assert evidence(poll(thread(CODEX), thread(AUGMENT, tid="b")), logged=1) == (
        "answered",
        2,
    )


def test_an_unknown_count_makes_the_result_unknown():
    assert evidence(poll(thread(CODEX), threads_ok=False)) == ("answered", None)
    assert evidence(poll(), logged=None) == ("answered", None)


def test_a_missing_marker_still_fails_closed_whatever_the_threads():
    bare = {**snapshot(), "head_sha": HEAD, "comments": []}
    assert evidence(bare) == ("unobservable", 0)
