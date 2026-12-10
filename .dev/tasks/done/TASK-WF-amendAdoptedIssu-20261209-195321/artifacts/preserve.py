"""Read-only prospective preservation checks; never restores or changes git state."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

root = Path.cwd().resolve()
assert root == Path('/home/coder/workspaces/worktrees/IronClaude/issue-1162')
out = Path(__file__).resolve().parent
assert sys.dont_write_bytecode
label = sys.argv[1]
assert label.replace('-', '').isalnum()
def git(*args):
    return subprocess.check_output(['git', *args], env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'})
def digest(path):
    if path.is_symlink():
        return 'symlink:' + os.readlink(path)
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
def tree(base, exclude=()):
    return {str(p.relative_to(root)): digest(p) for p in sorted(base.rglob('*'))
            if (p.is_file() or p.is_symlink()) and not any(p.is_relative_to(x) for x in exclude)}
tracked = [os.fsdecode(p) for p in git('ls-files', '-z').split(b'\0') if p]
logical = git('ls-files', '--stage', '-z')
prior = {}
for base in ['.dev/issues/1162', '.dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943',
             '.dev/tasks/archive/TASK-WF-planOnlyTheRepai-20261208-160507',
             '.dev/troubleshoot/bug-completed-swarm-result-contracts-leave-20261207204004']:
    prior.update(tree(root / base, (root / '.dev/issues/1162/adoption-20261209-1953',)))
state = {
    'head': git('rev-parse', 'HEAD').decode().strip(),
    'branch': git('branch', '--show-current').decode().strip(),
    'raw_index_sha256': digest(Path(git('rev-parse', '--git-path', 'index').decode().strip())),
    'logical_index_entries': [os.fsdecode(p) for p in logical.split(b'\0') if p],
    'tracked_files': {p: digest(root / p) for p in tracked},
    'prior_evidence': prior,
    'fixtures': {p: digest(root / p) for p in ['src/superclaude/hooks/hooks.json',
        'src/superclaude/hooks/scripts/auggie-flag-clear.sh', 'src/superclaude/cli/install_hooks.py',
        '.claude/settings.json', '.claude/settings.local.json', '.claude/hooks/auggie-flag-clear.sh']},
    'generated': {name: tree(root / '.claude' / name) for name in ['skills', 'agents', 'commands', 'hooks', 'templates']},
    'architecture_scratch_exists': (root / '.architecture-check.json').exists(),
}
with (out / (label + '-preservation-state.json')).open('x') as f:
    json.dump(state, f, indent=2)
if label != 'initial':
    before = json.loads((out / 'initial-preservation-state.json').read_text())
    allowed = {'src/superclaude/cli/swarm/commands.py', 'src/superclaude/cli/swarm/reduce.py',
               'tests/swarm/test_reduce.py', 'tests/cli/reflect/test_ensemble_stub_integration.py'}
    changed = [p for p, value in before['tracked_files'].items() if digest(root / p) != value]
    checks = {k: before[k] == state[k] for k in before if k not in ('raw_index_sha256', 'tracked_files')}
    checks['tracked_changes_only_scoped'] = set(changed) <= allowed
    result = {'checks': checks, 'pass': all(checks.values()), 'changed_tracked': changed,
              'raw_index_unchanged': before['raw_index_sha256'] == state['raw_index_sha256'],
              'raw_index_note': 'raw bytes compared separately; no cause inferred if unequal'}
    (out / (label + '-preservation-result.json')).write_text(json.dumps(result, indent=2) + '\n')
    assert result['pass'], result
    print(json.dumps(result))
else:
    print(json.dumps({'baseline_tracked': len(tracked), 'historical_files': len(prior),
                      'logical_entries': len(state['logical_index_entries'])}))
