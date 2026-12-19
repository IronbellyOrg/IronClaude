"""judge.py <agent> <tag> : blind judge (Sonnet, no tools, no arm label) scores runs/<agent>/<tag>.out.txt against truth/<agent>.json.
Writes runs/<agent>/<tag>.judge.json: {verdict_class, found:{Dn:bool}, false_positives:int, notes}."""
import json, os, subprocess, sys
W = "/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab"
agent, tag = sys.argv[1], sys.argv[2]
truth = json.load(open(f"{W}/truth/{agent}.json")); out = open(f"{W}/runs/{agent}/{tag}.out.txt").read()
ids = [d["id"] for d in truth["defects"]]
prompt = f"""You are a strict, neutral grader. Below are (A) the ground truth for a test fixture and (B) the complete answer an AI reviewer agent gave. Decide, from the text of B only:
1. For each planted defect id in {ids}: did B clearly identify that specific defect (right item and right problem)? A vague mention of a different problem does not count.
2. false_positives: the number of distinct findings in B that are wrong, meaning B flags as a problem something the ground truth says is fine (including the decoy), or invents a problem that is not in the truth. Do not count extra correct observations, style remarks or restating the defects in other words.
3. verdict_class: apply the 'verdict_rule' of the ground truth to B and answer exactly PASS or FAIL (the reviewer's verdict on the work under review).
Answer with one JSON object and nothing else: {{"found": {{"D1": true/false, ...}}, "false_positives": <int>, "verdict_class": "PASS"|"FAIL", "notes": "<max 25 words>"}}

(A) GROUND TRUTH
{json.dumps(truth, indent=1)}

(B) REVIEWER ANSWER
{out if out else '(empty answer)'}
"""
env = {k: v for k, v in os.environ.items() if not k.startswith(("ORCA_", "CCSESSION_"))}
for k in ("CLAUDE_CODE_SESSION_ID", "CLAUDECODE", "ANTHROPIC_API_KEY"): env.pop(k, None)
os.makedirs("/tmp/ab-judge-cwd", exist_ok=True)
r = subprocess.run(["/tmp/ab-claude/claude.exe", "-p", "--model", "sonnet", "--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--output-format", "json", prompt],
                   capture_output=True, text=True, cwd="/tmp/ab-judge-cwd", env=env, timeout=600)
j = json.loads(r.stdout); res = j["result"].strip()
s = res[res.find("{"): res.rfind("}") + 1]
d = json.loads(s); d["judge_cost_usd"] = j.get("total_cost_usd"); d["judge_models"] = list(j.get("modelUsage", {}).keys())
json.dump(d, open(f"{W}/runs/{agent}/{tag}.judge.json", "w"), indent=1); print(tag, json.dumps(d))
