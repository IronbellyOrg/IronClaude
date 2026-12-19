"""budget.py : total cost units so far = subagent units (collect.py) + main-session units (from main transcript usage) ; judge costs listed in USD."""
import glob, json, os, sys, collections
W = "/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab"
tot = collections.defaultdict(lambda: [0, 0, 0.0, 0])
for p in glob.glob(f"{W}/runs/*/*.json"):
    if p.endswith(".judge.json"): continue
    r = json.load(open(p)); a = r["agent"]
    if "cost_units" not in r: continue
    raw = json.load(open(f"{W}/raw/{a}/{r['tag']}.json")); u = raw["usage"]
    main = u["input_tokens"] + 1.25 * u["cache_creation_input_tokens"] + 0.1 * u["cache_read_input_tokens"] + 5 * u["output_tokens"]
    # raw usage is the sum over the main session's own requests only (subagent usage is in the subagent transcript)
    j = json.load(open(p.replace(".json", ".judge.json"))) if os.path.exists(p.replace(".json", ".judge.json")) else {}
    t = tot[a]; t[0] += r["cost_units"]; t[1] += main; t[2] += j.get("judge_cost_usd") or 0; t[3] += 1
S = 0; N = 0
for a, t in sorted(tot.items()):
    print(f"{a:26s} runs={t[3]:3d} subagent_units={t[0]:>9,.0f} main_units={t[1]:>9,.0f} judge_usd={t[2]:.2f}"); S += t[0] + t[1]; N += t[3]
print(f"TOTAL runs={N} units={S:,.0f}  per run={S/max(N,1):,.0f}")
