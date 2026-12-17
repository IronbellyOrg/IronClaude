import json,collections
c=collections.defaultdict(lambda:[0,0,0])
for l in open('scripts/s8-all.jsonl'):
    d=json.loads(l)
    if not d.get('sub'): continue
    inf=d.get('instr_files',{}); p=any(k.endswith('BASH_INSPECTION_POLICY.md') for k in inf)
    hk=any(k.startswith('hook:SubagentStart') for k in d.get('parts',{}))
    r=c[d.get('agentType')]; r[0]+=1; r[1]+=p; r[2]+=hk
print('agentType n with_import with_hook')
for k,v in sorted(c.items(),key=lambda x:-x[1][0])[:14]: print(k,*v)
print('types with hook and import missing:')
for k,v in c.items():
    if v[2]>v[1]: print(' ',k,'n',v[0],'import',v[1],'hook',v[2])
