import glob, json, re, sys
W = "/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab"
pat = {"rules": r"vr-\d+$", "rf": r"(ctl|var)-(6|7|8|9|10|11|12|13|14|15)$"}[sys.argv[1]]
agents = sys.argv[2:]
tot = [0, 0, 0.0, 0]
for a in agents:
    for p in glob.glob(f"{W}/runs/{a}/*.json"):
        if p.endswith(".judge.json"): continue
        r = json.load(open(p))
        if not re.search(pat, r["tag"]) or "cost_units" not in r: continue
        u = json.load(open(f"{W}/raw/{a}/{r['tag']}.json"))["usage"]
        main = u["input_tokens"] + 1.25 * u["cache_creation_input_tokens"] + 0.1 * u["cache_read_input_tokens"] + 5 * u["output_tokens"]
        j = json.load(open(p.replace(".json", ".judge.json")))
        tot[0] += r["cost_units"]; tot[1] += main; tot[2] += j.get("judge_cost_usd") or 0; tot[3] += 1
print(sys.argv[1], f"runs={tot[3]} subagent={tot[0]:,.0f} main={tot[1]:,.0f} total={tot[0]+tot[1]:,.0f} judge_usd={tot[2]:.2f}")
