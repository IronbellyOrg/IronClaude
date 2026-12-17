dd91ef4d48a6caa4f74ef851a9a25e8d677ea6fe
family: must-survive-fidelity
defect form: a must-survive row that restates the words a test reads in its own words, so a reader cannot tell which required words carry their own literal backticks (the test source quotes them as "`works`", "`not run`", "`not applicable`").
command: grep -nF -e '"`works`"' -e '"`not run`"' -e '"`not applicable`"' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md
before: in the attempt-3 file the literal quoted forms (with the Python quote marks) appear on no line; the words appear only as plain code spans on lines 65,66,69.
coupled sites: the claim cells of the real-host row (words without backticks), the base-branch row (backticks around origin/<branch>), and the template-offer row for not run and not applicable.
after: the quoted forms with their backticks now appear in the Exact text cell of the launch-contexts row on line(s) 67 of the rebuilt file, and the claim cell of that row names the three words that carry backticks.
