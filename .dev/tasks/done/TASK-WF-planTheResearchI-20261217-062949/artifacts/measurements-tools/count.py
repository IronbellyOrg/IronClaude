"""Count the three measures on the twelve renderings by the procedure of ./artifacts/measurements-tools/procedure.md.

Run from anywhere:  uv run python <this file>   (prints the table; writes counts.json next to this file)
"""
import json
import os
import re
import subprocess
import sys

ART = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # this file sits in artifacts/measurements-tools/
ROOT = subprocess.run(["git", "-C", ART, "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
BASE = "acc38359bd2cfb771bddab09a445ef3c9061fb70"
MARKER = "<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->\n"
VF = {"variant-a": "variant-a-minimal.md", "variant-b": "variant-b-size-aware.md", "variant-c": "variant-c-reviewer-first.md"}
SCREEN = 40


def template_text(variant):
    if variant == "incumbent":
        return subprocess.run(["git", "-C", ROOT, "show", f"{BASE}:.github/PULL_REQUEST_TEMPLATE.md"], capture_output=True, text=True, check=True).stdout
    txt = open(f"{ART}/variants/{VF[variant]}", encoding="utf-8").read()
    return txt.split(MARKER, 1)[1]


def is_placeholder(line):
    return line.startswith("<!--") or line == "-" or re.fullmatch(r"\|( \|)+", line) is not None or line in ("Closes #", "Refs #")


def norm_line(line):
    """Read a ticked box as an unticked box and drop the marks and the variant B arithmetic."""
    line = re.sub(r"^- \[x\]", "- [ ]", line)
    line = re.sub(r" \d+ \+ \d+ = \d+ lines of difference \[fact 1\.4\]$", "", line)
    line = re.sub(r"( \[fact \d+\.\d+\])+$", "", line)
    return line.rstrip()


def answer_line(lines, section, last):
    idx = [i + 1 for i, l in enumerate(lines) if re.search(rf"\[fact {section}\.\d+\]", l)]
    return (idx[-1] if last else idx[0]) if idx else None


def lookup(lines, line_no):
    jumps = sum(1 for l in lines[:line_no] if l.startswith("#"))
    scrolls = (line_no - 1) // SCREEN
    return jumps + scrolls


def count(sample, variant):
    full = open(f"{ART}/renderings/{sample}-{variant}.md", encoding="utf-8").read().split("\n")
    lines = full[4:]
    while lines and lines[-1] == "":
        lines.pop()
    q = []
    for section, last in ((2, False), (3, False), (4, True)):
        ln = answer_line(lines, section, last)
        q.append(lookup(lines, ln) if ln else None)
    tmpl = [l for l in template_text(variant).split("\n")]
    t_nonblank = [l for l in tmpl if l.strip()]
    fields = sum(1 for l in t_nonblank if is_placeholder(l))
    comments_t = sum(1 for l in t_nonblank if l.startswith("<!--"))
    comments_left = sum(1 for l in lines if l.startswith("<!--"))
    r_set = {norm_line(l) for l in lines if l.strip()}
    to_delete = sum(1 for l in t_nonblank if not is_placeholder(l) and norm_line(l) not in r_set)
    unnec = [l for l in lines if l.strip() and "[fact " not in l]
    return dict(
        sample=sample, variant=variant, q1=q[0], q2=q[1], q3=q[2], lookup=sum(q),
        fields=fields, comments_removed=comments_t - comments_left, comments_left=comments_left, to_delete=to_delete,
        effort=fields + to_delete, unnec_lines=len(unnec), unnec_words=sum(len(l.split()) for l in unnec),
    )


def selftest():
    """Read-only check: three lookup cases, then every row of counts.json against a fresh count(). Returns 0 or 1."""
    bad = 0
    for lines, line_no, want in ((["# a", "x", "## b", "y"], 4, 2), (["x"] * 40, 40, 0), (["x"] * 81, 81, 2)):
        got = lookup(lines, line_no)
        if got != want:
            print(f"lookup mismatch: lookup({lines!r}, {line_no}) = {got}, expected {want}")
            bad = 1
    saved = json.load(open(f"{os.path.dirname(os.path.abspath(__file__))}/counts.json", encoding="utf-8"))
    pairs = [(s, v) for s in ("pr951", "small", "large") for v in ("incumbent", "variant-a", "variant-b", "variant-c")]
    if len(saved) != len(pairs):
        print(f"counts.json has {len(saved)} rows, expected {len(pairs)}")
        bad = 1
    for (s, v), row in zip(pairs, saved):
        now = count(s, v)
        if now != row:
            diff = {k: (row.get(k), now.get(k)) for k in now if row.get(k) != now.get(k)}
            print(f"count mismatch {s} {v}: (saved, now) {diff}")
            bad = 1
    return bad


def main():
    rows = [count(s, v) for s in ("pr951", "small", "large") for v in ("incumbent", "variant-a", "variant-b", "variant-c")]
    json.dump(rows, open(f"{os.path.dirname(os.path.abspath(__file__))}/counts.json", "w"), indent=1)
    hdr = ["sample", "variant", "q1", "q2", "q3", "lookup", "fields", "comments_removed", "comments_left", "to_delete", "effort", "unnec_lines", "unnec_words"]
    print("\t".join(hdr))
    for r in rows:
        print("\t".join(str(r[h]) for h in hdr))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        rc = selftest()
        print("SELFTEST OK" if rc == 0 else "SELFTEST FAILED")
        sys.exit(rc)
    main()
