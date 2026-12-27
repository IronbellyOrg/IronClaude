035e839118a5c84199f94026f1b9fc0e315ee75c
family: omitted-rule
defect form: the list names a live rule's lines without saying that the rebuilt review widens or drops that rule
command: grep -n -F -e 'in the task text' -e 'routes to `cannot-verify`' -- .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
before (the same search over the file of the reviewed tree r1-1):
18:- Two routes to `cannot-verify`, an empty diff (lines 113 and 121) and a missing start snapshot with no list of written paths (line 121): left out of the grading function. SPEC.md FR-11: "The case checker shows that the other routes to `cannot-verify` are closed: no empty diff, no missing snapshot and at least one criterion."
28:- The cap on inherited text (line 166) is computed from the line sets of the diff: a finding with a file and a line is on text of the task when one of its lines was added. The escape "a task-added sentence depends on it" is left out; only a `covers=` quote that is present byte for byte in the task text lifts the cap (line 140).
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md the sections Rules left out and Rules reduced (the hits and one new line in each); .dev/eval-workspaces/exp-find-then-disprove/ftd/grade.py is read only (its quote check and its outcome are what the list describes)
after:
18:- Two routes to `cannot-verify`, an empty diff (lines 113 and 121) and a missing start snapshot with no list of written paths (line 121): left out of the grading function. SPEC.md FR-11: "The case checker shows that the other routes to `cannot-verify` are closed: no empty diff, no missing snapshot and at least one criterion."
29:- The cap on inherited text (line 166) is computed from the line sets of the diff: a finding with a file and a line is on text of the task when one of its lines was added. The escape "a task-added sentence depends on it" is left out; only a `covers=` quote that is present byte for byte in the task text lifts the cap (line 140).
family: false-rule-statement
defect form: a sentence of the list states a live rule differently from the live file
command: grep -n -F -e 'Only two origins' -- .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
before (the same search over the file of the reviewed tree r1-1):
14:- The origins `late` and `fix-induced` and the fields `first=` and `origin=` (lines 148-172): left out. They are read from earlier reviewed trees and fix passes. Only two origins are rebuilt: text that existed before the task (`inherited`, line 166) and a finding without a usable place (`unknown`, line 170).
coupled sites: none in .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md beyond the hit
after:
family: false-reader-statement
defect form: a sentence of the list says the reply reader does something that ftd/reply.py does not do in that form
command: grep -n -F -e 'without starting with the id' -- .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
before (the same search over the file of the reviewed tree r1-1):
36:- Plan decision 13: a line that starts with a finding id and holds no known key is ignored when the reply holds a finding line with that id, and makes the reply unparseable (`finding-no-answers`) when it holds none. Finding ids wrapped onto the lines after an unmet mark belong to that mark. A line that holds a finding id and a `chk=` key without starting with the id is also `finding-no-answers`.
coupled sites: none in .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md beyond the hit; .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py is read only
after:
family: false-limit
defect form: a known limit is stated wider than what ftd/grade.py misses
command: grep -n -F -e 'code marks around the path only' -- .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
before (the same search over the file of the reviewed tree r1-1):
45:- A mark's citation with code marks around the path only (a path in backticks, then `:12`) is not read, and a mark with no other citation gives `mark-no-citation`.
48:- A forbidden path in an anchor with code marks around the path only (the path in backticks, then `:1`) is not seen and does not give `cannot-verify`.
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md two hits: the limit of the grading function (the defect) and the limit of a mark's citation (a different, correct sentence, not edited); .dev/eval-workspaces/exp-find-then-disprove/ftd/grade.py is read only
after:
47:- A mark's citation with code marks around the path only (a path in backticks, then `:12`) is not read, and a mark with no other citation gives `mark-no-citation`.
50:- A forbidden path in an anchor with code marks around the path only (the path in backticks, then `:1`) is not seen, and does not give `cannot-verify`, when the forbidden folder stands directly after the opening backtick (the path starts with `.dev/troubleshoot/`, `.dev/implement/` or `artifacts/retries/`). When a `/` stands before the folder, as in a path that starts with `./`, it is seen.
