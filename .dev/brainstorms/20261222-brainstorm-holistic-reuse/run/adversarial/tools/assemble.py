"""Run-local transcript assembly and deterministic document measures for this debate (3 variants), not a model scorer.

Adapted from the earlier complexity-scoring run's assemble.py.
Usage: uv run --no-project python -I assemble.py transcript <rounds> | metrics
"""
from pathlib import Path
import json,re,sys,hashlib
p=Path(__file__).resolve().parents[1]/'adversarial'
read=lambda name:(p/name).read_text()
load=lambda name:json.loads(read(name+'.json'))
ids=load('candidate-inputs'); N=len(ids)
papers=[read(k+'.md') for k in ids]
assert [hashlib.sha256(t.encode()).hexdigest() for t in papers]==[r['sha256'] for r in load('generation-complete')]

def save(name,body):
    with (p/name).open('x') as f:f.write(body)
if sys.argv[1]=='transcript':
    n=int(sys.argv[2]); summary=read('matrix.md'); ballot=load(f'convergence-round{n}'); assert '## Convergence Assessment' in summary
    for k,row in ballot['points'].items():
        cells=[l.split('|') for l in summary.splitlines() if l.startswith('| '+k+' |')];assert len(cells)==1,(k,cells)
        v=cells[0][2].strip();pct=int(cells[0][3].strip().strip('%')); assert v==(row['winner'] or 'Unresolved'),(k,row,v)
        assert (90<=pct<=100 if len(set(row['votes']))==1 else 60<=pct<=89 if row['winner'] else pct==50),(k,pct)
    f=p/'debate-transcript.md'; meta=f.read_text().split('## Round 1')[0].replace('{rounds}',str(n)).replace('{agreement}',format(100*ballot['fraction'],'.2f'));items=[meta.strip()]
    for r in range(1,n+1):
        items.append(f'## Round {r}: '+['Independent openings','Rebuttals','Final arguments'][r-1]);items.extend([read(f'round{r}-V{i}.md').strip() for i in range(1,N+1)])
        if r==2:items.extend(['## Independent fault check',re.sub(r'^#', '##',read('invariant-probe.md').strip(),flags=re.M)])
    if (p/'invariant-recheck.md').exists():items.extend(['## Final recheck',re.sub(r'^#','##',read('invariant-recheck.md').strip(),flags=re.M)])
    items.append(summary.strip());text='\n\n'.join(items)+'\n';assert not re.search('RF_PLACEHOLDER|<!-- TODO|{rounds}',text);assert '## Metadata' in text;f.write_text(text);print(len(text.splitlines()),'transcript lines')
if sys.argv[1]=='metrics':
    incoming=load('internal');assert len(incoming)==N
    seed=(p/'../../seed-brief.md').read_text()
    req=dict(re.findall(r'^- (R\d+)\. (.+)$',seed,re.M));assert len(req)==10,req.keys()
    h=[len(re.findall('^## ',s,re.M)) for s in papers];out=[]
    external=re.compile(r'EVIDENCE|SPEC|\.md|brief|skill|spec ',re.I)
    for j,s in enumerate(papers):
        matches={};words=' '+' '.join(re.findall(r'\w+',s.lower()))+' '
        for k,description in req.items():
            if re.search(r'\b'+k+r'\b',s):matches[k]=k;continue
            w=re.findall(r'\w+',description.lower());phrases=[' '.join(w[i:i+3]) for i in range(len(w)-2)]
            for phrase in phrases:
                if ' '+phrase+' ' in words:matches[k]=phrase;break
        claims=[c for l in s.splitlines() if not l.startswith(('#','<!--','```','---','|---')) for c in re.split(r'(?<=[.!?])\s+',l) if re.search('[a-zA-Z]{3}',c)]
        vague=re.compile(r'\b(appropriate|as needed|properly|adequate|should consider|might|various|etc|best practices|industry standard)\b',re.I)
        concrete=re.compile(r'\d|`[^`]+`|\b(?:must|never|reject|refuse|withhold|each|every|at most|at least|frozen|freeze)\b',re.I)
        count=sum(bool(concrete.search(c)) and not vague.search(c) for c in claims);general=sum(bool(vague.search(c)) for c in claims)
        headings=set(re.findall(r'^##+\s+(\d+(?:\.\d+)*)',s,re.M))
        refs=[m.group(1) for m in re.finditer(r'\bsections? (\d+(?:\.\d+)*)',s,re.I) if not external.search(s[max(0,m.start()-30):m.start()]) and not re.search(r"SPEC|EVIDENCE",s[m.end():m.end()+30])]
        bad=[r for r in refs if r not in headings]
        x=incoming[j];assert all(i in read('diff-analysis.md') for i in x)
        ratios=[(len(matches),len(req)),(count-len(x),count),(count,count+general),(len(refs)-len(bad),len(refs)),(h[j],max(h))];value=sum((a/b if b else 1)*w for (a,b),w in zip(ratios,(.30,.25,.15,.15,.15)))
        out.append(dict(variant=j+1,counts=ratios,requirements=matches,internal=x,broken=bad,quant_score=value))
    save('quant.json',json.dumps(out,indent=2));print(json.dumps(out,indent=1))
