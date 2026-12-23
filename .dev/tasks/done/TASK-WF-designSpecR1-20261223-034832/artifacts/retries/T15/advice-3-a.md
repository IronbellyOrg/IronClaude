model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T15.AC1 | Not missed: the reviewer marked it met (`review-2.md:6-6`). | None. Reuse the `.gitignore` lines and the test from the failed attempt (`attempt-2.diff:9-10`, `attempt-2.diff:95-115`). |
| T15.AC2 | Not missed: marked met (`review-2.md:7-7`). | None. Reuse the test (`attempt-2.diff:118-126`). |
| T15.AC3 | The exit codes were marked met (`review-2.md:8-8`). The attempt failed on the script's printed help (`review-2.md:12-12`). The message offers `make install` (`attempt-2.diff:61-61`), but that target only runs `uv pip install -e ".[dev]"` (`Makefile:6-8`), which needs an environment to exist already (`README.md:84-84`). The same help is also printed for every exit code above 1 (`attempt-2.diff:58-62`). That includes a missing rules file (`src/superclaude/cli/evidence/cli.py:87-90`, `src/superclaude/cli/evidence/cli.py:545-547`), which is not an environment problem. | Give the missing-environment case its own message that names only `uv sync`. All other failures get a message with no repair command. Exit codes 0, 1 and 2 stay the same. |
| T15.AC4 | Not missed: marked met (`review-2.md:9-9`). | None. Reuse the hook registration (`attempt-2.diff:22-31`). |
| T15.AC5 | Not missed: marked met (`review-2.md:10-10`). | None. The new hook block goes after the mirror hook, so line 140 does not move. |

differs-by: The repair instruction is printed only when this checkout has no runnable `.venv/bin/superclaude`, and it names only `uv sync`; every other failure says the commit is blocked and gives no repair command.

steps:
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
