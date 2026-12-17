78491c1c93edde3b363237ad91acbe00dd39ae0c
family ac1-route-lines (from F1.1, review r1-1)
defect form: a release route in section 4 of the note does not list the guard lines it changes.
command: grep -n -F -e "Guard lines changed" docs/designs/issue-pipeline-guard-g2.md
before: (no output)
coupled sites: section 4 route A and route B paragraphs; the route label wording in sections 1 and 2.
