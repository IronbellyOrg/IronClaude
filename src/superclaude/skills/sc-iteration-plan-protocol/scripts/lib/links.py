"""Wave 4, the cross-issue analysis: candidate pairs, slices, the link reports and their application (REQ 7.5; design wave 4).

`pairs` finds the candidate pairs and cuts the themes into slices of at most 24 issues; one worker per slice fills `plan/links/links-<nn>.md`
(an ISSUE block per issue, a PAIR block per candidate pair). `check links` judges the reports and `apply links` turns the checked reports
into plan files. Nothing here reaches GitHub. Every word list is read from `data/vocabulary.json` and `data/thresholds.json`.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import cards, render, snapshot, state, tables, themes, workers
from . import keys as keymod

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)
with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
    THRESHOLDS = json.load(_fh)

SLICE_SIZE = THRESHOLDS["link_slice_size"]
TITLE_WORDS = THRESHOLDS["overlap_title_words"]
LINK_TYPES = VOCAB["link_types"]
STOP = set(VOCAB["title_stopwords"])
KEY = re.compile(r"[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*")
PATH = re.compile(r"(?<![\w/.-])(?:[\w.-]+/)+[\w.-]+\.[A-Za-z0-9]{1,6}\b")
IDENT = re.compile(r"`([A-Za-z_][A-Za-z0-9_]{4,})`")
# the words that decide a gate (an owner hold, a permission, a spend, a removal); a link judgment never does
GATE_NOUN = r"(?:gate|hold|permission|spend|removal)"
GATE_DECIDES = re.compile(
    rf"(?i)\b(?:lift|clear|release|waive|grant|approve|remove|drop|set|decide|override)\w*\b[^.;]{{0,40}}\b{GATE_NOUN}\b|"
    rf"\b{GATE_NOUN}\b[^.;]{{0,40}}\b(?:lifted|cleared|released|waived|granted|approved|removed|dropped|overridden|decided)\b"
)
ADJUSTMENT_FORMS = [
    "none",
    "confirmed: <one line>",
    "add-dependency <A> needs <B> hard: <one line>",
    "add-dependency <A> needs <B> partial: <the part that waits>",
    "add-overlap <A> <B> merge-scope: <one line>",
    "add-overlap <A> <B> link-only: <one line>",
    "same-owner <A> <B>: <one line>",
]


def order_key(key: str) -> tuple:
    p, n = keymod.parse_key(key)
    return p, n


def ordered(a: str, b: str) -> tuple[str, str]:
    return (a, b) if order_key(a) <= order_key(b) else (b, a)


def title_words(title: str) -> set[str]:
    return {
        w
        for w in re.findall(r"[a-z0-9]+", title.lower())
        if len(w) >= 4 and not w.isdigit() and w not in STOP
    }


def data_block(text: str, label: str) -> str:
    m = re.search(
        rf"<<<DATA-BEGIN {label}>>>\n(.*?)\n<<<DATA-END {label}>>>", text, re.S
    )
    return m.group(1) if m else ""


def candidate_pairs(
    keys: list[str], titles: dict, texts: dict, cards_by_key: dict
) -> dict[tuple, set]:
    """{(key_a, key_b): {signals}}. A pair is a candidate when any one signal holds: a card declares it (card), one issue references the
    other (reference), the two share at least `overlap_title_words` meaningful title words (title-words), they name the same file path (path)
    or the same identifier (identifier)."""
    out: dict[tuple, set] = {}
    keyset = set(keys)

    def add(a: str, b: str, signal: str) -> None:
        if a != b and a in keyset and b in keyset:
            out.setdefault(ordered(a, b), set()).add(signal)

    words = {k: title_words(titles[k]) for k in keys}
    paths = {k: set(PATH.findall(texts.get(k, ""))) for k in keys}
    idents = {k: set(IDENT.findall(texts.get(k, ""))) for k in keys}
    for k in keys:
        card = cards_by_key.get(k, {})
        for f in ("hard-depends-on", "blocks", "soft-related", "overlap-candidates"):
            for item in re.split(r"[,\s]+", card.get(f, "none")):
                item = item.split(":", 1)[0].strip()
                if KEY.fullmatch(item):
                    add(k, item, "card")
        prefix = keymod.parse_key(k)[0]
        for other in keys:
            if other == k:
                continue
            n = keymod.parse_key(other)[1]
            if re.search(rf"(?<![\w-]){re.escape(other)}(?!\d)", texts.get(k, "")) or (
                keymod.parse_key(other)[0] == prefix
                and re.search(rf"(?<![\w/#])#{n}(?!\d)", texts.get(k, ""))
            ):
                add(k, other, "reference")
    for i, a in enumerate(keys):
        for b in keys[i + 1 :]:
            if len(words[a] & words[b]) >= TITLE_WORDS:
                add(a, b, "title-words")
            if paths[a] & paths[b]:
                add(a, b, "path")
            if idents[a] & idents[b]:
                add(a, b, "identifier")
    return out


def make_slices(units: list[tuple[str, list[str]]], pairs: dict) -> list[dict]:
    """Slices of whole themes of at most SLICE_SIZE issues, in theme order; a slice with no candidate pair is dropped. A pair belongs to the
    slice that holds its first key."""
    raw: list[dict] = []
    cur = {"themes": [], "keys": []}
    for name, ks in units:
        if cur["keys"] and len(cur["keys"]) + len(ks) > SLICE_SIZE:
            raw.append(cur)
            cur = {"themes": [], "keys": []}
        cur["themes"].append(name)
        cur["keys"] += ks
    if cur["keys"]:
        raw.append(cur)
    owner = {k: i for i, s in enumerate(raw) for k in s["keys"]}
    for s in raw:
        s["pairs"] = []
    for pair in sorted(pairs, key=lambda p: (order_key(p[0]), order_key(p[1]))):
        raw[owner[pair[0]]]["pairs"].append(pair)
    out = [s for s in raw if s["pairs"]]
    for i, s in enumerate(out, 1):
        s["slice"] = f"{i:02d}"
    return out


# ---------------------------------------------------------------- the report stub
def _fill(text: str, values: dict) -> str:
    for k, v in values.items():
        text = text.replace("{{RF_PLACEHOLDER:%s}}" % k, cards.workers_safe(v))
    return text


def report_text(
    template: str,
    run_id: str,
    slice_info: dict,
    titles: dict,
    pair_ids: dict,
    signals: dict,
) -> str:
    head, rest = template.split("<!-- issues-begin -->\n", 1)
    issue_block, rest = rest.split("<!-- issues-end -->\n", 1)
    mid, rest = rest.split("<!-- pairs-begin -->\n", 1)
    pair_block, tail = rest.split("<!-- pairs-end -->\n", 1)
    head = _fill(
        head,
        {
            "m_slice": slice_info["slice"],
            "m_run": run_id,
            "m_count": str(len(slice_info["keys"])),
            "m_pairs": str(len(slice_info["pairs"])),
        },
    )
    issues = "\n".join(
        _fill(issue_block, {"m_key": k, "m_title": render.untrusted_title(titles[k])})
        for k in slice_info["keys"]
    )
    pairs = "\n".join(
        _fill(
            pair_block,
            {
                "m_pair": pair_ids[p],
                "m_a": p[0],
                "m_b": p[1],
                "m_signals": ", ".join(sorted(signals[p])),
            },
        )
        for p in slice_info["pairs"]
    )
    return (
        head
        + "<!-- issues-begin -->\n"
        + issues
        + "<!-- issues-end -->\n"
        + mid
        + "<!-- pairs-begin -->\n"
        + pairs
        + "<!-- pairs-end -->\n"
        + tail
    )


def link_types_text() -> str:
    return "\n".join(f"- `{t}`" for t in LINK_TYPES)


def adjustments_text() -> str:
    return "\n".join(f"- `{f}`" for f in ADJUSTMENT_FORMS)


# ---------------------------------------------------------------- parsing and checking a filled report
def parse_report(text: str) -> tuple[dict, dict]:
    """({key: {field: value}}, {pair id: {field: value}}) of a links report."""
    issues: dict = {}
    pairs: dict = {}
    cur: dict | None = None
    field = None
    for line in text.split("\n"):
        m = re.match(r"^## (ISSUE|PAIR) (\S+)\s*$", line)
        if m:
            cur, field = {}, None
            (issues if m.group(1) == "ISSUE" else pairs)[m.group(2)] = cur
            continue
        if cur is None or not line.strip() or line.startswith("<!--"):
            continue
        if line.startswith("  ") and field:
            cur[field] += "\n" + render.untrusted_title(line, cards.WORKER_TEXT_CAP)
            continue
        f = re.match(r"^([A-Za-z][A-Za-z -]*?):[ \t]?(.*)$", line)
        if f:
            field = f.group(1).strip()
            cur[field] = render.untrusted_title(f.group(2), cards.WORKER_TEXT_CAP)
    return issues, pairs


def parse_adjustment(adj: str):
    """(form, keys, kind or None, text) or None when the line is not one of the forms."""
    if adj == "none":
        return "none", (), None, ""
    m = re.fullmatch(r"confirmed:\s*(.+)", adj)
    if m:
        return "confirmed", (), None, m.group(1)
    m = re.fullmatch(
        rf"add-dependency ({KEY.pattern}) needs ({KEY.pattern}) (hard|partial):\s*(.+)",
        adj,
    )
    if m:
        return "add-dependency", (m.group(1), m.group(2)), m.group(3), m.group(4)
    m = re.fullmatch(
        rf"add-overlap ({KEY.pattern}) ({KEY.pattern}) (merge-scope|link-only):\s*(.+)",
        adj,
    )
    if m:
        return "add-overlap", (m.group(1), m.group(2)), m.group(3), m.group(4)
    m = re.fullmatch(rf"same-owner ({KEY.pattern}) ({KEY.pattern}):\s*(.+)", adj)
    if m:
        return "same-owner", (m.group(1), m.group(2)), None, m.group(3)
    return None


def check_pair(pid: str, pair: dict, a: str, b: str, known: set) -> list[str]:
    problems: list[str] = []
    for f in ("Issues", "type", "evidence", "adjustment", "recommended-answer"):
        if not pair.get(f, "").strip():
            problems.append(f"pair {pid}: the field {f!r} is missing or empty")
    if problems:
        return problems
    if pair["type"] not in LINK_TYPES:
        problems.append(
            f"pair {pid}: type {pair['type']!r} is not one of {', '.join(LINK_TYPES)}"
        )
    parsed = parse_adjustment(pair["adjustment"])
    if parsed is None:
        problems.append(
            f"pair {pid}: the adjustment {pair['adjustment']!r} is not one of the forms none, confirmed:, add-dependency, add-overlap or same-owner"
        )
    else:
        form, ks, _kind, _text = parsed
        for k in ks:
            if k not in known:
                problems.append(
                    f"pair {pid}: the adjustment names {k}, which is not a key of this run"
                )
            elif k not in (a, b):
                problems.append(
                    f"pair {pid}: the adjustment names {k}, which is not one of the pair's two issues"
                )
        if form == "add-dependency" and ks and ks[0] == ks[1]:
            problems.append(f"pair {pid}: an issue cannot need itself")
        if pair["type"] == "none" and form not in ("none", "confirmed"):
            problems.append(f"pair {pid}: type none cannot carry the adjustment {form}")
    for f in ("adjustment", "recommended-answer"):
        if GATE_DECIDES.search(pair[f]):
            problems.append(
                f"pair {pid}: the {f} decides a gate (an owner hold, permission, spend or removal), which a link judgment never does"
            )
    return problems


def check_slices(run: state.Run, cfg: dict) -> tuple[list[str], dict]:
    """(problems, {"pairs": {pid: {a, b, type, adjustment, ...}}, "files": [rel...]}) over every slice of plan/links/slices.tsv."""
    problems: list[str] = []
    slices = tables.read(run.p("plan", "links", "slices.tsv"))
    pair_rows = {r["pair_id"]: r for r in tables.read(run.p("plan", "pairs.tsv"))}
    known = {r["key"] for r in tables.read(run.p("keys.tsv"))} | (
        {r["key"] for r in tables.read(run.p("known.tsv"))}
        if run.p("known.tsv").is_file()
        else set()
    )
    judged: dict = {}
    files: list[str] = []
    for s in slices:
        rel = f"plan/links/links-{s['slice']}.md"
        files.append(rel)
        if not run.p(rel).is_file():
            problems.append(f"{rel}: the file is missing")
            continue
        text, original = cards.batch_state(run, rel, wave=4)
        if workers.FILL.search(text):
            problems.append(f"{rel}: the file is still a stub (a fill marker is left)")
            continue
        if original is None:
            problems.append(
                f"{rel}: no recorded stub to compare with (no worker wave was started for it)"
            )
            continue
        if not workers.matches_stub(original, text, flipped_ok=True):
            problems.append(f"{rel}: text outside the fill markers changed")
            continue
        issues, pairs = parse_report(text)
        expected_keys = set(filter(None, s["keys"].split(",")))
        if set(issues) != expected_keys:
            problems.append(f"{rel}: the ISSUE blocks are not the slice's issues")
        want = {pid for pid, r in pair_rows.items() if r["key_a"] in expected_keys}
        if set(pairs) != want:
            problems.append(
                f"{rel}: the PAIR blocks ({', '.join(sorted(pairs))}) are not the slice's pairs ({', '.join(sorted(want))})"
            )
            continue
        for pid in sorted(pairs):
            row = pair_rows[pid]
            ps = check_pair(
                f"{pid} in {rel}", pairs[pid], row["key_a"], row["key_b"], known
            )
            problems.extend(ps)
            if not ps:
                judged[pid] = {
                    "a": row["key_a"],
                    "b": row["key_b"],
                    **pairs[pid],
                    "slice": s["slice"],
                }
    return problems, {"pairs": judged, "files": files}


# ---------------------------------------------------------------- apply
def plan_rows(run: state.Run, judged: dict) -> dict[str, list[dict]]:
    """The rows of the five plan files, computed from the judged pairs and the cards' open questions; a pure function of the run's files."""
    deps, overlaps, same, connected = [], [], [], []
    for pid in sorted(judged, key=lambda p: int(p[1:])):
        j = judged[pid]
        form = parse_adjustment(j["adjustment"])
        ev = f"links report {j['slice']} pair {pid}"
        if j["type"] != "none":
            connected.append(
                {"key_a": j["a"], "key_b": j["b"], "kind": j["type"], "evidence": ev}
            )
        if form and form[0] == "add-dependency":
            deps.append(
                {
                    "from_key": form[1][0],
                    "to_key": form[1][1],
                    "kind": form[2],
                    "scope": form[3] if form[2] == "partial" else "",
                    "condition": "",
                    "evidence": ev,
                }
            )
        elif form and form[0] == "add-overlap":
            a, b = ordered(*form[1])
            overlaps.append({"key_a": a, "key_b": b, "kind": form[2], "evidence": ev})
        elif form and form[0] == "same-owner":
            a, b = ordered(*form[1])
            same.append({"key_a": a, "key_b": b, "evidence": ev})
    questions = []
    for f in sorted(run.p("cards").glob("batch-*.md")):
        for key, card in cards.parse_cards(f.read_text(encoding="utf-8")).items():
            raw = card.get("open-questions", "none")
            if raw.strip() == "none":
                continue
            for line in raw.split("\n"):
                parts = [
                    p.strip() for p in re.sub(r"^-\s*", "", line.strip()).split("|")
                ]
                if len(parts) == 3 and all(parts):
                    questions.append(
                        {
                            "key": key,
                            "question": snapshot.cell(parts[0]),
                            "kind": parts[1],
                            "answer": snapshot.cell(parts[2]),
                        }
                    )
    return {
        "link-dependencies.tsv": deps,
        "overlaps.tsv": overlaps,
        "same-owner.tsv": same,
        "questions.tsv": questions,
        "connected.tsv": connected,
    }


def apply_links(run: state.Run, judged: dict, dry_run: bool) -> list[str]:
    """Write the plan files; returns the run-relative paths whose content changed (or would change under `dry_run`, which writes nothing)."""
    changed = []
    for name, rows in plan_rows(run, judged).items():
        path = run.p("plan", name)
        before = path.read_text(encoding="utf-8") if path.is_file() else None
        if before != tables.render(name, rows):
            changed.append(f"plan/{name}")
            if not dry_run:
                tables.write(path, rows, name)
    return changed


def repeat_safe(run: state.Run) -> bool:
    """`ends_4` reruns `apply links --dry-run` and requires zero changed files; true when the run has no link slice."""
    if not run.p("plan", "links", "slices.tsv").is_file():
        return True
    cfg = (
        json.loads(run.p("config.lock.json").read_text(encoding="utf-8"))
        if run.p("config.lock.json").is_file()
        else {}
    )
    problems, got = check_slices(run, cfg)
    return not problems and not apply_links(run, got["pairs"], dry_run=True)


def theme_units(run: state.Run) -> list[tuple[str, list[str]]]:
    parsed = themes.parse_themes(
        themes.split_sections(
            run.p("plan", "buckets.md").read_text(encoding="utf-8")
        ).get("Themes", "")
    )
    return [(t["name"], t["rows"]) for t in parsed]


state.links_repeat_safe = repeat_safe
