pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 15: Ignore the spool and add the pre-commit hook
Acceptance criteria:
- `git check-ignore` matches `.dev/evidence/x/y.log` and does not match `.dev/tasks/pkg/artifacts/t1.log`; the test also pins the existing re-allow lines so a later removal fails.
- With the root `.gitignore` line removed in a fixture, the spool's own `.gitignore` still ignores the folder.
- The hook script refuses a staged raw log of 400 KiB under `.dev/tasks/` and allows a compliant summary, with exit code 1 and 0.
- A mechanical guard catches the bulky file at the pre-commit stage and `.dev/tasks/` stays always staged by `git add .dev/tasks`.
- Start state: none, launch path unchanged: .pre-commit-config.yaml:140
Steps:
1. Restore these files from the failed attempt with `git show ced9f6041e959751a98c8fa1582917b34a551d87:<path>`: `.gitignore`, `.pre-commit-config.yaml`, `tests/evidence/test_gitignore_evidence.py`, `tests/evidence/test_precommit_hook.py` and `scripts/precommit_dev_evidence_guard.sh`. Run `chmod 755` on the script, because redirected `git show` output loses the executable bit. Check that the diff of the first two files against the start snapshot shows only the additions in `attempt-2.diff:9-10` and `attempt-2.diff:22-31`.
2. Replace the whole script with this text:
   ```bash
   #!/usr/bin/env bash
   # Refuse bulky evidence among the staged files. The command in this checkout's own .venv
   # is called directly: a `superclaude` on PATH may be older and have no `evidence` command,
   # and a plain `uv run` could install packages during a commit.
   set -euo pipefail

   # This script's checkout, not the current directory's, holds the command to run.
   root="$(cd -P "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
   cli="$root/.venv/bin/superclaude"

   if [ ! -x "$cli" ]; then
     printf 'dev-evidence-guard: no runnable .venv/bin/superclaude in this checkout, so the commit is blocked.\n' >&2
     printf '   Run uv sync in %s, then commit again.\n' "$root" >&2
     exit 2
   fi

   status=0
   PYTHONPATH="$root/src${PYTHONPATH:+:$PYTHONPATH}" "$cli" evidence check --staged || status=$?

   # Every non-zero exit blocks. Above 1 the command reached no decision, so say so.
   if [ "$status" -gt 1 ]; then
     printf 'dev-evidence-guard: the check reached no decision (exit %s), so the commit is blocked.\n' "$status" >&2
   fi
   exit "$status"
   ```
   Do not bring back two old comments. "With this checkout's code" (`attempt-2.diff:42-42`) is too broad, because the command loads its rules from the installed copy first (`src/superclaude/cli/evidence/cli.py:74-86`). "1 is refuse (its lines are already printed)" (`attempt-2.diff:58-58`) is not always true, because a Python start-up crash also exits 1.
3. In `tests/evidence/test_precommit_hook.py`, change only two tests:
   - In `test_a_check_that_cannot_decide_blocks` (`attempt-2.diff:198-203`), add `assert "uv sync" not in done.stderr`.
   - In `test_a_checkout_without_its_own_environment_blocks` (`attempt-2.diff:206-220`), add `assert f"Run uv sync in {copy.parents[1].resolve()}," in done.stderr` and `assert "make install" not in done.stderr`.
4. Prove the printed instruction once by hand, and do not commit this as a test, because `uv sync` may use the network:
   - Export the index to a new temporary folder with `git checkout-index -a --prefix=<tmp>/`, copy the new script to `<tmp>/scripts/`, and run `git init` there.
   - From `<tmp>`, run the script. Expect exit 2 and the `uv sync` message.
   - Run `env -u VIRTUAL_ENV -u UV_PROJECT_ENVIRONMENT uv sync` there and confirm `.venv/bin/superclaude` now exists.
   - Run the script again and expect exit 0. If `uv sync` does not create that file, stop and report it instead of rewording the message. I had read-only tools, so I have not run this check.
5. Compare every comment and printed sentence in the script, the two configuration comments and the test comments with what the commands really do. Remove any sentence you cannot confirm.
6. Run `uv run pytest tests/evidence`, `make lint` and `make verify-sync`. Also run shellcheck on the script at warning level, as `.pre-commit-config.yaml` sets it. Make no other changes.
differs-by: The repair instruction is printed only when this checkout has no runnable `.venv/bin/superclaude`, and it names only `uv sync`; every other failure says the commit is blocked and gives no repair command.
