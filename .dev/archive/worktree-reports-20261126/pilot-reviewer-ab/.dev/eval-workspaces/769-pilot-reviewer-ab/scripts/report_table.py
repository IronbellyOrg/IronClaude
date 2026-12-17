"""report_table.py : one markdown table over all analysed agents (reads analysis/*.json)."""
import glob, json, os
W = "/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab"
T1 = ["confidence-calibrator", "implement-retry-adviser", "audit-scanner", "audit-validator", "audit-analyzer", "audit-comparator"]
T2 = ["evidence-validator", "reflect-reviewer", "troubleshoot-analyst", "reuse-auditor"]
RF = ["rf-qa", "rf-qa-qualitative", "rf-analyst"]
ok = lambda b: "ok" if b else "FAIL"
print("| Agent (change) | Result | verdict | defects | false pos. | rule defect D1 (ctl / var) | perf | start-up tokens ctl -> var | cost units ctl -> var |")
print("|---|---|---|---|---|---|---|---|---|")
for grp, names, ch in (("Tier 1", T1, "omitClaudeMd"), ("Tier 2", T2, "omitClaudeMd"), ("rf", RF, "no Skill")):
    for a in names:
        o = json.load(open(f"{W}/analysis/{a}.json")); r = o["rules"]; t = o["tokens"]
        d1 = o["D1_rule"]; d1s = "n/a" if isinstance(d1, str) else f"{o['found']['D1']['ctl_paired']}/5 / {d1['var']}"
        pf = o["perf"]; pfs = ", ".join(f"{m.replace('_s','').replace('tool_calls','calls')} {p['ctl_mean']}->{p['var_mean']}" for m, p in pf.items())
        print(f"| {a} ({ch}, {grp}) | **{'PASS' if o['pass'] else 'FAIL'}** | {ok(r['verdict'])} ({o['verdict_same']}) | {ok(r['defects_vs_weakest_control'])} (var found {o['var_counts']} vs weakest ctl {o['weakest_control_count']}) | {ok(r['false_positives'])} (max ctl {o['fp_ctl_max']}, var {o['fp_var_max']}) | {d1s} {ok(r['rule_defect'])} | {ok(r['performance'])}: {pfs} | {t['startup_tokens']['ctl_mean']:,} -> {t['startup_tokens']['var_mean']:,} (-{t['startup_tokens']['saving']:,}) | {t['cost_units']['ctl_mean']:,} -> {t['cost_units']['var_mean']:,} ({'-' if t['cost_units']['saving']>=0 else '+'}{abs(t['cost_units']['saving_pct'])}%) |")
