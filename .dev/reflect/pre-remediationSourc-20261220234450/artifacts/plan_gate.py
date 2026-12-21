"""Wave 3 gate (refs/quality-gates.md, standard depth) for one package directory. Prints PASS or the failed checks.
Usage: uv run python plan_gate.py <package dir>   (the directory basename is the slug)"""
import pathlib
import re
import sys

d = pathlib.Path(sys.argv[1])
slug = d.name
f = d / f"{slug}.md"
fails = []
if not f.is_file():
    print("FAIL: plan file", f, "missing")
    sys.exit(1)
t = f.read_text()
m = re.match(r"---\n(.*?)\n---\n", t, re.S)
fm = dict(re.findall(r"^(\w+): (.*)$", m.group(1), re.M)) if m else {}
need = ["schema", "source", "strategy", "depth", "slug", "version", "priority", "created_date"]
for k in need:
    if k not in fm:
        fails.append(f"frontmatter key missing: {k}")
if fm.get("schema") != "workflow-plan/1.2":
    fails.append("schema")
if fm.get("slug") != slug:
    fails.append(f"slug {fm.get('slug')} != dir {slug}")
if not re.fullmatch(r"TASK-WF-[a-z][A-Za-z0-9]{0,15}-\d{8}-\d{6}(?:-[2-9])?", slug):
    fails.append("slug pattern")
if fm.get("source") != "./source.md":
    fails.append("source")
if fm.get("priority") not in ("High", "Medium", "Low"):
    fails.append("priority")
if not re.fullmatch(r'"\d{4}-\d{2}-\d{2}"', fm.get("created_date", "")):
    fails.append("created_date")
if not re.fullmatch(r'"?[1-9]\d*"?', fm.get("version", "")):
    fails.append("version")
if "<!--" in t or re.search(r"\[(?:\.\.\.|…)\]|\{\{|\}\}", t):
    fails.append("template comment or placeholder remnant")
for i, line in enumerate(t.splitlines(), 1):
    if re.match(r"^\s*(?:[-*]\s+\[[ xX]\]|\d+[.)]\s)", line):
        fails.append(f"checkbox/numbered line {i}")
tasks = list(re.finditer(r"^## Task (\d+):", t, re.M))
if not tasks:
    fails.append("no tasks")
nums = [int(x.group(1)) for x in tasks]
if nums != list(range(1, len(nums) + 1)):
    fails.append(f"task numbers not contiguous: {nums}")
bounds = [x.start() for x in tasks] + [len(t)]
for n, (a, b) in enumerate(zip(bounds, bounds[1:]), 1):
    body = t[a:b]
    body = re.split(r"\n## (?:Phase|Pipeline|Task)", body[3:], 1)[0]
    ac = re.search(r"Acceptance criteria:\n((?:- .*\n?)+)", body)
    if not ac:
        fails.append(f"Task {n}: no Acceptance criteria bullets")
    for dep in re.findall(r"^Depends on: (.*)$", body, re.M):
        for k in re.findall(r"Task (\d+)", dep):
            if int(k) >= n:
                fails.append(f"Task {n} depends on non-lower Task {k}")
phases = list(re.finditer(r"^## Phase (\d+):", t, re.M))
if not phases or len(phases) > 8:
    fails.append(f"phase count {len(phases)} outside 1..8")
pb = [x.start() for x in phases] + [len(t)]
for n, (a, b) in enumerate(zip(pb, pb[1:]), 1):
    if "## Task " not in t[a:b]:
        fails.append(f"Phase {n} has no task")
if re.search(r"(?<![\w.])/(?:home|tmp|Users)/", t):
    fails.append("absolute path in plan")
if ".dev/tasks/to-do/" in t:
    fails.append("old .dev/tasks/to-do/ prefix in plan")
if re.search(r"(?:src/superclaude|\.claude)/(?:skills|agents|commands)/[^\s]*-workspace", t):
    fails.append("output under .claude workspace")
print("PASS" if not fails else "FAIL: " + "; ".join(fails), f"| tasks {len(nums)} phases {len(phases)}")
sys.exit(1 if fails else 0)
