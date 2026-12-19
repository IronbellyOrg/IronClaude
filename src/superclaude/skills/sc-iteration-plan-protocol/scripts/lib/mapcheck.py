"""Wave 7, `check map`: the producer self-check of a built plan, run before any review.

Six checks catch a wrong plan. Each is a pure function of the map as data (`plan/map.json`), the run's files as `workmap.Inputs`
reads them, `PLAN.md` and any extra owner-facing texts handed in (the owner files are judged by `check handoffs`). Each returns a list of messages; `check` joins
them as (id, message) pairs, so a failure names the check that found it. Nothing here reaches GitHub.
"""

from __future__ import annotations

import re

from . import assignment, planrecord, render, selection, themes
from .workmap import LANE_KINDS, Inputs, people_by_id

VOCAB = selection.VOCAB
TIME_FIGURE = re.compile(
    r"(?i)\b\d+(?:\.\d+)?\s*(?:minutes?|mins?|hours?|hrs?|days?|weeks?|months?)\b|\b\d+\s*[hdw]\b(?!\w)"
)


def section(plan: str, n: int) -> str:
    m = re.search(rf"(?ms)^## {n}\. [^\n]*\n(.*?)(?=^## \d+\. |\Z)", plan)
    return m.group(1).strip() if m else ""


def selected(inp: Inputs) -> set:
    return {r["key"] for r in inp.selection_rows if r["in_out"] == "in"}


# ---------------------------------------------------------------- the six checks
def map_1(inp, data, plan, ov, run):
    """Every selected story is in exactly one task and has exactly one owner."""
    a, b, c = selected(inp), set(data["stories"]), set(inp.assignment)
    out = (
        []
        if a == b == c
        else [
            f"selected {len(a)}, map stories {len(b)}, assignment rows {len(c)} are not the same set"
        ]
    )
    held = [k for t in data["tasks"] for th in t["themes"] for k in th["stories"]]
    if sorted(held) != sorted(b):
        out.append(
            "the stories of the tasks are not the stories of the plan, each once"
        )
    live = {t["id"] for t in data["tasks"]}
    for k, s in data["stories"].items():
        if s["task"] not in live or not s["owner"]:
            out.append(f"{k} has no task or no owner")
    return out


def map_2(inp, data, plan, ov, run):
    """The owner of each story can write to its repository (and is active, with the capabilities its card needs)."""
    out, people = [], people_by_id(inp.cfg)
    helper = assignment.Inputs(
        sel=inp.sel, selected=[], shared_scope=set(), assignees=inp.assignees
    )
    for k, s in data["stories"].items():
        p = people[s["owner"]]
        if p["status"] != "active":
            out.append(f"{k} is owned by {p['name']}, who is {p['status']}")
        elif not assignment.is_candidate(helper, p, k):
            out.append(
                f"the owner of {k} has no write access or lacks a capability the card needs"
            )
    return out


def map_3(inp, data, plan, ov, run):
    """No dependency cycle, and every lane is in dependency order."""
    st = data["stories"]
    out = []
    cycle = themes.find_cycle(inp.edges)
    if cycle:
        out.append("the dependencies form a cycle: " + " -> ".join(cycle))
    for e in inp.edges:
        if (
            e["kind"] in LANE_KINDS
            and e["from"] in st
            and e["to"] in st
            and st[e["from"]]["owner"] == st[e["to"]]["owner"]
        ):
            a, b = st[e["from"]], st[e["to"]]
            if a["lane"] != b["lane"] or b["position"] >= a["position"]:
                out.append(f"{e['to']} must come before {e['from']} in one lane")
    return out


def map_4(inp, data, plan, ov, run):
    """Theme and feature membership agree with plan/map.json."""
    out = []
    configured = {f["id"] for f in inp.cfg["features"]} | {VOCAB["feature_other_id"]}
    by_theme = {}
    for t in data["themes"]:
        name, feature = t["theme"], t["feature"]
        if name in by_theme:
            out.append(f"theme {name} is in the record twice")
        by_theme[name] = feature
        if feature not in configured:
            out.append(f"theme {name} is in {feature!r}, which is no feature")
    for k, s in data["stories"].items():
        theme_feature = by_theme.get(s["theme"])
        if theme_feature != s["feature"]:
            out.append(
                f"{k} is in feature {s['feature']} but its theme is in {theme_feature}"
            )
    return out


def map_5(inp, data, plan, ov, run):
    """The counts and rows of PLAN.md (its sections 1 and 5) equal what plan/map.json says."""
    expected = planrecord.sections(inp, data)
    return [
        f"PLAN.md section {n} differs from plan/map.json (story, link, start line, lane, gate)"
        for n in (1, 5)
        if section(plan, n) != planrecord.finish(inp, expected[f"SECTION_{n}"]).strip()
    ]


def map_6(inp, data, plan, ov, run):
    """No time figure and no bare issue number in owner-facing text (and no dash wider than a hyphen)."""
    out = [
        f"{p} in {name}"
        for name, t in [("PLAN.md", plan), *ov.items()]
        for p in render.problems(t)
    ]
    reasons = [r["detail"] + " " + r["reason"] for r in inp.selection_rows]
    reasons += [r["detail"] for r in inp.assignment.values()]
    reasons += [r["reason"] for r in inp.sel.rulings]
    # A worker's own words (a card's fit-reason, a recommended answer) may quote a figure of the issue ("a 24 hour baseline", "a 5 minute
    # cadence"): that is a setting, not a time estimate. Only the plan's own reasons above are checked.
    for text in reasons:
        if TIME_FIGURE.search(text or ""):
            out.append(
                f"a time figure used as a reason: {TIME_FIGURE.search(text).group()}"
            )
    return out


CHECKS = [(f"MAP-{i}", globals()[f"map_{i}"]) for i in range(1, 7)]


def check(inp: Inputs, data: dict, plan: str, overviews: dict, run=None) -> list:
    """Every failure as (check id, message); an empty list is a clean map."""
    found = []
    for cid, fn in CHECKS:
        try:
            found += [(cid, msg) for msg in fn(inp, data, plan, overviews, run)]
        except (KeyError, IndexError, TypeError, ValueError, StopIteration) as exc:
            found.append(
                (cid, f"the check could not read the map: {type(exc).__name__} {exc}")
            )
    return found
