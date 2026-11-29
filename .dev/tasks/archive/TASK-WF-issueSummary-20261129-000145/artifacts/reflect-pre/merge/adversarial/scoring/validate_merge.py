"""Orchestrator-side validation of the merged outputs (deterministic, read-only).

Usage: uv run python -I validate_merge.py <repo-root> <merged-verdict.yaml> <merged-output.md>

Checks: YAML parses; required keys and fixed values; finding ids, grades, labels and counts agree
between the YAML and the card's Deviations table (consumer counting rule, reviewer-spec.md:82);
no leftover shorthand; every `path:line` citation in the YAML names an existing file whose length
covers the cited lines. Prints one PASS/FAIL line per check and a final summary.
"""
import os
import re
import sys

import yaml

REQUIRED = {
    "merge_method": "adversarial", "verdict": "FAIL", "convergence_score": 1.0,
    "convergence_threshold": 0.8, "convergence_status": "CONVERGED", "depth": "standard",
    "judge_identity": "unknown", "judge_class_collision": "unknown", "unaddressed_invariants": [],
    "unresolved_conflicts": 0, "taxonomy_gate": "PASS", "fallback_mode": False,
}
COUNTS = {"blocking": 4, "label_high": 3, "medium": 2, "note": 2}
SHORTHAND = [r"\bplan :\d", r"plan `:", r"(?<![/\w])source\.md:\d", r"(?<![/\w])SPEC-AND-CONTEXT\.md:\d",
             r"(?<![/\w])models\.py:\d", r"(?<![/\w])ccsession-models\.json:\d", r"TODO"]
CITE = re.compile(r"((?:\.dev|src|tests|docs|Makefile|CLAUDE\.md|\.gitignore)[\w./\-]*?)(?::(\d+)(?:-(\d+))?)")


def main(argv):
    root, ypath, mpath = argv[1], argv[2], argv[3]
    fails = 0

    def check(name, ok, detail=""):
        nonlocal fails
        print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" -- {detail}" if detail else ""))
        fails += not ok

    data = yaml.safe_load(open(ypath, encoding="utf-8"))
    check("yaml parses to a mapping", isinstance(data, dict))
    for k, v in REQUIRED.items():
        check(f"key {k} == {v!r}", data.get(k) == v, f"got {data.get(k)!r}")
    for k in ("base_variant", "source_cards", "findings", "finding_counts", "dropped_candidates",
              "invariant_warnings", "artifacts_dir", "merged_output_narrative", "notes"):
        check(f"key {k} present", k in data)
    check("finding_counts exact", data.get("finding_counts") == COUNTS, f"got {data.get('finding_counts')}")
    f = data.get("findings") or []
    ids = [x.get("id") for x in f]
    check("findings M1..M8 in order", ids == [f"M{i}" for i in range(1, 9)], f"got {ids}")
    grades = [str(x.get("grade", "")) for x in f]
    yb = sum(g.startswith("Blocking") for g in grades)
    ym = sum(g.startswith("Medium") for g in grades)
    yn = sum(g.startswith("Note") for g in grades)
    yh = sum(str(x.get("label", "")).upper().startswith("HIGH") for x in f)
    check("yaml grades/labels match counts", (yb, yh, ym, yn) == (4, 3, 2, 2), f"got blocking {yb}, high {yh}, medium {ym}, note {yn}")
    check("blocking ids M1-M4", [x["id"] for x in f if str(x.get("grade", "")).startswith("Blocking")] == ["M1", "M2", "M3", "M4"])
    check("consumer_unknown only M5, M6", [x["id"] for x in f if x.get("consumer_unknown")] == ["M5", "M6"])
    check("all categories Drift", all(x.get("category") == "Drift" for x in f), str([x.get("category") for x in f]))
    check("source_cards 3", len(data.get("source_cards") or []) == 3)
    check("dropped_candidates D1, D2", [d.get("id") for d in data.get("dropped_candidates") or []] == ["D1", "D2"])

    md = open(mpath, encoding="utf-8").read()
    rows = [l for l in md.splitlines() if re.match(r"^\|\s*M[1-8]\s*\|", l)]
    check("card has 8 Deviations rows", len(rows) == 8, f"got {len(rows)}")
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cb = sum(any(c.startswith("Blocking (") for c in r) for r in cells)
    cm = sum(any(c.startswith("Medium:") for c in r) for r in cells)
    cn = sum(any(c.startswith("Note:") for c in r) for r in cells)
    ch = sum(any(re.fullmatch(r"HIGH\b.*", c) for c in r) for r in cells)
    check("card grade prefixes/labels match counts", (cb, ch, cm, cn) == (4, 3, 2, 2), f"got blocking {cb}, high {ch}, medium {cm}, note {cn}")
    check("card verdict FAIL", re.search(r"Verdict\**:?\**\s*\**FAIL", md) is not None)

    for label, text in (("yaml", open(ypath, encoding="utf-8").read()), ("card", md)):
        for pat in SHORTHAND:
            hits = re.findall(pat, text)
            check(f"{label} no shorthand /{pat}/", not hits, f"{len(hits)} hit(s)")

    bad, n = [], 0
    for m in CITE.finditer(open(ypath, encoding="utf-8").read()):
        path, a, b = m.group(1).rstrip("."), int(m.group(2)), int(m.group(3) or m.group(2))
        full = os.path.join(root, path)
        n += 1
        if not os.path.isfile(full):
            bad.append(f"missing {path}")
            continue
        with open(full, encoding="utf-8", errors="replace") as fh:
            length = sum(1 for _ in fh)
        if b > length:
            bad.append(f"{path}:{a}-{b} beyond {length} lines")
    check(f"yaml citations resolve ({n} checked)", not bad, "; ".join(sorted(set(bad)))[:1500])
    print(f"SUMMARY failures={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
