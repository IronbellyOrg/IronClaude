"""Mechanical search of the other 19 skill folders (the ones t4-family-search.py did not cover) and of the 46 command
files, ordered by the coordinator after the final review (Task task_d4082c15580f, Dispatch ctx_9c731a7a20a9), for the
same family of place: the word patterns of t4-family-search.py, plus two for the form of the place the final review
found (sc-git-protocol refs/submodule.md line 45: advice "for the person to run"):
a line that tells the session to offer something to a person, to put a choice to a person, to stop for a
person, or that leaves an act or a decision to a person.
The two added patterns (NEW below) are also run over the 19 Task 4 folders, which t4-family-search.py searched
without them, so that every pattern has been run over all 46 command files and all 38 skill folders.

usage (from the repository root):
  uv run --no-project python <this file> [--all]

Prints every hit that has no row in places-ledger.md (with --all: every hit). Exit code 1 when a hit has no row.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[5]
LEDGER = pathlib.Path(__file__).resolve().parent / "places-ledger.md"
T4_FOLDERS = ("sc-iteration-clickup-protocol sc-iteration-plan-protocol sc-pm-protocol sc-post-release-protocol sc-pr-submit-protocol "
              "sc-recommend sc-reflect-protocol sc-release-pipeline-protocol sc-release-prep-protocol sc-release-protocol "
              "sc-release-split-protocol sc-release-testing-protocol sc-spec-panel-stoprule-protocol sc-swarm-wizard-protocol "
              "sc-sweep-protocol sc-task-protocol sc-troubleshoot-protocol sc-validate-tests-protocol sc-workflow-protocol").split()
FOLDERS = sorted(p.name for p in (ROOT / "src/superclaude/skills").iterdir() if p.is_dir() and p.name not in T4_FOLDERS)
assert len(FOLDERS) == 19, FOLDERS
WHO = r"(owner|operator|user|person|approver|human)"
PATTERNS = [
    r"\boffers?\b", r"\boffer(ed|ing)\b", r"run again with", r"re-?run with", r"\bor (drop|abort|discard)\b", r"\byourself\b", r"never picks? one",
    r"STOP and say", r"stop(s|ped)? for the " + WHO, r"(tell|ask|show)s? the " + WHO, WHO + r" (decides|picks|chooses|confirms|approves|answers)\b",
    r"waits? (for|on) the " + WHO, r"confirm with", r"DECISION NEEDED", r"AskUserQuestion", r"human decision", r"\bto decide\b",
    r"for a person to decide", r"escalates? to the " + WHO, r"plan gate", r"REM gate", r"\buser approval\b", r"by hand",
]
NEW = [r"for the " + WHO + r" to \w+", r"\bas advice\b"]
RX = re.compile("|".join(f"(?:{p})" for p in PATTERNS + NEW), re.I)
RX_NEW = re.compile("|".join(f"(?:{p})" for p in NEW), re.I)
rows = set()
for line in LEDGER.read_text(encoding="utf-8").split("\n"):
    if line.startswith("| src/"):
        c = [x.strip() for x in line.strip("|").split("|")]
        rows.add((c[0], int(c[1])))
files = []
files += sorted(str(p.relative_to(ROOT)) for p in (ROOT / "src/superclaude/commands").glob("*.md") if p.name != "README.md")
assert len(files) == 46, len(files)
for folder in FOLDERS:
    files += subprocess.run(["git", "ls-files", f"src/superclaude/skills/{folder}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
jobs = [(f, RX) for f in files if f]
for folder in T4_FOLDERS:
    jobs += [(f, RX_NEW) for f in subprocess.run(["git", "ls-files", f"src/superclaude/skills/{folder}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n") if f]
hits = miss = 0
for f, rx in jobs:
    try:
        text = (ROOT / f).read_text(encoding="utf-8")
    except (UnicodeDecodeError, FileNotFoundError):
        continue
    for n, line in enumerate(text.split("\n"), 1):
        m = rx.search(line)
        if not m:
            continue
        hits += 1
        has = (f, n) in rows
        miss += not has
        if not has or "--all" in sys.argv:
            a = max(0, m.start() - 70)
            print(f"{f}:{n}: [{m.group(0)}] {line[a:m.end() + 110].strip()}")
print(f"files {len(jobs)} hits {hits} without ledger row {miss}")
sys.exit(1 if miss else 0)
