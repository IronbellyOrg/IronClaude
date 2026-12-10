"""Check exclusions actually skipped and compare collected node identities to history."""
from collections import Counter
import json
from pathlib import Path

out = Path(__file__).resolve().parent
root = Path.cwd().resolve()
assert out.parents[5] == root
run = out / 'full'
selected = json.loads(next(run.glob('*-selected.json')).read_text())
rows = [json.loads(line) for line in next(run.glob('*-outcomes.jsonl')).read_text().splitlines()]
exclusions = {row['nodeid']: row['authorization_skip'] for row in selected['nodes'] if row['authorization_skip']}
for node in exclusions:
    reports = [row for row in rows if row['nodeid'] == node]
    assert any(row['outcome'] == 'skipped' for row in reports), node
    assert not any(row['when'] == 'call' and row['outcome'] == 'passed' for row in reports), node
prior_dir = root / '.dev/issues/1162/own-environment-verification-20261208-2124/full-verification/full'
prior = json.loads(next(prior_dir.glob('*-selected.json')).read_text())
old_nodes = {row['nodeid'] for row in prior['nodes']}
new_nodes = {row['nodeid'] for row in selected['nodes']}
result = {'all_authorization_exclusions_actually_skipped': True,
    'authorization_counts': dict(Counter(exclusions.values())),
    'previous_nodes_removed': sorted(old_nodes - new_nodes),
    'added_nodes': sorted(new_nodes - old_nodes),
    'added_count': len(new_nodes - old_nodes)}
assert not result['previous_nodes_removed']
assert result['added_count'] == 49
for label in ('inspect', 'lint', 'verify-sync'):
    record = json.loads(next((out / label).glob('*-result.json')).read_text())
    assert record['normal_completion'] and record['exit_code'] == 0, label
result['inspect_lint_sync_normal_exit_zero'] = True
(out / 'acceptance-evidence.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({key: value for key, value in result.items() if key != 'added_nodes'}, indent=2))
