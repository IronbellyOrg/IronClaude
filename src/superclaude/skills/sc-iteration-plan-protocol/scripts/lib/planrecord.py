"""The owner-facing text of wave 7: `PLAN.md` (the 12 sections of the plan record, REQ 8.2) and `overview/<person id>.md`.

Both are class B templates filled in one pass (`{{NAME}}`). Every issue is carried as a marker until `finish`, the one place where the text is
cleaned, turns it into `<repository> #<n> (<title>)` (never a bare number) and `render.check_text` checks the result before anything is written.
No time figure and no wide dash appears.
"""

from __future__ import annotations

import re

from . import keys as keymod
from . import render, selection
from .workmap import KEY, Inputs, MapError, people_by_id, ref

WHY_IN = {
    "ready": "ready now",
    "after-dependency": "after a prerequisite",
    "answered-in-work": "decided inside the work",
    "carried-over": "carried over from the ending iteration",
    "owner-added": "added by the approver",
}


def fill(template: str, values: dict) -> str:
    out = template
    for name, value in values.items():
        out = out.replace("{{" + name + "}}", value)
    left = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", out)))
    if left:
        raise MapError("the template has fields nobody filled: " + ", ".join(left))
    return out


def tidy(cell) -> str:
    """One line, and no table bar inside a cell."""
    return re.sub(r"\s+", " ", str(cell)).strip().replace("|", "/")


def table(headers: list, rows: list) -> str:
    if not rows:
        return "None."
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    lines += ["| " + " | ".join(tidy(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def bullets(items: list) -> str:
    return "\n".join(f"- {tidy(i)}" for i in items) if items else "None."


LEFT, RIGHT = (
    "\ue000",
    "\ue001",
)  # private-use characters no real text holds: they fence a marked issue key
MARK = re.compile(
    LEFT
    + r"([A-Z][A-Z0-9]{1,7}-[1-9][0-9]*|[A-Za-z0-9._-]+/[A-Za-z0-9._-]+#[1-9][0-9]*)"
    + RIGHT
)  # a display key, or a blocker of a repository the team file does not list
EXTERNAL_INLINE = re.compile(
    r"(?<![A-Za-z0-9._/-])([A-Za-z0-9._-]+/[A-Za-z0-9._-]+#[1-9][0-9]{0,8})(?![0-9])"
)  # a blocker of another repository written in running text
KEYED = re.compile(
    r"(?<![A-Za-z0-9-])([A-Z][A-Z0-9]{1,7})-([1-9][0-9]*)(?![A-Za-z0-9])"
)


def mark(key: str) -> str:
    """An issue to be named in full: the reference is made once, by `finish`, at the end."""
    return LEFT + key + RIGHT


def finish(inp: Inputs, text: str) -> str:
    """The one place where owner-facing text is cleaned. Outside a marker: no wide dash, no `#123`, no `PR 123`, and every issue key of a
    configured repository becomes a full reference (`UTF-8` and `REQ-5` stay). Then each marker is expanded and the result is checked."""
    prefixes = {r["key"] for r in inp.cfg["repositories"]}

    def clean_plain(piece: str) -> str:
        piece = piece.replace(render.EM_DASH, "-").replace(render.EN_DASH, "-")
        piece = re.sub(r"#(\d+)", r"number \1", piece)
        piece = re.sub(r"\bPR (\d+)", r"pull request \1", piece)
        return KEYED.sub(
            lambda m: LEFT + m.group() + RIGHT if m.group(1) in prefixes else m.group(),
            piece,
        )

    def clean(
        piece: str,
    ) -> (
        str
    ):  # a blocker `owner/repo#7` keeps its full form: it is marked, not flattened
        parts, at = [], 0
        for m in EXTERNAL_INLINE.finditer(piece):
            parts += [clean_plain(piece[at : m.start()]), mark(m.group(1))]
            at = m.end()
        return "".join(parts) + clean_plain(piece[at:])

    out, last = [], 0
    for m in MARK.finditer(text):
        out.append(clean(text[last : m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(clean(text[last:]))
    return render.check_text(MARK.sub(lambda m: ref(inp, m.group(1)), "".join(out)))


def subject(inp: Inputs, key: str) -> str:
    return mark(key) if KEY.fullmatch(key) else key


def name_of(inp: Inputs, pid: str) -> str:
    return people_by_id(inp.cfg)[pid]["name"]


def start_text(inp: Inputs, story: dict) -> str:
    s = story["start"]
    if s["now"] and not s["notes"]:
        return "now"
    parts = []
    if s["after"]:
        parts.append("after " + " and ".join(mark(k) for k in s["after"]))
    for b in s["between_people"]:
        scope = f", only {render.fenced(b['scope'])} waits" if b["scope"] else ""
        parts.append(
            f"after {mark(b['story'])} ({name_of(inp, b['owner'])}'s, {b['kind']}{scope})"
        )
    if s["external"]:
        parts.append("after " + " and ".join(mark(k) for k in s["external"]))
    for a in s["after_state"]:
        parts.append(
            f"after {render.fenced(a['predicate'])} ({render.fenced(a['resolver'])})"
        )
    if s["assignee_checks"]:
        remover = name_of(inp, inp.facts["writer"]["person"])
        parts.append(
            f"the claim stops while {', '.join(s['assignee_checks'])} is assigned; {remover} removes them first"
        )
    parts += s["notes"]
    if s["now"]:
        return "now (" + "; ".join(parts) + ")"
    return "; ".join(parts)


def gate_text(story: dict) -> str:
    return "none" if story["gate"].strip() == "none" else render.fenced(story["gate"])


def ordered_keys(data: dict, inp: Inputs) -> list:
    """Keys by owner (config order), then lane, then position."""
    out = []
    for p in inp.cfg["people"]:
        for lane in data["lanes"].get(p["id"], []):
            out += lane["stories"]
    return out


# ---------------------------------------------------------------- PLAN.md
def sections(inp: Inputs, data: dict) -> dict:
    st = data["stories"]
    keys = ordered_keys(data, inp)
    s1 = table(
        ["Issue", "Owner", "Lane", "Starts", "Gate"],
        [
            [
                mark(k),
                name_of(inp, st[k]["owner"]),
                st[k]["lane"],
                start_text(inp, st[k]),
                gate_text(st[k]),
            ]
            for k in keys
        ],
    )
    by_rank = sorted(st, key=lambda k: st[k]["rank"])
    s2 = table(
        ["Order", "Issue", "Owner", "Needed first", "Why in"],
        [
            [
                i,
                mark(k),
                name_of(inp, st[k]["owner"]),
                start_text(inp, st[k]),
                WHY_IN.get(st[k]["why_in"], st[k]["why_in"]),
            ]
            for i, k in enumerate(by_rank, 1)
        ],
    )
    s3 = table(
        ["Issue", "Question", "Kind", "Recommended answer"],
        [
            [
                mark(q["key"]),
                render.fenced(q["question"]),
                q["kind"],
                render.fenced(q["answer"]),
            ]
            for q in inp.questions
            if q["key"] in st and q["answer"] not in ("not-now", "issue-owner-decides")
        ],
    )
    tasks = table(
        ["Task", "Person", "Feature", "Stories", "Merged from"],
        [
            [
                t["id"],
                name_of(inp, t["person"]),
                t["feature"],
                t["stories"],
                ", ".join(t["merged_from"]) or "none",
            ]
            for t in data["tasks"]
        ],
    )
    props = bullets(
        [
            f"task {a} would merge into {b}; it happens only on a task-merge ruling"
            for a, b in data["task_merge_proposals"].items()
            if not any(m["task"] == a for m in data["task_merges"])
        ]
    )
    s4 = "\n\n".join(
        [
            table(
                ["Issue", "Owner", "Rule", "Split rule", "Task"],
                [
                    [
                        mark(k),
                        name_of(inp, st[k]["owner"]),
                        st[k]["rule"],
                        st[k]["split_rule"] or "none",
                        st[k]["task"],
                    ]
                    for k in keys
                ],
            ),
            "Tasks:",
            tasks,
            "Proposed task merges:",
            props,
        ]
    )
    lane_rows = [
        [lane["id"], name_of(inp, p), " then ".join(mark(k) for k in lane["stories"])]
        for p in (q["id"] for q in inp.cfg["people"])
        for lane in data["lanes"].get(p, [])
    ]
    edge_rows = [
        [
            mark(e["from"]),
            e["kind"],
            mark(e["to"]) if e["to"] else render.fenced(e["condition"]),
            render.fenced(e["evidence"]),
        ]
        for e in inp.edges
        if e["from"] in st
    ]
    between = bullets(
        [
            f"{mark(k)} waits for {mark(b['story'])} ({name_of(inp, b['owner'])}'s, {b['kind']})"
            for k in keys
            for b in st[k]["start"]["between_people"]
        ]
    )
    s5 = "\n\n".join(
        [
            table(["Lane", "Owner", "Stories in order"], lane_rows),
            "Dependencies:",
            table(["Story", "Needs (kind)", "Prerequisite", "Evidence"], edge_rows),
            "Between people:",
            between,
        ]
    )
    trows = [
        [
            render.fenced(t["theme"]),
            t["feature"],
            t["reason"],
            name_of(inp, t["owner"]) if t["owner"] else "none",
            len(t["stories"]),
        ]
        for t in data["themes"]
    ]
    other = bullets(
        [render.fenced(t["theme"]) for t in data["themes"] if t["feature"] == "other"]
    )
    additions = bullets(
        [
            f"feature {t['feature']}: add the theme {render.fenced(t['theme'])} to `features[].themes`"
            for t in data["themes"]
            if t["reason"] == "meaning"
        ]
    )
    s6 = "\n\n".join(
        [
            table(["Theme", "Feature", "Reason", "Proposed owner", "Stories"], trows),
            "Themes in other:",
            other,
            "Suggested additions to `features[].themes`:",
            additions,
        ]
    )
    pairs = [
        [mark(o["key_a"]), mark(o["key_b"]), o["kind"], render.fenced(o["evidence"])]
        for o in inp.overlaps
    ]
    s7 = table(["Issue", "Issue", "Kind", "Evidence"], pairs)
    out_rows = [r for r in inp.selection_rows if r["in_out"] == "out"]
    reasons: dict = {}
    for r in out_rows:
        reasons[r["reason"]] = reasons.get(r["reason"], 0) + 1
    s8 = "\n\n".join(
        [
            table(["Reason", "Count"], [[k, v] for k, v in sorted(reasons.items())]),
            table(
                ["Issue", "Reason", "Detail"],
                [
                    [mark(r["key"]), r["reason"], render.untrusted_title(r["detail"])]
                    for r in out_rows
                ],
            ),
        ]
    )
    carried = [r for r in inp.selection_rows if r["reason"] == "carried-over"]
    s9 = table(
        ["Issue", "Still in the plan", "Remaining", "Why it was not done"],
        [
            [
                mark(r["key"]),
                "yes" if r["in_out"] == "in" else "no",
                render.untrusted_title(
                    inp.carry.get(r["key"], {}).get("remaining", ""), 300
                )
                or "not recorded",
                render.untrusted_title(inp.carry.get(r["key"], {}).get("why", ""), 300)
                or "not recorded",
            ]
            for r in carried
        ],
    )
    s10 = table(
        ["Issue", "Priority", "Proposed change", "Evidence"],
        [
            [
                mark(k),
                c["priority-proposal"],
                c["priority-change"],
                render.fenced(c["priority-evidence"]),
            ]
            for k, c in sorted(
                inp.sel.cards.items(), key=lambda kv: keymod.parse_key(kv[0])
            )
            if k in st and c["priority-change"] != "same"
        ],
    )
    rulings = table(
        ["Ruling", "Kind", "About", "Value", "Reason", "By"],
        [
            [
                r["id"],
                r["kind"],
                subject(inp, r["key"]),
                r["value"],
                r["reason"],
                r["by"],
            ]
            for r in inp.sel.rulings
        ],
    )
    gates = table(
        ["Issue", "Gate"],
        [[mark(k), gate_text(st[k])] for k in keys if st[k]["gate"].strip() != "none"],
    )
    s11 = "\n\n".join([rulings, "Gates:", gates])
    access = sorted(
        (pid, repo)
        for pid, repos in (inp.facts.get("people_access") or {}).items()
        for repo, v in repos.items()
        if v == "unknown"
    )
    roles = [
        f"{key}: {role} is {render.untrusted_title(info['name'])} (from {info['source']})"
        for key, repo in sorted(inp.facts["repositories"].items())
        for role, info in sorted((repo.get("roles") or {}).items())
    ]
    unset = sum(
        1
        for k in st
        if inp.sel.cards[k]["priority-proposal"]
        not in ("Urgent", "High", "Medium", "Low")
    )
    s12 = "\n\n".join(
        [
            "Not verified:",
            bullets(
                [
                    f"access of {name_of(inp, pid)} to {repo} could not be read; the config value is used"
                    for pid, repo in access
                ]
                + [
                    f"the writer's Project write capability is {inp.facts.get('project_write', 'unknown')}"
                ]
                + ([f"{unset} stories have no Priority"] if unset else [])
            ),
            "Changes since the snapshot:",
            "None known at this wave; the live read of wave 10 lists them.",
            "Branch roles:",
            bullets(roles),
            "After approval:",
            bullets(
                [
                    "the approver reads the brief and approves the plan hash",
                    "waves 11 and 12 write to GitHub only rows the approval covers, in a later version of this skill",
                ]
            ),
        ]
    )
    return {
        f"SECTION_{i}": text
        for i, text in enumerate([s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12], 1)
    }


def plan_text(inp: Inputs, data: dict, template: str, run_id: str) -> str:
    values = sections(inp, data)
    values.update(
        {
            "ITERATION": render.fenced(data["iteration"], render.TITLE_CAP),
            "RUN_ID": run_id,
        }
    )
    return finish(inp, fill(template, values))


# ---------------------------------------------------------------- overview/<person>.md
def overview_text(
    inp: Inputs, data: dict, person: str, template: str, run_id: str
) -> str:
    st = data["stories"]
    feature_name = {f["id"]: f["name"] for f in inp.cfg["features"]} | {
        "other": "Other"
    }
    rows = []
    for t in (t for t in data["tasks"] if t["person"] == person):
        for th in t["themes"]:
            for k in th["stories"]:
                rows.append(
                    [
                        feature_name.get(st[k]["feature"], st[k]["feature"]),
                        render.fenced(th["theme"]),
                        mark(k),
                        st[k]["kind"].replace("-", " "),
                        st[k]["size"],
                        start_text(inp, st[k]),
                    ]
                )
    counts = data["counts"]
    sizes = ", ".join(
        f"{z} {n}"
        for z, n in (
            (z, sum(1 for k in st if st[k]["owner"] == person and st[k]["size"] == z))
            for z in selection.VOCAB["card_sizes"]
        )
        if n
    )
    lanes = len(data["lanes"].get(person, []))
    text = fill(
        template,
        {
            "PERSON": name_of(inp, person),
            "ITERATION": render.fenced(data["iteration"], render.TITLE_CAP),
            "RUN_ID": run_id,
            "TABLE": table(
                ["Feature", "Theme", "Issue", "What", "Size", "Starts"], rows
            ),
            "COUNTS": bullets(
                [
                    f"Stories: {counts['by_owner'].get(person, 0)}",
                    f"By size: {sizes or 'none'}",
                    f"Lanes: {lanes}, of which {counts['lanes_start_now'].get(person, 0)} start now",
                ]
            ),
        },
    )
    return finish(inp, text)
