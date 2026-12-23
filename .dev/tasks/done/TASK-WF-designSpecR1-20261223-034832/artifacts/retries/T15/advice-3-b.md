model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T15.AC1 | Not missed: the reviewer marked it met (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/review-2.md:6-6`). | None. Carry over the `.gitignore` lines and their test unchanged. |
| T15.AC2 | Not missed: marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/review-2.md:7-7`). | None. Carry over the test unchanged. |
| T15.AC3 | The exit codes 1 and 0 were marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/review-2.md:8-8`). The attempt failed on the same script's help message (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/review-2.md:12-12`). It offers `make install` (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/attempt-2.diff:59-62`), which only runs `uv pip install` (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/Makefile:6-8`) and needs an environment to exist first (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/README.md:84-85`). No test checked that advice: the missing-environment test only looks for "the commit is blocked" (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/attempt-2.diff:217-220`). | Handle a missing environment in its own early exit that names only `uv sync`. Keep the check call and exit codes 0 and 1. Pin the messages in the tests. |
| T15.AC4 | Not missed: marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/review-2.md:9-9`). | None. Carry over the hook registration and the staging test unchanged. |
| T15.AC5 | Not missed: marked met (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T15/review-2.md:10-10`). | None. Keep the new hook directly after the existing mirror hook. |

differs-by: the script prints environment advice only when `.venv/bin/superclaude` is missing or not executable, and that advice names one command, `uv sync`; the earlier script printed the same two-command advice for every exit code above 1.

steps:
1. Copy these five files from the failed attempt with `git show ced9f6041e959751a98c8fa1582917b34a551d87:<path>`: `.gitignore`, `.pre-commit-config.yaml`, `scripts/precommit_dev_evidence_guard.sh`, `tests/evidence/test_gitignore_evidence.py` and `tests/evidence/test_precommit_hook.py`. Run `chmod +x scripts/precommit_dev_evidence_guard.sh`, because `git show` does not keep the executable bit. Leave the first three of these unchanged except the script: only the script and `test_precommit_hook.py` are edited below.
2. In the script's header comment, change "so a commit never installs or downloads anything" to "so this hook never installs or downloads anything". The script can only speak for itself, not for the other hooks.
3. Replace everything in the script after the `cli=` line with this:
   ```bash
   if [ ! -x "$cli" ]; then
     printf 'dev-evidence-guard: %s is missing or not executable, so the check did not run and the commit is blocked.\n' "$cli" >&2
     printf '   To create it, run uv sync in %s\n' "$root" >&2
     exit 2
   fi

   status=0
   PYTHONPATH="$root/src${PYTHONPATH:+:$PYTHONPATH}" "$cli" evidence check --staged || status=$?

   # 0 allows the commit; every other code blocks it. Above 1 the check reached no decision.
   if [ "$status" -gt 1 ]; then
     printf 'dev-evidence-guard: the check reached no decision (exit %s), so the commit is blocked.\n' "$status" >&2
   fi
   exit "$status"
   ```
   The second message gives no environment advice on purpose. The check also exits 2 when the environment is fine, for example when the policy file is missing (`/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/cli/evidence/cli.py:87-90` and `/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/cli/evidence/cli.py:545-547`), and it prints its own reason.
4. In `test_a_checkout_without_its_own_environment_blocks`, keep the existing assertions. Add that stderr contains `f"run uv sync in {copy.parents[1].resolve()}"` and does not contain `make install`.
5. In `test_a_check_that_cannot_decide_blocks`, keep the existing assertions and add that stderr does not contain `uv sync`.
6. Prove the advice once by hand, not as a test, because it may download packages. In a temporary directory outside the repository, make a fresh clone or export that includes the new script, with no `.venv`, and make sure it is a git repository. Leave `UV_PROJECT_ENVIRONMENT` unset, since it would move the environment elsewhere. Run the script and expect exit 2 with the `uv sync` line. Run exactly `uv sync` in the printed folder, confirm `.venv/bin/superclaude` exists, then run the script again with nothing staged and expect exit 0. If `uv sync` does not create that file, stop and report it instead of rewording the message.
7. Read every comment and printed sentence in the script once more against what the commands do, and correct any that claims more than step 6 or the tests show.
8. Run `uv run pytest tests/evidence`, `make lint` and `make verify-sync`. Confirm that `git ls-files -s scripts/precommit_dev_evidence_guard.sh` shows mode `100755` once the file is staged. I had read-only tools, so I ran none of these commands, including `uv sync`.
