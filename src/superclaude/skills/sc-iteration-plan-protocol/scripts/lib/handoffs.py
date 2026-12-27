"""Wave 8, the handoff files: one work file per owner, one per feature and one per story, built from `plan/map.json` and the run's files.

`build` and `check` are pure functions of those files (no GitHub, no worker), like the work map. Every file starts with a title, one
line "Repository" with the repository in backticks for each repository it covers and a few machine lines (`Owner:`, `Feature:`, `Story:`, `Stories:`),
then the built text between `<!-- BUILT-START -->` and `<!-- BUILT-END -->`. `check` compares those lines with the map, so a file that
names another owner, feature, repository or story set than the map is caught.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import keys as keymod
from . import mapcheck, planrecord, render
from .planrecord import bullets, fill, finish, mark, name_of, start_text, table
from .workmap import Inputs, repo_of

SKILL_BASE = Path(__file__).resolve().parents[2]
TEMPLATES = SKILL_BASE / "templates"
with open(SKILL_BASE / "data" / "handoff-routes.json", encoding="utf-8") as _fh:
    ROUTES = json.load(_fh)

BUILT_START, BUILT_END = "<!-- BUILT-START -->", "<!-- BUILT-END -->"
FOLDERS = ("owners", "features", "stories")
REPO_LINE = re.compile(r"(?m)^Repository `([^`]+)`$")
FIELD_LINE = re.compile(r"(?m)^(Owner|Feature|Story|Stories): (.*)$")


def _tpl(*parts: str) -> str:
    return (TEMPLATES.joinpath(*parts)).read_text(encoding="utf-8")


def feature_names(inp: Inputs) -> dict:
    return {f["id"]: f["name"] for f in inp.cfg["features"]} | {"other": "Other"}


def wrap(title: str, repos: list, fields: list, built: str) -> str:
    """A handoff file: title, the repository lines, the machine lines, then the built text between its two markers."""
    head = [f"# {title}", ""]
    head += [f"Repository `{r}`" for r in sorted(set(repos))]
    head += [f"{k}: {v}" for k, v in fields]
    return "\n".join([*head, "", BUILT_START, built.strip("\n"), BUILT_END, ""])


def edge_line(inp: Inputs, e: dict, other: str) -> str:
    detail = e["kind"]
    if e.get("scope"):
        detail += f", only {render.fenced(e['scope'])} waits"
    if e.get("condition"):
        detail += f", when {render.fenced(e['condition'])}"
    done = " (already closed)" if inp.sel.state_of.get(other) == "closed" else ""
    return f"{mark(other)}: {detail}{done}"


def check_commands(inp: Inputs, story: dict) -> list:
    s = story["start"]
    out = []
    waits = [
        *((k, "") for k in s["after"]),
        *(
            (b["story"], b["scope"] if b.get("kind") == "partial" else "")
            for b in s["between_people"]
        ),
        *((k, "") for k in s["external"]),
    ]
    for k, scope in waits:
        ext = keymod.RE_EXTERNAL.fullmatch(k)
        repo, number = (
            (ext.group(1), ext.group(2))
            if ext
            else (repo_of(inp.cfg, k), keymod.parse_key(k)[1])
        )
        then = (
            f"it must print CLOSED before you start only {render.fenced(scope)}; the rest of the story does not wait"
            if scope
            else "it must print CLOSED"
        )
        out.append(
            f"{mark(k)}: run `gh issue view {number} --repo {repo} --json state`; {then}"
        )
    return out


def story_text(inp: Inputs, data: dict, key: str) -> str:
    s = data["stories"][key]
    start = start_text(inp, s)
    checks = check_commands(inp, s)
    if checks:
        start += "\n\nCheck each of these before you start:\n\n" + bullets(checks)
    waits = [
        edge_line(inp, e, e["to"]) for e in inp.edges if e["from"] == key and e["to"]
    ] + [
        f"waits for {render.fenced(e['condition'])} ({render.fenced(e['resolver'])})"
        for e in inp.edges
        if e["from"] == key and e["kind"] == "after-state"
    ]
    unblocks = [
        edge_line(inp, e, e["from"])
        for e in inp.edges
        if e["to"] == key and e["from"] in data["stories"]
    ]
    questions = []
    for q in (q for q in inp.questions if q["key"] == key):
        if q["answer"] == "issue-owner-decides":
            answer = "the issue owner decides at the start of the work"
        elif q["answer"] == "not-now":
            answer = "not now; leave it for a later iteration"
        else:
            answer = "recommended answer " + render.fenced(q["answer"])
        questions.append(f"{render.fenced(q['question'])} ({q['kind']}): {answer}")
    text = fill(
        _tpl("handoff", "story.md"),
        {
            "ISSUE": mark(key),
            "OWNER": name_of(inp, s["owner"]),
            "FEATURE": feature_names(inp).get(s["feature"], s["feature"]),
            "THEME": render.fenced(s["theme"]),
            "PRIORITY": s["priority"],
            "SIZE": s["size"],
            "KIND": s["kind"].replace("-", " "),
            "GATE": planrecord.gate_text(s),
            "LANE": s["lane"],
            "POSITION": str(s["position"]),
            "START": start,
            "WAITS_FOR": bullets(waits),
            "UNBLOCKS": bullets(unblocks),
            "QUESTIONS": bullets(questions),
            "ROUTE": ROUTES.get(s["kind"], ROUTES["default"]),
        },
    )
    return finish(inp, text)


def owner_text(inp: Inputs, data: dict, person: str, run_id: str) -> str:
    """The old overview of one owner (feature and theme table, counts) followed by the goal, the lanes and the start lines."""
    st = data["stories"]
    names = feature_names(inp)
    mine = {k for k, s in st.items() if s["owner"] == person}
    feats = sorted(
        {st[k]["feature"] for k in mine},
        key=lambda f: list(names).index(f) if f in names else 99,
    )
    meaning = {f["id"]: f["meaning"] for f in inp.cfg["features"]} | {
        "other": "work that fits no configured feature"
    }
    goal = f"Deliver the {len(mine)} stories below. " + " ".join(
        f"{names.get(f, f)}: {meaning.get(f, '')}." for f in feats
    )
    lanes = [
        f"{lane['id']}: " + " then ".join(mark(k) for k in lane["stories"])
        for lane in data["lanes"].get(person, [])
    ]
    now = [
        mark(k)
        for k in planrecord.ordered_keys(data, inp)
        if k in mine and st[k]["start"]["now"]
    ]
    waiting = [
        f"{mark(k)}: {start_text(inp, st[k])}"
        for k in planrecord.ordered_keys(data, inp)
        if k in mine
        and (st[k]["start"]["between_people"] or st[k]["start"]["external"])
    ]
    extras = finish(
        inp,
        fill(
            _tpl("handoff", "owner.md"),
            {
                "GOAL": goal,
                "LANES": bullets(lanes),
                "STARTS_NOW": bullets(now),
                "WAITING": bullets(waiting),
            },
        ),
    )
    overview = planrecord.overview_text(
        inp, data, person, _tpl("build", "overview.md"), run_id
    )
    return overview.rstrip("\n") + "\n\n" + extras


def feature_text(inp: Inputs, data: dict, feature: dict) -> str:
    st = data["stories"]
    meaning = {f["id"]: f["meaning"] for f in inp.cfg["features"]}.get(
        feature["id"], "Work that fits no configured feature."
    )
    keys = sorted(feature["stories"], key=lambda k: st[k]["rank"])
    rows = [
        [
            mark(k),
            name_of(inp, st[k]["owner"]),
            render.fenced(st[k]["theme"]),
            st[k]["size"],
            start_text(inp, st[k]),
        ]
        for k in keys
    ]
    tasks = [
        f"{t['id']}: {name_of(inp, t['person'])}, {t['stories']} stories"
        for t in data["tasks"]
        if t["feature"] == feature["id"]
    ]
    return finish(
        inp,
        fill(
            _tpl("handoff", "feature.md"),
            {
                "GOAL": meaning,
                "TABLE": table(["Issue", "Owner", "Theme", "Size", "Starts"], rows),
                "TASKS": bullets(tasks),
            },
        ),
    )


def build(inp: Inputs, data: dict, run_id: str) -> dict:
    """{run-relative path: text} of every handoff file, `handoff/stories.json` included."""
    st = data["stories"]
    names = feature_names(inp)
    iteration = render.untrusted_title(data["iteration"])
    files, rows = {}, []
    for k in sorted(st, key=keymod.parse_key):
        s, repo = st[k], repo_of(inp.cfg, k)
        rel = f"handoff/stories/{k}.md"
        files[rel] = wrap(
            planrecord.finish(inp, mark(k)),
            [repo],
            [("Story", k), ("Owner", s["owner"]), ("Feature", s["feature"])],
            story_text(inp, data, k),
        )
        rows.append(
            {
                "key": k,
                "repo": repo,
                "number": keymod.parse_key(k)[1],
                "owner": s["owner"],
                "feature": s["feature"],
                "file": rel,
            }
        )
    for person in sorted({s["owner"] for s in st.values()}):
        keys = [k for k in st if st[k]["owner"] == person]
        files[f"handoff/owners/{person}.md"] = wrap(
            f"Work file of {name_of(inp, person)}: {iteration}",
            [repo_of(inp.cfg, k) for k in keys],
            [
                ("Owner", person),
                ("Stories", ", ".join(sorted(keys, key=keymod.parse_key))),
            ],
            owner_text(inp, data, person, run_id),
        )
    for f in data["features"]:
        files[f"handoff/features/{f['id']}.md"] = wrap(
            f"Feature {names.get(f['id'], f['id'])}: {iteration}",
            [repo_of(inp.cfg, k) for k in f["stories"]],
            [
                ("Feature", f["id"]),
                ("Stories", ", ".join(sorted(f["stories"], key=keymod.parse_key))),
            ],
            feature_text(inp, data, f),
        )
    files["handoff/stories.json"] = json.dumps(rows, indent=2, sort_keys=True) + "\n"
    return files


# ---------------------------------------------------------------- check
def header(text: str) -> dict:
    """The machine lines of a handoff file: `repos` (every Repository line) and the Owner, Feature, Story and Stories values."""
    head = text.split(BUILT_START, 1)[0]
    out = {"repos": REPO_LINE.findall(head)}
    out.update({m.group(1): m.group(2).strip() for m in FIELD_LINE.finditer(head)})
    return out


def _set(value: str) -> set:
    return {v.strip() for v in value.split(",") if v.strip()}


def _compare(rel: str, got: set, want: set, problems: list) -> None:
    extra, missing = sorted(got - want), sorted(want - got)
    if extra:
        problems.append(
            f"{rel}: it lists {', '.join(extra)}, which the map does not put there"
        )
    if missing:
        problems.append(
            f"{rel}: it misses {', '.join(missing)}, which the map puts there"
        )


def read_files(run) -> dict:
    """{run-relative path: text} of every file under `handoff/` (the three folders and `stories.json`)."""
    out = {}
    base = run.p("handoff")
    for folder in FOLDERS:
        if (base / folder).is_dir():
            for f in sorted((base / folder).iterdir()):
                if f.is_file() and f.suffix != ".tmp":
                    out[f"handoff/{folder}/{f.name}"] = f.read_text(encoding="utf-8")
    if (base / "stories.json").is_file():
        out["handoff/stories.json"] = (base / "stories.json").read_text(
            encoding="utf-8"
        )
    return out


def _script_text(text: str) -> str:
    """The text the skill wrote itself: no quoted GitHub text (between `<<` and `>>`), no title in brackets, no code span."""
    text = re.sub(r"<<.*?>>", "", text)
    text = re.sub(r"`[^`]*`", "", text)
    return re.sub(
        r"\(.*\)", "", text
    )  # the title of an issue, which may hold brackets of its own


def check(inp: Inputs, data: dict, files: dict) -> list:
    """Every disagreement between the handoff files and `plan/map.json`, as one line each; an empty list is a clean set."""
    st, problems = data["stories"], []
    holds: dict = {}
    for k, s in st.items():
        holds.setdefault(s["owner"], set()).add(k)
    by_story: dict = {}
    for rel, text in sorted(files.items()):
        if not rel.endswith(".md"):
            continue
        h = header(text)
        if (
            text.count(BUILT_START) != 1
            or text.count(BUILT_END) != 1
            or text.index(BUILT_START) > text.index(BUILT_END)
        ):
            problems.append(
                f"{rel}: it needs one BUILT-START and one BUILT-END marker, in that order"
            )
        if not h["repos"]:
            problems.append(f"{rel}: it has no `Repository` line")
        for p in render.problems(text):
            problems.append(f"{rel}: the text breaks the writing rules: {p}")
        if mapcheck.TIME_FIGURE.search(_script_text(text)):
            problems.append(f"{rel}: it holds a time figure")
        stem = Path(rel).stem
        if rel.startswith("handoff/stories/"):
            key = h.get("Story", "")
            by_story.setdefault(key, []).append(rel)
            if key not in st:
                problems.append(
                    f"{rel}: it is a file for {key or 'no story'}, which is not a selected story"
                )
                continue
            if stem != key:
                problems.append(f"{rel}: its name is not the story it holds ({key})")
            s = st[key]
            if h.get("Owner") != s["owner"]:
                problems.append(
                    f"{rel}: it names owner {h.get('Owner')}, the map says {s['owner']}"
                )
            if h.get("Feature") != s["feature"]:
                problems.append(
                    f"{rel}: it names feature {h.get('Feature')}, the map says {s['feature']}"
                )
            if h["repos"] != [repo_of(inp.cfg, key)]:
                problems.append(
                    f"{rel}: it names repository {', '.join(h['repos']) or 'none'}, the map says {repo_of(inp.cfg, key)}"
                )
        elif rel.startswith("handoff/owners/"):
            if stem not in holds:
                problems.append(f"{rel}: {stem} holds no story in the map")
            else:
                if h.get("Owner") != stem:
                    problems.append(
                        f"{rel}: it names owner {h.get('Owner')}, not {stem}"
                    )
                _compare(rel, _set(h.get("Stories", "")), holds[stem], problems)
        elif rel.startswith("handoff/features/"):
            want = next(
                (set(f["stories"]) for f in data["features"] if f["id"] == stem), None
            )
            if want is None:
                problems.append(f"{rel}: the map has no feature {stem}")
            else:
                if h.get("Feature") != stem:
                    problems.append(
                        f"{rel}: it names feature {h.get('Feature')}, not {stem}"
                    )
                _compare(rel, _set(h.get("Stories", "")), want, problems)
    for k in sorted(st, key=keymod.parse_key):
        n = len(by_story.get(k, []))
        if n != 1:
            problems.append(f"story {k}: it has {n} story files, not one")
    for person in sorted(holds):
        if f"handoff/owners/{person}.md" not in files:
            problems.append(f"handoff/owners/{person}.md: the owner file is missing")
    for f in data["features"]:
        if f"handoff/features/{f['id']}.md" not in files:
            problems.append(
                f"handoff/features/{f['id']}.md: the feature file is missing"
            )
    problems += _check_index(inp, data, files)
    return problems


def _check_index(inp: Inputs, data: dict, files: dict) -> list:
    raw = files.get("handoff/stories.json")
    if raw is None:
        return ["handoff/stories.json: the file is missing"]
    try:
        got = json.loads(raw)
    except ValueError:
        return ["handoff/stories.json: it is not JSON"]
    st = data["stories"]
    want = {
        k: {
            "key": k,
            "repo": repo_of(inp.cfg, k),
            "number": keymod.parse_key(k)[1],
            "owner": s["owner"],
            "feature": s["feature"],
            "file": f"handoff/stories/{k}.md",
        }
        for k, s in st.items()
    }
    rows = {r.get("key"): r for r in got if isinstance(r, dict)}
    out = [
        f"handoff/stories.json: the row of {k} differs from the map"
        for k in sorted(want, key=keymod.parse_key)
        if rows.get(k) != want[k]
    ]
    out += [
        f"handoff/stories.json: it has a row for {k}, which is not a selected story"
        for k in sorted(set(rows) - set(want), key=str)
    ]
    return out
