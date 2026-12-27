a4953a948db31cd28b5d04982f83eb11e5483f94
family git-env: a git call that trusts inherited GIT_ variables
search: grep -n subprocess.run common.py tests/test_common_box.py
.dev/eval-workspaces/exp-proof-checks/common.py:34:    done = subprocess.run(
.dev/eval-workspaces/exp-proof-checks/tests/test_common_box.py:21:        return subprocess.run([*base, *args], check=True, capture_output=True, text=True).stdout.strip()
coupled: none
after: both calls pass env=git_env(): 1 in common.py, 1 in the test
