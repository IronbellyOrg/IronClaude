"""Compare the name sets of design-spec.md with merged-requirements.md (REQ), so the design carries no second, drifting copy.

Usage: uv run --no-project python check_design_vs_requirements.py <brainstorm-dir>
Compares: waves (number and name), verbs, templates, gates (id and name), error codes, config fields, and checks that
every `[REQ n.n]` pointer is a heading of REQ, that sections 1 to 19 are present in order, and that no em or en dash,
no placeholder marker and no `Status: incomplete` is left. Writes design-checks/result.md and prints PASS or the findings.
The expected sets are REQ's plus the names in design-checks/added-by-design.json (codes, verbs, config_fields, hnd_ids,
data_files, templates), names the design adds on purpose; each added name must also appear in the design. Its
removed_templates are taken out of REQ's template set (printed in the detail, never dropped silently) and must not
be a row of section 9's table. Every design line holding the word "epic" must also name D22, DV9, superseded,
published, Iteration 3, Iteration 4 or REQ (revision 3: there is no epic level).
"""
import json
import re
import sys
from pathlib import Path

bs = Path(sys.argv[1]).resolve()
req = (bs / "merged-requirements.md").read_text()
des = (bs / "design-spec.md").read_text()
added = json.loads((bs / "design-checks" / "added-by-design.json").read_text())
res = []


def add(name, ok, detail=""):
    res.append((name, ok, detail))


def sec(text, start, end):
    m = re.search(rf"^{re.escape(start)}.*?(?=^{re.escape(end)}|\Z)", text, flags=re.M | re.S)
    return m.group(0) if m else ""


def first_cells(block):
    out = []
    for l in block.splitlines():
        if l.startswith("|") and not l.startswith("|---"):
            out.append([c.strip() for c in l.strip().strip("|").split("|")])
    return out


# sections 1 to 19 in order
nums = [int(m.group(1)) for m in re.finditer(r"^## (\d+)\. ", des, flags=re.M)]
add("sections 1 to 19 in order", nums == list(range(1, 20)), str(nums))

# waves
rw = {}
for c in first_cells(sec(req, "### 3.1 Wave table", "### 3.2")):
    if re.fullmatch(r"\d+|R", c[0]):
        rw[c[0]] = c[1]
dw = {}
for c in first_cells(sec(des, "## 5. Waves", "## 6.")):
    if re.fullmatch(r"\d+|R", c[0]):
        dw[c[0]] = c[1]
add("waves: same numbers and names", rw == dw, f"REQ {len(rw)} design {len(dw)}; differ: {sorted(set(rw.items()) ^ set(dw.items()))[:6]}")

# verbs: base word(s) of each REQ 7.5 row
rv = set()
for c in first_cells(sec(req, "### 7.5 Verbs", "### 7.6")):
    if c[0].startswith("`"):
        for tok in re.findall(r"`([a-z][a-z-]*(?: [a-z][a-z-]*)?)", c[0]):
            w = tok.split()
            rv.add(w[0] if w[0] not in ("prepare", "build", "check", "apply", "ruling") or len(w) == 1 else " ".join(w[:2]))
rv |= set(added["verbs"])
s8 = sec(des, "## 8. Scripts", "## 9.")
miss = sorted(v for v in rv if v not in s8)
add("verbs of REQ 7.5 plus added all named in design section 8", not miss, f"{len(rv)} verbs; missing {miss}")

# templates
rt = set(re.findall(r"`([a-z-]+\.(?:md|json))`", "\n".join(" ".join(c[:1]) for c in first_cells(sec(req, "### 8.2 Inventory", "### 8.3")))))
addt = set(added.get("templates", []))
remt = set(added.get("removed_templates", []))
rt_exp = (rt | addt) - remt
s9 = sec(des, "## 9. Templates", "## 10.")
s9_rows = set(re.findall(r"`([a-z-]+\.(?:md|json))`", "\n".join(c[0] for c in first_cells(s9))))
miss = sorted(t for t in rt_exp if t not in s9)
still = sorted(remt & s9_rows)
notreq = sorted(remt - rt)
add("templates of REQ 8.2 plus added minus removed all named in design section 9; no removed one is a row there", not miss and not still and not notreq,
    f"REQ {len(rt)}; added {sorted(addt)}; removed {sorted(remt)}; expected {len(rt_exp)}; missing {miss}; removed but still a row {still}; removed but not in REQ {notreq}")

# gates
rg = {c[0]: c[1] for c in first_cells(sec(req, "### 9.2 Gate table", "### 9.3")) if re.fullmatch(r"G\d+", c[0])}
dg = {}
for c in first_cells(sec(des, "## 10. Gates", "## 11.")):
    m = re.match(r"\*{0,2}(G\d+)\*{0,2}[ :]+(.*)", c[0])
    if m:
        dg[m.group(1)] = m.group(2).strip("* ")
add("gates G1 to G14: same ids and names", rg == dg and len(rg) == 14, f"REQ {len(rg)} design {len(dg)}; differ {sorted(set(rg.items()) ^ set(dg.items()))[:4]}")

# error codes
rc = set(re.findall(r"E-ITER-[A-Z0-9-]+", sec(req, "### 12.3 Error codes", "### 12.4")))
rc_all = rc | set(added["codes"])
dc = set(re.findall(r"E-ITER-[A-Z0-9-]+", sec(des, "## 12. Errors", "## 13.")))
add("error codes: REQ 12.3 (35) plus added equal design section 12, 37 in all", len(rc) == 35 and rc_all == dc and len(dc) == 37, f"REQ {len(rc)} added {len(added['codes'])} design {len(dc)}; only expected {sorted(rc_all - dc)}; only design {sorted(dc - rc_all)}")
allc = set(re.findall(r"E-ITER-[A-Z0-9-]+", des))
add("every code named anywhere in the design is one of the 37", allc <= rc_all, f"unknown {sorted(allc - rc_all)}")

# config fields
rf = {c[0].strip("`") for c in first_cells(sec(req, "### 4.2 Fields", "### 4.3")) if c[0].startswith("`")}
rf |= set(added["config_fields"])
s6 = sec(des, "## 6. Config file", "## 7.")
missf = sorted(f for f in rf if f"`{f}`" not in s6)
add("config fields of REQ 4.2 plus added all named in design section 6", not missf, f"{len(rf)} fields; missing {missf}")

# handoff checks: the highest HND id the design names is the highest of REQ 7.7 plus added
rh = {int(c[0][4:]) for c in first_cells(sec(req, "### 7.7", "### 7.8")) if re.fullmatch(r"HND-\d+", c[0])}
rh |= {int(h[4:]) for h in added["hnd_ids"]}
dh = {int(n) for n in re.findall(r"HND-(\d+)", des)}
add("highest HND id in the design equals REQ 7.7 plus added", bool(rh) and max(dh, default=0) == max(rh), f"REQ plus added max {max(rh, default=0)}; design max {max(dh, default=0)}")

# data files added by the design are listed in section 9
s9d = sec(des, "## 9. Templates", "## 10.")
missd = sorted(f for f in added["data_files"] if f"`{f}`" not in s9d)
add("added data files listed in design section 9", not missd, f"missing {missd}")

# every added name appears somewhere in the design
missa = sorted(f"{k}:{v}" for k, vs in added.items() if isinstance(vs, list) for v in vs if v not in des)
add("every name of added-by-design.json appears in the design", not missa, f"missing {missa}")

# REQ pointers
heads = set(re.findall(r"^#{2,3} (\d+(?:\.\d+[a-z]?)?)[. ]", req, flags=re.M))
bad = sorted({p for p in re.findall(r"\[REQ ([0-9.]+[a-z]?)\]", des) if p not in heads})
add("every [REQ n.n] pointer is a heading of REQ", not bad, str(bad))

# the word epic survives only where it is labelled (D22, DV9: there is no epic level)
epic_ok = ("D22", "DV9", "superseded", "published", "Iteration 3", "Iteration 4", "REQ")
bad_epic = [f"line {i}: {l[:90]}" for i, l in enumerate(des.splitlines(), 1) if re.search(r"epic", l, flags=re.I) and not any(t in l for t in epic_ok)]
add("every line with the word epic also names D22, DV9, superseded, published, Iteration 3, Iteration 4 or REQ", not bad_epic, f"offending {bad_epic}")

# hygiene
add("no em or en dash", "—" not in des and "–" not in des)
add("no placeholder marker or incomplete status", not re.search(r"(?m)^Status: incomplete|^<!-- TODO|^\(placeholder", des))
add("Grounding line present", bool(re.search(r"^Grounding: index_state", des, flags=re.M)))

out = ["# design-spec.md against merged-requirements.md (check_design_vs_requirements.py)", "", "| Check | Result | Detail |", "|---|---|---|"]
for n, ok, d in res:
    out.append(f"| {n} | {'PASS' if ok else 'FAIL'} | {d.replace('|', '/')[:500]} |")
fails = [n for n, ok, d in res if not ok]
out += ["", f"Result: {'PASS' if not fails else 'FAIL: ' + '; '.join(fails)}"]
Path(bs / "design-checks").mkdir(exist_ok=True)
(bs / "design-checks/result.md").write_text("\n".join(out) + "\n")
print("\n".join(out[4:]))
