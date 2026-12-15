"""Save exact closed QA prompts, with only the seven documented slots filled."""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path.cwd().resolve()
pkg = Path(__file__).resolve().parent.parent
out = pkg / 'artifacts'
task = sys.argv[1]
assert task in ('T1', 'T2')
plan = (pkg / (pkg.name + '.md')).read_text()
ledger = (pkg / 'progress.md').read_text()
start = re.search(r'^' + task + r': start sha=([0-9a-f]{40})$', ledger, re.M).group(1)
files = ['src/superclaude/cli/swarm/commands.py', 'src/superclaude/cli/swarm/reduce.py',
         'tests/swarm/test_reduce.py', 'tests/cli/reflect/test_ensemble_stub_integration.py'] if task == 'T1' else []
fd, index = tempfile.mkstemp()
os.close(fd)
env = {**os.environ, 'GIT_INDEX_FILE': index}
try:
    subprocess.run(['git', 'read-tree', 'HEAD'], env=env, check=True)
    subprocess.run(['git', 'add', '-A'], env=env, check=True)
    tree = subprocess.check_output(['git', 'write-tree'], env=env, text=True).strip()
finally:
    os.unlink(index)
ref = f'refs/superclaude/implement/{pkg.name}/retry/{task}/r1-1'
subprocess.run(['git', 'update-ref', ref, tree], check=True)
(out / (task + '-reviewed-tree')).write_text(tree + '\n')
diff = subprocess.check_output(['git', 'diff', start, '--', *files], text=True) if files else ''
if task == 'T2':
    existing = set(subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', start], text=True).splitlines())
    for path in sorted(out.rglob('*')):
        if not path.is_file() or path.is_symlink() or '.uv-cache' in path.parts:
            continue
        name = str(path.relative_to(root))
        if name in existing or 'retries' in path.parts or path.name.startswith('T2'):
            continue
        if path.suffix in ('.py', '.sh', '.md'):
            diff += '\nNEW FILE: ' + name + '\n' + path.read_text() + '\n'
        elif path.suffix in ('.json', '.jsonl', '.xml', '.log', '.txt'):
            diff += '\nMACHINE OUTPUT (read actual evidence at path): ' + name + '\n'
    diff += '\nExisting helper changes:\n' + subprocess.check_output(['git', 'diff', start, '--', str(Path(__file__).relative_to(root))], text=True)
(out / (task + '.diff')).write_text(diff)
brief = plan.split('## Task ' + task[1:] + ':', 1)[1].split('\n## Phase', 1)[0]
brief = '## Task ' + task[1:] + ':' + brief
for n, clause in enumerate(brief.split('Acceptance criteria:', 1)[1].strip().split('\n- '), 1):
    brief = brief.replace(clause, f'{task}.AC{n}: ' + clause, 1)
constraints = plan.split('## Constraints\n', 1)[1].split('\n## Phase', 1)[0]
qa = Path('/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md').read_text()
template = qa.split('```\nReview one task for spec compliance.', 1)[1].split('\n```', 1)[0]
template = 'Review one task for spec compliance.' + template
context = (f'Current diff file {out / (task + ".diff")}. Read actual current delivery files and task-owned evidence under {out}. '
           f'Write your AC marks and finding lines to {out / ("qa-" + task + ".md")} (stub header first), governed by this exact template.\n'
           'Codegraph context\nindex_state: fresh\nchecked_at: 2026-12-09T20:11:29Z\n'
           f'worktree_root: {root}\nprojectPath: {root}\n'
           'call codegraph only when index_state: fresh, never to widen scope\n'
           'Source-verified production dependents: fresh CLI, accepted resume, reflect ensemble. See artifacts/codegraph.md and impact/T1/impact.md for context.\n')
values = {'task_brief': brief, 'global_constraints': constraints, 'start_sha': start,
          'diff': context + diff, 'delta_diff': '', 'prior_findings': '', 'recheck_list': ''}
for key, value in values.items():
    template = template.replace('{' + key + '}', value)
folder = out / 'retries' / task
folder.mkdir(parents=True, exist_ok=True)
with (folder / 'prompt-1-1.md').open('x') as handle:
    handle.write(start + '\n' + template + '\n')
print(folder / 'prompt-1-1.md')
