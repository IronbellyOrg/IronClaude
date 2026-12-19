import json,collections,statistics as st
D='/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/'
rows=[json.loads(l) for l in open(D+'s8-all.jsonl')]
use=[r for r in rows if r.get('s0') and r.get('parts')]
tot=sum(r['units'] for r in use)
T={'confidence-calibrator','reflect-reviewer','evidence-validator','troubleshoot-analyst'}
sh=0;n=0;tk=[]
for r in use:
    if not r.get('sub'): continue
    try: at=json.load(open(r['file'][:-6]+'.meta.json')).get('agentType','?')
    except Exception: continue
    if at not in T: continue
    ch=r['parts'].get('instr:files',0)
    ratio=2.72 if 'claude' in r.get('model','') else 4.4
    t=ch/ratio; c=r['fresh']+1.25*r['cwrite']+0.1*r['cread']+0.1*r['s0']*(max(r.get('n_turns',1),1)-1)
    sh+=c*min(t/r['s0'],1); n+=1; tk.append(t)
print(n,int(st.median(tk)),round(100*sh/tot,3))
