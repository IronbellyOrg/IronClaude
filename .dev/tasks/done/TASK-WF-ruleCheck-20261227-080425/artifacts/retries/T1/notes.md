5b71a6e09bf4432ad721bb28de2efb8785862fa7
A1 r1-1 F1.1 minor .dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py:38 ac=T1.AC1 n,n,n,n The last-line test uses counts that only rise, so code that took the largest copy within a file would pass it too.
A1 r1-1 F1.2 minor .dev/eval-workspaces/exp-cost-recording/expcost/savedsum.py:1 ac=T1.AC3 n,n,n,n The failing run was made after the module was written: the tests were written first, the first capture command was refused (unknown kind) and ran nothing, the module was written, then moved aside for the failing run and put back.
