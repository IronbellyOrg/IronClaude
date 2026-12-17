"""S2b: do parallel worker-show reads return the same answers as sequential ones? Compare per dispatch, with a
sequential-vs-sequential pair as the noise baseline. Read-only."""

from __future__ import annotations

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SHIM = "/home/coder/.config/orca/linux-orca-cli-shim/orca"
RUN = "run_3c5063203944"


def ids(n):
    p = subprocess.run([SHIM, "orchestration", "worker-list", "--run", RUN, "--json"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    out = []
    for w in json.loads(p.stdout)["result"]["workers"]:
        d = w.get("dispatchId")
        if isinstance(d, str) and d not in out:
            out.append(d)
    return out[:n]


def show(d):
    p = subprocess.run([SHIM, "orchestration", "worker-show", "--dispatch", d, "--json"], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=30)
    j = json.loads(p.stdout)
    j.pop("id", None)
    j.pop("_meta", None)
    return j


def flat(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from flat(v, f"{p}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from flat(v, f"{p}[{i}]")
    else:
        yield p, o


def diff(a, b):
    out = {}
    for d in a:
        fa, fb = dict(flat(a[d])), dict(flat(b[d]))
        for k in set(fa) | set(fb):
            if fa.get(k) != fb.get(k):
                key = "".join(c for c in k if not c.isdigit())
                out[key] = out.get(key, 0) + 1
    return out


if __name__ == "__main__":
    n = int(sys.argv[1])
    L = ids(n)
    A = {d: show(d) for d in L}
    B = {d: show(d) for d in L}
    with ThreadPoolExecutor(max_workers=10) as ex:
        C = dict(zip(L, ex.map(show, L)))
    ab, ac = diff(A, B), diff(A, C)
    print(json.dumps({"dispatches": len(L), "sequential_vs_sequential_differing_fields": ab,
                      "sequential_vs_parallel10_differing_fields": ac,
                      "parallel_only_extra_fields": sorted(set(ac) - set(ab))}))
