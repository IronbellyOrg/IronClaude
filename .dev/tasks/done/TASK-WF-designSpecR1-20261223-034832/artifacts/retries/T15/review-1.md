f19f2c97578138665d2d6c9f6fa22cc8532f36cb tree=b9b19fd19ba11b485836c26ea9da9b242089e1a1

T15.AC1 met: `.gitignore:94` `.gitignore:89` `tests/evidence/test_gitignore_evidence.py:26` `tests/evidence/test_gitignore_evidence.py:37`
T15.AC2 met: `tests/evidence/test_gitignore_evidence.py:49` `src/superclaude/cli/evidence/spool.py:150`
T15.AC3 unmet (F1.1): `scripts/precommit_dev_evidence_guard.sh:10` `.gitignore:178` `tests/evidence/test_precommit_hook.py:22`
T15.AC4 met: `.pre-commit-config.yaml:150` `.pre-commit-config.yaml:157` `tests/evidence/test_gitignore_evidence.py:33`
T15.AC5 met: `.pre-commit-config.yaml:140`

F1.1 sev=blocking trigger=B1 ac=T15.AC3 at=scripts/precommit_dev_evidence_guard.sh:10 anchor="allows a compliant summary" chk=y,n,n,n family=hook-uv-run fix=Stop depending on `uv.lock` (use `--no-sync` instead of `--frozen`), fail closed if this checkout's own environment has no `superclaude` so an older copy on PATH is never used, and add a hook test for a checkout with no `uv.lock`. covers="with exit code 1 and 0" first=A1 origin=new: `--frozen` makes uv exit with an error when `uv.lock` is missing. That file is ignored by git, is not in this worktree's git index, and `make install` does not create it. In a fresh clone or worktree set up that way, the hook blocks every commit touching `.dev/`, including compliant summaries, until someone runs `uv sync`.
F1.2 sev=blocking trigger=B3 ac=scope at=scripts/precommit_dev_evidence_guard.sh:10 anchor="no network call from the new code" chk=n,n,y,y family=hook-uv-run fix=Run uv with `--no-sync` so a commit never downloads or installs packages, keeping the fail-closed rule from F1.1. covers="No git history rewrite, no new storage service, no network call from the new code" first=A1 origin=new: without `--no-sync`, `uv run` syncs the checkout's `.venv` before running the check. On a missing or out-of-date environment, a commit then installs or changes packages and can fetch them from the package index.
