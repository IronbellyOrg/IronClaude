import json, sys
W = "/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab"
for a in sys.argv[1:]:
    o = json.load(open(f"{W}/analysis/{a}.json"))
    print(f"\n== {a}: {'PASS' if o['pass'] else 'FAIL'} (perf by run-sd alone: {'PASS' if o.get('pass_if_perf_judged_by_run_sd') else 'FAIL'}) valid_pairs={o['valid_pairs']} notes={o['notes']}")
    print(" rules:", {k: ('ok' if v else 'FAIL') for k, v in o["rules"].items()})
    print(" verdict same:", o["verdict_same"], "| where ctl FAIL:", o["verdict_same_where_ctl_FAIL"], "| FP ctl max/var max:", o["fp_ctl_max"], o["fp_var_max"], "| weakest ctl count:", o["weakest_control_count"], "var counts:", o["var_counts"])
    print(" found (ctl paired5 / ctlx3 / var5):", {d: f"{v['ctl_paired']}/{v['ctlx']}/{v['var']}" for d, v in o["found"].items()}, "| D1 rule:", o["D1_rule"])
    print(" perf:", {m: f"ctl {p['ctl_mean']} var {p['var_mean']} spread {p['noise_spread']} sd {p['ctl_run_sd']} {'ok' if p['ok'] else 'WORSE'}" for m, p in o["perf"].items()})
    print(" tokens:", {m: f"{p['ctl_mean']}->{p['var_mean']} (-{p['saving']}, {p['saving_pct']}%)" for m, p in o["tokens"].items()})
