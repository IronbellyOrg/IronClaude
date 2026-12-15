56f659582efd1c5be5517fbbeedeaec51abe43c0
Review one task for spec compliance.

Task brief: ## Task 16: Build the `ready-check` verb

Create `<skill>/scripts/lib/readycheck.py` and register `ready-check` (wave 11, read only); remove it from `NOT_BUILT_WAVE` in `<skill>/scripts/iterplan.py`. It receives a read-only wrapper around `Gh` that exposes only the read methods (`readycheck.py` never names `write`; a static test asserts it). For each story whose `approved` row this run journaled `verified`, read the issue, its events, its comments (created and edited times), its timeline `renamed` events, the body's last-edit time and its Project item live, and apply the eight watcher checks of section 11.1's table (`cli/issue_watch/predicates.py` lines 282 to 432 for the check order) and the claim's one extra check (an open blocker). Report each failing story with the watcher's skip word from `<skill>/data/release-pieces.json` `watcher_skip_words` (`unassigned`, `assigned_other`, `not_approved`, `events_incomplete`, `approval_before_trigger`, `project_mismatch`, `ready_level_none`, `revalidation_failed`, `edited_after_approval`) or the skill's own word `blocked` (`own_skip_word`), which is also reported for an open blocker and for a blocker read that failed. A story with no `approved` row (held back by (f), (g), a left-alone value, `without approved`, an approver rule that is not `yes`, or the writer's own story) is listed as "start left to a person" with its reason and is never a failure. `ready-check.md` has exactly two sections: "Would be skipped by the watcher" (each story this run approved that is listed with a skip word or `blocked`) and "Start left to a person" (every story with no `approved` row, the writer's own stories included); the exit code and the result block read only the first section (R4-F2). Output: `ready-check.md` in the run folder (one writer, this verb; GitHub-supplied names through `render.untrusted_title`) and the `ITERPLAN ready-check` line; exit 1 with `E-ITER-WATCH-NOT-READY` only when a story this run approved is listed with a skip word or `blocked`, exit 0 otherwise. For `events_incomplete` and `approval_before_trigger` the file gives the person the repair of the watcher's setup guide (clear `Approved` or set it to another value, wait a few seconds, set it to `Yes` again) as text only.

Create `<tests>/test_ready_check.py`: one paired negative per skip word (`unassigned`, `assigned_other`, `approval_before_trigger`, `not_approved` with an approval set by a bot account and with one removed later, `project_mismatch`, `ready_level_none`, `edited_after_approval` for a body edit, a comment and a rename, `events_incomplete`, `revalidation_failed`) and for `blocked` (an approved story whose issue gained an open blocker after `live`, and one whose blocker read failed), each beside a ready story; a story left unapproved on purpose is listed and the exit is 0; the verb makes no write call in any case; the skip words of the file equal `release-pieces.json`.

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_ready_check.py <tests>/test_names_match_watcher.py <tests>/test_driver.py -q` passes.
- `FakeGh.write_calls()` is empty for every `ready-check` case.
- `<tests>/test_untrusted_sites.py` passes with the new module (allowlist entries only for compared-not-shown uses, each with its reason).

Depends on: Task 14

AC ids (source order):
T16.AC1: `<nolive> uv run pytest <tests>/test_ready_check.py <tests>/test_names_match_watcher.py <tests>/test_driver.py -q` passes.
T16.AC2: `FakeGh.write_calls()` is empty for every `ready-check` case.
T16.AC3: `<tests>/test_untrusted_sites.py` passes with the new module (allowlist entries only for compared-not-shown uses, each with its reason).
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 56f659582efd1c5be5517fbbeedeaec51abe43c0
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
index 30ed2b96b..a522a980e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
@@ -16,7 +16,7 @@ Every file of the first build, grouped, with what uses it. A test compares this
 | `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
 | `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
 | `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
-| `scripts/lib/journal.py` `scripts/lib/apply.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), the `apply` dry run and its checks |
+| `scripts/lib/journal.py` `scripts/lib/apply.py` `scripts/lib/readycheck.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), `apply` with its checks and rows, and the read-only `ready-check` |
 | `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
 | `data/error-codes.json` | the 37 error codes |
 | `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | class A: stub-first run files that a worker or the session fills in place (wave 0, 2, 3, 4, 4 and 9) |
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 5c8587288..5779edbbd 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -39,6 +39,7 @@ from lib import (  # noqa: E402
     mapcheck,
     planrecord,
     qa,
+    readycheck,  # noqa: E402
     render,
     review,
     rulings,
@@ -109,7 +110,6 @@ ALL_VERBS = [
 NOT_BUILT_WAVE = {
     "build handoffs": 8,
     "check handoffs": 8,
-    "ready-check": 11,
     "publish-prep": 12,
     "prepare place": None,
     "prs": None,
@@ -2410,6 +2410,40 @@ def _apply(ctx: Ctx) -> Result:
     )
 
 
+def _ready_check(ctx: Ctx) -> Result:
+    """Wave 11, read only: would the watcher start each story this run approved? Writes `ready-check.md`; exit 1 only when a story this run approved is skipped."""
+    cfg, facts = ctx.config(), _facts(ctx)
+    got = readycheck.check(
+        ctx.run, cfg, facts, readycheck.ReadOnly(ghmod.Gh(cfg)), ctx.now
+    )
+    kv = {
+        "checked": got["checked"],
+        "skipped": len(got["skipped"]),
+        "left_to_a_person": len(got["left"]),
+    }
+    extra = {
+        "ready_skipped": [f"{k}: {w}" for k, w in got["skipped"]],
+        "left_to_a_person": [k for k, _ in got["left"]],
+    }
+    if got["skipped"]:
+        first = got["skipped"][0]
+        message = f"{first[0]} would be skipped by the watcher ({first[1]})"
+        return Result(
+            "failed",
+            1,
+            {"code": "E-ITER-WATCH-NOT-READY", "message": message, **kv},
+            errors=[f"E-ITER-WATCH-NOT-READY: {message}"],
+            inputs=["apply-plan.tsv"],
+            outputs=[readycheck.FILE],
+            extra=extra,
+        )
+    return Result(
+        "ok", 0, kv, inputs=["apply-plan.tsv"], outputs=[readycheck.FILE], extra=extra
+    )
+
+
+register("ready-check", _ready_check, 11, writes=(readycheck.FILE,))
+
 register(
     "apply",
     _apply,
diff --git a/tests/skills/iteration_plan/test_apply.py b/tests/skills/iteration_plan/test_apply.py
index 0e4f04bc8..f89375470 100644
--- a/tests/skills/iteration_plan/test_apply.py
+++ b/tests/skills/iteration_plan/test_apply.py
@@ -251,6 +251,89 @@ class Hub:
 
     def __init__(self, world):
         self.world, self.mode, self.labels = world, {}, {TRIGGER}
+        self.timeline: dict = {}  # (repo, number) -> the issue-field events of the issue
+        self.edits: dict = {}  # (repo, number) -> {"createdAt", "lastEditedAt", "comments"} of the issue
+
+    APPROVED_AT = "2026-12-12T06:00:00Z"
+
+    def graphql(self, text):
+        """The three reads `ready-check` makes with GraphQL: the Approved field events, the edit times and the Project items of one issue."""
+        wanted = (
+            "ISSUE_FIELD_ADDED_EVENT" in text
+            or ("lastEditedAt" in text and "comments(first" in text)
+            or "projectItems(first" in text
+        )
+        if not wanted:
+            return None
+        repo = (
+            re.search(r"owner=(\S+)", text).group(1)
+            + "/"
+            + re.search(r"name=(\S+)", text).group(1)
+        )
+        number = int(re.search(r"number=(\d+)", text).group(1))
+        slot = (repo, number)
+        if "ISSUE_FIELD_ADDED_EVENT" in text:
+            block = {
+                "timelineItems": {
+                    "nodes": self.timeline.get(slot, []),
+                    "pageInfo": {"hasNextPage": False},
+                }
+            }
+        elif "lastEditedAt" in text and "comments(first" in text:
+            edits = self.edits.get(
+                slot,
+                {
+                    "createdAt": "2026-11-01T00:00:00Z",
+                    "lastEditedAt": None,
+                    "comments": [],
+                },
+            )
+            block = {
+                "createdAt": edits["createdAt"],
+                "lastEditedAt": edits["lastEditedAt"],
+                "comments": {
+                    "nodes": edits["comments"],
+                    "pageInfo": {"hasNextPage": False},
+                },
+            }
+        elif "projectItems(first" in text:
+            node = next(
+                (
+                    i
+                    for i in self.world.board
+                    if i["content"]["number"] == number
+                    and i["content"]["repository"]["nameWithOwner"] == repo
+                ),
+                None,
+            )
+            values = {
+                (n.get("field") or {}).get("name"): n.get("name")
+                for n in (node["fieldValues"]["nodes"] if node else [])
+            }
+            nodes = (
+                [
+                    {
+                        "isArchived": False,
+                        "project": {"id": "PVT_sample"},
+                        "status": {"name": values["Status"]}
+                        if "Status" in values
+                        else None,
+                        "pipeline": {"name": values["Pipeline"]}
+                        if "Pipeline" in values
+                        else None,
+                    }
+                ]
+                if node
+                else []
+            )
+            block = {
+                "projectItems": {"nodes": nodes, "pageInfo": {"hasNextPage": False}}
+            }
+        else:
+            return None
+        return ghmod.Result(
+            0, json.dumps({"data": {"repository": {"issue": block}}}), ""
+        )
 
     @staticmethod
     def slot(path):
@@ -286,6 +369,15 @@ class Hub:
                     }
                 )
             elif what == "issue-field-values":
+                self.timeline.setdefault((repo, number), []).append(
+                    {
+                        "__typename": "IssueFieldAddedEvent",
+                        "createdAt": self.APPROVED_AT,
+                        "actor": {"__typename": "User", "login": "kim-sample"},
+                        "issueField": {"name": "Approved"},
+                        "value": body["issue_field_values"][0]["value"],
+                    }
+                )
                 issue["issue_field_values"] = [
                     {
                         "issue_field_name": "Approved",
@@ -315,6 +407,10 @@ class Hub:
             return ghmod.Result(
                 0, f"HTTP/2.0 200 OK\r\nDate: {self.CLOCK}\r\n\r\n{body}", ""
             )
+        if args[:2] == ["api", "graphql"]:
+            answer = self.graphql(" ".join(args))
+            if answer is not None:
+                return answer
         if args[:1] == ["api"] and "-X" in args:
             self.world.calls.append(list(args))
             return self.rest(args)

--- new file src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/readycheck.py (full contents) ---
"""Wave 11, `ready-check` (design section 11.1, "the watcher's judgment reproduced"): read only.

For each story whose `approved` action this run's journal holds as `verified`, the issue, its events, its comments, its Project item and its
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
    stories = sorted({r["story key"] for r in rows}, key=keymod.parse_key)
    reasons = _start_left_reasons(run)
    skipped, left = [], []
    for key in stories:
        mine = [r for r in rows if r["story key"] == key]
        approved = next((r for r in mine if r["kind"] == "approved"), None)
        if approved is None:
            why = (
                "; ".join(reasons.get(key, [])) or "the plan has no approved row for it"
            )
            left.append((key, why))
        elif final.get(approved["action id"]) != "verified":
            st = final.get(approved["action id"]) or "not run"
            why = (
                "the approval line left out approved"
                if st == "not run" and _approval_left_out_approved(run)
                else f"its approved row is {st}, so this run did not approve it"
            )
            left.append((key, why))
        else:
            login = (people.get(owners.get(key, "")) or {}).get("login", "")
            ev = read_story(
                g, cfg, facts, approved["repository"], int(approved["issue"]), login
            )
            word = judge(ev)
            if word:
                skipped.append((key, word))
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


--- new file tests/skills/iteration_plan/test_ready_check.py (full contents) ---
# ruff: noqa: F811
"""`ready-check` (wave 11, DV6): would the watcher start each story this run approved? Read only.

One paired negative for each watcher skip word and for this skill's own word `blocked`, each beside a story that is ready. The verb makes no write call."""

import json
import re

import pytest
from lib import readycheck, state

from .test_apply import (  # noqa: F401  (pytest fixtures and helpers of the apply tests)
    go,
    live_box,
    planned,
    run_live,
    verb,
    web_issue,
    world,
    write_calls,
    write_cards,
)

WEB = "sample-org/web"
SECTIONS = ("Would be skipped by the watcher", "Start left to a person")
BLOCKED = {
    "blocked": [
        {
            "number": 9,
            "state": "open",
            "repository_url": "https://api.github.com/repos/sample-org/web",
        }
    ]
}


def check(capsys, run):
    return verb(capsys, run, "ready-check")


def sections(run) -> dict:
    """The two sections of ready-check.md: heading -> its lines."""
    out, head = {}, None
    for ln in run.p("ready-check.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            head = ln[3:]
            out[head] = []
        elif head and ln.startswith("- "):
            out[head].append(ln)
    return out


def set_field(world, number, field, value):
    node = next(i for i in world.board if i["content"]["number"] == number)
    kept = [
        n
        for n in node["fieldValues"]["nodes"]
        if (n.get("field") or {}).get("name") != field
    ]
    node["fieldValues"]["nodes"] = kept + [
        {
            "__typename": "ProjectV2ItemFieldSingleSelectValue",
            "name": value,
            "field": {"name": field},
        }
    ]


def when(planned, key, at):
    """Move the trigger label's event of one story to a time."""
    for e in planned.world.events[(WEB, int(key.split("-")[1]))]:
        e["created_at"] = at


def comment(author, created, edited=None):
    return {"author": {"login": author}, "createdAt": created, "lastEditedAt": edited}


def edits(planned, **kw):
    base = {"createdAt": "2026-11-01T00:00:00Z", "lastEditedAt": None, "comments": []}
    planned.hub.edits[(WEB, 12)] = {**base, **kw}


def approval(planned, **kw):
    node = planned.hub.timeline[(WEB, 12)][0]
    node.update(kw)


def removed_later(planned):
    planned.hub.timeline[(WEB, 12)].append(
        {
            "__typename": "IssueFieldRemovedEvent",
            "createdAt": "2026-12-12T06:01:00Z",
            "actor": {"__typename": "User", "login": "kim-sample"},
            "issueField": {"name": "Approved"},
        }
    )


MUTATIONS = {
    "unassigned": lambda w, p: web_issue(w, 12).update(assignees=[]),
    "assigned_other": lambda w, p: web_issue(w, 12).update(
        assignees=[{"login": "lou-sample"}, {"login": "max-sample"}]
    ),
    "approval_before_trigger": lambda w, p: when(p, "WEB-12", "2026-12-12T06:00:30Z"),
    "not_approved": lambda w, p: approval(
        p, actor={"__typename": "Bot", "login": "release[bot]"}
    ),
    "not_approved ": lambda w, p: removed_later(p),  # an approval removed later
    "project_mismatch": lambda w, p: set_field(w, 12, "Status", "Backlog"),
    "ready_level_none": lambda w, p: set_field(w, 12, "Pipeline", "None"),
    "edited_after_approval": lambda w, p: edits(p, lastEditedAt="2026-12-12T06:00:00Z"),
    "edited_after_approval  ": lambda w, p: edits(
        p, comments=[comment("max-sample", "2026-12-12T06:00:05Z")]
    ),
    "edited_after_approval   ": lambda w, p: w.events[(WEB, 12)].append(
        {"event": "renamed", "created_at": "2026-12-12T06:00:09Z"}
    ),
    "events_incomplete": lambda w, p: when(p, "WEB-12", "2026-12-12T06:00:00Z"),
    "revalidation_failed": lambda w, p: web_issue(w, 12).update(state="closed"),
    "blocked": lambda w, p: w.blocked.update(
        {(WEB, 12): [{"number": 9, "state": "open"}]}
    ),
    "blocked  ": lambda w, p: w.blocked.update(
        {(WEB, 12): None}
    ),  # the blocker read failed
}


def test_two_approved_stories_that_the_watcher_would_start_exit_0_with_two_sections(
    world, planned, capsys
):
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0 and "checked=2" in line and "skipped=0" in line, line
    got = sections(planned)
    assert list(got) == list(SECTIONS) and got[SECTIONS[0]] == [] == got[SECTIONS[1]]
    headings = [
        ln
        for ln in planned.p("ready-check.md").read_text().splitlines()
        if ln.startswith("## ")
    ]
    assert len(headings) == 2  # exactly two sections
    assert len(write_calls(world)) == n  # the verb makes no write call


@pytest.mark.parametrize("name", list(MUTATIONS))
def test_a_story_the_watcher_would_skip_is_listed_with_its_word_beside_a_ready_story(
    world, planned, capsys, name
):
    word = name.strip()
    go(capsys, planned)
    assert check(capsys, planned)[0] == 0  # beside the passing case: every story ready
    MUTATIONS[name](world, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 1 and "E-ITER-WATCH-NOT-READY" in line, line
    skipped = sections(planned)[SECTIONS[0]]
    assert len(skipped) == 1 and skipped[0].startswith(f"- WEB-12: {word}:"), skipped
    assert not any("WEB-13" in s for s in skipped)  # the ready story is not listed
    assert len(write_calls(world)) == n
    text = planned.p("ready-check.md").read_text()
    assert ("Repair (the watcher's setup guide)" in text) == (
        word in ("events_incomplete", "approval_before_trigger")
    )


def test_a_story_left_unapproved_on_purpose_is_listed_and_the_exit_is_0(
    world, planned, capsys
):
    go(capsys, planned, without="approved")
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0 and "checked=0" in line and "left_to_a_person=2" in line, line
    left = sections(planned)[SECTIONS[1]]
    assert len(left) == 2 and all(
        "the approval line left out approved" in x for x in left
    )
    assert sections(planned)[SECTIONS[0]] == [] and len(write_calls(world)) == n


@pytest.mark.parametrize("world", [BLOCKED], indirect=True)
def test_a_story_held_back_at_planning_has_no_approved_row_is_listed_with_its_reason_and_is_no_failure(
    world, planned, capsys
):
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0 and "checked=1" in line, line
    left = sections(planned)[SECTIONS[1]]
    assert len(left) == 1 and left[0].startswith("- WEB-12: waits for"), left
    assert len(write_calls(world)) == n


def test_the_writers_own_story_is_listed_as_start_left_to_a_person(
    world, planned, capsys
):
    mp = planned.p("plan", "map.json")
    data = json.loads(mp.read_text())
    data["stories"]["WEB-13"]["owner"] = "kim"  # kim is the writer
    mp.write_text(json.dumps(data))
    assert run_live(planned, capsys)[0] == 0
    assert verb(capsys, planned, "plan-writes")[0] == 0
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0, line
    left = sections(planned)[SECTIONS[1]]
    assert any(x.startswith("- WEB-13:") and "writer" in x for x in left), left
    assert len(write_calls(world)) == n


def test_a_story_whose_approved_row_failed_is_listed_not_checked(
    world, planned, capsys
):
    planned.hub.mode["trigger-label"] = (
        "error"  # the label fails, so `approved` fails on its requirement
    )
    go(capsys, planned, code=1)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0, line
    assert all("approved row is failed" in x for x in sections(planned)[SECTIONS[1]])
    assert len(write_calls(world)) == n


def test_the_skip_words_of_the_file_are_the_ones_of_the_release_data():
    pieces = json.loads((state.SKILL_BASE / "data" / "release-pieces.json").read_text())
    assert readycheck.SKIP_WORDS == pieces["watcher_skip_words"]
    assert readycheck.OWN_WORD == pieces["own_skip_word"] == "blocked"
    assert set(readycheck.EXPLAIN) == set(pieces["watcher_skip_words"]) | {"blocked"}
    judged = {w.strip() for w in MUTATIONS}
    assert judged == set(pieces["watcher_skip_words"]) | {
        "blocked"
    }  # every word has its negative case


def test_the_module_reads_through_a_wrapper_that_holds_no_change_method():
    text = (state.SKILL_BASE / "scripts" / "lib" / "readycheck.py").read_text()
    assert not re.search(
        r"\bwrite\b|\.write\(|build_write|set_approved|validate_write|\bpost\b", text
    )
    holder = readycheck.ReadOnly(
        type(
            "G", (), {"api_json": 1, "api_json_optional": 2, "graphql": 3, "write": 4}
        )()
    )
    assert sorted(vars(holder)) == ["api_json", "api_json_optional", "graphql"]


@pytest.mark.parametrize("world", [BLOCKED], indirect=True)
def test_nothing_of_github_reaches_the_file_unneutralised(
    world, planned, capsys, monkeypatch
):
    go(capsys, planned)
    n = len(write_calls(world))
    hostile = "`x` \u202e <b>y</b> <<fake>>"
    # WEB-12 has no approved row, so the reason `plan-writes` recorded for it is what the file shows
    monkeypatch.setattr(
        readycheck, "_start_left_reasons", lambda run: {"WEB-12": [hostile]}
    )
    assert check(capsys, planned)[0] == 0
    line = [x for x in sections(planned)[SECTIONS[1]] if x.startswith("- WEB-12:")]
    assert len(line) == 1 and "x" in line[0] and "y" in line[0]  # the text was reached
    text = planned.p("ready-check.md").read_text()
    assert (
        "\u202e" not in text
        and "`" not in text
        and "<b>" not in text
        and "<" not in line[0]
    )
    assert len(write_calls(world)) == n



Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the fix pass changed readycheck.py (the start-left reasons now come from apply.start_left, the one reader; a story the approval line left out of `approved` is told so) and test_ready_check.py only. readycheck imports lib/apply.py (read helper only; it still names no change call, a static test pins that). The notes F1.2 to F1.4 of the first review are fixed in the same pass. Acceptance run: artifacts/t16-test.log.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/readycheck.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/readycheck.py
index 3e74e565e..a558def2d 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/readycheck.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/readycheck.py
@@ -16,6 +16,7 @@ import json
 from dataclasses import dataclass, field
 from datetime import datetime
 
+from . import apply as applymod
 from . import journal, live, render, snapshot, state, tables
 from . import keys as keymod
 
@@ -298,19 +299,25 @@ def read_story(
 
 # ---------------------------------------------------------------- the verb
 def _start_left_reasons(run: state.Run) -> dict:
-    """key -> the reason `plan-writes` gave for a story it planned no `approved` row for."""
-    done = [
-        r
-        for r in state.receipts(run)
-        if r["verb"] == "plan-writes" and r["status"] == "ok"
-    ]
+    """key -> the reasons `plan-writes` gave for a story it planned no `approved` row for (the lines `apply` lists as well)."""
     out: dict = {}
-    for line in done[-1]["extra"].get("start_left", []) if done else []:
+    for line in applymod.start_left(run):
         key, _, rest = line.partition(": start left to a person: ")
         out.setdefault(key, []).append(rest)
     return out
 
 
+def _approval_left_out_approved(run: state.Run) -> bool:
+    """The last approval for the plan as it is now leaves `approved` out (`without approved`)."""
+    p = run.p("approvals.tsv")
+    rows = [
+        r
+        for r in (tables.read(p) if p.is_file() else [])
+        if r["plan_hash"] == state.plan_hash(run)
+    ]
+    return bool(rows) and "approved" in rows[-1]["without"].split(",")
+
+
 def check(run: state.Run, cfg: dict, facts: dict, g: ReadOnly, now: datetime) -> dict:
     """Judge every story this run approved, save `ready-check.md` and return the two lists."""
     rows = (
@@ -342,9 +349,12 @@ def check(run: state.Run, cfg: dict, facts: dict, g: ReadOnly, now: datetime) ->
             left.append((key, why))
         elif final.get(approved["action id"]) != "verified":
             st = final.get(approved["action id"]) or "not run"
-            left.append(
-                (key, f"its approved row is {st}, so this run did not approve it")
+            why = (
+                "the approval line left out approved"
+                if st == "not run" and _approval_left_out_approved(run)
+                else f"its approved row is {st}, so this run did not approve it"
             )
+            left.append((key, why))
         else:
             login = (people.get(owners.get(key, "")) or {}).get("login", "")
             ev = read_story(
diff --git a/tests/skills/iteration_plan/test_ready_check.py b/tests/skills/iteration_plan/test_ready_check.py
index 4482e560f..c22de56ac 100644
--- a/tests/skills/iteration_plan/test_ready_check.py
+++ b/tests/skills/iteration_plan/test_ready_check.py
@@ -23,6 +23,15 @@ from .test_apply import (  # noqa: F401  (pytest fixtures and helpers of the app
 
 WEB = "sample-org/web"
 SECTIONS = ("Would be skipped by the watcher", "Start left to a person")
+BLOCKED = {
+    "blocked": [
+        {
+            "number": 9,
+            "state": "open",
+            "repository_url": "https://api.github.com/repos/sample-org/web",
+        }
+    ]
+}
 
 
 def check(capsys, run):
@@ -165,33 +174,23 @@ def test_a_story_left_unapproved_on_purpose_is_listed_and_the_exit_is_0(
     code, line = check(capsys, planned)
     assert code == 0 and "checked=0" in line and "left_to_a_person=2" in line, line
     left = sections(planned)[SECTIONS[1]]
-    assert len(left) == 2 and all("approved row is not run" in x for x in left)
+    assert len(left) == 2 and all(
+        "the approval line left out approved" in x for x in left
+    )
     assert sections(planned)[SECTIONS[0]] == [] and len(write_calls(world)) == n
 
 
-@pytest.mark.parametrize(
-    "world",
-    [
-        {
-            "blocked": [
-                {
-                    "number": 9,
-                    "state": "open",
-                    "repository_url": "https://api.github.com/repos/sample-org/web",
-                }
-            ]
-        }
-    ],
-    indirect=True,
-)
+@pytest.mark.parametrize("world", [BLOCKED], indirect=True)
 def test_a_story_held_back_at_planning_has_no_approved_row_is_listed_with_its_reason_and_is_no_failure(
     world, planned, capsys
 ):
     go(capsys, planned)
+    n = len(write_calls(world))
     code, line = check(capsys, planned)
     assert code == 0 and "checked=1" in line, line
     left = sections(planned)[SECTIONS[1]]
     assert len(left) == 1 and left[0].startswith("- WEB-12: waits for"), left
+    assert len(write_calls(world)) == n
 
 
 def test_the_writers_own_story_is_listed_as_start_left_to_a_person(
@@ -204,10 +203,12 @@ def test_the_writers_own_story_is_listed_as_start_left_to_a_person(
     assert run_live(planned, capsys)[0] == 0
     assert verb(capsys, planned, "plan-writes")[0] == 0
     go(capsys, planned)
+    n = len(write_calls(world))
     code, line = check(capsys, planned)
     assert code == 0, line
     left = sections(planned)[SECTIONS[1]]
     assert any(x.startswith("- WEB-13:") and "writer" in x for x in left), left
+    assert len(write_calls(world)) == n
 
 
 def test_a_story_whose_approved_row_failed_is_listed_not_checked(
@@ -217,9 +218,11 @@ def test_a_story_whose_approved_row_failed_is_listed_not_checked(
         "error"  # the label fails, so `approved` fails on its requirement
     )
     go(capsys, planned, code=1)
+    n = len(write_calls(world))
     code, line = check(capsys, planned)
     assert code == 0, line
     assert all("approved row is failed" in x for x in sections(planned)[SECTIONS[1]])
+    assert len(write_calls(world)) == n
 
 
 def test_the_skip_words_of_the_file_are_the_ones_of_the_release_data():
@@ -246,17 +249,25 @@ def test_the_module_reads_through_a_wrapper_that_holds_no_change_method():
     assert sorted(vars(holder)) == ["api_json", "api_json_optional", "graphql"]
 
 
+@pytest.mark.parametrize("world", [BLOCKED], indirect=True)
 def test_nothing_of_github_reaches_the_file_unneutralised(
     world, planned, capsys, monkeypatch
 ):
-    go(capsys, planned, without="approved")
-    receipts = [r for r in state.receipts(planned) if r["verb"] == "plan-writes"]
-    receipts[-1]["extra"]["start_left"] = [
-        "WEB-12: start left to a person: `x` ‮ <b>y</b>"
-    ]
+    go(capsys, planned)
+    n = len(write_calls(world))
+    hostile = "`x` \u202e <b>y</b> <<fake>>"
+    # WEB-12 has no approved row, so the reason `plan-writes` recorded for it is what the file shows
     monkeypatch.setattr(
-        readycheck, "_start_left_reasons", lambda run: {"WEB-12": ["`x` ‮ <b>y</b>"]}
+        readycheck, "_start_left_reasons", lambda run: {"WEB-12": [hostile]}
     )
     assert check(capsys, planned)[0] == 0
+    line = [x for x in sections(planned)[SECTIONS[1]] if x.startswith("- WEB-12:")]
+    assert len(line) == 1 and "x" in line[0] and "y" in line[0]  # the text was reached
     text = planned.p("ready-check.md").read_text()
-    assert "‮" not in text and "`" not in text and "<b>" not in text
+    assert (
+        "\u202e" not in text
+        and "`" not in text
+        and "<b>" not in text
+        and "<" not in line[0]
+    )
+    assert len(write_calls(world)) == n
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=tests/skills/iteration_plan/test_ready_check.py:252 anchor="src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/readycheck.py:343" chk=n,y,n,n family=vacuous-neutralise-test fix=Drive the test through a story with no approved row so the hostile reason reaches the file: the test named "nothing of GitHub reaches the file unneutralised" never reaches the reason line
Saved-probe re-check hit locations (may be empty): 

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
