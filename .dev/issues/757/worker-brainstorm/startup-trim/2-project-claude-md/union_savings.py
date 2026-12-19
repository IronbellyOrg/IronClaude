"""Union saving of the whole start-up trim plan, without double counting.

Reads only sizes (s5-all.jsonl, s8-all.jsonl, s7-calibration-all.json); never message text.
Run:  uv run python union_savings.py > union-output.md
Method: per session, a state of removable character blocks; each lever removes only blocks the
session still carries; chars -> tokens with the per-model chars-per-token median; tokens -> cost
with the breakdown weights: first turn (fresh + 1.25 cache write + 0.1 cache read)/s0 per token,
plus 0.1 per token for each later turn. Share of bill = saved cost / sum of all sessions' units.
"""
import json
import statistics as st
from collections import defaultdict
from pathlib import Path

D = Path("/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts")
cal = json.load(open(D / "s7-calibration-all.json"))
s5 = {}
for l in open(D / "s5-all.jsonl"):
    r = json.loads(l)
    s5[r["file"]] = r
rows = []
for l in open(D / "s8-all.jsonl"):
    r = json.loads(l)
    a = s5.get(r["file"], {})
    r["agentType"] = a.get("agentType")
    rows.append(r)


def usable(r):
    return r.get("s0") and r.get("units") and not r.get("missing_blobs") and r.get("parts")


rows = [r for r in rows if usable(r)]
TOTAL = sum(r["units"] for r in rows)


def cpt(model):
    c = cal.get(model)
    if c:
        return c["chars_per_token_overall_median"]
    return 2.72 if "claude" in (model or "") else 4.4


# ---- agent lists -------------------------------------------------------------------------
NO_TOOLS20 = {"backend-architect", "business-panel-experts", "debate-orchestrator", "devops-architect",
              "frontend-architect", "learning-guide", "merge-executor", "performance-engineer", "pm-agent",
              "python-expert", "quality-engineer", "refactoring-expert", "repo-index", "requirements-analyst",
              "root-cause-analyst", "security-engineer", "self-review", "socratic-mentor", "system-architect",
              "technical-writer"}
SKILL_OUT = NO_TOOLS20 - {"debate-orchestrator", "merge-executor", "quality-engineer"}
RF6 = {"rf-qa", "rf-qa-qualitative", "rf-analyst", "rf-assembler", "rf-team-lead", "rf-task-executor"}
MEMBLOCK = 13095  # chars, measured by rank 5 in one transcript (UNVERIFIED for others)
TIER1 = {"confidence-calibrator", "implement-retry-adviser", "audit-scanner", "audit-validator",
         "audit-analyzer", "audit-comparator"}
TIER2 = {"evidence-validator", "reflect-reviewer", "troubleshoot-analyst", "reuse-auditor"}
RF_NARROW = {"rf-qa", "rf-qa-qualitative", "rf-analyst"}
NARROW_TOOLS = ["Skill", "Agent", "TeamCreate", "TeamDelete", "EnterPlanMode", "ExitPlanMode"]
TRIO = ["Artifact", "ArtifactComments", "ArtifactData"]
STAGE12 = 9893 / 27339  # share of the project CLAUDE.md cut by rank 2 stages 1 and 2
CODEGRAPH_TRIM = 704  # chars, rank 4 option 3
CAP_FACTOR = 18000 / 30000  # listing after lowering the cap (UNVERIFIED model)


def is_ic(r):
    return "IronClaude" in r["project"]


def blocks(r):
    """Removable blocks in characters for one session."""
    inst = r.get("instr_files") or {}
    b = defaultdict(int)
    for p, c in inst.items():
        if p == "/home/coder/.claude/CLAUDE.md":
            b["user_md"] += c
        elif p.endswith("BASH_INSPECTION_POLICY.md"):
            b["policy_import"] += c
        elif p.endswith("MEMORY.md"):
            b["memory_idx"] += c
        elif p.endswith("CLAUDE.md") and "IronClaude" in p and not p.startswith("/home/coder/.claude/"):
            b["project_md"] += c
        else:
            b["other_instr"] += c
    parts = r["parts"]
    b["hook_policy"] = parts.get("hook:SubagentStart:ctx:bash_policy", 0)
    b["listing"] = parts.get("sysmsg:skills", 0)
    for t, c in (r.get("tools") or {}).items():
        b["tool:" + t] = c
    b["sys_prompt"] = parts.get("system_prompt", 0)
    return b


# ---- levers: each takes (row, blocks) and returns chars removed per block name -------------
def L1_memory(r, b):
    return {"sys_prompt": min(MEMBLOCK, b["sys_prompt"])} if r["agentType"] in RF6 else {}


def L2_artifact_files(r, b):
    return {"tool:" + t: b["tool:" + t] for t in TRIO if b.get("tool:" + t)} if r["agentType"] in NO_TOOLS20 else {}


def L3_skill_files(r, b):
    if r["agentType"] in SKILL_OUT:
        d = {}
        if b.get("tool:Skill"):
            d["tool:Skill"] = b["tool:Skill"]
            d["listing"] = b["listing"]
        return d
    return {}


def make_L4(exclude):
    def L4(r, b):
        if not r["sub"] or r["agentType"] in ("Explore", "Plan") or r["agentType"] in exclude:
            return {}
        if b["hook_policy"] and b["policy_import"]:
            return {"hook_policy": b["hook_policy"]}
        return {}
    return L4


def L5_project(r, b):
    return {"project_md": int(b["project_md"] * STAGE12)} if b["project_md"] else {}


def L6_cap(r, b):
    return {"listing": int(b["listing"] * (1 - CAP_FACTOR))} if b["listing"] and is_ic(r) else {}


def L6_cap_all(r, b):
    return {"listing": int(b["listing"] * (1 - CAP_FACTOR))} if b["listing"] else {}


def L7_codegraph(r, b):
    return {"user_md": min(CODEGRAPH_TRIM, b["user_md"])} if b["user_md"] else {}


def G1_artifact_switch(r, b):
    return {"tool:" + t: b["tool:" + t] for t in TRIO if b.get("tool:" + t)}


def make_G2(tiers):
    def G2(r, b):
        if r["agentType"] in tiers and r["sub"]:
            return {k: b[k] for k in ("user_md", "policy_import", "project_md", "other_instr") if b.get(k)}
        return {}
    return G2


def G3_narrow(r, b):
    if r["agentType"] in RF_NARROW:
        d = {"tool:" + t: b["tool:" + t] for t in NARROW_TOOLS if b.get("tool:" + t)}
        if b.get("tool:Skill"):
            d["listing"] = b["listing"]
        return d
    if r["agentType"] == "rf-task-researcher" and b.get("tool:Skill"):
        return {"tool:Skill": b["tool:Skill"], "listing": b["listing"]}
    return {}


def cost_per_token(r):
    w1 = (r["fresh"] + 1.25 * r["cwrite"] + 0.1 * r["cread"]) / r["s0"]
    return w1 + 0.1 * max(r["n_turns"] - 1, 0)


def run(levers, extra_state=None):
    """Apply levers in order. Returns per-lever dict: tokens, cost, sessions, per-session token list."""
    out = {name: {"tok": 0.0, "cost": 0.0, "n": 0, "per": []} for name, _ in levers}
    for r in rows:
        b = blocks(r)
        k = cpt(r.get("model"))
        cpp = cost_per_token(r)
        for name, fn in levers:
            rem = fn(r, b)
            chars = 0
            for blk, c in rem.items():
                c = min(c, b.get(blk, 0))
                if c <= 0:
                    continue
                b[blk] -= c
                chars += c
            # a block that is a tool also lives inside the 'listing' accounting; handled per block above
            if chars:
                tok = chars / k
                o = out[name]
                o["tok"] += tok
                o["cost"] += tok * cpp
                o["n"] += 1
                o["per"].append(tok)
    return out


def pct(v, p):
    if not v:
        return 0
    v = sorted(v)
    return v[min(len(v) - 1, int(p * (len(v) - 1)))]


def table(res, names=None):
    lines = ["| Lever | Sessions reached | Tokens per reached session p10 / median / p90 | Fleet mean tokens per session | Share of whole bill |",
             "|---|---|---|---|---|"]
    tot = 0
    totc = 0
    for name, o in res.items():
        if names and name not in names:
            continue
        per = o["per"]
        lines.append(f"| {name} | {o['n']:,} | {pct(per,.1):,.0f} / {pct(per,.5):,.0f} / {pct(per,.9):,.0f} | {o['tok']/len(rows):,.0f} | {100*o['cost']/TOTAL:.2f}% |")
        tot += o["tok"]
        totc += o["cost"]
    lines.append(f"| **Union (sum of the sequential increments)** | | | **{tot/len(rows):,.0f}** | **{100*totc/TOTAL:.2f}%** |")
    return "\n".join(lines), totc


SAFE = [("S2.2 memory block off, 6 rf agents", L1_memory),
        ("S2.3a Artifact trio off, 20 agent files", L2_artifact_files),
        ("S2.3b Skill + listing off, zero-call agents", L3_skill_files),
        ("S2.4 hook skips its policy copy (rank 4 opt 2)", make_L4(set())),
        ("Rank 2 stages 1+2 (project CLAUDE.md)", L5_project),
        ("Rank 3 cap pilot (IronClaude checkouts only)", L6_cap),
        ("Rank 4 opt 3 (codegraph paragraph)", L7_codegraph)]
GATED = [("G1 Artifact switch, user level", G1_artifact_switch),
         ("G2 omitClaudeMd tier 1", make_G2(TIER1)),
         ("G2 omitClaudeMd tier 2", make_G2(TIER2)),
         ("G3 rf allowlist narrowing", G3_narrow)]

print("# Raw output of union_savings.py\n")
print(f"Sessions used: {len(rows):,} (main {sum(1 for r in rows if not r['sub']):,}, subagent {sum(1 for r in rows if r['sub']):,}); total bill units {TOTAL/1e6:,.0f} million.\n")

# 1. standalone per lever (each applied alone to the baseline)
print("## Standalone (each lever alone on the baseline)\n")
alone = {}
for name, fn in SAFE + GATED + [("Cap pilot, all projects (sensitivity)", L6_cap_all)]:
    alone[name] = run([(name, fn)])[name]
print(table(alone)[0].replace("**Union (sum of the sequential increments)**", "**Sum of standalone (overcounts)**"))

# 2. safe union
print("\n## SAFE SET, sequential (no double counting)\n")
safe_res = run(SAFE)
t, safe_cost = table(safe_res)
print(t)

# 3. grand union: SAFE (hook skip excluded for omitClaudeMd agents) + GATED in order
print("\n## GATED SET, sequential on top of the SAFE SET (hook copy kept for omitClaudeMd agents)\n")
grand_levers = [(n, fn) for n, fn in SAFE if not n.startswith("S2.4")]
grand_levers.insert(3, ("S2.4 hook skips its policy copy (rank 4 opt 2)", make_L4(TIER1 | TIER2)))
grand = run(grand_levers + GATED)
t, grand_cost = table(grand)
print(t)
print(f"\nGATED increment over SAFE: {100*(grand_cost-safe_cost)/TOTAL:.2f}% of whole bill; SAFE {100*safe_cost/TOTAL:.2f}%; GRAND {100*grand_cost/TOTAL:.2f}%")

# 4. by session kind, for the grand union
print("\n## Reach and share by session kind (SAFE union and GRAND union)\n")
for label, lev in (("SAFE", SAFE), ("GRAND", grand_levers + GATED)):
    for kind, sel in (("main", lambda r: not r["sub"]), ("subagent", lambda r: r["sub"])):
        sub = [r for r in rows if sel(r)]
        cost = 0.0
        tok = 0.0
        for r in sub:
            b = blocks(r)
            k = cpt(r.get("model"))
            cpp = cost_per_token(r)
            for name, fn in lev:
                for blk, c in fn(r, b).items():
                    c = min(c, b.get(blk, 0))
                    if c > 0:
                        b[blk] -= c
                        cost += c / k * cpp
                        tok += c / k
        print(f"- {label} {kind}: {len(sub):,} sessions, mean {tok/len(sub):,.0f} tokens per session, {100*cost/TOTAL:.2f}% of whole bill")
