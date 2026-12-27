argv: uv run ruff check .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_probe_grader.py
exit code: 1
result: fail
complete: yes
summary: kind=lint kept=28 of=28 truncated=no
raw: .dev/evidence/TASK-WF-canaryProbeOfCan-20261226-234156/t1-lint-20261226T234842Z-494a1193.log sha256=494a1193f7d7e1b9a30b7393fe9d006f09985582f71068921e53767500c35c90 bytes=1189 lines=28 redactions=0
@@ raw 1-28 sha256=494a1193f7d7e1b9a30b7393fe9d006f09985582f71068921e53767500c35c90
I001 [*] Import block is un-sorted or un-formatted
   --> .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py:272:5
    |
270 |   def live_caller(environ=os.environ):
271 |       """One proxy for all calls, started as `run.py` starts it; yields `call(candidate, prompt)`."""
272 | /     import sandbox
273 | |
274 | |     from superclaude.cli.review.decide.eval import proxy
275 | |     from superclaude.cli.review.decide.eval.runner_env import build_call_env, redact, resolve_upstream, settings_file
    | |_____________________________________________________________________________________________________________________^
276 |
277 |       upstream = resolve_upstream(None, environ, settings_file(environ))
    |
help: Organize imports
    |
274 |     from superclaude.cli.review.decide.eval import proxy
    -     from superclaude.cli.review.decide.eval.runner_env import build_call_env, redact, resolve_upstream, settings_file
275 +     from superclaude.cli.review.decide.eval.runner_env import (
276 +         build_call_env,
277 +         redact,
278 +         resolve_upstream,
279 +         settings_file,
280 +     )
281 |
    |

Found 1 error.
[*] 1 fixable with `--fix`.
