"""Collect two independent scoring passes and the chair's reconciliation for this debate (3 variants). No model calls.

Adapted from the earlier complexity-scoring run's collect.py.
Usage: uv run --no-project python -I collect.py compare | totals | select V<n>
"""
from pathlib import Path
import json,sys,runpy
root = Path(__file__).resolve().parents[1]/'adversarial'
validator = runpy.run_path('~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py')
rubric = validator['load_rubric']()

def load(name):
    return json.loads((root / f'{name}.json').read_text())

def save(name,data):
    with (root / f'{name}.json').open('x') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

candidates = load('candidate-inputs')
N = len(candidates); keys = [f'V{i+1}' for i in range(N)]
first, second = load('pass1'), load('pass2')
assert list(first)==keys and list(second)==list(reversed(keys)) or sorted(second)==sorted(keys)
rows = validator['_rows']
conflict = {}
for v in keys:
    a, b = [rows(p[v],set(rubric),v,True) for p in (first,second)]
    conflict[v] = {k: [a[k], b[k]] for k in rubric if a[k]['verdict']!=b[k]['verdict']}
if sys.argv[1] == 'compare':
    save('differences',conflict)
    print({v:list(c) for v,c in conflict.items()})
    sys.exit()

assert load('differences') == conflict
quant = load('quant')
rec = load('reconciliation')
variants = []
for j,v in enumerate(keys):
    decision = rows(rec[v],set(rubric),v,False)
    assert decision.keys()==conflict[v].keys()
    for k,r in decision.items():
        r['pass_1_evidence'], r['pass_2_evidence'] = [p['evidence'] for p in conflict[v][k]]
    totals = dict.fromkeys([r['dimension'] for r in rubric.values()],0)
    for r in first[v]:
        k=r['id']; totals[rubric[k]['dimension']] += int(decision.get(k,r)['verdict']=='MET')
    n=sum(totals.values()); q=quant[j]['quant_score']; assert quant[j]['variant']==j+1
    variants.append(dict(id=candidates[j],pass_1=first[v],pass_2=second[v],reconciliation=rec[v],subtotals=totals,total_met=n,denominator=30,qual_score=n/30,quant_score=q,variant_score=(q+n/30)/2,eligible=totals['Invariant & Edge Case Coverage']>0))
susp=not any(o['eligible'] for o in variants)
for o in variants:
    o['eligible'] |= susp
    print(o['id'],o['variant_score'],o['subtotals'],o['eligible'])
if sys.argv[1] == 'select':
    choice = candidates[keys.index(sys.argv[2])]
    save('scoring-record',dict(schema='adversarial-scoring/1',variants=variants,floor_suspended=susp,floor_warning=validator['WARNING'] if susp else None,selected_base=choice))
