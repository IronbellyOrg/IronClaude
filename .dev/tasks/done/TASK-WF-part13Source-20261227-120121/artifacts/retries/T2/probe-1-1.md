c01e799b6ab6661ac8c6790985b6bfe53691f2db
family=timed-input-size: a timed input is shorter than the size the task states
search: grep -n "_LONG_WORD\[" tests/hooks/test_launch_level_guard.py
before:
3378:        ('git add "' + _LONG_WORD[:60_000] + '"', 0),
3379:        ('git add "' + _LONG_WORD[:60_000], 2),
coupled: the timing script rows; the deadline five-command case keeps 60,000 because the task states 60,000 there
after:
3314:        "git -C " + _LONG_WORD + " add x" + _FORCE_PUSH,
3315:        _LONG_WORD + " git add x" + _FORCE_PUSH,
3378:        ('git add "' + _LONG_WORD + '"', 0),
