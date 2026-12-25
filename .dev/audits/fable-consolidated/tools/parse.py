"""Step 1 of the consolidated report: read the three audits into one list.

Run from the repository root: uv run python .dev/audits/fable-consolidated/tools/parse.py
Reads the first audit from the git branch origin/ironbelly/cleanup-audit (git show, read-only), the manual
review from .dev/audits/fable-auggie-review/REVIEW-ALL.md and the three-pass audit from
.dev/audits/fable-cleanup-audit/AUDIT-ALL.md. Writes tools/catalog.json. Changes nothing else.
"""
import json
import re
import subprocess

OUT = ".dev/audits/fable-consolidated/tools/catalog.json"
B = "origin/ironbelly/cleanup-audit"


def show(path):
    return subprocess.run(["git", "show", f"{B}:{path}"], capture_output=True, text=True, check=True).stdout


def first_path(text):
    m = re.search(r"`([^`\s]+)`", text)
    return m.group(1) if m else ""


def audit1():
    out = []
    for line in show(".claude-audit/pass1/delete.md").split("\n"):
        m = re.match(r"- `([^`]+)` \(batch (\d+)\): (.*)", line)
        if m:
            out.append(dict(audit="A1", kind="delete", sev="delete candidate", file=m.group(1), text=m.group(3),
                            src=f".claude-audit/pass1/delete.md (batch {m.group(2)})"))
    sect = ""
    for line in show(".claude-audit/pass1/merge.md").split("\n"):
        if line.startswith("## "):
            sect = "plugin" if "Plugin" in line else "other"
        if line.startswith("- `"):
            files = re.findall(r"`([^`]+)`", line)
            out.append(dict(audit="A1", kind="merge", sev="merge candidate", file=files[0], files=files, sect=sect,
                            text="byte-identical: " + " = ".join(files), src=".claude-audit/pass1/merge.md"))
    for name in ["docs", "old-root-copies", "plugin-copy", "root-and-scripts", "source-code", "source-other",
                 "source-templates", "tests"]:
        for line in show(f".claude-audit/pass1/look-at/{name}.md").split("\n"):
            m = re.match(r"- `([^`]+)` \(batch (\d+)\): (.*)", line)
            if m:
                out.append(dict(audit="A1", kind="look", sev="look at", file=m.group(1), text=m.group(3),
                                src=f".claude-audit/pass1/look-at/{name}.md (batch {m.group(2)})"))
    for line in show(".claude-audit/pass1/look-at/tracked-but-ignored.md").split("\n"):
        m = re.match(r"- `([^`]+)`", line)
        if m:
            out.append(dict(audit="A1", kind="ignored", sev="look at", file=m.group(1),
                            text="tracked in git but also matched by .gitignore", src=".claude-audit/pass1/look-at/tracked-but-ignored.md"))
    for line in show(".claude-audit/pass1/look-at/wiring-signal.md").split("\n"):
        m = re.match(r"- `([^`]+)` \(batch (\d+)\): (.*)", line)
        if m:
            out.append(dict(audit="A1", kind="wiring-note", sev="note (not a recommendation)", file=m.group(1), text=m.group(3),
                            src=f".claude-audit/pass1/look-at/wiring-signal.md (batch {m.group(2)})"))
    return out


def audit2():
    out, cur, in_ev = [], None, False
    cross_area = None
    for line in open(".dev/audits/fable-auggie-review/REVIEW-ALL.md", encoding="utf-8").read().split("\n"):
        m = re.match(r"### (\S+) ([CHMLN]\d+)\. (.*)", line)
        if m:
            cur = dict(audit="A2", kind="defect", area2=m.group(1), num=m.group(2), title=m.group(3), ev=[], check="")
            out.append(cur)
            in_ev = False
            cross_area = None
            continue
        m = re.match(r"### (\S+): cross-cutting observations", line)
        if m:
            cross_area, cur = m.group(1), None
            continue
        if cross_area and line.startswith("- **"):
            m = re.match(r"- \*\*(.*?)\*\* \((.*?), reviewer grade (.*?)\): (.*)", line)
            body = m.group(4)
            files = re.findall(r"`([^`]+)`", body.split(" Files: ")[-1]) if " Files: " in body else []
            out.append(dict(audit="A2", kind="cross", area2=cross_area, title=m.group(1), category=m.group(2),
                            sev=m.group(3).lower() + " (reviewer grade, not re-checked)", text=body, files=files,
                            file=files[0].split(":")[0] if files else ""))
            continue
        if line.startswith("## "):
            cur, cross_area = None, None
        if cur is None:
            continue
        if line.startswith("```"):
            in_ev = not in_ev
            continue
        if in_ev:
            cur["ev"].append(line)
        elif line.startswith("- Severity: "):
            m = re.match(r"- Severity: \*\*(\w+)\*\* \(reviewer grade (\w+); (.*)\)", line)
            cur["sev"], cur["rsev"], cur["by"] = m.group(1), m.group(2), m.group(3)
        elif line.startswith("- File: "):
            m = re.match(r"- File: `(.+):(\d+)` \((.*)\)", line)
            cur["file"], cur["line"], cur["category"] = m.group(1), int(m.group(2)), m.group(3)
        elif line.startswith("- Why: "):
            cur["why"] = line[7:]
        elif line.startswith("- Fix: "):
            cur["fix"] = line[7:]
        elif line.startswith("- Orchestrator check: "):
            cur["check"] = line[22:]
    for f in out:
        if f["kind"] == "defect":
            f["ev"] = "\n".join(f["ev"])
    return out


def audit3():
    out, late, mode, group, area3 = [], [], None, "", ""
    lines = open(".dev/audits/fable-cleanup-audit/AUDIT-ALL.md", encoding="utf-8").read().split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("# The full list of findings"))
    sub = ""
    for line in lines[start:]:
        if line.startswith("## Area "):
            area3, mode = line[3:], None
            continue
        if line.startswith("## "):
            mode = None
            continue
        if line.startswith("### Per-file findings"):
            mode = "file"
            continue
        m = re.match(r"### Cross-file findings \(Pass 3\): (Group \d+): (.*)", line)
        if m:
            mode, group, sub = "cross", m.group(1) + ": " + m.group(2), ""
            continue
        if mode == "file" and line.startswith("- **`"):
            m = re.match(r"- \*\*`([^`]+)`\*\* \| (.*?) \| (.*)", line)
            sevtxt = m.group(2)
            kind = "delete" if "Delete" in sevtxt else "move" if "Move" in sevtxt else "look"
            sm = re.search(r"severity \*\*(\w+)\*\*", sevtxt)
            sev = "delete candidate" if kind == "delete" else "move" if kind == "move" else (sm.group(1).lower() if sm else sevtxt)
            out.append(dict(audit="A3", kind=kind, sev=sev, file=m.group(1), text=m.group(3), area3=area3, src="Pass 1 and Pass 2"))
        elif mode == "cross":
            if line.startswith("- "):
                body = line[2:]
                p = first_path(body)
                act = re.match(r"`[^`]+`(?:[^:]*?): (DELETE|MOVE|CONSOLIDATE|FLAG|KEEP|BROKEN)", body)
                k = {"DELETE": "delete", "MOVE": "move", "CONSOLIDATE": "merge", "FLAG": "look"}.get(act.group(1) if act else "", "")
                if not k:
                    k = "broken-ref" if "broken" in sub.lower() or "->" in body else "note"
                out.append(dict(audit="A3", kind=k, sev="", file=p, text=body, area3=area3, group=group, sub=sub, src="Pass 3, " + group))
            elif re.match(r"\d+\. ", line):
                # numbered findings (Group 11); kept at the end of the list so earlier numbers stay stable
                body = line.split(". ", 1)[1]
                late.append(dict(audit="A3", kind="look", sev="", file=first_path(body), text=body, area3=area3, group=group,
                                 sub=sub, src="Pass 3, " + group))
            elif line.strip() and not line.startswith(("Full report", "  ")):
                sub = line.strip()
    return out + late


cat = audit1() + audit2() + audit3()
for i, f in enumerate(cat, 1):
    f["n"] = i
json.dump(cat, open(OUT, "w"), indent=1)
from collections import Counter
print(Counter((f["audit"], f["kind"]) for f in cat))
print(Counter(f["sev"] for f in cat if f["audit"] == "A2" and f["kind"] == "defect"))
