import json,collections
D='/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/'
rows=[json.loads(l) for l in open(D+'s8-all.jsonl')]
use=[r for r in rows if r.get('s0') and r.get('parts')]
tot=sum(r['units'] for r in use)
BUILTIN={'general-purpose','Explore','Plan','fork','claude-code-guide','statusline-setup','claude'}
sh=0;n=0;byt=collections.Counter();tk=0
for r in use:
    if not r.get('sub'): continue
    try: at=json.load(open(r['file'][:-6]+'.meta.json')).get('agentType','?')
    except Exception: continue
    if at in BUILTIN: continue
    t=r.get('tools') or {}
    a=sum(v for k,v in t.items() if k.startswith('Artifact'))
    if not a: continue
    ratio=2.72 if 'claude' in r.get('model','') else 4.4
    tkn=a/ratio; c=r['fresh']+1.25*r['cwrite']+0.1*r['cread']+0.1*r['s0']*(max(r.get('n_turns',1),1)-1)
    sh+=c*min(tkn/r['s0'],1); n+=1; byt[at]+=1; tk+=tkn
print('custom sessions with Artifact tools',n,'mean tokens',int(tk/n),'bill share %',round(100*sh/tot,3))
print(byt.most_common(8))
