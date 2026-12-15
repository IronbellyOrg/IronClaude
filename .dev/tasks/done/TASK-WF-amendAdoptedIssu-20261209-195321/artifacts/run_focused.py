"""Run only explicit inert selectors in the issue's installed editable environment."""
import importlib.metadata
import json
import os
from pathlib import Path
import sys
import pytest
import superclaude
import superclaude.pytest_plugin

root = Path.cwd().resolve()
assert root == Path('/home/coder/workspaces/worktrees/IronClaude/issue-1162')
assert Path(sys.prefix).resolve() == root / '.venv'
assert sys.dont_write_bytecode
assert Path(superclaude.__file__).resolve().is_relative_to(root / 'src')
assert Path(superclaude.pytest_plugin.__file__).resolve().is_relative_to(root / 'src')
editable = json.loads(importlib.metadata.distribution('superclaude').read_text('direct_url.json'))
assert editable['url'] == root.as_uri() and editable['dir_info']['editable']
label, *selectors = sys.argv[1:]
assert label in ('shared-before', 'shared-after', 'shared-guards')
out = Path(__file__).resolve().parent / label
out.mkdir(exist_ok=False)
for key in ('SWARM_REAL_E2E', 'IRONCLAUDE_PAID_RUN', 'SWARM_REGEN_GOLDEN'):
    os.environ[key] = '0'
args = [*selectors, '-v', '--tb=short', '--basetemp', str(out / 'tmp'),
        '--junitxml', str(out / 'junit.xml')]
(out / 'invocation.json').write_text(json.dumps({'python': sys.executable, 'prefix': sys.prefix,
    'package': superclaude.__file__, 'plugin': superclaude.pytest_plugin.__file__,
    'editable': editable, 'pytest_args': args, 'live_switches': 'disabled'}, indent=2) + '\n')
rc = int(pytest.main(args))
inventory = []
for path in sorted((out / 'tmp').rglob('return-contract.yaml')):
    import yaml
    try:
        data = yaml.safe_load(path.read_text())
    except (OSError, ValueError, yaml.YAMLError):
        continue
    if isinstance(data, dict) and isinstance(data.get('artifacts'), dict):
        inventory.append({'contract': str(path.relative_to(out)), 'fields': data['artifacts']})
(out / 'saved-reference-inventory.json').write_text(json.dumps(inventory, indent=2) + '\n')
(out / 'exit.json').write_text(json.dumps({'pytest_exit': rc, 'contracts': len(inventory)}) + '\n')
raise SystemExit(rc)
