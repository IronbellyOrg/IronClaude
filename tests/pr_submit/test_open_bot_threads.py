"""``open_bot_threads``: bot threads still open in a complete poll snapshot (issue 1047, Codex finding).

``codex_security_review`` reads comments and ignores threads, so a Medium-or-higher thread that
Codex's security review posts after the code review must reach the final release another way.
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


def test_a_new_open_codex_thread_is_counted():
    assert open_bot_threads(snapshot(thread(CODEX)), CONTRACT) == 1


def test_an_open_augment_thread_is_counted_too():
    assert open_bot_threads(snapshot(thread(AUGMENT)), CONTRACT) == 1


def test_open_threads_of_both_reviewers_add_up():
    two = snapshot(thread(CODEX, tid="a"), thread(AUGMENT, tid="b"))
    assert open_bot_threads(two, CONTRACT) == 2


def test_resolved_bot_threads_and_a_persons_thread_are_not_counted():
    mixed = snapshot(
        thread(CODEX, resolved=True, tid="a"),
        thread("octocat", tid="b"),
    )
    assert open_bot_threads(mixed, CONTRACT) == 0


def test_no_threads_in_a_complete_snapshot_is_zero():
    assert open_bot_threads(snapshot(), CONTRACT) == 0


@pytest.mark.parametrize("flag", ["comments_ok", "reviews_ok", "threads_ok"])
def test_an_incomplete_snapshot_is_unknown(flag):
    assert open_bot_threads(snapshot(thread(CODEX), **{flag: False}), CONTRACT) is None


def test_a_missing_flag_a_missing_thread_list_or_a_bad_payload_is_unknown():
    no_flag = snapshot(thread(CODEX))
    del no_flag["threads_ok"]
    assert open_bot_threads(no_flag, CONTRACT) is None
    assert open_bot_threads({**snapshot(), "threads": None}, CONTRACT) is None
    assert (
        open_bot_threads(
            {"comments_ok": True, "reviews_ok": True, "threads_ok": True}, CONTRACT
        )
        is None
    )
    assert open_bot_threads("not a payload", CONTRACT) is None


# --- fresh_poll_evidence: both final-release values from one call --------------------

HEAD = "6d8411702fcf0269c79a3ecaec1360fef3853fc0"
MARKER = (
    '<!-- codex-security-review:v1 {"headSha":"%s","status":"completed"} -->' % HEAD
)


def poll(*threads, **flags) -> dict:
    marker = {"author": {"login": CODEX}, "body": MARKER}
    return {**snapshot(*threads, **flags), "head_sha": HEAD, "comments": [marker]}


def evidence(payload, logged=0):
    return fresh_poll_evidence(
        payload, CONTRACT, current_head_sha=HEAD, logged_unanswered=logged
    )


def test_one_call_gives_the_marker_answer_and_the_open_thread_count():
    assert evidence(poll()) == ("answered", 0)
    assert evidence(poll(thread(CODEX))) == ("answered", 1)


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
