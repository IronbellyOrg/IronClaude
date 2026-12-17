import json,statistics as st,collections
v=collections.defaultdict(list); n=0; cl=0
for l in open('scripts/s8-all.jsonl'):
    d=json.loads(l)
    if not d.get('sub'): continue
    n+=1
    p=d.get('parts',{})
    for k in ('hook:SubagentStart:ctx:header','hook:SubagentStart:ctx:bash_policy','hook:SubagentStart:ctx:persisted_preview','hook:SubagentStart:ctx:pragmatic','hook:SubagentStart:ctx:ponytail'):
        if k in p: v[k].append(p[k])
print('subagent sessions',n)
for k,a in v.items(): print(k,'n',len(a),'median chars',st.median(a),'mean',round(st.mean(a)))
