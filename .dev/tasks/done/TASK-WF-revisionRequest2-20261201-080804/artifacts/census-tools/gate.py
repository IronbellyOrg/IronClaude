"""Field gate for the census (read-only).

Usage: uv run python -I gate.py <census.tsv>

Prints every census fragment that holds a search command in backticks (git grep, grep, gh api, awk) but lacks one of
kind (whole word | substring), limit, count, total, and every fragment that makes a result claim without a command
(prints nothing, nine hits, count N, only ...), so that the executor labels each by hand. Defect check (b) of the plan:
every negative statement or search claim says whether a body search is whole-word or substring, and counts of searches
state command, scope, limit, count, total and read time. A fragment cut by the splitter can look incomplete when its
fields sit in the next fragment of the same sentence: read the sentence before editing. A GET re-read of an issue
(gh api .../issues/N, a GET) is a read of fields, not a search, and needs only its read time.
"""
import re
import sys

rows = [l.rstrip("\n").split("\t", 3) for l in open(sys.argv[1], encoding="utf-8")]
KIND = re.compile(r"whole[- ]word|substring|file-level|range-level", re.I)
LIM = re.compile(r"limit (none|\d+)")
CNT = re.compile(r"\bcount \d+")
TOT = re.compile(r"\btotal \d+")
CMD = re.compile(r"`(git grep|git diff|git ls-tree|git cat-file|git log|grep|gh api|gh search|awk|diff)\b")
RESULT = re.compile(
    r"\b(prints?|printed|finds?|found|hits?|holds? (no|none)|no match|matches)\b|\bcount\b|\bnone of\b|\bnothing\b"
    r"|\b(one|two|three|four|five|six|seven|eight|nine|ten) (lines?|hits?|files?|matches|rows)\b",
    re.I,
)
bad_cmd, loose = [], []
for i, ln, sec, f in rows:
    if CMD.search(f):
        miss = [n for n, rx in (("kind", KIND), ("limit", LIM), ("count", CNT), ("total", TOT)) if not rx.search(f)]
        if miss:
            bad_cmd.append((i, ln, sec, miss, f))
    elif RESULT.search(f) and not LIM.search(f):
        loose.append((i, ln, sec, f))
print("== fragments with a command and a missing field (read the sentence; a GET re-read is not a search)")
for i, ln, sec, miss, f in bad_cmd:
    print("%s L%s %s MISSING %s :: %s" % (i, ln, sec, ",".join(miss), f[:240]))
print("== fragments that state a result without a command and without a limit (label each by hand)")
for i, ln, sec, f in loose:
    print("%s L%s %s :: %s" % (i, ln, sec, f[:240]))
print("with a command and a missing field:", len(bad_cmd), "; result claims without limit:", len(loose))
