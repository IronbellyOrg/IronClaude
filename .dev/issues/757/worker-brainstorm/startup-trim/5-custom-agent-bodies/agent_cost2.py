import json, statistics as st, collections, datetime
D='/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/scripts/'
rows=[json.loads(l) for l in open(D+'s8-all.jsonl')]
tot_units=sum(r.get('units',0) for r in rows if r.get('s0'))
print('total units',tot_units/1e6,'M')
H=1300
agg=collections.defaultdict(lambda: dict(n=0,body_tok=[],units=0,bodyunits=0,recent=0,turns=[],art=0,body_chars=[]))
recent_cut='2026-11-21'
CUSTOM_BUILTIN={'general-purpose','Explore','Plan','fork','claude-code-guide','statusline-setup','claude'}
for r in rows:
    if not r.get('sub') or not r.get('s0'): continue
    try: m=json.load(open(r['file'][:-6]+'.meta.json'))
    except Exception: continue
    at=m.get('agentType','?')
    if at in CUSTOM_BUILTIN: continue
    sp=r.get('parts',{}).get('system_prompt',0)
    if sp<=0: continue
    bc=max(sp-H,0)
    ratio=2.72 if 'claude' in r.get('model','') else 4.4
    bt=bc/ratio
    # fraction of start-up tokens: use chars share via s0 tokens: bt/s0
    frac=min(bt/r['s0'],1)
    a=agg[at]; a['n']+=1; a['body_tok'].append(bt); a['units']+=r.get('units',0); a['bodyunits']+=r.get('units',0)*frac
    a['turns'].append(r.get('n_turns',0)); a['body_chars'].append(bc)
    a['art']+= 'Artifact' in (r.get('tools') or {})
    if r['ts']>=recent_cut: a['recent']+=1
print('type n medBodyChars medBodyTok meanBodyTok medTurns billShare% recent3d withArtifact')
tb=0;rowsout=[]
for at,a in agg.items():
    rowsout.append((at,a['n'],int(st.median(a['body_chars'])),int(st.median(a['body_tok'])),int(st.mean(a['body_tok'])),st.median(a['turns']),100*a['bodyunits']/tot_units,a['recent'],a['art']))
rowsout.sort(key=lambda x:-x[6])
for o in rowsout[:22]: print(o[0],o[1],o[2],o[3],o[4],o[5],round(o[6],3),o[7],o[8])
print('sum custom share %',sum(o[6] for o in rowsout),'n',sum(o[1] for o in rowsout))
