"""Paired model issue filing, claiming and verified handoff (issue 1708).

Reads one ``model-decisions/1`` record and renders the public issue text for each side of a
release pair. It never writes to GitHub or Orca and never starts a worker.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, replace
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, urlsplit

from superclaude.cli.issue_watch.predicates import CLAIM_MARKER
from superclaude.cli.issue_watch.runner import Runner
from superclaude.cli.swarm.atomic import write_prepared_bytes

from .approval_record import ApprovalError, _Guard, adopt_show, init_dir
from .claim_status import ClaimInputs, ClaimRefused, ClaimStatus, claim_status
from .stage_steps import STAGES

TIMEOUT_S = 30.0
# shortcut: 10,000 items per list, then a read counts as partial and nothing is offered.
_MAX_PAGES = 100
SCHEMA = "model-decisions/1"
SIDES = ("ic", "coder")  # IronClaude first
SIDE_NAMES = {"ic": "IronClaude", "coder": "Coder"}

_SAFE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:+/-]{0,127}")
_ISSUE_URL = re.compile(
    r"https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+/issues/[0-9]+"
)
_PLAIN_URL = re.compile(r"https://[a-z0-9.-]+(?:/[A-Za-z0-9._~/-]*)?")
PUBLIC_HOSTS = frozenset(
    {
        "ai.google.dev",
        "anthropic.com",
        "artificialanalysis.ai",
        "deepmind.google",
        "dev.meta.ai",
        "docs.x.ai",
        "github.com",
        "mistral.ai",
        "openai.com",
        "platform.claude.com",
        "platform.openai.com",
        "research.meta.ai",
        "www.anthropic.com",
        "x.ai",
    }
)
_AVAILABILITY_KEYS = (
    "requested_id",
    "served_id",
    "matches_candidate",
    "outcome",
    "at",
)
_PLACEMENT_KEYS = ("tier", "index", "tier_window", "slot_window")
_SETTINGS_KEYS = ("source", "tier_window", "effort")
_EVIDENCE_KEYS = (
    "edition",
    "effort",
    "read",
    "scores",
    "predecessor_scores",
    "price_per_million",
    "predecessor_price_per_million",
    "price_increase",
    "context_window_tokens",
    "predecessor_context_window_tokens",
)


class Refused(Exception):
    """The whole run cannot be trusted; ``word`` is the closed reason."""

    def __init__(self, word: str) -> None:
        super().__init__(word)
        self.word = word


class _Unsafe(Exception):
    """A value that must not enter public text."""


def _safe_text(value: object) -> bool:
    return (
        isinstance(value, str)
        and _SAFE.fullmatch(value) is not None
        and "://" not in value
    )


def _scalar(value: object) -> object:
    if value is None or isinstance(value, (bool, int)) or _safe_text(value):
        return value
    if isinstance(value, float) and math.isfinite(value):
        return value
    raise _Unsafe


def _flat(value: object) -> object:
    """A scalar, or one level of name to scalar (scores, prices)."""
    if isinstance(value, dict):
        return {_scalar(k): _scalar(v) for k, v in value.items()}
    return _scalar(value)


def _pick(source: object, keys: tuple[str, ...]) -> dict:
    if not isinstance(source, dict):
        raise _Unsafe
    return {key: _scalar(source[key]) for key in keys if key in source}


def _public_url(value: object) -> str:
    if (
        isinstance(value, str)
        and _PLAIN_URL.fullmatch(value)
        and urlsplit(value).hostname in PUBLIC_HOSTS
    ):
        return value
    return "withheld"


def public_member(result: dict) -> dict:
    """The allow-listed public fields of one result, copied without flattening."""
    placements = result.get("placements")
    if not isinstance(placements, list):
        raise _Unsafe
    settings = result.get("settings")
    evidence = result.get("evidence")
    public_evidence = None
    if evidence is not None:
        if not isinstance(evidence, dict):
            raise _Unsafe
        public_evidence = {
            key: _flat(evidence[key]) for key in _EVIDENCE_KEYS if key in evidence
        }
        if "source" in evidence:
            public_evidence["source"] = _public_url(evidence["source"])
    return {
        "candidate_id": _scalar(result.get("candidate_id")),
        "upstream_id": _scalar(result.get("upstream_id")),
        "action": _scalar(result.get("action")),
        "predecessor": _scalar(result.get("predecessor")),
        "availability": _pick(result.get("availability"), _AVAILABILITY_KEYS),
        "placements": [_pick(place, _PLACEMENT_KEYS) for place in placements],
        "settings": None if settings is None else _pick(settings, _SETTINGS_KEYS),
        "evidence": public_evidence,
    }


def load_record(path: Path) -> dict:
    try:
        record = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise Refused("record-unreadable") from exc
    if not isinstance(record, dict) or record.get("schema") != SCHEMA:
        raise Refused("record-schema")
    parent = record.get("parent")
    if not isinstance(record.get("results"), list) or not (
        isinstance(parent, str) and _ISSUE_URL.fullmatch(parent)
    ):
        raise Refused("record-invalid")
    return record


def _skip_reason(candidate: str, result: dict) -> str | None:
    action = result.get("action")
    if action in ("held", "retry", "ignore"):
        return action
    if action not in ("add", "replace"):
        return "unknown-action"
    upstream = result.get("upstream_id")
    if not isinstance(upstream, str) or candidate != f"gateway-model:{upstream}":
        return "mismatched-id"
    availability = result.get("availability")
    if not isinstance(availability, dict):
        return "no-availability"
    if (
        availability.get("requested_id") != upstream
        or availability.get("served_id") != upstream
        or availability.get("matches_candidate") is not True
    ):
        return "mismatched-availability"
    if availability.get("outcome") != "answered":
        return "not-answered"
    return None


def _group_of(candidate: str, result: dict) -> list[str]:
    group = result.get("group")
    if (
        not isinstance(group, list)
        or not all(_safe_text(member) for member in group)
        or candidate not in group
    ):
        raise _Unsafe
    return group


def evaluate(record: dict) -> tuple[list[list[str]], dict[str, dict], list[dict]]:
    """Return (pairs of candidate ids, eligible results by id, skipped with reason).

    A pair's id is its first member. Skipped members never reach a pair.
    """
    skipped: list[dict] = []
    by_id: dict[str, dict] = {}
    for result in record["results"]:
        candidate = result.get("candidate_id") if isinstance(result, dict) else None
        if not _safe_text(candidate):
            skipped.append({"candidate": None, "reason": "unsafe"})
            continue
        # JSON text, because Python equality treats true and 1 as the same value.
        if candidate in by_id and json.dumps(
            by_id[candidate], sort_keys=True
        ) != json.dumps(result, sort_keys=True):
            raise Refused("record-conflict")
        by_id[candidate] = result
    eligible: dict[str, dict] = {}
    groups: dict[frozenset, list[str]] = {}
    for candidate, result in by_id.items():
        reason = _skip_reason(candidate, result)
        if reason is None:
            try:
                public_member(result)
                groups.setdefault(frozenset(_group_of(candidate, result)), []).append(
                    candidate
                )
                eligible[candidate] = result
            except _Unsafe:
                reason = "unsafe"
        if reason is not None:
            skipped.append({"candidate": candidate, "reason": reason})
    pairs = [
        sorted(members, key=eligible[members[0]]["group"].index)
        for members in groups.values()
    ]
    return pairs, eligible, skipped


def _ids(members: list[dict]) -> str:
    return ", ".join(member["upstream_id"] for member in members)


def _change(member: dict) -> str:
    if member["predecessor"] is None:
        return f"add {member['upstream_id']}"
    return f"replace {member['predecessor']} with {member['upstream_id']}"


def _shown(value: object) -> object:
    return "not recorded" if value is None else value


def _decision(member: dict) -> str:
    places = ", ".join(
        f"{_shown(place.get('tier'))} index {_shown(place.get('index'))} "
        f"(slot window {_shown(place.get('slot_window'))})"
        for place in member["placements"]
    )
    settings = member["settings"] or {}
    return (
        f"{_change(member)} at {places or 'no placement'}; settings from "
        f"{_shown(settings.get('source'))}, effort {_shown(settings.get('effort'))}"
    )


def _markers(side: str, members: list[dict]) -> list[str]:
    return [
        f"<!-- sc:model-pair v1 side={side} candidate={member['candidate_id']} -->"
        for member in members
    ]


_UPDATE_SKILL = "Use the `/sc:model-update` skill to perform this update"
_ONE_RUN = "one run makes both changes and opens both pull requests"


def _run_line(ic_number: int) -> str:
    """The line issue 1706's command takes; always the IronClaude issue number."""
    return f"`/sc:model-update --issue {ic_number}`"


def _how(ic_url: str | None) -> str:
    """How to perform the update; the IronClaude issue has no number before create."""
    if ic_url is None:
        return (
            f"{_UPDATE_SKILL}. This issue and its Coder issue are one coordinated "
            f"update, not two tasks: {_ONE_RUN}, from an IronClaude checkout. The exact "
            "command line is added to this issue when the two issues are linked."
        )
    return (
        f"{_UPDATE_SKILL}: run {_run_line(int(ic_url.rsplit('/', 1)[1]))} from an "
        f"IronClaude checkout. This issue and IronClaude issue {ic_url} are one "
        f"coordinated update, not two tasks: {_ONE_RUN}."
    )


def description(
    parent: str, side: str, members: list[dict], ic_url: str | None = None
) -> str:
    """The create text of one side: split marker first, merge order, exact ids."""
    changes = "; ".join(_change(member) for member in members)
    return (
        f"Split from {parent}\n\n"
        f"{SIDE_NAMES[side]} side of one paired model update: {changes}.\n\n"
        "Merge order: IronClaude first, then Coder with the matching IronClaude "
        "release. A person reviews both changes; nothing merges automatically.\n\n"
        f"{_how(ic_url)}\n"
        "<!-- Drafting note: keep the paragraph above word for word. -->\n\n"
        f"Name these exact model ids in the title: {_ids(members)}.\n\n"
        + "\n".join(_markers(side, members))
        + "\n"
    )


# Asks GitHub for ``body_html`` too: the displayed page, comments dropped.
RENDERED = "Accept: application/vnd.github.full+json"
# "11-12" and "11a" are not 11: such a command has no number and conflicts.
_COMMAND = re.compile(
    r"/sc:model-update[\s`]+--issue(?:[ \t]+([0-9]+)(?![-_]*[^\W_]))?"
)


class _Page(HTMLParser):
    """The text a reader sees; a code span keeps its backticks."""

    def __init__(self) -> None:
        super().__init__()
        self.text: list[str] = []

    def handle_data(self, data: str) -> None:
        self.text.append(data)

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag in ("br", "code"):
            self.text.append("\n" if tag == "br" else "`")

    def handle_endtag(self, tag: str) -> None:
        if tag == "code":
            self.text.append("`")


def _visible(page_html: str) -> str:
    page = _Page()
    page.feed(page_html)
    page.close()
    return "".join(page.text)


def _own_blocks(body: str, side: str, url: str | None, ic_number: int) -> list:
    """Matches that are byte for byte what ``body_block`` writes for this side."""
    if url is None:
        return []  # no block is written before the other issue exists
    own = []
    for found in _BLOCK.finditer(body):
        for record in _posted_records(found[0]):
            try:
                written = [
                    body_block(
                        record["parent"],
                        side,
                        record["results"],
                        url,
                        ic_number,
                        referred,
                    ).removesuffix("\n")
                    for referred in (False, True)
                ]
            except (Refused, KeyError, TypeError, AttributeError, ValueError):
                continue
            if found[0].removesuffix("\n") in written:
                own.append(found)
                break
    return own


def _outside_command(
    issue: dict, side: str, url: str | None, ic_number: int
) -> bool | None:
    """The run commands on the displayed page besides those of our one block.

    False: none. True: exactly the right one. None: a person must look.
    """
    own = _own_blocks(issue["body"], side, url, ic_number)
    if len(own) > 1:
        return None  # two blocks of ours: a copy was pasted
    count = Counter(_COMMAND.findall(issue["visible"]))
    count.subtract(_COMMAND.findall("".join(found[0] for found in own)))
    left = {number: n for number, n in count.items() if n}
    if not left:
        return False
    return True if left == {str(ic_number): 1} else None


def body_block(
    parent: str,
    side: str,
    members: list[dict],
    sibling_url: str,
    ic_number: int,
    referred: bool = False,
) -> str:
    """The marked block at the end of an issue body; the claim copies its bullets."""
    if not _ISSUE_URL.fullmatch(sibling_url):
        raise Refused("sibling-url")
    other = "coder" if side == "ic" else "ic"
    markers = _markers(side, members)
    seen = "; ".join(
        f"{member['upstream_id']} answered as {member['availability']['served_id']} "
        f"at {_shown(member['availability'].get('at'))}"
        for member in members
    )
    priced = all(
        (member["evidence"] or {}).get("scores")
        and (member["evidence"] or {}).get("price_per_million")
        for member in members
    )
    numbers = (
        "scores and prices are in the record below"
        if priced
        else "no complete score and price evidence was recorded"
    )
    order = (
        "this IronClaude change comes first; the Coder change ships only with the "
        "matching IronClaude release"
        if side == "ic"
        else "the IronClaude change comes first; this Coder change ships only with "
        "the matching IronClaude release"
    )
    reads = " and ".join(
        f"`superclaude issue-pipeline model-pair-show {member['candidate_id']}`"
        for member in members
    )
    command = (
        "with the command already given in this issue"
        if referred
        else f"with {_run_line(ic_number)} from an IronClaude checkout"
    )
    bullets = [
        f"Parent and goal: {parent} ; one linked, tested model change in IronClaude "
        "and Coder for human review.",
        f"Scope: apply only the placements and settings recorded below for "
        f"{_ids(members)} in this {SIDE_NAMES[side]} repository; no detection, "
        "scoring, probing or other model change.",
        "Inputs: the public record below, and the private full record that holds the "
        "tier order and request settings.",
        "Dependencies: this repository's tested model updater, and the matching "
        f"{SIDE_NAMES[other]} issue.",
        f"Evidence: {seen}; requested and served ids match; {numbers}.",
        f"Decision: {'; '.join(_decision(member) for member in members)}.",
        f"Sibling issue: {sibling_url}",
        f"Order: {order}.",
        f"Run: {_UPDATE_SKILL[0].lower()}{_UPDATE_SKILL[1:]} {command}. This issue "
        "and the sibling issue are one coordinated update, not two tasks: "
        f"{_ONE_RUN}; do not run it once per issue.",
        "Worked example: IronClaude pull request 1654 and Coder pull request 758.",
        "Done when: the change applies exactly this record, this repository's tests "
        "pass, the evidence is reported, and the two linked, tested pull requests are "
        "open for human review, IronClaude first; nothing merges automatically.",
        "Before any edit, read the parent issue and the saved private record "
        f"({reads} on the filing machine, else Coder's stored decision); stop as "
        "blocked when the parent issue, or both record sources, are unavailable.",
    ]
    record = {
        "schema": SCHEMA,
        "parent": parent,
        "results": members,
    }
    return "\n".join(
        [
            *markers,
            "## Acceptance criteria (model pair)",
            "",
            *(f"- {bullet}" for bullet in bullets),
            "",
            "```json",
            # Sorted keys: the same text from the input record and from the journal.
            json.dumps(record, indent=2, sort_keys=True),
            "```",
            "<!-- /sc:model-pair -->",
            "",
        ]
    )


# --- observed state ----------------------------------------------------------


class Unreadable(Exception):
    """A read failed or was partial. It is never read as absence."""


@dataclass(frozen=True)
class Side:
    name: str  # "ic" or "coder"
    repo: str
    checkout: Path
    approvals: Path

    def url(self, number: int) -> str:
        return f"https://github.com/{self.repo}/issues/{number}"


class GitHub:
    """Read-only ``gh api`` GET calls for one repository."""

    def __init__(self, runner: Runner, repo: str) -> None:
        self.runner = runner
        self.repo = repo
        self._login: str | None = None

    def get(self, path: str, *extra: str) -> object:
        result = self.runner.run(["gh", "api", path, *extra], TIMEOUT_S)
        if result.returncode != 0 or result.timed_out or result.spawn_error:
            raise Unreadable
        try:
            return json.loads(result.stdout)
        except ValueError as exc:
            raise Unreadable from exc

    def pages(self, path: str) -> list:
        """Every item of a list; more than the page limit counts as partial."""
        items: list = []
        joint = "&" if "?" in path else "?"
        for page in range(1, _MAX_PAGES + 1):
            batch = self.get(f"{path}{joint}per_page=100&page={page}")
            if not isinstance(batch, list):
                raise Unreadable
            items.extend(batch)
            if len(batch) < 100:
                return items
        raise Unreadable

    def login(self) -> str:
        if self._login is None:
            user = self.get("user")
            login = user.get("login") if isinstance(user, dict) else None
            if not isinstance(login, str) or not login:
                raise Unreadable
            self._login = login
        return self._login

    def issue(self, number: int) -> dict:
        path = f"repos/{self.repo}/issues/{number}"
        data = self.get(path, "-H", RENDERED)
        try:
            return {
                "number": int(data["number"]),
                "title": str(data["title"]),
                "body": str(data["body"] or "").replace("\r\n", "\n"),
                "visible": _visible(data["body_html"]) if data["body"] else "",
                "state": str(data["state"]),
                "author": str(data["user"]["login"]),
                "assignees": [str(a["login"]) for a in data["assignees"]],
                "pull_request": "pull_request" in data,
            }
        except (KeyError, TypeError, ValueError) as exc:
            raise Unreadable from exc

    def own_comments(self, number: int) -> list[str]:
        """Bodies of our login's comments, oldest first."""
        login = self.login()
        try:
            return [
                str(c["body"]).replace("\r\n", "\n")
                for c in self.pages(f"repos/{self.repo}/issues/{number}/comments")
                if c["user"]["login"] == login
            ]
        except (KeyError, TypeError) as exc:
            raise Unreadable from exc


@dataclass(frozen=True)
class Result:
    """The latest result comment ``complete`` posted under our login."""

    stage: str | None
    outcome: str
    artifacts: tuple[str, ...]


def latest_result(number: int, comments: list[str]) -> Result | None:
    marker = re.compile(
        rf"<!-- sc:issue:result issue={number} run=[0-9]+(?: stage=([a-z]+))? -->"
    )
    for body in reversed(comments):
        lines = body.split("\n")
        found = marker.fullmatch(lines[0])
        if not found:
            continue
        fields = dict(line.partition(": ")[::2] for line in lines[1:])
        artifacts = fields.get("Artifacts", "")
        return Result(
            found.group(1),
            fields.get("Result of the run", ""),
            tuple(a.strip() for a in artifacts.split(",") if a.strip()),
        )
    return None


def start_record(approvals: Path, number: int) -> tuple[str | None, str | None]:
    """Return (state across stages, Dispatch id of the newest start record)."""
    rows = []
    for stage in STAGES:
        try:
            rows.append(adopt_show(approvals, number, stage))
        except ApprovalError as exc:
            if exc.reason != "no-row":
                raise Unreadable from exc
    if not rows:
        return None, None
    states = {row["state"] for row in rows}
    if states & {"reserved", "uncertain"}:
        state = "uncertain"
    else:
        state = "started" if "started" in states else "settled"
    newest = max(row["created_at"] for row in rows)
    ids = {row["dispatch_id"] for row in rows if row["created_at"] == newest}
    # Two attempts created in the same second cannot be told apart.
    return state, ids.pop() if len(ids) == 1 else None


def _denied(status: ClaimStatus) -> str:
    if status.approval != "accepted":
        return status.approval
    if status.assignee != "own":
        return "assignee"
    if status.labels != "ok":
        return status.labels
    return "edited_since_approval"


_DECISION = ("upstream_id", "action", "predecessor", "placements", "settings")
_FENCED = re.compile(r"(?ms)^```json\n(.*?)\n```")


def _decisions(members: list[dict]) -> list[dict]:
    """What gets applied; dates, scores and tier order lists are not part of it."""
    return [{key: member[key] for key in _DECISION} for member in members]


def _posted_records(body: str) -> list[dict]:
    """Every pair record in an issue body, whatever heading it sits under."""
    records = []
    for text in _FENCED.findall(body):
        try:
            record = json.loads(text)
        except ValueError:
            continue
        if isinstance(record, dict) and record.get("schema") == SCHEMA:
            records.append(record)
    return records


def _conflicts(body: str, members: list[dict]) -> bool:
    """A posted record names other members or another decision."""
    for record in _posted_records(body):
        try:
            if not _same(_decisions(record["results"]), _decisions(members)):
                return True
        except (KeyError, TypeError):
            return True
    return False


def _linked(
    issue: dict,
    parent: str,
    side: str,
    members: list[dict],
    url: str,
    ic_number: int,
) -> bool:
    """The body holds the block of a safe posted record with the current decision.

    The block must be the one for the run commands now outside it.

    The posted record may carry older dates and evidence; its ids, decision and
    availability must be the current ones.
    """
    body = issue["body"]
    referred = _outside_command(issue, side, url, ic_number)
    if referred is None:
        return False
    for record in _posted_records(body):
        try:
            posted = record["results"]
            if record["parent"] != parent or len(posted) != len(members):
                continue
            if all(
                _same(public_member(old), old)
                and all(
                    _same(old["availability"][key], new["availability"][key])
                    for key in _AVAILABILITY_KEYS[:-1]
                )
                for old, new in zip(posted, members)
            ) and (
                body_block(
                    parent,
                    side,
                    posted,
                    url,
                    ic_number,
                    referred,
                ).strip()
                in body
            ):
                return True
        except (_Unsafe, KeyError, TypeError, AttributeError):
            continue
    return False


@dataclass(frozen=True)
class SideState:
    state: str
    dispatch_id: str | None = None
    artifacts: tuple[str, ...] = ()
    filed: bool | None = None  # None: could not be determined
    linked: bool | None = None
    claimed: bool | None = None
    existing: tuple[tuple[int, bool], ...] = ()  # (number, written by our login)


def _claimed(login: str, issue: dict, comments: list[str]) -> bool:
    """Assigned to us and carrying our claim comment."""
    return login in issue["assignees"] and any(CLAIM_MARKER in c for c in comments)


def side_state(
    side: Side,
    number: int | None,
    sibling: tuple[Side, int | None],
    parent: str,
    members: list[dict],
    github: GitHub,
    load_inputs: Callable[[Side], ClaimInputs],
) -> SideState:
    """The first matching row of the state table; reads only."""
    seen: dict = {}  # filed, linked, claimed: kept by whichever row matches
    state = _first_row(
        side, number, sibling, parent, members, github, load_inputs, seen
    )
    return replace(state, **seen)


def _first_row(
    side, number, sibling, parent, members, github, load_inputs, seen
) -> SideState:
    other, other_number = sibling
    waiting = side.name == "coder" and other_number is None
    if number is None:
        return SideState("waiting:ironclaude-issue" if waiting else "create")
    seen["filed"] = True
    try:
        issue = github.issue(number)
        conflict = _conflicts(issue["body"], members)
        if not conflict:
            seen["linked"] = other_number is not None and _linked(
                issue,
                parent,
                side.name,
                members,
                other.url(other_number),
                number if side.name == "ic" else other_number,
            )
        try:
            comments = github.own_comments(number)
            seen["claimed"] = _claimed(github.login(), issue, comments)
        except Unreadable:
            if not conflict:
                raise
        # A later failed read must not hide a conflict.
        if conflict:
            return SideState("stopped:decision-changed")
        record, dispatch = start_record(side.approvals, number)
        result = latest_result(number, comments)
        artifacts = result.artifacts if result else ()
        linked = dispatch is not None and (
            f".dev/issues/{number}/dispatch-{dispatch}" in artifacts
        )
        final = result is not None and (
            result.outcome in ("failed", "blocked", "partial")
            or (result.outcome == "succeeded" and result.stage == "implement")
        )
        if final and linked:
            if result.outcome == "succeeded":
                return SideState("finished", dispatch, artifacts)
            return SideState(f"stopped:{result.outcome}", dispatch, artifacts)
        # Only an earlier stage's success is mere progress; no stage word is not one.
        if (
            record is None
            and result is not None
            and result.outcome == "succeeded"
            and result.stage not in ("research", "spec", "plan")
        ):
            return SideState("stopped:no-start-record")
        if record == "uncertain":
            return SideState("uncertain:start", dispatch)
        if record == "started":
            return SideState("started", dispatch)
        if record == "settled":
            word = "result-unlinked" if final else "no-result"
            return SideState(f"stopped:{word}", dispatch)
        ic_number = number if side.name == "ic" else other_number
        url = None if other_number is None else other.url(other_number)
        if (
            ic_number is not None
            and _outside_command(issue, side.name, url, ic_number) is None
        ):
            return SideState("stopped:run-line-conflict")
        if issue["state"] != "open":
            return SideState("stopped:closed")
        try:
            status = claim_status(
                number,
                github.runner,
                load_inputs(side),
                side.repo,
                lambda: TIMEOUT_S,
            )
        except ClaimRefused as exc:
            return SideState(f"start-denied:{exc.reason}")
        absent = status.labels in ("missing_approval", "missing_both")
        if absent and any(m not in issue["body"] for m in _markers(side.name, members)):
            return SideState("mark")
        if other_number is None:
            word = "ironclaude-issue" if waiting else "sibling-issue"
            return SideState(f"waiting:{word}")
        if absent:
            if not seen["linked"]:
                return SideState("link")
            return SideState(
                "start-denied:not_approved" if seen["claimed"] else "claim"
            )
        if not seen["linked"]:
            return SideState("stopped:approved-before-link")
        if status.ok:
            return SideState("waiting:start")
        return SideState(f"start-denied:{_denied(status)}")
    except Unreadable:
        return SideState("unreadable")


# --- journal, scope, duplicates and resume -----------------------------------

# Both sides finish a step before the next; a mark goes first, right after its create.
_STEPS = ("mark", "create", "link", "claim")
# Only marker lines directly followed by the heading start a block, so a marker
# elsewhere in a body never swallows the text after it.
_BLOCK = re.compile(
    r"(?m)(?:^<!-- sc:model-pair v1 side=(?:ic|coder) "
    r"candidate=[A-Za-z0-9._:+/-]+ -->\n)+"
    r"## Acceptance criteria \(model pair\)\n\n"
    r"(?:- [^\n]*\n){12}\n"
    r"```json\n(?:[ {}][^\n]*\n)+```\n"
    r"<!-- /sc:model-pair -->[ \t]*$\n?"
)


def _same(left: object, right: object) -> bool:
    return json.dumps(left, sort_keys=True) == json.dumps(right, sort_keys=True)


def _write_private(path: Path, text: str) -> None:
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    write_prepared_bytes(path, text.encode("utf-8"))
    path.chmod(0o600)


def _load_journal(directory: Path) -> dict:
    path = directory / "journal.json"
    if not path.exists():
        return {"logins": {}, "pairs": {}}
    try:
        journal = json.loads(path.read_text(encoding="utf-8"))
        journal["logins"], journal["pairs"]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise Refused("journal-unreadable") from exc
    return journal


def _plan_pairs(
    journal: dict, parent: str, pairs: list[list[str]], eligible: dict[str, dict]
) -> list[dict]:
    """Journal pairs first, then new pairs for eligible members no pair holds yet."""
    planned: list[dict] = []
    held: set[str] = set()
    for pair_id, saved in journal["pairs"].items():
        members = saved["members"]
        held.update(members)
        changed = any(
            m in eligible
            and not _same(
                _decisions([public_member(eligible[m])]),
                _decisions([public_member(saved["records"][m])]),
            )
            for m in members
        )
        planned.append(
            {
                "id": pair_id,
                "parent": saved["parent"],
                "members": members,
                "records": saved["records"],
                "in_scope": all(m in eligible for m in members),
                "changed": changed,
            }
        )
    for group in pairs:
        members = [m for m in group if m not in held]
        if members:
            planned.append(
                {
                    "id": members[0],
                    "parent": parent,
                    "members": members,
                    "records": {m: eligible[m] for m in members},
                    "in_scope": True,
                    "changed": False,
                }
            )
    return planned


def _names_id(text: str, upstream: str) -> bool:
    edge = rf"(?<![A-Za-z0-9._-]){re.escape(upstream)}(?![A-Za-z0-9_-]|\.[0-9])"
    return re.search(edge, text, re.IGNORECASE) is not None


def _own_issues(github: GitHub) -> list[dict]:
    """Every issue our login wrote; a list read, so there is no search delay."""
    login = github.login()
    rows = github.pages(f"repos/{github.repo}/issues?state=all&creator={quote(login)}")
    try:
        return [
            {
                "number": int(row["number"]),
                "title": str(row["title"]),
                "body": str(row["body"] or ""),
                "state": str(row["state"]),
            }
            for row in rows
            if "pull_request" not in row and row["user"]["login"] == login
        ]
    except (KeyError, TypeError, ValueError) as exc:
        raise Unreadable from exc


def _described_issues(checkout: Path, markers: list[str]) -> list[int]:
    """Numbers whose ``/sc:issue --create`` input, kept in the checkout, is marked."""
    found = []
    for path in checkout.glob(".dev/issues/*/description.md"):
        if not path.parent.name.isdigit():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise Unreadable from exc
        if any(marker in text for marker in markers):
            found.append(int(path.parent.name))
    return found


def _titled_issues(github: GitHub, upstreams: list[str]) -> dict[int, bool]:
    """Number to "ours" for issues of anyone whose title names a model id."""
    found: dict[int, bool] = {}
    for upstream in upstreams:
        query = quote(f'repo:{github.repo} is:issue in:title "{upstream}"')
        seen = 0
        for page in range(1, _MAX_PAGES + 1):
            data = github.get(f"search/issues?q={query}&per_page=100&page={page}")
            try:
                if data["incomplete_results"]:
                    raise Unreadable
                for item in data["items"]:
                    if _names_id(str(item["title"]), upstream):
                        found[int(item["number"])] = (
                            item["user"]["login"] == github.login()
                        )
                seen += len(data["items"])
                if seen >= data["total_count"]:
                    break
                if not data["items"]:
                    raise Unreadable
            except (KeyError, TypeError, ValueError) as exc:
                raise Unreadable from exc
        else:
            raise Unreadable
    return found


def _open_pull_request_exists(github: GitHub, upstreams: list[str]) -> bool:
    rows = github.pages(f"repos/{github.repo}/pulls?state=open")
    try:
        texts = [f"{row['title']}\n{row['body'] or ''}" for row in rows]
    except (KeyError, TypeError) as exc:
        raise Unreadable from exc
    return any(_names_id(text, up) for text in texts for up in upstreams)


class _Run:
    def __init__(self, sides, runner, load_inputs, journal_dir: Path) -> None:
        self.sides = sides
        self.load_inputs = load_inputs
        self.journal_dir = journal_dir
        self.github = {name: GitHub(runner, side.repo) for name, side in sides.items()}
        self.journal = _load_journal(journal_dir)

    def check_pins(self) -> None:
        for name, pinned in self.journal["logins"].items():
            try:
                login = self.github[name].login()
            except Unreadable:
                continue  # the side's own reads then report it
            if login != pinned:
                raise Refused("login-changed")
        for saved in self.journal["pairs"].values():
            if any(saved["sides"][n]["repo"] != s.repo for n, s in self.sides.items()):
                raise Refused("repo-changed")

    def number(self, pair: dict, name: str) -> tuple[int | None, str | None]:
        """The side's issue number, or why it cannot be known."""
        saved = self.journal["pairs"].get(pair["id"])
        if saved and saved["sides"][name]["issue"] is not None:
            return saved["sides"][name]["issue"], None
        github = self.github[name]
        members = [{"candidate_id": m} for m in pair["members"]]
        markers = _markers(name, members)
        try:
            found = {
                row["number"]
                for row in _own_issues(github)
                if any(marker in row["body"] for marker in markers)
            }
            # A crash between the create and the mark leaves only the local input.
            for number in _described_issues(self.sides[name].checkout, markers):
                if number not in found:
                    issue = github.issue(number)
                    if not issue["pull_request"] and issue["author"] == github.login():
                        found.add(number)
        except Unreadable:
            return None, "unreadable"
        if len(found) > 1:
            return None, "stopped:ambiguous"
        return (found.pop() if found else None), None

    def before_create(
        self, pair: dict, name: str, state: SideState, intent: str | None
    ) -> SideState:
        """For a side with no number: refuse a create that may repeat an issue.

        The flags turn false only when the check finds nothing. Only a side that would
        create changes its state.
        """
        creating = state.state == "create"
        if intent == "create":
            return replace(state, state="uncertain:create") if creating else state
        github = self.github[name]
        upstreams = [pair["records"][m]["upstream_id"] for m in pair["members"]]
        parent = pair["parent"].lower()

        def is_parent(number: int) -> bool:
            return parent == f"https://github.com/{github.repo}/issues/{number}".lower()

        try:
            found = _titled_issues(github, upstreams)
            for row in _own_issues(github):
                # An open issue of ours that mentions the model is unclear: stop.
                text = row["title"]
                if row["state"] == "open":
                    text += "\n" + row["body"]
                if any(_names_id(text, up) for up in upstreams):
                    found[row["number"]] = True
            existing = tuple(
                sorted((n, ours) for n, ours in found.items() if not is_parent(n))
            )
            if existing:
                if not creating:
                    return state
                return SideState("stopped:existing-issue", existing=existing)
            state = replace(state, filed=False, linked=False, claimed=False)
            if creating and _open_pull_request_exists(github, upstreams):
                return replace(state, state="stopped:open-pull-request")
        except Unreadable:
            return replace(state, state="unreadable") if creating else state
        return state

    def view(self, pair: dict) -> dict:
        """Both sides of one pair: numbers first, because each links to the other."""
        saved = self.journal["pairs"].get(pair["id"])
        members = [public_member(pair["records"][m]) for m in pair["members"]]
        numbers = {name: self.number(pair, name) for name in SIDES}
        states = {}
        for name in SIDES:
            other = "coder" if name == "ic" else "ic"
            number, problem = numbers[name]
            if problem:
                states[name] = SideState(problem)
            else:
                states[name] = side_state(
                    self.sides[name],
                    number,
                    (self.sides[other], numbers[other][0]),
                    pair["parent"],
                    members,
                    self.github[name],
                    self.load_inputs,
                )
                if numbers[other][1] and number is not None:
                    states[name] = replace(states[name], linked=None)
        view = {}
        for name in SIDES:
            number, problem = numbers[name]
            state = states[name]
            intent = saved["sides"][name]["intent"] if saved else None
            if number is None and not problem:
                state = self.before_create(pair, name, state, intent)
            elif state.state == "claim" and intent == "claim":
                state = replace(state, state="uncertain:claim")
            view[name] = (number, state)
        # A changed or conflicting decision stops the pair: never split two decisions.
        if pair["changed"] or any(
            s.state == "stopped:decision-changed" for _, s in view.values()
        ):
            view = {
                name: (
                    number,
                    SideState(
                        "stopped:decision-changed",
                        filed=s.filed,
                        linked=s.linked if s.filed is False else None,
                        claimed=s.claimed,
                    ),
                )
                for name, (number, s) in view.items()
            }
        return view

    def context(self, pair: dict, name: str, view: dict) -> str | None:
        """Whether the claim summary in the checkout names the sibling issue."""
        number = view[name][0]
        other = "coder" if name == "ic" else "ic"
        if number is None or view[other][0] is None:
            return None
        summary = self.sides[name].checkout / f".dev/issues/{number}/issue-summary.md"
        try:
            text = summary.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        url = self.sides[other].url(view[other][0])
        return "ok" if re.search(re.escape(url) + r"(?![0-9])", text) else "missing"

    def save(self, pair: dict, view: dict) -> dict:
        """Freeze the pair and record the numbers seen; return its journal entry."""
        for name in SIDES:
            try:
                self.journal["logins"].setdefault(name, self.github[name].login())
            except Unreadable:
                raise Refused("unreadable") from None
        saved = self.journal["pairs"].setdefault(
            pair["id"],
            {
                "parent": pair["parent"],
                "members": pair["members"],
                "records": pair["records"],
                "sides": {
                    name: {
                        "repo": self.sides[name].repo,
                        "issue": None,
                        "intent": None,
                    }
                    for name in SIDES
                },
            },
        )
        for name in SIDES:
            if view[name][0] is not None:
                saved["sides"][name]["issue"] = view[name][0]
        return saved

    def acknowledge(self, pairs: list[dict], views: dict, ids: list[str]) -> list:
        """Proof for each in-scope pair filed, linked and claimed on both sides.

        Worker state plays no part, and nothing is marked or pushed here. A pair the
        journal lost is saved again, so ``show`` works.
        """
        proofs = []
        for pair in pairs:
            view = views[pair["id"]]
            if pair["id"] not in ids or not all(
                state.filed and state.linked and state.claimed
                for _, state in view.values()
            ):
                continue
            if pair["id"] not in self.journal["pairs"]:
                self.save(pair, view)
                self.write()
            members = [public_member(pair["records"][m]) for m in pair["members"]]
            canonical = json.dumps(
                _decisions(members), sort_keys=True, separators=(",", ":")
            )
            proofs.append(
                {
                    "schema": "model-pair-ack/1",
                    "pair": pair["id"],
                    "candidates": [member["upstream_id"] for member in members],
                    "decision_sha256": hashlib.sha256(canonical.encode()).hexdigest(),
                    "sides": {
                        name: {
                            "repo": self.sides[name].repo,
                            "issue": view[name][0],
                            "claimed_by": self.github[name].login(),
                        }
                        for name in SIDES
                    },
                }
            )
        return proofs

    def write(self) -> None:
        text = json.dumps(self.journal, indent=2, sort_keys=True) + "\n"
        _write_private(self.journal_dir / "journal.json", text)

    def record_issue(self, pair: dict, view: dict, name: str, number: int) -> None:
        """``--issue``: only an issue our login wrote that names a member."""
        current = view[name][0]
        if current is not None and current != number:
            raise Refused("issue-already-set")
        try:
            issue = self.github[name].issue(number)
            login = self.github[name].login()
        except Unreadable:
            raise Refused("unreadable") from None
        if issue["pull_request"] or issue["author"] != login:
            raise Refused("issue-not-ours")
        text = f"{issue['title']}\n{issue['body']}"
        if not any(
            _names_id(text, pair["records"][m]["upstream_id"]) for m in pair["members"]
        ):
            raise Refused("issue-mismatch")
        saved = self.save(pair, view)
        saved["sides"][name].update(issue=number, intent=None)
        self.write()

    def prepare(self, pair: dict, view: dict, name: str, step: str) -> str | None:
        """Write the text the step needs; a claim needs none."""
        if step == "claim":
            return None
        members = [public_member(pair["records"][m]) for m in pair["members"]]
        if step == "create":
            ic = view["ic"][0]
            ic_url = None if name == "ic" else self.sides["ic"].url(ic)
            text = description(pair["parent"], name, members, ic_url)
        elif step == "mark":
            try:
                body = self.github[name].issue(view[name][0])["body"]
            except Unreadable:
                raise Refused("unreadable") from None
            missing = [m for m in _markers(name, members) if m not in body]
            text = "\n\n".join(filter(None, [body.rstrip(), "\n".join(missing)])) + "\n"
        else:
            other = "coder" if name == "ic" else "ic"
            url = self.sides[other].url(view[other][0])
            try:
                issue = self.github[name].issue(view[name][0])
            except Unreadable:
                raise Refused("unreadable") from None
            body = issue["body"]
            referred = _outside_command(issue, name, url, view["ic"][0])
            if referred is None:
                raise Refused("run-line-conflict")
            block = body_block(
                pair["parent"], name, members, url, view["ic"][0], referred
            )
            kept = body
            for found in _own_blocks(body, name, url, view["ic"][0]):  # at most one
                kept = body[: found.start()] + body[found.end() :]
            kept = kept.rstrip()
            text = f"{kept}\n\n{block}" if kept else block
        slug = hashlib.sha256(pair["id"].encode()).hexdigest()[:12]
        path = self.journal_dir / "prepared" / f"{slug}-{name}-{step}.md"
        _write_private(path, text)
        return str(path)


def _next_step(view: dict) -> tuple[str, str] | None:
    """The one next action of a pair: (side, step)."""
    offered = [
        (_STEPS.index(state.state), SIDES.index(name), name, state.state)
        for name, (_, state) in view.items()
        if state.state in _STEPS
    ]
    return min(offered)[2:] if offered else None


def run(
    record_path: Path,
    sides: dict[str, Side],
    runner: Runner,
    load_inputs: Callable[[Side], ClaimInputs],
    journal_dir: Path,
    *,
    pair: str | None = None,
    begin: str | None = None,
    issue: tuple[str, int] | None = None,
    clear: str | None = None,
) -> dict:
    """One check of the record: every pair's state and at most one next action."""
    record = load_record(record_path)
    pairs, eligible, skipped = evaluate(record)
    journal_dir = Path(journal_dir)
    try:
        init_dir(journal_dir)
        with _Guard(journal_dir):
            return _locked_run(
                _Run(sides, runner, load_inputs, journal_dir),
                _Request(pair, begin, issue, clear),
                record["parent"],
                pairs,
                eligible,
                skipped,
            )
    except ApprovalError as exc:
        raise Refused("busy" if exc.reason == "lock-held" else "journal-dir") from exc


@dataclass(frozen=True)
class _Request:
    pair: str | None
    begin: str | None
    issue: tuple[str, int] | None
    clear: str | None


def _locked_run(
    this: _Run,
    request: _Request,
    parent: str,
    pairs: list[list[str]],
    eligible: dict[str, dict],
    skipped: list[dict],
) -> dict:
    this.check_pins()
    planned = _plan_pairs(this.journal, parent, pairs, eligible)
    scope = [
        p
        for p in planned
        if p["in_scope"] and (request.pair is None or p["id"] == request.pair)
    ]
    ids = [p["id"] for p in scope]
    wants = request.begin or request.clear or (request.issue and request.issue[0])
    target = None
    if wants:
        if request.pair is None and len(ids) > 1:
            raise Refused("pair-required")
        if not ids:
            raise Refused("out-of-scope")
        target = scope[0]
    views = {p["id"]: this.view(p) for p in planned}

    action = None
    if request.clear:
        saved = this.journal["pairs"].get(target["id"])
        if saved:
            saved["sides"][request.clear]["intent"] = None
            this.write()
    elif request.issue:
        this.record_issue(target, views[target["id"]], *request.issue)
    elif request.begin:
        view = views[target["id"]]
        step = _next_step(view)
        if step is None or step[0] != request.begin:
            raise Refused("not-next")
        name, verb = step
        file = this.prepare(target, view, name, verb)
        saved = this.save(target, view)
        saved["sides"][name]["intent"] = None if verb in ("mark", "link") else verb
        this.write()
        action = _action(this, target, name, verb, file)
    if request.clear or request.issue:
        views[target["id"]] = this.view(target)
    elif not request.begin:
        for candidate in scope:
            step = _next_step(views[candidate["id"]])
            if step:
                file = this.prepare(candidate, views[candidate["id"]], *step)
                action = _action(this, candidate, *step, file)
                break
    report = _report(this, planned, views, ids, action, skipped)
    report["acknowledge"] = this.acknowledge(planned, views, ids)
    return report


def _action(this: _Run, pair: dict, name: str, step: str, file: str | None) -> dict:
    return {
        "pair": pair["id"],
        "side": name,
        "step": step,
        "repo": this.sides[name].repo,
        "checkout": str(this.sides[name].checkout),
        "file": file,
    }


def _report(this, planned, views, ids, action, skipped) -> dict:
    rows, handover = [], []
    for pair in planned:
        view = views[pair["id"]]
        for name in SIDES:
            number, state = view[name]
            rows.append(
                {
                    "pair": pair["id"],
                    "side": name,
                    "issue": number,
                    "state": state.state,
                    "filed": state.filed,
                    "linked": state.linked,
                    "claimed": state.claimed,
                    "existing": [
                        {"issue": n, "ours": ours} for n, ours in state.existing
                    ],
                    "context": this.context(pair, name, view),
                    "dispatch_id": state.dispatch_id,
                    "artifacts": list(state.artifacts),
                    "observed": pair["id"] not in ids,
                }
            )
        if pair["id"] in ids and all(view[n][1].state == "finished" for n in SIDES):
            availability = [
                public_member(pair["records"][m])["availability"]
                for m in pair["members"]
            ]
            handover.extend(
                {
                    "pair": pair["id"],
                    "side": name,
                    "issue": view[name][0],
                    "url": this.sides[name].url(view[name][0]),
                    "dispatch_id": view[name][1].dispatch_id,
                    "artifacts": list(view[name][1].artifacts),
                    "availability": availability,
                }
                for name in SIDES
            )
    return {"skipped": skipped, "action": action, "sides": rows, "handover": handover}


def show(journal_dir: Path, candidate: str) -> dict:
    """The exact full results of the pair that holds ``candidate``."""
    for pair_id, saved in _load_journal(Path(journal_dir))["pairs"].items():
        if candidate in saved["members"]:
            return {
                "schema": SCHEMA,
                "parent": saved["parent"],
                "pair": pair_id,
                "results": [saved["records"][m] for m in saved["members"]],
            }
    raise Refused("unknown-candidate")
