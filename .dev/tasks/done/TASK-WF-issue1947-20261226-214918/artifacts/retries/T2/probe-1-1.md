6e21c8ae3c46c82d66d0d411dd9c09f22fdb0228
family: cause-evidence-memory
defect form: a statement about memory use in delivered text that rests on a figure read from the wrong process (the watcher of run B took the first process whose command line held the module name, which was the starter, not the Python process).
command: grep -n -i -e 'memory' -e 'rss' -e ' KB' -e ' MB' .dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-cause.md .dev/eval-workspaces/exp-cost-recording/README.md .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py
before:
.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-cause.md:9: "a crash by memory fault" (names the kind of crash, not a memory figure)
.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-cause.md:21: the defect: "Memory is not the cause: the largest memory use seen was 36132 KB in run B and about 40 MB in run A."
.dev/tasks/to-do/TASK-WF-issue1947-20261226-214918/artifacts/t2-cause.md:26: the input sizes in MB (file sizes on disk, not memory use)
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:378: a code comment "kept in memory only" (not a figure)
coupled sites: none in the README or the code. The run table of t2-cause.md has no memory column. The sentence at line 21 is the only statement that depends on the wrong figure.
after: t2-cause.md:9 unchanged (kind of crash)
after: t2-cause.md:21-28 the sentence replaced: the watcher figures are named as unusable, and the peak measured inside the Python process (1927720 KB, reading step) is given with its reasoning
after: t2-cause.md:33 input sizes unchanged; sessions.py:378 unchanged
