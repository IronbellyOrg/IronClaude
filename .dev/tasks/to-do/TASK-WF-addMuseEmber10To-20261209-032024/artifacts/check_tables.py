"""Check the score tables of MODEL-TIERS.md against the evidence file (run with uv run python).

    check_tables.py [--page PATH] [--evidence CSV] [--head-page PATH] [--stop PATH]

--head-page is the page as committed by Task 13 (git show HEAD:<page> saved to a file).
Prints one line per problem and exits 1 when there is any; otherwise prints "zero mismatches".
"""
import argparse
import csv
import re
import sys
from pathlib import Path

DEFAULT_PAGE = "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md"
PKG = Path(__file__).resolve().parent
FIELDS = ["intelligence", "hle_diamond", "terminal_bench_4_0", "input", "cached_input", "output", "aa_cost_per_task"]
# model-name suffixes that are footnote markers or effort labels, not part of the model name
NAME_RE = re.compile(r"\s*\[[a-z]\]|\s*\((?:max|low|high|xhigh|medium|0902)\)", re.I)


def norm_name(cell):
    n = cell
    while True:
        m = NAME_RE.sub("", n).strip()
        if m == n:
            return n
        n = m


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split(" | ")]


def tables(lines):
    """Yield (preceding_text_line, [row cell lists]) for each markdown table in lines."""
    out, i, last_text = [], 0, ""
    while i < len(lines):
        if lines[i].startswith("| ") and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
            hdr = cells(lines[i])
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith("| "):
                rows.append(cells(lines[i]))
                i += 1
            out.append((last_text, hdr, rows))
            continue
        if lines[i].strip():
            last_text = lines[i].strip()
        i += 1
    return out


def section(text, start, end):
    a = text.index(start)
    b = text.index(end, a + len(start))
    return text[a:b].split("\n")


def num(cell):
    c = cell.replace("$", "").strip()
    try:
        return float(c)
    except ValueError:
        return None


def same_value(cell, ev):
    """Cell text versus an evidence value."""
    if cell.strip() == ev.strip():
        return True
    a, b = num(cell), num(ev)
    return a is not None and b is not None and abs(a - b) < 1e-9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", default=DEFAULT_PAGE)
    ap.add_argument("--evidence", default=str(PKG / "v5-evidence.csv"))
    ap.add_argument("--head-page", required=True)
    ap.add_argument("--stop", default=str(PKG / "part-a-stop.md"))
    a = ap.parse_args()
    problems = []

    page = Path(a.page).read_text()
    head = Path(a.head_page).read_text()

    # evidence
    ev, rows_by_model = {}, {}
    for r in csv.DictReader(open(a.evidence, newline="", encoding="utf-8")):
        k = norm_name(r["model"])
        ev.setdefault(k, {})[r["field"]] = r["value"]
        rows_by_model.setdefault(k, []).append(r)
    stop_text = Path(a.stop).read_text() if Path(a.stop).exists() else ""
    stop_models = {norm_name(m) for m in re.findall(r"^## (.+)$", stop_text, re.M)}

    def has_v5(k):
        try:
            float(ev[k]["intelligence"])
            return True
        except ValueError:
            return False

    def has_not_found(k):
        return any(r["value"].strip() == "not found" for r in rows_by_model[k])

    # evidence rows need quote and index_version_shown
    for k, rows in rows_by_model.items():
        for r in rows:
            if not r["quote"].strip():
                problems.append(f"evidence: {k} {r['field']} has no quote")
            if not r["index_version_shown"].strip():
                problems.append(f"evidence: {k} {r['field']} has no index_version_shown")
            if not r["source_url"].strip():
                problems.append(f"evidence: {k} {r['field']} has no source_url")

    # section 2
    s2 = section(page, "## 2. Full scoreboard", "## 3. By provider")
    t2 = tables(s2)
    assert len(t2) == 2, f"section 2 has {len(t2)} tables, expected 2 (2a, 2b)"
    for label, tbl in (("2a", t2[0][2]), ("2b", t2[1][2])):
        seen = [norm_name(r[0]) for r in tbl]
        for k in {x for x in seen if seen.count(x) > 1}:
            problems.append(f"{k}: appears more than once in {label}")
    rows2a = {norm_name(r[0]): r for r in t2[0][2]}
    rows2b = {norm_name(r[0]): r for r in t2[1][2]}
    for k in rows2a:
        if k in rows2b:
            problems.append(f"{k}: in both 2a and 2b")
    for k in ev:
        if k not in rows2a and k not in rows2b:
            problems.append(f"{k}: in neither 2a nor 2b")
    for k in list(rows2a) + list(rows2b):
        if k not in ev:
            problems.append(f"{k}: on the page but not in the evidence file")

    # 2a rows: numeric cells equal evidence; evidence must hold a v5 score
    col2a = {name: i for i, name in enumerate(t2[0][1])}
    names2a = ["Intelligence (v5.0.2)", "HLE-Diamond %", "Terminal-Bench 4.0 %", "Input", "Cached input", "Output", "AA $/task"]
    for k, r in rows2a.items():
        if k not in ev:
            continue
        if not has_v5(k) or k in stop_models:
            problems.append(f"{k}: in 2a but its evidence has no v5.0.2 score (or it is a stop model)")
        for f, col in zip(FIELDS, names2a):
            if not same_value(r[col2a[col]], ev[k][f]):
                problems.append(f"2a {k} {f}: page '{r[col2a[col]]}' vs evidence '{ev[k][f]}'")

    # 2b rows: compare with the head page scoreboard
    head_s2 = section(head, "## 2. Full scoreboard", "## 3. By provider")
    head_rows = {norm_name(r[0]): r for r in tables(head_s2)[0][2]}
    no_head_ok = {"Not known yet"}
    no_head_status = {  # Task 19 wording of a 2b row that has no head-page row
        "Claude Haiku 5.5": "**Tier 4** (owner placement, unscored)",
        "GPT-6.1 Terra": "**Tier 2b**",
        "Muse Ember 1.0": "**Tier 4**",
        "GPT-6.2 Sol": "Candidate (not placed)",
        "GPT-6.2 Astra": "Candidate (not placed)",
    }
    for k, r in rows2b.items():
        # a 2b model has no v5.0.2 score: its evidence holds "not found" rows, unless part-a-stop.md names it
        if k in ev and k not in stop_models:
            if has_v5(k):
                problems.append(f"2b {k}: evidence has a v5.0.2 score, so the model belongs in 2a")
            elif not has_not_found(k):
                problems.append(f"2b {k}: a 2b model with a score has no 'not found' evidence rows and is not named in the stop file")
        if k in head_rows:
            if r != head_rows[k]:
                problems.append(f"2b {k}: row differs from the head page row")
        else:
            body = r[3:10]
            if not all(c in no_head_ok for c in body):
                problems.append(f"2b {k}: no head row, so score and price cells must read Not known yet")
            if k in ev and has_v5(k) and k not in stop_models:
                problems.append(f"2b {k}: no head row and a v5 value in the evidence")
            if r[2] != no_head_status.get(k):
                problems.append(f"2b {k}: Status '{r[2]}' is not the Task 19 wording '{no_head_status.get(k)}'")

    # section 3
    s3 = section(page, "## 3. By provider", "## 4. Removed and excluded models")
    n3 = 0
    for pre, hdr, rows in tables(s3):
        is_v5 = "v5.0.2" in pre
        is_old = "v4.3.2" in pre
        if not (is_v5 or is_old):
            problems.append(f"section 3 table without a version line before it: '{pre[:60]}'")
            continue
        for r in rows:
            n3 += 1
            k = norm_name(r[0])
            if is_v5:
                if k not in rows2a:
                    problems.append(f"3 v5.0.2 {k}: not in 2a")
                    continue
                r2 = rows2a[k]
                if r[1:] != [r2[2]] + r2[3:10]:
                    problems.append(f"3 {k}: differs from the section 2a row")
                if k in ev:
                    for f, v in zip(FIELDS, r[2:9]):
                        if not same_value(v, ev[k][f]):
                            problems.append(f"3 v5.0.2 {k} {f}: page '{v}' vs evidence '{ev[k][f]}'")
            else:
                if k not in rows2b:
                    problems.append(f"3 v4.3.2 {k}: not in 2b")
                    continue
                r2 = rows2b[k]
                if r[1:] != [r2[2]] + r2[3:10]:
                    problems.append(f"3 v4.3.2 {k}: differs from the section 2b row")
                if k in head_rows and r[1:] != [head_rows[k][2]] + head_rows[k][3:10]:
                    problems.append(f"3 v4.3.2 {k}: differs from the head page scoreboard row")

    for p in problems:
        print(p)
    if problems:
        print(f"{len(problems)} problems")
        sys.exit(1)
    print(f"checked {len(rows2a)} rows of 2a, {len(rows2b)} rows of 2b, {n3} rows of section 3, {len(ev)} evidence models")
    print("zero mismatches")


main()
