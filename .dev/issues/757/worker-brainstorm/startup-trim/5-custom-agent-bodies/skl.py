import json,statistics as st
D='/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/'
rows=[json.loads(l) for l in open(D+'s8-all.jsonl')]
use=[r for r in rows if r.get('s0') and r.get('parts')]
tot=sum(r['units'] for r in use)
T={'rf-qa','rf-qa-qualitative','rf-analyst','rf-assembler','rf-team-lead','rf-task-executor','rf-task-builder','rf-task-researcher'}
sh=0;n=0;tk=[]
for r in use:
    if not r.get('sub'): continue
    try: at=json.load(open(r['file'][:-6]+'.meta.json')).get('agentType','?')
    except Exception: continue
    if at not in T: continue
    ch=r['parts'].get('sysmsg:skills',0)
    if not ch: continue
    ratio=2.72 if 'claude' in r.get('model','') else 4.4
    t=ch/ratio; c=r['fresh']+1.25*r['cwrite']+0.1*r['cread']+0.1*r['s0']*(max(r.get('n_turns',1),1)-1)
    sh+=c*min(t/r['s0'],1); n+=1; tk.append(t)
print('rf-* sessions with skills listing',n,'median tokens',int(st.median(tk)),'bill share %',round(100*sh/tot,3))
