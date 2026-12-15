89fb73c6d371d5c4fd0395f8c9646a8f81037166
family: count-record (covers review r1-1, finding F1.1)
defect form: the matters or notes count of a read in the ledger or in t14-reads.md differs from the graded item lines of its saved raw reply.
command: grep -n -i -E -e 'links\.md \| 3|links 6|links\.md read 3|links 7' -- .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t14-reads.md
before-output (cut to 210 characters per line):
.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:61:| links.md | 3 | 6 | 5 | 11 | as above |
.dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t14-reads.md:22:| links.md | 3 | `t14-links-read3.md` | 6 | 5 | the card word rule; the path and identifier rules; a rerun with no pair leaves
.dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t14-reads.md:52:- No ref ended on a read with `matters` 0. All six reached the cap of 3 reads. The `matters` of read 3 (assign 4, dependencies 2, themes 6, links 6, review 4, cards 4)
coupled sites (other lines that state or depend on the rule being fixed):
- .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:61 (the links.md read 3 row)
- .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t14-reads.md:22 (the links.md read 3 row) and :52 (the sentence that lists the read 3 counts of the six refs)
- the other 17 rows were counted by script against their raw replies and agree
after-output (re-run after the fix pass, cut to 210 characters per line):
after: .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:61:| links.md | 3 | 7 | 5 | 12 | as above |
after: .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t14-reads.md:22:| links.md | 3 | `t14-links-read3.md` | 7 | 5 | the card word rule; the path and identifier rules; a rerun with no pair leaves
after: .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t14-reads.md:52:- No ref ended on a read with `matters` 0. All six reached the cap of 3 reads. The `matters` of read 3 (assign 4, dependencies
