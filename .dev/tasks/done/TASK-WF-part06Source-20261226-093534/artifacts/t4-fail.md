argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_t2_env_contract.py -k readiness
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=91 of=99 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t4-fail-20261226T095614Z-4e446043.log sha256=4e4460433b3fd7367ca96fbefedf44f0b9eb584b039c642ded754909f2f6c36e bytes=7551 lines=99 redactions=0
@@ raw 2-82 sha256=99a255441391755b9f0b103947c9778de87d06b8400bfe7d9f44d65115ea674c
=================================== FAILURES ===================================
____________ test_readiness_script_matches_read_env[enough-models] _____________
tests/swarm/test_t2_env_contract.py:350: in test_readiness_script_matches_read_env
    assert text in result.stdout, output
E   AssertionError: == MultiModelSwarm environment readiness ==
E        (OPS-002 preflight — see docs/swarm/env-readiness.md)
E     
E     [ OK ] Python 3.11 (>= 3.10) via 'python3'.
E     [ OK ] UV present (uv 0.0.0 (stand-in)).
E     [ OK ] httpx importable ('uv run python -c "import httpx"').
E     [ OK ] Click importable ('uv run python -c "import click"').
E     [ OK ] Rich importable ('uv run python -c "import rich"').
E     [ OK ] tmux present (enables 'swarm run --detached').
E     [ OK ] T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, 3 model slot(s)).
E     
E     -- summary --
E        warnings: 0   failures: 0
E     [ OK ] environment ready for swarm run.
E     
E   assert '"ready" covers the default variable names' in '== MultiModelSwarm environment readiness ==\n   (OPS-002 preflight — see docs/swarm/env-readiness.md)\n\n[ OK ] Pytho...2ProxyKey, 3 model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n'
E    +  where '== MultiModelSwarm environment readiness ==\n   (OPS-002 preflight — see docs/swarm/env-readiness.md)\n\n[ OK ] Pytho...2ProxyKey, 3 model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n' = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1765/scripts/swarm_env_read... model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n', stderr='').stdout
_________ test_readiness_script_matches_read_env[skipped-models-only] __________
tests/swarm/test_t2_env_contract.py:348: in test_readiness_script_matches_read_env
    assert result.returncode == exit_code, output
E   AssertionError: == MultiModelSwarm environment readiness ==
E        (OPS-002 preflight — see docs/swarm/env-readiness.md)
E     
E     [ OK ] Python 3.11 (>= 3.10) via 'python3'.
E     [ OK ] UV present (uv 0.0.0 (stand-in)).
E     [ OK ] httpx importable ('uv run python -c "import httpx"').
E     [ OK ] Click importable ('uv run python -c "import click"').
E     [ OK ] Rich importable ('uv run python -c "import rich"').
E     [ OK ] tmux present (enables 'swarm run --detached').
E     [ OK ] T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, 1 model slot(s)).
E     
E     -- summary --
E        warnings: 0   failures: 0
E     [ OK ] environment ready for swarm run.
E     
E   assert 0 == 1
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1765/scripts/swarm_env_read... model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n', stderr='').returncode
_____________ test_readiness_script_matches_read_env[sparse-slots] _____________
tests/swarm/test_t2_env_contract.py:350: in test_readiness_script_matches_read_env
    assert text in result.stdout, output
E   AssertionError: == MultiModelSwarm environment readiness ==
E        (OPS-002 preflight — see docs/swarm/env-readiness.md)
E     
E     [ OK ] Python 3.11 (>= 3.10) via 'python3'.
E     [ OK ] UV present (uv 0.0.0 (stand-in)).
E     [ OK ] httpx importable ('uv run python -c "import httpx"').
E     [ OK ] Click importable ('uv run python -c "import click"').
E     [ OK ] Rich importable ('uv run python -c "import rich"').
E     [ OK ] tmux present (enables 'swarm run --detached').
E     [ OK ] T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, 3 model slot(s)).
E     
E     -- summary --
E        warnings: 0   failures: 0
E     [ OK ] environment ready for swarm run.
E     
E   assert '2 usable model' in '== MultiModelSwarm environment readiness ==\n   (OPS-002 preflight — see docs/swarm/env-readiness.md)\n\n[ OK ] Pytho...2ProxyKey, 3 model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n'
E    +  where '== MultiModelSwarm environment readiness ==\n   (OPS-002 preflight — see docs/swarm/env-readiness.md)\n\n[ OK ] Pytho...2ProxyKey, 3 model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n' = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1765/scripts/swarm_env_read... model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n', stderr='').stdout
_________ test_readiness_script_fails_when_package_cannot_be_imported __________
tests/swarm/test_t2_env_contract.py:378: in test_readiness_script_fails_when_package_cannot_be_imported
    assert result.returncode == 1, output
E   AssertionError: == MultiModelSwarm environment readiness ==
E        (OPS-002 preflight — see docs/swarm/env-readiness.md)
E     
E     [ OK ] Python 3.11 (>= 3.10) via 'python3'.
E     [ OK ] UV present (uv 0.0.0 (stand-in)).
E     [ OK ] httpx importable ('uv run python -c "import httpx"').
E     [ OK ] Click importable ('uv run python -c "import click"').
E     [ OK ] Rich importable ('uv run python -c "import rich"').
E     [ OK ] tmux present (enables 'swarm run --detached').
E     [ OK ] T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, 1 model slot(s)).
E     
E     -- summary --
E        warnings: 0   failures: 0
E     [ OK ] environment ready for swarm run.
E     
E   assert 0 == 1
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1765/scripts/swarm_env_read... model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n', stderr='').returncode
@@ raw 90-99 sha256=e3173e231f054c5d2d411673a8cdf20c1f26eb4b6bc6463c4d8dfdff67cc012a
=========================== short test summary info ============================
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[blank-credentials]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[missing-address]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[white-space-slots]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_falls_back_to_plain_python
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[enough-models]
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[skipped-models-only]
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[sparse-slots]
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_fails_when_package_cannot_be_imported
4 failed, 4 passed, 13 deselected, 1 warning in 3.91s
