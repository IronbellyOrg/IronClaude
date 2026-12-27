08d760979cd8e07215941a5aa211fa0d3218c3e6
family=incomplete-search-list form: a list in a note that claims to hold every remaining mention but holds some
search: git grep -n -E "version 8|version: 8" -- docs tests src plugins
before: the note names 3 places; the search finds more
coupled: the sentence "No place states it now" in the same note
family=evidence-owner form: a task evidence capture run with another owner than the plan names
search: grep -l "TASK-WF-part04Source-20261227-080509" over the raw lines of ./artifacts/t2-*.md
before: t2-green, t2-diff and the speed files name the 080509 spool folder
coupled: the same lines in t1 evidence, which belongs to task 1 and is complete
after: the note now lists every place the search finds
after: ./artifacts/t2-green.md and t2-diff.md are saved under the 073112 spool folder; the older files keep their raw lines
