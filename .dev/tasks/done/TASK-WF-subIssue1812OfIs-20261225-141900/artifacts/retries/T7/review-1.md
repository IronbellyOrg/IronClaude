25c5f56c6dc63614ed3cda5c15f41571b588ab53 8fa519f51124262f88ec3e5a10a7b91164b38ad0
(Written late, during the saved-prompt recovery after the first FINAL: the reviewer's reply of review r1-1 follows word for word, then its finding lines again with the four parent keys.)
**AC marks** (paths are relative to the repository root; `PKG` is `.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900`)

- T7.AC1: met. `.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t7-fail.log:7`, `:14`, `:27`, `:38`, `:52`. The first case fails on 3 instead of 2, the second is accepted, the background parent accepts the job, and the placeholder test passes.
- T7.AC2: met. `.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/t7-pass.log:1`, `:13`, `:14`, `:15`. The listed files ran with 270 passed and 2 declared skips.
- T7.AC3: met. `src/superclaude/cli/swarm/commands.py:1347` (background parent check), `src/superclaude/cli/swarm/commands.py:1921` (run path), `src/superclaude/cli/swarm/preflight.py:1892`, `tests/swarm/test_tmux_detached.py:713`.
- T7.AC4: met. `src/superclaude/cli/swarm/preflight.py:1891`, `src/superclaude/cli/swarm/preflight.py:1902`, `src/superclaude/cli/swarm/commands.py:757`. The first checks and the transport builder apply the same two name filters, so their counts agree.
- T7.AC5: met. `src/superclaude/cli/swarm/preflight.py:1661`, `src/superclaude/cli/swarm/preflight.py:1878`. The change reads no runtime id.

**Findings**

F1.1 ac=T7.AC4 at=tests/swarm/test_model_pool_guard.py:286 anchor="Through the `run` command with `--transport openai_compat`" chk=n,n,n,y family=test-misses-named-flag fix=add `"--transport", "openai_compat"` to the invoke arguments and set the job file's transport kind to `stub`, so the flag is what selects the proxy path: the two `run` command tests never pass the `--transport openai_compat` option that the task names. They set the kind inside the job file instead, so nothing tests that the option is applied before the first checks count the usable names.

F1.2 ac=scope at=src/superclaude/cli/swarm/preflight.py:1692 anchor=src/superclaude/cli/swarm/preflight.py:1891 chk=n,y,n,n family=stale-docstring fix=add to the `pool` description that for `openai_compat` jobs with at least one real name, the default is only the usable names: the `run_preflight` docstring still says `pool` "Defaults to ``job_spec.workers.models``". For a list such as `real-a`, a placeholder, `GLM-5`, `real-b`, the default is now only `real-a` and `real-b`. This sentence was there before the task; the change made it wrong.

F1.3 ac=scope at=src/superclaude/cli/swarm/preflight.py:969 anchor=none chk=n,n,n,n family=unclear-refusal fix=when the given list is not empty, say that names holding `glm` are never used: a job whose names are `GLM-5` and `glm-6` is refused with "Configured model pool is empty", which does not tell the user why their two names were not counted. The task asks for the existing refusal, so this does not block.

There were no earlier blocking findings, so there are no status lines.

Not checked: I ran no tests (read-only), so the pass and fail results come from the saved logs.

F1.1 sev=blocking trigger=B4 first=A1 origin=new ac=T7.AC4 at=tests/swarm/test_model_pool_guard.py:286 anchor="Through the `run` command with `--transport openai_compat`" chk=n,n,n,y family=test-misses-named-flag fix=add `"--transport", "openai_compat"` to the invoke arguments and set the job file's transport kind to `stub`, so the flag is what selects the proxy path: the two `run` command tests never pass the `--transport openai_compat` option that the task names. They set the kind inside the job file instead, so nothing tests that the option is applied before the first checks count the usable names.
F1.2 sev=note trigger=none first=A1 origin=new ac=scope at=src/superclaude/cli/swarm/preflight.py:1692 anchor=src/superclaude/cli/swarm/preflight.py:1891 chk=n,y,n,n family=stale-docstring fix=add to the `pool` description that for `openai_compat` jobs with at least one real name, the default is only the usable names: the `run_preflight` docstring still says `pool` "Defaults to ``job_spec.workers.models``". For a list such as `real-a`, a placeholder, `GLM-5`, `real-b`, the default is now only `real-a` and `real-b`. This sentence was there before the task; the change made it wrong.
F1.3 sev=note trigger=none first=A1 origin=new ac=scope at=src/superclaude/cli/swarm/preflight.py:969 anchor=none chk=n,n,n,n family=unclear-refusal fix=when the given list is not empty, say that names holding `glm` are never used: a job whose names are `GLM-5` and `glm-6` is refused with "Configured model pool is empty", which does not tell the user why their two names were not counted. The task asks for the existing refusal, so this does not block.
