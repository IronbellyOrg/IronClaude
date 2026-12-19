205986ba50c7b1d60938b329369ce6df2e147225
family: tag-separation
defect form: a JUDGMENT row whose claim sentence restates a counted or searched result (a count, "none", "returned no", "holds one") that belongs to a MEASURED row.
command: grep -nE -e 'returned no' -e 'holds one' -e 'names none' -e 'does not name' -e 'only at line' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md
before: hits on the claim cells of rows 1.3, 6.2, 6.5, 7.4, 7.5 and 8.6 (and the word all in 7.1).
coupled sites: rows 6.1, 7.1, 8.5 use the words only, all or one in a JUDGMENT claim; rows 8.2 and 8.3 state that nothing was found in the files read for this task.
family: label-accuracy
defect form: rows that call the four files under .github/ISSUE_TEMPLATE four issue forms although config.yml is a settings file.
command: grep -nE -e 'four issue forms' -e 'four internal issue forms' -e 'four files' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md
before: rows 2.8 and 3.7 hold the label.
coupled sites: heading of section 1, row 4.9 (names config.yml as the config file, correct), row 1.5 and the document title (say issue forms in general).
family: baseline-citation
defect form: a fit judgment row in section 6 with no ./artifacts/baseline.md citation.
command: grep -nE '^\| 6\.[0-9] ' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/source-comparison.md
before: rows 6.1 to 6.6 cite ./artifacts/baseline.md, row 6.7 does not.
coupled sites: section 7 rows 7.6 and 7.7 cite no baseline line; the task asks for the baseline citation in the fit statements only.
after: tag-separation: the five-phrase search now prints 1 matching line, row 5.7, which is the MEASURED row where such a result belongs; rows 1.3, 6.1, 6.2, 6.5, 7.1, 7.4, 7.5, 8.5 and 8.6 no longer restate a count or a search result.
after: label-accuracy: the search for four issue forms prints 0 matching lines; rows 2.8 and 3.7 now say three issue forms and the chooser config file.
after: baseline-citation: every row 6.1 to 6.7 now cites ./artifacts/baseline.md; row 6.7 cites ./artifacts/baseline.md:71.
