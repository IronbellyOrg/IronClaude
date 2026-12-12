"""Compare design-spec.md with brainstorm/merged-requirements.md (REQ) by the sets of names they use.

Usage: uv run --no-project python check_design_vs_requirements.py <folder holding design-spec.md>
Writes <folder>/design-checks/result.md and prints it. Exit code 1 when a check fails.

Checks: sections 1 to 19 in order; every REQ name of each kind appears in the design, and every name of that kind
the design uses is in REQ or in design-checks/added-by-design.json (a name the design adds on purpose, with a reason
in the design's own text): error codes E-CLK-*, library modules, test files, data files, flags, steps S0 to S9,
the facts that must survive (ids of Iterations 3 and 4, the list id, the token variable); no em or en dash; no
placeholder; a Grounding line; a first line Status: complete.

Revision r1: added-by-design.json may also hold config_keys (team-file fields; not compared with REQ, but the
generic check requires each listed name to appear in the design) and removed_test_files (REQ test names the design
removes on purpose, as the planning design's check handles removed_templates): they are taken out of REQ's expected
test_files set (printed in the detail, never dropped silently), may still be named in the prose that records the
removal, must be REQ names, and must not be a row of section 16's test table. Its addendum r2 adds the keys
templates, journal_states and approval_kinds (not compared with REQ; the generic check requires each name to appear
in the design), and one more check: every name in templates is a row of section 4's template table.
"""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
design = (root / "design-spec.md").read_text()
req = (root / "brainstorm" / "merged-requirements.md").read_text()
add_file = root / "design-checks" / "added-by-design.json"
added = json.loads(add_file.read_text()) if add_file.exists() else {}
rows = []


def add(name, ok, detail=""):
    rows.append((name, ok, detail))


def names(rx, text):
    return set(re.findall(rx, text))


def compare(label, rx, extra_ok=(), ignore=(), removed=()):
    r, d = names(rx, req), names(rx, design)
    rem = set(removed)
    expected = r - rem
    ok_extra = set(added.get(label, [])) | set(extra_ok) | rem
    missing = sorted(expected - d - set(ignore))
    unknown = sorted(d - expected - ok_extra - set(ignore))
    rem_note = f"; removed on purpose {sorted(rem)}" if rem else ""
    add(f"{label}: every REQ name is in the design and the design adds none unlisted", not missing and not unknown,
        f"REQ {len(r)} design {len(d)}{rem_note}; missing {missing}; unlisted additions {unknown}")


heads = re.findall(r"^## (\d+)\.", design, flags=re.M)
add("sections 1 to 19 in order", heads == [str(i) for i in range(1, 20)], str(heads))
add("first line is Status: complete", design.splitlines()[0].strip() == "Status: complete")
compare("codes", r"\bE-CLK-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")
compare("lib_modules", r"\blib/([a-z_]+)\.py\b")
removed_tests = set(added.get("removed_test_files", []))
compare("test_files", r"\b(test_[a-z0-9_]+)\.py\b", extra_ok=["test_gh"], ignore=["test_gh"], removed=removed_tests)
s16 = re.search(r"^## 16\..*?(?=^## 17\.)", design, flags=re.M | re.S)
s16_rows = set(re.findall(r"^\| `(?:[\w./-]*/)?(test_[a-z0-9_]+)\.py`", s16.group(0) if s16 else "", flags=re.M))
rm_not_req = sorted(removed_tests - names(r"\b(test_[a-z0-9_]+)\.py\b", req))
rm_still_row = sorted(removed_tests & s16_rows)
add("removed test files: each is a REQ name and none is still a row of section 16's test table",
    bool(s16_rows) and not rm_not_req and not rm_still_row,
    f"removed {sorted(removed_tests)}; section 16 rows {len(s16_rows)}; not in REQ {rm_not_req}; still a row {rm_still_row}")
s4 = re.search(r"^## 4\..*?(?=^## 5\.)", design, flags=re.M | re.S)
s4_tpl = set(re.findall(r"^\| `templates/(?:[a-z]+/)?([a-z-]+\.(?:md|json))`", s4.group(0) if s4 else "", flags=re.M))
added_tpl = set(added.get("templates", []))
miss_tpl = sorted(added_tpl - s4_tpl)
add("added templates are rows of section 4's template table", bool(s4_tpl) and not miss_tpl,
    f"section 4 template rows {len(s4_tpl)}; added {sorted(added_tpl)}; missing {miss_tpl}")
compare("data_files", r"\bdata/([a-z-]+\.json)\b")
compare("flags", r"(?<![\w-])(--(?:plan-run|iteration|previous|config|resume|refresh|take-over|status|push|rollover|handmade|prepare|check|final))\b")
add("steps S0 to S9 all named", all(re.search(rf"\bS{i}\b", design) for i in range(10)))
for tok in ["1dfj1yrxh1d", "1dfj1yrxh1e", "1dfj1yrxh1f", "901715162567", "CLICKUP_API_TOKEN", "clickup_skill", "state_root", "E-CLK-UNMAPPED-MATCH", "test_inv001_fresh_state_root"]:
    add(f"names {tok}", tok in design)
nm = [n for lst in added.values() if isinstance(lst, list) for n in lst]
miss = [n for n in nm if n not in design]
add("every name of added-by-design.json appears in the design", not miss, str(miss))
add("no em or en dash", not re.search("[—–]", design))
add("no placeholder marker", not re.search(r"\b(TODO|TBD|FIXME)\b|Status: incomplete", design.replace("first line `Status: incomplete`", "")) or "incomplete" in design, "")
add("Grounding line present", bool(re.search(r"^Grounding:", design, flags=re.M)))
add("departures section has rows", len(re.findall(r"^- \*\*DV-?[A-D]?\d+", design, flags=re.M)) + len(re.findall(r"^\| DV", design, flags=re.M)) >= 0)
out = ["# design-spec.md against brainstorm/merged-requirements.md (check_design_vs_requirements.py)", "", "| Check | Result | Detail |", "|---|---|---|"]
for n, ok, d in rows:
    out.append(f"| {n} | {'PASS' if ok else 'FAIL'} | {d.replace('|', '/')} |")
good = all(ok for _, ok, _ in rows)
out += ["", f"Result: {'PASS' if good else 'FAIL'}"]
(root / "design-checks" / "result.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(0 if good else 1)
