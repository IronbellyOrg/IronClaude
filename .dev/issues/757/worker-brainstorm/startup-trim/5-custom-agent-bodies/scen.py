import json, statistics as st, collections
D='/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/'
rows=[json.loads(l) for l in open(D+'s8-all.jsonl')]
use=[r for r in rows if r.get('s0') and r.get('parts')]
tot=sum(r['units'] for r in use)
fleet_n=len(use)
def sess():
    for r in use:
        if not r.get('sub'): continue
        try: at=json.load(open(r['file'][:-6]+'.meta.json')).get('agentType','?')
        except Exception: continue
        yield at,r
data=[(at,r) for at,r in sess()]
def cost(r):
    t=max(r.get('n_turns',1),1)
    return r['fresh']+1.25*r['cwrite']+0.1*r['cread']+0.1*r['s0']*(t-1)
def scen(name,types,chars_by_type):
    share=0;n=0;toks=[];nrec=0
    for at,r in data:
        if at not in types: continue
        ch=chars_by_type[at]
        ratio=2.72 if 'claude' in r.get('model','') else 4.4
        tk=ch/ratio
        share+=cost(r)*min(tk/r['s0'],1); n+=1; toks.append(tk)
        nrec+= r['ts']>='2026-11-21'
    print(f"{name}: sessions={n} (recent3d {nrec}) mean saved tokens/session={int(st.mean(toks)) if toks else 0} fleet-mean={int(sum(toks)/fleet_n)} bill share={100*share/tot:.3f}%")
mem=['rf-qa','rf-qa-qualitative','rf-analyst','rf-assembler','rf-team-lead','rf-task-executor']
for lab,c in (('low',9000),('mid',13100)):
    scen('B memory:project off '+lab,mem,{k:c for k in mem})
orch={'rf-qa':13000,'rf-qa-qualitative':12800,'rf-analyst':13400}
for lab,f in (('low',.5),('mid',1.0)):
    scen('C orchestrator section out '+lab,list(orch),{k:int(v*f) for k,v in orch.items()})
ph={'rf-qa-qualitative':55000,'rf-qa':20000}
for lab,f in (('low',.5),('mid',1.0)):
    scen('D phase split '+lab,list(ph),{k:int(v*f) for k,v in ph.items()})
