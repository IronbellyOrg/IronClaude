"""``inspect()``: read the live state and give one finding per requirement row. Writes nothing."""

from __future__ import annotations

import base64
import json
import tempfile
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from superclaude.cli.branch_roles import roles
from superclaude.cli.issue_watch import repo_init
from superclaude.cli.issue_watch.cycle import ALLOWED_ORGS, ConfigError
from superclaude.cli.issue_watch.defaults import (
    DEFAULT_CONFIG_DIR,
    Defaults,
    load_defaults,
)
from superclaude.cli.issue_watch.launch import parse_origin
from superclaude.cli.issue_watch.runner import Runner

from . import github
from .github import Unreadable
from .requirements import (
    BY_ID,
    COMPLEXITY_OPTIONS,
    ISSUE_STATUS_OPTIONS,
    ISSUE_TYPES,
    PIPELINE_OPTIONS,
    PRIORITY_OPTIONS,
    REQUIREMENTS,
    STATUS_OPTIONS,
    State,
    fingerprint,
)

ISSUE_SCRIPT = "~/.claude/skills/sc-issue-protocol/scripts/issue_prepare.py"
_ADMIN_ROLES = ("maintain", "admin")
_WRITE_LEVELS = ("WRITE", "MAINTAIN", "ADMIN")


class SetupRefused(Exception):
    """This repository cannot be set up; nothing was read from or written to GitHub."""


@dataclass(frozen=True)
class Paths:
    config_dir: Path
    state_root: Path
    issue_script: Path

    @classmethod
    def default(cls) -> Paths:
        return cls(
            Path(DEFAULT_CONFIG_DIR).expanduser(),
            Path("~/.local/state/superclaude/project-setup").expanduser(),
            Path(ISSUE_SCRIPT).expanduser(),
        )

    def state_dir(self, repo: str) -> Path:
        owner, name = repo.split("/")
        return self.state_root / owner / name


@dataclass(frozen=True)
class Target:
    repo: str
    checkout: Path
    project_number: int | None = None


@dataclass(frozen=True)
class Finding:
    id: str
    state: State
    detail: str = ""


@dataclass
class Observed:
    repo: str
    owner: str
    repo_id: str = ""
    owner_id: str = ""
    default_branch: str = ""
    private: bool = False
    linked: list[dict] = field(default_factory=list)
    project: dict | None = None  # the Project setup works on
    project_linked: bool = False
    foreign: bool = False  # the linked Project belongs to another owner
    trusted: bool = False  # created by this command, still unlinked and empty
    detail: dict | None = None
    project_refusal: str = ""  # why no Project write may happen
    stop: bool = False  # why no write at all may happen (--project N or a title match)
    title_matches: list[dict] = field(default_factory=list)
    defaults: Defaults = field(default_factory=Defaults)
    defaults_invalid: bool = (
        False  # the file was not read, so what it decides is unknown
    )

    def field_named(self, name: str) -> dict | None:
        for f in (self.detail or {}).get("fields", ()):
            if f.get("name") == name:
                return f
        return None


@dataclass
class Findings:
    rows: dict[str, Finding]
    observed: Observed

    def state(self, rid: str) -> State:
        return self.rows[rid].state


def target_repo(runner: Runner, checkout: Path) -> str:
    """The repository of the origin address; a foreign owner is refused before any GitHub call."""
    result = runner.run(
        ["git", "-C", str(checkout), "remote", "get-url", "origin"], 15.0
    )
    repo = parse_origin(result.stdout) if result.returncode == 0 else None
    if repo is None:
        raise SetupRefused("the checkout has no GitHub origin address")
    owner = repo.split("/")[0]
    if owner.casefold() not in {o.casefold() for o in ALLOWED_ORGS}:
        raise SetupRefused(
            f"owner {owner} is not IronbellyOrg or IronbellyGroup; nothing was read or written"
        )
    return repo


def _variant(name: str, have: list[str]) -> str | None:
    """A name that differs from ``name`` only in case or surrounding spaces."""
    for other in have:
        if other != name and other.strip().casefold() == name.casefold():
            return other
    return None


def options_state(present: list[str], wanted: tuple[str, ...]) -> tuple[State, str]:
    clashes = [v for w in wanted if (v := _variant(w, present)) is not None]
    if clashes:
        return State.CONFLICT, "rename by hand: " + ", ".join(clashes)
    missing = [w for w in wanted if w not in present]
    if missing:
        return State.MISSING, "missing: " + ", ".join(missing)
    return State.PRESENT, ""


def field_state(
    fields: list[dict], name: str, wanted: tuple[str, ...]
) -> tuple[State, str]:
    """A single-select field by exact name with all wanted options."""
    found = next((f for f in fields if f.get("name") == name), None)
    if found is None:
        other = _variant(name, [str(f.get("name")) for f in fields])
        if other is not None:
            return State.CONFLICT, f"a field named {other!r} exists"
        return State.MISSING, "no such field"
    kind = str(
        found.get("dataType") or found.get("data_type") or found.get("type") or ""
    )
    options = found.get("options")
    if kind.lower() != "single_select" or not isinstance(options, list):
        return State.CONFLICT, "the field is not single select"
    names = [str(o.get("name")) for o in options if isinstance(o, dict)]
    return options_state(names, wanted)


def _guard(rows: dict, ids: tuple[str, ...], check: Callable[[], None]) -> bool:
    """Run one read group; a failed read marks its rows unreadable, never missing."""
    try:
        check()
        return True
    except Unreadable as exc:
        for rid in ids:
            rows.setdefault(rid, Finding(rid, State.UNREADABLE, f"read failed: {exc}"))
        return False


def saved_project(paths: Paths, repo: str) -> dict:
    try:
        data = json.loads((paths.state_dir(repo) / "project.json").read_text("utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def signoff(paths: Paths, repo: str) -> dict:
    try:
        data = json.loads((paths.state_dir(repo) / "signoff.json").read_text("utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def confirmed_rows(findings: Findings, paths: Paths) -> set[str]:
    """``by hand`` rows a current sign-off records for this repository and Project."""
    record = signoff(paths, findings.observed.repo)
    project = findings.observed.project or {}
    if (
        record.get("fingerprint") != fingerprint()
        or record.get("repository") != findings.observed.repo
        or record.get("project_id") != project.get("id")
    ):
        return set()
    return {str(r) for r in record.get("confirmed", ())}


def inspect(target: Target, runner: Runner, paths: Paths) -> Findings:
    """Every row of the requirement list. ``target.repo`` must come from ``target_repo``."""
    repo = target.repo
    owner, name = repo.split("/")
    obs = Observed(repo=repo, owner=owner)
    rows: dict[str, Finding] = {}

    def put(rid: str, state: State, detail: str = "") -> None:
        rows[rid] = Finding(rid, state, detail)

    try:
        obs.defaults = load_defaults(paths.config_dir)
        defaults_note = f"trigger label and Project map from {paths.config_dir}"
    except ConfigError:
        defaults_note = "the watcher defaults file is invalid; built-in values used"
        obs.defaults_invalid = True

    put("O-1", State.PRESENT)

    def read_repo() -> None:
        info = github.repo_info(runner, repo)
        obs.repo_id, obs.owner_id = info["id"], info["owner"]["id"]
        obs.private = bool(info.get("isPrivate"))
        obs.default_branch = str((info.get("defaultBranchRef") or {}).get("name") or "")
        put("R-5", State.PRESENT if obs.default_branch else State.MISSING)
        level = info.get("viewerPermission")
        put("C-9", State.PRESENT if level in _WRITE_LEVELS else State.MISSING)

    _guard(rows, ("R-5", "C-9"), read_repo)

    def read_org_fields() -> None:
        data = github.read_json(runner, repo_init.argv_issue_fields(owner))
        fields = data.get("fields") if isinstance(data, dict) else data
        if not isinstance(fields, list):
            raise Unreadable("issue fields")
        github.named(fields)
        for rid, field_name, wanted in (
            ("O-2", obs.defaults.approval_field, (obs.defaults.approval_option,)),
            ("O-3", "Complexity", COMPLEXITY_OPTIONS),
            ("O-4", "Priority", PRIORITY_OPTIONS),
        ):
            put(rid, *field_state(fields, field_name, wanted))

    _guard(rows, ("O-2", "O-3", "O-4"), read_org_fields)

    def read_types() -> None:
        data = github.api_list(runner, f"orgs/{owner}/issue-types", "issue_types")
        put("O-5", *options_state([str(t.get("name")) for t in data], ISSUE_TYPES))

    _guard(rows, ("O-5",), read_types)

    def read_labels() -> None:
        names = github.label_names(runner, repo)
        for rid, label in (
            ("R-1", obs.defaults.trigger_label),
            ("R-2", "bug"),
            ("R-3", "enhancement"),
        ):
            # GitHub labels ignore case: a trigger label `Enhancement` is also the enhancement label.
            trigger = obs.defaults.trigger_label
            wanted = trigger if label == trigger.casefold() else label
            put(rid, *options_state(names, (wanted,)))

    _guard(rows, ("R-1", "R-2", "R-3"), read_labels)
    if obs.defaults_invalid:  # it names the approval field and the trigger label
        for rid in ("O-2", "R-1"):
            put(rid, State.UNREADABLE, defaults_note)

    def read_people() -> None:
        people = github.api_list(
            runner,
            f"repos/{repo}/collaborators?permission=maintain&per_page=100",
            "collaborators",
            need="role_name",
            full_page_ok=True,
        )
        ok = any(p.get("role_name") in _ADMIN_ROLES for p in people)
        # One match proves the row; a full page without one proves nothing.
        if not ok and len(people) >= github.PAGE:
            raise Unreadable("collaborators")
        put("R-4", State.PRESENT if ok else State.MISSING)

    _guard(rows, ("R-4",), read_people)

    _files_rows(runner, obs, rows, put)

    def read_protection() -> None:
        if not obs.repo_id:  # private or not is unknown
            raise Unreadable("repository")
        if obs.private and github.org_plan(runner, owner) == "free":
            put("R-13", State.NOT_AVAILABLE, "private repository on the Free plan")
        else:
            put("R-13", State.BY_HAND, "see the runbook")

    _guard(rows, ("R-13",), read_protection)

    _project_rows(target, runner, paths, obs, rows, put)
    _computer_rows(target, runner, paths, obs, rows, put, defaults_note)

    for rid in ("T-1", "T-2", "T-3", "T-4", "T-5"):
        put(rid, State.BY_HAND, BY_ID[rid].fix)
    ordered = {
        r.id: rows.get(r.id) or Finding(r.id, State.UNREADABLE, "not read")
        for r in REQUIREMENTS
    }
    return Findings(ordered, obs)


def _names(listing: object) -> list[str]:
    if listing is None:
        return []
    if not isinstance(listing, list):
        raise Unreadable("folder listing")
    if not all(isinstance(e, dict) and isinstance(e.get("name"), str) for e in listing):
        raise Unreadable("folder listing")
    return [e["name"] for e in listing]


def _roles_on(runner: Runner, repo: str, ref: str) -> dict[str, str] | None:
    """The roles of the file on ``ref``; None when it is not there or has no development role."""
    reply = github.contents(runner, repo, ".github/branch-roles.conf", ref)
    if reply is None:
        return None
    try:
        raw = base64.b64decode(reply["content"])  # type: ignore[index]
    except (KeyError, TypeError, ValueError) as exc:
        raise Unreadable("branch roles file") from exc
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / ".github").mkdir()
        (Path(tmp) / ".github" / "branch-roles.conf").write_bytes(raw)
        try:
            return roles(tmp, "development")
        except (ValueError, UnicodeDecodeError):
            return None


def _files_rows(runner: Runner, obs: Observed, rows: dict, put: Callable) -> None:
    ids = ("R-6", "R-7", "R-8", "R-9", "R-10", "R-11", "R-12")
    if not obs.default_branch:
        state = (
            State.MISSING
            if "R-5" in rows and rows["R-5"].state is State.MISSING
            else State.UNREADABLE
        )
        for rid in ids:
            put(rid, state, "no default branch")
        return

    def read_roles() -> None:
        found = _roles_on(runner, obs.repo, obs.default_branch)
        if found is None:
            put(
                "R-6",
                State.MISSING,
                "not on the default branch with a development role",
            )
            return
        dev = found["development"]
        if dev != obs.default_branch and _roles_on(runner, obs.repo, dev) is None:
            put("R-6", State.MISSING, f"not on the development branch {dev}")
        else:
            put("R-6", State.PRESENT)

    def read_files() -> None:
        top = _names(github.contents(runner, obs.repo, ".github"))
        forms = _names(github.contents(runner, obs.repo, ".github/ISSUE_TEMPLATE"))
        flows = _names(github.contents(runner, obs.repo, ".github/workflows"))
        for rid, name, have in (
            ("R-7", "bug_report.yml", forms),
            ("R-8", "feature_request.yml", forms),
            ("R-9", "config.yml", forms),
            ("R-10", "PULL_REQUEST_TEMPLATE.md", top),
            ("R-11", "pull-request-check.yml", flows),
        ):
            put(rid, State.PRESENT if name in have else State.MISSING)
        # A workflow's name does not say whether it runs the tests; with none, it is missing.
        other = [
            f
            for f in flows
            if f != "pull-request-check.yml" and f.endswith((".yml", ".yaml"))
        ]
        put("R-12", State.BY_HAND if other else State.MISSING)
        if not forms:
            _guard_default_forms()

    def _guard_default_forms() -> None:
        """With no forms of its own, the repository gets the owner's, so none is missing."""
        owner_repo = f"{obs.owner}/.github"
        try:
            found = github.contents(runner, owner_repo, ".github/ISSUE_TEMPLATE")
        except Unreadable as exc:
            for rid in ("R-7", "R-8", "R-9"):
                put(rid, State.UNREADABLE, f"read failed: {exc}")
            return
        if found:
            for rid in ("R-7", "R-8", "R-9"):
                put(rid, State.BY_HAND, "the owner supplies default forms")

    _guard(rows, ("R-6",), read_roles)
    _guard(rows, ids[1:], read_files)


def _login(project: dict) -> str:
    return str((project.get("owner") or {}).get("login") or "")


def _choose_project(
    target: Target, runner: Runner, paths: Paths, obs: Observed, put: Callable
) -> None:
    obs.linked = github.linked_projects(runner, obs.repo)
    open_linked = [p for p in obs.linked if not p.get("closed")]
    number = target.project_number
    if number is not None:
        match = next((p for p in open_linked if p["number"] == number), None)
        if any(p["number"] != number for p in obs.linked):
            obs.project_refusal = (
                "another Project is already linked (closed ones count)"
            )
        elif match is not None:
            obs.project, obs.project_linked = match, True
            if _login(match).casefold() != obs.owner.casefold():
                # `apply` refuses, but P-1 reads as without --project: by hand.
                obs.stop = True
                obs.project_refusal = f"Project {number} belongs to another owner"
        else:
            found = github.project_by_number(runner, obs.owner, number)
            if _login(found).casefold() != obs.owner.casefold():
                obs.project_refusal = f"Project {number} belongs to another owner"
            elif found.get("closed"):
                obs.project_refusal = f"Project {number} is closed"
            else:
                obs.project = found
        if obs.project_refusal and not obs.project_linked:
            obs.stop = True
            put("P-1", State.CONFLICT, obs.project_refusal)
            return
    elif len(open_linked) == 1:
        obs.project, obs.project_linked = open_linked[0], True
    elif len(open_linked) > 1:
        mapped = obs.defaults.projects.get(obs.repo)
        obs.project = next((p for p in open_linked if p["id"] == mapped), None)
        if obs.project is None and obs.defaults_invalid:
            obs.project_refusal = "the defaults file that names the Project is invalid"
            put("P-1", State.UNREADABLE, obs.project_refusal)
            return
        if obs.project is None:
            obs.project_refusal = (
                "several Projects are linked and none is named in the defaults file"
            )
            put("P-1", State.CONFLICT, obs.project_refusal)
            return
        obs.project_linked = True
    elif obs.linked:
        obs.project_refusal = "the linked Project is closed"
        put("P-1", State.CONFLICT, obs.project_refusal)
        return
    else:
        obs.title_matches = github.projects_titled(
            runner, obs.owner, obs.repo.split("/")[1]
        )
        if obs.title_matches:
            numbers = ", ".join(str(p.get("number")) for p in obs.title_matches)
            obs.project_refusal = (
                f"an unlinked Project with this title exists (number {numbers}); "
                "if it is the one to use, run again with --project N"
            )
            obs.stop = True
            put("P-1", State.CONFLICT, obs.project_refusal)
        else:
            put("P-1", State.MISSING, "no Project is linked")
        return

    if obs.project_linked and _login(obs.project).casefold() != obs.owner.casefold():
        obs.foreign = True
        put("P-1", State.BY_HAND, f"the Project belongs to {_login(obs.project)}")
    elif obs.project_linked:
        put("P-1", State.PRESENT, f"Project {obs.project['number']}")
    else:
        put("P-1", State.MISSING, f"Project {obs.project['number']} is not linked")


def _project_rows(
    target: Target,
    runner: Runner,
    paths: Paths,
    obs: Observed,
    rows: dict,
    put: Callable,
) -> None:
    ids = ("P-1", "P-2", "P-3", "P-4", "P-5", "P-6", "P-7")
    if not _guard(rows, ids, lambda: _choose_project(target, runner, paths, obs, put)):
        obs.project_refusal = "the Project list could not be read"
        return
    if obs.project is None:
        # A conflict is not a failed read: these rows are simply missing.
        blocked = rows["P-1"].state is State.UNREADABLE
        for rid in ids[1:5]:
            put(
                rid, State.UNREADABLE if blocked else State.MISSING, "no Project chosen"
            )
        put("P-6", State.BY_HAND)
        put("P-7", State.BY_HAND)
        return

    project_owner = _login(obs.project) or obs.owner
    number = obs.project["number"]

    def read_detail() -> None:
        detail = github.project_detail(runner, project_owner, number)
        obs.detail = detail
        saved = saved_project(paths, obs.repo)
        obs.trusted = (
            not obs.project_linked
            and saved.get("project_id") == obs.project["id"]
            and detail["items"] == 0
        )
        fields = detail["fields"]
        put("P-2", *field_state(fields, "Status", STATUS_OPTIONS))
        put("P-3", *field_state(fields, "Pipeline", PIPELINE_OPTIONS))
        put("P-4", *field_state(fields, "Priority", PRIORITY_OPTIONS))
        put("P-5", *_iteration_state(fields))

    _guard(rows, ids[1:5], read_detail)
    flows = github.project_workflows(runner, project_owner, number)
    on = {str(w.get("name")) for w in flows or () if w.get("enabled")}
    for rid, flow in (("P-6", "Auto-add to project"), ("P-7", "Item closed")):
        if rid == "P-6" and flow in on:
            # GitHub does not say which repository the workflow adds from or what its filter keeps.
            put(rid, State.BY_HAND, "on; its repository and filter cannot be read")
        else:
            put(rid, State.PRESENT if flow in on else State.BY_HAND)


def _iteration_state(fields: list[dict]) -> tuple[State, str]:
    """The iteration field by its exact name, which is what the issue skill reads."""
    found = next((f for f in fields if f.get("name") == "Iteration"), None)
    if found is None:
        other = _variant("Iteration", [str(f.get("name")) for f in fields])
        if other is not None:
            return State.CONFLICT, f"a field named {other!r} exists"
        return State.MISSING, "no such field"
    if str(found.get("dataType", "")).upper() != "ITERATION":
        return State.CONFLICT, "the field is not an iteration field"
    return State.PRESENT, ""


def _computer_rows(
    target: Target,
    runner: Runner,
    paths: Paths,
    obs: Observed,
    rows: dict,
    put: Callable,
    defaults_note: str,
) -> None:
    name = obs.repo.split("/")[1]

    def scopes() -> None:
        result = github.read(runner, ["gh", "auth", "status"])
        text = result.stdout + result.stderr
        if result.returncode != 0 or "Token scopes" not in text:
            raise Unreadable("gh auth status")
        line = next(ln for ln in text.splitlines() if "Token scopes" in ln)
        missing = [s for s in ("repo", "project", "read:org") if f"'{s}'" not in line]
        put("C-1", State.MISSING if missing else State.PRESENT, ", ".join(missing))

    def orca_repo() -> None:
        listed = github.orca_rows(runner, ["orca", "repo", "list", "--json"])
        checkout = str(target.checkout)
        ok = any(r.get("path") == checkout for r in listed)
        ok = ok and not checkout.startswith("/tmp/")
        put("C-4", State.PRESENT if ok else State.MISSING)

    def coordinator() -> None:
        listed = github.orca_rows(
            runner, ["orca", "worktree", "list", "--limit", "500", "--json"]
        )
        for row in listed:
            path = str(row.get("path") or "")
            if not path.endswith(f"/{name}/Coordinator"):
                continue
            result = runner.run(
                ["git", "-C", path, "remote", "get-url", "origin"], 15.0
            )
            if result.returncode != 0:
                raise Unreadable("the Coordinator worktree's origin")
            if (parse_origin(result.stdout) or "").casefold() == obs.repo.casefold():
                put("C-5", State.PRESENT)
                return
        put("C-5", State.MISSING)

    _guard(rows, ("C-1",), scopes)
    _guard(rows, ("C-4",), orca_repo)
    _guard(rows, ("C-5",), coordinator)
    for rid in ("C-2", "C-6", "C-7"):
        put(rid, State.BY_HAND)
    try:
        script = paths.issue_script.read_text("utf-8")
    except (OSError, UnicodeDecodeError):
        put("C-3", State.UNREADABLE, f"cannot read {paths.issue_script}")
    else:
        wanted = (
            *ISSUE_STATUS_OPTIONS,
            *PIPELINE_OPTIONS,
            *COMPLEXITY_OPTIONS,
            *PRIORITY_OPTIONS,
        )
        lacking = [w for w in wanted if f'"{w}"' not in script]
        put("C-3", State.MISSING if lacking else State.PRESENT, ", ".join(lacking))
    open_linked = [p for p in obs.linked if not p.get("closed")]
    mapped = obs.defaults.projects.get(obs.repo)
    # The watcher counts closed Projects too; the entry it needs must name an open one.
    needed = len(obs.linked) > 1 and mapped not in {p["id"] for p in open_linked}
    if obs.project_refusal == "the Project list could not be read":
        put("C-8", State.UNREADABLE, obs.project_refusal)
    elif "invalid" in defaults_note:
        put("C-8", State.UNREADABLE, defaults_note)
    else:
        put("C-8", State.MISSING if needed else State.PRESENT, defaults_note)
