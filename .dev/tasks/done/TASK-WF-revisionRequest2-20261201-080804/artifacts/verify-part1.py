"""Task 2 check of Part 1 of evidence-moved.md against git at the pins (read-only).

For every `### <path>` block of Part 1 (up to the line `# Part 2`): re-run
`git diff -U0 <pin1> <pin2> -- <path>` and compare the hunk headers with the
`- hN:` lines and the `hunks: N` count; re-run `git blame -l -s -L a,b <pin2> -- <path>`
for every blame row and compare the commit prefixes; check that each row's merge SHA is the
one of the pull request table and that the commit is one of `git rev-list <merge>^1..<merge>`;
compare every `path:line at pin 2:` text line with `git show <pin2>:<path>`.
Prints one line per difference (`DIFF <path> <what>`) and a final `part1 blocks=<n> diffs=<m>`.
"""
import re
import subprocess
import sys

EV = sys.argv[1]
PIN1 = "02076ed80ce47ac078d15bfacec47827b6722953"
PIN2 = "6cc2e8291258e25d6fce531a72137ee8a7b0002e"


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True, errors="replace")
    return r.stdout


lines = open(EV, encoding="utf-8").read().split("\n")
end = next(i for i, l in enumerate(lines) if l.startswith("# Part 2"))
part1 = lines[:end]

pr_sha = {}
for l in part1:
    m = re.match(r"^(#\d+) \| .* \| ([0-9a-f]{40}) \| \d{4}-\d\d-\d\dT[\d:]+Z \| closed$", l)
    if m:
        pr_sha[m.group(1)] = m.group(2)

blocks = []
cur = None
for i, l in enumerate(part1):
    if l.startswith("### "):
        cur = {"path": l[4:].strip(), "start": i + 1, "lines": []}
        blocks.append(cur)
    elif cur is not None:
        cur["lines"].append((i + 1, l))

diffs = 0
rev_cache = {}


def out(path, what):
    global diffs
    diffs += 1
    print(f"DIFF {path} {what}")


for b in blocks:
    path = b["path"]
    # hunks
    ev_h = []
    ev_count = None
    for n, l in b["lines"]:
        m = re.match(r"^- h(\d+): `(@@ [^`]+ @@)`", l)
        if m:
            ev_h.append((int(m.group(1)), m.group(2)))
        m = re.match(r"^hunks: (\d+)$", l)
        if m:
            ev_count = int(m.group(1))
    gd = git("diff", "-U0", PIN1, PIN2, "--", path)
    g_h = []
    for l in gd.split("\n"):
        m = re.match(r"^(@@ [^@]+ @@)", l)
        if m:
            g_h.append(m.group(1))
    if [h for _, h in ev_h] != g_h:
        out(path, f"hunk headers differ: evidence {len(ev_h)} git {len(g_h)}")
    if ev_count is not None and ev_count != len(g_h):
        out(path, f"hunks count line {ev_count} git {len(g_h)}")
    if [i for i, _ in ev_h] != list(range(1, len(ev_h) + 1)):
        out(path, "hunk numbering is not 1..n")
    # blame rows
    for n, l in b["lines"]:
        m = re.match(
            r"^h(\d+) \| (\d+)-(\d+) \| ([0-9a-f, ]+) \| (#\d+) \| ([0-9a-f]{40}) \| (\S+) \|", l
        )
        if not m:
            continue
        a, z = int(m.group(2)), int(m.group(3))
        cells = [c for c in re.split(r"[ ,]+", m.group(4).strip()) if c]
        ln = len(cells[0])
        bl = git("blame", "-l", "-s", "-L", f"{a},{z}", PIN2, "--", path)
        shas = set()
        for x in bl.strip().split("\n"):
            if not x:
                continue
            sha = x.split(" ", 1)[0].lstrip("^")
            shas.add(sha[:ln])
        if shas != set(cells):
            out(path, f"line {n}: blame {a}-{z} git {sorted(shas)} evidence {sorted(cells)}")
        pr, ms = m.group(5), m.group(6)
        if pr_sha.get(pr) != ms:
            out(path, f"line {n}: merge SHA of {pr} is not the table's")
        if ms not in rev_cache:
            rev_cache[ms] = set(git("rev-list", f"{ms}^1..{ms}").split())
        for c in shas:
            if not any(x.startswith(c) for x in rev_cache[ms]):
                out(path, f"line {n}: commit {c} is not in rev-list {ms[:9]}^1..{ms[:9]}")
    # new text
    for n, l in b["lines"]:
        m = re.match(r"^(\S+):(\d+) at pin 2: (.*)$", l)
        if not m or m.group(1) != path:
            continue
        no = int(m.group(2))
        text = m.group(3)
        cut = re.search(r" \[cut at (\d+) of (\d+) chars\]$", text)
        full = git("show", f"{PIN2}:{path}").split("\n")
        src = full[no - 1] if no - 1 < len(full) else None
        if src is None:
            out(path, f"line {n}: pin 2 has no line {no}")
            continue
        if cut:
            t = text[: cut.start()]
            if not (src.startswith(t) and len(src) == int(cut.group(2))):
                out(path, f"line {n}: new text at {no} differs (cut)")
        elif src != text:
            out(path, f"line {n}: new text at {no} differs")

print(f"part1 blocks={len(blocks)} diffs={diffs}")
