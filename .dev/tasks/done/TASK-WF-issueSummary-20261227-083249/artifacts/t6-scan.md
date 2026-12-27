# Files the fixed secrets hook would refuse (issue 1788, task 6)

Command: the hook's own pattern, run as `grep -I -l -E` over every tracked and new, not ignored, file (names only).

Result: no file. The wider file types block no existing file.
