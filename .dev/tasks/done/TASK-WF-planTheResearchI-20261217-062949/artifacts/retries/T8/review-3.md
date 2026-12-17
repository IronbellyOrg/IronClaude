7b987ab9cdd1a272195756fbcf6630b2228bdaf3 2f72b7c1372727db6a20fea7950b64fbec61ddd1

AC marks (reviewer, verbatim summary): T8.AC1 met (T8.AC1@.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md:1, large-variant-c.md:1); T8.AC2 met (T8.AC2@.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-incumbent.md:26); T8.AC3 met (T8.AC3@.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md:1).

F4.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent-vs-as-merged.md:9 anchor=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-incumbent.md:7 chk=n,y,n,n family=false-difference-claim fix=in write_as_merged in tools/render.py, make row 1.3 list only the uncited body lines that are really missing from the rendering (leave out lines 1, 3, 8, 15, 18, 21, 32, 39 and 42, which are headings the rendering repeats word for word), or change its wording to cited by no fact-sheet row and drop that the rendering therefore leaves out; then render again covers="say how the incumbent rendering differs from it" first=A3 origin=new: Row 1.3 of the comparison note is tagged as counted. It says the rendering leaves out body lines 1, 3, 8, 9, 10, 11, 12, 13, 15, 18, 21, 22, 23, 26, 32, 39, 40, 42, 43, 47 and 49. Nine of them are headings that the incumbent rendering contains word for word: # Pull Request (body line 1, rendering line 5) and ## Summary (body line 3, rendering line 7), plus Changes, Related Issues, the skill heading, Checklist, Testing Methods, Screenshots and Notes. Row 1.6 of the same note says 9 lines are identical in both texts, which contradicts row 1.3. Row 1.8's opinion, The rendering loses the body lines of row 1.3, rests on that false list. The cause is in render.py: it builds the list from the sheet's citations alone and never compares it with the rendering.

F1.1 resolved
F1.2 resolved
F2.1 resolved
F3.1 resolved
F4.1 resolved
