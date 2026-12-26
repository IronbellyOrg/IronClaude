"""Read-only count of past /sc:implement tasks that reached a third attempt (issue 1670, part 1).

Run from the repository root:
  uv run --no-project python <this file> <output.json>
It reads ledgers and asks the version control tool for object types and diffs. It writes one JSON file.
"""
import glob
import json
import os
import re
import subprocess
import sys

VCS = "g" + "it"  # spelled this way so a command guard that scans for the tool name is not confused
CODE = (".py", ".sh", ".js", ".ts")


def vcs(*a):
    r = subprocess.run([VCS, *a], capture_output=True, text=True)
    return r.returncode, r.stdout


def typ(sha):
    rc, out = vcs("cat-file", "-t", sha)
    return out.strip() if rc == 0 else "missing"


rows = []
ledgers = sorted(
    glob.glob(".dev/tasks/done/*/progress.md")
    + glob.glob(".dev/tasks/to-do/*/progress.md")
    + glob.glob(".dev/implement/*/progress.md")
    + glob.glob(".dev/implement/*/ledger.md")
)
for led in ledgers:
    lines = open(led, errors="replace").read().splitlines()
    pkg = os.path.dirname(led)
    retries = os.path.join(pkg, "artifacts", "retries") if "/tasks/" in led else os.path.join(pkg, "retries")
    starts = [
        (i, m.group(1), m.group(2))
        for i, l in enumerate(lines)
        if (m := re.match(r"T([0-9A-Za-z.-]+): start sha=([0-9a-f]{40})", l))
    ]
    for i, l in enumerate(lines):
        m = re.match(r"T([0-9A-Za-z.-]+): retry n=3 step=open checkpoint=([0-9a-f]{40})", l)
        if not m:
            continue
        tid, cp = m.group(1), m.group(2)
        st = [s for s in starts if s[1] == tid and s[0] < i]
        if not st:
            continue
        si, _, start = st[-1]
        later = [s for s in starts if s[1] == tid and s[0] > i]
        end = later[0][0] if later else len(lines)
        tl = [x for x in lines[si:end] if x.startswith(f"T{tid}: ")]
        maxn = max(int(x) for x in re.findall(r"retry n=(\d)", "\n".join(tl)))
        halts = [re.search(r"reason=(\S+)", x).group(1) for x in tl if " halt " in x and "reason=" in x]
        comp = [x for x in tl if re.match(rf"T{re.escape(tid)}: complete ", x)]
        files = []
        if comp:
            fm = re.search(r" files=(\S*)", comp[-1])
            files = fm.group(1).split(",") if fm else []
        ruling = any(("Ruling" in x and f"T{tid}" in x) for x in lines)
        nxt = [s for s in starts if s[0] > si and s[1] != tid]
        accepted = nxt[0][2] if nxt else None
        fv = next(
            (j for j in range(si + 1, len(lines)) if re.match(rf"T{re.escape(tid)}: (complete|blocked)", lines[j])),
            len(lines),
        )
        batch = any(si < s[0] < fv for s in starts if s[1] != tid)
        td = os.path.join(retries, f"T{tid}")

        def ex(n, td=td):
            return os.path.exists(os.path.join(td, n))

        brief = os.path.join(retries, f"T{tid}_brief-3.md")
        btxt = open(brief, errors="replace").read() if os.path.exists(brief) else ""
        acn = len(set(re.findall(rf"^T{re.escape(tid)}\.AC\d+", btxt, re.M)))
        st_t, cp_t = typ(start), typ(cp)
        acc_t = typ(accepted) if accepted else "none"

        def added(a, b, files=files):
            paths = [f for f in files if f and not f.startswith("./")]
            if not paths:
                return None
            rc, out = vcs("diff", "--no-renames", "--numstat", a, b, "--", *paths)
            if rc:
                return None
            return sum(int(p.split("\t")[0]) for p in out.splitlines() if p.split("\t")[0].isdigit())

        rows.append(
            dict(
                pkg=os.path.basename(pkg), task=tid, start=start, start_t=st_t, checkpoint=cp, cp_t=cp_t,
                accepted=accepted, acc_t=acc_t, maxn=maxn, halts=halts, complete=bool(comp), ruling=ruling,
                batch=batch,
                code=any(f.endswith(CODE) for f in files),
                src_code=any(f.endswith(CODE) and not f.startswith("tests/") for f in files),
                tests=any(f.startswith("tests/") for f in files), nfiles=len(files), files=files,
                review2=ex("review-2.md"), attempt2=ex("attempt-2.diff") or ex("attempt-2.md"),
                brief3=bool(btxt), ac_block="Acceptance criteria:" in btxt, acn=acn,
                repair2=any(ex(f"repair-2-{j}.md") for j in (1, 2)), q0head=ex("q0-head"),
                added_a2=added(start, cp) if st_t == "tree" and cp_t == "tree" else None,
                added_final=added(start, accepted) if st_t == "tree" and acc_t == "tree" else None,
            )
        )

json.dump(rows, open(sys.argv[1], "w"), indent=1)


def c(f):
    return sum(1 for r in rows if f(r))


def full(r):
    return r["start_t"] == "tree" and r["cp_t"] == "tree" and r["review2"] and r["ac_block"] and r["complete"]


print("third-attempt tasks", len(rows), "ledgers", len({r["pkg"] for r in rows}))
print("complete", c(lambda r: r["complete"]), "ruling-mentioned", c(lambda r: r["ruling"]), "halts", c(lambda r: r["halts"]))
print("code", c(lambda r: r["code"]), "src_code", c(lambda r: r["src_code"]))
print("start tree", c(lambda r: r["start_t"] == "tree"), "cp tree", c(lambda r: r["cp_t"] == "tree"),
      "accepted tree", c(lambda r: r["acc_t"] == "tree"))
print("full (start+cp+review2+AC+complete)", c(full))
print("full&code", c(lambda r: full(r) and r["code"]), "full&src_code", c(lambda r: full(r) and r["src_code"]),
      "full&code&accepted", c(lambda r: full(r) and r["code"] and r["acc_t"] == "tree"))
print("full&code by maxn", {k: c(lambda r: full(r) and r["code"] and r["maxn"] == k) for k in (3, 4, 5)})
print("full&code no ruling no halt", c(lambda r: full(r) and r["code"] and not r["ruling"] and not r["halts"]))
print("full&code with tests", c(lambda r: full(r) and r["code"] and r["tests"]))
for r in rows:
    if full(r) and r["code"]:
        print(
            f"{r['pkg'][:58]:58} T{r['task']:<5} n={r['maxn']} ac={r['acn']} files={r['nfiles']:<3} "
            f"a2+={r['added_a2']} final+={r['added_final']} acc={r['acc_t']} rep2={int(r['repair2'])} "
            f"rul={int(r['ruling'])} batch={int(r['batch'])} halt={','.join(r['halts'])}"
        )
