"""Build, run and read every ``gh`` call the issue watcher makes (design section 8).

Every argv is built here from module constants plus caller values, each
checked here before it enters an argv (``ValueError`` otherwise): the issue
number (``str(n)`` after ``valid_issue_number``), the page number, the paging
cursor, the trigger label and the login. The builders and typed reads for issue data
take the repository as a required keyword, checked by ``repo_argument``;
``argv_role_holders`` and ``argv_approvers_source`` take it by position, and
``argv_user`` and ``user`` take none. No argv asks for a title, body or comment text: the only
body access is ``contains(<marker>)`` inside ``MARKER_JQ``, evaluated by ``gh``'s
embedded jq, so this process receives a boolean. This module reads no clock.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from typing import TypeVar

from .predicates import (
    ADVANCE_MARKER_PREFIX,
    APPROVAL_FIELD_LABEL,
    APPROVAL_FIELD_NAME,
    APPROVAL_FIELD_VALUE,
    CLAIM_MARKER,
    ApproverPolicy,
    ApproverSnapshot,
    Blocker,
    CommentEdit,
    DiscoveredIssue,
    EditEvidence,
    IssueSnapshot,
    LabelEvent,
    Login,
    MarkerEvidence,
    ProjectItem,
    StatusEvent,
    parse_utc,
    valid_issue_number,
)
from .runner import CommandResult, Runner

REPO = "IronbellyOrg/IronClaude"
"""The one repository every argv names (design 8.1, ``R``)."""

PAGE_SIZE = 100
"""REST ``per_page`` value; a full page means another page may follow."""

PAGE_CAP = 5
"""Most pages one paged read may fetch (REST pages or GraphQL cursors)."""

CALL_CAP = 35
"""Most ``gh`` calls one cycle may make (NFR-009)."""

RESERVED_CALLS = 5
"""Calls of ``CALL_CAP`` kept for the FR-011 re-read: issue, label events, ``Approved`` field
events, Project items and the "blocked by" list (issue 999)."""

# --- jq projections (design 8.1, G3, G4, G7) --------------------------------

EVENTS_JQ = (
    "[.[] | {id, event, label: .label.name, actor_id: .actor.id, "
    "actor_login: .actor.login, actor_type: .actor.type, created_at}]"
)
"""G3 projection of one events page."""

BLOCKERS_JQ = "[.[] | {id, state, closed_at}]"
"""Projection of one "blocked by" page (issue 999): no title or body text leaves ``gh``."""


# json.dumps gives a jq string literal, so the marker text is never retyped (DF-21).
def _marker_jq(marker: str) -> str:
    return (
        "[.[] | {id, login: .user.login, created_at, updated_at, "
        f"marker: (.body | contains({json.dumps(marker)}))}}]"
    )


MARKER_JQ = _marker_jq(CLAIM_MARKER)
"""G4 projection of one comments page: the body becomes a boolean."""

ADVANCE_MARKER_JQ = _marker_jq(ADVANCE_MARKER_PREFIX)
"""G4 projection for the coordinator's advance comments (same shape as ``MARKER_JQ``)."""

REREAD_JQ = (
    "{number, state, labels: ([.labels[].name] + [.issue_field_values[]? | "
    f"select(.issue_field_name == {json.dumps(APPROVAL_FIELD_NAME)} and "
    f".single_select_option.name == {json.dumps(APPROVAL_FIELD_VALUE)}) | "
    f"{json.dumps(APPROVAL_FIELD_LABEL)}]), assignees: [.assignees[].login]}}"
)
"""G7 projection of the FR-011 issue re-read.

``Approved`` = ``Yes`` among the issue's field values shows as the pseudo label (R35).
"""

# --- GraphQL queries (design 8.1, G5, G6) -----------------------------------
# [PROPOSAL, UNVERIFIED] drafts from decision DF-14 (research 06, Table 1.5).
# Field names follow the public schema; reply shapes are unverified (FU-1, FU-3).

EDITS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      createdAt
      lastEditedAt
      comments(first: 100, after: $after) {
        nodes { databaseId author { login } createdAt lastEditedAt }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""
"""G5: issue and comment edit timestamps."""

PROJECT_ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      projectItems(first: 100, after: $after) {
        nodes {
          isArchived
          project { id }
          status: fieldValueByName(name: "Status") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
          pipeline: fieldValueByName(name: "Pipeline") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""
"""G6: the issue's Project items with their Status and Pipeline values.

No value time is read: R36 withdrew the rule (R31) that used it.
"""

APPROVAL_EVENTS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      timelineItems(first: 100, after: $after, itemTypes: [ISSUE_FIELD_ADDED_EVENT, ISSUE_FIELD_CHANGED_EVENT, ISSUE_FIELD_REMOVED_EVENT]) {
        nodes {
          __typename
          ... on IssueFieldAddedEvent {
            createdAt
            actor { __typename login ... on User { databaseId } }
            issueField { ... on IssueFieldSingleSelect { name } }
            value
          }
          ... on IssueFieldChangedEvent {
            createdAt
            actor { __typename login ... on User { databaseId } }
            issueField { ... on IssueFieldSingleSelect { name } }
            newValue
          }
          ... on IssueFieldRemovedEvent {
            createdAt
            actor { __typename login ... on User { databaseId } }
            issueField { ... on IssueFieldSingleSelect { name } }
          }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""
"""G8: the issue's issue-field events, who set a field and when (R35)."""

STATUS_EVENTS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      timelineItems(first: 100, after: $after, itemTypes: [PROJECT_V2_ITEM_STATUS_CHANGED_EVENT]) {
        nodes {
          __typename
          ... on ProjectV2ItemStatusChangedEvent {
            createdAt
            previousStatus
            status
            wasAutomated
            actor { __typename login ... on User { databaseId } }
            project { id }
          }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""
"""G9: the issue's Project Status changes, who moved the Status and when (issue 891).

The event-level ``__typename`` is what ``_status_event`` reads for its type check,
as ``APPROVAL_EVENTS_QUERY`` does for its events.
"""

# --- argv builders (design 8.1, G1 to G7) -----------------------------------
# Every REST path call carries --method GET (gh defaults to POST once parameters
# are added); the GraphQL calls are POST and carry no --method (DF-28).


def _issue_arg(n: object) -> str:
    """Return ``str(n)`` for a valid issue number, else raise ``ValueError``."""
    if not valid_issue_number(n):
        raise ValueError("invalid issue number")
    return str(n)


def _page_arg(page: object) -> str:
    """Return ``str(page)`` for an ``int`` page in 1..``PAGE_CAP``."""
    if type(page) is not int or not 1 <= page <= PAGE_CAP:
        raise ValueError("invalid page number")
    return str(page)


# [UNVERIFIED] The cursor alphabet (base64 and URL-safe base64 plus ``:`` and
# ``.``) is assumed; FU-1 confirms it against a captured ``endCursor``.
_CURSOR_RE = re.compile(r"[A-Za-z0-9+/=_.:-]{1,256}")

TRIGGER_MAX_CHARS = 50
"""Longest trigger label the watcher accepts (design 131)."""

# The cycle's login regex (design 348, plan step 6.1); checked here too so no
# other login string can reach a ``--assignee`` argument.
_LOGIN_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")


def _valid_cursor(text: object) -> bool:
    return isinstance(text, str) and _CURSOR_RE.fullmatch(text) is not None


def _cursor_args(after: str | None) -> list[str]:
    """Return ``["-f", "after=<cursor>"]``, or nothing on the first page."""
    if after is None:
        return []
    if not _valid_cursor(after):
        raise ValueError("invalid cursor")
    return ["-f", f"after={after}"]


# A strict ``owner/name``: the owner starts with a letter or digit (so no value can start
# with a dash), the name has no space, slash or leading dash. GitHub's own limits are
# 39 and 100 characters.
_REPO_RE = re.compile(
    r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._][A-Za-z0-9._-]{0,99}"
)


def valid_repo(value: object) -> bool:
    """True for a strict ``owner/name`` string."""
    return (
        isinstance(value, str)
        and _REPO_RE.fullmatch(value) is not None
        and value.split("/")[1] not in (".", "..")
    )


def repo_argument(repo: object) -> str:
    """Return ``repo`` when it is a strict ``owner/name``, else raise ``ValueError``."""
    if not valid_repo(repo):
        raise ValueError("invalid repository")
    assert isinstance(repo, str)
    return repo


def _trigger_arg(trigger: object) -> str:
    """Return ``trigger`` when it is safe as one ``--label`` value.

    Non-empty, at most ``TRIGGER_MAX_CHARS`` characters, no control character,
    no comma (``gh`` splits ``--label`` on commas and ANDs the parts) and no
    leading dash.
    """
    if (
        not isinstance(trigger, str)
        or not 0 < len(trigger) <= TRIGGER_MAX_CHARS
        or trigger.startswith("-")
        or "," in trigger
        or any(ord(c) < 32 or ord(c) == 127 for c in trigger)
    ):
        raise ValueError("invalid trigger label")
    return trigger


def _login_arg(login: object) -> str:
    """Return ``login`` when it matches the GitHub login pattern, else raise."""
    if not isinstance(login, str) or _LOGIN_RE.fullmatch(login) is None:
        raise ValueError("invalid login")
    return login


def argv_user() -> list[str]:
    """G1: own login, account id and the ``Date`` header (FR-002)."""
    return ["gh", "api", "user", "--include"]


def argv_discover(trigger: str, login: str, *, repo: str) -> list[str]:
    """G2: open issues carrying ``trigger`` and assigned to ``login`` (FR-003)."""
    return [
        "gh",
        "issue",
        "list",
        "--repo",
        repo_argument(repo),
        "--state",
        "open",
        "--label",
        _trigger_arg(trigger),
        "--assignee",
        _login_arg(login),
        "--json",
        "number,labels,assignees,state",
        "-L",
        "100",  # the FR-004 fail-closed bound, not PAGE_SIZE
    ]


def argv_rest_page(
    n: object, kind: str, page: object, jq: str, *, repo: str
) -> list[str]:
    """One REST page of ``repos/R/issues/N/<kind>`` projected by ``jq``."""
    return [
        "gh",
        "api",
        "--method",
        "GET",
        f"repos/{repo_argument(repo)}/issues/{_issue_arg(n)}/{kind}",
        "-F",
        f"per_page={PAGE_SIZE}",
        "-F",
        f"page={_page_arg(page)}",
        "--jq",
        jq,
    ]


def argv_events(n: int, page: int, *, repo: str) -> list[str]:
    """G3: one page of the issue's event history (FR-005, FR-006)."""
    return argv_rest_page(n, "events", page, EVENTS_JQ, repo=repo)


def argv_comments(
    n: int, page: int, *, repo: str, marker: str = CLAIM_MARKER
) -> list[str]:
    """G4: one page of the issue's comments, reduced to marker evidence (FR-009)."""
    jq = MARKER_JQ if marker == CLAIM_MARKER else _marker_jq(marker)
    return argv_rest_page(n, "comments", page, jq, repo=repo)


def argv_blockers(n: int, page: int, *, repo: str) -> list[str]:
    """One page of the issues that block ``n`` (issue 999)."""
    return argv_rest_page(n, "dependencies/blocked_by", page, BLOCKERS_JQ, repo=repo)


ROLE_PERMISSIONS = ("maintain", "admin")
"""The two ``permission`` filters of the collaborator list (maintain and above)."""

ROLE_HOLDERS_JQ = (
    "[.[] | {id, type, role_name, "
    "permissions: {admin: .permissions.admin, maintain: .permissions.maintain}}]"
)
"""Role read projection: maps fields only, never filters rows (a short page ends paging)."""


def argv_role_holders(repo: str, permission: str, page: int) -> list[str]:
    """One page of the collaborators of ``repo`` holding ``permission`` or above.

    ``--include`` sits directly before ``--jq`` so a rate-limited reply keeps its
    ``Retry-After`` header; ``--jq`` and its filter stay the last two arguments.
    """
    if permission not in ROLE_PERMISSIONS:
        raise ValueError("invalid permission")
    return [
        "gh",
        "api",
        "--method",
        "GET",
        f"repos/{repo_argument(repo)}/collaborators",
        "-F",
        f"permission={permission}",
        "-F",
        "affiliation=all",
        "-F",
        f"per_page={PAGE_SIZE}",
        "-F",
        f"page={_page_arg(page)}",
        "--include",
        "--jq",
        ROLE_HOLDERS_JQ,
    ]


APPROVERS_QUERY = """query($owner: String!, $name: String!, $expr: String!, $ref: String!) {
  repository(owner: $owner, name: $name) {
    object(expression: $expr) {
      ... on Blob { text oid byteSize isBinary isTruncated }
    }
    ref(qualifiedName: $ref) { target { oid } }
  }
}"""
"""Approvers list read: the blob text and the branch tip commit in one request."""

_BRANCH_BAD_CHARS = frozenset(":*~^?[\\")


def _branch_arg(branch: object) -> str:
    """Return ``branch`` when it is a plain branch name, else raise ``ValueError``."""
    if (
        not isinstance(branch, str)
        or not branch
        or branch.startswith(("-", "/", "refs/"))
        or ".." in branch
        or any(
            c.isspace() or ord(c) < 32 or ord(c) == 127 or c in _BRANCH_BAD_CHARS
            for c in branch
        )
    ):
        raise ValueError("invalid branch")
    return branch


def _path_arg(path: object) -> str:
    """Return ``path`` when it is a relative file path, else raise ``ValueError``."""
    if (
        not isinstance(path, str)
        or any(part in ("", ".", "..") for part in path.split("/"))
        or any(ord(c) < 32 or ord(c) == 127 for c in path)
    ):
        raise ValueError("invalid path")
    return path


def valid_branch(value: object) -> bool:
    """True for a branch name ``argv_approvers_source`` accepts."""
    try:
        _branch_arg(value)
    except ValueError:
        return False
    return True


def valid_source_path(value: object) -> bool:
    """True for a file path ``argv_approvers_source`` accepts."""
    try:
        _path_arg(value)
    except ValueError:
        return False
    return True


def argv_approvers_source(repo: str, branch: str, path: str) -> list[str]:
    """One request for the blob at ``path`` on ``branch`` and the branch tip commit.

    Owner, name, branch and path travel as GraphQL variables (``-f`` sends them as
    plain strings), never inside the query text. The expression always starts with
    ``refs/heads/``, so a tag or another ref of the same name cannot stand in.
    """
    owner, name = repo_argument(repo).split("/")
    ref = f"refs/heads/{_branch_arg(branch)}"
    return [
        "gh",
        "api",
        "graphql",
        "-f",
        f"query={APPROVERS_QUERY}",
        "-f",
        f"owner={owner}",
        "-f",
        f"name={name}",
        "-f",
        f"expr={ref}:{_path_arg(path)}",
        "-f",
        f"ref={ref}",
    ]


def _argv_graphql(query: str, n: object, after: str | None, *, repo: str) -> list[str]:
    """One GraphQL page; ``-F`` sends ``number`` typed, no ``after`` sends null.

    ``owner`` and ``name`` are string variables (the query declares them non-null), so a
    call that forgets the repository fails instead of reading another one.
    """
    owner, name = repo_argument(repo).split("/")
    return [
        "gh",
        "api",
        "graphql",
        "-f",
        f"query={query}",
        "-f",
        f"owner={owner}",
        "-f",
        f"name={name}",
        "-F",
        f"number={_issue_arg(n)}",
        *_cursor_args(after),
    ]


def argv_edits(n: int, after: str | None = None, *, repo: str) -> list[str]:
    """G5: one page of issue and comment edit timestamps."""
    return _argv_graphql(EDITS_QUERY, n, after, repo=repo)


def argv_project_items(n: int, after: str | None = None, *, repo: str) -> list[str]:
    """G6: one page of the issue's Project items (FR-007)."""
    return _argv_graphql(PROJECT_ITEMS_QUERY, n, after, repo=repo)


def argv_approval_events(n: int, after: str | None = None, *, repo: str) -> list[str]:
    """G8: one page of the issue's issue-field events (R35)."""
    return _argv_graphql(APPROVAL_EVENTS_QUERY, n, after, repo=repo)


def argv_status_events(n: int, after: str | None = None, *, repo: str) -> list[str]:
    """G9: one page of the issue's Project Status change events (issue 891)."""
    return _argv_graphql(STATUS_EVENTS_QUERY, n, after, repo=repo)


def argv_reread(n: int, *, repo: str) -> list[str]:
    """G7: re-read the issue's number, state, labels and assignees (FR-011)."""
    return [
        "gh",
        "api",
        "--method",
        "GET",
        f"repos/{repo_argument(repo)}/issues/{_issue_arg(n)}",
        "--jq",
        REREAD_JQ,
    ]


# --- reply classification (design 8.2) --------------------------------------

# [UNVERIFIED] gh stderr text and GraphQL error type names (design line 590,
# DF-37). Kept in this ONE table so the live test can correct them in one place.
GH_ERROR_SIGNS: dict[str, tuple[str, ...]] = {
    "auth_stderr": ("HTTP 401", "gh auth login"),
    "scope_types": ("INSUFFICIENT_SCOPES",),
    "scope_stderr": ("read:project",),
    "rate_status_stderr": ("HTTP 403", "HTTP 429"),
    "rate_text_stderr": ("rate limit",),  # matched case-insensitively
    "rate_types": ("RATE_LIMITED",),
    "transient_stderr_re": (r"HTTP 5[0-9]{2}",),
}
"""Every stderr substring, regex and GraphQL error type ``classify`` matches."""


@dataclass(frozen=True)
class Reply:
    """One classified runner result; ``payload`` is the parsed JSON when ``ok``."""

    kind: str
    result: CommandResult
    payload: object


def _split_include(stdout: str) -> tuple[dict[str, str], str] | None:
    """Split ``--include`` output into lower-cased headers and the body.

    Layout (shape unverified): status line, ``Name: value`` lines, a blank line,
    then the body. Any other layout gives None.
    """
    head, sep, body = stdout.replace("\r\n", "\n").partition("\n\n")
    lines = head.split("\n")
    if not sep or not lines[0].startswith("HTTP/"):
        return None
    headers: dict[str, str] = {}
    for line in lines[1:]:
        name, colon, value = line.partition(":")
        if not colon:
            return None
        headers[name.strip().lower()] = value.strip()
    return headers, body


def _body(result: CommandResult, include_headers: bool) -> str | None:
    """Return the reply body, or None when the ``--include`` layout is wrong."""
    if not include_headers:
        return result.stdout
    split = _split_include(result.stdout)
    return None if split is None else split[1]


def _parse_json(text: str | None) -> tuple[bool, object]:
    """Return ``(True, value)`` when ``text`` parses as JSON, else ``(False, None)``."""
    if text is None:
        return False, None
    try:
        return True, json.loads(text)
    except (ValueError, RecursionError):
        return False, None


def _graphql_error_types(text: str | None) -> set[str]:
    """Return the string ``errors[].type`` values of a GraphQL reply body."""
    ok, value = _parse_json(text)
    errors = value.get("errors") if ok and isinstance(value, dict) else None
    if not isinstance(errors, list):
        return set()
    return {
        e["type"]
        for e in errors
        if isinstance(e, dict) and isinstance(e.get("type"), str)
    }


def _any_in(signs: str, text: str) -> bool:
    """True when ``text`` contains one of the ``GH_ERROR_SIGNS[signs]`` substrings."""
    return any(s in text for s in GH_ERROR_SIGNS[signs])


def classify(result: CommandResult, *, include_headers: bool = False) -> Reply:
    """Map one runner result to a ``Reply`` (design table 8.2, rows in order).

    ``include_headers`` is True only for G1, whose JSON follows the header
    block. There is no exit-code rule beyond exit 0 (DF-37); a spawn error has
    no output and falls to ``failed``.
    """
    if result.timed_out:
        return Reply("timeout", result, None)
    body = _body(result, include_headers)
    if result.returncode == 0:
        ok, value = _parse_json(body)
        return Reply("ok", result, value) if ok else Reply("non_json", result, None)
    stderr = result.stderr
    types = _graphql_error_types(body)
    if _any_in("auth_stderr", stderr):
        return Reply("auth_failed", result, None)
    if types & set(GH_ERROR_SIGNS["scope_types"]) or _any_in("scope_stderr", stderr):
        return Reply("scope_missing", result, None)
    rate_text = any(s in stderr.lower() for s in GH_ERROR_SIGNS["rate_text_stderr"])
    if (_any_in("rate_status_stderr", stderr) and rate_text) or types & set(
        GH_ERROR_SIGNS["rate_types"]
    ):
        return Reply("rate_limited", result, None)
    if any(re.search(p, stderr) for p in GH_ERROR_SIGNS["transient_stderr_re"]):
        return Reply("transient", result, None)
    return Reply("failed", result, None)


# --- rate-limit time (design 8.3, DF-35) ------------------------------------

RATE_LIMIT_MAX_WAIT_S = 3600
"""Longest wait taken from a header; anything else clamps to this (FR-028)."""


def _g1_header(result: CommandResult, name: str) -> str | None:
    """Return header ``name`` of a G1 (``--include``) result, else None."""
    if "--include" not in result.argv:
        return None
    split = _split_include(result.stdout)
    return None if split is None else split[0].get(name)


def _header_int(result: CommandResult, name: str) -> int | None:
    """Return a G1 header as a non-negative ``int``, or None when unparseable."""
    value = _g1_header(result, name)
    if value is None or not re.fullmatch(r"[0-9]+", value):
        return None
    return int(value)


def retry_after(result: CommandResult) -> int | None:
    """Return the ``Retry-After`` seconds of a G1 result, or None when absent."""
    return _header_int(result, "retry-after")


def date_header(result: CommandResult) -> datetime | None:
    """Return the G1 ``Date`` header as an aware time, or None when unparseable.

    An unparseable ``Date`` skips the skew check (DF-35).
    """
    value = _g1_header(result, "date")
    if value is None:
        return None
    try:
        parsed = parsedate_to_datetime(value)
    except (TypeError, ValueError, IndexError, OverflowError):
        return None
    if parsed is None:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def rate_limit_wait(result: CommandResult, now: datetime) -> tuple[datetime, str]:
    """Return ``(next_permitted_at, reason)`` for a rate-limited result.

    ``Retry-After`` in 1..3600 s wins; else an ``x-ratelimit-reset`` epoch later
    than ``now`` by at most 3600 s; else now + 3600 s, ``rate_limit_clamped``.
    ``now`` must be timezone-aware.
    """
    seconds = retry_after(result)
    if seconds is not None and 0 < seconds <= RATE_LIMIT_MAX_WAIT_S:
        return now + timedelta(seconds=seconds), "rate_limited"
    reset = _header_int(result, "x-ratelimit-reset")
    if reset is not None and 0 < reset - now.timestamp() <= RATE_LIMIT_MAX_WAIT_S:
        return datetime.fromtimestamp(reset, tz=timezone.utc), "rate_limited"
    return now + timedelta(seconds=RATE_LIMIT_MAX_WAIT_S), "rate_limit_clamped"


# --- call budget (NFR-009) and read results ----------------------------------


class CallBudget:
    """Counts one cycle's ``gh`` calls against ``CALL_CAP`` (NFR-009).

    Per-issue calls share ``CALL_CAP``; the last ``RESERVED_CALLS`` of them are
    kept for the FR-011 re-read. Shared calls (G1, G2) are counted apart.
    """

    def __init__(self) -> None:
        self.calls = 0
        self.shared_calls = 0

    def spend(self, reserved: bool = False) -> bool:
        """Count one per-issue call; False (nothing counted) when it would breach."""
        cap = CALL_CAP if reserved else CALL_CAP - RESERVED_CALLS
        if self.calls >= cap:
            return False
        self.calls += 1
        return True

    def spend_shared(self) -> None:
        """Count one shared call; shared calls are never refused."""
        self.shared_calls += 1

    @property
    def total(self) -> int:
        """Every call counted this cycle, the ``gh_calls`` audit value."""
        return self.calls + self.shared_calls


@dataclass(frozen=True)
class Read:
    """The result of one typed read.

    ``value`` is the parsed data, ``reason`` the skip reason (None when read),
    ``kind`` the ``Reply`` kind and ``retry_after_s`` a G1 ``Retry-After`` value.
    """

    value: object
    reason: str | None = None
    kind: str = "ok"
    retry_after_s: int | None = None


# --- typed reads: shared machinery (design 8.2, DF-18, DF-19) ----------------
# A failed read has ``value`` None. Its ``kind`` is the ``Reply`` kind, or
# ``non_json`` (an ok reply of the wrong shape), ``incomplete`` (page cap,
# repeated id or cursor), ``budget_exhausted`` (no call made) and, for
# discovery only, ``truncated`` or ``discovery_duplicate``.

DISCOVERY_BOUND = 100
"""Discovery results at or above this count fail closed (FR-004)."""

_SHARED_REASONS = {
    "timeout": "gh_timeout",
    "transient": "gh_timeout",
    "non_json": "gh_non_json",
    "rate_limited": "rate_limited",
    "scope_missing": "project_read_failed",
}
"""Cycle reason of a failed G1 or G2 reply; anything else is ``gh_auth_failed``."""


_ROLE_KINDS = {
    "timeout": "gh_timeout",
    "transient": "gh_timeout",
    "scope_missing": "failed",
    "failed": "failed",
    "auth_failed": "auth_failed",
    "rate_limited": "rate_limited",
    "non_json": "non_json",
    "incomplete": "incomplete",
    "budget_exhausted": "budget_exhausted",
    "cannot_list": "cannot_list",
}
"""Closed role read kind of every kind a role read can return (unknown: ``failed``)."""


class _Malformed(Exception):
    """Raised inside a parser when an ok reply has a shape the read rejects."""


def check_value(ok: bool) -> None:
    if not ok:
        raise _Malformed


def _obj(value: object) -> dict:
    if not isinstance(value, dict):
        raise _Malformed
    return value


def _list(value: object) -> list:
    if not isinstance(value, list):
        raise _Malformed
    return value


def positive_int(value: object) -> int:
    """An ``int`` above zero; ``bool`` fails ``type(v) is int`` (DF-18)."""
    if type(value) is not int or value <= 0:
        raise _Malformed
    return value


def text_value(value: object) -> str:
    if not isinstance(value, str):
        raise _Malformed
    return value


def _opt_text(value: object) -> str | None:
    return None if value is None else text_value(value)


def time_value(value: object) -> datetime:
    try:
        return parse_utc(text_value(value))
    except ValueError:
        raise _Malformed from None


def _opt_time(value: object) -> datetime | None:
    return None if value is None else time_value(value)


def _names(value: object, key: str) -> tuple[str, ...]:
    """The ``key`` strings of a list of objects, e.g. ``labels[].name``."""
    return tuple(text_value(_obj(v).get(key)) for v in _list(value))


def _texts(value: object) -> tuple[str, ...]:
    return tuple(text_value(v) for v in _list(value))


def _call(
    runner: Runner,
    budget: CallBudget | None,
    timeout_for: Callable[[], float | None],
    argv: list[str],
    *,
    reserved: bool = False,
    include_headers: bool = False,
) -> Reply | None:
    """Spend one call, then run ``argv``; None when no call may start.

    ``budget`` is None for the shared calls G1 and G2, which the cycle counts
    with ``CallBudget.spend_shared``.
    """
    timeout = timeout_for()
    if timeout is None:
        return None
    if budget is not None and not budget.spend(reserved):
        return None
    result = runner.run(argv, timeout)
    return classify(result, include_headers=include_headers)


def _failed(reply: Reply, reason: str) -> Read:
    return Read(None, reason, reply.kind, retry_after(reply.result))


def _shared_failed(reply: Reply) -> Read:
    return _failed(reply, _SHARED_REASONS.get(reply.kind, "gh_auth_failed"))


_NO_CALL = Read(None, "budget_exhausted", "budget_exhausted")
_SHARED_NO_CALL = Read(None, "gh_timeout", "timeout")


def rest_read(
    runner: Runner,
    budget: CallBudget | None,
    timeout_for: Callable[[], float | None],
    argv_for_page: Callable[[int], list[str]],
    parse: Callable[[dict], object | None],
    unreadable: str,
    incomplete: str,
    reserved: bool,
    *,
    on_fail: Callable[[Reply], Read] | None = None,
    include_headers: bool = False,
) -> Read:
    """Page a G3 or G4 read (design 8.2 table, DF-19); ``parse`` None drops an item.

    ``budget`` None spends no per-issue call; ``on_fail`` replaces the failure
    result of a non-``ok`` reply; ``include_headers`` splits an ``--include``
    header block from the body.
    """
    values: list[object] = []
    seen: set[int] = set()
    for page in range(1, PAGE_CAP + 1):
        reply = _call(
            runner,
            budget,
            timeout_for,
            argv_for_page(page),
            reserved=reserved,
            include_headers=include_headers,
        )
        if reply is None:
            return _NO_CALL
        if reply.kind != "ok":
            if on_fail is not None:
                return on_fail(reply)
            return _failed(reply, unreadable)
        try:
            items = _list(reply.payload)
            check_value(len(items) <= PAGE_SIZE)
            for item in items:
                item_id = positive_int(_obj(item).get("id"))
                if item_id in seen:
                    return Read(None, incomplete, "incomplete")
                seen.add(item_id)
                parsed = parse(item)
                if parsed is not None:
                    values.append(parsed)
        except _Malformed:
            return Read(None, unreadable, "non_json")
        if len(items) < PAGE_SIZE:
            return Read(tuple(values))
    return Read(None, incomplete, "incomplete")


ROLE_READ_TOTAL_S = 60
"""Total seconds one role read (both lists) may take, in the watcher and the verbs."""

ROLE_UNREADABLE_REASON = "approver_roles_unreadable"

_CANNOT_LIST_RE = re.compile(r"HTTP 40[34]\b")
"""A plain 403 (no rate-limit text, so not ``rate_limited``) or a 404 on the list."""


def _role_on_fail(reply: Reply) -> Read:
    """Map a failed role-list reply; a plain 403 or 404 means the list is not allowed."""
    if reply.kind == "failed" and _CANNOT_LIST_RE.search(reply.result.stderr):
        return Read(None, "cannot_list", "cannot_list", retry_after(reply.result))
    return _failed(reply, ROLE_UNREADABLE_REASON)


def _role_row(item: dict) -> int | None:
    """The id of a qualifying row, None for another kind of holder, else malformed.

    ``role_name`` must be a non-empty string on every row. A present ``permissions``
    boolean that is false for the matching role contradicts the row; an absent
    (null) one is no information.
    """
    role = item.get("role_name")
    if not isinstance(role, str) or not role:
        raise _Malformed
    perms = item.get("permissions")
    perms = {} if perms is None else _obj(perms)
    for key in ("admin", "maintain"):
        flag = perms.get(key)
        check_value(flag is None or isinstance(flag, bool))
        check_value(not (role == key and flag is False))
    if item.get("type") != "User" or role not in ROLE_PERMISSIONS:
        return None
    return item["id"]


def _role_result(read: Read) -> Read:
    """Put a failed read's kind through ``_ROLE_KINDS``; a good read passes through."""
    if read.value is not None:
        return read
    kind = _ROLE_KINDS.get(read.kind, "failed")
    return Read(None, read.reason, kind, read.retry_after_s)


def repo_role_holders(
    runner: Runner, timeout_for: Callable[[], float | None], *, repo: str
) -> Read:
    """The ids of the users holding maintain or admin on ``repo`` (a ``frozenset``).

    Two paged reads (``maintain``, then ``admin``) over shared calls (no per-issue
    budget). Any failure stops at once and gives a failed ``Read`` whose kind is in
    ``ROLE_READ_KINDS``; no id of a failed read is returned.
    """
    holders: set[int] = set()
    for permission in ROLE_PERMISSIONS:
        read = rest_read(
            runner,
            None,
            timeout_for,
            lambda page, p=permission: argv_role_holders(repo, p, page),
            _role_row,
            ROLE_UNREADABLE_REASON,
            ROLE_UNREADABLE_REASON,
            False,
            on_fail=_role_on_fail,
            include_headers=True,
        )
        if read.value is None:
            return _role_result(read)
        holders.update(read.value)  # type: ignore[arg-type]
    return Read(frozenset(holders))


APPROVERS_UNREADABLE_REASON = "approvers_unreadable"

_HEX40_RE = re.compile(r"[0-9a-f]{40}")


@dataclass(frozen=True)
class ApproversBlob:
    """A good approvers read: the list bytes, the branch tip commit and the blob id."""

    data: bytes
    commit: str
    oid: str


class _NotFound(Exception):
    """Raised inside the approvers parser when the repository, branch or file is absent."""


def _approvers_blob(body: dict) -> ApproversBlob:
    repository = _obj(body.get("data")).get("repository")
    if repository is None:
        raise _NotFound
    repository = _obj(repository)
    ref = repository.get("ref")
    blob = repository.get("object")
    if ref is None or blob is None:
        raise _NotFound
    commit = text_value(_obj(_obj(ref).get("target")).get("oid"))
    blob = _obj(blob)
    oid = text_value(blob.get("oid"))
    size = blob.get("byteSize")
    # An absent key (a directory is not a Blob) is not False, so it fails closed.
    check_value(blob.get("isBinary") is False and blob.get("isTruncated") is False)
    check_value(
        _HEX40_RE.fullmatch(commit) is not None and _HEX40_RE.fullmatch(oid) is not None
    )
    data = text_value(blob.get("text")).encode("utf-8")
    check_value(type(size) is int and size == len(data))
    return ApproversBlob(data, commit, oid)


def read_approvers_source(
    runner: Runner,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
    branch: str,
    path: str,
) -> Read:
    """Read the approvers list file from ``branch`` of ``repo`` with one shared call.

    The value of a good read is an ``ApproversBlob``. A failed read has the reason
    ``approvers_unreadable`` and a closed kind: ``not_found`` (no repository, branch
    or file), ``malformed`` (a truncated, binary or non-file object, a bad commit or
    blob id, a size that does not match the text), or the role-read kinds
    (``gh_timeout``, ``auth_failed``, ``rate_limited``, ``non_json``, ``failed``).
    No per-issue budget is spent: the caller counts the call with ``spend_shared``.
    """
    reply = _call(runner, None, timeout_for, argv_approvers_source(repo, branch, path))
    if reply is None:
        return Read(None, APPROVERS_UNREADABLE_REASON, "gh_timeout")
    if reply.kind != "ok":
        return _role_result(_failed(reply, APPROVERS_UNREADABLE_REASON))
    try:
        body = _obj(reply.payload)
        if body.get("errors") is not None:
            return _role_result(
                Read(None, APPROVERS_UNREADABLE_REASON, _errors_kind(reply.result))
            )
        return Read(_approvers_blob(body))
    except _NotFound:
        return Read(None, APPROVERS_UNREADABLE_REASON, "not_found")
    except (_Malformed, ValueError):
        return Read(None, APPROVERS_UNREADABLE_REASON, "malformed")


def approver_snapshot(
    policy: ApproverPolicy,
    runner: Runner,
    timeout_for: Callable[[], float | None],
    *,
    now: datetime,
) -> ApproverSnapshot:
    """Read the role holders once when the policy's role rule is on.

    Rule off: no call, state ``off``. Otherwise state ``ok`` with the holders, or
    ``rate_limited`` (with ``wait_s``) or ``unreadable`` (with the closed kind).
    """
    if policy.role_rule == "off":
        return ApproverSnapshot(policy)
    read = repo_role_holders(runner, timeout_for, repo=policy.repo)
    if read.value is not None:
        return ApproverSnapshot(
            policy,
            role_ids=read.value,
            role_state="ok",
            read_at=now,  # type: ignore[arg-type]
        )
    if read.kind == "rate_limited":
        wait = read.retry_after_s
        if wait is None or not 1 <= wait <= RATE_LIMIT_MAX_WAIT_S:
            wait = RATE_LIMIT_MAX_WAIT_S
        return ApproverSnapshot(
            policy, role_state="rate_limited", role_read_kind=read.kind, wait_s=wait
        )
    return ApproverSnapshot(policy, role_state="unreadable", role_read_kind=read.kind)


def bounded_timeout_for(
    timeout_for: Callable[[], float | None],
    now: Callable[[], datetime],
    total_s: float,
) -> Callable[[], float | None]:
    """A timeout function that stops allowing calls ``total_s`` after its first use.

    The start is taken at the first call. Elapsed time is checked first, so a
    spent budget never calls ``timeout_for``; otherwise the smaller of its answer
    and the time left is returned. Elapsed time never goes down: a backward
    clock step cannot give time back (a forward step only ends the budget early).
    """
    start: list[datetime] = []
    peak = [0.0]

    def bounded() -> float | None:
        current = now()
        if not start:
            start.append(current)
        peak[0] = max(peak[0], (current - start[0]).total_seconds())
        left = total_s - peak[0]
        if left <= 0:
            return None
        allowed = timeout_for()
        return None if allowed is None else min(allowed, left)

    return bounded


def _errors_kind(result: CommandResult) -> str:
    """Kind of an exit-0 GraphQL reply that carries an ``errors`` list."""
    types = _graphql_error_types(result.stdout)
    if types & set(GH_ERROR_SIGNS["scope_types"]):
        return "scope_missing"
    if types & set(GH_ERROR_SIGNS["rate_types"]):
        return "rate_limited"
    return "failed"


_I = TypeVar("_I")
_N = TypeVar("_N")


def _graphql_read(
    runner: Runner,
    budget: CallBudget,
    timeout_for: Callable[[], float | None],
    argv_for_cursor: Callable[[str | None], list[str]],
    connection: str,
    parse_issue: Callable[[dict], _I],
    parse_node: Callable[[object], _N],
    unreadable: str,
    reserved: bool,
) -> Read | tuple[_I, tuple[_N, ...]]:
    """Page a G5 or G6 read (design line 575, DF-19).

    Returns ``(parse_issue(first page's issue), nodes)``, or a failed ``Read``.
    Complete only when ``hasNextPage`` is false; every failure gives
    ``unreadable``.
    """
    nodes_out: list[_N] = []
    first: list[_I] = []  # the first page's issue fields
    cursors: set[str] = set()
    after: str | None = None
    for page in range(1, PAGE_CAP + 1):
        reply = _call(
            runner, budget, timeout_for, argv_for_cursor(after), reserved=reserved
        )
        if reply is None:
            return _NO_CALL
        if reply.kind != "ok":
            return _failed(reply, unreadable)
        try:
            body = _obj(reply.payload)
            if body.get("errors") is not None:
                return Read(None, unreadable, _errors_kind(reply.result))
            issue = _obj(_obj(_obj(body.get("data")).get("repository")).get("issue"))
            conn = _obj(issue.get(connection))
            nodes = _list(conn.get("nodes"))
            check_value(len(nodes) <= PAGE_SIZE)
            info = _obj(conn.get("pageInfo"))
            more = info.get("hasNextPage")
            check_value(type(more) is bool)
            cursor = _opt_text(info.get("endCursor"))
            fields = parse_issue(issue)
            nodes_out += [parse_node(n) for n in nodes]
        except _Malformed:
            return Read(None, unreadable, "non_json")
        if page == 1:
            first.append(fields)
        if cursor and cursor in cursors:
            return Read(None, unreadable, "incomplete")
        if not more:
            return first[0], tuple(nodes_out)
        if not cursor:
            return Read(None, unreadable, "incomplete")
        if not _valid_cursor(cursor):  # it is about to become an argv item
            return Read(None, unreadable, "non_json")
        cursors.add(cursor)
        after = cursor
    return Read(None, unreadable, "incomplete")


# --- typed reads: item parsers (DF-18 null rules) ----------------------------


def _event(item: dict) -> LabelEvent:
    """One G3 item; label and actor fields are required only for (un)labeled."""
    event = text_value(item.get("event"))
    labelled = event in ("labeled", "unlabeled")
    text = text_value if labelled else _opt_text
    actor_id = item.get("actor_id")
    return LabelEvent(
        id=positive_int(item.get("id")),
        event=event,
        label=text(item.get("label")),
        actor_id=positive_int(actor_id) if labelled or actor_id is not None else None,
        actor_login=text(item.get("actor_login")),
        actor_type=text(item.get("actor_type")),
        created_at=time_value(item.get("created_at")),
    )


def _marker(item: dict) -> MarkerEvidence | None:
    """One G4 item; a null ``login`` is never the own login, so it is dropped."""
    marker = item.get("marker")
    check_value(type(marker) is bool)
    value = MarkerEvidence(
        id=positive_int(item.get("id")),
        login=_opt_text(item.get("login")) or "",
        created_at=time_value(item.get("created_at")),
        updated_at=time_value(item.get("updated_at")),
        marker=bool(marker),
    )
    return value if value.login else None


def _edited_at(d: dict) -> datetime | None:
    """``lastEditedAt``: an explicit null is "never edited"; a missing key is not.

    A reply without the key is a shape change, and incomplete evidence must not
    read as "unchanged" (``predicates.unchanged_since``), so it is malformed.
    """
    check_value("lastEditedAt" in d)
    return _opt_time(d["lastEditedAt"])


def _edit_issue(issue: dict) -> tuple[datetime, datetime | None]:
    return time_value(issue.get("createdAt")), _edited_at(issue)


def _comment_edit(node: object) -> CommentEdit:
    d = _obj(node)
    author = d.get("author")
    return CommentEdit(
        database_id=positive_int(d.get("databaseId")),
        author_login=None if author is None else text_value(_obj(author).get("login")),
        created_at=time_value(d.get("createdAt")),
        last_edited_at=_edited_at(d),
    )


def _project_item(node: object) -> ProjectItem:
    d = _obj(node)
    archived = d.get("isArchived")
    check_value(type(archived) is bool)
    return ProjectItem(
        is_archived=bool(archived),
        project_id=text_value(_obj(d.get("project")).get("id")),
        status_name=_single_select(d.get("status")),
        pipeline_name=_single_select(d.get("pipeline")),
    )


_FIELD_EVENT_TYPES = {
    "IssueFieldAddedEvent": "value",
    "IssueFieldChangedEvent": "newValue",
    "IssueFieldRemovedEvent": None,
}


def _field_event(node: object) -> LabelEvent | None:
    """One G8 node as a ``LabelEvent`` for ``Approved``, or None for another field.

    The event id is the time in whole epoch seconds (shortcut: two approval
    events on one issue inside one second share an id, because the GraphQL node
    id is a string; upgrade when the approval record can store a string id).
    A bot or deleted actor has no ``databaseId``: ``actor_id`` 0 is no approver,
    yet its removal still withdraws the approval.
    """
    d = _obj(node)
    kind = text_value(d.get("__typename"))
    check_value(kind in _FIELD_EVENT_TYPES)
    created = time_value(d.get("createdAt"))
    check_value("actor" in d)
    actor = d["actor"]
    actor_id, login, actor_type = 0, None, None
    if actor is not None:
        a = _obj(actor)
        login, actor_type = text_value(a.get("login")), text_value(a.get("__typename"))
        db = a.get("databaseId")
        actor_id = positive_int(db) if db is not None else 0
    check_value("issueField" in d)
    name = _obj(d["issueField"]).get("name") if d["issueField"] is not None else None
    key = _FIELD_EVENT_TYPES[kind]
    value = None
    if key is not None:
        check_value(key in d)
        value = _opt_text(d[key])
    if name != APPROVAL_FIELD_NAME:
        return None
    on = key is not None and value == APPROVAL_FIELD_VALUE
    return LabelEvent(
        id=int(created.timestamp()),
        event="labeled" if on else "unlabeled",
        label=APPROVAL_FIELD_LABEL,
        actor_id=actor_id,
        actor_login=login,
        actor_type=actor_type,
        created_at=created,
    )


def _status_event(node: object) -> StatusEvent:
    """One G9 node as a ``StatusEvent``; any other node, key or type is malformed.

    A null actor, or an actor without ``databaseId`` (a bot), gives ``actor_id``
    0, which is never an approver; a null project gives ``project_id`` None. A
    null ``previousStatus`` (the first Status the item ever had) reads as "".
    """
    d = _obj(node)
    check_value(text_value(d.get("__typename")) == "ProjectV2ItemStatusChangedEvent")
    created = time_value(d.get("createdAt"))
    for key in ("previousStatus", "status", "wasAutomated", "actor", "project"):
        check_value(key in d)
    check_value(type(d["wasAutomated"]) is bool)
    actor_id, login, actor_type = 0, None, None
    if d["actor"] is not None:
        a = _obj(d["actor"])
        login, actor_type = text_value(a.get("login")), text_value(a.get("__typename"))
        db = a.get("databaseId")
        actor_id = positive_int(db) if db is not None else 0
    project_id = (
        None if d["project"] is None else text_value(_obj(d["project"]).get("id"))
    )
    return StatusEvent(
        created_at=created,
        status=text_value(d["status"]),
        previous_status=_opt_text(d["previousStatus"]) or "",
        automated=d["wasAutomated"],
        actor_id=actor_id,
        actor_type=actor_type,
        actor_login=login,
        project_id=project_id,
    )


def _single_select(value: object) -> str | None:
    """Name of one single-select value; an absent value (null) has no name."""
    if value is None:
        return None
    return _opt_text(_obj(value).get("name"))


# --- typed reads: public API --------------------------------------------------
# ``timeout_for`` returns the next call's timeout, or None when no new ``gh``
# call may start (under 5 s left, design 8.5). Every read returns a ``Read`` and
# never raises for a malformed reply.


def user(runner: Runner, timeout_for: Callable[[], float | None]) -> Read:
    """G1: a ``Login`` (own login, account id, ``Date`` header) (FR-002).

    The login regex and the ``owner_account_id`` compare are the cycle's.
    """
    reply = _call(runner, None, timeout_for, argv_user(), include_headers=True)
    if reply is None:
        return _SHARED_NO_CALL
    if reply.kind != "ok":
        return _shared_failed(reply)
    try:
        d = _obj(reply.payload)
        value = Login(
            text_value(d.get("login")),
            positive_int(d.get("id")),
            date_header(reply.result),
        )
    except _Malformed:
        return Read(None, "gh_non_json", "non_json")
    return Read(value)


def discover(
    runner: Runner,
    trigger: str,
    login: str,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
) -> Read:
    """G2: a tuple of ``DiscoveredIssue`` (FR-003, FR-004).

    ``DISCOVERY_BOUND`` or more results give ``truncated``, a repeated number
    ``discovery_duplicate`` and any malformed element ``non_json``. Raises
    ``ValueError`` before any call for a ``trigger`` or ``login`` that is unsafe
    as a command-line value (the cycle checks both first).
    """
    reply = _call(runner, None, timeout_for, argv_discover(trigger, login, repo=repo))
    if reply is None:
        return _SHARED_NO_CALL
    if reply.kind != "ok":
        return _shared_failed(reply)
    issues: list[DiscoveredIssue] = []
    seen: set[int] = set()
    try:
        items = _list(reply.payload)
        if len(items) >= DISCOVERY_BOUND:
            return Read(None, "truncated", "truncated")
        for item in items:
            d = _obj(item)
            number = positive_int(d.get("number"))
            check_value(valid_issue_number(number))
            if number in seen:
                return Read(None, "discovery_duplicate", "discovery_duplicate")
            seen.add(number)
            issues.append(
                DiscoveredIssue(
                    number=number,
                    labels=_names(d.get("labels"), "name"),
                    assignees=_names(d.get("assignees"), "login"),
                    state=text_value(d.get("state")),
                )
            )
    except _Malformed:
        return Read(None, "gh_non_json", "non_json")
    return Read(tuple(issues))


def events(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    reserved: bool = False,
    repo: str,
) -> Read:
    """G3 (G3' with ``reserved``): a tuple of ``LabelEvent`` (FR-005, FR-006)."""
    return rest_read(
        runner,
        budget,
        timeout_for,
        lambda page: argv_events(n, page, repo=repo),
        _event,
        "events_unreadable",
        "events_incomplete",
        reserved,
    )


def marker_comments(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
) -> Read:
    """G4: a tuple of ``MarkerEvidence`` for comments with a login (FR-009).

    Every failure, including an incomplete read, is ``marker_unreadable`` and
    never counts as claimed (DF-02).
    """
    return rest_read(
        runner,
        budget,
        timeout_for,
        lambda page: argv_comments(n, page, repo=repo),
        _marker,
        "marker_unreadable",
        "marker_unreadable",
        False,
    )


def blocked_by(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    reserved: bool = False,
    repo: str,
) -> Read:
    """The issues that block ``n``: a tuple of ``Blocker`` (issue 999).

    ``value`` holds every blocker parsed, also when the read failed; ``reason`` is
    then ``blockers_unreadable`` and ``kind`` says why. A bad item marks the read
    incomplete and does not hide the other items.
    """
    blockers: list[Blocker] = []
    bad_item = False

    def parse(item: dict) -> None:
        nonlocal bad_item
        state = item.get("state")
        try:
            check_value(state in ("open", "closed"))
            closed_at = _opt_time(item.get("closed_at"))
            blockers.append(Blocker(state == "open", closed_at))
        except _Malformed:
            bad_item = True

    read = rest_read(
        runner,
        budget,
        timeout_for,
        lambda page: argv_blockers(n, page, repo=repo),
        parse,
        "blockers_unreadable",
        "blockers_unreadable",
        reserved,
    )
    if read.reason is None and not bad_item:
        return Read(tuple(blockers))
    kind = "non_json" if read.reason is None else read.kind
    return Read(tuple(blockers), "blockers_unreadable", kind, read.retry_after_s)


def advance_marker_comments(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
    marker: str = ADVANCE_MARKER_PREFIX,
) -> Read:
    """G4 for the advance marker: ``MarkerEvidence`` whose ``marker`` flag is set for
    comments holding ``marker`` (``ADVANCE_MARKER_PREFIX`` unless ``notice`` passes its own).

    Every failure, including an incomplete read, is ``marker_unreadable`` and never an
    empty tuple, so a failed read cannot pass a coordinator move as a person's move.
    """
    return rest_read(
        runner,
        budget,
        timeout_for,
        lambda page: argv_comments(n, page, repo=repo, marker=marker),
        _marker,
        "marker_unreadable",
        "marker_unreadable",
        False,
    )


def edits(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
) -> Read:
    """G5: an ``EditEvidence``; every failure is ``edits_unreadable`` (DF-02)."""
    out = _graphql_read(
        runner,
        budget,
        timeout_for,
        lambda after: argv_edits(n, after, repo=repo),
        "comments",
        _edit_issue,
        _comment_edit,
        "edits_unreadable",
        False,
    )
    if isinstance(out, Read):
        return out
    (created, edited), comments = out
    return Read(EditEvidence(created, edited, comments))


def project_items(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    reserved: bool = False,
    repo: str,
) -> Read:
    """G6 (G6' with ``reserved``): a tuple of ``ProjectItem`` (FR-007).

    Every failure is ``project_unreadable``; a ``scope_missing`` kind tells the
    cycle to exit 3 ``project_read_failed``.
    """
    out = _graphql_read(
        runner,
        budget,
        timeout_for,
        lambda after: argv_project_items(n, after, repo=repo),
        "projectItems",
        lambda issue: None,
        _project_item,
        "project_unreadable",
        reserved,
    )
    return out if isinstance(out, Read) else Read(out[1])


def approval_events(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    reserved: bool = False,
    repo: str,
) -> Read:
    """G8: a tuple of ``LabelEvent`` for the ``Approved`` issue field (R35).

    Every failure is ``events_unreadable``, like the label events it joins.
    """
    out = _graphql_read(
        runner,
        budget,
        timeout_for,
        lambda after: argv_approval_events(n, after, repo=repo),
        "timelineItems",
        lambda issue: None,
        _field_event,
        "events_unreadable",
        reserved,
    )
    if isinstance(out, Read):
        return out
    return Read(tuple(e for e in out[1] if e is not None))


def status_events(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    reserved: bool = False,
    repo: str,
) -> Read:
    """G9: a tuple of ``StatusEvent``, the issue's Project Status changes (issue 891).

    Every failure is ``events_unreadable``, never an empty tuple.
    """
    out = _graphql_read(
        runner,
        budget,
        timeout_for,
        lambda after: argv_status_events(n, after, repo=repo),
        "timelineItems",
        lambda issue: None,
        _status_event,
        "events_unreadable",
        reserved,
    )
    return out if isinstance(out, Read) else Read(out[1])


def reread(
    runner: Runner,
    budget: CallBudget,
    n: int,
    timeout_for: Callable[[], float | None],
    *,
    repo: str,
) -> Read:
    """G7: an ``IssueSnapshot`` from one reserved call (FR-011).

    A timeout or 5xx is ``revalidation_transient``; any other failure, or a
    reply for another number, is ``revalidation_failed``.
    """
    reply = _call(runner, budget, timeout_for, argv_reread(n, repo=repo), reserved=True)
    if reply is None:
        return _NO_CALL
    if reply.kind != "ok":
        transient = reply.kind in ("timeout", "transient")
        reason = "revalidation_transient" if transient else "revalidation_failed"
        return _failed(reply, reason)
    try:
        d = _obj(reply.payload)
        check_value(d.get("number") == n and valid_issue_number(d.get("number")))
        value = IssueSnapshot(
            number=n,
            state=text_value(d.get("state")),
            labels=_texts(d.get("labels")),
            assignees=_texts(d.get("assignees")),
        )
    except _Malformed:
        return Read(None, "revalidation_failed", "non_json")
    return Read(value)
