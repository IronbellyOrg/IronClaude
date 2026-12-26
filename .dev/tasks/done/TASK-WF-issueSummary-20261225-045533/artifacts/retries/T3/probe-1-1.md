922dd018ded43906acbf214521170df8dc911050
family: comment-ahead-of-code
defect form: a comment or docstring added by this task says who calls check_left_out_records, or how often, and names a caller this tree does not have
command: grep -n -e "read them once" -e "check_left_out_records" scripts/worktree_cleanup.py tests/worktree_cleanup/test_safety.py
before:
scripts/worktree_cleanup.py:2853:    # scans them; the removal and the archive action read them once, to see whether a
scripts/worktree_cleanup.py:2854:    # committed record names one by SHA-256 (check_left_out_records)
scripts/worktree_cleanup.py:3221:    """What ``check_left_out_records`` found.
scripts/worktree_cleanup.py:3262:def check_left_out_records(
scripts/worktree_cleanup.py:5178:    is closed, ``check_left_out_records`` reads the left-out files, and a named file keeps the
scripts/worktree_cleanup.py:5223:        records = check_left_out_records(runner, wt.path, saved.dropped, saved.digests)
scripts/worktree_cleanup.py:5308:                check_left_out_records(runner, wt.path, rewritten, saved.digests), say
coupled sites: scripts/worktree_cleanup.py:5178 (the remove_worktree docstring, which names only the removal and is true); no other line states who calls the check
after:
scripts/worktree_cleanup.py:2853:    # scans them; check_left_out_records reads them afterwards, to see whether a committed
scripts/worktree_cleanup.py:3221:    """What ``check_left_out_records`` found.
scripts/worktree_cleanup.py:3262:def check_left_out_records(
scripts/worktree_cleanup.py:5178:    is closed, ``check_left_out_records`` reads the left-out files, and a named file keeps the
scripts/worktree_cleanup.py:5223:        records = check_left_out_records(runner, wt.path, saved.dropped, saved.digests)
scripts/worktree_cleanup.py:5308:                check_left_out_records(runner, wt.path, rewritten, saved.digests), say
