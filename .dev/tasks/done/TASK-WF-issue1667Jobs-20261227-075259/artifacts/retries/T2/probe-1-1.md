e3f9b7599468b10fa1c92866a26fb04be3b7ce9a

## sandbox-scope
- defect form: a change to sandbox.py reaches past the setup.patch step
- search: grep -n -F "SandboxError(" .dev/eval-workspaces/exp-autonomy-suite/sandbox.py
- before: sandbox.py:134
- coupled: tests/test_job_build.py
