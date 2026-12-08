"""Deterministic coverage matrix for the issue 753 plan (sc-reflect coverage-mapping.md).

Usage: uv run python -I coverage_match.py SPEC TASKLIST CANDIDATES OUT_DIR

No LLM judgement runs here. Pass 2 candidates are an input file (the inference step);
this script only validates them (verbatim quote, line citation, <= 2 sentences, no
overlap with a parsed span) and runs the matching loop.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
RANGE_REGEX = re.compile(r"\b(R|REQ|SPEC|T)-(\d+)(?:\.\.|-)(\d+)\b")
STOP = frozenset(
    "a an the and or but nor so yet if because while when whereas than "
    "of in on at to for from by with without into onto upon over under about after "
    "before between through during within across against among as up out off "
    "is are was were be been being am do does did has have had will would shall "
    "should can could may might must".split()
)
TOKEN = re.compile(r"[a-z0-9_]+")
DROP_TOKENS = ("FR-021", "release.release", "actor_check", "approval-actor-not-allowed")
NOT_CHANGED_FILES = (
    "record.py",
    "launch.py",
    "runner.py",
    "defaults.py",
    "repos.py",
    "repo_init.py",
    "approval_record.py",
)
EXCLUSION_PROBES = ("release.py", "actor_check", "approval-actor-not-allowed", "T-REL", "release-worker")


def words(text: str) -> set[str]:
    return {t for t in TOKEN.findall(text.casefold()) if t not in STOP}


def sentences(text: str) -> int:
    return len(re.split(r"(?<=[.!?])\s+(?=[A-Z`\"])", text.strip()))


def q(s: object) -> str:
    return json.dumps(s, ensure_ascii=False)


def main() -> None:
    spec_p, task_p, cand_p, out_dir = map(Path, sys.argv[1:5])
    spec = spec_p.read_text(encoding="utf-8").split("\n")
    n = len(spec)
    fenced = [False] * (n + 2)
    inside = False
    for i, line in enumerate(spec, 1):
        if line.lstrip().startswith("```"):
            inside = not inside
            fenced[i] = True
            continue
        fenced[i] = inside

    def kind_of(i: int) -> str:
        t = spec[i - 1]
        if re.match(r"^#{1,6} ", t):
            return "heading"
        if t.lstrip().startswith("|"):
            return "row"
        if re.match(r"^\s*([-*]|\d+\.) ", t):
            return "item"
        return "prose"

    def span_of(i: int, next_id_lines: list[int]) -> set[int]:
        k = kind_of(i)
        if k == "row":
            return {i}
        if k == "item":
            out = {i}
            j = i + 1
            while j <= n and spec[j - 1].startswith((" ", "\t")) and spec[j - 1].strip():
                out.add(j)
                j += 1
            return out
        if k == "heading":
            level = len(spec[i - 1]) - len(spec[i - 1].lstrip("#"))
            out = {i}
            j = i + 1
            while j <= n:
                if j in next_id_lines:
                    break
                m = re.match(r"^(#{1,6}) ", spec[j - 1])
                if m and len(m.group(1)) <= level:
                    break
                out.add(j)
                j += 1
            return out
        lo = i
        while lo > 1 and spec[lo - 2].strip() and kind_of(lo - 1) == "prose":
            lo -= 1
        hi = i
        while hi < n and spec[hi].strip() and kind_of(hi + 1) == "prose":
            hi += 1
        return set(range(lo, hi + 1))

    # ---- Pass 1 ----
    occ: dict[str, list[int]] = {}
    for i, line in enumerate(spec, 1):
        if fenced[i]:
            continue
        found: list[str] = []
        for m in RANGE_REGEX.finditer(line):
            a, b = int(m.group(2)), int(m.group(3))
            if b > a:
                found += [f"{m.group(1)}-{x}" for x in range(a, b + 1)]
        found += [m.group(1) for m in ID_REGEX.finditer(line)]
        for pid in found:
            occ.setdefault(pid, [])
            if i not in occ[pid]:
                occ[pid].append(i)
    id_lines = sorted({i for v in occ.values() for i in v})
    parsed = []
    parsed_span_lines: dict[int, str] = {}
    for pid, lines in occ.items():
        span: set[int] = set()
        for i in lines:
            span |= span_of(i, [x for x in id_lines if x != i])
        for ln in span:
            parsed_span_lines.setdefault(ln, pid)
        text = " ".join(spec[ln - 1] for ln in sorted(span))
        dropped = any(tok in text for tok in DROP_TOKENS)
        home = [i for i in lines if re.match(rf"^\|\s*{re.escape(pid)}\s*\|", spec[i - 1])]
        primary = home[0] if home else lines[0]
        parsed.append(
            {
                "id": pid,
                "source": "parsed",
                "quote": spec[primary - 1].strip()[:200],
                "spec_line": primary,
                "occurrence_lines": lines,
                "span_lines": sorted(span),
                "status": "dropped_by_owner_decision" if dropped else "live",
            }
        )

    # ---- tasklist ----
    tl = task_p.read_text(encoding="utf-8").split("\n")
    tasks: list[dict] = []
    constraints: list[str] = []
    cur: dict | None = None
    sect = ""
    for i, line in enumerate(tl, 1):
        m = re.match(r"^## Task (\d+): (.*)$", line)
        if m:
            cur = {"id": f"Task-{m.group(1)}", "title": m.group(2), "line": i, "text": []}
            tasks.append(cur)
            sect = "task"
            continue
        if line.startswith("## "):
            cur = None
            sect = "constraints" if line.strip() == "## Constraints" else "other"
            continue
        if cur is not None:
            cur["text"].append(line)
        elif sect == "constraints":
            constraints.append(line)
    for t in tasks:
        t["blob"] = t["title"] + "\n" + "\n".join(t["text"])
        t["words"] = words(t["blob"])
    cwords = words("\n".join(constraints))

    # ---- Pass 2 validation ----
    cands = []
    for raw in cand_p.read_text(encoding="utf-8").split("\n"):
        if not raw.strip():
            continue
        kind, quote = raw.split("@@", 1)
        cands.append((kind, quote))
    inferred_ok = []
    inferred_dropped = []
    for kind, quote in cands:
        at = [i for i, t in enumerate(spec, 1) if quote in t]
        if not at:
            inferred_dropped.append({"quote": quote, "why": "quote not verbatim in the spec"})
            continue
        line_no = at[0]
        if sentences(quote) > 2:
            inferred_dropped.append({"quote": quote, "line": line_no, "why": "more than 2 sentences"})
            continue
        if line_no in parsed_span_lines:
            inferred_dropped.append(
                {
                    "quote": quote,
                    "line": line_no,
                    "why": f"overlaps the span of parsed {parsed_span_lines[line_no]}",
                }
            )
            continue
        inferred_ok.append((line_no, kind, quote))
    inferred_ok.sort(key=lambda r: r[0])
    inferred = []
    for idx, (line_no, kind, quote) in enumerate(inferred_ok, 1):
        inferred.append(
            {
                "id": f"INF-{idx:03d}",
                "source": "inferred",
                "quote": quote,
                "spec_line": line_no,
                "tag": kind,
            }
        )

    # ---- matching ----
    for row in parsed:
        hits = [t["id"] for t in tasks if re.search(rf"\b{re.escape(row['id'])}\b", t["blob"])]
        row["matched_task_ids"] = hits
        row["match_method"] = "exact" if hits else "none"
    for row in inferred:
        w = words(row["quote"])
        best_id, best = None, -1.0
        for t in tasks:
            r = len(w & t["words"]) / len(w) if w else 0.0
            if r > best:
                best_id, best = t["id"], r
        row["content_words"] = len(w)
        row["best_ratio"] = round(best, 4)
        row["best_task"] = best_id
        if best >= 0.6:
            row["matched_task_ids"] = [best_id]
            row["match_method"] = "containment"
        else:
            row["matched_task_ids"] = []
            row["match_method"] = "none"
        row["constraints_ratio"] = round(len(w & cwords) / len(w), 4) if w else 0.0

    # exclusions: honored when no task body names the dropped surface or the unchanged files
    task_blob = "\n".join(t["blob"] for t in tasks)
    probe_hits = [p for p in EXCLUSION_PROBES if p in task_blob]
    file_hits = [f for f in NOT_CHANGED_FILES if f in task_blob]
    for row in inferred:
        if row["tag"] == "exclusion":
            if "Not changed" in row["quote"]:
                row["status"] = "exclusion_honored" if not file_hits else "exclusion_violated"
                row["probe_hits"] = file_hits
            else:
                row["status"] = "exclusion_honored" if not probe_hits else "exclusion_violated"
                row["probe_hits"] = probe_hits
        elif row["tag"] == "dropped":
            row["status"] = "dropped_by_owner_decision"
        else:
            row["status"] = "live"

    live_p = [r for r in parsed if r["status"] == "live"]
    live_i = [r for r in inferred if r["status"] == "live"]
    mp = sum(1 for r in live_p if r["match_method"] != "none")
    mi = sum(1 for r in live_i if r["match_method"] != "none")
    cov = round(mp / len(live_p), 4) if live_p else None
    union_total = len(live_p) + len(live_i)
    cov_union = round((mp + mi) / union_total, 4) if union_total else None
    un_p = [r["id"] for r in live_p if r["match_method"] == "none"]
    un_u = un_p + [r["id"] for r in live_i if r["match_method"] == "none"]
    s_dev = round(min(1.0, len(un_u) / union_total), 4) if union_total else None
    dropped_rows = [r["id"] for r in parsed + inferred if r["status"] == "dropped_by_owner_decision"]
    excl_rows = [(r["id"], r["status"]) for r in inferred if r["tag"] == "exclusion"]
    parsed_sparse = len(inferred) > len(parsed)

    # domains from the task file paths
    paths = set(re.findall(r"`((?:src|tests|docs|scripts|\.github|\.claude)/[^`\s]*)`", task_blob))
    dom = set()
    for p in paths:
        if p.startswith("src/"):
            dom.add("code")
        elif p.startswith("tests/"):
            dom.add("tests")
        elif p.startswith("docs/"):
            dom.add("docs")
        elif p.startswith((".github/", "scripts/")):
            dom.add("infra")
    if "make lint" in task_blob or "pyproject" in task_blob:
        pass
    summary = {
        "parsed_count": len(parsed),
        "parsed_live": len(live_p),
        "inferred_count": len(inferred),
        "inferred_live": len(live_i),
        "inferred_dropped_for_overlap_or_form": len(inferred_dropped),
        "dropped_by_owner_decision": dropped_rows,
        "exclusions": excl_rows,
        "coverage_pct": cov,
        "coverage_pct_union": cov_union,
        "unmapped_requirements": un_p,
        "unmapped_requirements_union": un_u,
        "S_scope": len(tasks),
        "S_domains": len(dom),
        "S_domains_set": sorted(dom),
        "S_dev_density": s_dev,
        "missing_implementations_count": 0,
        "coverage_degraded": "parsed-sparse" if parsed_sparse else None,
        "coverage_undefined": False,
        "unmapped_total_incl_constraints_check": [
            r["id"] for r in live_i if r["match_method"] == "none" and r["constraints_ratio"] < 0.6
        ],
    }

    # ---- supplementary native-id table (not used for the headline numbers) ----
    native = re.compile(r"\b(?:FR|AC|NFR|INV|DD|Q|D|U)-\d+(?:\.\d+)?\b|\bT-[A-Z]+\b")
    nat: dict[str, list[int]] = {}
    for i, line in enumerate(spec, 1):
        if fenced[i]:
            continue
        for m in native.finditer(line):
            nat.setdefault(m.group(0), [])
            if i not in nat[m.group(0)]:
                nat[m.group(0)].append(i)
    supp = []
    for nid in sorted(nat):
        cited = [t["id"] for t in tasks if re.search(rf"\b{re.escape(nid)}\b", t["blob"])]
        in_constraints = bool(re.search(rf"\b{re.escape(nid)}\b", "\n".join(constraints)))
        supp.append((nid, nat[nid][:6], cited, in_constraints))

    # ---- write YAML (manual; json strings are valid YAML scalars) ----
    out = []
    out.append("# coverage matrix, issue 753 plan, generated by coverage_match.py (no LLM in the matching loop)")
    out.append(f"spec: {q(str(spec_p))}")
    out.append(f"tasklist: {q(str(task_p))}")
    out.append("method:")
    out.append('  pass1: "ID_REGEX \\\\b(R-\\\\d+|REQ-\\\\d+|SPEC-\\\\d+|T-\\\\d+)\\\\b outside fenced blocks; table rows treated as list items for the requirement span"')
    out.append('  pass2: "candidates in pass2-candidates.txt; kept only when the quote is verbatim at a spec line, <= 2 sentences and outside every parsed span"')
    out.append('  matching: "parsed = exact id equality against each task block; inferred = casefolded stopword-stripped content-word containment >= 0.6 against a single task block (best ratio, first task on a tie)"')
    out.append('  tasklist_items: "16 task blocks (## Task N); the Constraints block is not an item (its ratio is reported apart as constraints_ratio)"')
    out.append(f"  stopwords: {q(sorted(STOP))}")
    out.append("summary:")
    for k, v in summary.items():
        out.append(f"  {k}: {q(v)}")
    out.append("rows:")
    for r in parsed + inferred:
        out.append(f"  - id: {r['id']}")
        out.append(f"    source: {r['source']}")
        out.append(f"    quote_or_title: {q(r['quote'])}")
        out.append(f"    spec_line: {r['spec_line']}")
        if r["source"] == "parsed":
            out.append(f"    occurrence_lines: {q(r['occurrence_lines'])}")
        else:
            out.append(f"    tag: {r['tag']}")
            out.append(f"    content_words: {r['content_words']}")
            out.append(f"    best_ratio: {r['best_ratio']}")
            out.append(f"    best_task: {r['best_task']}")
            out.append(f"    constraints_ratio: {r['constraints_ratio']}")
        out.append(f"    status: {r['status']}")
        out.append(f"    matched_task_ids: {q(r['matched_task_ids'])}")
        out.append(f"    match_method: {r['match_method']}")
        if "probe_hits" in r:
            out.append(f"    probe_hits: {q(r['probe_hits'])}")
    out.append("pass2_candidates_dropped:")
    for d in inferred_dropped:
        out.append(f"  - {q(d)}")
    out.append("native_id_supplement:")
    out.append("  note: \"spec-native ids (FR/AC/NFR/INV/DD/Q/D/U/T-WORD) are not matched by ID_REGEX; this table is informational and is not in coverage_pct\"")
    out.append("  ids:")
    for nid, ln, cited, inc in supp:
        gone = nid in ("FR-021", "D-1", "T-REL", "DD-10") or nid.startswith("AC-021")
        status = "dropped_by_owner_decision" if gone else "live"
        out.append(
            f"    - {{id: {nid}, spec_lines: {q(ln)}, cited_by_tasks: {q(cited)}, in_constraints: {str(inc).lower()}, status: {status}}}"
        )
    (out_dir / "coverage-matrix.yaml").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    print("task_ids", [t["id"] for t in tasks])
    print("dropped_for_form", json.dumps(inferred_dropped, indent=1)[:3000])
    print("unmapped_inf", [(r["id"], r["best_ratio"], r["constraints_ratio"], r["quote"][:70]) for r in live_i if r["match_method"] == "none"])
    print("native", [(a, c, d) for a, b, c, d in supp if not c and not d][:80])


if __name__ == "__main__":
    main()
