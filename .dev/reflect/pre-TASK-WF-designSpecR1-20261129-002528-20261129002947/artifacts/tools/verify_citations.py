"""Check every `<file>:<line> "<quote>"` citation of a report against the file on disk.

A quote may hold `...` gaps: each piece between gaps must appear, in order, in the
cited line range (whitespace normalised, backslash-escaped pipes unescaped).
Prints one line per failed citation and a summary. Stdlib only.

Run: uv run python verify_citations.py REPORT.md [--root REPO_ROOT]
"""
import os
import re
import sys

PK = ".dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/"
KEYS = {
    "plan": PK + "TASK-WF-designSpecR1-20261129-002528.md",
    "P": PK + "TASK-WF-designSpecR1-20261129-002528.md",
    "spec": PK + "source.md",
    "S": PK + "source.md",
    "R": ".dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md",
    "merged-requirements.md": ".dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md",
    "qa.md": "~/.claude/skills/sc-implement-protocol/refs/qa.md",
}
CITE = re.compile(r'(?P<key>[~\w./-]*[\w]):(?P<a>\d+)(?:-(?P<b>\d+))?\s+"(?P<q>[^"]+)"')


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\\|", "|")).strip()


def resolve(key, root):
    path = KEYS.get(key, key)
    path = os.path.expanduser(path)
    return path if os.path.isabs(path) else os.path.join(root, path)


def main():
    report = sys.argv[1]
    root = sys.argv[sys.argv.index("--root") + 1] if "--root" in sys.argv else "."
    text = open(report, encoding="utf-8").read()
    cache, total, bad, skipped = {}, 0, [], 0
    for m in CITE.finditer(text):
        key = m.group("key")
        path = resolve(key, root)
        if not os.path.isfile(path):
            skipped += 1
            continue
        if path not in cache:
            cache[path] = open(path, encoding="utf-8", errors="replace").read().splitlines()
        a = int(m.group("a"))
        b = int(m.group("b") or a)
        lines = cache[path]
        total += 1
        if a < 1 or a > len(lines):
            bad.append((key, a, b, m.group("q")[:70], "line out of range"))
            continue
        hay = norm(" ".join(lines[a - 1:b]))
        pos, ok = 0, True
        for piece in [p for p in re.split(r"\.\.\.|…", m.group("q")) if p.strip()]:
            i = hay.find(norm(piece), pos)
            if i < 0:
                ok = False
                break
            pos = i + len(norm(piece))
        if not ok:
            bad.append((key, a, b, m.group("q")[:70], "quote not found at cited lines"))
    for b in bad:
        print("FAIL %s:%d-%d %r (%s)" % (b[0], b[1], b[2], b[3], b[4]))
    print("checked=%d failed=%d unresolved_file_keys=%d" % (total, len(bad), skipped))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
