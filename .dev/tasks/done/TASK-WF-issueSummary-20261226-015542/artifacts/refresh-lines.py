"""Refresh every cited line number of docs/designs/decide-call-sites.md from one commit to another.

The list was made at commit OLD; the branch was then moved forward, and lines were added above cited text in some
source files. This script finds the text of every cited line again in the NEW tree and rewrites the number, in the
document and in t6-line-files.tsv (the table that records which file each cited number belongs to).

How a line is found again: `git diff -U0 OLD NEW -- <file>` gives the exact new position of every line that the
change left untouched. A cited line that the change itself rewrote or removed has no new position: it is printed as
NEEDS A PERSON and left as it is. After the rewrite the script compares, for every number, the text of the old line at
OLD with the text of the new line at NEW; they must be equal.

usage (from the repository root):
  uv run --no-project python <this file> OLD NEW            # report only
  uv run --no-project python <this file> OLD NEW --write    # rewrite the document and the table
  uv run --no-project python <this file> NEW NEW            # self-check: every number maps to itself
"""
import pathlib
import re
import subprocess
import sys

ART = pathlib.Path(__file__).resolve().parent
DOC = pathlib.Path("docs/designs/decide-call-sites.md")
TABLE = ART / "t6-line-files.tsv"
CITE = r"(?i)\blines? (\d+(?:(?:, | and | to |-)\d+)*)"  # the same pattern as t6-checks.py


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if r.returncode not in (0, 1):
        sys.exit(f"git {' '.join(args)} failed: {r.stderr}")
    return r.stdout


def hunks(old, new, path):
    out = []
    for m in re.finditer(r"(?m)^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", git("diff", "-U0", old, new, "--", path)):
        a, b, c, d = int(m[1]), int(m[2] or 1), int(m[3]), int(m[4] or 1)
        out.append((a, b, c, d))
    return out


def new_line(n, hs):
    """New number of old line n, or None when the change rewrote or removed that line."""
    shift = 0
    for a, b, c, d in hs:
        if b == 0:  # lines added after old line a
            if n > a:
                shift += d
        elif n > a + b - 1:
            shift += d - b
        elif n >= a:
            return None
    return n + shift


def text_at(rev, path, n, cache={}):
    if (rev, path) not in cache:
        cache[(rev, path)] = git("show", f"{rev}:{path}").split("\n")
    lines = cache[(rev, path)]
    return lines[n - 1] if 1 <= n <= len(lines) else None


def main():
    old, new = sys.argv[1], sys.argv[2]
    write = "--write" in sys.argv
    doc = DOC.read_text(encoding="utf-8").split("\n")
    rows = TABLE.read_text(encoding="utf-8").split("\n")
    per_line, hs_of = {}, {}
    for i, row in enumerate(rows):
        if not row or row.startswith("#"):
            continue
        c = row.split("\t")
        per_line.setdefault(int(c[0]), []).append((i, c[1].split(), c[2]))
    moved = needs = total = 0
    moved_files, moved_doc_lines = {}, set()
    for no in sorted(per_line):
        queue = [(i, n, p) for i, nums, p in per_line[no] for n in nums]  # in order, as t6-checks.py reads them
        fresh = {}  # table row index -> new numbers
        pos = [0]

        def repl(m):
            def one(d):
                i, n, p = queue[pos[0]]
                pos[0] += 1
                assert n == d.group(0), f"{DOC}:{no}: the table says {n}, the document says {d.group(0)}"
                if p not in hs_of:
                    hs_of[p] = hunks(old, new, p)
                k = new_line(int(n), hs_of[p])
                nonlocal moved, needs, total
                total += 1
                if k is None:
                    needs += 1
                    print(f"NEEDS A PERSON: {DOC}:{no} cites line {n} of {p}; the change rewrote or removed that line")
                    k = int(n)
                elif text_at(old, p, int(n)) != text_at(new, p, k):
                    sys.exit(f"TEXT DIFFERS: {p} line {n} at {old} and line {k} at {new}")
                if k != int(n):
                    moved += 1
                    moved_files[p] = moved_files.get(p, 0) + 1
                    moved_doc_lines.add(no)
                    print(f"moved: {DOC}:{no}: {p} line {n} -> {k}")
                fresh.setdefault(i, []).append(str(k))
                return str(k)

            return m.group(0)[: m.start(1) - m.start(0)] + re.sub(r"\d+", one, m.group(1))

        doc[no - 1] = re.sub(CITE, repl, doc[no - 1])
        assert pos[0] == len(queue), f"{DOC}:{no}: the table records {len(queue)} numbers, the document cites {pos[0]}"
        for i, nums in fresh.items():
            c = rows[i].split("\t")
            rows[i] = "\t".join([c[0], " ".join(nums), c[2]])
    print(f"{total} cited line numbers; moved: {moved} on {len(moved_doc_lines)} document lines; need a person: {needs}")
    for p, k in sorted(moved_files.items()):
        print(f"  {k}\t{p}")
    if write:
        DOC.write_text("\n".join(doc), encoding="utf-8")
        TABLE.write_text("\n".join(rows), encoding="utf-8")
        print("written:", DOC, "and", TABLE)


if __name__ == "__main__":
    main()
