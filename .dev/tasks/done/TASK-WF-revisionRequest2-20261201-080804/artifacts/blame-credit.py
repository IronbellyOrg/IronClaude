"""Task 2 (attempt 4) step 2: build ./artifacts/blame-credit.tsv (read-only on git).

For every path of the intersection (the first column of the table rows of moved-cited-paths.md,
25 paths) run `git blame --porcelain <pin 2> -- <path>` over the WHOLE file (so a hunk line and a
line that did not change both have a row) and write one TSV row per line:

    path <TAB> line <TAB> commit(40) <TAB> pr

pr is `pin1` when the blame commit is an ancestor of pin 1 (`git merge-base --is-ancestor`), else
`#N` of the first `Merge pull request #N` on the first-parent line of pin 2 whose side
(`git rev-list <merge>^1..<merge>`) contains the commit, else `UNMAPPED`.
Usage: uv run python -I blame-credit.py <moved-cited-paths.md> <out.tsv> <commits-out.tsv>
The commits file holds one row per distinct non-pin1 commit: commit, pr, merge SHA, subject.
"""
import re
import subprocess
import sys

PIN1 = "02076ed80ce47ac078d15bfacec47827b6722953"
PIN2 = "6cc2e8291258e25d6fce531a72137ee8a7b0002e"


def git(*args, check=True):
    r = subprocess.run(["git", *args], capture_output=True, text=True, errors="replace")
    if check and r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {r.stderr}")
    return r


paths = []
for l in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"^`([^`]+)` \| ", l)
    if m and "/" in m.group(1):
        paths.append(m.group(1))
paths = list(dict.fromkeys(paths))

# first-parent merges of pin1..pin2 and their sides
pr_of = {}
merge_of = {}
nonpr = 0
log = git("log", "--first-parent", "--format=%H%x09%P%x09%s", f"{PIN1}..{PIN2}").stdout.strip().split("\n")
for row in log:
    h, parents, subj = row.split("\t", 2)
    m = re.match(r"^Merge pull request #(\d+) ", subj)
    if not m or len(parents.split()) != 2:
        nonpr += 1
        continue
    n = "#" + m.group(1)
    for c in git("rev-list", f"{h}^1..{h}").stdout.split():
        pr_of.setdefault(c, n)
        merge_of.setdefault(c, h)
print(f"first-parent entries of pin1..pin2: {len(log)}; not 'Merge pull request': {nonpr}", file=sys.stderr)

anc_cache = {}


def classify(c):
    if c in anc_cache:
        return anc_cache[c]
    r = git("merge-base", "--is-ancestor", c, PIN1, check=False)
    if r.returncode == 0:
        v = "pin1"
    elif c in pr_of:
        v = pr_of[c]
    else:
        v = "UNMAPPED"
    anc_cache[c] = v
    return v


rows = []
for p in paths:
    out = git("blame", "--porcelain", PIN2, "--", p).stdout.split("\n")
    nlines = 0
    for l in out:
        m = re.match(r"^([0-9a-f]{40}) \d+ (\d+)(?: \d+)?$", l)
        if m:
            nlines += 1
            rows.append((p, int(m.group(2)), m.group(1)))
    want = len(git("show", f"{PIN2}:{p}").stdout.split("\n"))
    # `git show` text ends with a newline, so split gives one extra empty item
    if nlines not in (want, want - 1):
        print(f"WARN {p}: blame lines {nlines} file lines {want}", file=sys.stderr)

with open(sys.argv[2], "w", encoding="utf-8") as f:
    for p, ln, c in rows:
        f.write(f"{p}\t{ln}\t{c}\t{classify(c)}\n")

seen = {}
for p, ln, c in rows:
    if classify(c) != "pin1":
        seen.setdefault(c, classify(c))
with open(sys.argv[3], "w", encoding="utf-8") as f:
    for c, n in sorted(seen.items(), key=lambda kv: (kv[1], kv[0])):
        subj = git("log", "-1", "--format=%s", c).stdout.strip()
        f.write(f"{c}\t{n}\t{merge_of.get(c, '-')}\t{subj}\n")
print(f"paths={len(paths)} rows={len(rows)} non-pin1 commits={len(seen)}", file=sys.stderr)
