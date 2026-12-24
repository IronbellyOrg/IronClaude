857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c
A3 r3-1 F3.1 minor scripts/ci_selection.py:546 ac=T1.AC3 n,n,n,n With one sub-folder per lane, the duplicate-test error gives only the two file names, which repeat across lane folders, so it does not say which folder is at fault.
A3 r3-1 F3.2 minor scripts/ci_selection.py:573 ac=T1.AC2 n,n,n,n On a folder of per-lane sub-folders the written record has an empty commit unless --commit is passed, because only the top folder is searched for record.json (Task 3 covers this).
