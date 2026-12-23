f19f2c97578138665d2d6c9f6fa22cc8532f36cb

## Family: hook-uv-run

defect form: the hook runs the check through a tool that needs a lock file and may install or fetch packages.

command:

```
grep -n -E -e 'uv |UV_|superclaude' -- scripts/precommit_dev_evidence_guard.sh tests/evidence/test_precommit_hook.py
```

before:

```
scripts/precommit_dev_evidence_guard.sh:3:# `superclaude` on PATH may be older and have no `evidence` command.
scripts/precommit_dev_evidence_guard.sh:10:uv run --project "$root" --frozen --quiet superclaude evidence check --staged || status=$?
scripts/precommit_dev_evidence_guard.sh:15:  printf '   It needs uv (https://docs.astral.sh/uv/) and a synced checkout: run uv sync.\n' >&2
tests/evidence/test_precommit_hook.py:25:    monkeypatch.setenv("UV_NO_SYNC", "1")
tests/evidence/test_precommit_hook.py:48:    # An older `superclaude` first on PATH, which would allow everything, is not used.
tests/evidence/test_precommit_hook.py:49:    stale = tmp_path / "bin/superclaude"
```

coupled sites: .pre-commit-config.yaml hook entry; tests/evidence/test_precommit_hook.py.
after:

```
scripts/precommit_dev_evidence_guard.sh:3:# `superclaude` on PATH may be older and have no `evidence` command. The checkout's own
scripts/precommit_dev_evidence_guard.sh:9:cli="$root/.venv/bin/superclaude"
scripts/precommit_dev_evidence_guard.sh:21:  printf '   It needs the environment of this checkout: run uv sync or make install in %s\n' "$root" >&2
tests/evidence/test_precommit_hook.py:39:    # An older `superclaude` first on PATH, which would allow everything, is not used.
tests/evidence/test_precommit_hook.py:40:    stale = tmp_path / "bin/superclaude"
tests/evidence/test_precommit_hook.py:76:    # a `superclaude` on PATH, which might be old and allow everything.
tests/evidence/test_precommit_hook.py:80:    stale = tmp_path / "bin/superclaude"
```
