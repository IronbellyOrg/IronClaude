"""Bounded inert controls; no observer source/test edits or HEAD changes."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import threading
import time

import pytest
from superclaude.cli.observe import sweepfile
from superclaude.cli.sweep import commands as sweep_commands

root = Path.cwd().resolve()
assert root == Path('/home/coder/workspaces/worktrees/IronClaude/issue-1162')
assert Path(sys.prefix) == root / '.venv' and sys.dont_write_bytecode
out = Path(__file__).resolve().parent / 'sweepfile-experiments'
out.mkdir(exist_ok=False)
for name in ('SWARM_REAL_E2E', 'IRONCLAUDE_PAID_RUN', 'SWARM_REGEN_GOLDEN'):
    os.environ[name] = '0'
sources = ['src/superclaude/cli/observe/sweepfile.py',
           'src/superclaude/cli/sweep/commands.py', 'tests/observe/test_sweepfile.py']
comparisons = {}
for name in sources:
    head_bytes = subprocess.check_output(['git', 'show', 'HEAD:' + name])
    current_bytes = (root / name).read_bytes()
    comparisons[name] = {'head_sha256': hashlib.sha256(head_bytes).hexdigest(),
                         'current_sha256': hashlib.sha256(current_bytes).hexdigest(),
                         'equal': head_bytes == current_bytes}
assert all(row['equal'] for row in comparisons.values())
fixtures = runpy.run_path(str(root / 'tests/observe/test_sweepfile.py'))
folder = out / 'controlled-lock'
folder.mkdir()
text = json.dumps(fixtures['doc'](rows=[fixtures['orca_row'](1)])) + '\n'
assert sweep_commands._publish_latest(text, folder) is None
before = (folder / 'latest.json').read_bytes()
def result(value):
    return {'state': value.state, 'reason': value.reason, 'rows': value.sweep_rows}
control = result(sweepfile.read_sweep(folder))
held = threading.Event()
release = threading.Event()
errors = []
def holder():
    try:
        with (folder / 'latest.json').open('r+b') as handle:
            assert sweep_commands._latest_lock(handle.fileno(), 1.0)
            held.set()
            assert release.wait(5), 'reader did not finish within experiment limit'
    except BaseException as exc:
        errors.append(repr(exc))
        held.set()
thread = threading.Thread(target=holder)
thread.start()
assert held.wait(2)
start = time.monotonic()
try:
    busy = result(sweepfile.read_sweep(folder))
    elapsed = time.monotonic() - start
finally:
    release.set()
    thread.join(6)
assert not errors and not thread.is_alive(), errors
recovered = result(sweepfile.read_sweep(folder))
assert control == recovered == {'state': 'OK', 'reason': None, 'rows': 1}
assert busy == {'state': 'UNAVAILABLE', 'reason': 'busy', 'rows': 0}
assert (folder / 'latest.json').read_bytes() == before
observations = {'python': sys.executable, 'source_comparisons': comparisons,
    'control_without_lock': control, 'held_exclusive_lock': busy,
    'elapsed_seconds': elapsed, 'configured_wait_seconds': sweepfile.LOCK_WAIT_S,
    'after_release': recovered, 'saved_bytes_unchanged': True,
    'limit': 'Demonstrates mechanism, not historical scheduling or original lock duration.'}
(out / 'controlled-lock.json').write_text(json.dumps(observations, indent=2) + '\n')
print('CONTROLLED_LOCK:', json.dumps(observations), flush=True)
calls = []
def profile(frame, event, arg):
    if event == 'call' and frame.f_code.co_name == 'reduce_wave3':
        calls.append({'file': frame.f_code.co_filename, 'line': frame.f_code.co_firstlineno})
# Profile is instrumentation, so do not infer timing equivalence with the old suite.
sys.setprofile(profile)
threading.setprofile(profile)
try:
    rc = int(pytest.main(['tests/observe/test_sweepfile.py::test_readers_never_accept_a_half_rewritten_file',
        '-v', '--tb=short', '--basetemp', str(out / 'pytest-tmp'),
        '--junitxml', str(out / 'junit.xml')]))
finally:
    sys.setprofile(None)
    threading.setprofile(None)
    (out / 'runtime-reachability.json').write_text(json.dumps({'pytest_exit': locals().get('rc'),
        'reduce_wave3_calls': calls, 'instrumentation': 'sys/thread profile; scheduling may differ',
        'proves': 'Runtime call observation for this test attempt, not original incident causality.'}, indent=2) + '\n')
print('SWEEPFILE_TEST_EXIT:', rc, 'REDUCER_CALLS:', len(calls), flush=True)
raise SystemExit(rc)
