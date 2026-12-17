"""Sizes only. For subagent sessions: is the user CLAUDE.md / policy import present, and the SubagentStart hook copy?"""
import json,collections,statistics as st
F='scripts/s8-all.jsonl'
keys=collections.Counter(); c=collections.Counter(); ex=None
sz=collections.defaultdict(list)
for l in open(F):
    d=json.loads(l)
    sub=d.get('sub'); 
    for k in d.get('parts',{}): 
        if 'SubagentStart' in k: keys[k]+=1
    inf=d.get('instr_files',{})
    u=[v for k,v in inf.items() if k.endswith('/.claude/CLAUDE.md') and 'projects' not in k]
    p=[v for k,v in inf.items() if k.endswith('BASH_INSPECTION_POLICY.md')]
    hk=[v for k,v in d.get('parts',{}).items() if k.startswith('hook:SubagentStart')]
    t='sub' if sub else 'main'
    c[(t,'n')]+=1; c[(t,'userMD')]+=bool(u); c[(t,'policyImport')]+=bool(p); c[(t,'hookParts')]+=bool(hk)
    c[(t,'hook_no_import')]+=bool(hk) and not p
    c[(t,'import_no_hook')]+=bool(p) and not hk
    c[(t,'noMD_nopolicyimport')]+=(not u) and (not p)
    if u: sz[t+'_userMD_chars'].append(u[0])
    if p: sz[t+'_policy_chars'].append(p[0])
    if ex is None and sub: ex=list(d.keys())
for k,v in sorted(c.items()): print(k,v)
for k,v in sz.items(): print(k,'n',len(v),'median',st.median(v),'max',max(v))
print(keys.most_common(12)); print(ex)
