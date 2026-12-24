d6e85a335c8e5fe80c5ac61327e599c1c7c2fad4
family: recipe-not-runnable
search: grep -n -F -e "from superclaude.cli.review.decide.eval.freeze import" -e "closure = scorer_closure" -- .dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md
before: design-decisions.md:36 and :37 hold the fragment
coupled sites: the sentence that says what the command prints
family: search-result-misrecorded
search: grep -n -E -e "\| no match \|" -- .dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/design-decisions.md
before: design-decisions.md:83, :84, :86 hold no-match rows (the :84 row lists the pattern model)
coupled sites: the decide.md row and the sc-decide-protocol row
after: design-decisions.md:34-40 now holds a runnable command; the decide.md model row is split out at :88
