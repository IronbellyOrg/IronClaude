import json, os, statistics as st, collections
S='/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/s8-all.jsonl'
rows=[json.loads(l) for l in open(S)]
by=collections.defaultdict(list); k=0
for r in rows:
    if not r.get('sub') or not r.get('s0'): continue
    f=r['file']; meta=f[:-6]+'.meta.json'
    try: m=json.load(open(meta))
    except Exception: continue
    at=m.get('agentType','?')
    p=r.get('parts',{})
    body=None
    for key in p:
        if 'agent' in key and 'body' in key: body=p[key]
    by[at].append((r['s0'],r.get('model',''),p.get('system_prompt',0),r['ts'],body,m.get('isBuiltIn'),'Artifact' in r.get('tools',{})))
out=[]
for at,v in by.items():
    s0=[x[0] for x in v]; sp=[x[2] for x in v]
    out.append((at,len(v),int(st.mean(s0)),int(st.median(s0)),int(st.median(sp)),sum(x[6] for x in v), sum(1 for x in v if 'claude' in x[1]), sum(x[0] for x in v)))
out.sort(key=lambda x:-x[1])
print('agentType sessions meanS0 medS0 medSysPromptChars withArtifact claudeModel sumS0')
for o in out[:45]: print(*o)
print('total sub',sum(o[1] for o in out))
print('--by total startup tokens')
for o in sorted(out,key=lambda x:-x[7])[:12]: print(o[0],o[1],o[7])
ks=[k for k in rows[0]['parts'].keys()]
print(ks)
