"""Re-state the three consumer assertions of the PR template against a copy of the template.

Usage:  uv run python consumer_assertions.py <template-file>

The tests tests/core/test_default_branch_agreement.py and tests/core/test_pr_template_launch_contexts.py
read the repository file, so this script repeats their template-side assertions on any file path.
The base-branch test also compares with CLAUDE.md and the hook; only its template half is re-stated here.
"""
import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")
lines = text.splitlines()
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    fails += 0 if ok else 1


# 1. test_default_branch_agreement.py:19-21 - the template yields exactly the base branch the test expects.
m = re.search(r"rebased onto `origin/([^`]+)`", text, re.M)
check("base-branch phrase found", bool(m))
check("base-branch value is integration", bool(m) and m.group(1) == "integration", m.group(1) if m else "")
check("base-branch phrase appears once", len(re.findall(r"rebased onto `origin/", text)) == 1)

# 2. test_pr_template_launch_contexts.py:13-23 - exactly one launch-contexts line with six words.
lc = [l for l in lines if l.startswith("- [ ] Launch contexts:")]
check("launch-contexts line appears once", len(lc) == 1, str(len(lc)))
for w in ("LC- row", "`works`", "`not run`", "issue #N", "`not applicable`", "evidence"):
    check(f"launch-contexts line holds {w!r}", len(lc) == 1 and w in lc[0])

# 3. test_pr_template_launch_contexts.py:26-31 - exactly one real-host line with four words.
rh = [l for l in lines if l.startswith("- [ ] Any changed command that reads live Orca or ledger data")]
check("real-host line appears once", len(rh) == 1, str(len(rh)))
for w in ("read-only", "real host", "output pasted", "not applicable"):
    check(f"real-host line holds {w!r}", len(rh) == 1 and w in rh[0])

# 4. contract3-generator-constraint-lint.yml:43 reads the PR body, not the template. Show what the template has.
gc = [l for l in lines if re.match(r"^##[ \t]+Generator-Constraint Considered[ \t]*$", l)]
print(f"INFO template holds {len(gc)} Generator-Constraint Considered heading line(s) (the workflow reads the PR body)")
print("RESULT " + ("ALL PASS" if fails == 0 else f"{fails} FAIL"))
sys.exit(1 if fails else 0)
