"""Mechanical validation of merged-output.md (post-merge checks of the protocol).

Usage: uv run --no-project python validate.py <merged-output.md>
Prints PASS or FAIL per check. Visible text = the file with HTML comments removed.
"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
raw = p.read_text()
vis = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
res = []


def chk(name, ok, detail=""):
    res.append((name, ok, detail))


chk("no em or en dash", not re.search("[—–]", raw))
narr = re.findall(r"(?i)\b(variant [abc123]|round [123]|refactor(ing)? plan|change \d+|the debate|merge log|per the plan)\b", vis)
chk("no visible merge narration", not narr, str(narr[:5]))
heads = re.findall(r"^## (\d+)\.", raw, flags=re.M)
chk("sections 1 to 14 in order", heads == [str(i) for i in range(1, 15)], str(heads))
levels = [len(m.group(1)) for m in re.finditer(r"^(#+) ", vis, flags=re.M)]
gaps = [(a, b) for a, b in zip(levels, levels[1:]) if b - a > 1]
chk("no heading level gap", not gaps, str(gaps[:3]))
codes = re.findall(r"`(E-CLK-[A-Z0-9-]+)`", vis)
used = sorted(set(codes))
# error table rows are those whose first cell is the code
sec8 = re.search(r"^## 8\..*?(?=^## 9\.)", vis, flags=re.M | re.S).group(0)
defined = sorted(set(re.findall(r"`(E-CLK-[A-Z0-9-]+)`", sec8)))
undefined = [c for c in used if c not in defined]
chk("every E-CLK code used appears in the failure section (8)", not undefined, f"used {len(used)} defined {len(defined)} undefined {undefined}")
tests_used = sorted(set(re.findall(r"(?<!PLAN-DESIGN.s )`?(test_[a-z0-9_]+\.py)`?", vis)))
sec13 = re.search(r"^## 13\..*?(?=^## 14\.)", vis, flags=re.M | re.S).group(0)
tests_table = sorted(set(re.findall(r"(test_[a-z0-9_]+\.py)", sec13)))
EXTERNAL = {"test_gh.py"}  # cited as the planning design's own test (merged-output.md section 10), not a test of this skill
miss = [t for t in tests_used if t not in tests_table and t not in EXTERNAL]
chk("every test file named anywhere is named in the tests section (13)", not miss, f"used {len(tests_used)} table {len(tests_table)} missing {miss}")
for tok in ["1dfj1yrxh1d", "1dfj1yrxh1e", "1dfj1yrxh1f", "901715162567", "CLICKUP_API_TOKEN"]:
    chk(f"mentions {tok}", tok in vis)
chk("5 features 12 tasks 17 items stated", bool(re.search(r"\b17\b", vis)) and bool(re.search(r"\b12\b", vis)) and bool(re.search(r"\b5 (feature|ClickUp feature)", vis)))
chk("no DELETE call used", not re.search(r"(?m)^\s*(DELETE|requests\.delete)\b", vis))
chk("R-INV-001 parts present", all(k in vis for k in ["E-CLK-UNMAPPED-MATCH", "state_root", "test_inv001"]))
chk("no TODO or TBD placeholder", not re.search(r"\b(TODO|TBD|FIXME)\b", vis))
for n, ok, d in res:
    print(("PASS " if ok else "FAIL ") + n + (f"  [{d}]" if d else ""))
print("Result:", "PASS" if all(ok for _, ok, _ in res) else "FAIL")
