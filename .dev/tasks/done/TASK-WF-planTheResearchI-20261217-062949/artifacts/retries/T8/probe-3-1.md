7b987ab9cdd1a272195756fbcf6630b2228bdaf3
family: false-difference-claim
defect form: a claim of the difference note that the rendering leaves out or lacks a body line or feature that the rendering in fact holds word for word.
command: grep -nE -e 'leaves out' -e 'therefore' -e 'lacks' -- .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md
before: 2 lines hit: row 1.3 (leaves out and therefore) and row 1.4 (lacks); the judgment row 1.8, which says the rendering loses the body lines of row 1.3, rests on row 1.3 and has no hit of its own.
coupled sites: the comparison rows that count body lines and headings (rows 1.2, 1.4, 1.6 and 1.7) and the judgment row 1.8; the README of this folder cites no row of the note.
after: the same command prints 1 line, row 1.5 (formerly row 1.4), whose statement that the body lacks the four group headings of the Checklist is true; row 1.3 now lists only the uncited body lines that are absent from the rendering, row 1.4 lists the uncited body lines that the rendering repeats word for word, and the judgment row 1.9 rests on rows 1.2 to 1.8.
