"""Wave 7, `check map` (REQ 7.6 MAP-1 to MAP-24, design 8 MAP-25 and MAP-26): the producer self-check, run before any review.

Every check is a pure function of the map as data (`plan/map.json`), the run's files as `workmap.Inputs` reads them, and the two owner-facing
texts (`PLAN.md`, `overview/<person id>.md`). Each returns a list of messages; `check` joins them as (id, message) pairs, so a failure names
the check that found it. Nothing here reaches GitHub, and no person, login or branch is named in this file.
"""

from __future__ import annotations

import re

from . import assignment, links, planrecord, render, rulings, selection
from . import keys as keymod
from .workmap import LANE_KINDS, Inputs, people_by_id, ref, safe

VOCAB = selection.VOCAB
TIME_FIGURE = re.compile(
    r"(?i)\b\d+(?:\.\d+)?\s*(?:minutes?|mins?|hours?|hrs?|days?|weeks?|months?)\b|\b\d+\s*[hdw]\b(?!\w)"
)
TIME_STAMP = re.compile(
    r"\b\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:?\d{2})?"
)
FEATURE_REASONS = ("listed", "meaning", "none", "approver-choice")


def section(plan: str, n: int) -> str:
    m = re.search(rf"(?ms)^## {n}\. [^\n]*\n(.*?)(?=^## \d+\. |\Z)", plan)
    return m.group(1).strip() if m else ""


def text_lines(plan: str, overviews: dict) -> list:
    return plan.split("\n") + [ln for t in overviews.values() for ln in t.split("\n")]


def all_text(plan: str, overviews: dict) -> str:
    return "\n".join([plan, *overviews.values()])


def selected(inp: Inputs) -> set:
    return {r["key"] for r in inp.selection_rows if r["in_out"] == "in"}


# ---------------------------------------------------------------- MAP-1 to MAP-8
def map_1(inp, data, plan, ov, run):
    a, b, c = selected(inp), set(data["stories"]), set(inp.assignment)
    return (
        []
        if a == b == c
        else [
            f"selected {len(a)}, map stories {len(b)}, assignment rows {len(c)} are not the same set"
        ]
    )


def map_2(inp, data, plan, ov, run):
    out = []
    ending = (inp.facts.get("ending_iteration") or {}).get("title")
    # an explicit include ruling (selection rule 3, `owner-added`) is the approver's choice to plan an issue that sits in another iteration
    owner_added = {r["key"] for r in inp.selection_rows if r["reason"] == "owner-added"}
    for k in data["stories"]:
        if inp.keys.get(k, {}).get("state", "open") != "open":
            out.append(f"{k} is not open")
        board = inp.sel.board.get(k, "")
        if board and k not in owner_added and board not in (data["iteration"], ending):
            out.append(
                f"{k} is on the board in another iteration ({render.fenced(board)})"
            )
    return out


def map_3(inp, data, plan, ov, run):
    expected = planrecord.sections(inp, data)
    out = []
    for n in (1, 5):
        if section(plan, n) != planrecord.finish(inp, expected[f"SECTION_{n}"]).strip():
            out.append(
                f"PLAN.md section {n} differs from plan/map.json (story, link, start line, lane, gate)"
            )
    return out


def map_4(inp, data, plan, ov, run):
    st = data["stories"]
    out = []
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


def map_5(inp, data, plan, ov, run):
    out = []
    for k, s in data["stories"].items():
        st = s["start"]
        waits = (
            st["after"]
            or st["between_people"]
            or st["external"]
            or st["after_state"]
            or st["assignee_checks"]
        )
        if st["now"] and (s["position"] != 1 or waits):
            out.append(
                f"{k} starts now but is not the first of its lane with nothing open before it"
            )
        for a in st["after_state"]:
            if not str(a.get("resolver", "")).strip():
                out.append(f"{k} waits for a world state and names no resolver")
    return out


def map_6(inp, data, plan, ov, run):
    out, people = [], inp.cfg["people"]
    writer = people_by_id(inp.cfg)[inp.facts["writer"]["person"]]
    for k, s in data["stories"].items():
        text = planrecord.start_text(inp, s)
        allowed = {
            people_by_id(inp.cfg)[b["owner"]]["name"]
            for b in s["start"]["between_people"]
        }
        if s["start"]["assignee_checks"]:
            allowed.add(writer["name"])
        for p in people:
            if p["id"] != s["owner"] and p["name"] in text and p["name"] not in allowed:
                out.append(
                    f"the start line of {k} makes {p['name']} an actor; only the story owner acts"
                )
    return out


def map_7(inp, data, plan, ov, run):
    out, people = [], people_by_id(inp.cfg)
    for k, owners in data.get("owner_history", {}).items():
        s = data["stories"].get(k)
        if not s or len(owners) < 2:
            continue
        line_ref = ref(inp, k)
        for old in (o for o in owners if o != s["owner"] and o in people):
            name = people[old]["name"]
            for ln in plan.split("\n"):
                body = re.sub(
                    rf"\({re.escape(name)}'s, [^)]*\)", "", ln
                )  # a between-people mention is the one allowed place
                if line_ref in ln and name in body:
                    out.append(f"{k} moved from {name}, whose name is still on its row")
    return out


def map_8(inp, data, plan, ov, run):
    st = data["stories"]
    out = []
    for e in inp.edges:
        if (
            e["from"] in st
            and e["to"] in st
            and ref(inp, e["from"]) not in section(plan, 5) + section(plan, 4)
        ):
            out.append(
                f"the dependency of {e['from']} on {e['to']} is lost from PLAN.md"
            )
    for o in inp.overlaps:
        if (
            o["key_a"] in st
            and o["key_b"] in st
            and not (
                ref(inp, o["key_a"]) in section(plan, 7)
                and ref(inp, o["key_b"]) in section(plan, 7)
            )
        ):
            out.append(
                f"the overlap of {o['key_a']} and {o['key_b']} is lost from PLAN.md"
            )
    return out


# ---------------------------------------------------------------- MAP-9 to MAP-17
def map_9(inp, data, plan, ov, run):
    out = []
    for k, s in data["stories"].items():
        card_gate = inp.sel.cards[k]["gate"]
        if s["gate"] != card_gate:
            out.append(f"the gate of {k} in the map is not the card's gate")
        if card_gate.strip() != "none" and planrecord.finish(
            inp, planrecord.gate_text(s)
        ) not in section(plan, 11):
            out.append(f"the gate of {k} is not shown in PLAN.md")
    for k, c in inp.sel.cards.items():
        if (
            k not in data["stories"]
            and selection.gate_kind(c) not in ("none", "")
            and k in selected(inp)
        ):
            out.append(f"a gate sits on {k}, which is outside the plan")
    return out


def map_10(inp, data, plan, ov, run):
    out = []
    for q in inp.questions:
        s = data["stories"].get(q["key"])
        if not s:
            continue
        if s["gate"].strip() != "none" and links.GATE_DECIDES.search(q["answer"]):
            out.append(f"the recommended answer for {q['key']} decides its gate")
        if re.search(r"(?i)\bstart(?:s)? now\b", q["answer"]) and not s["start"]["now"]:
            out.append(
                f"the recommended answer for {q['key']} says to start now against its start line"
            )
    return out


def map_11(inp, data, plan, ov, run):
    out = []
    for k, s in data["stories"].items():
        for b in s["start"]["between_people"]:
            other = data["stories"].get(b["story"])
            if other and other["owner"] != b["owner"]:
                out.append(
                    f"{k} names {b['owner']} as the owner of {b['story']}, whose owner is {other['owner']}"
                )
    return out


def map_12(inp, data, plan, ov, run):
    out, people = [], people_by_id(inp.cfg)
    adds = {
        (w["story"], w["value"].lower())
        for w in data["writes"]
        if w["kind"] == "assignee-add"
    }
    removes = {
        (w["story"], w["value"].lower())
        for w in data["writes"]
        if w["kind"] == "assignee-remove"
    }
    approved = {
        (r["key"], r["value"].lower())
        for r in inp.sel.rulings
        if r["kind"] == "assignee-remove"
    }
    for story, login in sorted(
        removes - approved
    ):  # a login leaves an issue only on an approved ruling
        out.append(
            f"the planned removal of {render.fenced(login)} from {story} has no approved assignee-remove ruling"
        )
    for k, s in data["stories"].items():
        owner = people[s["owner"]]["login"].lower()
        now = [a.lower() for a in inp.assignees.get(k, [])]
        if owner not in now and (k, owner) not in adds:
            out.append(f"the owner of {k} is neither assigned nor planned to be")
        checks = [c.lower() for c in s["start"]["assignee_checks"]]
        for login in (a for a in now if a != owner):
            if (k, login) not in removes and login not in checks:
                out.append(
                    f"{render.fenced(login)} stays on {k} with no ruled removal and no start check"
                )
    return out


def map_13(inp, data, plan, ov, run):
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


def map_14(inp, data, plan, ov, run):
    out, people = [], people_by_id(inp.cfg)
    helper = assignment.Inputs(
        sel=inp.sel, selected=[], shared_scope=set(), assignees=inp.assignees
    )
    for k, s in data["stories"].items():
        owner = assignment.area_owner(helper, k)
        if (
            owner
            and s["owner"] != owner
            and s["rule"] not in ("person-ruling", "picked-up")
            and assignment.is_candidate(helper, people[owner], k)
        ):
            out.append(
                f"{k} belongs to the area owner {owner} but is given to {s['owner']} by rule {s['rule']}"
            )
    return out


def map_15(inp, data, plan, ov, run):
    return (
        []
        if run is None or links.repeat_safe(run)
        else ["apply links changes files on a second run"]
    )


def map_16(inp, data, plan, ov, run):
    out, st = [], data["stories"]
    for person, text in ov.items():
        mine = [k for k, s in st.items() if s["owner"] == person]
        want = {"Stories": len(mine), "Lanes": len(data["lanes"].get(person, []))}
        m = re.search(r"Stories: (\d+)", text)
        if not m or int(m.group(1)) != want["Stories"]:
            out.append(
                f"overview of {person}: the story count is not {want['Stories']}"
            )
        m = re.search(r"Lanes: (\d+), of which (\d+) start now", text)
        now = sum(
            1
            for lane in data["lanes"].get(person, [])
            if st[lane["stories"][0]]["start"]["now"]
        )
        if not m or (int(m.group(1)), int(m.group(2))) != (want["Lanes"], now):
            out.append(
                f"overview of {person}: the lane counts are not {want['Lanes']} and {now}"
            )
        sizes = (
            ", ".join(
                f"{z} {n}"
                for z, n in (
                    (z, sum(1 for k in mine if st[k]["size"] == z))
                    for z in VOCAB["card_sizes"]
                )
                if n
            )
            or "none"
        )
        if f"By size: {sizes}" not in text:
            out.append(f"overview of {person}: the size counts are not {sizes}")
        rows = [
            ln
            for ln in text.split("\n")
            if ln.startswith("| ")
            and not ln.startswith("| Feature")
            and not ln.startswith("|---")
        ]
        if len(rows) != len(mine):
            out.append(
                f"overview of {person}: {len(rows)} table rows for {len(mine)} stories"
            )
    for person in {s["owner"] for s in st.values()} - set(ov):
        out.append(f"{person} owns stories and has no overview")
    return out


def map_17(inp, data, plan, ov, run):
    out = []
    for k in data["stories"]:
        row = inp.keys.get(k)
        if (
            not row
            or not row.get("number")
            or not any(
                r["key"] == keymod.parse_key(k)[0] for r in inp.cfg["repositories"]
            )
        ):
            out.append(f"{k} has no repository or number to link")
    text = all_text(plan, ov).replace("..." + render.FENCE_CLOSE, render.FENCE_CLOSE)
    # a fenced worker text is bounded on purpose; no `>` survives inside it, so this cannot hide a real cut-off
    for form in sorted(bounded_forms(inp, data), key=len, reverse=True):
        text = text.replace(form, "")
    if re.search("…|\\.\\.\\.", text):
        out.append("a note is cut off")
    return out


def bounded_forms(inp, data) -> set:
    """The texts the build itself shortened with `...` on purpose (`render.untrusted_title` caps a name at its limit): the references to
    the issues, the iteration name, the carry-over notes and the left-out details, as they appear in the files. Only these exact strings are
    exempt from the cut-off check; any other `...` is still a note that was cut off."""

    def shortened(
        raw, cap=render.TITLE_CAP
    ) -> str:  # the bounded form, or "" when nothing was cut
        full = render.untrusted_title(raw, 10**9)
        return render.untrusted_title(full, cap) if len(full) > cap else ""

    forms = {
        ref(inp, k) for k, row in inp.keys.items() if shortened(safe(row["title"]))
    }
    forms.add(shortened(data.get("iteration", "")))
    for note in inp.carry.values():
        forms |= {shortened(note.get(f, ""), 300) for f in ("remaining", "why")}
    forms |= {shortened(r["detail"]) for r in inp.selection_rows}
    forms.discard("")
    return forms | {f.replace("|", "/") for f in forms}  # a table cell has no bar


# ---------------------------------------------------------------- MAP-18 to MAP-24
def map_18(inp, data, plan, ov, run):
    return [
        f"a dash wider than a hyphen in {name}"
        for name, t in [("PLAN.md", plan), *ov.items()]
        if render.EM_DASH in t or render.EN_DASH in t
    ]


def map_19(inp, data, plan, ov, run):
    return [
        f"{p} in {name}"
        for name, t in [("PLAN.md", plan), *ov.items()]
        for p in render.problems(t)
        if "dash" not in p
    ]


def map_20(inp, data, plan, ov, run):
    """A time reads as `render.time_label` writes it: the zone's short name, then the configured zone in brackets."""
    label = re.compile(r"\s*\S+ \(([A-Za-z0-9_+-]+(?:/[A-Za-z0-9_+-]+)*)\)")
    zone = inp.cfg["time_zone"]
    out = []
    for name, t in [("PLAN.md", plan), *ov.items()]:
        for m in TIME_STAMP.finditer(t):
            got = label.match(t[m.end() :])
            if not got:
                out.append(f"a time without its zone label in {name}: {m.group()}")
            elif got.group(1) != zone:
                out.append(
                    f"a time labelled {got.group(1)} in {name}, not the configured zone {zone}: {m.group()}"
                )
    return out


def map_21(inp, data, plan, ov, run):
    out = []
    reasons = [
        ("selection", r["detail"] + " " + r["reason"]) for r in inp.selection_rows
    ] + [("assignment", r["detail"]) for r in inp.assignment.values()]
    reasons += [("ruling", r["reason"]) for r in inp.sel.rulings] + [
        ("card", c.get("fit-reason", ""))
        for k, c in inp.sel.cards.items()
        if k in data["stories"]
    ]
    reasons += [("answer", q["answer"]) for q in inp.questions]
    for where, text in reasons:
        if TIME_FIGURE.search(text or ""):
            out.append(
                f"a time figure used as a reason ({where}): {TIME_FIGURE.search(text).group()}"
            )
    return out


def map_22(inp, data, plan, ov, run):
    names = {
        info["name"]
        for repo in inp.facts["repositories"].values()
        for info in (repo.get("roles") or {}).values()
        if info.get("name")
    }
    names |= {
        b
        for og in inp.sel.ongoing.values()
        for b in og.get("branches", "").split(",")
        if b
    }
    names = {n for n in names if len(n) >= 3}
    body = re.sub(
        r"(?m)^- [^\n]* is [^\n]* \(from [^\n]*\)$", "", plan
    )  # the generated branch-role lines are the one allowed place
    texts = [body, *ov.values()]

    def named(n: str) -> bool:
        # a whole name, not a part of a longer word: the generated carry-over heading `Remaining` contains a short branch name inside it but does not name it
        token = re.compile(rf"(?<!\w){re.escape(n)}(?!\w)")
        return any(token.search(t) for t in texts)

    return [
        f"a branch name ({render.fenced(n)}) in a story's text"
        for n in sorted(names)
        if named(n)
    ]


def map_23(inp, data, plan, ov, run):
    out, ids = [], {p["id"] for p in inp.cfg["people"]} | {"session"}
    approver = next(
        (p["id"] for p in inp.cfg["people"] if p["role"] == "approver"), None
    )
    for r in inp.sel.rulings:
        if r["kind"] not in VOCAB["ruling_kinds"]:
            out.append(f"ruling {r['id']}: {r['kind']!r} is not a ruling kind")
        if not r["reason"].strip() or not r["source"].strip():
            out.append(f"ruling {r['id']}: a reason and a source are required")
        if r["by"] not in ids:
            out.append(
                f"ruling {r['id']}: by {r['by']!r} is not a person id or session"
            )
        if r["kind"] in rulings.APPROVER_ONLY and (
            r["by"] != approver or not rulings.RE_QUOTE.search(r["source"])
        ):
            out.append(
                f"ruling {r['id']}: {r['kind']} needs the approver's quoted words"
            )
    return out


def map_24(inp, data, plan, ov, run):
    out = []
    for person, lanes in data["lanes"].items():
        for lane in lanes:
            owners = {data["stories"][k]["owner"] for k in lane["stories"]}
            if owners != {person}:
                out.append(f"lane {lane['id']} holds stories of {sorted(owners)}")
    return out


# ---------------------------------------------------------------- MAP-25 and MAP-26
def map_25(inp, data, plan, ov, run):
    out, st = [], data["stories"]
    tasks = data["tasks"]
    ids = [t["id"] for t in tasks]
    if len(ids) != len(set(ids)):
        out.append("two tasks share an id")
    merged = [m for t in tasks for m in t["merged_from"]]
    if len(merged) != len(set(merged)):
        out.append("a merged task is named in more than one host")
    live = set(ids)
    for m in merged:
        if m in live:
            out.append(f"{m} is merged into a host and is also a task")
    pairs = {(s["owner"], s["feature"]) for s in st.values()}
    for person, feature in pairs:
        tid = f"{feature}-{person}"
        if tid not in live and tid not in merged:
            out.append(
                f"{person} holds stories in {feature} and no task or host names {tid}"
            )
    for t in tasks:
        if t["person"] not in {s["owner"] for s in st.values()}:
            out.append(f"task {t['id']} has no story of its person")
        if t["id"] != f"{t['feature']}-{t['person']}":
            out.append(f"task {t['id']} is not <feature>-<person>")
        for m in t["merged_from"]:
            if not m.endswith("-" + t["person"]):
                out.append(f"{m} is merged across people into {t['id']}")
    held = [k for t in tasks for th in t["themes"] for k in th["stories"]]
    if sorted(held) != sorted(st) or any(st[k]["task"] not in live for k in st):
        out.append("the stories of the tasks are not the stories of the plan")
    by_id = {t["id"]: t for t in tasks}
    for (
        k,
        s,
    ) in st.items():  # a story sits in its own person's task: its feature's, or the host that merged it
        t = by_id.get(s["task"])
        own = f"{s['feature']}-{s['owner']}"
        if t and (
            s["owner"] != t["person"]
            or (own != t["id"] and own not in t["merged_from"])
        ):
            out.append(
                f"{k} (owner {s['owner']}, feature {s['feature']}) sits in task {t['id']}, which is neither its task nor a host that merged it"
            )
    recorded = {(m["task"], m["host"]) for m in data["task_merges"]}
    named = {(m, t["id"]) for t in tasks for m in t["merged_from"]}
    for task, host in sorted(recorded - named):
        out.append(
            f"{task} is recorded as merged into {host}, which does not list it in merged_from"
        )
    for task, host in sorted(named - recorded):
        out.append(
            f"{host} lists {task} in merged_from and the record holds no merge of it into {host}"
        )
    approved = {
        (r["key"], r["value"]) for r in inp.sel.rulings if r["kind"] == "task-merge"
    }
    for task, host in sorted(recorded | named):
        if (task, host) not in approved:
            out.append(f"{task} is merged into {host} without a task-merge ruling")
    return out


def map_26(inp, data, plan, ov, run):
    out = []
    configured = {f["id"] for f in inp.cfg["features"]} | {VOCAB["feature_other_id"]}
    listed = {th: f["id"] for f in inp.cfg["features"] for th in f["themes"]}
    moved = {r["key"] for r in inp.sel.rulings if r["kind"] == "feature"}
    seen = set()
    for t in data["themes"]:
        name = t["theme"]
        if name in seen:
            out.append(f"theme {name} is in the record twice")
        seen.add(name)
        if t["feature"] not in configured:
            out.append(f"theme {name} is in {t['feature']!r}, which is no feature")
        if t["reason"] not in FEATURE_REASONS:
            out.append(f"theme {name} has the reason {t['reason']!r}")
        if (
            name in listed
            and name not in moved
            and (t["feature"] != listed[name] or t["reason"] != "listed")
        ):
            out.append(f"theme {name} is listed in {listed[name]} and must stay there")
        if t["feature"] == VOCAB["feature_other_id"] and t["reason"] not in (
            "none",
            "approver-choice",
        ):
            out.append(f"theme {name} is in other with the reason {t['reason']}")
        if t["reason"] == "none" and t["feature"] != VOCAB["feature_other_id"]:
            out.append(f"theme {name} has the reason none but is not in other")
    by_theme = {t["theme"]: t["feature"] for t in data["themes"]}
    for k, s in data["stories"].items():
        if by_theme.get(s["theme"]) != s["feature"]:
            out.append(
                f"{k} is in feature {s['feature']} but its theme is in {by_theme.get(s['theme'])}"
            )
    return out


CHECKS = [(f"MAP-{i}", globals()[f"map_{i}"]) for i in range(1, 27)]


def check(inp: Inputs, data: dict, plan: str, overviews: dict, run=None) -> list:
    """Every failure as (check id, message); an empty list is a clean map."""
    found = []
    for cid, fn in CHECKS:
        try:
            found += [(cid, msg) for msg in fn(inp, data, plan, overviews, run)]
        except (
            KeyError,
            IndexError,
            TypeError,
            ValueError,
            StopIteration,
        ) as exc:  # a broken map is a failure, not a crash
            found.append(
                (cid, f"the check could not read the map: {type(exc).__name__} {exc}")
            )
    return found
