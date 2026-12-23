1cf0970803139abefbce6bea10e3e914e7ca2a4c
family: example-row
defect form: the example block of the progress section shows rows or sums that the producer and the renderer cannot give together (a plan changed worktree counted as active, sums over an uncounted package, rows in an order the sort does not give).
command: grep -n -E -e '^PROJECT |^  issue-1[0-9]{3} +stage' -- docs/user-guide/observer.md
before:
158:PROJECT 3 active +?  [#####-----]  5/10 known tasks  open 5  blocked 1
159:  issue-1374              stage 2/3      [######----]   3/5 tasks
160:  issue-1301              stage ?        plan changed
161:  issue-1099              stage 1/3      [#####-----]   2/4 milestones
coupled sites: docs/user-guide/observer.md only; the row order is src/superclaude/contracts/progress.py lines 728 to 735, the activity rule src/superclaude/cli/sweep/probes.py lines 1788 to 1794.
after:
158:PROJECT 2 active +?  [######----]  3/5 known tasks  open 2  blocked 0
159:  issue-1099              stage 1/3      [#####-----]   2/4 milestones
160:  issue-1374              stage 2/3      [######----]   3/5 tasks
161:  issue-1301              stage ?        plan changed
