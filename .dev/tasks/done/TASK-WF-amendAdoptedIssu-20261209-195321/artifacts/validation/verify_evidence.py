"""Reconcile the one original collection with all JUnit cases, including collection skips."""


def identity(nodeid):
    prefix, bracket, params = nodeid.partition('[')
    parts = prefix.split('::')
    path = parts.pop(0).replace('/', '.')
    if path.endswith('.py'):
        path = path[:-3]
    if not parts:
        return ('', path)
    name = parts.pop() + (bracket + params if bracket else '')
    return ('.'.join([path] + parts), name)


def case_outcome(case):
    return next((status for tag,status in [('failure','failed'),('error','error'),('skipped','skipped')]
                 if case.find(tag) is not None), 'passed')


def main():
    from collections import Counter
    import json
    from pathlib import Path
    import sys
    import xml.etree.ElementTree as ET

    assert sys.dont_write_bytecode and sys.flags.dont_write_bytecode
    out = Path(__file__).resolve().parent
    root = out.parents[5]
    run = out / 'full'
    def one(suffix):
        paths = list(run.glob('*-' + suffix))
        assert len(paths) == 1, (suffix, len(paths))
        return paths[0]
    def read(suffix):
        return json.loads(one(suffix + '.json').read_text())
    start, selected, result = read('start'), read('selected'), read('result')
    rows = [json.loads(s) for s in one('outcomes.jsonl').read_text().splitlines()]
    collected = [json.loads(s) for s in one('collection.jsonl').read_text().splitlines()]
    nodes = [n['nodeid'] for n in selected['nodes']]
    pid = start['pid']
    assert len(nodes) == len(set(nodes))
    assert {r['pid'] for r in rows + collected} == {pid} == {result['pid']} == {selected['pid']}
    assert all(r['ppid'] == start['ppid'] for r in rows)
    assert Counter((r['nodeid'],r['when']) for r in rows).most_common(1)[0][1] == 1
    assert set(nodes) == {r['nodeid'] for r in rows}
    assert result['normal_completion'] and result['exit_code'] in (0,1)
    assert all(start[k] == result[k] for k in start)
    log = (out / 'full.log').read_text()
    assert all(log.count(marker) == 1 for marker in ('EVIDENCE_START:','EVIDENCE_SELECTED:','EVIDENCE_RESULT:'))
    cases = ET.parse(one('junit.xml')).getroot().findall('.//testcase')
    actual = Counter((c.get('classname',''), c.get('name','')) for c in cases)
    expected = Counter(identity(n) for n in nodes)
    collection_events = [c for c in collected if c['outcome'] in ('skipped','failed')]
    expected.update(identity(c['nodeid']) for c in collection_events)
    missing, extra = expected - actual, actual - expected
    counts = Counter(case_outcome(c) for c in cases)
    runtime = {}
    reports_by_node = {}
    authorization_by_node = {n['nodeid']:n['authorization_skip'] for n in selected['nodes']}
    for r in rows:
        reports_by_node.setdefault(r['nodeid'], []).append(r)
    for node in nodes:
        reports = reports_by_node[node]
        failure = any(r['outcome'] == 'failed' for r in reports)
        skipped = any(r['outcome'] == 'skipped' for r in reports)
        runtime[node] = 'failed' if failure else 'skipped' if skipped else 'passed'
    # A teardown/setup error is represented as JUnit error, not an ordinary call failure.
    disagreements = []
    by_identity = {}
    for c in cases:
        by_identity.setdefault((c.get('classname',''), c.get('name','')), []).append(c)
    for node, outcome in runtime.items():
        matches = by_identity.get(identity(node), [])
        if len(matches) != 1:
            disagreements.append({'nodeid':node,'reason':'identity not unique','count':len(matches)})
        else:
            observed = case_outcome(matches[0])
            valid = observed in ('failed','error') if outcome == 'failed' else observed == outcome
            if not valid:
                disagreements.append({'nodeid':node,'runtime':outcome,'junit':observed})
    exclusions = Counter(n['authorization_skip'] for n in selected['nodes'] if n['authorization_skip'])
    assert exclusions == {'Not authorized: real paid model trial':8,
                          'Not authorized: live external proxy trial':14,
                          'Not authorized: availability-gated real tmux trial':12,
                          'Not authorized: rewriting the frozen golden fixtures':1}, exclusions
    cov = json.loads(one('coverage.json').read_text())
    assert cov['totals']['num_statements'] > 0 and cov['totals']['covered_lines'] > 0
    assert 0 < cov['totals']['percent_covered'] <= 100
    assert cov['files'] and all((root / p).resolve().is_relative_to(root / 'src/superclaude') for p in cov['files'])
    failures = [{'attributes':c.attrib, 'outcome':case_outcome(c),
                 'details':ET.tostring(c, encoding='unicode')} for c in cases if case_outcome(c) in ('failed','error')]
    skips = [{'nodeid':r['nodeid'],'phase':r['when'],'reason':r['skip_reason'],'wasxfail':r['wasxfail'],
              'authorization_skip':authorization_by_node[r['nodeid']]}
             for r in rows if r['outcome'] == 'skipped']
    data = {'pid':pid, 'ppid':start['ppid'],'normal_completion':True,'exit_code':result['exit_code'],
            'elapsed_seconds':result['elapsed_seconds'],'selected_nodes':len(nodes),'junit_cases':len(cases),
            'junit_counts':dict(counts),'runtime_counts':dict(Counter(runtime.values())),
            'collection_events':collection_events, 'authorization_skips':dict(exclusions),
            'expected_failures':[r['nodeid'] for r in rows if r['wasxfail'] and r['outcome']=='skipped'],
            'unexpected_passes':[r['nodeid'] for r in rows if r['wasxfail'] and r['outcome']=='passed'],
            'failures':failures,'skips':skips,
            'missing_identities':[list(k)+[v] for k,v in missing.items()],
            'extra_identities':[list(k)+[v] for k,v in extra.items()], 'outcome_disagreements':disagreements,
            'coverage':cov['totals'],'coverage_files':len(cov['files']),'coverage_checkout_only':True,
            'identity_pass':not (missing or extra or disagreements)}
    (out / 'suite-evidence.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k not in ('skips','failures','expected_failures','unexpected_passes')},indent=2))
    assert data['identity_pass'], 'Actual identities/outcomes must reconcile; suite must not be rerun to repair reporting'
    assert bool(failures) == bool(result['exit_code']), 'Exit and JUnit failure evidence disagree'


if __name__ == '__main__':
    main()
