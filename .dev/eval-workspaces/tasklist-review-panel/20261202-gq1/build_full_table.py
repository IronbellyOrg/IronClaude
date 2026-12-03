"""Full per-run results table of G-Q1 (issue 1007) with every metric the rule asks for or the pilot recorded, built from files only:
scores/ and scores2/ (judges), pool-key.json, status-*.tsv (attempt, wall clock), each run's session.json (cost, tokens, served models)
and out/reviewer-cards (reviewers per run). The summary uses the functions of gq3.py, so it agrees with `gq3.py tally`.

  uv run python -I build_full_table.py > comment.md
"""

import json
import math
import re
import statistics
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_results_table as brt  # noqa: E402
import gq3  # noqa: E402

G, RES = gq3.G, gq3.RES


def status_rows():
    """run -> {attempt: (started, ended)} from the status files."""
    out = {}
    for f in sorted(G.glob("status-*.tsv")):
        if ".prev" in f.name:
            continue
        for ln in f.read_text().splitlines():
            p = ln.split("\t")
            if len(p) >= 8 and re.fullmatch(r"[a-z]\d{2}", p[0]) and p[3] not in ("-", ""):
                m = re.search(r"attempt (\d)", p[7])
                if m:
                    out.setdefault(p[0], {})[int(m.group(1))] = (p[3], p[4])
    return out


def secs(started, ended):
    f = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.strptime(ended, f) - datetime.strptime(started, f)).total_seconds()


def pct(vals, q):
    v = sorted(vals)
    return v[max(0, math.ceil(q * len(v)) - 1)]  # nearest rank


def main():
    pool = json.loads((RES / "pool-key.json").read_text())
    att = brt.attempts()
    st = status_rows()
    invalid_dirs = {}
    for s in ("AL", "AP", "AT", "AU", "AH", "A"):
        for d in (G / f"set-{s}" / "runs" / "invalid").glob("*-a[0-9]") if (G / f"set-{s}" / "runs" / "invalid").is_dir() else []:
            invalid_dirs.setdefault(d.name.rsplit("-a", 1)[0], []).append(d.name)

    recs = []
    for rid, meta in pool.items():
        run = meta["run"]
        a = json.loads((RES / "scores" / f"{rid}.json").read_text())
        carried = sorted(c["id"] for c in a["carried"] if c.get("carried") is True)
        sec = RES / "scores2" / f"{rid}.json"
        sd = None
        if sec.is_file():
            b = json.loads(sec.read_text())
            sd = len([c for c in b["carried"] if c.get("carried") is True])
        rdir = G / f"set-{meta['set']}" / "runs" / run
        items = json.loads((rdir / "session.json").read_text())
        res = next(i for i in (items if isinstance(items, list) else [items]) if isinstance(i, dict) and i.get("type") == "result")
        usage = res.get("modelUsage") or {}
        out_tok = sum(v.get("outputTokens", 0) for v in usage.values())
        gw = any("gw-tier1b" in k for k in usage)
        n_att, note = att.get(run, (None, ""))
        wall = None
        if n_att and n_att in st.get(run, {}):
            s_, e_ = st[run][n_att]
            wall = secs(s_, e_)
        cards = len(list((rdir / "out" / "reviewer-cards").glob("reviewer-*-card.yaml")))
        recs.append(
            dict(
                run=run, arm=meta["arm"], kind=meta["kind"], rid=rid, att=n_att, note=note, d=len(carried), found=carried, sd=sd,
                fb=a.get("false_blocking"), agrees=a.get("verdict_agrees"), cost=res.get("total_cost_usd") or 0.0,
                tok=out_tok, wall=wall, gw=gw, cards=cards, earlier=len(invalid_dirs.get(run, [])),
            )
        )
    recs.sort(key=lambda r: ({"L": 0, "P": 1}[r["arm"]], {"main": 0, "trial": 1}[r["kind"]], r["run"]))

    print("| Run | Arm | Kind | Counted attempt | D (of 18) | Defects found | Sonnet D | False-blocking (overstated) | Verdict agrees | Cost USD | Output tokens (k) | Wall clock min | Gateway model served | Reviewers | Notes |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in recs:
        notes = []
        if r["run"] in brt.NEWER_CODE:
            notes.append("newer code (401f789cb)")
        if r["sd"] is not None and r["sd"] != r["d"]:
            notes.append("sonnet differs")
        if r["note"]:
            notes.append(r["note"])
        if r["earlier"]:
            notes.append(f"{r['earlier']} invalid attempt(s) kept aside")
        print(
            f"| {r['run']} | {'legacy' if r['arm'] == 'L' else 'panel'} | {r['kind']} | {r['att'] or '?'} | {r['d']} | {', '.join(r['found']) or 'none'} | "
            f"{'' if r['sd'] is None else r['sd']} | {r['fb']} | {'yes' if r['agrees'] else 'no'} | {r['cost']:.2f} | {r['tok'] / 1000:.0f} | "
            f"{'' if r['wall'] is None else round(r['wall'] / 60)} | {'yes' if r['gw'] else 'no'} | {r['cards']} | {'; '.join(notes)} |"
        )

    def block(name, rows):
        L = [r for r in rows if r["arm"] == "L"]
        P = [r for r in rows if r["arm"] == "P"]
        d_l, d_p = [r["d"] for r in L], [r["d"] for r in P]
        diff, se, lo, hi = gq3.interval(d_l, d_p)
        lab = gq3.label(d_l, d_p, len(gq3.b_set()))

        def m(v):
            return f"{statistics.mean(v):.2f}"

        def wall(rs):
            w = [r["wall"] for r in rs if r["wall"]]
            return w

        def row(label_, f):
            return f"| {label_} | {f(L)} | {f(P)} |"

        print(f"\n**{name}**\n\n| Metric | Legacy | Panel |\n|---|---|---|")
        print(row("Counted runs (n)", lambda x: str(len(x))))
        print(row("Mean D (sd)", lambda x: f"{m([r['d'] for r in x])} ({statistics.stdev([r['d'] for r in x]):.2f})"))
        print(row("Median D (min to max)", lambda x: f"{statistics.median([r['d'] for r in x]):g} ({min(r['d'] for r in x)} to {max(r['d'] for r in x)})"))
        print(row("Runs with D = 0", lambda x: str(sum(1 for r in x if r["d"] == 0))))
        print(row("Mean false-blocking per report (overstated, see note)", lambda x: m([r["fb"] for r in x])))
        print(row("Verdict agrees with the re-graded ledger", lambda x: f"{sum(1 for r in x if r['agrees'])} of {len(x)}"))
        print(row("Cost per run, USD (mean / median)", lambda x: f"{m([r['cost'] for r in x])} / {statistics.median([r['cost'] for r in x]):.2f}"))
        print(row("Output tokens per run, k (mean)", lambda x: f"{statistics.mean([r['tok'] for r in x]) / 1000:.0f}"))
        print(row("Wall clock seconds, median / 90th percentile / ratio", lambda x: f"{statistics.median(wall(x)):.0f} / {pct(wall(x), 0.9):.0f} / {pct(wall(x), 0.9) / statistics.median(wall(x)):.2f}"))
        print(row("Reviewers per run", lambda x: f"{statistics.mean([r['cards'] for r in x]):g}"))
        print(row("Runs that served the gateway model for the validator", lambda x: str(sum(1 for r in x if r["gw"]))))
        print(row("Runs valid on attempt 1 / attempt 2", lambda x: f"{sum(1 for r in x if r['att'] == 1)} / {sum(1 for r in x if r['att'] == 2)}"))
        print(f"| Panel minus legacy: difference | {diff:+.2f} | |")
        print(f"| One-sided 95% interval; SE; 1.645 x SE | [{lo:+.2f}, {hi:+.2f}]; {se:.2f}; {1.645 * se:.2f} | |")
        print(f"| Frozen-rule label | {lab} | |")

    block("Main set (the headline)", [r for r in recs if r["kind"] == "main"])
    block("Main set plus the 6 trial panel runs (extra data)", recs)


if __name__ == "__main__":
    main()
