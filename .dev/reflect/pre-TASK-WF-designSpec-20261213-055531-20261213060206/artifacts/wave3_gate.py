"""Wave 3 gate checks (deep) for a workflow package: read-only, prints GATE PASS or the failures."""
import re
import sys
from pathlib import Path

d = Path(sys.argv[1])
ID = d.name
plan = (d / f"{ID}.md").read_text()
src = (d / "source.md").read_text()
lines = plan.splitlines()
bad = []
fm = re.match(r"---\n(.*?)\n---\n", plan, re.S).group(1)
kv = dict(line.split(": ", 1) for line in fm.splitlines())
for k, v in {"schema": "workflow-plan/1.2", "source": "./source.md", "slug": ID}.items():
    if kv.get(k) != v:
        bad.append(f"frontmatter {k}={kv.get(k)}")
for k in ("strategy", "depth", "version", "priority", "created_date"):
    if k not in kv:
        bad.append("missing " + k)
if not re.fullmatch(r"TASK-WF-[a-z][A-Za-z0-9]{0,15}-\d{8}-\d{6}(-[2-9])?", ID):
    bad.append("id shape")
for i, line in enumerate(lines, 1):
    if re.match(r"\s*([-*] \[[ xX]\]|\d+[.)]\s)", line):
        bad.append(f"checkbox/numbered line {i}: {line[:50]}")
    if re.search(r"\.claude/(skills|agents|commands)|/home/|\.dev/tasks/to-do/", line):
        bad.append(f"forbidden path string line {i}")
if "<!--" in plan:
    bad.append("html comment left")
ids = re.findall(r"^- (REQ-\d+):", src, re.M)
covers, other = set(), []
for i, line in enumerate(lines, 1):
    found = re.findall(r"REQ-\d+", line)
    if not found:
        continue
    if line.startswith("Covers:"):
        covers |= set(found)
    else:
        other.append(i)
if other:
    bad.append(f"REQ ids outside Covers lines: {other}")
missing = [r for r in ids if r not in covers]
if missing:
    bad.append(f"uncovered {missing}")
phases = [(i, int(m.group(1))) for i, line in enumerate(lines) if (m := re.match(r"## Phase (\d+):", line))]
tasks = [(i, int(m.group(1))) for i, line in enumerate(lines) if (m := re.match(r"## Task (\d+):", line))]
if [n for _, n in tasks] != list(range(1, len(tasks) + 1)):
    bad.append("task numbers not contiguous")
if [n for _, n in phases] != list(range(1, len(phases) + 1)):
    bad.append("phase numbers not contiguous")
if not 6 <= len(phases) <= 12:
    bad.append(f"deep phase count {len(phases)}")
for pi, (ln, n) in enumerate(phases):
    end = phases[pi + 1][0] if pi + 1 < len(phases) else len(lines)
    if not any(ln < t < end for t, _ in tasks):
        bad.append(f"phase {n} has no task")
for ti, (ln, n) in enumerate(tasks):
    end = tasks[ti + 1][0] if ti + 1 < len(tasks) else len(lines)
    nxt = [p for p, _ in phases if p > ln]
    if nxt:
        end = min(end, nxt[0])
    body = "\n".join(lines[ln:end])
    if not re.search(r"Acceptance criteria:\n((?:- .*\n?)+)", body):
        bad.append(f"task {n} no acceptance bullets")
    for dep in re.findall(r"^Depends on: (.*)$", body, re.M):
        for k in re.findall(r"Task (\d+)", dep):
            if int(k) >= n:
                bad.append(f"task {n} depends on {k}")
print("tasks", len(tasks), "phases", len(phases), "req ids", len(ids), "all covered", not missing)
print("GATE PASS" if not bad else "GATE FAIL:\n" + "\n".join(bad))
