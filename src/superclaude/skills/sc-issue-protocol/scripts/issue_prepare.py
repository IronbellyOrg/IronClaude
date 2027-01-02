#!/usr/bin/env python3
"""Set up one GitHub issue for the issue watcher (issue 773, ``/sc:issue --prepare``).

Standard library only. Called by the sc-issue-protocol skill after the issue
exists, as::

    issue_prepare.py --repo <owner/repo> --issue <N> --out <dir>/prepare.json
                     [--status <word>] [--level <word>] [--membership-reads <1..3>]
                     [--assignee <login> | --no-assign] [--no-label]
                     [--complexity simple|medium|complex]
                     [--priority urgent|high|medium|low] [--iteration current]

It makes at most seven setup writes, each only when the value is not already
there: assign the running login, apply the watcher's trigger label, set the
Project Status, set the Project Pipeline (the four setup writes), one POST for the
organization's issue fields (``--complexity``, ``--priority``), set the Project
Priority (``--priority``) and set the Project Iteration (``--iteration current``). ``--assignee <login>`` makes that login
the issue's only assignee (it removes the others) after one read that the login
has push permission; ``--no-assign`` skips every assignee write and ``--no-label``
skips the label. ``--complexity`` and ``--priority`` set the organization's issue
fields of those names (one read of the organization's fields, one read of the
issue's field values, one POST for the values that differ, one read back).
``--priority`` also sets the Project's Priority field on the issue's live item, through
the same single-select mutation as Status and Pipeline, and prints one
``priority check:`` line that compares the Priority issue field, the Project Priority
field, the issue's priority labels and the level passed in (labels are read, never
written); a missing Project, item, field or option is a ``not set:`` line, never a stop.
``--iteration current`` sets the Project's Iteration field to the one iteration whose
dates include today (UTC): ``start <= today < start + duration days``; it needs the
issue's Project item (read with Status and Pipeline), not the approval check. It reads each value back and prints
one line per requested item (``prepared:``, ``already:`` or ``not set:``). It
never writes the approval field or a grant row, it never creates a label, a
Project item, a Project field, an issue field or a field option (it applies a
label the repository already has), and it never prints an issue title, body or
comment.

The Complexity and Priority writes are the first code for a rule that existed only
as prose: ``refs/labels.md`` (the POST body, the single-select read-back that
compares ``single_select_option.name`` and never the numeric ``value``) and
``refs/create.md`` (the one allowed ``orgs/`` path). The reply shapes of the two
issue-field endpoints are not pinned by those files; the assumptions are in
``read_org_fields`` and ``read_field_values``.

Output: the item lines, then ``note:`` and ``fix:`` lines, then
``prepare: complete|partial|failed``. ``--out`` receives the same facts as JSON.
Exit codes: 0 the helper ran, 1 the issue could not be read (nothing written),
2 bad arguments (no ``gh`` call was made).

``--read-status`` is a read-only mode for the claim (the start rule of the routing
guide): ``issue_prepare.py --repo <owner/repo> --issue <N> --read-status``. It reads the
issue's Project Status through the two read queries and writes nothing; it cannot be
combined with ``--status``, ``--level``, ``--assignee``, ``--no-assign``, ``--no-label``,
``--complexity``, ``--priority``, ``--iteration`` or ``--out`` (exit 2, no ``gh`` call).
It prints one line, ``project-status: <word> - <reason or option name>``, where the word
is ``research``, ``spec`` or ``plan`` for the Status option of that name (any case) and
``none`` for every other option and for a failed or unresolved read; it exits 0 whenever
the helper ran, and a failed read is never a stop.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from collections.abc import Callable
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import atomic_file  # noqa: E402

STATUS_WORDS = {
    "backlog": "Backlog",
    "research": "Research",
    "spec": "Spec",
    "plan": "Plan",
    "debug": "Debug",
    "ready": "Ready",
}
"""Status words the person may type, mapped to the Project option names."""

REFUSED_STATUS_WORDS = ("implement", "in-progress", "in-review", "done")
"""Status words that belong to the watcher and the coordinator, never set here."""

LEVEL_WORDS = {
    "none": "None",
    "worktree": "Worktree",
    "full": "Full",
    "full-submit": "Full Submit",
}
"""Level words the person may type, mapped to the Project Pipeline option names."""

COMPLEXITY_WORDS = {"simple": "Simple", "medium": "Medium", "complex": "Complex"}
"""Complexity words the person may type, mapped to the issue field's option names."""

PRIORITY_WORDS = {"urgent": "Urgent", "high": "High", "medium": "Medium", "low": "Low"}
"""Priority words the person may type, mapped to the issue field's option names."""

ITEM_ORDER = (
    "assignee",
    "label",
    "Status",
    "Pipeline",
    "Complexity",
    "Priority",
    "Project Priority",
    "Priority check",
    "Iteration",
)
"""The setup items, in the order their lines are printed."""

ITERATION_SUBJECT = "Iteration current"
"""What a ``not set:`` line names for the Iteration item."""

# The repository pattern of cli/issue_pipeline/complete.py and the issue-number
# range of cli/issue_watch/launch.py (MAX_ISSUE_NUMBER).
_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/(?!\.{1,2}$)[A-Za-z0-9._-]{1,100}")
MAX_ISSUE_NUMBER = 999_999_999
MAX_CALLS = 70
"""Calls one run may make. 70 covers the measured worst case of 63 (every flag, every
Project read paginated to the page cap); the Priority write path added the second Project
resolve, item lookup and read-back, which took the old limit of 30 past the budget of a
paginated run that used to finish (issue 1301)."""
PUSH_PERMISSIONS = ("admin", "maintain", "write")
"""The collaborator permissions that may be assigned an issue (push access)."""
CALL_TIMEOUT_S = 60
ERROR_LINE_MAX = 200
MAX_WAIT_S = 30
_CONTROL = re.compile(r"[\x00-\x1f\x7f]")

# The watcher's own values (cli/issue_watch/predicates.py, defaults.py); the drift
# tests compare them. They are copied here because this script is standard library only.
APPROVAL_FIELD_NAME = "Approved"
APPROVAL_FIELD_VALUE = "Yes"
BUILTIN_TRIGGER_LABEL = "issue-watch:trigger"
DEFAULTS_FILE = "issue-watch-defaults.json"
CONFIG_SUBDIR = "issue-watch.d"
MAX_CONFIG_BYTES = 64 * 1024
MAX_CONFIG_FILES = 50
LABEL_LIMIT = 500
NAME_MAX = 50
_PROJECT_ID = re.compile(r"PVT_[A-Za-z0-9_-]{1,64}")
_LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")
_LABEL_NAME = re.compile(r"[A-Za-z0-9 :._/-]{1,50}")
_PRIORITY_LABEL = re.compile(r"priority[ :/_-]+(urgent|high|medium|low)", re.IGNORECASE)
"""A label that names a priority level, for example ``priority: high`` or ``priority/low``."""

APPROVAL_JQ = (
    "{approved: ([.issue_field_values[]? | select(.issue_field_name == "
    f"{json.dumps(APPROVAL_FIELD_NAME)} and .single_select_option.name == "
    f"{json.dumps(APPROVAL_FIELD_VALUE)})] | length > 0)}}"
)
"""The one read-only approval projection: ``{"approved": true|false}``."""

PAGE_CAP = 5
_CURSOR = re.compile(r"[A-Za-z0-9+/=_.:-]{1,256}")
_NODE_ID = re.compile(r"[A-Za-z0-9_=-]{1,200}")
_SHOWN = re.compile(r"[A-Za-z0-9 ._/-]{1,50}")

# GraphQL texts copied from the watcher so that setup and the watcher agree:
# generate.PROJECTS_QUERY, complete.MOVE_MUTATION and the Status and Pipeline reads of
# github.PROJECT_ITEMS_QUERY. The drift tests compare them.
PROJECTS_QUERY = """query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    projectsV2(first: 100) {
      nodes { id number }
      pageInfo { hasNextPage }
    }
  }
}"""

ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      projectItems(first: 100, after: $after) {
        nodes {
          id
          isArchived
          project {
            id
            statusField: field(name: "Status") {
              ... on ProjectV2SingleSelectField { id options { id name } }
            }
            pipelineField: field(name: "Pipeline") {
              ... on ProjectV2SingleSelectField { id options { id name } }
            }
            iterationField: field(name: "Iteration") {
              ... on ProjectV2IterationField {
                id
                configuration { iterations { id title startDate duration } }
              }
            }
            priorityField: field(name: "Priority") {
              ... on ProjectV2SingleSelectField { id options { id name } }
            }
          }
          status: fieldValueByName(name: "Status") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
          pipeline: fieldValueByName(name: "Pipeline") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
          iteration: fieldValueByName(name: "Iteration") {
            ... on ProjectV2ItemFieldIterationValue { iterationId }
          }
          priority: fieldValueByName(name: "Priority") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""

MOVE_MUTATION = """mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $optionId: String!) {
  updateProjectV2ItemFieldValue(input: {projectId: $projectId, itemId: $itemId, fieldId: $fieldId, value: {singleSelectOptionId: $optionId}}) {
    projectV2Item { id }
  }
}"""

ITERATION_MUTATION = """mutation($projectId: ID!, $itemId: ID!, $fieldId: ID!, $iterationId: String!) {
  updateProjectV2ItemFieldValue(input: {projectId: $projectId, itemId: $itemId, fieldId: $fieldId, value: {iterationId: $iterationId}}) {
    projectV2Item { id }
  }
}"""
"""MOVE_MUTATION with the value key ``iterationId``; the drift test compares the two."""

Runner = Callable[[list[str]], "tuple[int, str, str]"]
"""One ``gh`` call: argument list in, ``(returncode, stdout, stderr)`` out."""


def make_runner(
    run: Callable[..., subprocess.CompletedProcess] = subprocess.run,
    max_calls: int = MAX_CALLS,
    timeout: int = CALL_TIMEOUT_S,
) -> Runner:
    """Return the default runner: no shell, a timeout per call, a budget of calls.

    A call over the budget, a call that times out and a command that cannot start
    each return a failed result; none raises.
    """
    calls = 0

    def runner(argv: list[str]) -> tuple[int, str, str]:
        nonlocal calls
        if calls >= max_calls:
            return 1, "", "call budget exhausted"
        calls += 1
        try:
            done = run(
                argv,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
                shell=False,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return 124, "", "timeout"
        except OSError as exc:
            return 127, "", type(exc).__name__
        return done.returncode, done.stdout or "", done.stderr or ""

    return runner


def first_error_line(text: str) -> str:
    """The first non-empty line of a ``gh`` error, control characters removed, cut to 200."""
    for line in (text or "").splitlines():
        cleaned = _CONTROL.sub("", line).strip()
        if cleaned:
            return cleaned[:ERROR_LINE_MAX]
    return ""


def scope_fix(stderr: str) -> str | None:
    """The ``fix:`` line for a token that lacks the Project scope, else None."""
    if "INSUFFICIENT_SCOPES" in (stderr or "").upper():
        return "fix: gh auth refresh -s project"
    return None


class Row(NamedTuple):
    """One requested item: ``detail`` is the text printed after ``<state>: ``."""

    item: str
    state: str  # prepared | already | not set
    detail: str


class Report:
    """What the run found and did, in the order it is printed."""

    def __init__(self) -> None:
        self.rows: dict[str, Row] = {}
        self.notes: list[str] = []
        self.fixes: list[str] = []
        self.project_id: str | None = None
        self.issue_read = False
        self.approval: str | None = None  # yes | no | unreadable; None when not read
        # The Priority values the run read back or found, for the agreement check: the
        # key "field" (issue field) is set once that part ran, the key "project" only when
        # the issue's live Project item and its Priority field were found; a value of None
        # means the place is unset.
        self.priority_seen: dict[str, str | bool | None] = {}

    def prepared(self, item: str, subject: str) -> None:
        self.rows[item] = Row(item, "prepared", subject)

    def already(self, item: str, subject: str) -> None:
        self.rows[item] = Row(item, "already", subject)

    def not_set(self, item: str, subject: str, reason: str) -> None:
        self.rows[item] = Row(item, "not set", f"{subject}: {reason}")

    def note(self, text: str) -> None:
        line = f"note: {text}"
        if line not in self.notes:
            self.notes.append(line)

    def fix(self, line: str | None) -> None:
        if line and line not in self.fixes:
            self.fixes.append(line)

    def state(self) -> str:
        """``failed`` when the issue was never read, else ``partial`` if any item is not set."""
        if not self.issue_read:
            return "failed"
        if any(row.state == "not set" for row in self.rows.values()):
            return "partial"
        return "complete"

    def lines(self) -> list[str]:
        out = [
            f"{self.rows[i].state}: {self.rows[i].detail}"
            for i in ITEM_ORDER
            if i in self.rows
        ]
        out += self.notes
        out += self.fixes
        out.append(f"prepare: {self.state()}")
        return out

    def as_json(self, repo: str, issue: int) -> dict:
        return {
            "repo": repo,
            "issue": issue,
            "project_id": self.project_id,
            "items": [
                {"item": r.item, "state": r.state, "detail": r.detail}
                for i in ITEM_ORDER
                if (r := self.rows.get(i))
            ],
            "prepare": self.state(),
        }


class Context(NamedTuple):
    """The validated request and the injected collaborators."""

    repo: str
    issue: int
    status: str | None  # Project option name, None when not requested
    level: str | None
    membership_reads: int
    membership_wait_s: float
    config_dir: Path
    run: Runner
    sleep: Callable[[float], None]
    assignee: str | None = None  # --assignee: the one login the issue should have
    no_assign: bool = False  # --no-assign: no assignee write
    no_label: bool = False  # --no-label: no label write
    complexity: str | None = None  # Complexity option name, None when not requested
    priority: str | None = None  # Priority option name, None when not requested
    iteration: bool = False  # --iteration current: set the Project Iteration
    today: date | None = None  # the date "current" means; None is today in UTC


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="issue_prepare.py", description=__doc__.splitlines()[0]
    )
    parser.add_argument("--repo", required=True)
    parser.add_argument("--issue", required=True, type=int)
    parser.add_argument("--out", default=None)
    parser.add_argument("--status", default=None)
    parser.add_argument("--level", default=None)
    parser.add_argument("--membership-reads", type=int, default=1)
    parser.add_argument("--membership-wait-s", type=float, default=3)
    parser.add_argument("--config-dir", default="~/.config/superclaude")
    parser.add_argument("--assignee", default=None)
    parser.add_argument("--no-assign", action="store_true")
    parser.add_argument("--no-label", action="store_true")
    parser.add_argument("--complexity", default=None)
    parser.add_argument("--priority", default=None)
    parser.add_argument("--iteration", default=None)
    parser.add_argument("--read-status", action="store_true")
    return parser.parse_args(argv)


def validate(args: argparse.Namespace) -> str | None:
    """Return the first problem with the arguments, or None. No ``gh`` call is made."""
    if not _REPO.fullmatch(args.repo):
        return "--repo must be <owner>/<name>"
    if not 1 <= args.issue <= MAX_ISSUE_NUMBER:
        return f"--issue must be an integer from 1 to {MAX_ISSUE_NUMBER}"
    if args.status is not None and args.status not in STATUS_WORDS:
        if args.status in REFUSED_STATUS_WORDS:
            return (
                "setup sets only Backlog, Research, Spec, Plan, Debug or Ready; "
                "the watcher and the coordinator move the others"
            )
        return f"--status must be one of {', '.join(STATUS_WORDS)}"
    if args.level is not None and args.level not in LEVEL_WORDS:
        return f"--level must be one of {', '.join(LEVEL_WORDS)}"
    if args.status == "ready" and args.level == "none":
        return "a Ready issue with no Pipeline never starts"
    if not 1 <= args.membership_reads <= 3:
        return "--membership-reads must be 1, 2 or 3"
    if not 0 <= args.membership_wait_s <= MAX_WAIT_S:
        return f"--membership-wait-s must be from 0 to {MAX_WAIT_S}"
    if args.assignee is not None and not _LOGIN.fullmatch(args.assignee):
        return "--assignee must be a GitHub login"
    if args.assignee is not None and args.no_assign:
        return "--assignee and --no-assign cannot be used together"
    if args.complexity is not None and args.complexity not in COMPLEXITY_WORDS:
        return f"--complexity must be one of {', '.join(COMPLEXITY_WORDS)}"
    if args.priority is not None and args.priority not in PRIORITY_WORDS:
        return f"--priority must be one of {', '.join(PRIORITY_WORDS)}"
    if args.iteration not in (None, "current"):
        return "--iteration must be current"
    if args.read_status:
        writers = (
            ("--status", args.status is not None),
            ("--level", args.level is not None),
            ("--assignee", args.assignee is not None),
            ("--no-assign", args.no_assign),
            ("--no-label", args.no_label),
            ("--complexity", args.complexity is not None),
            ("--priority", args.priority is not None),
            ("--iteration", args.iteration is not None),
            ("--out", args.out is not None),
        )
        used = [name for name, given in writers if given]
        if used:
            return f"--read-status is read-only and cannot be combined with {used[0]}"
    return None


class Settings(NamedTuple):
    """What the watcher's settings files say about this repository."""

    trigger_label: str
    defaults_project: str | None  # the defaults file's Project for this repository
    config_project: str | None  # the generated watcher config's Project, if any
    config_found: bool  # a watcher config names this repository


class Issue(NamedTuple):
    """The three facts read from the issue; no title, body or comment is read."""

    state: str
    assignees: tuple[str, ...]
    labels: tuple[str, ...]


def _loads(text: str) -> object | None:
    """Parse JSON; None for text that is not JSON or is nested too deeply."""
    try:
        return json.loads(text)
    except (ValueError, RecursionError):
        return None


def _read_json_object(path: Path) -> dict | None:
    """A regular file of at most 64 KiB holding a JSON object, else None; never raises."""
    try:
        if not path.is_file() or path.stat().st_size > MAX_CONFIG_BYTES:
            return None
        data = _loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _valid_name(value: object) -> bool:
    """A short single-line name with no comma, no control character, no leading dash."""
    return (
        isinstance(value, str)
        and 0 < len(value) <= NAME_MAX
        and not value.startswith("-")
        and "," not in value
        and not _CONTROL.search(value)
    )


def load_watcher_settings(config_dir: Path, repo: str) -> Settings:
    """Read the defaults file and the per-repository watcher configs; never raises.

    A file that is missing, too big, not a regular file or not a JSON object is
    ignored and the built-in values are used. The trigger label is the per-repository
    config's ``labels.trigger``, else the defaults file's ``trigger_label``, else the
    built-in label.
    """
    trigger = BUILTIN_TRIGGER_LABEL
    defaults_project = None
    defaults = _read_json_object(config_dir / DEFAULTS_FILE)
    if defaults:
        if _valid_name(defaults.get("trigger_label")):
            trigger = defaults["trigger_label"]
        projects = defaults.get("projects")
        pairs = projects.items() if isinstance(projects, dict) else ()
        wanted = repo.casefold()  # GitHub names ignore letter case
        mapped = next((v for k, v in pairs if k.casefold() == wanted), None)
        if isinstance(mapped, str) and _PROJECT_ID.fullmatch(mapped):
            defaults_project = mapped
    config_project = None
    found = False
    try:
        files = sorted((config_dir / CONFIG_SUBDIR).glob("*.json"))[:MAX_CONFIG_FILES]
    except OSError:
        files = []
    for path in files:
        data = _read_json_object(path)
        named = data.get("repo") if data else None
        if not isinstance(named, str) or named.casefold() != repo.casefold():
            continue
        found = True
        project_id = data.get("project_id")
        if isinstance(project_id, str) and _PROJECT_ID.fullmatch(project_id):
            config_project = project_id
        labels = data.get("labels")
        if isinstance(labels, dict) and _valid_name(labels.get("trigger")):
            trigger = labels["trigger"]
        break
    return Settings(trigger, defaults_project, config_project, found)


def read_issue(ctx: Context) -> Issue | None:
    """The issue's state, assignee logins and label names, or None when unreadable."""
    rc, out, _ = ctx.run(
        ["gh", "issue", "view", str(ctx.issue), "--repo", ctx.repo]
        + ["--json", "state,assignees,labels"]
    )
    if rc != 0:
        return None
    data = _loads(out)
    if not isinstance(data, dict):
        return None
    state, assignees, labels = (data.get(k) for k in ("state", "assignees", "labels"))
    if not (
        isinstance(state, str)
        and isinstance(assignees, list)
        and isinstance(labels, list)
    ):
        return None
    return Issue(
        state.upper(),
        tuple(
            a["login"]
            for a in assignees
            if isinstance(a, dict) and isinstance(a.get("login"), str)
        ),
        tuple(
            b["name"]
            for b in labels
            if isinstance(b, dict) and isinstance(b.get("name"), str)
        ),
    )


def read_login(ctx: Context) -> str | None:
    """The login the ``gh`` token runs as, or None."""
    rc, out, _ = ctx.run(["gh", "api", "user", "--jq", ".login"])
    login = out.strip()
    return login if rc == 0 and _LOGIN.fullmatch(login) else None


def may_push(ctx: Context, login: str) -> bool:
    """True when ``login`` is a collaborator with push permission: the one read."""
    rc, out, _ = ctx.run(
        [
            "gh",
            "api",
            "--method",
            "GET",
            f"repos/{ctx.repo}/collaborators/{login}/permission",
        ]
        + ["--jq", ".permission"]
    )
    return rc == 0 and out.strip() in PUSH_PERMISSIONS


def read_approval(ctx: Context) -> str:
    """``yes``, ``no`` or ``unreadable``: the one read of the approval field."""
    rc, out, _ = ctx.run(
        ["gh", "api", "--method", "GET", f"repos/{ctx.repo}/issues/{ctx.issue}"]
        + ["--jq", APPROVAL_JQ]
    )
    if rc != 0:
        return "unreadable"
    data = _loads(out)
    approved = data.get("approved") if isinstance(data, dict) else None
    if not isinstance(approved, bool):
        return "unreadable"
    return "yes" if approved else "no"


def label_state(ctx: Context, name: str) -> str:
    """``present``, ``missing`` or ``failed``: reads the repository's labels, never creates."""
    rc, out, _ = ctx.run(
        ["gh", "label", "list", "--repo", ctx.repo, "--json", "name"]
        + ["--limit", str(LABEL_LIMIT)]
    )
    if rc != 0:
        return "failed"
    rows = _loads(out)
    if not isinstance(rows, list) or len(rows) >= LABEL_LIMIT:
        return "failed"  # a full list may hide the label
    if not all(isinstance(r, dict) and isinstance(r.get("name"), str) for r in rows):
        return "failed"
    wanted = name.casefold()
    return "present" if any(r["name"].casefold() == wanted for r in rows) else "missing"


def denied(report: Report, stderr: str) -> str:
    """The reason for a refused write; adds the scope ``fix:`` line when it applies."""
    report.fix(scope_fix(stderr))
    line = first_error_line(stderr)
    return f"write denied ({line})" if line else "write denied"


def mark_closed(ctx: Context, report: Report, label: str) -> None:
    """A closed issue gets no write: every requested item says so."""
    subjects = {}
    if not ctx.no_assign:
        subjects["assignee"] = "assignee"
    if not ctx.no_label:
        subjects["label"] = _label_subject(label)
    if ctx.status:
        subjects["Status"] = f"Status {ctx.status}"
    if ctx.level:
        subjects["Pipeline"] = f"Pipeline {ctx.level}"
    for name, value in _wanted_fields(ctx):
        subjects[name] = f"field {name} {value}"
    if ctx.priority:
        subjects["Project Priority"] = f"Project Priority {ctx.priority}"
    if ctx.iteration:
        subjects["Iteration"] = ITERATION_SUBJECT
    for item, subject in subjects.items():
        report.not_set(item, subject, "issue is closed")


def _label_subject(name: str) -> str:
    """Only a name that is safe to print appears in a line."""
    return f"label {name}" if _LABEL_NAME.fullmatch(name) else "label"


def sync_issue_side(
    ctx: Context, report: Report, issue: Issue, login: str | None, label: str
) -> None:
    """Assign the running login (or the one ``--assignee`` login) and apply the trigger
    label; read both back once. ``--no-assign`` and ``--no-label`` skip their item."""
    subject = _label_subject(label)
    added_assignee = added_label = False
    target = ctx.assignee or login
    have = {a.casefold() for a in issue.assignees}
    if ctx.no_assign:
        pass
    elif target is None:
        report.not_set("assignee", "assignee", "lookup failed")
    elif (have == {target.casefold()}) if ctx.assignee else (target.casefold() in have):
        report.already("assignee", f"assignee @{target}")
    elif ctx.assignee and not may_push(ctx, target):
        report.not_set("assignee", "assignee", "assignee_refused")
    else:
        argv = ["gh", "issue", "edit", str(ctx.issue), "--repo", ctx.repo]
        argv += ["--add-assignee", target if ctx.assignee else "@me"]
        others = [a for a in issue.assignees if a.casefold() != target.casefold()]
        if ctx.assignee and others:
            argv += ["--remove-assignee", ",".join(others)]
        rc, _, err = ctx.run(argv)
        if rc == 0:
            added_assignee = True
        else:
            report.not_set("assignee", "assignee", denied(report, err))
    if ctx.no_label:
        pass
    elif not _LABEL_NAME.fullmatch(label):
        report.not_set("label", subject, "label name not allowed")
    elif label.casefold() in (name.casefold() for name in issue.labels):
        report.already("label", subject)
    else:
        state = label_state(ctx, label)
        if state == "failed":
            report.not_set("label", subject, "lookup failed")
        elif state == "missing":
            report.not_set("label", subject, "label missing in repo")
        else:
            rc, _, err = ctx.run(
                ["gh", "issue", "edit", str(ctx.issue), "--repo", ctx.repo]
                + ["--add-label", label]
            )
            if rc == 0:
                added_label = True
            else:
                report.not_set("label", subject, denied(report, err))
    if not (added_assignee or added_label):
        return
    after = read_issue(ctx)
    if added_assignee and target is not None:
        now = {a.casefold() for a in after.assignees} if after else set()
        if after is None:
            report.not_set("assignee", "assignee", "lookup failed")
        elif (
            (now == {target.casefold()}) if ctx.assignee else (target.casefold() in now)
        ):
            report.prepared("assignee", f"assignee @{target}")
        else:
            report.not_set("assignee", "assignee", "not applied after write")
    if added_label:
        if after is None:
            report.not_set("label", subject, "lookup failed")
        elif label.casefold() in (name.casefold() for name in after.labels):
            report.prepared("label", subject)
        else:
            report.not_set("label", subject, "not applied after write")


def _wanted_fields(ctx: Context) -> list[tuple[str, str]]:
    """The requested issue fields as ``(field name, option name)``, Complexity first."""
    pairs = (("Complexity", ctx.complexity), ("Priority", ctx.priority))
    return [(name, value) for name, value in pairs if value]


def _get_list(ctx: Context, path: str, wrapper: str) -> list | None:
    """GET ``path``: a JSON list, or an object holding the list under ``wrapper``; else None."""
    rc, out, _ = ctx.run(["gh", "api", "--method", "GET", path])
    data = _loads(out) if rc == 0 else None
    if isinstance(data, dict):
        data = data.get(wrapper)
    return data if isinstance(data, list) else None


def read_org_fields(ctx: Context) -> dict[str, tuple[object, list[str]]] | None:
    """The organization's issue fields as ``{lowercase name: (id, option names)}``, or None.

    The one allowed ``orgs/`` read (``refs/create.md``). Assumed shape, not pinned by
    ``refs/create.md`` or ``refs/labels.md``: a list of fields (or an object holding one
    under ``fields``), each with an ``id``, a ``name`` and ``options`` that each have a
    ``name``; the watcher's ``repo_init.py`` reads the same endpoint the same way.
    """
    owner = ctx.repo.split("/")[0]
    rows = _get_list(ctx, f"orgs/{owner}/issue-fields", "fields")
    if rows is None:
        return None
    fields: dict[str, tuple[object, list[str]]] = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("name"), str):
            continue
        field_id = row.get("id")
        if isinstance(field_id, bool) or not isinstance(field_id, (int, str)):
            continue
        options = [
            o["name"]
            for o in row.get("options") or []
            if isinstance(o, dict) and isinstance(o.get("name"), str)
        ]
        fields.setdefault(row["name"].casefold(), (field_id, options))
    return fields


def read_field_values(ctx: Context) -> dict[str, str] | None:
    """The issue's single-select values as ``{field id: lowercase option name}``, or None.

    Assumed shape, from the read-back rule of ``refs/labels.md``: a list of rows (or an
    object holding one under ``issue_field_values``), each with an ``issue_field_id``
    and a ``single_select_option`` that has a ``name``. The row's numeric ``value`` is an
    option id and is never compared with an option name.
    """
    rows = _get_list(
        ctx,
        f"repos/{ctx.repo}/issues/{ctx.issue}/issue-field-values",
        "issue_field_values",
    )
    if rows is None:
        return None
    seen: dict[str, str] = {}
    for row in rows:
        option = row.get("single_select_option") if isinstance(row, dict) else None
        name = option.get("name") if isinstance(option, dict) else None
        if isinstance(name, str) and row.get("issue_field_id") is not None:
            seen[str(row["issue_field_id"])] = name.casefold()
    return seen


def post_field_values(
    ctx: Context, report: Report, pending: list[tuple[object, str]]
) -> str | None:
    """One POST for all ``(field id, option name)`` pairs; None when accepted, else the reason.

    A POST adds values; a PUT would replace every value on the issue, so it is never used.
    The body goes in a private temporary file (``--input``) because the runner has no stdin.
    """
    body = {"issue_field_values": [{"field_id": i, "value": v} for i, v in pending]}
    try:
        with tempfile.TemporaryDirectory(prefix="issue-prepare-") as folder:
            path = Path(folder) / "issue-field-values.json"
            path.write_text(json.dumps(body), encoding="utf-8")
            rc, _, err = ctx.run(
                ["gh", "api", "--method", "POST"]
                + [f"repos/{ctx.repo}/issues/{ctx.issue}/issue-field-values"]
                + ["--input", str(path)]
            )
    except OSError:
        return "write denied (request file not written)"
    return None if rc == 0 else denied(report, err)


def _option_name(options: list[str], folded: str | None) -> str | None:
    """The option name whose lowercase form is ``folded``; ``folded`` itself when none matches."""
    if folded is None:
        return None
    return next((o for o in options if o.casefold() == folded), folded)


def sync_fields(ctx: Context, report: Report) -> None:
    """Set the requested Complexity and Priority issue fields and read them back.

    Reads the organization's fields once and the issue's values once, writes only the
    values that differ in one POST, then reads the values back and compares option
    names. A field or option the organization lacks is reported, never created. The
    Priority value found or read back goes to ``report.priority_seen["field"]``. A
    failed read is ``lookup failed``, posts nothing and sets
    ``report.priority_seen["field_unread"]`` for the Priority field.
    """
    fields = read_org_fields(ctx)
    pending: list[tuple[str, str, object, str]] = []  # name, subject, field id, option
    current: dict[str, str] | None = None
    values_read = False  # the issue's values are read once, and only when needed
    priority_options: list[str] = []
    for name, value in _wanted_fields(ctx):
        subject = f"field {name} {value}"
        if fields is None:
            report.not_set(name, subject, "lookup failed")
            if name == "Priority":
                report.priority_seen["field_unread"] = True
            continue
        found = fields.get(name.casefold())
        if found is None:
            report.not_set(name, subject, "field not found in org")
            continue
        field_id, options = found
        option = next((o for o in options if o.casefold() == value.casefold()), None)
        if not values_read and (name == "Priority" or option is not None):
            current, values_read = read_field_values(ctx), True
        if name == "Priority":
            # the existing value is saved before the requested option is judged, so the
            # check shows what the issue holds even when the option is missing
            priority_options = options
            if current is None:
                report.priority_seen["field_unread"] = True
            else:
                report.priority_seen["field"] = _option_name(
                    options, current.get(str(field_id))
                )
        if option is None:
            report.not_set(name, subject, "option not found")
            continue
        if current is None:  # a failed read is not an unset field: post nothing
            report.not_set(name, subject, "lookup failed")
            continue
        if current.get(str(field_id)) == option.casefold():
            report.already(name, subject)
        else:
            pending.append((name, subject, field_id, option))
    if not pending:
        return
    failure = post_field_values(ctx, report, [(i, o) for _, _, i, o in pending])
    if failure is not None:
        for name, subject, _, _ in pending:
            report.not_set(name, subject, failure)
        return
    after = read_field_values(ctx)
    if after is None and any(name == "Priority" for name, _, _, _ in pending):
        report.priority_seen["field_unread"] = True
    for name, subject, field_id, option in pending:
        if name == "Priority" and after is not None:
            report.priority_seen["field"] = _option_name(
                priority_options, after.get(str(field_id))
            )
        if after is not None and after.get(str(field_id)) == option.casefold():
            report.prepared(name, subject)
        else:  # a failed or unreadable read-back does not prove success (refs/labels.md)
            report.not_set(name, subject, "not applied after write")


class ProjectField(NamedTuple):
    """A single-select Project field: its id and its option ids by option name."""

    field_id: str
    options: dict[str, str]


class Iteration(NamedTuple):
    """One iteration of the Project's Iteration field: it covers ``days`` days from ``start``."""

    iteration_id: str
    title: str
    start: date
    days: int


class IterationField(NamedTuple):
    """The Project's Iteration field: its id and its active iterations."""

    field_id: str
    iterations: tuple[Iteration, ...]


class Item(NamedTuple):
    """The issue's one live Project item with the fields setup may set."""

    item_id: str
    status: str | None
    pipeline: str | None
    status_field: ProjectField | None
    pipeline_field: ProjectField | None
    iteration_id: str | None = None
    iteration_field: IterationField | None = None
    priority: str | None = None
    priority_field: ProjectField | None = None


def _graphql(
    ctx: Context,
    query: str,
    number: int | None = None,
    after: str | None = None,
) -> tuple[int, str, str]:
    """One read-only GraphQL call as an argument list.

    The repository comes only from ``ctx``. The issue number goes as a typed ``-F``
    variable, as the watcher's own query does.
    """
    owner, name = ctx.repo.split("/")
    argv = ["gh", "api", "graphql", "-f", f"query={query}"]
    argv += ["-f", f"owner={owner}", "-f", f"name={name}"]
    if number is not None:
        argv += ["-F", f"number={number}"]
    if after is not None:
        argv += ["-f", f"after={after}"]
    return ctx.run(argv)


def resolve_project(ctx: Context, settings: Settings) -> tuple[str | None, str | None]:
    """The Project id the watcher would use, or ``(None, reason)``.

    One Project: use it. Several: the defaults file's entry when it is one of them.
    A watcher config naming another Project is a mismatch: the watcher would never
    see an item on this one.
    """
    rc, out, _ = _graphql(ctx, PROJECTS_QUERY)
    data = _loads(out) if rc == 0 else None
    try:
        if data.get("errors"):
            return None, "lookup failed"
        connection = data["data"]["repository"]["projectsV2"]
        ids = [n["id"] for n in connection["nodes"]]
        more = connection.get("pageInfo", {}).get("hasNextPage")
    except (KeyError, TypeError, AttributeError):
        return None, "lookup failed"
    if more or not all(isinstance(i, str) and _PROJECT_ID.fullmatch(i) for i in ids):
        return None, "lookup failed"  # more than 100 Projects is a failed read
    project = None
    if not ids:
        code = "no_project"
    elif len(ids) == 1:
        project, code = ids[0], ""
    elif settings.defaults_project in ids:
        project, code = settings.defaults_project, ""
    else:
        code = "project_ambiguous"
    if project and settings.config_project and settings.config_project != project:
        project, code = None, "project_mismatch"
    if project is None:
        return None, f"project not resolved ({code})"
    return project, None


def read_project_items(ctx: Context, max_pages: int = PAGE_CAP) -> list[dict] | None:
    """The issue's Project items, up to ``max_pages`` pages of 100; None when unreadable."""
    nodes: list[dict] = []
    after: str | None = None
    for _ in range(max_pages):
        rc, out, _ = _graphql(ctx, ITEMS_QUERY, ctx.issue, after)
        data = _loads(out) if rc == 0 else None
        try:
            if data.get("errors"):
                return None
            page = data["data"]["repository"]["issue"]["projectItems"]
            nodes += [n for n in page["nodes"] if isinstance(n, dict)]
            info = page["pageInfo"]
            if not info["hasNextPage"]:
                return nodes
            after = info["endCursor"]
        except (KeyError, TypeError, AttributeError):
            return None
        if not isinstance(after, str) or not _CURSOR.fullmatch(after):
            return None
    return None  # more pages than the cap: unknown, so no write


def _field(raw: object) -> ProjectField | None:
    if not isinstance(raw, dict) or not _node_id(raw.get("id")):
        return None
    options = {
        o["name"]: o["id"]
        for o in raw.get("options") or []
        if isinstance(o, dict)
        and isinstance(o.get("name"), str)
        and _node_id(o.get("id"))
    }
    return ProjectField(raw["id"], options)


def _node_id(value: object) -> bool:
    return isinstance(value, str) and bool(_NODE_ID.fullmatch(value))


def _iteration_field(raw: object) -> IterationField | None:
    """The Iteration field and its iterations; an iteration with a bad id, date or length is left out."""
    if not isinstance(raw, dict) or not _node_id(raw.get("id")):
        return None
    config = raw.get("configuration")
    rows = config.get("iterations") if isinstance(config, dict) else None
    found = []
    for row in rows if isinstance(rows, list) else []:
        try:
            start = date.fromisoformat(row["startDate"])
            days = row["duration"]
            title = row["title"]
            ident = row["id"]
        except (KeyError, TypeError, ValueError):
            continue
        if (
            _node_id(ident)
            and isinstance(title, str)
            and isinstance(days, int)
            and not isinstance(days, bool)
            and days > 0
        ):
            found.append(Iteration(ident, title, start, days))
    return IterationField(raw["id"], tuple(found))


def _value(raw: object) -> str | None:
    name = raw.get("name") if isinstance(raw, dict) else None
    return name if isinstance(name, str) else None


def select_live(nodes: list[dict], project_id: str) -> tuple[Item | None, str | None]:
    """The one non-archived item on ``project_id``, or ``(None, reason)``."""
    live = [
        n
        for n in nodes
        if not n.get("isArchived") and (n.get("project") or {}).get("id") == project_id
    ]
    if not live:
        return None, "issue is not in the Project"
    if len(live) > 1:
        return None, "more than one live item"
    node = live[0]
    project = node.get("project") or {}
    if not _node_id(node.get("id")):
        return None, "lookup failed"
    current = node.get("iteration")
    current = current.get("iterationId") if isinstance(current, dict) else None
    return (
        Item(
            node["id"],
            _value(node.get("status")),
            _value(node.get("pipeline")),
            _field(project.get("statusField")),
            _field(project.get("pipelineField")),
            current if _node_id(current) else None,
            _iteration_field(project.get("iterationField")),
            _value(node.get("priority")),
            _field(project.get("priorityField")),
        ),
        None,
    )


def locate_item(ctx: Context, project_id: str) -> tuple[Item | None, str | None]:
    """Find the live item, re-reading up to ``--membership-reads`` times.

    A new issue may not be on the Project yet; only that case waits and reads again.
    """
    for attempt in range(ctx.membership_reads):
        nodes = read_project_items(ctx)
        if nodes is None:
            return None, "lookup failed"
        item, reason = select_live(nodes, project_id)
        if reason != "issue is not in the Project":
            return item, reason
        if attempt + 1 < ctx.membership_reads:
            ctx.sleep(ctx.membership_wait_s)
    return None, "issue is not in the Project"


def move(
    ctx: Context,
    report: Report,
    project_id: str,
    item_id: str,
    field_id: str,
    option_id: str,
    iteration: bool = False,
) -> str | None:
    """Send the one Project-field mutation; None when accepted, else the reason.

    ``iteration`` sends ``option_id`` as an iteration id (``ITERATION_MUTATION``)."""
    query, key = (
        (ITERATION_MUTATION, "iterationId")
        if iteration
        else (MOVE_MUTATION, "optionId")
    )
    rc, out, err = ctx.run(
        ["gh", "api", "graphql", "-f", f"query={query}"]
        + ["-f", f"projectId={project_id}", "-f", f"itemId={item_id}"]
        + ["-f", f"fieldId={field_id}", "-f", f"{key}={option_id}"]
    )
    data = _loads(out) if rc == 0 else None
    if isinstance(data, dict) and not data.get("errors"):
        return None
    return denied(report, err)


def read_live(ctx: Context, project_id: str, max_pages: int = PAGE_CAP) -> Item | None:
    """The one live Project item of the issue, or None when it cannot be read."""
    nodes = read_project_items(ctx, max_pages)
    return select_live(nodes, project_id)[0] if nodes is not None else None


def sync_iteration(ctx: Context, report: Report, project_id: str, item: Item) -> None:
    """Set the Project Iteration to the iteration whose dates include today, read it back.

    An iteration covers today when ``start <= today < start + duration days``; today is
    ``ctx.today`` or the current UTC date. No iteration, or more than one, covering
    today writes nothing. The current value is replaced: the flag asks for "current".
    """
    field = item.iteration_field
    if field is None:
        report.not_set("Iteration", ITERATION_SUBJECT, "field or option not found")
        return
    today = ctx.today or datetime.now(timezone.utc).date()
    covering = [
        i
        for i in field.iterations
        if i.start <= today < i.start + timedelta(days=i.days)
    ]
    if len(covering) != 1:
        report.not_set(
            "Iteration",
            ITERATION_SUBJECT,
            "no iteration covers today"
            if not covering
            else "more than one iteration covers today",
        )
        return
    chosen = covering[0]
    shown = _SHOWN.fullmatch(chosen.title)
    subject = f"{ITERATION_SUBJECT} ({chosen.title})" if shown else ITERATION_SUBJECT
    if item.iteration_id == chosen.iteration_id:
        report.already("Iteration", subject)
        return
    failure = move(
        ctx, report, project_id, item.item_id, field.field_id, chosen.iteration_id, True
    )
    after = read_live(ctx, project_id) if failure is None else None
    if failure is not None:
        report.not_set("Iteration", ITERATION_SUBJECT, failure)
    elif after is None:
        report.not_set("Iteration", ITERATION_SUBJECT, "lookup failed")
    elif after.iteration_id == chosen.iteration_id:
        report.prepared("Iteration", subject)
    else:
        report.not_set("Iteration", ITERATION_SUBJECT, "not applied after write")


_CONFIRMED_ABSENT = (
    "project not resolved (no_project)",
    "issue is not in the Project",
)
"""The ``resolve_project`` and ``locate_item`` reasons that confirm there is nothing to check."""


def _project_unread(report: Report, reason: str | None) -> None:
    """Remember that the Project Priority was not checked, so the check never says ``agree``.

    Only a confirmed absence leaves the Project as ``n/a``: no Project at all, or an issue
    that is on none after every membership read. Every other result (a failed read, more
    than one Project the helper cannot choose between, a Project other than the
    watcher's, or more than one live item) leaves the Project Priority unchecked.
    """
    if reason not in _CONFIRMED_ABSENT:
        report.priority_seen["project_unread"] = True


def sync_project_priority(ctx: Context, report: Report, settings: Settings) -> None:
    """Set the Project's Priority field on the issue's live item to ``--priority``; read it back.

    The Project, the item, the field and the option must already exist: a missing one is
    a ``not set:`` line and nothing is created. Only the Priority field is written (the
    one single-select mutation); Status, Pipeline and Iteration are never touched here.
    The value found or read back goes to ``report.priority_seen["project"]``.
    """
    value = ctx.priority or ""
    subject = f"Project Priority {value}"
    project_id, reason = resolve_project(ctx, settings)
    if project_id is None:
        _project_unread(report, reason)
        report.not_set("Project Priority", subject, reason or "lookup failed")
        return
    report.project_id = project_id
    item, reason = locate_item(ctx, project_id)
    if item is None:
        _project_unread(report, reason)
        report.not_set("Project Priority", subject, reason or "lookup failed")
        return
    field = item.priority_field
    if field is None:
        report.not_set("Project Priority", subject, "field not found")
        return
    report.priority_seen["project"] = item.priority
    option_id = next(
        (i for name, i in field.options.items() if name.casefold() == value.casefold()),
        None,
    )
    if option_id is None:
        report.not_set("Project Priority", subject, "option not found")
        return
    if item.priority is not None and item.priority.casefold() == value.casefold():
        report.already("Project Priority", subject)
        return
    failure = move(ctx, report, project_id, item.item_id, field.field_id, option_id)
    if failure is not None:
        report.not_set("Project Priority", subject, failure)
        return
    after = read_live(ctx, project_id)
    if after is None:
        _project_unread(report, "lookup failed")
        report.not_set("Project Priority", subject, "lookup failed")
        return
    report.priority_seen["project"] = after.priority
    if after.priority is not None and after.priority.casefold() == value.casefold():
        report.prepared("Project Priority", subject)
    else:
        report.not_set("Project Priority", subject, "not applied after write")


def priority_check(ctx: Context, report: Report, issue: Issue) -> None:
    """One ``Priority check`` row: do the issue field, the Project field, the labels and
    the level passed in (the body line) say the same level?

    The labels are those of the issue as read at the start (no new call); a label counts
    when its name is ``priority`` followed by a separator and a level word. Labels are
    only compared, never written or removed. ``project n/a`` means the issue is not on a
    Project or the Project has no Priority field. The row is ``prepared`` (agree) when
    the field is set and every place that has a value equals the level, else ``not set``
    with the places that differ (an unset field counts as a place that differs).
    """
    want = (ctx.priority or "").casefold()
    seen = report.priority_seen
    field_unread = bool(seen.get("field_unread"))
    field = "unread" if field_unread else seen.get("field")
    unread = bool(seen.get("project_unread"))
    project = (
        "unread" if unread else seen.get("project") if "project" in seen else "n/a"
    )
    levels = sorted(
        {
            m.group(1).casefold()
            for n in issue.labels
            if (m := _PRIORITY_LABEL.fullmatch(n))
        }
    )
    shown = (
        f"field {field or 'unset'} | project {project or 'unset'} | "
        f"labels {','.join(levels) or 'none'} | body {ctx.priority}"
    )
    places = []
    if not field_unread and (field is None or field.casefold() != want):
        places.append("field")
    if (
        not unread
        and project != "n/a"
        and (project is None or project.casefold() != want)
    ):
        places.append("project")
    if any(level != want for level in levels):
        places.append("labels")
    if places or unread or field_unread:
        reasons = [f"mismatch ({', '.join(places)})"] if places else []
        if field_unread:
            reasons.append("unchecked (field not checked)")
        if unread:
            reasons.append("unchecked (project not checked)")
        report.not_set("Priority check", f"priority check: {shown}", "; ".join(reasons))
    else:
        report.prepared("Priority check", f"priority check: {shown}: agree")


def sync_project(ctx: Context, report: Report, settings: Settings) -> None:
    """Set the requested Pipeline, then Status, then the Iteration, on the issue's live item.

    Pipeline is written first and Status last, so the issue is never left at an acting
    Status with a wrong level: Status is written only when a requested Pipeline is
    already in place or reads back as applied, and a Pipeline that is refused, missing
    or not applied holds Status back (``Pipeline not set``). A refused write does not
    stop the assignee or the label. Nothing is written for Pipeline or Status on an
    approved issue or when the approval could not be read; the Iteration does not
    depend on the approval.
    """

    def refuse(reason: str, with_iteration: bool = True) -> None:
        for name, value in (("Pipeline", ctx.level), ("Status", ctx.status)):
            if value:
                report.not_set(name, f"{name} {value}", reason)
        if ctx.iteration and with_iteration:
            report.not_set("Iteration", ITERATION_SUBJECT, reason)

    if (ctx.level or ctx.status) and report.approval != "no":
        refuse(
            "issue is already approved"
            if report.approval == "yes"
            else "approval unreadable",
            with_iteration=False,
        )
        if not ctx.iteration:
            return
        ctx = ctx._replace(status=None, level=None)
    project_id, reason = resolve_project(ctx, settings)
    if not settings.config_found:
        report.note("watcher config: not found")
    item = None
    if project_id is not None:
        report.project_id = project_id
        item, reason = locate_item(ctx, project_id)
    if project_id is None or item is None:
        refuse(reason or "lookup failed")
        return
    if ctx.status == "Ready" and ctx.level is None and item.pipeline in (None, "None"):
        report.note("Ready with no Pipeline never starts")
    if ctx.iteration:
        sync_iteration(ctx, report, project_id, item)
    written: list[tuple[str, str]] = []
    pipeline_ok = True  # False once a requested Pipeline is refused or missing
    pipeline_written = False
    pipeline_seen: Item | None = (
        None  # the read taken before Status, when one was needed
    )

    def pipeline_in_place() -> bool:
        """Status may be written: no requested Pipeline failed, and a Pipeline this run
        wrote reads back as applied. The read is one page (the issue's own items fit in
        one), and a failed read holds Status back; its result also serves the read-back
        below, so the verification costs at most one call."""
        nonlocal pipeline_seen
        if not pipeline_ok:
            return False
        if not pipeline_written:
            return True
        pipeline_seen = read_live(ctx, project_id, max_pages=1)
        return pipeline_seen is not None and pipeline_seen.pipeline == ctx.level

    for name, value, field, current in (
        ("Pipeline", ctx.level, item.pipeline_field, item.pipeline),
        ("Status", ctx.status, item.status_field, item.status),
    ):
        if not value:
            continue
        subject = f"{name} {value}"
        if field is None or value not in field.options:
            report.not_set(name, subject, "field or option not found")
            pipeline_ok = pipeline_ok and name != "Pipeline"
        elif current == value:
            report.already(name, subject)
        elif name == "Status" and current not in (None, "Backlog"):
            shown = current if _SHOWN.fullmatch(current or "") else "set"
            report.not_set(name, subject, f"current Status is {shown}")
        elif name == "Status" and not pipeline_in_place():
            report.not_set(name, subject, "Pipeline not set")
        else:
            failure = move(
                ctx,
                report,
                project_id,
                item.item_id,
                field.field_id,
                field.options[value],
            )
            if failure is None:
                written.append((name, value))
                pipeline_written = pipeline_written or name == "Pipeline"
            else:
                report.not_set(name, subject, failure)
                pipeline_ok = pipeline_ok and name != "Pipeline"
    if not written:
        return
    # A Pipeline the read before Status already checked is not read again, so a budget
    # spent on that read cannot turn a set Pipeline into "lookup failed".
    needs_read = any(n != "Pipeline" or pipeline_seen is None for n, _ in written)
    after = read_live(ctx, project_id) if needs_read else None
    for name, value in written:
        subject = f"{name} {value}"
        seen = after
        if name == "Pipeline" and pipeline_seen is not None:
            seen = pipeline_seen
        if seen is None:
            report.not_set(name, subject, "lookup failed")
        elif (seen.pipeline if name == "Pipeline" else seen.status) == value:
            report.prepared(name, subject)
            if value == LEVEL_WORDS["full-submit"]:
                report.note(
                    "Pipeline set to Full Submit: with Approved this is the push go "
                    "for this issue"
                )
        else:
            report.not_set(name, subject, "not applied after write")


def prepare(ctx: Context, report: Report) -> None:
    """Read the issue, assign and label it, then set Pipeline and Status.

    ``report.issue_read`` stays False when the issue cannot be read, and nothing is
    written then. A closed issue is read but gets no write. The approval and the
    Project are read only when a Status or Pipeline was requested.
    """
    settings = load_watcher_settings(ctx.config_dir, ctx.repo)
    issue = read_issue(ctx)
    if issue is None:
        return
    report.issue_read = True
    if issue.state != "OPEN":
        mark_closed(ctx, report, settings.trigger_label)
        return
    login = None if ctx.no_assign or ctx.assignee else read_login(ctx)
    if ctx.status or ctx.level:
        report.approval = read_approval(ctx)
    sync_issue_side(ctx, report, issue, login, settings.trigger_label)
    if ctx.complexity or ctx.priority:
        sync_fields(ctx, report)
    if ctx.priority:
        sync_project_priority(ctx, report, settings)
        priority_check(ctx, report, issue)
    if ctx.status or ctx.level or ctx.iteration:
        sync_project(ctx, report, settings)


READ_STATUS_WORDS = ("research", "spec", "plan")
"""The Project Status options the start rule reads; every other option reads as none."""


def read_status(ctx: Context) -> str:
    """The ``project-status:`` line for ``--read-status``; reads only, never writes.

    Uses the watcher settings, the Project resolution and the issue's Project items (the
    two read queries). A failed or unresolved read, an issue that is not on the Project
    and every Status option other than Research, Spec and Plan give the word ``none``.
    """
    settings = load_watcher_settings(ctx.config_dir, ctx.repo)
    project_id, reason = resolve_project(ctx, settings)
    if project_id is None:
        return f"project-status: none - {reason or 'lookup failed'}"
    nodes = read_project_items(ctx)
    if nodes is None:
        return "project-status: none - lookup failed"
    item, why = select_live(nodes, project_id)
    if item is None:
        return f"project-status: none - {why or 'lookup failed'}"
    name = item.status
    if name is None:
        return "project-status: none - no Status set"
    shown = name if _SHOWN.fullmatch(name) else "an option that cannot be shown"
    word = name.casefold() if name.casefold() in READ_STATUS_WORDS else "none"
    return f"project-status: {word} - option {shown}"


def write_out(path: str, report: Report, repo: str, issue: int) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    atomic_file.write_text(
        target, json.dumps(report.as_json(repo, issue), indent=2) + "\n"
    )


def main(
    argv: list[str] | None = None,
    runner: Runner | None = None,
    sleep: Callable[[float], None] = time.sleep,
    today: date | None = None,
) -> int:
    try:
        args = parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2
    problem = validate(args)
    if problem:
        print(f"error: {problem}", file=sys.stderr)
        return 2
    ctx = Context(
        repo=args.repo,
        issue=args.issue,
        status=STATUS_WORDS[args.status] if args.status else None,
        level=LEVEL_WORDS[args.level] if args.level else None,
        membership_reads=args.membership_reads,
        membership_wait_s=args.membership_wait_s,
        config_dir=Path(args.config_dir).expanduser(),
        run=runner or make_runner(),
        sleep=sleep,
        assignee=args.assignee,
        no_assign=args.no_assign,
        no_label=args.no_label,
        complexity=COMPLEXITY_WORDS[args.complexity] if args.complexity else None,
        priority=PRIORITY_WORDS[args.priority] if args.priority else None,
        iteration=args.iteration == "current",
        today=today,
    )
    if args.read_status:
        print(read_status(ctx))
        return 0
    report = Report()
    prepare(ctx, report)
    if args.out:
        # Before the print, so the note is listed and `prepare:` stays last.
        try:
            write_out(args.out, report, args.repo, args.issue)
        except OSError as err:
            report.note(f"--out was not written ({err.strerror or err}): {args.out}")
    for line in report.lines():
        print(line)
    return 0 if report.issue_read else 1


if __name__ == "__main__":
    sys.exit(main())
