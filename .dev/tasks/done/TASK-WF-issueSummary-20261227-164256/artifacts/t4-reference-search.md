# Reference search before deleting src/superclaude/__version__.py

Search 1: `git grep -n -F '__version__.py' -- . ':!.dev' ':!.claude-audit'`

No output (exit 1): nothing names the file.

Search 2: `git grep -n -E 'from \.__version__|superclaude\.__version__' -- . ':!.dev' ':!.claude-audit'`

```text
docs/testing/master-51f0c9a1/c-e2e-run.sh:99:  run "$E" "$VENV_PY" -I -c "import sys; sys.path.insert(0, '$SRC'); import superclaude; print(superclaude.__version__, superclaude.__file__)"
docs/testing/master-51f0c9a1/c-e2e-transcript.txt:908:+ <worktree>/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic61-e2e.<random>/upgrade-610/seed-v6.1.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/master-51f0c9a1/c-e2e-transcript.txt:1948:+ <worktree>/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic61-e2e.<random>/upgrade-500/seed-v5.0.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.0.0/c-e2e-run.sh:137:run "$S2" "$VENV_PY" -I -c "import sys; sys.path.insert(0, '$V500'); import superclaude; print(superclaude.__version__, superclaude.__file__)"
docs/testing/v6.0.0/c-e2e-transcript.txt:923:+ <worktree>/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic6-e2e.<random>/upgrade/v500/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.0/c-e2e-run.sh:99:  run "$E" "$VENV_PY" -I -c "import sys; sys.path.insert(0, '$SRC'); import superclaude; print(superclaude.__version__, superclaude.__file__)"
docs/testing/v6.4.0/c-e2e-transcript.txt:927:+ /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic64-e2e.thRjUEV6/upgrade-610/seed-v6.1.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.0/c-e2e-transcript.txt:2000:+ /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic64-e2e.thRjUEV6/upgrade-500/seed-v5.0.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.1/c-e2e-run.sh:100:  run "$E" "$VENV_PY" -I -c "import sys; sys.path.insert(0, '$SRC'); import superclaude; print(superclaude.__version__, superclaude.__file__)"
docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:932:+ /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic641-e2e.N4NbzJ27/upgrade-610/seed-v6.1.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:2008:+ /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic641-e2e.N4NbzJ27/upgrade-500/seed-v5.0.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt:3486:+ /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic641-e2e.N4NbzJ27/upgrade-640/seed-v6.4.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.1/c-e2e-transcript.txt:932:+ /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic641-e2e.jTak7KfS/upgrade-610/seed-v6.1.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.1/c-e2e-transcript.txt:2008:+ /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic641-e2e.jTak7KfS/upgrade-500/seed-v5.0.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
docs/testing/v6.4.1/c-e2e-transcript.txt:3486:+ /home/coder/workspaces/worktrees/IronClaude/release-6-4-1/.venv/bin/python -I -c import sys; sys.path.insert(0, '/tmp/ic641-e2e.jTak7KfS/upgrade-640/seed-v6.4.0/src'); import superclaude; print(superclaude.__version__, superclaude.__file__)
src/superclaude/cli/doctor.py:413:        version = superclaude.__version__
src/superclaude/cli/review/decide/pipeline/run.py:109:        "module_version": superclaude.__version__,
tests/observe/test_view.py:769:        superclaude.__version__,
```

Every hit reads the attribute `superclaude.__version__`, which `src/superclaude/__init__.py` defines (6.5.0). None imports the deleted module, so nothing needs updating.
