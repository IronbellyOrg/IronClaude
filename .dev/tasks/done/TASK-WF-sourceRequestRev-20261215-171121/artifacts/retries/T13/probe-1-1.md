74c13df6023e12aa4ea7f7753456cdcc594577a6
family: stop-rule-b2 (covers review r1-1, finding F1.1)
defect form: a code-versus-design conflict recorded as a question for the design owner but not marked `stopped`, as the plan's stop rule (B2) requires.
command: grep -n -i -E -e 'stopped|questions 3|^3\. |^4\. ' -- .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t13-reads.md
before-output (cut to 200 characters per line):
.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:13:3. MAP-19 (Task 13, map read 3): it drops every problem text that contains the letters `dash` (meant to leave wide dashes to MAP-18), so a bare
.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:14:4. `assignee-remove` ruling (Task 13, map read 3): `ruling add` accepts a login that `ongoing.tsv` or the newest live read shows, but the map's
.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:41:Read 1, matters: MAP-19 and the wide dash (R1), MAP-6 as a plain substring test over the whole start text (R3), the runner's "could not read th
.dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t13-reads.md:14:Read 3 of `map.md` still had `matters` items and the cap of 3 reads is reached. They were fixed in the text after re
coupled sites (other lines that state or depend on the rule being fixed):
- .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:13 and :14 (the two question entries, questions 3 and 4)
- .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:28 (the ledger row of map read 3, `left` cell)
- .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:41 (the map.md section paragraph that says the last two are also recorded as questions 3 and 4)
- .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t13-reads.md:14 (the sentence that says two of the read 3 items are put to the design owner as questions 3 and 4) and the read 3 row of its table
after-output (re-run after the fix pass, cut to 200 characters per line):
after: .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:13:3. MAP-19 (Task 13, map read 3): it drops every problem text that contains the letters `dash` (meant to leave wide dashes to MAP-18), so a bare
after: .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:14:4. `assignee-remove` ruling (Task 13, map read 3): `ruling add` accepts a login that `ongoing.tsv` or the newest live read shows, but the map's
after: .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:28:| map.md | 3 | 3 | 1 | 4 | `stopped`: the MAP-19 `dash` filter and the `assignee-remove` intent source (questions 3 and 4, code kept). The 3 `m
after: .dev/brainstorms/20261215-pr1326-strip/drift-sweep.md:41:Read 1, matters: MAP-19 and the wide dash (R1), MAP-6 as a plain substring test over the whole start text (R3), the runner's "could not read th
after: .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t13-reads.md:14:Read 3 of `map.md` still had `matters` items and the cap of 3 reads is reached. They were fixed in the text after re
