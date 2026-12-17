"""Wave 11, `ready-check` (design section 11.1, "the watcher's judgment reproduced"): read only.

For each story whose `approved` action this run's journal ever held as `verified` (a repeat apply that noted `already-correct` after it does not
take that back), the issue, its events, its comments, its Project item and its
blockers are read live, and the watcher's checks of one candidate are repeated in the order of the design's table. A story the watcher would skip is
reported with the watcher's own skip word; one the claim would refuse for an open blocker (or a blocker read that failed) with this skill's word
`blocked`. A story with no `approved` action that this run verified is listed as "start left to a person" and is never a failure.

This module reads through `ReadOnly`, a wrapper that holds the read methods of `Gh` and nothing else, and it never names the verb of a change.
The watcher's own settings on the owner's machine (its approvers list, its store's creation time) cannot be read here, so a refusal decided there
is not reproduced (design section 18). Standard library only.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime

from . import apply as applymod
from . import journal, live, render, snapshot, state, tables
from . import keys as keymod

with open(state.SKILL_BASE / "data" / "release-pieces.json", encoding="utf-8") as _fh:
    PIECES = json.load(_fh)
SKIP_WORDS = PIECES["watcher_skip_words"]
OWN_WORD = PIECES["own_skip_word"]
ACTING = PIECES["acting_statuses"]
READY = PIECES["ready_status"]
FILE = "ready-check.md"
HEAD_SKIPPED = "Would be skipped by the watcher"
HEAD_LEFT = "Start left to a person"

# What each word tells the person, in plain words. Two of them carry the watcher's own repair from its setup guide, as text only.
EXPLAIN = {
    "unassigned": "nobody is assigned to the issue",
    "assigned_other": "the issue is assigned to someone beside its owner",
    "approval_before_trigger": "the approval is not later than the trigger label",
    "not_approved": "the latest approval was removed, or was not made by a person's own account",
    "project_mismatch": "the issue has no single live Project item at a Status the watcher acts on",
    "ready_level_none": "the Status is Ready and the Pipeline is empty or None",
    "edited_after_approval": "the body, the title or another person's comment changed at or after the approval",
    "events_incomplete": "the approval shares a second with another event, or the trigger label's event is missing",
    "revalidation_failed": "the issue is closed or the trigger label is no longer on it",
    OWN_WORD: "the issue has an open blocker, or its blockers could not be read; the claim refuses it",
}
REPAIR = " Repair (the watcher's setup guide): clear Approved or set it to another value, wait a few seconds, then set it to Yes again."
NEEDS_REPAIR = ("events_incomplete", "approval_before_trigger")

APPROVAL_EVENTS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      timelineItems(first: 100, after: $after, itemTypes: [ISSUE_FIELD_ADDED_EVENT, ISSUE_FIELD_CHANGED_EVENT, ISSUE_FIELD_REMOVED_EVENT]) {
        nodes {
          __typename
          ... on IssueFieldAddedEvent { createdAt actor { __typename login } issueField { ... on IssueFieldSingleSelect { name } } value }
          ... on IssueFieldChangedEvent { createdAt actor { __typename login } issueField { ... on IssueFieldSingleSelect { name } } newValue }
          ... on IssueFieldRemovedEvent { createdAt actor { __typename login } issueField { ... on IssueFieldSingleSelect { name } } }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""
EDITS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      createdAt
      lastEditedAt
      comments(first: 100, after: $after) {
        nodes { author { login } createdAt lastEditedAt }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""
PROJECT_ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      projectItems(first: 100, after: $after) {
        nodes {
          isArchived
          project { id }
          status: fieldValueByName(name: "Status") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
          pipeline: fieldValueByName(name: "Pipeline") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""


class ReadOnly:
    """The reads of `Gh`, and nothing else: this module is handed no other method."""

    def __init__(self, g):
        self.api_json = g.api_json
        self.api_json_optional = g.api_json_optional
        self.graphql = g.graphql


def _time(text) -> datetime | None:
    if not text:
        return None
    return datetime.fromisoformat(str(text).replace("Z", "+00:00"))


@dataclass
class Event:
    kind: str  # "on" (the value or label was set) or "off"
    at: datetime
    actor_type: str | None = None
    actor_login: str | None = None


@dataclass
class Evidence:
    """What was read about one story, with no judgment in it."""

    owner_login: str = ""
    state: str = "open"
    labels: list = field(default_factory=list)
    assignees: list = field(default_factory=list)
    approved_now: bool = False
    approvals: list = field(
        default_factory=list
    )  # Event, from the issue's field events
    triggers: list = field(default_factory=list)  # Event, the trigger label's events
    renamed: list = field(default_factory=list)  # datetime
    created_at: datetime | None = None
    last_edited_at: datetime | None = None
    comments: list = field(default_factory=list)  # (author login, created, last edited)
    items: list = field(
        default_factory=list
    )  # (archived, project id, status, pipeline)
    project_id: str = ""
    trigger_label: str = ""
    open_blockers: list = field(default_factory=list)
    blocker_read: str = "ok"


def _second(value: datetime) -> datetime:
    return value.replace(microsecond=0)


def judge(ev: Evidence) -> str | None:
    """The first check the story fails, as its skip word, or None when the watcher would start it (and the claim would accept it)."""
    names = {a.lower() for a in ev.assignees}
    if names != {ev.owner_login.lower()}:  # 1
        return "unassigned" if not names else "assigned_other"
    on = sorted(
        (e for e in ev.approvals if e.kind == "on"), key=lambda e: e.at
    )  # 2 to 4
    off = [e for e in ev.approvals if e.kind == "off"]
    trig_on = sorted((e for e in ev.triggers if e.kind == "on"), key=lambda e: e.at)
    seconds = {_second(e.at) for e in on}
    if seconds & {_second(e.at) for e in off} or seconds & {
        _second(e.at) for e in trig_on
    }:
        return "events_incomplete"
    if not ev.approved_now or not on:
        return "not_approved"
    approval = on[-1]
    if any(e.at > approval.at for e in off):
        return "not_approved"
    if (
        approval.actor_type != "User"
        or approval.actor_login is None
        or approval.actor_login.endswith("[bot]")
    ):
        return "not_approved"
    if not trig_on:
        return "events_incomplete"
    if approval.at <= trig_on[-1].at:
        return "approval_before_trigger"
    mine = [
        i for i in ev.items if not i[0] and i[1] == ev.project_id
    ]  # 5: exactly one live item at an acting Status
    if len(mine) != 1 or mine[0][2] not in ACTING:
        return "project_mismatch"
    if mine[0][2] == READY and mine[0][3] in (None, "", "None"):  # 6
        return "ready_level_none"
    if ev.state != "open" or ev.trigger_label not in ev.labels:  # 7
        return "revalidation_failed"
    times = [ev.created_at, ev.last_edited_at]  # 8: an equal time counts as changed
    for author, created, edited in ev.comments:
        if (author or "").lower() != ev.owner_login.lower():
            times += [created, edited]
    times += ev.renamed
    if any(t is not None and t >= approval.at for t in times):
        return "edited_after_approval"
    if ev.open_blockers or ev.blocker_read != "ok":  # 9: the claim's own check
        return OWN_WORD
    return None


# ---------------------------------------------------------------- the reads of one story
def _pages(
    g: ReadOnly, query: str, owner: str, name: str, number: int, path: tuple
) -> list:
    out, after = [], None
    for _ in range(50):
        variables = dict(owner=owner, name=name, number=number)
        if after:
            variables["after"] = after
        data = g.graphql(query, **variables)
        node = ((data.get("data") or {}).get("repository") or {}).get("issue") or {}
        block = node
        for step in path:
            block = (block or {}).get(step) or {}
        out.append(node)
        page = block.get("pageInfo") or {}
        if not page.get("hasNextPage"):
            break
        after = page.get("endCursor")
    return out


def read_story(
    g: ReadOnly, cfg: dict, facts: dict, repo: str, number: int, owner_login: str
) -> Evidence:
    """Every read the checks need, made now."""
    rel = cfg.get("release") or {}
    owner, name = repo.split("/", 1)
    issue = g.api_json(f"repos/{repo}/issues/{number}") or {}
    trigger = rel.get("trigger_label", "")
    events = (
        g.api_json(f"repos/{repo}/issues/{number}/events?per_page=100", paginate=True)
        or []
    )
    ev = Evidence(
        owner_login=owner_login,
        state=issue.get("state", "open"),
        labels=[(x or {}).get("name", "") for x in issue.get("labels") or []],
        assignees=[(a or {}).get("login", "") for a in issue.get("assignees") or []],
        approved_now=live.approved_value(issue, rel.get("approved_field", ""))
        == rel.get("approved_option"),
        project_id=(facts.get("project") or {}).get("id", ""),
        trigger_label=trigger,
    )
    for e in events:
        at = _time(e.get("created_at"))
        if (
            e.get("event") in ("labeled", "unlabeled")
            and (e.get("label") or {}).get("name") == trigger
        ):
            ev.triggers.append(Event("on" if e["event"] == "labeled" else "off", at))
        elif e.get("event") == "renamed" and at:
            ev.renamed.append(at)
    for page in _pages(
        g, APPROVAL_EVENTS_QUERY, owner, name, number, ("timelineItems",)
    ):
        for n in ((page.get("timelineItems") or {}).get("nodes")) or []:
            if ((n.get("issueField") or {}).get("name")) != rel.get("approved_field"):
                continue
            value = n.get("value") if "value" in n else n.get("newValue")
            actor = n.get("actor") or {}
            set_it = n.get(
                "__typename"
            ) != "IssueFieldRemovedEvent" and value == rel.get("approved_option")
            ev.approvals.append(
                Event(
                    "on" if set_it else "off",
                    _time(n.get("createdAt")),
                    actor.get("__typename"),
                    actor.get("login"),
                )
            )
    for page in _pages(g, EDITS_QUERY, owner, name, number, ("comments",)):
        ev.created_at = _time(page.get("createdAt"))
        ev.last_edited_at = _time(page.get("lastEditedAt"))
        for c in ((page.get("comments") or {}).get("nodes")) or []:
            ev.comments.append(
                (
                    ((c.get("author") or {}).get("login")),
                    _time(c.get("createdAt")),
                    _time(c.get("lastEditedAt")),
                )
            )
    for page in _pages(g, PROJECT_ITEMS_QUERY, owner, name, number, ("projectItems",)):
        for it in ((page.get("projectItems") or {}).get("nodes")) or []:
            ev.items.append(
                (
                    bool(it.get("isArchived")),
                    (it.get("project") or {}).get("id", ""),
                    (it.get("status") or {}).get("name"),
                    (it.get("pipeline") or {}).get("name"),
                )
            )
    found = snapshot.read_blocked_by(g, repo, number)
    ev.blocker_read = "unknown" if found is None else "ok"
    ev.open_blockers = (
        []
        if found is None
        else [b for b in found if (b or {}).get("state", "open") == "open"]
    )
    return ev


# ---------------------------------------------------------------- the verb
def _start_left_reasons(run: state.Run) -> dict:
    """key -> the reasons `plan-writes` gave for a story it planned no `approved` row for (the lines `apply` lists as well)."""
    out: dict = {}
    for line in applymod.start_left(run):
        key, _, rest = line.partition(": start left to a person: ")
        out.setdefault(key, []).append(rest)
    return out


def _approval_left_out_approved(run: state.Run) -> bool:
    """The last approval for the plan as it is now leaves `approved` out (`without approved`)."""
    p = run.p("approvals.tsv")
    rows = [
        r
        for r in (tables.read(p) if p.is_file() else [])
        if r["plan_hash"] == state.plan_hash(run)
    ]
    return bool(rows) and "approved" in rows[-1]["without"].split(",")


def check(run: state.Run, cfg: dict, facts: dict, g: ReadOnly, now: datetime) -> dict:
    """Judge every story this run approved, save `ready-check.md` and return the two lists."""
    rows = (
        tables.read(run.p("apply-plan.tsv"))
        if run.p("apply-plan.tsv").is_file()
        else []
    )
    final = journal.last_states(run)
    ever = journal.ever_verified(run)
    people = {p["id"]: p for p in cfg["people"]}
    owners = {}
    mp = run.p("plan", "map.json")
    if mp.is_file():
        owners = {
            k: v.get("owner", "")
            for k, v in json.loads(mp.read_text(encoding="utf-8"))
            .get("stories", {})
            .items()
        }
    # A plan built again after an apply holds no `approved` row for an issue that is approved now, so the stories this run
    # approved are also read from the journal: its `approved` action, whatever plan is current, and the issue from keys.tsv.
    last = journal.last_rows(run)
    mine_before = {
        last[a]["story key"] for a in ever if last[a].get("kind") == "approved"
    }
    issues = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
    stories = sorted(
        {r["story key"] for r in rows} | (mine_before & set(issues)),
        key=keymod.parse_key,
    )
    reasons = _start_left_reasons(run)
    skipped, left = [], []
    for key in stories:
        mine = [r for r in rows if r["story key"] == key]
        approved = next((r for r in mine if r["kind"] == "approved"), None)
        where = None  # (repository, issue number) of a story this run approved
        if approved is not None and approved["action id"] in ever:
            where = (approved["repository"], int(approved["issue"]))
        elif approved is None and key in mine_before:
            where = (issues[key]["repo"], int(issues[key]["number"]))
        if where is not None:
            login = (people.get(owners.get(key, "")) or {}).get("login", "")
            ev = read_story(g, cfg, facts, where[0], where[1], login)
            word = judge(ev)
            if word:
                skipped.append((key, word))
        elif approved is None:
            why = (
                "; ".join(reasons.get(key, [])) or "the plan has no approved row for it"
            )
            left.append((key, why))
        else:
            st = final.get(approved["action id"]) or "not run"
            why = (
                "the approval line left out approved"
                if st == "not run" and _approval_left_out_approved(run)
                else f"its approved row is {st}, so this run did not approve it"
            )
            left.append((key, why))
    lines = [
        f"# Ready check, run {run.id}",
        "",
        f"Read at {state.iso(now)}. Nothing was changed on GitHub.",
        "",
        f"## {HEAD_SKIPPED}",
        "",
    ]
    for key, word in skipped:
        lines.append(
            f"- {key}: {word}: {EXPLAIN[word]}."
            + (REPAIR if word in NEEDS_REPAIR else "")
        )
    if not skipped:
        lines.append("None.")
    lines += ["", f"## {HEAD_LEFT}", ""]
    for key, why in left:
        lines.append(f"- {key}: {render.untrusted_title(why, 300)}")
    if not left:
        lines.append("None.")
    run.p(FILE).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"skipped": skipped, "left": left, "checked": len(stories) - len(left)}
