f19f2c97578138665d2d6c9f6fa22cc8532f36cb tree=f4ff67226c2b197aaa694c7a5890c46212949ef6

F1.1 resolved
F1.2 resolved

T15.AC1 met: `.gitignore:93`, `.gitignore:94`, `tests/evidence/test_gitignore_evidence.py:26`
T15.AC2 met: `tests/evidence/test_gitignore_evidence.py:49`, `src/superclaude/cli/evidence/spool.py:154`
T15.AC3 met: `scripts/precommit_dev_evidence_guard.sh:13`, `tests/evidence/test_precommit_hook.py:38`
T15.AC4 met: `.pre-commit-config.yaml:152`, `tests/evidence/test_gitignore_evidence.py:33`
T15.AC5 met: `.pre-commit-config.yaml:140`

F2.1 sev=blocking trigger=B2 ac=scope at=scripts/precommit_dev_evidence_guard.sh:21 anchor=Makefile:8 chk=n,y,n,n family=hook-recovery-message fix=Drop "or make install" from the message and tell the user to run `uv sync` only first=A2 origin=fix-induced: The blocking message says either `uv sync` or `make install` will provide this checkout's environment. `make install` only runs `uv pip install -e ".[dev]"`, which does not create `.venv`. In a fresh checkout it should stop with "No virtual environment found", or install into some other active environment, and the hook stays blocked.

F2.1 resolved
