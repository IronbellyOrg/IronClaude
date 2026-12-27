ac81e9dc9f17c563dc284a5a2773a10902484a5f
family: readme-claims-beyond-run
defect form: a README sentence about the run of 23:09 UTC states something the captured run does not show (a figure of another measurement, an explanation of an error name, a detail of how the run was started).
command: grep -n -F -e '23:09' -e 'low priority' -e 'of that' -e 'no call that wrote it' -e '1.9 GB' .dev/eval-workspaces/exp-cost-recording/README.md
before:
.dev/eval-workspaces/exp-cost-recording/README.md:19: "of that" in the entry on `merge_calls` (not about the run)
.dev/eval-workspaces/exp-cost-recording/README.md:45: "by the time of that read" in the `main(argv)` entry (not about the run)
.dev/eval-workspaces/exp-cost-recording/README.md:102: "In the run of 23:09 UTC ... rejected with `UnmatchedRecord` for a start line; which form their sessions used was not looked up" (says only what the output shows)
.dev/eval-workspaces/exp-cost-recording/README.md:106: the defects: "(a start line of a task with no call that wrote it)", "at low priority", "of that, reading ... about 150 to 180 seconds and about 1.9 GB of memory"
.dev/eval-workspaces/exp-cost-recording/README.md:107: "of that check" in the entry on exit code 139 (states the cause as the cause file does)
coupled sites: README.md:102 names the same run and must stay within the run's output; README.md:107 rests on the cause file of Task 2, not on this run.
after: README.md:19, :45, :107 unchanged (not about the run)
after: README.md:102 unchanged
after: README.md:106 now reads 'all with `UnmatchedRecord` for a start line (`kind=start`)' and 'The run took 316 seconds and ended with exit code 0.'; the words 'at low priority' and the figures of the other measurements are gone
