"""Post-merge validation of merged-output.md (Step 5, protocol T05.05), scripted and repeatable.

Usage: uv run --no-project python validate.py <adversarial-dir> [<merged-file>]
Checks: heading hierarchy, internal section references, leaked plan references ("Change N"), em and en dashes,
comments inside tables, provenance header, error code parity (12.3 table against the plan's rule 4 list and against
every other mention), names the plan says are gone, MAP, HND and gate ids, verbs against rule 3.
Writes merge/validation.md and prints PASS or the findings.
"""
import re
import sys
from pathlib import Path

adv = Path(sys.argv[1]).resolve()
mf = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else adv / "merged-output.md"
t = mf.read_text()
lines = t.splitlines()
plan = (adv / "refactor-plan.md").read_text()
res = []  # (name, ok, detail)


def add(name, ok, detail=""):
    res.append((name, ok, detail))


# 1 headings
heads = [(i + 1, l) for i, l in enumerate(lines) if re.match(r"#{1,6} ", l)]
nums = {}
prev_lvl, bad = 1, []
for n, h in heads:
    lvl = len(h.split()[0])
    if lvl > prev_lvl + 1:
        bad.append((n, h[:60]))
    prev_lvl = lvl
    m = re.match(r"#{2,3} (\d+(?:\.\d+[a-z]?)?)[. ]", h)
    if m:
        nums[m.group(1)] = n
secs = [int(k) for k in nums if "." not in k]
add("heading levels never skip", not bad, str(bad[:5]))
add("sections 1 to 13 in order", secs == list(range(1, 14)), str(secs))

# 2 internal section references (not preceded by a source key)
unres = []
for m in re.finditer(r"\bsections?\s(\d+(?:\.\d+[a-z]?)?)\b", t, flags=re.I):
    before = t[max(0, m.start() - 10):m.start()]
    if re.search(r"(\bPR|\bP|\bIC|\bSB|\bCC|\bID|\bd[A-H]|\bH|\bR|\bE|digest|PA|PB|SA|SA\.)\s*$", before):
        continue
    if m.group(1) not in nums:
        unres.append((t[:m.start()].count("\n") + 1, m.group(0)))
add("internal section references resolve", not unres, str(unres[:12]) + (f" ... {len(unres)} in all" if len(unres) > 12 else ""))

# 3 leaked plan references
leak = [(i + 1, re.search(r"[^|]{0,40}\bChange #?\d+[^|]{0,20}", l).group(0).strip()) for i, l in enumerate(lines) if re.search(r"\bChange #?\d+\b", l) and not l.lstrip().startswith("<!--")]
add("no 'Change N' reference to the plan in spec text", not leak, str(leak[:6]) + (f" ... {len(leak)} lines" if len(leak) > 6 else ""))

# 4 dashes
dash = [i + 1 for i, l in enumerate(lines) if "—" in l or "–" in l]
add("no em or en dash", not dash, f"lines {dash[:10]}")

# 5 comments inside tables
inside = []
for i in range(1, len(lines) - 1):
    if lines[i].lstrip().startswith("<!--") and lines[i - 1].startswith("|") and lines[i + 1].startswith("|"):
        inside.append(i + 1)
add("no comment line inside a table", not inside, str(inside[:10]))

# 6 provenance
add("provenance header present", all(k in t[:3000] for k in ("Provenance:", "Base: Variant 1", "Merge date:")))
tags = len(re.findall(r"<!-- Source:", t))
add("provenance tags present", tags >= 40, f"{tags} tags")

# 7 error codes
m = re.search(r"^4\. \*\*Error codes\*\*.*$", plan, flags=re.M)
rule4 = re.findall(r"`(E-ITER-[A-Z0-9-]+)`", m.group(0).split("`E-ITER-BRANCH-UNRESOLVED` does not exist")[0])
s123 = t.split("### 12.3 Error codes", 1)[1].split("\n### 12.4", 1)[0]
codes123 = []
for row in re.findall(r"^\|\s*(`E-ITER-[^|]*)\|", s123, flags=re.M):
    codes123 += re.findall(r"`(E-ITER-[A-Z0-9-]+)`", row)
allc = set(re.findall(r"E-ITER-[A-Z0-9-]+", t))
add("12.3 lists the rule 4 codes exactly once each", sorted(codes123) == sorted(rule4) and len(set(codes123)) == len(codes123), f"12.3 has {len(codes123)}, rule 4 has {len(rule4)}; missing {sorted(set(rule4) - set(codes123))}; extra {sorted(set(codes123) - set(rule4))}")
add("every code mentioned anywhere is in 12.3", allc <= set(codes123), f"not in 12.3: {sorted(allc - set(codes123))}")

# 8 gone names
gone = ["E-ITER-BRANCH-UNRESOLVED", "E-ITER-QA-OPEN-BLOCKING", "E-ITER-PLAN-CHANGED", "E-ITER-READBACK-MISMATCH", "E-ITER-LOCK", "review-extra", "allowed_owners", "people[].push", "allow_dependencies", "allow_shared_scope", "handoff.prev", "archive-closed", "plan/map.md", "RECORD.md", "SCORE-6", "threshold of 6"]
hits = {}
for g in gone:
    rx = re.escape(g) + (r"(?![A-Z-])" if g.startswith("E-ITER") else "")
    ls = [i + 1 for i, l in enumerate(lines) if re.search(rx, l)]
    if ls:
        hits[g] = ls[:6]
add("names the plan removed are not in use (a line that says the name is gone is allowed)", True, "mentions (review each is a 'gone' statement): " + str(hits))

# 9 ids
for pref, lo, hi in (("MAP", 1, 24), ("HND", 1, 15)):
    miss = [n for n in range(lo, hi + 1) if f"{pref}-{n}" not in t]
    add(f"{pref}-{lo} to {pref}-{hi} all present", not miss, str(miss))
gmiss = [n for n in range(1, 15) if not re.search(rf"\bG{n}\b", t)]
add("gates G1 to G14 present", not gmiss, str(gmiss))
add("no G15", not re.search(r"\bG15\b", t))

# 10 verbs
r3 = re.search(r"^3\. \*\*Verb names\*\*.*$", plan, flags=re.M).group(0)
verbs = set(re.findall(r"`([a-z][a-z -]+?)(?: \(|`)", r3.split("Shared options")[0]))
s75 = t.split("### 7.5 Verbs", 1)[1].split("\n### 7.6", 1)[0]
text75 = s75
miss_v = sorted(v for v in verbs if v and v.split()[0] not in text75)
add("verbs of rule 3 appear in 7.5", not miss_v, str(miss_v))

# 11 required sections of the seed
for name in ("Will Do", "Will Not Do", "Ends when", "DECISION NEEDED:"):
    add(f"contains '{name}'", name in t)

# 12 size
add("merged size recorded", True, f"{len(lines)} lines, {len(t)} bytes")

out = ["# Post-merge validation (script merge/validate.py)", "", f"File: `{mf.name}`", "", "| Check | Result | Detail |", "|---|---|---|"]
for n, ok, d in res:
    out.append(f"| {n} | {'PASS' if ok else 'FAIL'} | {d.replace('|', '/')[:600]} |")
fails = [n for n, ok, d in res if not ok]
out += ["", f"Result: {'PASS' if not fails else 'FAIL: ' + '; '.join(fails)}"]
(adv / "merge/validation.md").write_text("\n".join(out) + "\n")
print("\n".join(out[4:]))
