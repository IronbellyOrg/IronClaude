"""Wave 0, intake.

`gather` makes every live read of wave 0 and writes nothing: the GitHub account, the repositories, the Project and its Iteration
field, the organization issue fields, the watcher names of the `release` object and the people's access. Anything that must stop
the run raises before a run folder exists. `write_new_run` then writes the run folder, `facts.json`, `config.lock.json` and the
record stub. Every GitHub call goes through `lib/gh.py` (read only).
"""

from __future__ import annotations

import json
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from . import config, render, state
from . import gh as ghmod

SKILL_BASE = state.SKILL_BASE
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


def _date(text: str) -> date:
    return date.fromisoformat(str(text)[:10])


def _options(node: dict) -> dict:
    return {o["name"]: o["id"] for o in node.get("options") or []}


# ---------------------------------------------------------------- the account and the repositories
def read_writer(g: ghmod.Gh, cfg: dict) -> dict:
    """The account gh runs as must be the configured writer's login (E-ITER-WRITER, exit 4)."""
    user = g.api_json("user") or {}
    writer = config.person(cfg, cfg["writer"])
    if str(user.get("login", "")).lower() != writer["login"].lower():
        raise IntakeError(
            "E-ITER-WRITER", "the gh account is not the configured writer's login", 4
        )
    return {
        "person": writer["id"],
        "login": user["login"],
        "id": user.get("id"),
        "type": user.get("type", ""),
        "source": "gh api user",
    }


def read_repositories(g: ghmod.Gh, cfg: dict) -> dict:
    """Every configured repository, read live. A live full name other than the configured one (a rename or transfer GitHub
    redirects), an owner outside the organization, or a repository that is the fork parent of another is E-ITER-REPO-REFUSED."""
    out: dict = {}
    for r in cfg["repositories"]:
        try:
            body = g.api_json(f"repos/{r['repo']}") or {}
        except ghmod.GhError as exc:
            raise IntakeError(
                "E-ITER-REPO-UNREADABLE",
                f"repository {r['key']} cannot be read: {exc.message}",
                3,
            ) from None
        if (
            str((body.get("owner") or {}).get("login", "")).lower()
            != cfg["organization"].lower()
        ):
            raise IntakeError(
                "E-ITER-REPO-REFUSED",
                f"repository {r['key']} is not owned by the configured organization",
                4,
            )
        live_name = str(body.get("full_name") or "")
        if live_name.lower() != r["repo"].lower():
            raise IntakeError(
                "E-ITER-REPO-REFUSED",
                f"repository {r['key']} is configured as {r['repo']} but GitHub says {live_name or 'nothing'}",
                4,
            )
        parent = (
            (body.get("parent") or {}).get("full_name") if body.get("fork") else None
        )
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
        for other, o in out.items():
            if (
                other != key
                and (o["fork_parent"] or "").lower() == info["repo"].lower()
            ):
                raise IntakeError(
                    "E-ITER-REPO-REFUSED",
                    f"repository {key} is the fork parent of {other}",
                    4,
                )
    return out


# ---------------------------------------------------------------- the Project, its Iteration field and the release names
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
        fields[node["name"]] = {
            "id": node.get("id"),
            "type": node.get("__typename"),
            "options": _options(node),
        }
        conf = node.get("configuration")
        if node["name"] == cfg["iteration_field"] and conf:
            for kind, rows in (
                ("active", conf.get("iterations")),
                ("completed", conf.get("completedIterations")),
            ):
                for it in rows or []:
                    start = _date(it["startDate"])
                    days = int(it["duration"])
                    iterations.append(
                        {
                            "id": it["id"],
                            "title": it["title"],
                            "start": start.isoformat(),
                            "days": days,
                            "end": (start + timedelta(days=days)).isoformat(),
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
    return {
        f.get("name", ""): {
            "id": f.get("id"),
            "type": f.get("data_type"),
            "options": _options(f),
        }
        for f in (data if isinstance(data, list) else [])
    }


def resolve_release(cfg: dict, project: dict, org_fields: dict) -> dict | None:
    """The watcher names of `release`, resolved by name against the live Project and organization fields. A name that does not
    resolve is listed in `problems`; the repositories are then not watcher-ready for the run."""
    rel = cfg.get("release")
    if not rel:
        return None
    problems: list[str] = []
    word = RELEASE["status_words"][rel["status_word"]]
    status_f = project["fields"].get(rel["status_field"]) or {}
    if word not in (status_f.get("options") or {}):
        problems.append(
            "the Project has no Status field of the configured name with the planned Status word"
        )
    pipe_f = project["fields"].get(rel["pipeline_field"]) or {}
    levels = {
        lvl: (pipe_f.get("options") or {}).get(lvl)
        for lvl in VOCAB["pipeline_levels_rulable"]
    }
    if not all(levels.values()):
        problems.append(
            "the Project has no Pipeline field of the configured name with every level the plan writes"
        )
    appr_f = org_fields.get(rel["approved_field"]) or {}
    if rel["approved_option"] not in (appr_f.get("options") or {}):
        problems.append(
            "the organization has no Approved issue field of the configured name and option"
        )
    return {
        "trigger_label": rel["trigger_label"],
        "status": {
            "field_id": status_f.get("id"),
            "word": word,
            "option_id": (status_f.get("options") or {}).get(word),
        },
        "pipeline": {"field_id": pipe_f.get("id"), "options": levels},
        "approved": {
            "field_id": appr_f.get("id"),
            "option": rel["approved_option"],
            "option_id": (appr_f.get("options") or {}).get(rel["approved_option"]),
        },
        "problems": problems,
    }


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
    g: ghmod.Gh, loaded: dict, wanted_iteration: str | None, now: datetime
) -> dict:
    """Every live read of wave 0. Returns the facts; a stop raises, nothing is written."""
    cfg = loaded["config"]
    if not g.auth_status():
        raise IntakeError(
            "E-ITER-GH-AUTH",
            "gh is not signed in, or lacks a scope this skill needs",
            4,
        )
    writer = read_writer(g, cfg)
    repos = read_repositories(g, cfg)
    project = read_project(g, cfg)
    today = now.astimezone(ZoneInfo(cfg["time_zone"])).date()
    target, ending = pick_iteration(project["iterations"], wanted_iteration, today)
    org_fields = read_org_fields(g, cfg)
    release = resolve_release(cfg, project, org_fields)
    live_access, mismatches = people_access(g, cfg, repos, writer)
    for r in cfg["repositories"]:
        milestones = (
            g.api_json(f"repos/{r['repo']}/milestones?state=open") or []
            if r["in_scope"]
            else []
        )
        repos[r["key"]].update(
            watched=r["watched"],
            watcher_ready=r["watched"] and not (release or {}).get("problems"),
            milestones=[
                {
                    "number": m.get("number"),
                    "title": m.get("title"),
                    "due_on": m.get("due_on"),
                }
                for m in milestones
            ],
        )
    return {
        "schema": FACTS_SCHEMA,
        "read_at": state.iso(now),
        "config": {"path": loaded["path"], "sha256": loaded["sha256"]},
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
        # the exact API field for the writer's Project write capability is UNVERIFIED: the result is `unknown`, never a pass
        "project_write": "unknown",
    }


# ---------------------------------------------------------------- writing the run
def write_facts(run: state.Run, facts: dict) -> None:
    run.p("facts.json").write_text(
        json.dumps(facts, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def write_new_run(
    cfg: dict, loaded: dict, facts: dict, session_model: str, now: datetime
) -> state.Run:
    run = state.create_run(
        Path(cfg["run_root"]).expanduser(), facts["iteration"]["title"], now
    )
    run.p("config.lock.json").write_bytes(Path(loaded["path"]).read_bytes())
    text = (SKILL_BASE / "templates" / "record.md").read_text(encoding="utf-8")
    for k, v in {
        "built_at": state.iso(now),
        "run_id": run.id,
        "iteration": render.untrusted_title(facts["iteration"]["title"]),
        "config_path": facts["config"]["path"],
        "config_sha": facts["config"]["sha256"],
        "models": f"session={session_model}; workers and reviewers: none started",
    }.items():
        text = text.replace("{{RF_PLACEHOLDER:%s}}" % k, v)
    run.p("record.md").write_text(text, encoding="utf-8")
    write_facts(run, facts)
    return run
