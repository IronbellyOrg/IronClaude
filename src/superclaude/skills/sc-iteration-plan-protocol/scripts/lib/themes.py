"""Wave 3, the themes: the `buckets.md` stub, its prompt values and `check buckets` (REQ 5.6, design section 7.2).

`buckets.md` has a Themes section (one `### Theme: <name>` block per theme, or per part `<name>/<n>`, each with its closed `feature`
and `feature_reason`, an optional `evidence` line and ranked rows `- <KEY> | <rank> | <note>`) and a Dependencies section in one grammar:

    - <story> -> <prerequisite> | <kind> | <scope or -> | <condition or -> | <evidence>        kinds hard, partial, conditional, completion, planned-order
    - <story> | after-state | <predicate> | <resolver> | <evidence>

The story on the left of an arrow waits for the one on the right. Every word list is read from `data/vocabulary.json`; no name is typed here.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import cards, render, state, tables, workers

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)
with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
    THRESHOLDS = json.load(_fh)

THEME_SIZE_LIMIT = THRESHOLDS["link_slice_size"]
OTHER = VOCAB["feature_other_id"]
WORKER_REASONS = [
    "listed",
    "meaning",
    "none",
]  # approver-choice comes only from a `feature` ruling, never from a worker
EDGE_KINDS = [k for k in VOCAB["dependency_kinds"] if k != "after-state"]
ORDER_KINDS = {
    "hard",
    "partial",
    "completion",
    "planned-order",
}  # kinds that constrain order; conditional and after-state do not
KEY = re.compile(r"[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*")
PART = re.compile(r"^(.*)/([0-9]+)$")


def features_text(cfg: dict) -> str:
    lines = [
        f"- `{f['id']}` ({f['name']}): {f['meaning']} Listed themes: {', '.join(f['themes']) or 'none'}."
        for f in cfg["features"]
    ]
    lines.append(
        f"- `{OTHER}` (Other): a theme that fits no configured feature; its reason is `none`."
    )
    return "\n".join(lines)


def stub_text(template: str, run_id: str, count: int, cfg: dict) -> str:
    for k, v in {
        "m_run": run_id,
        "m_count": str(count),
        "m_features": features_text(cfg),
    }.items():
        template = template.replace("{{RF_PLACEHOLDER:%s}}" % k, cards.workers_safe(v))
    return template


def _order(key: str) -> tuple:
    prefix, _, number = key.rpartition("-")
    return prefix, int(number)


def place_stub_text(
    template: str,
    base_text: str,
    run_id: str,
    cfg: dict,
    manifest_keys: set[str],
    known: set[str],
) -> tuple[str, list[str], list[str]]:
    """The `place` stub of a refresh: the themes and dependency lines of the earlier build kept as they are (a theme loses the rows of
    issues that left the run, and a dependency line that names a key the run no longer knows is dropped), a fill marker after each theme
    for the rows of new issues, one for new themes and one for new dependency lines. A worker cannot change a kept line, because the
    checker compares the filled file with this stub outside the markers.

    Returns (stub text, new keys, dropped keys). With no new key the stub holds no marker and needs no worker."""
    sections = split_sections(base_text)
    blocks: list[dict] = []
    for line in sections.get("Themes", "").split("\n"):
        if line.startswith("### Theme: "):
            blocks.append({"head": line, "lines": []})
        elif blocks:
            blocks[-1]["lines"].append(line)
    kept_keys: set[str] = set()
    dropped: list[str] = []
    theme_lines: list[tuple[str, str | None]] = []  # (text, marker name or None)
    for n, b in enumerate(blocks, 1):
        body = []
        for line in b["lines"]:
            if line.startswith("- "):
                key = line[2:].split("|", 1)[0].strip()
                if KEY.fullmatch(key) and key not in manifest_keys:
                    dropped.append(key)
                    continue
                if KEY.fullmatch(key):
                    kept_keys.add(key)
                    body.append(line)
                    continue
            if line.strip():
                body.append(line)
        if any(ln.startswith("- ") for ln in body):
            theme_lines.append(("\n".join([b["head"], *body]), f"add-{n}"))
    new = sorted(manifest_keys - kept_keys, key=_order)
    dep_lines = []
    for line in sections.get("Dependencies", "").split("\n"):
        if not line.strip():
            continue
        edges, _bad = parse_dependencies(line)
        if (
            line.startswith("- ")
            and edges
            and any(
                end and end not in known for e in edges for end in (e["from"], e["to"])
            )
        ):
            continue
        dep_lines.append(line)
    marked = bool(new)
    themes_text = "\n".join(
        text + ("\n{{RF_PLACEHOLDER:%s}}" % marker if marked else "")
        for text, marker in theme_lines
    )
    if marked:
        themes_text += ("\n" if themes_text else "") + "{{RF_PLACEHOLDER:themes}}"
    deps_text = "\n".join(dep_lines) + (
        ("\n" if dep_lines else "") + "{{RF_PLACEHOLDER:dependencies}}"
        if marked
        else ""
    )
    text = stub_text(template, run_id, len(manifest_keys), cfg)
    text = text.replace("{{RF_PLACEHOLDER:themes}}", themes_text, 1).replace(
        "{{RF_PLACEHOLDER:dependencies}}", deps_text, 1
    )
    if new:
        text = text.replace(
            f"Issues: {len(manifest_keys)}\n",
            f"Issues: {len(manifest_keys)}\nNew issues to place: {', '.join(new)}\n",
            1,
        )
    return text, new, sorted(set(dropped))


def vocabulary_text() -> str:
    return "\n".join(
        [
            f"- `feature_reason`: {', '.join(WORKER_REASONS)}",
            f"- dependency kinds with a scope or condition: {', '.join(EDGE_KINDS)}, and `after-state` for a wait on the world",
            f"- a theme size limit: {THEME_SIZE_LIMIT} issues; split a larger theme into parts `<name>/1`, `<name>/2`, each with the same feature",
        ]
    )


# ---------------------------------------------------------------- parsing
def split_sections(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    name = None
    for line in text.split("\n"):
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            name = m.group(1)
            out[name] = ""
        elif name is not None:
            out[name] += line + "\n"
    return out


def parse_themes(section: str) -> list[dict]:
    themes: list[dict] = []
    cur: dict | None = None
    for line in section.split("\n"):
        m = re.match(r"^### Theme: (.+?)\s*$", line)
        if m:
            name = render.untrusted_title(m.group(1), cards.WORKER_TEXT_CAP)
            part = PART.match(name)
            cur = {
                "name": name,
                "base": part.group(1) if part else name,
                "feature": "",
                "reason": "",
                "evidence": "",
                "rows": [],
                "bad": [],
                "dupes": [],
            }
            themes.append(cur)
            continue
        if cur is None or not line.strip():
            continue
        f = re.match(r"^(feature|feature_reason|evidence):[ \t]?(.*)$", line)
        if f:
            field = {"feature_reason": "reason"}.get(f.group(1), f.group(1))
            if cur[field]:
                cur["dupes"].append(f.group(1))
            cur[field] = render.untrusted_title(f.group(2), cards.WORKER_TEXT_CAP)
        elif line.startswith("- "):
            parts = [p.strip() for p in line[2:].split("|")]
            if (
                len(parts) == 3
                and KEY.fullmatch(parts[0])
                and re.fullmatch(r"[1-9][0-9]*", parts[1])
                and parts[2]
            ):
                cur["rows"].append(parts[0])
            else:
                cur["bad"].append(line.strip())
    return themes


def parse_dependencies(section: str) -> tuple[list[dict], list[str]]:
    edges: list[dict] = []
    bad: list[str] = []
    for line in section.split("\n"):
        if not line.startswith("- "):
            continue
        parts = [p.strip() for p in line[2:].split("|")]
        head = parts[0]
        if len(parts) == 5 and parts[1] == "after-state" and KEY.fullmatch(head):
            if all(parts[2:]):
                edges.append(
                    {
                        "from": head,
                        "to": None,
                        "kind": "after-state",
                        "scope": "",
                        "condition": parts[2],
                        "resolver": parts[3],
                        "evidence": parts[4],
                    }
                )
                continue
        m = re.fullmatch(r"(\S+) -> (\S+)", head)
        if len(parts) == 5 and m and parts[1] in EDGE_KINDS:
            scope, cond = (
                ("" if parts[2] == "-" else parts[2]),
                ("" if parts[3] == "-" else parts[3]),
            )
            edges.append(
                {
                    "from": m.group(1),
                    "to": m.group(2),
                    "kind": parts[1],
                    "scope": scope,
                    "condition": cond,
                    "evidence": parts[4],
                }
            )
            continue
        bad.append(line.strip())
    return edges, bad


def find_cycle(edges: list[dict]) -> list[str] | None:
    graph: dict[str, list[str]] = {}
    for e in edges:
        if e["kind"] in ORDER_KINDS and e["to"]:
            graph.setdefault(e["from"], []).append(e["to"])
    color: dict[str, int] = {}
    stack: list[str] = []

    def visit(n: str) -> list[str] | None:
        color[n] = 1
        stack.append(n)
        for m in graph.get(n, []):
            if color.get(m, 0) == 1:
                return stack[stack.index(m) :] + [m]
            if color.get(m, 0) == 0:
                found = visit(m)
                if found:
                    return found
        stack.pop()
        color[n] = 2
        return None

    for n in sorted(graph):
        if color.get(n, 0) == 0:
            found = visit(n)
            if found:
                return found
    return None


# ---------------------------------------------------------------- the check
def check_text(
    text: str, cfg: dict, manifest_keys: set[str], known: set[str]
) -> list[str]:
    """The problems of a filled buckets.md. A problem that names an error code starts with it."""
    problems: list[str] = []
    sections = split_sections(text)
    themes = parse_themes(sections.get("Themes", ""))
    if not themes:
        return ["there is no `### Theme:` block in the Themes section"]
    listed = {name: f["id"] for f in cfg["features"] for name in f["themes"]}
    configured = {f["id"] for f in cfg["features"]}
    seen: dict[str, str] = {}
    base_feature: dict[str, tuple[str, str]] = {}
    for t in themes:
        name = t["name"]
        for b in t["bad"]:
            problems.append(f"theme {name}: the row {b!r} is not `- KEY | rank | note`")
        for d in t["dupes"]:
            problems.append(f"theme {name}: it needs exactly one {d} line, not two")
        if len(t["rows"]) > THEME_SIZE_LIMIT:
            problems.append(
                f"E-ITER-THEME-TOO-LARGE: theme {name} holds {len(t['rows'])} issues, more than {THEME_SIZE_LIMIT}; split it into parts"
            )
        for key in t["rows"]:
            if key not in manifest_keys:
                problems.append(
                    f"theme {name}: {key} is not an issue of this run's cards"
                )
            elif key in seen:
                problems.append(f"{key} is in two themes: {seen[key]} and {name}")
            else:
                seen[key] = name
        feature, reason = t["feature"], t["reason"]
        if not feature or not reason:
            problems.append(
                f"theme {name}: it needs exactly one feature and one feature_reason"
            )
            continue
        if reason not in WORKER_REASONS:
            problems.append(
                f"theme {name}: feature_reason {reason!r} is not one of {', '.join(WORKER_REASONS)}"
            )
            continue
        if feature != OTHER and feature not in configured:
            problems.append(
                f"theme {name}: feature {feature!r} is not a configured feature id or {OTHER}"
            )
            continue
        base = t["base"]
        if base in listed:
            if feature != listed[base] or reason != "listed":
                problems.append(
                    f"theme {name}: it is listed in feature {listed[base]}, so its feature is {listed[base]} with the reason listed"
                )
        elif reason == "listed":
            problems.append(
                f"theme {name}: the reason listed needs the theme's name in a feature's themes"
            )
        if reason == "meaning" and not t["evidence"]:
            problems.append(
                f"theme {name}: the reason meaning needs an evidence line naming what in the theme matches the feature's meaning"
            )
        if (feature == OTHER) != (reason == "none"):
            problems.append(
                f"theme {name}: a theme is in {OTHER} exactly when its reason is none (feature {feature}, reason {reason})"
            )
        if base in base_feature and base_feature[base] != (feature, reason):
            problems.append(
                f"theme {base}: its parts must carry one feature and reason, not {base_feature[base]} and {(feature, reason)}"
            )
        base_feature.setdefault(base, (feature, reason))
    for key in sorted(manifest_keys - set(seen)):
        problems.append(f"{key} is in no theme")
    edges, bad = parse_dependencies(sections.get("Dependencies", ""))
    for line in bad:
        problems.append(
            f"dependency line {line!r} does not parse (`- A -> B | kind | scope | condition | evidence`)"
        )
    for e in edges:
        label = f"{e['from']} -> {e['to']}" if e["to"] else e["from"]
        if not e["evidence"]:
            problems.append(f"dependency {label}: every edge needs its evidence")
        for end in (e["from"], e["to"]):
            if not end:
                continue
            # A prerequisite may be an issue that is already closed (the snapshot holds only open ones); selection ignores it.
            closed_ok = (
                end == e["to"]
                and KEY.fullmatch(end)
                and end.rsplit("-", 1)[0] in {r["key"] for r in cfg["repositories"]}
            )
            if not KEY.fullmatch(end) or (end not in known and not closed_ok):
                problems.append(f"dependency {label}: {end!r} is not a key of this run")
        if e["from"] == e["to"]:
            problems.append(f"dependency {label}: a story cannot wait for itself")
        if e["kind"] == "partial" and not e["scope"]:
            problems.append(
                f"dependency {label}: a partial edge names the part that waits in its scope"
            )
        if e["kind"] == "conditional" and not e["condition"]:
            problems.append(
                f"dependency {label}: a conditional edge states its condition"
            )
    cycle = find_cycle(edges)
    if cycle:
        problems.append(
            "E-ITER-CYCLE: the dependencies form a cycle: " + " -> ".join(cycle)
        )
    return problems


def check_file(run: state.Run, cfg: dict) -> tuple[list[str], str]:
    rel = "plan/buckets.md"
    if not run.p(rel).is_file():
        return [f"{rel}: the file is missing"], rel
    text, original = cards.batch_state(run, rel)
    if workers.FILL.search(text):
        return [f"{rel}: the file is still a stub (a fill marker is left)"], rel
    if original is None:
        return [f"{rel}: no recorded stub to compare with (the driver kept none)"], rel
    if not workers.matches_stub(original, text, flipped_ok=True):
        return [f"{rel}: text outside the fill markers changed"], rel
    manifest = (
        tables.read(run.p("manifest.tsv")) if run.p("manifest.tsv").is_file() else []
    )
    keys = {m["key"] for m in manifest}
    known = set(keys)
    for name in ("keys.tsv", "known.tsv"):
        if run.p(name).is_file():
            known |= {r["key"] for r in tables.read(run.p(name))}
    return check_text(text, cfg, keys, known), rel
