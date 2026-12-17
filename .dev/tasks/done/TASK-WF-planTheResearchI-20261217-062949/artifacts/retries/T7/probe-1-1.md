7b741b1dcf720e68eda0e691eb62f44350e606fe
family: preregistration-timeline
defect form: a row or heading that claims all selection rules predate every fetch while another row records a rule fixed after the fetch of pull request 1175.
command: grep -nE -e 'before any' -e 'after pull request 1175' -e 'before the first fetch' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples/selection.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples/selection.md
before: the section 1 heading, row 1.1 and row 1.8 hit.
coupled sites: the evidence cells of rows 1.3 to 1.7 and the claim of row 2.10 say the rules were fixed before the candidates were viewed; they stay true because rows 1.3 to 1.7 were written before the fetch of pull request 1175 at 2026-12-17T07:36:09Z.
after: the heading now says before the candidate lists were fetched, row 1.1 says rows 1.2 to 1.7 predate the first fetch and row 1.8 follows the fetch of pull request 1175, and its evidence names the three time files (07:36:07Z, 07:36:09Z and 07:36:24Z).
