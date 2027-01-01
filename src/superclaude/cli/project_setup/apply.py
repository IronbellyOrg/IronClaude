"""Turn findings into writes, digest them, perform them and read each one back.

Create only: no delete, unlink or overwrite. The one rename is "In Progress" to "In progress" on
a Project this command created that is still unlinked and empty. A Project of another owner is
never written to. This module decides no requirement and builds no ``gh`` argument list of its own.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone

from superclaude.cli.engine import atomic
from superclaude.cli.issue_watch import repo_init
from superclaude.cli.issue_watch.runner import Runner

from . import github
from .check import Findings, Paths, field_state
from .requirements import (
    PIPELINE_OPTIONS,
    PRIORITY_OPTIONS,
    STATUS_OPTIONS,
    State,
)

DEFAULT_PROGRESS = "In Progress"  # the name GitHub gives a new Project
WARNING = (
    "Warning: the trigger label and the Project link can switch the issue watcher on. On this or "
    "another computer the timer can then enable the repository and start its watcher process. "
    "An agent starts only for an approved issue."
)
_LABELS = {
    "bug": ("D73A4A", "Something is not working"),
    "enhancement": ("A2EEEF", "New feature or request"),
}
_FIELDS = (("P-3", "Pipeline", PIPELINE_OPTIONS), ("P-4", "Priority", PRIORITY_OPTIONS))
HOLD_WARNING = (
    "Warning: an approved issue could start with no worktree level, because an empty "
    "Pipeline counts as None and the watcher's checks before a start do not look at it."
)


class Refused(Exception):
    """Nothing was written."""


class WriteFailed(Exception):
    """A write failed or its result is uncertain; what was created is kept."""


@dataclass(frozen=True)
class Write:
    kind: str  # label, create_project, create_field, status_options or link
    target: str
    body: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True)
class Plan:
    repo: str
    project_id: str | None
    observed: dict[str, object]
    writes: tuple[Write, ...]
    stop: str = ""  # why no write at all may happen
    notes: tuple[str, ...] = ()

    @property
    def digest(self) -> str:
        data = {
            "repository": self.repo,
            "project": self.project_id,
            "observed": self.observed,
            "writes": [asdict(w) for w in self.writes],
        }
        text = json.dumps(data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _only_default_progress(findings: Findings) -> bool:
    """True when the Status field's one clash is GitHub's own "In Progress"."""
    found = findings.observed.field_named("Status")
    if not found:
        return False
    names = [str(o.get("name")) for o in found.get("options") or ()]
    fixed = [("In progress" if n == DEFAULT_PROGRESS else n) for n in names]
    state, _ = field_state(
        [{**found, "options": [{"name": n} for n in fixed]}], "Status", STATUS_OPTIONS
    )
    return DEFAULT_PROGRESS in names and state is not State.CONFLICT


def _field_write(name: str, wanted: tuple[str, ...]) -> Write:
    return Write("create_field", name, {"options": list(wanted)})


_STATUS_WRITE = Write(
    "status_options",
    "Status",
    {"wanted": list(STATUS_OPTIONS), "keep": "every existing option with its id"},
)
_LINK = Write("link", "Project", {})


def _label_write(name: str, color: str, text: str) -> Write:
    return Write("label", name, {"color": color, "description": text})


def plan(findings: Findings) -> Plan:
    obs = findings.observed
    state = findings.state
    project_id = obs.project["id"] if obs.project else None
    observed = {
        "fields": (obs.detail or {}).get("fields", []),
        "number": (obs.project or {}).get("number"),
        "linked": sorted(p["id"] for p in obs.linked),
    }
    if obs.stop:
        return Plan(obs.repo, project_id, observed, (), stop=obs.project_refusal)

    notes: list[str] = []
    writes: list[Write] = []
    trigger = obs.defaults.trigger_label.casefold()
    for rid, name in (("R-2", "bug"), ("R-3", "enhancement")):
        # A label that is also the trigger label is written only as the trigger label, below.
        if state(rid) is State.MISSING and name != trigger:
            writes.append(_label_write(name, *_LABELS[name]))

    tail: list[Write] = []  # trigger label, then the link, always last
    unusable = state("P-1") in (State.CONFLICT, State.UNREADABLE) or any(
        state(r) is State.UNREADABLE for r in ("P-2", "P-3", "P-4")
    )
    if obs.project is not None and not obs.project_linked:
        owner = (obs.project.get("owner") or {}).get("login") or obs.owner
        notes.append(
            f"Existing Project, not linked: {obs.project.get('title')} (number "
            f"{obs.project.get('number')}, owner {owner}, "
            f"{(obs.detail or {}).get('items', 'unknown')} items)."
        )
    held = ""
    if not obs.repo_id:
        held = "the repository could not be read"
    elif unusable:
        held = "no usable Project: " + (
            obs.project_refusal or "its fields were not read"
        )
    elif obs.foreign:
        notes.append(
            "The linked Project belongs to another owner: nothing is written to it. A person "
            "adds missing Status options and fields in that Project's web page."
        )
        if not (state("P-2") is State.PRESENT and state("P-3") is State.PRESENT):
            held = "its Status options or Pipeline field are not right"
    elif obs.project is None:
        writes.append(Write("create_project", obs.repo.split("/")[1], {}))
        writes += [_field_write(name, wanted) for _, name, wanted in _FIELDS]
        writes.append(_STATUS_WRITE)
        tail.append(_LINK)
    else:
        planned: set[str] = set()
        for rid, name, wanted in _FIELDS:
            if state(rid) is State.MISSING and obs.field_named(name) is None:
                writes.append(_field_write(name, wanted))
                planned.add(rid)
        status = state("P-2")
        fillable = status is State.MISSING or (
            status is State.CONFLICT and _only_default_progress(findings)
        )
        if obs.trusted and fillable:
            writes.append(_STATUS_WRITE)
            planned.add("P-2")
        ok = {
            r: state(r) is State.PRESENT or r in planned for r in ("P-2", "P-3", "P-4")
        }
        for rid in ("P-2", "P-3", "P-4"):
            if not ok[rid]:
                notes.append(
                    f"{rid}: fix by hand in the Project: {findings.rows[rid].detail}"
                )
        if not (ok["P-2"] and ok["P-3"]):
            held = "the Status options or the Pipeline field are not right"
        if not obs.project_linked:
            if ok["P-4"] and not held:
                tail.append(_LINK)
            else:
                notes.append("The Project is not linked until its fields are right.")
    if state("R-1") is State.MISSING:
        if held:
            notes.append(f"The trigger label is held back: {held}.")
        else:
            trigger = _label_write(
                obs.defaults.trigger_label,
                repo_init.LABEL_COLOR,
                repo_init.LABEL_DESCRIPTION,
            )
            tail.insert(0, trigger)
    elif held:
        notes.append(held)
    if held:
        notes.append(HOLD_WARNING)
    return Plan(
        obs.repo, project_id, observed, tuple(writes + tail), notes=tuple(notes)
    )


class _Run:
    def __init__(
        self,
        findings: Findings,
        runner: Runner,
        paths: Paths,
        say: Callable[[str], None],
    ) -> None:
        obs = findings.observed
        self.obs, self.runner, self.paths, self.say = obs, runner, paths, say
        self.project_id = obs.project["id"] if obs.project else ""
        self.number = obs.project["number"] if obs.project else 0
        self.owner = (obs.project or {}).get("owner", {}).get("login") or obs.owner
        self.folder = paths.state_dir(obs.repo)
        try:  # earlier runs' entries are kept
            earlier = json.loads((self.folder / "writes.json").read_text("utf-8"))
        except (OSError, ValueError):
            earlier = []
        self.record: list[dict] = earlier if isinstance(earlier, list) else []
        self.sent = False  # whether the current write reached GitHub

    def save(self, name: str, data: object) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        atomic.write_bytes(
            self.folder / name,
            (json.dumps(data, indent=2) + "\n").encode("utf-8"),
            mode=0o600,
            exact_mode=0o600,
        )

    def graphql(self, query: str, variables: dict[str, object]) -> dict | None:
        self.sent = True
        return github.write_graphql(self.runner, query, variables)

    def done(self, write: Write, ok: bool, found: bool, returned: str = "") -> None:
        """Record what the write answered and what the read after it found."""
        self.record.append(
            {
                "time": datetime.now(timezone.utc).isoformat(),
                "intent": write.kind,
                "target": write.target,
                "outcome": "ok" if ok else "failed",
                "returned_id": returned,
                "read_back": found,
            }
        )
        self.save("writes.json", self.record)
        if not (ok and found):
            raise WriteFailed(
                f"{write.kind} {write.target}: failed or not confirmed by reading back; "
                "run `check` before anything else"
            )
        self.say(f"done: {write.kind} {write.target}")

    def detail(self) -> dict:
        return github.project_detail(self.runner, self.owner, self.number)

    def fields(self) -> list[dict]:
        return self.detail()["fields"]

    def fields_right(self, *names: str) -> bool:
        wanted = {
            "Status": STATUS_OPTIONS,
            "Pipeline": PIPELINE_OPTIONS,
            "Priority": PRIORITY_OPTIONS,
        }
        have = self.fields()
        return all(field_state(have, n, wanted[n])[0] is State.PRESENT for n in names)

    def label(self, write: Write) -> None:
        trigger = self.obs.defaults.trigger_label
        if write.target == trigger:
            if self.project_id and not self.obs.foreign:
                if not self.fields_right("Status", "Pipeline"):
                    raise WriteFailed(
                        "Status or Pipeline did not read back; no trigger label"
                    )
        self.sent = True
        ok = (
            github.write(
                self.runner,
                github.label_create_argv(
                    self.obs.repo,
                    write.target,
                    write.body["color"],
                    write.body["description"],
                ),
            )
            is not None
        )
        found = write.target in github.label_names(self.runner, self.obs.repo)
        self.done(write, ok, found)

    def create_project(self, write: Write) -> None:
        reply = self.graphql(
            github.CREATE_PROJECT,
            {"ownerId": self.obs.owner_id, "title": write.target},
        )
        made = ((reply or {}).get("createProjectV2") or {}).get("projectV2") or {}
        if not made.get("id") or not isinstance(made.get("number"), int):
            # Read before stopping; the create is never repeated and no id is saved.
            try:
                seen = github.projects_titled(self.runner, self.obs.owner, write.target)
            except github.Unreadable:
                seen = []
            self.record.append(
                {
                    "time": datetime.now(timezone.utc).isoformat(),
                    "intent": write.kind,
                    "target": write.target,
                    "outcome": "uncertain",
                    "returned_id": "",
                    "read_back": bool(seen),
                }
            )
            self.save("writes.json", self.record)
            raise WriteFailed(
                "creating the Project is uncertain and no Project id was saved; it is not tried "
                f"again. If a Project titled {write.target} now exists, run `check --project N` "
                "with its number; it counts as an existing Project, so add its Status options by hand."
            )
        self.project_id, self.number = made["id"], made["number"]
        # Saved before the read-back, so a rerun can finish this Project.
        self.save(
            "project.json", {"project_id": self.project_id, "number": self.number}
        )
        found = github.projects_titled(self.runner, self.obs.owner, write.target)
        verified = [p.get("id") for p in found] == [self.project_id]
        self.done(write, True, verified, self.project_id)

    def create_field(self, write: Write) -> None:
        options = [
            {"name": n, "color": "GRAY", "description": ""}
            for n in write.body["options"]
        ]
        reply = self.graphql(
            github.CREATE_FIELD,
            {"projectId": self.project_id, "name": write.target, "options": options},
        )
        self.done(write, reply is not None, self.fields_right(write.target))

    def status_options(self, write: Write) -> None:
        detail = self.detail()
        found = next((f for f in detail["fields"] if f.get("name") == "Status"), None)
        if found is None or detail["items"] != 0:
            raise WriteFailed(
                "the new Project changed; its Status options were not touched"
            )
        options = [
            {
                "id": o["id"],
                "name": "In progress" if o["name"] == DEFAULT_PROGRESS else o["name"],
                "color": o.get("color") or "GRAY",
                "description": o.get("description") or "",
            }
            for o in found.get("options") or ()
        ]
        have = {o["name"] for o in options}
        options += [
            {"name": n, "color": "GRAY", "description": ""}
            for n in STATUS_OPTIONS
            if n not in have
        ]
        reply = self.graphql(
            github.UPDATE_OPTIONS, {"fieldId": found["id"], "options": options}
        )
        after = next((f for f in self.fields() if f.get("name") == "Status"), {})
        kept = {o.get("id") for o in after.get("options") or ()}
        survived = all(o["id"] in kept for o in options if "id" in o)
        right = survived and self.fields_right("Status")
        self.done(write, reply is not None, right)

    def link(self, write: Write) -> None:
        if not self.fields_right("Status", "Pipeline", "Priority"):
            raise WriteFailed(
                "a required field is not right; the Project is not linked"
            )
        if github.linked_projects(self.runner, self.obs.repo):
            raise WriteFailed(
                "a Project was linked meanwhile; nothing is linked or unlinked"
            )
        reply = self.graphql(
            github.LINK_PROJECT,
            {"projectId": self.project_id, "repositoryId": self.obs.repo_id},
        )
        linked = [p["id"] for p in github.linked_projects(self.runner, self.obs.repo)]
        self.done(write, reply is not None, linked == [self.project_id])


def execute(
    made: Plan,
    findings: Findings,
    runner: Runner,
    paths: Paths,
    say: Callable[[str], None],
) -> None:
    """Perform ``made`` in order and stop at the first failure."""
    if made.stop:
        raise Refused(made.stop)
    run = _Run(findings, runner, paths, say)
    for index, write in enumerate(made.writes):
        recorded, run.sent = len(run.record), False
        try:
            getattr(run, write.kind)(write)
        except (WriteFailed, github.Unreadable) as exc:
            if len(run.record) == recorded:  # every attempt leaves an entry
                run.record.append(
                    {
                        "time": datetime.now(timezone.utc).isoformat(),
                        "intent": write.kind,
                        "target": write.target,
                        "outcome": "uncertain" if run.sent else "not attempted",
                        "returned_id": run.project_id
                        if write.kind == "create_project"
                        else "",
                        "read_back": False,
                    }
                )
                run.save("writes.json", run.record)
            why = (
                str(exc)
                if isinstance(exc, WriteFailed)
                else f"a read failed during {write.kind}: {exc}; run `check` before anything else"
            )
            left = ", ".join(f"{w.kind} {w.target}" for w in made.writes[index + 1 :])
            raise WriteFailed(f"{why}\nNot done: {left or 'nothing else'}") from exc
