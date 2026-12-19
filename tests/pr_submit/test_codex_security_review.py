"""``codex_security_review``: the completed ``codex-security-review:v1`` marker of the head.

The positive fixture is the real Codex summary comment of the probe pull request 1349
(IronbellyOrg/IronClaude, 2026-12-14): the three marker lines are verbatim. The receipt
comment is not read, so a receipt alone never answers. Every case is a literal body in
this file: no fixture file, no network, nothing written.
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from superclaude.pr_submit import (
    DetectionContract,
    codex_security_review,
    last_codex_reviewed_head,
)

CONTRACT = DetectionContract.load()
CODEX = "chatgpt-codex-connector"
HEAD = "6d8411702fcf0269c79a3ecaec1360fef3853fc0"
OTHER = "b" * 40

REAL_SUMMARY = (
    "<!-- codex-pull-request-review-summary -->\n"
    '<!-- codex-review-state:v1 {"code_review":{"commit_sha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0",'
    '"has_any_findings":true,"has_unresolved_findings":true,"status":"completed"},'
    '"security_review":{"commit_sha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0",'
    '"has_any_findings":null,"has_unresolved_findings":null,"status":"completed"}} -->\n'
    '<!-- codex-security-review:v1 {"blockingSeverityThreshold":"P0",'
    '"headSha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0","mergeGateEnabled":false,'
    '"pullRequestNumber":1349,"repository":"IronbellyOrg/IronClaude","status":"completed"} -->'
)
REAL_RECEIPT = (
    "<!-- codex-review-receipt:v1 -->\n\n"
    "### 🛡️ Codex Security Review\n\n"
    "Security review completed. No security issues were found in this pull request.\n\n"
    "**Reviewed commit:** `6d8411702f`\n"
)


def marker(json_text: str) -> str:
    return f"<!-- codex-security-review:v1 {json_text} -->"


def completed(head: str = HEAD) -> str:
    return marker('{"headSha":"%s","status":"completed"}' % head)


def comment(body, login: str = CODEX) -> dict:
    return {
        "author": {"login": login},
        "body": body,
        "updated_at": "2026-12-14T13:57:14Z",
    }


def payload(*comments, head: object = HEAD) -> dict:
    return {"head_sha": head, "comments": list(comments)}


def answer(body, **kwargs) -> str:
    return codex_security_review(payload(comment(body)), CONTRACT, **kwargs)


# --- the family that answers: a Codex comment with the completed marker of the head ----


def test_the_real_summary_comment_of_the_head_answers():
    assert answer(REAL_SUMMARY) == "answered"


def test_the_marker_alone_answers_without_any_receipt():
    assert answer(completed()) == "answered"


@pytest.mark.parametrize(
    "login", [CODEX, "chatgpt-codex-connector[bot]"], ids=["slug", "bot-login"]
)
def test_both_codex_identities_answer(login):
    got = codex_security_review(payload(comment(REAL_SUMMARY, login=login)), CONTRACT)
    assert got == "answered"


def test_the_rest_author_shape_answers():
    rest = {"user": {"login": CODEX}, "body": REAL_SUMMARY}
    assert codex_security_review(payload(rest), CONTRACT) == "answered"


def test_current_head_sha_replaces_the_payload_head():
    bare = {"comments": [comment(REAL_SUMMARY)]}
    assert codex_security_review(bare, CONTRACT, current_head_sha=HEAD) == "answered"
    other = payload(comment(REAL_SUMMARY), head=OTHER)
    assert codex_security_review(other, CONTRACT, current_head_sha=HEAD) == "answered"
    assert codex_security_review(other, CONTRACT) == "unobservable"


def test_a_later_codex_comment_answers_after_unrelated_ones():
    unrelated = comment("Codex Review: Didn't find any major issues.")
    human = comment(completed(), login="octocat")
    got = codex_security_review(
        payload(unrelated, human, comment(REAL_SUMMARY)), CONTRACT
    )
    assert got == "answered"


# --- everything else is unobservable ---------------------------------------------------


def test_no_comments_is_unobservable():
    assert codex_security_review(payload(), CONTRACT) == "unobservable"
    assert codex_security_review({"head_sha": HEAD}, CONTRACT) == "unobservable", (
        "a payload without a comments list"
    )


def test_a_receipt_alone_never_answers():
    assert answer(REAL_RECEIPT) == "unobservable"


def test_the_code_review_state_marker_alone_never_answers():
    state_only = "\n".join(REAL_SUMMARY.splitlines()[:2])
    assert answer(state_only) == "unobservable"


@pytest.mark.parametrize(
    "json_text",
    [
        '{"headSha":"%s","status":"in_progress"}' % HEAD,
        '{"headSha":"%s","status":"COMPLETED"}' % HEAD,
        '{"headSha":"%s"}' % HEAD,
        '{"headSha":"%s","status":true}' % HEAD,
        '{"headSha":"%s","status":"completed"}' % OTHER,
        '{"headSha":"%s","status":"completed"}' % HEAD[:7],
        '{"headSha":null,"status":"completed"}',
        '{"status":"completed"}',
        '{"headSha":"%s","status":"in_progress","status":"completed"}' % HEAD,
        '{"headSha":"%s","status":"completed"' % HEAD,
        '["completed"]',
        '"completed"',
        "42",
    ],
    ids=[
        "in-progress",
        "status-case",
        "no-status",
        "status-not-a-string",
        "other-commit",
        "short-sha",
        "null-head",
        "no-head",
        "duplicate-key",
        "broken-json",
        "array",
        "string",
        "number",
    ],
)
def test_an_incomplete_or_other_commit_marker_is_unobservable(json_text):
    assert answer(marker(json_text)) == "unobservable"


def test_a_marker_over_the_size_bound_is_unobservable():
    padded = '{"headSha":"%s","status":"completed","pad":"%s"}' % (HEAD, "x" * 8200)
    assert answer(marker(padded)) == "unobservable"


def test_the_marker_token_twice_in_one_body_is_unobservable():
    assert answer(completed() + "\n" + completed()) == "unobservable"


def test_a_marker_without_a_closing_comment_is_unobservable():
    assert (
        answer(
            '<!-- codex-security-review:v1 {"headSha":"%s","status":"completed"}' % HEAD
        )
        == "unobservable"
    )


@pytest.mark.parametrize(
    "head",
    [None, "", "abc", HEAD[:39], HEAD + "0", "z" * 40, 7, ["a"]],
    ids=["none", "empty", "short", "39", "41", "not-hex", "int", "list"],
)
def test_a_missing_or_malformed_head_is_unobservable(head):
    got = codex_security_review(payload(comment(REAL_SUMMARY), head=head), CONTRACT)
    assert got == "unobservable"


@pytest.mark.parametrize(
    "bad", [None, [], "text", 3], ids=["none", "list", "str", "int"]
)
def test_a_payload_that_is_not_a_dict_is_unobservable(bad):
    assert codex_security_review(bad, CONTRACT) == "unobservable"


def test_an_empty_codex_identity_set_is_unobservable():
    nobody = SimpleNamespace(codex_bot_login=None, codex_app_slug=None)
    assert (
        codex_security_review(payload(comment(REAL_SUMMARY)), nobody) == "unobservable"
    )


@pytest.mark.parametrize(
    "login",
    ["octocat", "github-actions[bot]", "chatgpt-codex-connector-evil", "", None],
    ids=["human", "other-bot", "lookalike", "empty", "none"],
)
def test_the_same_body_from_another_author_is_unobservable(login):
    got = codex_security_review(payload(comment(REAL_SUMMARY, login=login)), CONTRACT)
    assert got == "unobservable"


def test_a_non_string_body_is_skipped():
    got = codex_security_review(
        payload(comment(None), comment(["x"]), comment(REAL_SUMMARY)), CONTRACT
    )
    assert got == "answered"


def test_the_last_completed_marker_names_the_last_head_codex_reviewed():
    unfinished = marker('{"headSha":"%s","status":"in_progress"}' % ("c" * 40))
    comments = (
        comment(completed(OTHER)),
        comment(completed(HEAD)),
        comment(unfinished),
        comment(completed("d" * 40), login="octocat"),
    )
    assert last_codex_reviewed_head(payload(*comments), CONTRACT) == HEAD
    assert last_codex_reviewed_head(payload(comment(unfinished)), CONTRACT) is None
