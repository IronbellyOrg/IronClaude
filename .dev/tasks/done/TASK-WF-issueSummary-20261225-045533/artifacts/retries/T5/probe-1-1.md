48885f3668ab0b7ca249b72120a82507d29c24da
family: premature-deleted-log
defect form: a log line added by this task says a file is deleted before any deletion has happened
command: grep -n -e "deleted although" -e "lifts the protection" scripts/worktree_cleanup.py tests/worktree_cleanup/test_safety.py
before:
scripts/worktree_cleanup.py:5117:                    "left out by --skip and deleted although a committed record names "
tests/worktree_cleanup/test_safety.py:522:            "left out by --skip and deleted although a committed record names it" in out
coupled sites: tests/worktree_cleanup/test_safety.py:522 (the test asserts the log wording); no other line says a file is deleted ahead of the clear
after:
