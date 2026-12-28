"""The planning run's plan files and the previous iteration's stories. Standard library only; nothing is written.

``read_plan`` reads four files of a planning run folder (``facts.json``, ``config.lock.json``, ``plan/map.json``,
``keys.tsv``) into one projection. ``read_handoff`` reads a published handoff folder (``stories.json``) and
``previous_from_plan`` turns the projection an earlier run kept into the same list of previous stories. A file or
key that is missing is one ``PlanError`` that names it.
"""

import json
import re
from pathlib import Path

RE_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
RE_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}")
RE_NUMBER = re.compile(r"[0-9]{1,10}")
TITLE_TAGS = ("FEATURE", "Feature", "BUG", "Bug", "CHORE", "Other", "decision")
TITLE_LIMIT = 110
_TAG = re.compile(r"^\[(?:" + "|".join(TITLE_TAGS) + r")\]\s*:?\s*")


class PlanError(Exception):
    """A plan file the skill cannot use; the message names the file and what is wrong."""


def clean_title(title):
    """The title without a leading tag word, cut at a space to 110 characters with ``...``."""
    text = _TAG.sub("", title.strip(), count=1).strip()
    if len(text) <= TITLE_LIMIT:
        return text
    head = text[: TITLE_LIMIT - 2]
    space = head.rfind(" ")
    return (head[:space] if space > 0 else head[: TITLE_LIMIT - 3]).rstrip() + "..."


def _json(run, rel):
    try:
        data = json.loads((run / rel).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise PlanError(f"{rel} is missing") from None
    except (OSError, ValueError):
        raise PlanError(f"{rel} cannot be read as JSON") from None
    if not isinstance(data, dict):
        raise PlanError(f"{rel} is not a JSON object")
    return data


def _get(obj, key, kind, where):
    if not isinstance(obj, dict) or key not in obj:
        raise PlanError(f"{where} has no {key}")
    value = obj[key]
    if not isinstance(value, kind) or isinstance(value, bool):
        raise PlanError(f"{where}: {key} has the wrong type")
    return value


def _keys(run):
    """Story key -> (repository, number) from ``keys.tsv``."""
    try:
        lines = (run / "keys.tsv").read_text(encoding="utf-8").split("\n")
    except OSError:
        raise PlanError("keys.tsv is missing") from None
    header = lines[0].split("\t")
    if not {"key", "repo", "number"} <= set(header):
        raise PlanError("keys.tsv has no key, repo and number columns")
    found = {}
    for line in lines[1:]:
        if not line.strip():
            continue
        row = dict(zip(header, line.split("\t")))
        if not RE_REPO.fullmatch(row.get("repo", "")) or not RE_NUMBER.fullmatch(
            row.get("number", "")
        ):
            raise PlanError("keys.tsv has a repository or number of an unknown form")
        found[row["key"]] = (row["repo"], row["number"])
    return found


def read_plan(plan_run, iteration_id):
    """The projection of a planning run: iteration, people, features, tasks (one feature and one person each)
    and stories (``Owner/Repo#N``, cleaned title, url)."""
    run = Path(plan_run)
    if not run.is_dir():
        raise PlanError("the planning run folder does not exist")
    facts = _get(_json(run, "facts.json"), "iteration", dict, "facts.json")
    found_id = _get(facts, "id", str, "facts.json iteration")
    if found_id != iteration_id:
        raise PlanError("facts.json holds another iteration id than --iteration")
    end = facts.get("end")
    if end is not None and not (isinstance(end, str) and RE_DATE.fullmatch(end)):
        raise PlanError("facts.json iteration.end is not a yyyy-mm-dd date")
    config = _json(run, "config.lock.json")
    people = [
        {k: _get(p, k, str, "config.lock.json people") for k in ("id", "name", "role")}
        for p in _get(config, "people", list, "config.lock.json")
    ]
    names = {
        _get(f, "id", str, "config.lock.json features"): _get(
            f, "name", str, "config.lock.json features"
        )
        for f in _get(config, "features", list, "config.lock.json")
    }
    names.setdefault(
        "other", "Other"
    )  # the planning skill's own bucket for work that fits no feature
    plan = _json(run, "plan/map.json")
    repos, rows = _keys(run), _get(plan, "stories", dict, "plan/map.json")
    features = []
    for entry in _get(plan, "features", list, "plan/map.json"):
        fid = _get(entry, "id", str, "plan/map.json features")
        if not _get(entry, "stories", list, "plan/map.json features"):
            continue
        if fid not in names:
            raise PlanError("config.lock.json has no name for a feature of the plan")
        features.append({"id": fid, "name": names[fid]})
    person_ids, feature_ids = {p["id"] for p in people}, {f["id"] for f in features}
    tasks, stories, seen, refs = [], [], set(), set()
    for entry in _get(plan, "tasks", list, "plan/map.json"):
        tid = _get(entry, "id", str, "plan/map.json tasks")
        feature = _get(entry, "feature", str, "plan/map.json tasks")
        person = _get(entry, "person", str, "plan/map.json tasks")
        if feature not in feature_ids or person not in person_ids:
            raise PlanError(
                f"plan/map.json: task {tid} names an unknown feature or person"
                f" ({feature}, {person})"
            )
        task_refs = []
        for theme in _get(entry, "themes", list, "plan/map.json tasks"):
            for key in _get(theme, "stories", list, "plan/map.json themes"):
                if key in seen:
                    raise PlanError(f"plan/map.json: story {key} is on two tasks")
                if key not in rows or key not in repos:
                    raise PlanError(
                        f"plan/map.json: task {tid} holds unknown story {key}"
                    )
                repo, number = repos[key]
                ref = f"{repo}#{number}"
                if ref in refs:
                    raise PlanError(f"keys.tsv: two story keys name one issue ({ref})")
                seen.add(key)
                refs.add(ref)
                task_refs.append(ref)
                stories.append(
                    {
                        "ref": ref,
                        "title": clean_title(
                            _get(rows[key], "title", str, "plan/map.json stories")
                        ),
                        "url": f"https://github.com/{repo}/issues/{number}",
                    }
                )
        tasks.append(
            {"id": tid, "feature": feature, "person": person, "stories": task_refs}
        )
    if set(rows) != seen:
        raise PlanError("plan/map.json: a story is on no task")
    return {
        "iteration_id": found_id,
        "title": _get(facts, "title", str, "facts.json iteration"),
        "start": _get(facts, "start", str, "facts.json iteration"),
        "end": end,
        "time_zone": _get(config, "time_zone", str, "config.lock.json"),
        "people": people,
        "features": features,
        "tasks": tasks,
        "stories": stories,
    }


def _prev_story(repo, number, owner, title, url):
    return {
        "ref": f"{repo}#{number}",
        "repo": repo,
        "number": number,
        "owner": owner if isinstance(owner, str) else None,
        "title": clean_title(title) if isinstance(title, str) else "",
        "url": url
        if isinstance(url, str)
        else f"https://github.com/{repo}/issues/{number}",
    }


def read_handoff(folder):
    """The stories of a published handoff folder (``stories.json``, a list of rows with ``number`` (the planning
    skill's name), ``num``, ``issue`` or ``key`` as a whole number, ``repo``, ``owner``, and optionally ``title``
    and ``url``). A row with no number or no repository is listed in ``warnings``."""
    base = Path(folder)
    if not base.is_dir():
        raise PlanError("the previous handoff folder does not exist")
    try:
        rows = json.loads((base / "stories.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise PlanError("the previous handoff has no stories.json") from None
    except (OSError, ValueError):
        raise PlanError(
            "the previous handoff's stories.json cannot be read as JSON"
        ) from None
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise PlanError("the previous handoff's stories.json is not a list of stories")
    stories, warnings = [], []
    for row in rows:
        number = next(
            (
                row[k]
                for k in ("number", "num", "issue", "key")
                if type(row.get(k)) is int and row[k] >= 0
            ),
            None,
        )
        repo = row.get("repo")
        if number is None or not (isinstance(repo, str) and RE_REPO.fullmatch(repo)):
            warnings.append(
                "a story of the previous handoff has no issue number or repository"
            )
            continue
        stories.append(
            _prev_story(
                repo, number, row.get("owner"), row.get("title"), row.get("url")
            )
        )
    return {"stories": stories, "warnings": warnings}


def previous_from_plan(projection):
    """The previous stories of an earlier run's plan projection; a story's owner is its task's person name."""
    names = {p["id"]: p["name"] for p in projection["people"]}
    owner = {
        r: names.get(t["person"]) for t in projection["tasks"] for r in t["stories"]
    }
    stories = []
    for story in projection["stories"]:
        repo, _, number = story["ref"].rpartition("#")
        stories.append(
            _prev_story(
                repo, int(number), owner.get(story["ref"]), story["title"], story["url"]
            )
        )
    return {"stories": stories, "warnings": []}
