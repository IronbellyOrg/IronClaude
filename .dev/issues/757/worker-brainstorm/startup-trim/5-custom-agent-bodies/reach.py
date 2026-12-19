import json,glob,os,re,collections
D='../scripts/'
names=set()
for f in glob.glob('/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/*.md'):
    p=open(f).read().split('---')
    if len(p)<3: continue
    t=p[1]
    if not re.search(r'^tools:',t,re.M): names.add(os.path.basename(f)[:-3])
c=collections.Counter(); other=collections.Counter()
for l in open(D+'s8-all.jsonl'):
    r=json.loads(l)
    if not (r.get('sub') and r.get('s0') and r.get('parts')): continue
    if not any(k.startswith('Artifact') for k in (r.get('tools') or {})): continue
    try: at=json.load(open(r['file'][:-6]+'.meta.json')).get('agentType')
    except Exception: continue
    if at in ('general-purpose','Explore','Plan','fork','claude'): continue
    (c if at in names else other)[at]+=1
print('repo no-tools agents',len(names),'sessions with Artifact:',sum(c.values()))
print('other custom types:',sum(other.values()),other.most_common(6), 'distinct',len(other))
