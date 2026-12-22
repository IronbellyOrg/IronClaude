"""Run-local check for this debate (3 variants): completeness watch, agenda, ballots. No model calls.

Adapted from the earlier complexity-scoring run's check.py (same ballot format, N variants from candidate-inputs.json).
Usage: uv run --no-project python -I check.py watch <file>... | inputs | agenda | votes <round>
"""
import json,sys,re,hashlib,subprocess,signal
from collections import Counter
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'adversarial'
get=lambda s:(p/s).read_text()
load=lambda s:json.loads(get(s+'.json'))
ids=load('candidate-inputs'); N=len(ids); vs=[f'V{i+1}' for i in range(N)]
def save(name,obj):
    with (p/(name+'.json')).open('x') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
def complete(name):
    f=p/name
    if not f.is_file():return False
    text=f.read_text()
    if not text.strip() or re.search('RF_PLACEHOLDER|<!-- TODO',text):return False
    if name.startswith('round') and name.endswith('.md'):
        return len(re.findall(r'^\| [SCXA]-\d{3} \|',text,re.M))>=len(load('points'))
    if name.startswith('pass') and name.endswith('.json'):
        try: d=json.loads(text); return len(d)==N and all(len(a)==30 for a in d.values())
        except ValueError: return False
    return True
if sys.argv[1]=='watch':
    signal.alarm(540)
    for name in sys.argv[2:]:
        if not complete(name):
            proc=subprocess.Popen(['tail','-n','+1','-F',str(p/name)],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
            try:
                for line in proc.stdout:
                    if complete(name):break
            finally:proc.terminate();proc.wait()
        print(name,len(get(name).splitlines()),'lines',flush=True)
if sys.argv[1]=='agenda':
    assert complete('diff-analysis.md')
    lines=[l for l in get('diff-analysis.md').splitlines() if re.match(r'^\| [SCXA]-\d{3} \|',l)]
    pts={l.split('|')[1].strip():re.findall(r'\bL[123]\b',l)[-1] for l in lines}
    assert len(lines)==len(pts) and set(pts.values())=={'L1','L2','L3'}
    for c in 'SCXA':
        group=[k for k in pts if k.startswith(c)]; assert group==[f'{c}-{i+1:03}' for i in range(len(group))]
    save('points',pts);print(len(pts),'points',dict(Counter(pts.values())))
if sys.argv[1]=='votes':
    n=int(sys.argv[2]);pts=load('points'); rows={k:dict(level=l,votes=[],reasons=[]) for k,l in pts.items()}
    for v in vs:
        file=f'round{n}-{v}.md';text=get(file);assert complete(file),file
        seen=set()
        for line in text.splitlines():
            if not re.match(r'^\| [SCXA]-\d{3} \|',line):continue
            k,choice,why=[c.strip() for c in line.strip('|').split('|',2)];assert k not in seen and k in rows and choice in vs and why,(file,line)
            if k.startswith('A-'):assert re.match(r'(ACCEPT|QUALIFY|REJECT)\b',why.removeprefix('Changed. ')) and len(re.findall(r'\b(?:ACCEPT|QUALIFY|REJECT)\b',why))==1,(file,line)
            seen.add(k);rows[k]['votes'].append(choice);rows[k]['reasons'].append(why)
        assert seen==set(rows),set(rows)-seen
    for k,r in rows.items():
        v,total=Counter(r['votes']).most_common(1)[0];r['winner']=v if 3*total>=2*len(vs) else None
    split=[k for k,r in rows.items() if not r['winner']];wins=Counter(r['winner'] for r in rows.values() if r['winner']);agreed=len(rows)-len(split)
    result=dict(round=n,total=len(pts),agreed=agreed,fraction=agreed/len(rows),unanimous=sum(len(set(r['votes']))==1 for r in rows.values()),split=split,wins=wins,levels=Counter(pts.values()));print(result);save(f'convergence-round{n}',dict(**result,points=rows))
