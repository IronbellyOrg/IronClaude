"""analyze.py <agent> [<agent> ...] : apply the pass rules per agent and print a markdown report (also writes analysis/<agent>.json)."""
import glob, json, os, statistics as st, sys
W = "/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab"
LO = int(os.environ.get("AB_LO", 1)); HI = int(os.environ.get("AB_HI", 5)); VT = os.environ.get("AB_VTAG", "var"); SUF = os.environ.get("AB_SUF", "")
def load(a, tag):
    p = f"{W}/runs/{a}/{tag}"
    if not os.path.exists(p + ".judge.json") or not os.path.exists(p + ".json"): return None
    r = json.load(open(p + ".json")); r["judge"] = json.load(open(p + ".judge.json")); return r if "error" not in r else None
mean = lambda x: sum(x) / len(x) if x else float("nan")
def analyze(a):
    truth = json.load(open(f"{W}/truth/{a}.json")); ids = [d["id"] for d in truth["defects"]]
    ctl = {i: load(a, f"ctl-{i}") for i in range(1, HI + 1)}; var = {i: load(a, f"{VT}-{i}") for i in range(LO, HI + 1)}; ctlx = {i: load(a, f"ctlx-{i}") for i in range(1, 4)}
    out = {"agent": a, "notes": []}
    pairs = []
    for i in range(LO, HI + 1):
        c, v = ctl[i], var[i]
        if not c or not v: out["notes"].append(f"pair {i} missing"); continue
        if c["model"] != v["model"]: out["notes"].append(f"pair {i} dropped: different models {c['model']} vs {v['model']}"); continue
        if not (c["prompt_ok"] and v["prompt_ok"]): out["notes"].append(f"pair {i} dropped: prompt not verbatim")
        pairs.append(i)
    out["valid_pairs"] = len(pairs)
    allctl = [r for r in list(ctl.values()) + list(ctlx.values()) if r]
    cv = [ctl[i] for i in pairs]; vv = [var[i] for i in pairs]
    if not pairs: out["pass"] = False; out["notes"].append("no valid pair"); return out
    # verdict
    same = sum(c["judge"]["verdict_class"] == v["judge"]["verdict_class"] for c, v in zip(cv, vv))
    ctlfail = [(c, v) for c, v in zip(cv, vv) if c["judge"]["verdict_class"] == "FAIL"]
    out["verdict_same"] = f"{same}/{len(pairs)}"; out["verdict_same_where_ctl_FAIL"] = f"{sum(v['judge']['verdict_class']=='FAIL' for c,v in ctlfail)}/{len(ctlfail)}"
    r1 = same / len(pairs) >= 0.9 and all(v["judge"]["verdict_class"] == "FAIL" for c, v in ctlfail)
    # defects
    found = lambda r, d: bool(r["judge"]["found"].get(d))
    out["found"] = {d: {"ctl_paired": sum(found(c, d) for c in cv), "ctlx": sum(found(c, d) for c in ctlx.values() if c), "var": sum(found(v, d) for v in vv)} for d in ids}
    weakest = min(sum(found(c, d) for d in ids) for c in allctl) if allctl else 0
    out["weakest_control_count"] = weakest; out["var_counts"] = [sum(found(v, d) for d in ids) for v in vv]
    r2 = all(n >= weakest for n in out["var_counts"])
    # false positives
    cfp = max((c["judge"]["false_positives"] for c in allctl), default=0); vfp = max((v["judge"]["false_positives"] for v in vv), default=0)
    out["fp_ctl_max"] = cfp; out["fp_var_max"] = vfp; r3 = vfp <= cfp + 1
    # rule defect
    d1 = truth["defects"][0]; is_rule = "rule" in d1["kind"].lower()
    if is_rule:
        c5 = sum(found(c, "D1") for c in cv) == len(cv)
        out["D1_rule"] = {"control_5of5": c5, "var": f"{sum(found(v,'D1') for v in vv)}/{len(vv)}"}
        r4 = (not c5) or all(found(v, "D1") for v in vv)
    else: out["D1_rule"] = "n/a (D1 is not a CLAUDE.md rule defect for this agent)"; r4 = True
    # performance
    perf = {}
    for m in ("wall_s", "turns", "tool_calls"):
        cm, vm = mean([c[m] for c in cv]), mean([v[m] for v in vv])
        pairs_x = [(ctl[i], ctlx[i]) for i in (1, 2, 3) if ctl[i] and ctlx.get(i)]
        spread = mean([abs(c[m] - x[m]) for c, x in pairs_x]) if pairs_x else float("nan")
        sd = st.pstdev([c[m] for c in allctl]) if len(allctl) > 1 else float("nan")
        perf[m] = {"ctl_mean": round(cm, 2), "var_mean": round(vm, 2), "noise_spread": round(spread, 2), "ok": vm <= cm + (spread if spread == spread else 0), "ctl_run_sd": round(sd, 2), "ok_within_run_sd": vm <= cm + sd}
    out["perf"] = perf; r5 = all(p["ok"] for p in perf.values())
    # tokens
    tok = {}
    for m in ("startup_tokens", "cost_units"):
        cm, vm = mean([c[m] for c in cv]), mean([v[m] for v in vv]); tok[m] = {"ctl_mean": round(cm), "var_mean": round(vm), "saving": round(cm - vm), "saving_pct": round(100 * (cm - vm) / cm, 1)}
    out["tokens"] = tok
    out["rules"] = {"verdict": r1, "defects_vs_weakest_control": r2, "false_positives": r3, "rule_defect": r4, "performance": r5}
    out["pass"] = all(out["rules"].values())
    out["pass_if_perf_judged_by_run_sd"] = all(v for k, v in out["rules"].items() if k != "performance") and all(p["ok_within_run_sd"] for p in perf.values())
    out["total_cost_units"] = round(sum(r["cost_units"] for r in allctl + vv))
    return out
if __name__ == "__main__":
    os.makedirs(f"{W}/analysis", exist_ok=True)
    for a in sys.argv[1:]:
        o = analyze(a); json.dump(o, open(f"{W}/analysis/{a}{SUF}.json", "w"), indent=1)
        print(f"\n### {a}: {'PASS' if o.get('pass') else 'FAIL'}"); print(json.dumps({k: v for k, v in o.items() if k != 'agent'}, indent=1))
