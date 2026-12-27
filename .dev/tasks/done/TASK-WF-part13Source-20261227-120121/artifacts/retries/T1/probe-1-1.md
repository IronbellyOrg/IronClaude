c01e799b6ab6661ac8c6790985b6bfe53691f2db
family=test-harness-timeout: a new test uses a wait limit other than the one the task text states
search: grep -n "_spd_once(HOOK" tests/hooks/test_launch_level_guard.py
before:
1353:    seconds, result = _spd_once(slow, b"", env, timeout=120)
3324:    seconds, result = _spd_once(HOOK, stdin, env, timeout=120)
coupled: task text of Task 1 and Task 2 (timeout values); _spd_once default 10 at its definition
after:
5:1353:    seconds, result = _spd_once(slow, b"", env, timeout=120)
11:3325:    wait = 120 if command.startswith('git add "') else 60
12:3326:    seconds, result = _spd_once(HOOK, stdin, env, timeout=wait)
