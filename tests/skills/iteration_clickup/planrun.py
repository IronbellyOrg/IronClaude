"""Planning run folders for the tests. Not a test module.

``build_planning_run`` writes a made-up planning run with the four files the skill reads (``facts.json``,
``config.lock.json``, ``plan/map.json``, ``keys.tsv``). ``build_iteration4_shaped`` builds one with the shape of the
published Iteration 4 plan (5 features, 12 tasks, 129 stories, 3 people) from ``fixtures/planning/iteration4-shape.json``.
Every id, name and url built here is made up.
"""

import json
from pathlib import Path

from .loader import FIXTURES

SHAPE_FILE = FIXTURES / "planning" / "iteration4-shape.json"
REPO_NAME = "sample-org/web"
ITERATION = {
    "id": "iter-four",
    "title": "Iteration 4",
    "start": "2027-01-04",
    "end": "2027-01-15",
}
SPEC = {
    "people": [
        {"id": "ceri", "name": "Ceri", "role": "approver"},
        {"id": "rhea", "name": "Rhea", "role": "member"},
    ],
    "features": [
        {"id": "alpha", "name": "Alpha work"},
        {"id": "beta", "name": "Beta work"},
    ],
    "tasks": [
        {
            "id": "alpha-ceri",
            "feature": "alpha",
            "person": "ceri",
            "stories": ["[BUG]: first story", "second story"],
        },
        {
            "id": "alpha-rhea",
            "feature": "alpha",
            "person": "rhea",
            "stories": ["third story"],
        },
        {
            "id": "beta-rhea",
            "feature": "beta",
            "person": "rhea",
            "stories": ["[Feature] fourth story"],
        },
    ],
}


def _dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def build_planning_run(dest, spec=None, iteration=None, first_number=1):
    """A made-up planning run at ``dest``; stories are numbered from ``first_number`` in task order."""
    run, spec = Path(dest), spec or SPEC
    iteration = dict(ITERATION if iteration is None else iteration)
    stories, tasks, rows, number = {}, [], [], first_number - 1
    for task in spec["tasks"]:
        keys = []
        for title in task["stories"]:
            number += 1
            key = f"WEB-{number}"
            keys.append(key)
            stories[key] = {"task": task["id"], "title": title}
            rows.append(f"{key}\t{REPO_NAME}\t{number}")
        tasks.append(
            {
                "id": task["id"],
                "feature": task["feature"],
                "person": task["person"],
                "themes": [{"theme": f"theme of {task['id']}", "stories": keys}],
            }
        )
    _dump(
        run / "facts.json",
        {"iteration": {k: v for k, v in iteration.items() if v is not None}},
    )
    _dump(
        run / "config.lock.json",
        {"people": spec["people"], "features": spec["features"], "time_zone": "UTC"},
    )
    (run / "keys.tsv").write_text(
        "key\trepo\tnumber\n" + "\n".join(rows) + "\n", encoding="utf-8"
    )
    _dump(
        run / "plan" / "map.json",
        {
            "features": [
                {
                    "id": f["id"],
                    "stories": [
                        k
                        for t in tasks
                        if t["feature"] == f["id"]
                        for th in t["themes"]
                        for k in th["stories"]
                    ],
                }
                for f in spec["features"]
            ],
            "tasks": tasks,
            "stories": stories,
        },
    )
    return run


def build_iteration4_shaped(dest):
    """A planning run with 5 features, 12 tasks and 129 stories over three made-up people."""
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
