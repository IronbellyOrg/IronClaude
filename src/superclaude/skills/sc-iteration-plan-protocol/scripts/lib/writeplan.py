"""Wave 10, `plan-writes` (design 7.1 and 11.1, read side only): `apply-plan.tsv`, one row per write the release would make.

A row is one of three things, told apart by its columns and never by a Status line:
 - a write: `observed before` differs from `desired` and is a value the release may write over (empty; for the Status also `Backlog`);
 - a re-read: `observed before` equals `desired`, so `apply` reads the piece again and writes nothing;
 - a left-alone row: the piece is set to another value (`blocks approved` is `yes` or `no`); `apply` never writes it.
The skill never overwrites a set value (D27). Nothing here reaches GitHub; the facts come from the live read and the run's files.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path

from . import keys as keymod
from . import render, selection, state, tables
from . import rulings as rulings_mod
from .live import NO_ITERATION, NOT_ON_BOARD

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "release-pieces.json", encoding="utf-8") as _fh:
    RELEASE = json.load(_fh)
with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
    THRESHOLDS = json.load(_fh)

ORDER = {
    "board-add": 1,
    "iteration": 2,
    "assignee-remove": 3,
    "assignee-add": 3,
    "trigger-label": 5,
    "pipeline": 6,
    "status": 7,
    "approved": 8,
}  # design 11.1: 4 is the blocked-by kinds
SEQUENCE = {
    kind: n for n, kind in enumerate(RELEASE["write_order_per_story"])
}  # within one order number a removal sorts before the add that requires it
PROJECT_KINDS = ("board-add", "iteration", "pipeline", "status")
LABEL_CAP = THRESHOLDS["watcher"]["trigger_label_warn_per_login"]


@dataclass
class Inputs:
    cfg: dict
    facts: dict
    stories: dict  # key -> story of plan/map.json (owner, rank ...)
    cards: dict
    rulings: list
    live: dict  # key -> row of the live read (live-read.tsv)
    owner_counts: dict  # person id -> open trigger-labelled issues now
    selection_rows: dict  # key -> selection.tsv row
    generation: int = 0
    iteration: str = ""


@dataclass
class Plan:
    rows: list = field(default_factory=list)
    start_left: list = field(
        default_factory=list
    )  # "<key>: start left to a person: ..."
    escalations: list = field(
        default_factory=list
    )  # what a person must do before the plan is complete
    deferred: list = field(
        default_factory=list
    )  # stories made manual by the trigger-label cap


def latest(rows: list, kind: str, key: str):
    return selection.latest(rows, (kind,), key)


def repo_of(inp: Inputs, key: str) -> dict:
    prefix = keymod.parse_key(key)[0]
    return next(r for r in inp.cfg["repositories"] if r["key"] == prefix)


def person_of(inp: Inputs, key: str) -> dict:
    return next(p for p in inp.cfg["people"] if p["id"] == inp.stories[key]["owner"])


# ---------------------------------------------------------------- route, status, level
def base_route(inp: Inputs, key: str) -> str:
    """The route before the cap: the owner's setting, a `launch` ruling over it, and `manual` whatever either says for a repository that is
    not watched or not watcher-ready."""
    info = inp.facts["repositories"].get(keymod.parse_key(key)[0]) or {}
    if not (info.get("watched") and info.get("watcher_ready")) or not inp.cfg.get(
        "release"
    ):
        return "manual"
    ruled = latest(inp.rulings, "launch", key)
    return ruled["value"] if ruled else person_of(inp, key).get("launch", "watcher")


def status_word(inp: Inputs, key: str) -> str:
    ruled = latest(inp.rulings, "release-status", key)
    return ruled["value"] if ruled else inp.cfg["release"]["status_word"]


def pipeline_level(inp: Inputs, key: str) -> tuple:
    """(level, closed reason): the seven rules of design 7.1, first match wins, `Full Submit` only by ruling, never `None`."""
    ruled = latest(inp.rulings, "pipeline", key)
    if ruled:
        return ruled["value"], "pipeline-ruling"
    card, live = inp.cards[key], inp.live[key]
    levels = RELEASE["level_words"]
    if (
        selection.gate_kind(card) != "none"
        or card.get("architecture-change", "none") != "none"
    ):
        return levels["worktree"], "needs-plan-approval"
    if (
        not card.get("kind")
        or not card.get("size")
        or live.get("complexity") == "unknown"
    ):
        return (
            levels["worktree"],
            "facts-unreadable",
        )  # checked before the bug rule, as the claim checks unreadable facts first
    if card["kind"] == "bug-fix":
        return levels["full"], "bug"
    if live.get("complexity") == "Complex" or card["size"] in ("L", "XL"):
        return levels["worktree"], "complex-or-large-feature"
    return levels["full"], "feature"


# ---------------------------------------------------------------- rows
def action_id(inp: Inputs, key: str, kind: str, desired: str) -> str:
    return (
        "a-"
        + hashlib.sha256(
            f"{inp.generation}|{key}|{kind}|{desired}".encode()
        ).hexdigest()[:10]
    )


class _Access:
    """The one fact `selection.effective_access` reads besides the config: the live access of each person."""

    def __init__(self, inp: Inputs):
        self.live_access = inp.facts.get("people_access") or {}


def make_row(
    inp: Inputs,
    key: str,
    kind: str,
    field_name: str,
    desired: str,
    observed: str,
    requires: list,
    reason: str,
    route: str,
    blocks: str = "",
) -> dict:
    repo = repo_of(inp, key)
    if kind in PROJECT_KINDS:
        restricted = {"no": "yes", "yes": "no"}.get(
            inp.facts.get("project_write", "unknown"), ""
        )  # unknown stays blank
    else:
        writer = next(
            p for p in inp.cfg["people"] if p["id"] == inp.facts["writer"]["person"]
        )
        restricted = (
            "no"
            if selection.effective_access(_Access(inp), writer, repo["key"]) == "write"
            else "yes"
        )
    return {
        "action id": action_id(inp, key, kind, desired),
        "story key": key,
        "repository": repo["repo"],
        "issue": str(keymod.parse_key(key)[1]),
        "kind": kind,
        "field": field_name,
        "desired": desired,
        "observed before": observed,
        "requires": ",".join(requires),
        "order": str(ORDER[kind]),
        "reason": reason,
        "launch": route,
        "restricted": restricted,
        "blocks approved": blocks,
    }


def classify(row: dict) -> str:
    """`left-alone`, `re-read` or `write`."""
    if row["blocks approved"]:
        return "left-alone"
    return "re-read" if row["observed before"] == row["desired"] else "write"


def piece(
    inp: Inputs,
    key: str,
    kind: str,
    field_name: str,
    desired: str,
    observed: str,
    requires: list,
    reason: str,
    route: str,
    writable: tuple = ("",),
    blocks_if_other: str = "yes",
) -> dict:
    """One piece: a write when the current value is one the release may write over, a re-read when it is the planned value, else left alone."""
    blocks = "" if observed == desired or observed in writable else blocks_if_other
    return make_row(
        inp, key, kind, field_name, desired, observed, requires, reason, route, blocks
    )


def story_rows(inp: Inputs, key: str, route: str, plan: Plan) -> list:
    live, owner = inp.live[key], person_of(inp, key)
    enabled = inp.cfg.get("writes", {})

    def on(kind: str) -> bool:
        return enabled.get(kind, True)

    def ids(rows: list) -> list:
        return [r["action id"] for r in rows]

    rows: list = []
    board_rows, iter_rows = [], []
    if on("board-add"):  # 1
        onboard = live["board_value"] != NOT_ON_BOARD
        board_rows = [
            make_row(
                inp,
                key,
                "board-add",
                "Project item",
                "on the board",
                "on the board" if onboard else "",
                [],
                "board",
                route,
            )
        ]
    if on(
        "iteration"
    ):  # 2: a set Iteration is never overwritten here; a `move` ruling's own row (move_rows) is the one exception
        bv = live["board_value"]
        observed = "" if bv in (NOT_ON_BOARD, NO_ITERATION, "") else bv
        iter_rows = [
            piece(
                inp,
                key,
                "iteration",
                inp.cfg["iteration_field"],
                inp.iteration,
                observed,
                ids(board_rows),
                "iteration",
                route,
                blocks_if_other="no",
            )
        ]
        if classify(iter_rows[0]) == "left-alone" and inp.selection_rows[key][
            "reason"
        ] in ("carried-over", "owner-added"):
            plan.escalations.append(
                f"{key}: move {key} to {render.untrusted_title(inp.iteration)} on the board; otherwise the next plan selects it out as `other-iteration`"
            )
    rows += board_rows + iter_rows

    now = [
        a for a in live["assignees"].split(",") if a
    ]  # 3: ruled removals first, then the owner's add only when nobody remains
    ruled = {
        r["value"].lower()
        for r in inp.rulings
        if r["kind"] == "assignee-remove" and r["key"] == key
    }
    removals = (
        [
            make_row(
                inp,
                key,
                "assignee-remove",
                "assignee",
                f"without {a}",
                a,
                [],
                "assignee-remove-ruling",
                route,
            )
            for a in now
            if a.lower() in ruled
        ]
        if on("assignee-remove")
        else []
    )  # observed is the login, desired says it is gone: a write, never a re-read
    planned_out = {
        r["observed before"].lower() for r in removals
    }  # only the removals this plan makes: a switched-off kind removes nobody
    remaining = [a for a in now if a.lower() not in planned_out]
    assigns = []
    if on("assignee-add"):
        if not remaining:
            reason = (
                "owner-add-after-ruled-removals"
                if len(remaining) != len(now)
                else "owner-add"
            )
            assigns = [
                make_row(
                    inp,
                    key,
                    "assignee-add",
                    "assignee",
                    owner["login"],
                    "",
                    ids(removals),
                    reason,
                    route,
                )
            ]
        elif [a.lower() for a in remaining] == [owner["login"].lower()]:
            assigns = [
                make_row(
                    inp,
                    key,
                    "assignee-add",
                    "assignee",
                    owner["login"],
                    owner["login"],
                    ids(removals),
                    "owner",
                    route,
                )
            ]  # the configured spelling: GitHub's letter case does not make it a write
        else:
            assigns = [
                make_row(
                    inp,
                    key,
                    "assignee-add",
                    "assignee",
                    owner["login"],
                    ",".join(remaining),
                    ids(removals),
                    "other-assignee",
                    route,
                    "yes",
                )
            ]
    rows += removals + assigns

    if route != "watcher":
        return rows
    if live[
        "approved"
    ]:  # already approved, or an approval that cannot be read: none of the four pieces
        plan.start_left.append(
            f"{key}: start left to a person: already approved ({'the approval cannot be read' if live['approved'] == 'unknown' else 'approved'}); "
            "it gets no label, Pipeline, Status or approved row"
        )
        return rows
    label = inp.cfg["release"]["trigger_label"]
    label_rows = (
        [
            make_row(
                inp,
                key,
                "trigger-label",
                "label",
                label,
                label if label in live["labels"].split(",") else "",
                ids(removals + assigns),
                "trigger-label",
                route,
            )
        ]
        if on("trigger-label")
        else []
    )
    level, why = pipeline_level(inp, key)
    pipe_row = piece(
        inp,
        key,
        "pipeline",
        inp.cfg["release"]["pipeline_field"],
        level,
        live["pipeline"],
        ids(board_rows),
        why,
        route,
    )
    pipe_rows = [pipe_row] if on("pipeline") else []
    word = status_word(inp, key)
    stat_row = piece(
        inp,
        key,
        "status",
        inp.cfg["release"]["status_field"],
        RELEASE["status_words"][word],
        live["status"],
        ids(pipe_rows),
        "status",
        route,
        writable=("", "Backlog"),
    )
    stat_rows = [stat_row] if on("status") else []
    rows += label_rows + pipe_rows + stat_rows
    # a switched-off piece is not planned, but a value it leaves on the issue still blocks `approved`
    unwritten = [
        r for r, kept in ((pipe_row, pipe_rows), (stat_row, stat_rows)) if not kept
    ]

    blockers = []  # the approved row, only when every condition plan-writes can see holds
    for r in rows + unwritten:
        if r["blocks approved"] == "yes":
            if r["kind"] == "assignee-add":
                leaving = {
                    p["login"].lower()
                    for p in inp.cfg["people"]
                    if p["status"] in ("leaving", "left")
                }
                who = (
                    "is still assigned and is not the owner"
                    if any(
                        a.lower() in leaving for a in r["observed before"].split(",")
                    )
                    else "is assigned beside or instead of the owner"
                )
                blockers.append(
                    f"{render.untrusted_title(r['observed before'])} {who}; ruling `assignee-remove` would clear it"
                )
            else:
                blockers.append(
                    f"the {r['kind']} is already set to {render.untrusted_title(r['observed before'])}; the plan wanted {render.untrusted_title(r['desired'])}; left alone"
                )
    if not on("assignee-add") and [a.lower() for a in remaining] != [
        owner["login"].lower()
    ]:  # no add row can judge the assignee, so the blocker is stated here
        blockers.append(
            "the assignee write is switched off and the issue is not assigned to its owner alone"
        )
    if word == "backlog":
        blockers.append("its planned Status is backlog (it keeps its watcher route)")
    if live["open_blockers"]:
        blockers.append(f"waits for {live['open_blockers'].replace(',', ', ')}")
    if live["blocker_read"] == "unknown":
        blockers.append("waits for a blocker check that could not run")
    opens = [
        p.split(":")[0] for p in live["hard_prereqs"].split(",") if p.endswith(":open")
    ]
    if opens:
        blockers.append(f"waits for {', '.join(opens)}")
    if inp.stories[key]["owner"] == inp.facts["writer"]["person"]:
        blockers.append("its owner is the writer, who cannot approve their own story")
    if live["approver_rule"] != "yes":
        blockers.append(
            f"the repository's approver rule is {live['approver_rule'] or 'unknown'}"
        )
    if blockers:
        plan.start_left += [f"{key}: start left to a person: {b}" for b in blockers]
    elif on("approved"):
        rows.append(
            make_row(
                inp,
                key,
                "approved",
                inp.cfg["release"]["approved_field"],
                inp.cfg["release"]["approved_option"],
                "",
                ids(rows),
                "approve",
                route,
            )
        )
    return rows


def move_rows(inp: Inputs, key: str, title: str) -> list:
    """The rows of a `move` ruling: the one Iteration write the plan makes over a set value, and the board add it needs when the issue is not on the board.

    The story is out of the plan, so it gets no other row and never an `approved` row; its route is `manual`. The plan does not check the title:
    `apply` finds the iteration by name on the board and journals the row `failed` when none matches."""
    enabled = inp.cfg.get("writes", {})
    if not enabled.get("iteration", True):
        return []
    bv = inp.live[key]["board_value"]
    board_rows = (
        [
            make_row(
                inp,
                key,
                "board-add",
                "Project item",
                "on the board",
                "on the board" if bv != NOT_ON_BOARD else "",
                [],
                "board",
                "manual",
            )
        ]
        if enabled.get("board-add", True)
        else []
    )
    observed = "" if bv in (NOT_ON_BOARD, NO_ITERATION, "") else bv
    return board_rows + [
        make_row(
            inp,
            key,
            "iteration",
            inp.cfg["iteration_field"],
            title,
            observed,
            [r["action id"] for r in board_rows],
            "move-ruling",
            "manual",
        )
    ]


def routes(inp: Inputs) -> tuple:
    """(key -> route, deferred keys): labels are planned only up to the cap per owner, in plan order; the stories beyond are `manual` for the run."""
    out, deferred, added = {}, [], {}
    label = (inp.cfg.get("release") or {}).get("trigger_label", "")
    for key in sorted(inp.stories, key=lambda k: inp.stories[k]["rank"]):
        route = base_route(inp, key)
        if (
            route == "watcher"
            and inp.live[key]["state"] == "open"
            and not inp.live[key]["approved"]
        ):
            owner = inp.stories[key]["owner"]
            if label not in inp.live[key]["labels"].split(","):
                if inp.owner_counts.get(owner, 0) + added.get(owner, 0) >= LABEL_CAP:
                    route = "manual"
                    deferred.append(key)
                else:
                    added[owner] = added.get(owner, 0) + 1
        out[key] = route
    return out, deferred


def build(inp: Inputs) -> Plan:
    plan = Plan()
    route_of, plan.deferred = routes(inp)
    moves = selection.iteration_moves(inp.rulings, inp.cfg)
    for key in sorted(inp.stories, key=keymod.parse_key):
        if (
            inp.live[key]["state"] == "open" and key not in moves
        ):  # a closed issue gets no row: `apply` would skip it; a moved story is out of the plan
            plan.rows += story_rows(inp, key, route_of[key], plan)
    for key in sorted(moves, key=keymod.parse_key):
        if key in inp.live and inp.live[key]["state"] == "open":
            plan.rows += move_rows(inp, key, moves[key])
    plan.rows.sort(
        key=lambda r: (
            keymod.parse_key(r["story key"]),
            int(r["order"]),
            SEQUENCE[r["kind"]],
            r["action id"],
        )
    )
    plan.start_left = sorted(set(plan.start_left))
    plan.escalations = sorted(set(plan.escalations + plan.start_left))
    return plan


def load_inputs(
    run: state.Run, cfg: dict, facts: dict, live_rows: dict, owner_counts: dict
) -> Inputs:
    data = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
    sel = selection.load_inputs(run, cfg, facts)
    return Inputs(
        cfg=cfg,
        facts=facts,
        stories=data["stories"],
        cards=sel.cards,
        rulings=rulings_mod.read_effective(run),
        live=live_rows,
        owner_counts=owner_counts,
        selection_rows={
            r["key"]: r for r in tables.read(run.p("plan", "selection.tsv"))
        },
        generation=state.load_state(run)["generation"],
        iteration=facts["iteration"]["title"],
    )
