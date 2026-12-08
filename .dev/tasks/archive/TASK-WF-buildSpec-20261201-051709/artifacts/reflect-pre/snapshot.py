"""Capture/recheck this pre-review's explicit, depth-one file inputs only."""
import hashlib
import json
import pathlib
import re
import sys

root = pathlib.Path.cwd().resolve()
pkg = root / '.dev/tasks/to-do/TASK-WF-buildSpec-20261201-051709'
out = pkg / 'artifacts/reflect-pre'
inputs = {pkg / 'source.md', pkg / f'{pkg.name}.md'}
for path in tuple(inputs):
    text = path.read_text()
    for candidate in re.findall(r'(?:src/|tests/|docs/|plugins/)[A-Za-z0-9_./-]+', text):
        target = root / candidate.rstrip('.')
        if target.is_file():
            inputs.add(target)
rows = [{'path': str(p.relative_to(root)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(inputs)]
snapshot = {'input_tree_sha256': hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest(), 'file_list': rows, 'file_count': len(rows)}
dest = out / 'artifacts/input-snapshot.yaml'
if '--check' in sys.argv:
    original = json.loads(dest.read_text())
    assert snapshot == original, 'input_drift'
    print('INPUT_STABLE', snapshot['input_tree_sha256'], len(rows))
else:
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(snapshot, indent=2) + '\n')
    print(json.dumps({k: snapshot[k] for k in ('input_tree_sha256', 'file_count')}))
