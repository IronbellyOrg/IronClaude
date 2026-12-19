812f29194e5127312ff102b1b631bd9f82ee6441
A1 r1-1 F1.1 minor src/superclaude/cli/review/decide/eval/harvest.py:1027-1034 ac=T1.AC1 n,n,n,n The --n range check runs after read_pool, so a malformed pool combined with a bad --n exits 1, not 2; the task text does not cover that combination.
A1 r1-1 F1.2 note src/superclaude/cli/review/decide/eval/harvest.py:1033-1034 ac=T1.AC1 n,n,n,n An empty pool makes every --n exit 2 with the message "from 1 to 0".
