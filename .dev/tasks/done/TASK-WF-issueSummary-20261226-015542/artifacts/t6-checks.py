"""Task 6: the six checks of the plan, run from the repository root. Read-only apart from three list files in a temp folder.
Check 3 reads the table t6-line-files.tsv beside this script.

usage: uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py
Prints each command it runs and its output, then one summary line per check. Exit 0 when every check passes.
"""
import glob
import pathlib
import re
import subprocess
import sys
import tempfile

# The package was archived from to-do/ to done/ after Task 6; the folder is the first one of the two that exists.
ART = next(p for p in (pathlib.Path(f".dev/tasks/{d}/TASK-WF-issueSummary-20261226-015542/artifacts") for d in ("to-do", "done")) if p.is_dir())
DOC = pathlib.Path("docs/designs/decide-call-sites.md")
T4 = "sc-iteration-clickup-protocol sc-iteration-plan-protocol sc-pm-protocol sc-post-release-protocol sc-pr-submit-protocol sc-recommend sc-reflect-protocol sc-release-pipeline-protocol sc-release-prep-protocol sc-release-protocol sc-release-split-protocol sc-release-testing-protocol sc-spec-panel-stoprule-protocol sc-swarm-wizard-protocol sc-sweep-protocol sc-task-protocol sc-troubleshoot-protocol sc-validate-tests-protocol sc-workflow-protocol".split()
fails = []


def run(cmd):
    print("$ " + " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout + r.stderr
    print(out, end="" if out.endswith("\n") or not out else "\n")
    return r.returncode, r.stdout


def result(name, ok, text):
    print(f"CHECK {name}: {'pass' if ok else 'FAIL'}: {text}\n")
    if not ok:
        fails.append(name)


doc = DOC.read_text(encoding="utf-8")
lines = doc.split("\n")


def section(title):
    return doc.split(f"\n## {title}\n", 1)[1].split("\n## ", 1)[0]


# 1. Rows
cmd_rows = re.findall(r"(?m)^\| `(src/superclaude/commands/[^`]+)` \|", section("Coverage: command files"))
skill_rows = re.findall(r"(?m)^\| `(src/superclaude/skills/[^`]+)` \|", section("Coverage: skill folders"))
disk_cmds = sorted(p for p in glob.glob("src/superclaude/commands/*.md") if not p.endswith("/README.md"))
disk_skills = sorted(str(p) for p in pathlib.Path("src/superclaude/skills").iterdir() if p.is_dir())
once_c = sum(1 for p in disk_cmds if cmd_rows.count(p) == 1)
once_s = sum(1 for p in disk_skills if skill_rows.count(p) == 1)
result("rows", once_c == len(disk_cmds) == 46 and once_s == len(disk_skills) == 38,
       f"{once_c} of {len(disk_cmds)} command file paths and {once_s} of {len(disk_skills)} skill folder paths are the first cell of exactly one row of their table")

# 2. Disk
dc, ds = set(disk_cmds) ^ set(cmd_rows), set(disk_skills) ^ set(skill_rows)
result("disk", not dc and not ds, f"command names that differ between disk and table: {sorted(dc)}; skill folder names that differ: {sorted(ds)}")

# 3. Paths and lines
PATH = r"`((?:src/superclaude|docs)/[^`*<>{} ]+)`"
missing, cited, checked, out_of_range = set(), set(), 0, []
length = {}


def nlines(p):
    if p not in length:
        data = pathlib.Path(p).read_bytes()
        length[p] = data.count(b"\n") + (0 if data.endswith(b"\n") or not data else 1)
    return length[p]


for l in lines:
    for m in re.finditer(PATH, l):
        cited.add(m.group(1))
        if not pathlib.Path(m.group(1)).exists():
            missing.add(m.group(1))

# Which file a cited line number belongs to is not worked out here. It is read from t6-line-files.tsv, a table that
# was filled in by reading each sentence. This script only checks that the table and the document agree, number for
# number and in order, and that every number lies within the length of its recorded file.
CITE = r"(?i)\blines? (\d+(?:(?:, | and | to |-)\d+)*)"
TABLE = ART / "t6-line-files.tsv"


def check_lines(doc_text, table_text):
    """Returns (numbers cited, numbers checked, problems). A problem is one text line; nothing is skipped."""
    want, got, problems, checked = {}, {}, [], 0
    for no, l in enumerate(doc_text.split("\n"), 1):
        nums = [n for m in re.finditer(CITE, l) for n in re.findall(r"\d+", m.group(1))]
        if nums:
            want[no] = nums
    for row in table_text.split("\n"):
        if not row or row.startswith("#"):
            continue
        c = row.split("\t")
        if len(c) != 3 or not c[0].isdigit() or not c[1].split() or not all(n.isdigit() for n in c[1].split()):
            problems.append(f"TABLE ROW NOT READABLE: {row[:120]}")
            continue
        got.setdefault(int(c[0]), []).append((c[1].split(), c[2]))
    for no in sorted(set(want) | set(got)):
        recorded = [n for nums, _ in got.get(no, []) for n in nums]
        if no not in got:
            problems.append(f"NO TABLE ROW: {DOC}:{no} cites {' '.join(want[no])}")
        elif no not in want:
            problems.append(f"TABLE ROW FOR A LINE THAT CITES NOTHING: {DOC}:{no}")
        elif recorded != want[no]:
            problems.append(f"TABLE DIFFERS FROM DOCUMENT: {DOC}:{no} cites {' '.join(want[no])}, the table records {' '.join(recorded)}")
        for nums, p in got.get(no, []):
            if not pathlib.Path(p).is_file():
                problems.append(f"RECORDED FILE MISSING: {DOC}:{no} -> {p}")
                continue
            for n in nums:
                checked += 1
                if not 1 <= int(n) <= nlines(p):
                    problems.append(f"OUT OF RANGE: {DOC}:{no} cites line {n} of {p} ({nlines(p)} lines)")
    return sum(len(v) for v in want.values()), checked, problems


table = TABLE.read_text(encoding="utf-8")
print(f"table of cited line numbers ({TABLE}), every row:")
print("".join(r + "\n" for r in table.split("\n") if r and not r.startswith("#")), end="")
written, checked, problems = check_lines(doc, table)
for x in problems:
    print(x)
# Self-test on two altered copies in memory: the first line number of the session guide cited by entry P-36 (433 of
# src/superclaude/skills/ccsession-tag/README.md) is changed to one past the end of that file.
GUIDE = "src/superclaude/skills/ccsession-tag/README.md"
past = str(nlines(GUIDE) + 1)
row = next(r for r in table.split("\n") if r.endswith("\t" + GUIDE) and r.split("\t")[1].split()[0] == "433")
dl = int(row.split("\t")[0])
dlines = doc.split("\n")
assert "line 433" in dlines[dl - 1]
dlines[dl - 1] = dlines[dl - 1].replace("line 433", "line " + past, 1)
doc_alt = "\n".join(dlines)
c = row.split("\t")
table_alt = table.replace(row, "\t".join([c[0], " ".join([past] + c[1].split()[1:]), c[2]]), 1)
both = [x for x in check_lines(doc_alt, table_alt)[2] if x.startswith("OUT OF RANGE") and f"line {past} of {GUIDE}" in x]
only_doc = [x for x in check_lines(doc_alt, table)[2] if x.startswith("TABLE DIFFERS FROM DOCUMENT") and f"{DOC}:{dl} " in x]
print(f"self-test 1 (document line {dl}: 433 changed to {past} in the document and in the table, in memory): {both or 'NOT REPORTED'}")
print(f"self-test 2 (the same change in the document only): {only_doc or 'NOT REPORTED'}")
result("paths-and-lines", not missing and not problems and checked == written and len(both) == 1 and len(only_doc) == 1,
       f"{len(cited)} cited paths, missing: {sorted(missing)}; {written} line numbers are cited in the file (the word 'line' in any letter case); "
       f"the file of each comes from t6-line-files.tsv, which was filled in by reading each sentence; {checked} of them have a recorded file and were "
       f"compared with its length; problems (no row, table differs, file missing, out of range): {len(problems)}; "
       f"the two altered copies were reported: {len(both) == 1 and len(only_doc) == 1}")

# 4. Ledger
ledger = {}
LEDGER = ART / "places-ledger.md"
if not LEDGER.is_file():
    # The ledger is a generated record of 1,700 lines and is kept out of git on purpose (see ledger-notes.md).
    sys.exit(f"STOPPED before check 4: {LEDGER} is not in this checkout. It is kept out of git on purpose; ledger-notes.md beside "
             "this script gives its line count and sha256. Checks 4 to 8 need it; checks 1 to 3 above ran. "
             f"Failed so far: {', '.join(fails) or 'none'}.")
for l in LEDGER.read_text(encoding="utf-8").split("\n"):
    if l.startswith("| src/"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        ledger[(c[0], int(c[1]))] = c[3] if len(c) > 3 else ""
no_disp = [k for k, d in ledger.items() if not re.fullmatch(r"P-\d+", d) and not d.startswith("ruled out:")]
no_reason = [k for k, d in ledger.items() if d.startswith("ruled out:") and len(d[len("ruled out:"):].strip()) < 10]
entries = set(re.findall(r"(?m)^### (P-\d+):", doc))
used = {d for d in ledger.values() if re.fullmatch(r"P-\d+", d)}
places, norow = 0, []
for f in sorted(ART.glob("t[234]-read-*.md")):
    cur = None
    for raw in f.read_text(encoding="utf-8").split("\n"):
        s = raw.strip().strip("*`").strip()
        m = re.match(r"^(?:#+\s*)?FILE:\s*`?([^`\s]+)`?", s)
        if m:
            cur = m.group(1)
            cur = cur[cur.index("src/superclaude/"):] if "src/superclaude/" in cur else cur
            continue
        m = re.match(r"^-\s*`?(\d+)`?\s*\|", s)
        if m and cur:
            places += 1
            if (cur, int(m.group(1))) not in ledger:
                norow.append((f.name, cur, m.group(1)))
hits, hit_norow = 0, []
for name in ("t1-hits-core.txt", "t1-hits-wide.txt", "t1-hits-scripts.txt"):
    for l in (ART / name).read_text(encoding="utf-8").split("\n"):
        if not l or l.endswith("\tno match"):  # a search term that found nothing has no hit line
            continue
        hits += 1
        m = re.match(r"^[^\t]*\t(src/[^:]+):(\d+):", l)
        if not m or (m.group(1), int(m.group(2))) not in ledger:
            hit_norow.append((name, l[:120]))
for x in norow + hit_norow:
    print("NO LEDGER ROW", x)
result("ledger", not (no_disp or no_reason or (used - entries) or (entries - used) or norow or hit_norow),
       f"{len(ledger)} ledger rows, without a disposition: {len(no_disp)}, 'ruled out:' without a reason: {len(no_reason)}; "
       f"ledger ids without an entry: {sorted(used - entries)}; entries without a ledger row: {sorted(entries - used)}; "
       f"{places} places listed in the read files, without a ledger row: {len(norow)}; {hits} search hit lines, without a ledger row: {len(hit_norow)}")

# 5. Read record
rc, tracked = run(["git", "ls-files", "src/superclaude/skills"])
tracked = [p for p in tracked.split("\n") if p.count("/") >= 4]
print(f"(kept {len(tracked)} tracked files inside the skill folders, leaving out the files directly in src/superclaude/skills)")
tmp = pathlib.Path(tempfile.mkdtemp(prefix="t6-checks."))
exp = {"t2": disk_cmds, "t3": [p for p in tracked if p.split("/")[3] not in T4], "t4": [p for p in tracked if p.split("/")[3] in T4]}
incomplete, total = 0, 0
for prefix, files in exp.items():
    (tmp / f"{prefix}.txt").write_text("\n".join(files) + "\n")
    total += len(files)
    rc, out = run(["uv", "run", "--no-project", "python", str(ART / "read-check.py"), str(ART), prefix, str(tmp / f"{prefix}.txt")])
    m = re.search(r"expected (\d+) files, answered (\d+), incomplete (\d+)", out)
    if rc != 0 or not m or m.group(1) != m.group(2) or m.group(3) != "0" or "UNEXPECTED" in out:
        incomplete += 1
result("read-record", incomplete == 0 and total == 46 + len(tracked), f"{total} files in scope (46 command files and {len(tracked)} tracked files of the skill folders); read-check runs that report a file without a complete latest answer: {incomplete}")

# 6. Nothing changed
# The plan's first command also names the folder of generated copies (dot-claude). The launch guard of this session
# refuses a shell call that names that folder, so the same answer is read here from plain `git status --short`:
# no listed path may lie under src/superclaude, plugins or that folder.
print("(the plan's first command of this check also names the folder of generated copies; a shell call that names it is refused in this session, so plain 'git status --short' is read instead and filtered for the three folders)")
rc, status = run(["git", "status", "--short"])
bad_status = [l for l in status.split("\n") if l[3:].startswith(("src/superclaude", "plugins", ".claude"))]
rc, diff = run(["git", "diff", "--name-only", "origin/integration...HEAD", "--", "src/superclaude", "plugins"])
outside = [l for l in status.split("\n") if l and not l[3:].startswith(".dev/")]
result("nothing-changed", not bad_status and not diff.strip(), f"paths under src/superclaude, plugins or the generated-copies folder in git status: {bad_status}; output of the three-dot diff: {diff.strip()!r}")
result("only-delivery-file", [l[3:] for l in outside] == [str(DOC)], f"paths outside .dev/ in git status: {[l[3:] for l in outside]}")

# the file itself
ask = [i for i, l in enumerate(lines) if l.startswith("DECISION NEEDED:")]
dash = [i + 1 for i, l in enumerate(lines) if "\u2013" in l or "\u2014" in l]
result("file-text", len(ask) == 1 and not dash and "No answer needed" not in doc, f"lines that start 'DECISION NEEDED:': {len(ask)}; lines with an em or en dash: {dash}; says 'No answer needed': {'No answer needed' in doc}")
print("ALL CHECKS PASS" if not fails else "FAILED: " + ", ".join(fails))
sys.exit(1 if fails else 0)
