"""Planning run folders for the tests of ``lib/inputs.py`` and the later steps. Not a test module.

``build_planning_run`` writes a made-up planning run in the shape of ``READ_CONTRACT`` (the shape the planning
skill's first increment really writes: a replay of it checks that in ``test_inputs_contract.py``).
``build_iteration4_shaped`` builds one with the shape of the published Iteration 4 plan (5 features, 12 tasks, 129
stories, 3 people) from ``fixtures/planning/iteration4-shape.json``. ``build_real_i1_run`` runs the planning skill
itself, offline, in a child process (``planrun_replay.py``), and returns its run folder.

Every id, name, login and url built here is made up. The folders are written under the caller's ``tmp_path``.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

from .guard import GUARDED
from .loader import FIXTURES, REPO, load_lib

inputs = load_lib("inputs")

SHAPE_FILE = FIXTURES / "planning" / "iteration4-shape.json"
REPLAY = Path(__file__).resolve().parent / "planrun_replay.py"
REPO_NAME = "sample-org/web"
KEY_PREFIX = "WEB"
HASH = "ab" * 32  # a made-up input hash for the wave records
ITERATION = {
    "id": "iter-four",
    "title": "Iteration 4",
    "start": "2027-01-04",
    "end": "2027-01-15",
}
SPEC = {
    "people": [
        {"id": "ana", "name": "Ana", "role": "approver"},
        {"id": "ben", "name": "Ben", "role": "member"},
    ],
    "features": [
        {"id": "alpha", "name": "Alpha work"},
        {"id": "beta", "name": "Beta work"},
    ],
    "tasks": [
        {
            "id": "alpha-ana",
            "feature": "alpha",
            "person": "ana",
            "stories": ["[BUG]: first story", "second story"],
        },
        {
            "id": "alpha-ben",
            "feature": "alpha",
            "person": "ben",
            "stories": ["third story"],
        },
        {
            "id": "beta-ben",
            "feature": "beta",
            "person": "ben",
            "stories": ["[Feature] fourth story", "fifth story"],
        },
    ],
}
KEYS_COLUMNS = (
    "key repo repo_node_id number issue_node_id state title assignees board_item_id iteration"
).split()


class RealRunUnavailable(Exception):
    """The real planning run could not be made offline; the message is the exact reason."""


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _dump(path, obj):
    _write(path, json.dumps(obj, indent=2, sort_keys=True) + "\n")


def write_approval(run):
    """Make ``approvals.tsv`` hold one plan approval row for the plan hash as it is now (the plan was approved)."""
    run = Path(run)
    current = inputs.plan_hash(run)
    line = f"approved ap-{run.name}-plan-{current[:12]}"
    header = "id time approver plan_code plan_hash line channel relayed_by without no_publish accept_findings"
    row = [
        "A1",
        "at-a-time",
        "ana",
        current[:12],
        current,
        line,
        "chat",
        "",
        "",
        "no",
        "",
    ]
    _write(
        run / "approvals.tsv", "\t".join(header.split()) + "\n" + "\t".join(row) + "\n"
    )


def edit_json(run, rel, change, approve=True):
    """Change one JSON file of the run with ``change(data)`` and, by default, approve the plan again as it now is."""
    path = Path(run) / rel
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    _dump(path, data)
    if approve:
        write_approval(run)


def _stories_and_tasks(spec):
    """Number the stories 1, 2, ... across the tasks; return the map's stories and tasks and the keys rows."""
    stories, tasks, rows, number = {}, [], [], 0
    for task in spec["tasks"]:
        keys = []
        for title in task["stories"]:
            number += 1
            key = f"{KEY_PREFIX}-{number}"
            keys.append(key)
            stories[key] = {
                "feature": task["feature"],
                "owner": task["person"],
                "task": task["id"],
                "title": title,
            }
            rows.append(
                [key, REPO_NAME, "R_web", str(number), f"I_{number}", "open", title]
                + [task["person"], f"item-{number}", "Iteration 4"]
            )
        tasks.append(
            {
                "feature": task["feature"],
                "id": task["id"],
                "person": task["person"],
                "stories": len(keys),
                "themes": [{"theme": f"theme of {task['id']}", "stories": keys}],
            }
        )
    return stories, tasks, rows


def build_planning_run(
    dest,
    spec=None,
    iteration=None,
    *,
    first_line="Status: incomplete",
    unbuilt=(8, 11, 12),
    approve=True,
):
    """A made-up planning run in the contract shape, at ``dest``; returns ``dest``.

    ``spec`` holds ``people``, ``features`` and ``tasks`` (each task: id, feature, person, story titles); the stories
    are numbered from 1 in task order. Waves 0 to 7 and 10 get a state record (an ``ok`` status), wave 9 the ``qa.plan``
    entry, the waves in ``unbuilt`` a record line. ``approve`` adds the plan approval row. An ``end`` of None in
    ``iteration`` leaves the end date out of ``facts.json``.
    """
    run = Path(dest)
    spec = spec or SPEC
    iteration = dict(ITERATION if iteration is None else iteration)
    stories, tasks, rows = _stories_and_tasks(spec)
    run.mkdir(parents=True, exist_ok=True)

    lines = [
        first_line,
        "# Iteration plan run record",
        "",
        "## Not built in this version",
    ]
    lines += [f"wave {n} not built in this version" for n in unbuilt]
    _write(run / "record.md", "\n".join(lines) + "\n")
    waves = {
        str(n): {"input_hash": HASH, "output_hash": HASH, "status": "ok", "verbs": {}}
        for n in (0, 1, 2, 3, 4, 5, 6, 7, 10)
        if n not in unbuilt
    }
    plan_review = {"ledger": "qa/plan-ledger.json", "loop_hash": HASH, "round": 1}
    _dump(
        run / "state.json",
        {"run_id": run.name, "waves": waves, "qa": {"plan": plan_review}},
    )
    facts = {k: v for k, v in iteration.items() if v is not None}
    _dump(run / "facts.json", {"iteration": facts})
    _dump(
        run / "config.lock.json",
        {
            "people": [dict(p, status="active") for p in spec["people"]],
            "features": [
                dict(f, meaning="what it means", themes=[]) for f in spec["features"]
            ],
            "time_zone": "UTC",
            "writer": spec["people"][0]["id"],
        },
    )
    _write(
        run / "keys.tsv",
        "\t".join(KEYS_COLUMNS) + "\n" + "".join("\t".join(r) + "\n" for r in rows),
    )
    _write(run / "apply-plan.tsv", "key\twrite\nWEB-1\tboard-add\n")
    _write(run / "cards" / "batch-01.md", "Status: complete\n## WEB-1\nA card.\n")
    by_feature = {f["id"]: [] for f in spec["features"]}
    for key, story in stories.items():
        by_feature[story["feature"]].append(key)
    _dump(
        run / "plan" / "map.json",
        {
            "schema": "iteration-plan-map/1",
            "iteration": iteration["title"],
            "features": [
                {
                    "id": fid,
                    "stories": keys,
                    "tasks": [t["id"] for t in tasks if t["feature"] == fid],
                }
                for fid, keys in by_feature.items()
            ],
            "tasks": tasks,
            "stories": stories,
        },
    )
    if approve:
        write_approval(run)
    return run


def build_iteration4_shaped(dest):
    """A planning run with 5 features, 12 tasks and 129 stories over three made-up people; returns ``dest``."""
    shape = json.loads(SHAPE_FILE.read_text(encoding="utf-8"))
    tasks, order = {}, []
    for feature in shape["features"]:
        for theme in feature["themes"]:
            tid = f"{feature['id']}-{theme['owner']}"
            if tid not in tasks:
                tasks[tid] = {
                    "id": tid,
                    "feature": feature["id"],
                    "person": theme["owner"],
                    "stories": [],
                }
                order.append(tid)
            tasks[tid]["stories"] += [
                f"{theme['name']} story {i}" for i in range(theme["stories"])
            ]
    spec = {
        "people": [{k: p[k] for k in ("id", "name", "role")} for p in shape["people"]],
        "features": [{"id": f["id"], "name": f["name"]} for f in shape["features"]],
        "tasks": [tasks[t] for t in order],
    }
    return build_planning_run(dest, spec)


def build_real_i1_run(dest):
    """Replay the planning skill's first increment offline under ``dest``, record the plan approval with its own verb
    ``ruling approve``, and return the run folder. Raises ``RealRunUnavailable`` (with the exact reason) when the
    replay does not reach the approval brief.

    The replay runs in a child process, so the planning skill's package ``lib`` never meets this skill's in
    ``sys.modules``. See ``planrun_replay.py`` for what it plays and the one thing it changes (the planning clock).
    """
    env = {k: v for k, v in os.environ.items() if k not in GUARDED}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        done = subprocess.run(
            [sys.executable, str(REPLAY), str(dest), str(REPO)],
            cwd=dest,
            env=env,
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RealRunUnavailable(f"the planning replay did not start: {exc}") from None
    marker = [ln for ln in done.stdout.splitlines() if ln.startswith("PLANRUN ")]
    if done.returncode != 0 or not marker:
        tail = " | ".join((done.stderr or done.stdout).strip().splitlines()[-3:])
        raise RealRunUnavailable(
            f"the planning replay did not reach the approval brief offline (exit {done.returncode}): {tail}"
        )
    return Path(json.loads(marker[-1][len("PLANRUN ") :])["run"])
