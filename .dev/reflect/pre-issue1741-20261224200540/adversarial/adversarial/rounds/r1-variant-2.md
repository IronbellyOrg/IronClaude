# Round 1: advocate for variant 2 (qa)

## Position
The one blocker is plan:53: it asks for "no flag" results that the unchanged pattern (plan:22) makes impossible. Card 2 states the empty-literal half exactly. It states too little: the reference forms are affected too.
Checked with made-up values: `null`, `none`, `true`, `false`, `string` (also after "is"), `$TOKEN`, `${TOK}`, `$(cmd)` and `<your-token>` after `token:` are all flagged by today's scanner.

## Steelman of variant 1
It finds the same blocker, also names bare `$NAME`, gives a workable fix (test those in Task 2, plan:78), and adds four Medium points from reading the value rules at plan:35-45 and the limits at plan:108-110. It is the more useful card for repairing the plan.

## Card 2 strengths
- F1 is precise, true as tested, and ties both failures together: the quiet check and the removal check (plan:53).
- It is the only card to notice that the coordinator must confirm the accepted miss (source.md:68). The plan states the limit (plan:110) but no step or line asks for that confirmation. This is a real gap: Medium.
- It says plainly that "no newly flagged" from the trial does not prove "no flag".

## Card 1 weaknesses
- Its fix is too narrow: "drop the empty words and bare `$NAME`". The natural `${NAME}`, `$(cmd)` and `<name>` forms in plan:53 "each reference form" are also already flagged. Only contrived texts stay quiet (`token: "$( x )"`, `token: <a b>`, both tested).
- F2 asks for wording fixes; correct, but Medium only. F3: an implementation that falls back to the unquoted read still reports an unclosed quote; plan:35-36 should say so. Medium.

## Concessions
- Card 2 missed bare `$NAME`, the inaccurate limit list, the unclosed quote and `max_new_token: 4096`.
- Card 2's F2 is mostly about the reviewer brief's matrix, not the plan. Following the plan changes nothing for the route, trial gate, tests-first (plan:31, 52) or caller tests (plan:55). Labelling it Drift in the table is wrong.
- Card 2 offers no fix.

## Shared assumptions
- A-002: REJECT. "Each reference form, also inside a code span" (plan:53) cannot be met with ordinary texts, per the test above. A bare single `$NAME` has no usable text: four or more characters are flagged already, fewer are never reported (plan:39). Fix: move reference-form quiet and removal tests to Task 2 (plan:78, 80). The limit "Missed: a value starting with `$(` or `${`" (plan:108) is also false for plain names, against plan:115 "each true of the finished code".
- A-003: QUALIFY. It can run: the commit exists, `index_line(record)` exists, the saved list has 687 records with title and body. But plan:91 and plan:97 require that no false alarm remains, while plan:110 accepts some false alarms as limits (quoted phrases, code, calls). If a saved issue holds one of those, the pass condition cannot be met without dropping required detection. I counted one such shape (quoted phrase with an early space): 0 saved issues. Other shapes are unchecked, so Medium. Fix: "no false alarm remains outside the limits in Task 4".

## Table
| Point | Right | Grade | Confidence |
|---|---|---|---|
| S-001 | 1 (has fixes) | n/a | 0.8 |
| C-001 | both on the fault; 1 on scope (both too narrow) | Blocking-Decision | 0.95 |
| C-002 | 1 | Medium | 0.85 |
| C-003 | 1 | Medium | 0.65 |
| C-004 | 1 | Medium | 0.8 |
| C-005 | 2 only for the missing confirmation; rest n/a | Medium (confirmation), Note (rest) | 0.7 |
| X-001 | both (they judge different matrices: spec items vs brief's table) | Note | 0.8 |
| X-002 | 1 | Note | 0.75 |
| A-002 | neither (1 closer) | Blocking-Decision (same repair as C-001) | 0.9 |
| A-003 | neither raised it | Medium | 0.7 |
