"""Wave 0, intake (design sections 5, 6 and 11.2; REQ 7.5 `intake`).

`gather` makes every live read of wave 0 and writes nothing: the config, the GitHub account, the repositories, the Project and
its Iteration field, the organization issue fields, the watcher names of the `release` object, the identity files and branch
roles, the approver rule per repository, the people's access and the shared review engine. Anything that must stop the run
raises before a run folder exists. The two things that wait for a person (an unresolved branch role) are returned, not raised.
`write_new_run`, `rewrite_run` and `amend` then write the run folder, `facts.json`, `config.lock.json` and the record stub.

Every GitHub call goes through `lib/gh.py` (read only). No branch, repository or person is named here: the identity file path and
the watcher's approvers folder are data (`data/vocabulary.json`, `data/release-pieces.json`).
"""

from __future__ import annotations

import base64
import hashlib
import json
import shutil
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

from . import branches, config, render, rulings, state, tables
from . import gh as ghmod

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)
with open(SKILL_BASE / "data" / "release-pieces.json", encoding="utf-8") as _fh:
    RELEASE = json.load(_fh)

FACTS_SCHEMA = "iteration-plan-facts/1"
PROJECT_QUERY = (
    "query($org:String!,$number:Int!){organization(login:$org){projectV2(number:$number){id title "
    "fields(first:100){nodes{__typename ... on ProjectV2FieldCommon{id name} "
    "... on ProjectV2SingleSelectField{options{id name}} "
    "... on ProjectV2IterationField{configuration{iterations{id title startDate duration} "
    "completedIterations{id title startDate duration}}}}}}}}"
)


class IntakeError(Exception):
    def __init__(self, code: str, message: str, exit_code: int):
        self.code = code
        self.message = ghmod.scrub(message)
        self.exit_code = exit_code
        super().__init__(f"{code}: {self.message}")


# ---------------------------------------------------------------- the account and the repositories
def check_auth(g: ghmod.Gh) -> None:
    if not g.auth_status():
        raise IntakeError(
            "E-ITER-GH-AUTH",
            "gh is not signed in, or lacks a scope this skill needs",
            4,
        )


def read_writer(g: ghmod.Gh, cfg: dict) -> dict:
    """The account gh runs as must be the configured writer's login (E-ITER-WRITER, exit 4)."""
    user = g.api_json("user") or {}
    login = str(user.get("login", ""))
    writer = config.person(cfg, cfg["writer"])
    if login.lower() != writer["login"].lower():
        raise IntakeError(
            "E-ITER-WRITER", "the gh account is not the configured writer's login", 4
        )
    return {
        "person": writer["id"],
        "login": login,
        "id": user.get("id"),
        "type": user.get("type", ""),
        "source": "gh api user",
    }


def read_repositories(g: ghmod.Gh, cfg: dict, recorded: dict | None = None) -> dict:
    """Every configured repository, read live. A live full name that is not the configured one (a rename or transfer GitHub
    redirects), or a node id that differs from the one a resumed run recorded (a repository deleted and made again under the
    name), is `E-ITER-REPO-RENAMED` (exit 4, naming both)."""
    out: dict = {}
    parents: dict = {}
    for r in cfg["repositories"]:
        try:
            body = g.api_json(f"repos/{r['repo']}") or {}
        except ghmod.GhError as exc:
            raise IntakeError(
                "E-ITER-REPO-UNREADABLE",
                f"repository {r['key']} cannot be read: {exc.message}",
                3,
            ) from None
        owner = str((body.get("owner") or {}).get("login", ""))
        if owner.lower() != cfg["organization"].lower():
            raise IntakeError(
                "E-ITER-REPO-REFUSED",
                f"repository {r['key']} is not owned by the configured organization",
                4,
            )
        live_name = str(body.get("full_name") or "")
        if live_name.lower() != r["repo"].lower():
            raise IntakeError(
                "E-ITER-REPO-RENAMED",
                f"repository {r['key']} is configured as {r['repo']} but GitHub says {render.fenced(live_name) if live_name else 'nothing'}",
                4,
            )
        was = ((recorded or {}).get(r["key"]) or {}).get("node_id")
        if was and body.get("node_id") != was:
            raise IntakeError(
                "E-ITER-REPO-RENAMED",
                f"repository {r['key']} is {r['repo']} but its node id differs from the one this run recorded",
                4,
            )
        parent = (
            (body.get("parent") or {}).get("full_name") if body.get("fork") else None
        )
        if parent:
            parents[r["key"]] = parent.lower()
        out[r["key"]] = {
            "repo": r["repo"],
            "node_id": body.get("node_id"),
            "default_branch": body.get("default_branch"),
            "private": bool(body.get("private")),
            "fork": bool(body.get("fork")),
            "fork_parent": parent,
            "push": bool((body.get("permissions") or {}).get("push")),
            "source": f"gh api repos/{r['repo']}",
        }
    for key, info in out.items():
        for other_key, parent in parents.items():
            if other_key != key and info["repo"].lower() == parent:
                raise IntakeError(
                    "E-ITER-REPO-REFUSED",
                    f"repository {key} is the fork parent of {other_key}",
                    4,
                )
    return out


# ---------------------------------------------------------------- the Project, its Iteration field and the release names
def _date(text: str) -> date:
    return date.fromisoformat(str(text)[:10])


def read_project(g: ghmod.Gh, cfg: dict) -> dict:
    data = g.graphql(
        PROJECT_QUERY, org=cfg["organization"], number=cfg["project_number"]
    )
    project = (((data.get("data") or {}).get("organization")) or {}).get("projectV2")
    if not project:
        raise IntakeError(
            "E-ITER-PROJECT-FIELD", "the configured Project does not resolve", 2
        )
    fields, iterations = {}, []
    for node in (project.get("fields") or {}).get("nodes") or []:
        if not node or not node.get("name"):
            continue
        entry = {
            "id": node.get("id"),
            "type": node.get("__typename"),
            "options": {o["name"]: o["id"] for o in node.get("options") or []},
        }
        fields[node["name"]] = entry
        conf = node.get("configuration")
        if node["name"] == cfg["iteration_field"] and conf:
            for kind, rows in (
                ("active", conf.get("iterations") or []),
                ("completed", conf.get("completedIterations") or []),
            ):
                for it in rows:
                    start = _date(it["startDate"])
                    iterations.append(
                        {
                            "id": it["id"],
                            "title": it["title"],
                            "start": start.isoformat(),
                            "days": int(it["duration"]),
                            "end": (
                                start + timedelta(days=int(it["duration"]))
                            ).isoformat(),
                            "state": kind,
                        }
                    )
    if (fields.get(cfg["iteration_field"]) or {}).get(
        "type"
    ) != "ProjectV2IterationField":
        raise IntakeError(
            "E-ITER-PROJECT-FIELD",
            "the configured Iteration field does not exist on the Project",
            2,
        )
    return {
        "id": project.get("id"),
        "title": project.get("title"),
        "number": cfg["project_number"],
        "fields": fields,
        "iterations": sorted(iterations, key=lambda i: i["start"]),
        "source": "gh api graphql projectV2",
    }


def pick_iteration(
    iterations: list, wanted: str | None, today: date
) -> tuple[dict, dict | None]:
    """(target iteration, the ending one). The ending iteration is the one whose dates hold today; without `--iteration` the
    target is the one with the earliest start after today."""
    ending = next(
        (i for i in iterations if _date(i["start"]) <= today < _date(i["end"])), None
    )
    if wanted:
        hit = next((i for i in iterations if i["title"] == wanted), None)
        if hit is None:
            raise IntakeError(
                "E-ITER-NO-ITERATION", "the --iteration title is not on the board", 2
            )
        return hit, ending
    later = [i for i in iterations if _date(i["start"]) > today]
    if not later:
        raise IntakeError(
            "E-ITER-NO-ITERATION", "no iteration on the board starts after today", 2
        )
    return later[0], ending


def read_org_fields(g: ghmod.Gh, cfg: dict) -> dict:
    data = g.api_json_optional(f"orgs/{cfg['organization']}/issue-fields")
    fields = {}
    for f in data if isinstance(data, list) else []:
        fields[f.get("name", "")] = {
            "id": f.get("id"),
            "type": f.get("data_type"),
            "options": {o["name"]: o["id"] for o in f.get("options") or []},
        }
    return fields


def resolve_release(cfg: dict, project: dict, org_fields: dict) -> dict | None:
    """The watcher names of `release`, resolved by name against the live Project and organization fields. A name that does not
    resolve is recorded in `problems`; every watched repository is then not watcher-ready for the run (design 11.1)."""
    rel = cfg.get("release")
    if not rel:
        return None
    problems: list[str] = []
    out: dict = {"trigger_label": rel["trigger_label"]}
    status_f = project["fields"].get(rel["status_field"])
    word = RELEASE["status_words"][rel["status_word"]]
    if not status_f:
        problems.append("the Project has no Status field of the configured name")
    elif word not in status_f["options"]:
        problems.append("the Status field has no option for the planned Status word")
    out["status"] = {
        "field_id": (status_f or {}).get("id"),
        "word": word,
        "option_id": ((status_f or {}).get("options") or {}).get(word),
    }
    pipe_f = project["fields"].get(rel["pipeline_field"])
    levels = {
        lvl: ((pipe_f or {}).get("options") or {}).get(lvl)
        for lvl in VOCAB["pipeline_levels_rulable"]
    }
    if not pipe_f:
        problems.append("the Project has no Pipeline field of the configured name")
    elif not all(levels.values()):
        problems.append("the Pipeline field lacks one of the levels the plan writes")
    out["pipeline"] = {"field_id": (pipe_f or {}).get("id"), "options": levels}
    appr_f = org_fields.get(rel["approved_field"])
    if not appr_f:
        problems.append(
            "the organization has no issue field of the configured Approved name"
        )
    elif rel["approved_option"] not in appr_f["options"]:
        problems.append(
            "the Approved field has no option of the configured approved name"
        )
    out["approved"] = {
        "field_id": (appr_f or {}).get("id"),
        "option": rel["approved_option"],
        "option_id": ((appr_f or {}).get("options") or {}).get(rel["approved_option"]),
    }
    out["problems"] = problems
    return out


# ---------------------------------------------------------------- the review engine
def check_review_engine() -> dict:
    spec = VOCAB["review_engine"]
    exe = shutil.which(spec["command"])
    if exe is None:
        raise IntakeError(
            "E-ITER-NO-REVIEW-ENGINE",
            "the shared review engine command is not on the PATH",
            2,
        )

    def call(args):
        try:
            return subprocess.run(
                [exe, *args], capture_output=True, text=True, timeout=60, check=False
            )
        except (OSError, subprocess.TimeoutExpired):
            raise IntakeError(
                "E-ITER-NO-REVIEW-ENGINE", "the shared review engine did not run", 2
            ) from None

    ver = call(spec["version_args"])
    if ver.returncode != 0:
        raise IntakeError(
            "E-ITER-NO-REVIEW-ENGINE",
            "the shared review engine does not report a version",
            2,
        )
    helped = call(spec["help_args"])
    missing = [s for s in spec["subcommands"] if s not in helped.stdout]
    if helped.returncode != 0 or missing:
        raise IntakeError(
            "E-ITER-NO-REVIEW-ENGINE",
            "the shared review engine lacks: " + ", ".join(missing or ["its help"]),
            2,
        )
    return {
        "version": (ver.stdout.strip().splitlines() or [""])[0],
        "subcommands": spec["subcommands"],
    }


# ---------------------------------------------------------------- identity files, branch roles, the approver rule
def _decode(obj: dict) -> str:
    return base64.b64decode(obj.get("content", "")).decode("utf-8", errors="replace")


def read_identity(g: ghmod.Gh, repo: str, default_branch: str) -> dict | None:
    """The repository's identity file from its live default branch (never a role), with the ref and commit read."""
    ref = quote(default_branch, safe="")
    obj = g.api_json_optional(
        f"repos/{repo}/contents/{VOCAB['identity_file_path']}?ref={ref}"
    )
    if not obj or "content" not in obj:
        return None
    head = g.api_json_optional(f"repos/{repo}/branches/{ref}") or {}
    commit = (head.get("commit") or {}).get("sha", "unknown")
    text = _decode(obj)
    parsed = branches.parse_identity_file(text, commit)
    parsed["ref"] = default_branch
    parsed["path"] = VOCAB["identity_file_path"]
    pattern = json.loads(text).get(
        "branch_issue_pattern"
    )  # optional (DV5); the file's format is UNVERIFIED
    if isinstance(pattern, str) and "{number}" in pattern:
        parsed["branch_issue_pattern"] = pattern
    return parsed


def needed_roles(cfg: dict, repo: dict) -> list[str]:
    if not repo["in_scope"]:
        return []
    roles = list(VOCAB["roles_needed_in_scope"])
    if repo["handoff_home"]:
        for r in (cfg["handoff"]["pr_role"], cfg["handoff"]["read_role"]):
            if r not in roles:
                roles.append(r)
    return roles


def approver_rule(g: ghmod.Gh, repo: str, daily: str | None, writer: dict) -> str:
    """`yes`, `no` or `unknown` (design 11.2). `yes`: the writer is a User whose account id is on a list file read on the daily
    branch. `no`: not a User, or every list file there was read and the id is on none. `unknown`: no list file could be read."""
    if writer.get("type") != "User":
        return "no"
    if not daily:
        return "unknown"
    ref = quote(daily, safe="")
    listing = g.api_json_optional(
        f"repos/{repo}/contents/{RELEASE['approvers_dir']}?ref={ref}"
    )
    files = (
        [
            e
            for e in listing
            if isinstance(e, dict)
            and str(e.get("name", "")).endswith(RELEASE["approvers_suffix"])
        ]
        if isinstance(listing, list)
        else []
    )
    if not files:
        return "unknown"
    read_ok = 0
    for entry in files:
        try:
            obj = g.api_json_optional(
                f"repos/{repo}/contents/{entry['path']}?ref={ref}"
            )
        except ghmod.GhError:
            continue
        if not obj or "content" not in obj:
            continue
        read_ok += 1
        ids = {
            ln.strip()
            for ln in _decode(obj).split("\n")
            if ln.strip() and not ln.startswith("#")
        }
        if str(writer.get("id")) in ids:
            return "yes"
    return "no" if read_ok == len(files) else "unknown"


def people_access(
    g: ghmod.Gh, cfg: dict, repos: dict, writer: dict
) -> tuple[dict, list]:
    """Live access per person and in-scope repository, and every disagreement with the config (the stricter binds later)."""
    live: dict = {}
    mismatches: list = []
    for p in cfg["people"]:
        live[p["id"]] = {}
        for r in cfg["repositories"]:
            if not r["in_scope"]:
                continue
            if p["id"] == writer["person"]:
                got = "write" if repos[r["key"]]["push"] else "read"
            else:
                try:
                    obj = (
                        g.api_json(
                            f"repos/{r['repo']}/collaborators/{p['login']}/permission"
                        )
                        or {}
                    )
                    perm = obj.get("permission") or obj.get("role_name") or "none"
                    got = (
                        "write"
                        if perm in ("admin", "maintain", "write")
                        else ("read" if perm in ("read", "triage") else "none")
                    )
                except ghmod.GhError:
                    got = "unknown"
            live[p["id"]][r["key"]] = got
            want = p["access"].get(r["key"], "none")
            if got != "unknown" and got != want:
                mismatches.append(
                    {
                        "person": p["id"],
                        "repository": r["key"],
                        "config": want,
                        "live": got,
                    }
                )
    return live, mismatches


# ---------------------------------------------------------------- gather
def gather(
    g: ghmod.Gh,
    loaded: dict,
    rulings_rows: list,
    wanted_iteration: str | None,
    now: datetime,
    recorded: dict | None = None,
) -> tuple[dict, list]:
    """Every live read of wave 0. Returns (facts, waits); a stop raises, nothing is written. `recorded` is the facts.json of a
    resumed run, whose repository node ids must still match."""
    cfg = loaded["config"]
    check_auth(g)
    writer = read_writer(g, cfg)
    repos = read_repositories(g, cfg, (recorded or {}).get("repositories"))
    project = read_project(g, cfg)
    today = now.astimezone(ZoneInfo(cfg["time_zone"])).date()
    target, ending = pick_iteration(project["iterations"], wanted_iteration, today)
    org_fields = read_org_fields(g, cfg)
    release = resolve_release(cfg, project, org_fields)
    engine = check_review_engine()

    identities, roles, waits = {}, {}, []
    for r in cfg["repositories"]:
        key = r["key"]
        ident = (
            read_identity(g, r["repo"], repos[key]["default_branch"])
            if r["in_scope"] and repos[key]["default_branch"]
            else None
        )
        identities[key] = ident
        roles[key] = {}
        for role in needed_roles(cfg, r):
            got = branches.resolve(
                key,
                role,
                ident,
                r.get("branches"),
                rulings_rows,
                repos[key]["default_branch"],
            )
            if isinstance(got, branches.Resolved):
                roles[key][role] = {"name": got.name, "source": got.source}
            else:
                waits.append(got)
    watch: dict = {}
    for r in cfg["repositories"]:
        key = r["key"]
        reasons, rule, label_ok = [], "not-applicable", None
        if not r["watched"]:
            reasons.append("the repository is not watched in the config")
        else:
            daily = (roles[key].get("daily") or {}).get("name")
            rule = approver_rule(g, r["repo"], daily, writer)
            label = (release or {}).get("trigger_label")
            label_ok = (
                g.api_json_optional(f"repos/{r['repo']}/labels/{quote(label, safe='')}")
                is not None
            )
            if not label_ok:
                reasons.append("the trigger label does not exist in the repository")
            reasons.extend((release or {}).get("problems", []))
        watch[key] = {
            "watched": r["watched"],
            "watcher_ready": r["watched"] and not reasons,
            "reasons": reasons,
            "trigger_label_exists": label_ok,
            "approver_rule": rule,
        }
    live_access, mismatches = people_access(g, cfg, repos, writer)
    milestones = {
        r["key"]: [
            {
                "number": m.get("number"),
                "title": m.get("title"),
                "due_on": m.get("due_on"),
            }
            for m in (g.api_json(f"repos/{r['repo']}/milestones?state=open") or [])
        ]
        for r in cfg["repositories"]
        if r["in_scope"]
    }
    for key, info in repos.items():
        daily = (roles.get(key) or {}).get("daily")
        info["identity_file"] = (
            {
                k: identities[key][k]
                for k in ("ref", "commit", "path", "branch_issue_pattern")
                if k in identities[key]
            }
            if identities.get(key)
            else None
        )
        info["roles"] = roles.get(key, {})
        info["daily_differs_from_default"] = bool(
            daily and daily["name"] != info["default_branch"]
        )
        info.update(watch[key])
        info["milestones"] = milestones.get(key, [])
    facts = {
        "schema": FACTS_SCHEMA,
        "read_at": state.iso(now),
        "config": {
            "path": loaded["path"],
            "pointer": loaded["pointer"],
            "sha256": loaded["sha256"],
        },
        "writer": writer,
        "repositories": repos,
        "project": {k: project[k] for k in ("id", "title", "number", "source")},
        "project_fields": project["fields"],
        "org_issue_fields": org_fields,
        "iteration": {**target, "field": cfg["iteration_field"]},
        "ending_iteration": ending,
        "release": release,
        "people_access": live_access,
        "access_mismatches": mismatches,
        # the exact API field for the writer's Project write capability is UNVERIFIED (REQ 7.5): the result is `unknown`
        # and is never counted as a pass
        "project_write": "unknown",
        "review_engine": engine,
        "unresolved_roles": [
            {
                "repository": u.repo_key,
                "role": u.role,
                "default_branch": u.default_branch,
            }
            for u in waits
        ],
    }
    return facts, waits


def wait_text(waits: list) -> str:
    lines = [w.wait_text().splitlines()[0] for w in waits]
    names = ", ".join(f"{w.repo_key}:{w.role}" for w in waits)
    lines.append(
        f"DECISION NEEDED: name the branch for {names} with ruling add --kind branch-role --key <repository key>:<role> --value <branch>."
    )
    return "\n".join(lines)


# ---------------------------------------------------------------- writing the run
def _fill(text: str, values: dict) -> str:
    for k, v in values.items():
        text = text.replace("{{RF_PLACEHOLDER:%s}}" % k, v)
    return text


def record_stub(facts: dict, run_id: str, session_model: str, now: datetime) -> str:
    template = (SKILL_BASE / "templates" / "record.md").read_text(encoding="utf-8")
    unbuilt = "\n".join(state.UNBUILT_LINE.format(n=w) for w in state.UNBUILT_WAVES)
    return _fill(
        template,
        {
            "built_at": state.iso(now),
            "run_id": run_id,
            "iteration": render.fenced(facts["iteration"]["title"], render.TITLE_CAP),
            "config_path": facts["config"]["path"],
            "config_sha": facts["config"]["sha256"],
            "models": f"session={session_model}; workers=none started; reviewers=none started",
            "unbuilt_lines": unbuilt,
        },
    )


def write_facts(run: state.Run, facts: dict) -> None:
    run.p("facts.json").write_text(
        json.dumps(facts, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def write_new_run(
    cfg: dict,
    loaded: dict,
    facts: dict,
    session: str,
    session_model: str,
    now: datetime,
) -> state.Run:
    run_root = Path(cfg.get("run_root") or config.DEFAULT_RUN_ROOT).expanduser()
    run = state.create_run(run_root, facts["iteration"]["title"], now, session)
    run.p("config.lock.json").write_bytes(Path(loaded["path"]).read_bytes())
    run.p("record.md").write_text(
        record_stub(facts, run.id, session_model, now), encoding="utf-8"
    )
    write_facts(run, facts)
    return run


def ensure_unbuilt_lines(run: state.Run) -> None:
    for w in state.UNBUILT_WAVES:
        if not state.has_unbuilt_line(run, w):
            state.append_record(run, state.UNBUILT_LINE.format(n=w))


# ---------------------------------------------------------------- amend
def _digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()[:10]


def config_diff(old: dict, new: dict) -> list[str]:
    """Top-level keys whose value changed; a change to a key the run cannot take in is refused (`E-ITER-CONFIG-INVALID`)."""
    changed = []
    allowed = VOCAB["config_amend_repository_keys_allowed"]
    for key in sorted(set(old) | set(new)):
        if old.get(key) == new.get(key):
            continue
        if key in VOCAB["config_amend_refused"]:
            raise IntakeError(
                "E-ITER-CONFIG-INVALID",
                f"{key} cannot change in a run: start a new run",
                2,
            )
        if key == "repositories":
            strip = lambda rows: [  # noqa: E731
                {k: v for k, v in r.items() if k not in allowed} for r in rows or []
            ]
            if strip(old.get(key)) != strip(new.get(key)):
                raise IntakeError(
                    "E-ITER-CONFIG-INVALID",
                    "repositories can change only their watched switch in a run: start a new run",
                    2,
                )
        changed.append(key)
    return changed


def amend(run: state.Run, new_loaded: dict, now: datetime) -> list[str]:
    """Take in an edited config: one `config-change` ruling per changed key, the new `config.lock.json`, the config baseline moved.
    The waves that read a changed key go stale through the config slices of `state.WAVE_INPUTS`."""
    old = json.loads(run.p("config.lock.json").read_text(encoding="utf-8"))
    new_bytes = Path(new_loaded["path"]).read_bytes()
    new = json.loads(new_bytes)
    changed = config_diff(old, new)
    if not changed:
        return []
    cfg = new_loaded["config"]
    for key in changed:
        rulings.add(
            run,
            cfg,
            "config-change",
            key,
            f"{_digest(old.get(key))} to {_digest(new.get(key))}",
            "config amended",
            f"diff of {key}: {_digest(old.get(key))} to {_digest(new.get(key))}",
            now=now,
        )
    state.backup_before(run, "intake", ["config.lock.json"])
    run.p("config.lock.json").write_bytes(new_bytes)
    state.reset_config_baseline(run, new_loaded["sha256"])
    return changed


def load_rulings(run: state.Run) -> list[dict]:
    p = run.p("rulings.tsv")
    return tables.read(p) if p.is_file() else []
