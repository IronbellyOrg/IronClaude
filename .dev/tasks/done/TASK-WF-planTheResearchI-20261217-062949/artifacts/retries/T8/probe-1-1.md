7b987ab9cdd1a272195756fbcf6630b2228bdaf3
family: unsupported-checklist-tick
defect form: a ticked checklist line whose supporting fact is in the raw PR body or elsewhere but not in the fact sheet of the sample.
command: grep -nE -e '^- \[x\]' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-incumbent.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md
before: the pull request 951 incumbent rendering ticks the rebase line, the tests line and the CI line; the small one ticks the single-purpose and documentation lines; the large one ticks the tests and documentation lines.
coupled sites: the same lines in the variant A, B and C renderings of each sample, README row 1.1, and row 1.4 of pr951-incumbent-vs-as-merged.md which counts the ticks.
family: off-sheet-fact
defect form: a number or a word in a rendering that the fact sheet of the sample does not hold, for example a per-file count or the word largest.
command: grep -nE -e 'Look at first: ' -e 'additions' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-a.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-a.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-a.md
before: the look-at-first lines name 393 additions for validate_scoring.py and 18 additions and 6 deletions for record.sh.
coupled sites: the same Look at first text in variants B and C of the sample, the single-purpose tick notes of the small sample (one purpose per the body) and the test note of the small sample (the body adds no new test).
after: unsupported-checklist-tick: the pull request 951 renderings no longer tick the rebase line, so only lines with a sheet fact are ticked.
after: off-sheet-fact: the Look at first lines now use only area totals and per-file counts that the fact sheets hold, and the word largest is gone; the small sample tick note and test note were reworded to sheet wording.
