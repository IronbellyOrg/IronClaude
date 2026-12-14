"""Reviewed serial evidence shape, restricted to this checkout's installed environment."""


def main():
    import datetime
    import hashlib
    import importlib.metadata
    import importlib.resources
    import json
    import os
    from pathlib import Path
    import shutil
    import subprocess
    import sys
    import time

    root = Path.cwd().resolve()
    out = Path(__file__).resolve().parent
    assert root == out.parents[5]
    own = root / '.venv'
    assert sys.dont_write_bytecode and sys.flags.dont_write_bytecode
    assert sys.flags.isolated and sys.flags.ignore_environment
    import pytest
    import pytest_cov
    import coverage
    import superclaude
    import superclaude.pytest_plugin
    from superclaude.cli.swarm import commands

    assert sys.argv[1:] in [['inspect'], ['full'], ['lint'], ['verify-sync']]
    label = sys.argv[1]
    pid = os.getpid()
    assert all(k not in os.environ for k in ('UV_NO_SYNC', 'UV_PROJECT_ENVIRONMENT'))
    os.environ.pop('VIRTUAL_ENV', None)
    assert all(os.environ[k] == '0' for k in ('SWARM_REAL_E2E','IRONCLAUDE_PAID_RUN','SWARM_REGEN_GOLDEN'))
    assert os.environ['UV_OFFLINE'] == '1' and os.environ['UV_PYTHON_DOWNLOADS'] == 'never'
    assert os.environ['UV_NO_PROJECT'] == '1'
    assert os.environ['PYTHONDONTWRITEBYTECODE'] == '1'
    assert Path(sys.prefix) == own
    assert Path(superclaude.__file__).resolve() == root / 'src/superclaude/__init__.py'
    assert Path(superclaude.pytest_plugin.__file__).resolve() == root / 'src/superclaude/pytest_plugin.py'
    assert Path(commands.__file__).resolve() == root / 'src/superclaude/cli/swarm/commands.py'
    resource_root = Path(str(importlib.resources.files('superclaude'))).resolve()
    assert resource_root == root / 'src/superclaude'
    distribution = importlib.metadata.distribution('SuperClaude')
    direct_url = json.loads(distribution.read_text('direct_url.json'))
    assert direct_url == {'url':root.as_uri(), 'dir_info':{'editable':True}}
    for module in (pytest, pytest_cov, coverage):
        assert Path(module.__file__).resolve().is_relative_to(own)
    ruff_path = Path(shutil.which('ruff')).absolute()
    assert ruff_path == own / 'bin/ruff'
    ruff = subprocess.run([str(ruff_path),'--version'], capture_output=True, text=True, check=True)
    assert ruff.stdout.strip() == 'ruff 0.15.20'
    for name, expected in {'ruff':'0.15.20','pytest-cov':'7.1.0','coverage':'7.18.0','pytest':'9.2.0'}.items():
        assert importlib.metadata.version(name) == expected
    run = out / label
    run.mkdir()
    stem = str(pid)
    def write(name, value):
        assert os.getpid() == pid, 'Only the original parent owns evidence'
        with (run / (stem + '-' + name + '.json')).open('x') as stream:
            json.dump(value, stream, indent=2)
            stream.write('\n')
    code = "if __name__ == '__main__':\n import sys,os,json,superclaude,importlib.resources,importlib.metadata; assert sys.dont_write_bytecode and sys.flags.dont_write_bytecode; print(json.dumps({'pid':os.getpid(),'ppid':os.getppid(),'dont_write_bytecode':sys.dont_write_bytecode,'bytecode_flag':sys.flags.dont_write_bytecode,'isolated':sys.flags.isolated,'UV_NO_SYNC_present':'UV_NO_SYNC' in os.environ,'UV_PROJECT_ENVIRONMENT_present':'UV_PROJECT_ENVIRONMENT' in os.environ,'VIRTUAL_ENV_present':'VIRTUAL_ENV' in os.environ,'package':superclaude.__file__,'resources':str(importlib.resources.files('superclaude')),'prefix':sys.prefix,'direct_url':json.loads(importlib.metadata.distribution('SuperClaude').read_text('direct_url.json'))}))"
    child = subprocess.run([sys.executable, '-c', code], check=True, capture_output=True, text=True)
    child_env = json.loads(child.stdout)
    assert child_env['ppid'] == pid and not child_env['UV_NO_SYNC_present']
    assert not child_env['UV_PROJECT_ENVIRONMENT_present'] and not child_env['VIRTUAL_ENV_present']
    assert child_env['dont_write_bytecode'] and child_env['bytecode_flag'] and not child_env['isolated']
    assert Path(child_env['package']).resolve() == root / 'src/superclaude/__init__.py'
    assert Path(child_env['resources']).resolve() == resource_root
    assert child_env['direct_url'] == direct_url and Path(child_env['prefix']) == own
    write('child-environment', child_env)
    isolated = subprocess.run([sys.executable, '-I', '-B', '-c',
        "if __name__ == '__main__':\n import sys,json,os; assert sys.dont_write_bytecode and sys.flags.dont_write_bytecode; print(json.dumps({'pid':os.getpid(),'ppid':os.getppid(),'dont_write_bytecode':sys.dont_write_bytecode,'bytecode_flag':sys.flags.dont_write_bytecode,'isolated':sys.flags.isolated,'ignore_environment':sys.flags.ignore_environment}))"],
        check=True, capture_output=True, text=True)
    isolated_env = json.loads(isolated.stdout)
    assert isolated_env['ppid'] == pid and isolated_env['dont_write_bytecode'] and isolated_env['bytecode_flag']
    assert isolated_env['isolated'] and isolated_env['ignore_environment']
    write('isolated-child', isolated_env)
    hook = subprocess.run(['bash', str(root / 'src/superclaude/hooks/scripts/launch-job-identity.sh'), 'identify', str(pid)], capture_output=True, text=True, check=True)
    assert not hook.stderr, hook.stderr
    write('child-hook', {'exit_code':hook.returncode,'stderr_empty':not hook.stderr,'response':json.loads(hook.stdout)})
    args = ['tests/', '-v', '-r', 'fEsxXw', '--tb=short',
            '--junitxml=' + str(run / (stem + '-junit.xml')),
            '--cov=superclaude', '--cov-report=json:' + str(run / (stem + '-coverage.json')),
            '--cov-config=' + str(root / 'pyproject.toml')] if label == 'full' else ['make', label]
    provenance = {
        'pid':pid,'ppid':os.getppid(),'label':label,'executable':sys.executable,
        'dont_write_bytecode':sys.dont_write_bytecode,'bytecode_flag':sys.flags.dont_write_bytecode,
        'isolated':sys.flags.isolated,'ignore_environment':sys.flags.ignore_environment,
        'prefix':sys.prefix,'package':superclaude.__file__,'plugin':superclaude.pytest_plugin.__file__,
        'commands':commands.__file__, 'resources':str(resource_root),'distribution_direct_url':direct_url,
        'versions':{name:importlib.metadata.version(name) for name in ('pytest','ruff','pytest-cov','coverage')},
        'dependency_modules':{m.__name__:m.__file__ for m in (pytest,pytest_cov,coverage)},
        'ruff_path':str(ruff_path),'ruff_version_output':ruff.stdout.strip(), 'args':list(args),
        'commands_sha256':hashlib.sha256(Path(commands.__file__).read_bytes()).hexdigest(),
        'started_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'policy':'Serial issue1162 tests, installed product, metadata, resources and own environment only; four unchanged authorization exclusion groups.'}
    write('start', provenance)
    print('EVIDENCE_START:',json.dumps(provenance),flush=True)
    selected = []
    class Evidence:
        def pytest_collection_modifyitems(self, items):
            assert not selected, 'A second collection may not own this evidence'
            for item in items:
                reason = None
                if item.get_closest_marker('paid_real'):
                    reason = 'Not authorized: real paid model trial'
                elif item.path.name == 'test_e2e_real_proxy.py':
                    reason = 'Not authorized: live external proxy trial'
                elif item.path.name == 'test_bare_review_golden_regen.py':
                    reason = 'Not authorized: rewriting the frozen golden fixtures'
                elif any('tmux binary' in mark.kwargs.get('reason','') for mark in item.iter_markers('skipif')):
                    reason = 'Not authorized: availability-gated real tmux trial'
                if reason:
                    item.add_marker(pytest.mark.skip(reason=reason))
                selected.append({'nodeid':item.nodeid,'authorization_skip':reason})
            write('selected',{'pid':pid,'ppid':os.getppid(),'nodes':selected})
            print('EVIDENCE_SELECTED:',pid,len(selected),flush=True)
        def pytest_runtest_logreport(self, report):
            assert os.getpid() == pid
            with (run / (stem + '-outcomes.jsonl')).open('a') as stream:
                stream.write(json.dumps({'pid':pid,'ppid':os.getppid(),'nodeid':report.nodeid,
                    'when':report.when,'outcome':report.outcome,'duration':report.duration,
                    'wasxfail':getattr(report,'wasxfail',None),
                    'skip_reason':str(report.longrepr) if report.skipped else None})+'\n')
        def pytest_collectreport(self, report):
            assert os.getpid() == pid
            with (run / (stem + '-collection.jsonl')).open('a') as stream:
                stream.write(json.dumps({'pid':pid,'nodeid':report.nodeid,'outcome':report.outcome,
                    'detail':str(report.longrepr) if report.outcome != 'passed' else None})+'\n')
    start = time.monotonic()
    rc = None
    try:
        if label == 'full':
            rc = int(pytest.main(list(args), plugins=[Evidence()]))
        elif label == 'inspect':
            rc = 0
        else:
            rc = subprocess.run(args,check=False).returncode
    finally:
        provenance.update(exit_code=rc,normal_completion=rc is not None,
            elapsed_seconds=round(time.monotonic()-start,3),
            finished_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
        write('result',provenance)
        print('EVIDENCE_RESULT:',json.dumps(provenance),flush=True)
    return rc


if __name__ == '__main__':
    raise SystemExit(main())
