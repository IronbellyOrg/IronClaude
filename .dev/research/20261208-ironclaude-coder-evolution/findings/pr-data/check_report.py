#!/usr/bin/env python3
"""Check that every monthly table row in the findings report equals what count_prs.py computes.

    uv run python -I check_report.py <data-dir> <report.md>
    uv run python -I check_report.py --self-test

Read-only; exits non-zero when a row disagrees. The report tables are copied by hand from
count_prs.py output, so this re-derives each row from the saved JSON.

Row kinds, told apart by the header line above the table:
  headline      Month | IronClaude merged PRs | Coder merged PRs | Combined | ...
  concentration Month | Total | Automated | Promotion ... | Work
  base          Month | Total | <bases...> | other | merged into a base other than the default
                (its "2026" row must equal the sum of the twelve month rows)
"""

import collections
import importlib.util
import pathlib
import sys

CONC_KEYS = {"IronClaude": ("total", "auto", "promo", "maint", "excl", "docs", "chore", "work"),
             "Coder": ("total", "auto", "promo", "maint", "excl", "chore", "docs", "work")}
BASE_KEYS = {"IronClaude": ("master", "integration", "tdd", "c346", "swarm06"),
             "Coder": ("main", "v2m2", "v3")}


def annual_ok(matched):
    """True when the annual rows matched exactly one row per repository (a repeated row cannot hide a missing one)."""
    return matched == collections.Counter(list(BASE_KEYS))


def self_test():
    assert annual_ok(collections.Counter(list(BASE_KEYS)))
    assert not annual_ok(collections.Counter({"IronClaude": 2}))
    assert not annual_ok(collections.Counter({"IronClaude": 1}))
    assert not annual_ok(collections.Counter())
    print("self-test ok")


def main():
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        return 0
    data = pathlib.Path(sys.argv[1])
    lines = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").splitlines()
    spec = importlib.util.spec_from_file_location("cp", str(data / "count_prs.py"))
    cp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cp)
    prs, _ = cp.load(data)

    vals = {}
    for repo in cp.REPOS:
        for m in cp.MONTHS:
            rows = cp.month_rows(prs, repo, m)
            c = collections.Counter(cp.classify(p) for p in rows)
            tt = collections.Counter(cp.title_type(p["title"]) for p in rows)
            bc = collections.Counter(p["baseRefName"] for p in rows)
            v = dict(total=len(rows), auto=c["automated"], promo=c["promotion"], maint=c["maintenance"], work=c["work"],
                     docs=tt["docs"], chore=tt["chore"],
                     master=bc["master"], integration=bc["integration"], main=bc["main"], v2m2=bc["feat/v2-m2"], v3=bc["v3"],
                     tdd=bc["feat/tdd-spec-merge"], c346=bc["346Claude-integration"], swarm06=bc["IB-Lea/swarm-pr06-safe-discovery"])
            v["excl"] = v["total"] - v["auto"] - v["promo"] - v["maint"]
            v["other_base"] = v["total"] - sum(v[k] for k in BASE_KEYS[repo])
            v["other_than_default"] = v["total"] - bc[cp.DEFAULT_BRANCH[repo]]
            vals[(repo, m)] = v

    def cells_of(line):
        return [c.strip().strip("*") for c in line.strip().strip("|").split("|")]

    checked, bad, kind, annual = collections.Counter(), collections.Counter(), None, collections.Counter()
    for line in lines:
        if line.startswith("| Month |"):
            head = [c.strip().lower() for c in cells_of(line)]
            kind = ("headline" if head[1:3] == ["ironclaude merged prs", "coder merged prs"] else
                    "concentration" if "automated" in head else
                    "base" if "merged into a base other than the default" in head else None)
            continue
        cells = cells_of(line)
        if kind is None or not cells or not (cells[0] in cp.MONTHS or (kind == "base" and cells[0] == "2026")):
            continue
        m = cells[0]
        if kind == "headline":
            ic, co = vals[("IronClaude", m)]["total"], vals[("Coder", m)]["total"]
            ok = cells[1:4] == [str(ic), str(co), str(ic + co)]
        elif kind == "concentration":
            ok = any(cells[1:] == [str(vals[(r, m)][k]) for k in order] for r, order in CONC_KEYS.items())
        else:
            ms = cp.MONTHS if m == "2026" else [m]  # the "2026" row is the sum of the twelve month rows

            def base_row(r, ks):
                keys = [*ks, "other_base", "other_than_default"]
                return [str(sum(vals[(r, x)]["total"] for x in ms))] + [str(sum(vals[(r, x)][k] for x in ms)) for k in keys]

            hits = [r for r, ks in BASE_KEYS.items() if cells[1:] == base_row(r, ks)]
            ok = bool(hits)
            if m == "2026":
                annual.update(hits)  # which repository each annual row matched
        checked[kind] += 1
        if not ok:
            bad[kind] += 1
            print(f"BAD {kind} {m}: {cells[1:]}")
    if not annual_ok(annual):  # a report that drops or repeats an annual row must not pass
        bad["base"] += 1
        print(f"BAD base 2026: expected one annual row per repository {list(BASE_KEYS)}, matched {dict(annual)}")
    print("rows checked:", dict(checked))
    print("mismatches:", dict(bad) or "none")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
