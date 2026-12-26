"""Which command files and skill-folder files changed between two commits, and which of their added lines match a
search term of this list.

Ordered by the coordinator after the review of pull request 1931 (Task task_0f21a679d7bb): the list was made at
commit 999325cec, the branch was moved forward afterwards, and two asking places entered the crash recovery skill in
between. This script searches every line that the range added (lines of new files included) under
src/superclaude/commands and src/superclaude/skills with every search term the list used: the core, wide and script
terms of t1-search.sh and the word patterns of t4-family-search.py and final-family-search.py. A hit is a lead, not a
place: the session reads each one.

usage (from the repository root):
  uv run --no-project python <this file> OLD NEW
"""
import re
import subprocess
import sys

SCOPE = ["src/superclaude/commands", "src/superclaude/skills"]
CORE = ["AskUserQuestion", "DECISION NEEDED", "ask the user", "STOP and ask"]
WIDE = ["prompt user", "prompt the user", "ask user", "asks the user", "wait for the user", "user approval",
        "confirm with the user", "confirm before", "present to user", "present to the user", "y/n", "yes/no", "yes / no",
        "STOP AND WAIT", "--interactive", "outstanding decisions", "user decision"]
SCRIPT = ["input(", "getpass", "read -p", "read -r -p", "click.confirm", "click.prompt", "questionary"]  # not Markdown
WHO = r"(owner|operator|user|person|approver|human)"
FAMILY = [
    r"\boffers?\b", r"\boffer(ed|ing)\b", r"run again with", r"re-?run with", r"\bor (drop|abort|discard)\b", r"\byourself\b",
    r"never picks? one", r"STOP and say", r"stop(s|ped)? for the " + WHO, r"(tell|ask|show)s? the " + WHO,
    WHO + r" (decides|picks|chooses|confirms|approves|answers)\b", r"waits? (for|on) the " + WHO, r"confirm with",
    r"DECISION NEEDED", r"AskUserQuestion", r"human decision", r"\bto decide\b", r"for a person to decide",
    r"escalates? to the " + WHO, r"plan gate", r"REM gate", r"\buser approval\b", r"by hand",
    r"for the " + WHO + r" to \w+", r"\bas advice\b",
]
RX_MD = re.compile("|".join([re.escape(t) for t in CORE + WIDE] + [f"(?:{p})" for p in FAMILY]), re.I)
RX_SCRIPT = re.compile("|".join([re.escape(t) for t in SCRIPT] + [r"^\s*select "]), re.I)


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def main():
    old, new = sys.argv[1], sys.argv[2]
    status = [l.split("\t") for l in git("diff", "--name-status", old, new, "--", *SCOPE).split("\n") if l]
    print(f"range {git('rev-parse', old).strip()} .. {git('rev-parse', new).strip()}")
    print(f"changed files under {' and '.join(SCOPE)}: {len(status)}")
    hits = added_total = 0
    for row in status:
        kind, path = row[0], row[-1]
        added = []
        if not kind.startswith("D"):
            cur = None
            for l in git("diff", "-U0", old, new, "--", path).split("\n"):
                m = re.match(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", l)
                if m:
                    cur = int(m[1])
                elif cur is not None and l.startswith("+") and not l.startswith("+++"):
                    added.append((cur, l[1:]))
                    cur += 1
        added_total += len(added)
        print(f"{kind}\t{path}\tadded lines: {len(added)}")
        for n, text in added:
            found = RX_MD.search(text)
            if not path.endswith(".md"):
                found = found or RX_SCRIPT.search(text)
            if found:
                hits += 1
                print(f"  HIT\t{path}:{n}\t[{found.group(0)}]\t{text.strip()[:400]}")
    print(f"added lines searched: {added_total}; hits: {hits}")


if __name__ == "__main__":
    main()
