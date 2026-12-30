"""GitHub reads that turn comment text into booleans and ids (plan Task 5).

The reads reuse ``argv_events``, ``argv_edits`` (a fixed GraphQL query that ``gh api
graphql`` sends as a POST) and the call budget and page cap of
``superclaude.cli.issue_watch.github``. The comments argv is built with
``argv_rest_page(n, "comments", page, COMMENTS_JQ, repo=repo)`` as ``argv_comments`` does, with one
new jq projection in the manner of ``MARKER_JQ``: the body never leaves jq. Per comment it
returns the id, author login, author id, author type, created time and values computed
inside jq (whether the whole body matches an approval form, the record id and hash of a long
form, and the plan-reply marker with its hash). Python re-validates every captured value
against a fixed pattern before it is used.

Portability note: ``gh --jq`` runs gojq, not jq. The projection uses only ``sub``, ``test``,
``scan``, ``split``, ``ltrimstr``, ``\\A``, ``\\z`` and the inline ``(?i:...)`` group with no
named groups, which both accept. The tests here run jq only; the projection was also run
through ``gh api --jq`` (gojq, gh 2.103.3) on literal comment bodies and gave the same output
as jq for every approval form tested here. FU-1 (precondition j) re-checks it against a live
reply.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass

from superclaude.cli.issue_watch import github as gh
from superclaude.cli.issue_watch.github import (
    CallBudget,
    Read,
    argv_rest_page,
    check_value,
    positive_int,
    rest_read,
    text_value,
    time_value,
)
from superclaude.cli.issue_watch.predicates import (
    EditEvidence,
    LabelEvent,
    merge_approval_events,
)
from superclaude.cli.issue_watch.runner import Runner

from .stage_predicates import CommentFact, PlanMarker

_RECORD_ID = r"ap-[1-9][0-9]*-plan-[0-9a-f]{12}"
# Spaces, tabs and line breaks at either end are ignored and the word `approved` is
# matched in any letter case (the same rule as approval_line.parse); the record id
# and the hash stay exact. These are raw strings: the doubled backslashes are the jq
# string escapes of the program text.
_TRIM_JQ = r'($b | sub("\\A[ \\t\\r\\n]+"; "") | sub("[ \\t\\r\\n]+\\z"; "")) as $t'
_SHORT_LINE = r"\\A(?i:approved)\\z"
_LONG_LINE = rf"\\A(?i:approved) {_RECORD_ID} plan-sha256=[0-9a-f]{{64}}\\z"
_MARKER = rf"<!-- sc:stage:plan id={_RECORD_ID} plan=[0-9a-f]{{64}} -->"

COMMENTS_JQ = (
    '[.[] | (.body // "") as $b'
    f" | {_TRIM_JQ}"
    f' | ($t | test("{_SHORT_LINE}")) as $short'
    f' | ($t | test("{_LONG_LINE}")) as $long'
    f' | ([$b | scan("{_MARKER}")] | first) as $m'
    " | {id, login: .user.login, user_id: .user.id, user_type: .user.type, created_at,"
    " matches_approval_line: ($short or $long),"
    ' approval_form: (if $short then "short" elif $long then "long" else null end),'
    ' approval_record_id: (if $long then ($t | split(" ")[1]) else null end),'
    ' approval_hash: (if $long then ($t | split("=")[1]) else null end),'
    ' plan_marker_record_id: (if $m then ($m | split(" ")[2] | ltrimstr("id=")) else null end),'
    ' plan_marker_hash: (if $m then ($m | split(" ")[3] | ltrimstr("plan=")) else null end)}]'
)
"""The comments projection: the body becomes booleans and fixed-pattern ids."""

_RECORD_ID_RE = re.compile(_RECORD_ID)
_HASH_RE = re.compile(r"[0-9a-f]{64}")
_LOGIN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}(\[bot\])?")
_TYPE_RE = re.compile(r"[A-Za-z]{1,20}")
COMMENTS_UNREADABLE = "comments_unreadable"


def argv_comments_projected(n: int, page: int, repo: str) -> list[str]:
    """One REST page of the issue's comments in ``repo``, reduced by ``COMMENTS_JQ``.

    ``repo`` has no default here: a coordinator for another repository must name it, so a
    forgotten value cannot read IronClaude's issue of the same number.
    """
    return argv_rest_page(n, "comments", page, COMMENTS_JQ, repo=repo)


def _pattern_or_none(value: object, pattern: re.Pattern[str]) -> str | None:
    if value is None:
        return None
    text = text_value(value)
    check_value(pattern.fullmatch(text) is not None)
    return text


def _comment_fact(item: dict) -> CommentFact:
    """One projected comment, every captured value re-validated (a bad shape is malformed)."""
    form = item.get("approval_form")
    check_value(form in (None, "short", "long"))
    check_value(type(item.get("matches_approval_line")) is bool)
    check_value(item["matches_approval_line"] == (form is not None))
    record_id = _pattern_or_none(item.get("approval_record_id"), _RECORD_ID_RE)
    digest = _pattern_or_none(item.get("approval_hash"), _HASH_RE)
    check_value((form == "long") == (record_id is not None and digest is not None))
    marker_id = _pattern_or_none(item.get("plan_marker_record_id"), _RECORD_ID_RE)
    marker_hash = _pattern_or_none(item.get("plan_marker_hash"), _HASH_RE)
    check_value((marker_id is None) == (marker_hash is None))
    user_id = item.get("user_id")
    check_value(user_id is None or (type(user_id) is int and user_id > 0))
    return CommentFact(
        id=positive_int(item.get("id")),
        author_login=_pattern_or_none(item.get("login"), _LOGIN_RE),
        author_id=user_id,
        author_type=_pattern_or_none(item.get("user_type"), _TYPE_RE),
        created_at=time_value(item.get("created_at")),
        approval_form=form,
        approval_record_id=record_id,
        approval_hash=digest,
        plan_marker=PlanMarker(marker_id, marker_hash)
        if marker_id and marker_hash
        else None,
    )


def comments(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
) -> Read:
    """A tuple of ``CommentFact`` for the issue's comments; every failure is ``comments_unreadable``."""
    return rest_read(
        runner,
        budget,
        timeout_for,
        lambda page: argv_comments_projected(n, page, repo),
        _comment_fact,
        COMMENTS_UNREADABLE,
        COMMENTS_UNREADABLE,
        False,
    )


@dataclass(frozen=True)
class StageEvidence:
    comments: tuple[CommentFact, ...]
    events: tuple[LabelEvent, ...]
    edits: EditEvidence


def read_stage_evidence(
    runner: Runner,
    n: int,
    timeout_for: Callable[[], float | None],
    budget: CallBudget | None = None,
    *,
    repo: str,
) -> Read:
    """Read events, comments and edits of ``repo``'s issue under one ``CallBudget``.

    Returns ``Read(StageEvidence)``, or the first failed ``Read`` (value None, a closed
    reason): a partial read never yields an approval. ``repo`` is required and is passed to
    every read; a value that is not ``owner/name`` raises ``ValueError`` before any call.
    """
    gh.repo_argument(repo)
    budget = budget or CallBudget()
    events = gh.events(runner, budget, n, timeout_for, repo=repo)
    if events.value is None:
        return events
    field_events = gh.approval_events(runner, budget, n, timeout_for, repo=repo)
    if field_events.value is None:
        return field_events
    merged = merge_approval_events(events.value, field_events.value)  # type: ignore[arg-type]
    found = comments(runner, budget, n, timeout_for, repo=repo)
    if found.value is None:
        return found
    edits = gh.edits(runner, budget, n, timeout_for, repo=repo)
    if edits.value is None:
        return edits
    return Read(StageEvidence(found.value, merged, edits.value))  # type: ignore[arg-type]


__all__ = [
    "COMMENTS_JQ",
    "COMMENTS_UNREADABLE",
    "StageEvidence",
    "argv_comments_projected",
    "comments",
    "read_stage_evidence",
]
