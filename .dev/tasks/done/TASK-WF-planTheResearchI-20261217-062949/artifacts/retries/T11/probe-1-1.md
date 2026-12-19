d9cd885dc9072c6d634c71e8973d47a005097727
family: rendering-cases-dropped
defect form: the recommendation states the rules for not run and not known cases of the renderings, but names none of the concrete cases of any sample.
command: grep -nE -e 'not run' -e 'UNVERIFIED' -e 'Not known' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md
before: section 4 holds only rows 4.9 and 4.10 with these words (the rules), and no row names a concrete case; the other hits are rows 2.7, 3.4, 6.7, 8.1 to 8.3, 9.7, 9.10, 10.4 and the diff text of section 7.
coupled sites: rows 4.9 to 4.11 of section 4, row 6.7 (missing evidence tradeoff), row 10.2 (independent author unknown), and build_recommendation.py which generates all of them.
family: issue-958-placement
defect form: issue 958 is named inside section 9 (automated pull requests and the formatter boundary), and the document has no related-issues section.
command: grep -n -e '958' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py
before: recommendation.md line 233 (row 9.5) and the matching line 159 of build_recommendation.py are the only two hits.
coupled sites: the row numbers 9.6 to 9.10 that follow row 9.5 and the rows that cite them: 11.6, 11.7, 11.12, 11.13 and 12.4 (lines 163, 185, 186, 191, 192 and 199 of build_recommendation.py).
after: rendering-cases-dropped: section 4 of recommendation.md now has rows 4.17 to 4.24 that name the not run, not known and INFERRED rows and the Not known lines of the three variant C renderings, each with a file and line citation; the probe now hits those rows as well.
after: issue-958-placement: the only hits in recommendation.md are rows 13.1 and 13.2 in the new section 13 headed Related issues; section 9 no longer names it, rows 9.6 to 9.10 were renumbered to 9.5 to 9.9 and the rows that cite them (11.6, 11.7, 11.12, 11.13 and 12.4) were updated.
