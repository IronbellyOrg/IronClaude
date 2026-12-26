11ea541c380b69c5afcac70c28c69599f499bd4a

## family: exit-code-2-meaning

defect form: a text says that exit code 2 means "refused before any session, nothing spent", while the code can also return 2 for an error raised after the sessions ran.
command: grep -n -E -e 'exit code 2|refused before|return 2|SandboxError|ProxyError|RunnerError' -- .dev/eval-workspaces/exp-autonomy-suite/PROOF.md .dev/eval-workspaces/exp-autonomy-suite/run.py
before:
.dev/eval-workspaces/exp-autonomy-suite/PROOF.md:11 (a second launch of the locked cell is refused with exit code 2)
.dev/eval-workspaces/exp-autonomy-suite/PROOF.md:16 (exit code 2 means refused before any session started, nothing spent)
.dev/eval-workspaces/exp-autonomy-suite/run.py:34 (import of RunnerError)
.dev/eval-workspaces/exp-autonomy-suite/run.py:60 (class Refused: "A launch refused before any work (exit code 2)")
.dev/eval-workspaces/exp-autonomy-suite/run.py:423-424 (run_job: raises Refused, SandboxError or ProxyError when refused before any session starts)
.dev/eval-workspaces/exp-autonomy-suite/run.py:502 (main: every Refused, SandboxError, ProxyError, RunnerError and CalledProcessError becomes exit code 2)
.dev/eval-workspaces/exp-autonomy-suite/run.py:504 (return 2)
The grep misses the module text at run.py:7-8 ("2 when it was refused before any work", split over two lines); it was read by hand and states the same rule.
coupled sites: one cause, run.py:502. The three texts (PROOF.md:16, run.py:7-8, run.py:60) and the task text ("Exit codes: 0 finished, 2 refused before any work") all state the rule the code must keep, so the code is changed and the texts stay: in `run_job` the errors of the gateway address, the proxy start and the build of the job folder are turned into `Refused` where they are raised, before any session; `main` no longer catches SandboxError, ProxyError or RunnerError, so the removal of the job folder and the stop of the proxy, which come after the sessions, end with a traceback and exit code 1. `CalledProcessError` stays in `main`: every `git` call that can raise it outside the step guard (the default commit, the build of the job folder, the first hash of the protected files) comes before the first session. PROOF.md:11 is true as it stands (the lock is checked before anything else). PROOF.md:16 gets one more sentence on what any other exit code means. PROOF.md:7 is reworded in the same pass ("the permission prompts off" could be read as permissions bypassed; the reviewer's wording remark, not a finding).
test: tests/test_limits.py, `test_a_refused_build_exits_2_and_an_error_after_the_sessions_does_not`; failing run ./artifacts/t9-red-2.md, passing run of the whole suite ./artifacts/t9-green-2.md.
after: .dev/eval-workspaces/exp-autonomy-suite/PROOF.md:11
after: .dev/eval-workspaces/exp-autonomy-suite/PROOF.md:16
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:34
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:60
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:424
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:447
after: .dev/eval-workspaces/exp-autonomy-suite/run.py:510
