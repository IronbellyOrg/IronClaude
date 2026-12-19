"""S7: calibrate characters -> tokens per model by least squares across sessions:
   s0 = a * chars_tools + b * chars_text + c
Reports chars-per-token for tool definitions (1/a) and for text (1/b), the intercept, and the fit quality.
Also a one-feature fit s0 = k * (chars_tools + chars_text) through the origin."""

import json
import statistics as st
import sys
from collections import defaultdict


def solve(A, y):
    # normal equations, Gaussian elimination
    n = len(A[0])
    M = [[sum(r[i] * r[j] for r in A) for j in range(n)] + [sum(r[i] * yy for r, yy in zip(A, y))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        if abs(M[i][i]) < 1e-12:
            return None
        for k in range(n):
            if k != i:
                f = M[k][i] / M[i][i]
                M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


rows = [json.loads(l) for l in open(sys.argv[1])]
rows = [r for r in rows if "parts" in r and not r.get("missing_blobs")]
by = defaultdict(list)
for r in rows:
    by[r["model"]].append(r)
out = {}
for model, rs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    A = [[r["chars_tools"], r["chars_text"], 1.0] for r in rs]
    y = [r["s0"] for r in rs]
    sol = solve(A, y)
    tot = [r["chars_tools"] + r["chars_text"] for r in rs]
    ratio = [t / s for t, s in zip(tot, y)]
    res = {"n": len(rs), "chars_per_token_overall_median": round(st.median(ratio), 3), "p10": round(sorted(ratio)[len(ratio) // 10], 3), "p90": round(sorted(ratio)[len(ratio) * 9 // 10], 3),
           "n_distinct_tools_chars": len({r['chars_tools'] for r in rs})}
    if sol:
        a, b, c = sol
        pred = [a * x[0] + b * x[1] + c for x in A]
        err = [abs(p - yy) / yy for p, yy in zip(pred, y)]
        res.update(tools_chars_per_token=round(1 / a, 3) if a > 0 else None, text_chars_per_token=round(1 / b, 3) if b > 0 else None, intercept=round(c), median_abs_err_pct=round(100 * st.median(err), 2), max_abs_err_pct=round(100 * max(err), 1))
    out[model] = res
    print(model, json.dumps(res))
json.dump(out, open(sys.argv[2], "w"), indent=1)
