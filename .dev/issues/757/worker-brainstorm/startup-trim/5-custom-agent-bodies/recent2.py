import json
D='../scripts/'
rows=[json.loads(l) for l in open(D+'s8-all.jsonl')]
use=[r for r in rows if r.get('s0') and r.get('parts')]
def cost(r): return r['fresh']+1.25*r['cwrite']+0.1*r['cread']+0.1*r['s0']*(max(r.get('n_turns',1),1)-1)
S={'rf-qa','rf-qa-qualitative','rf-analyst'}
for lab,cut in (('all','0'),('14d','2026-11-10'),('3d','2026-11-21')):
    sub=[r for r in use if r['ts']>=cut]; tot=sum(r['units'] for r in sub); sh=0;n=0
    for r in sub:
        if not r.get('sub'): continue
        try: at=json.load(open(r['file'][:-6]+'.meta.json')).get('agentType')
        except Exception: continue
        if at in S:
            ch=r['parts'].get('sysmsg:skills',0)
            if ch: sh+=cost(r)*min(ch/(2.72 if 'claude' in r.get('model','') else 4.4)/r['s0'],1); n+=1
    print(lab,n,round(100*sh/tot,3))
