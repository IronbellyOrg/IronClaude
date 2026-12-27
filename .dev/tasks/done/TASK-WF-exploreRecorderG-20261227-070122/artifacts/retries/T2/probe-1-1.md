c3d4fb89f54db5db8d6cf554f75d6f3f1ae90440

## estimate-as-cause, compaction-bound
Defect form: a size nobody counted is shown as part of the difference.
Command: grep -nE 'estimate|368,461|5,969|3,718,099|5,550|at most|compaction' .dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
Before: hit lines 59, 63, 64, 73.
Coupled sites: line 59 (the call), line 73 (what the counts support).

## no-run-log
Defect form: a statement about a run with no saved output, not said to be so.
Command: grep -nE 'checked again|Exit code|Skip counts|newest' .dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
Before: hit lines 11, 12, 82.
Coupled sites: lines 12 and 82.
after: estimate-as-cause, compaction-bound hit lines 59 61 70 
after: no-run-log hit lines 11 12 79 
