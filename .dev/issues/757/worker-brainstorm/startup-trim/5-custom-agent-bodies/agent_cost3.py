import json, statistics as st, collections
D='/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/'
rows=[json.loads(l) for l in open(D+'s8-all.jsonl')]
use=[r for r in rows if r.get('s0') and r.get('parts')]
tot=sum(r['units'] for r in use); print('sessions',len(use),'total units M',round(tot/1e6,1))
H=1300
BUILTIN={'general-purpose','Explore','Plan','fork','claude-code-guide','statusline-setup','claude'}
FAM={'rf-qa':'rf-qa','rf-qa-qualitative':'rf-qa-qualitative'}
agg=collections.defaultdict(lambda: dict(n=0,bt=[],cost=0.0,sess=0,turns=[],recent=0))
for r in use:
    if not r.get('sub'): continue
    try: m=json.load(open(r['file'][:-6]+'.meta.json'))
    except Exception: continue
    at=m.get('agentType','?')
    if at in BUILTIN: continue
    sp=r['parts'].get('system_prompt',0)
    if sp<=1300: continue
    bt=(sp-H)/(2.72 if 'claude' in r.get('model','') else 4.4)
    turns=max(r.get('n_turns',1),1)
    startup=r['fresh']+1.25*r['cwrite']+0.1*r['cread']+0.1*r['s0']*(turns-1)
    c=startup*min(bt/r['s0'],1)
    a=agg[at]; a['n']+=1; a['bt'].append(bt); a['cost']+=c; a['turns'].append(turns)
    if r['ts']>='2026-11-21': a['recent']+=1
rowsout=sorted(agg.items(), key=lambda kv:-kv[1]['cost'])
print('type n medBodyTok meanBodyTok medTurns share% recent')
S=0;N=0
for at,a in rowsout:
    S+=a['cost']; N+=a['n']
for at,a in rowsout[:14]:
    print(at,a['n'],int(st.median(a['bt'])),int(st.mean(a['bt'])),st.median(a['turns']),round(100*a['cost']/tot,3),a['recent'])
print('ALL custom share %',round(100*S/tot,3),'n',N)
big=('rf-qa','rf-qa-qualitative','rf-analyst','rf-task-researcher','rf-task-builder','rf-assembler','rf-team-lead','rf-task-executor')
print('rf-* family share %',round(100*sum(a['cost'] for k,a in agg.items() if k in big)/tot,3), 'n',sum(a['n'] for k,a in agg.items() if k in big))
print('reflect/calib/evidence/troubleshoot share %',round(100*sum(agg[k]['cost'] for k in ('reflect-reviewer','confidence-calibrator','evidence-validator','troubleshoot-analyst') if k in agg)/tot,3))
