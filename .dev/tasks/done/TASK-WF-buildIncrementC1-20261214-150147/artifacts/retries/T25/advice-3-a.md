model: opus family: claude rung: top launch: opus (ladder entry: escalation 1, adviser A, executor tier unknown)
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T25.AC1 | Not missed. Both reviews mark it met (review-1.md:2, review-2.md:2). Frontmatter and the Will Do / Will Not Do lists are right (attempt-2.diff:7-10, attempt-2.diff:85-104). | Keep the frontmatter, the section order and both Will lists byte for byte. Stay at or under 127 lines. |
| T25.AC2 | Not missed. All 32 names appear in both directions (review-1.md:3, attempt-2.diff:72-79). | Keep the name block as it is. The new wait text must name no other E-CLK- string. |
| T25.AC3 | Not missed (review-1.md:4). | Every rewritten line must still avoid dashes, `orca `, the gh words and the src path. |
| T25.AC4 | Met by inspection (review-1.md:5). But the DECISION NEEDED block it checks stated a label set the driver does not always print. attempt-2.diff:62 says that waits holds `preview approval` for any finish. Under --resume, the waits list is built from _WAIT_OF_CODE (iterclick.py:3253-3257, 3654-3657; review-2.md:5). This is the same failure family as F1.3 (review-1.md:7). | Keep a DECISION NEEDED line within 8 non-blank lines of every pausing phrase. Key each wait to a trigger the driver prints, and do not claim which labels the list holds. Rerun test_turn_end_marker.py. |

differs-by: before any wording is written, every sentence in the file that lists things (waits, labels, outcomes, keys, files, exit codes) gets a driver line number that proves it. The DECISION NEEDED line copies the block's printed waits, escalations and next fields instead of the skill naming the labels.

steps:
1. Start from the attempt-2 text (attempt-2.diff:7-104) for every section the reviews passed. Rewrite only the waits section and line 66, then check the other claims in step 6.
2. General rule. Keep attempt-2.diff:60 (a wait is a non-empty waits list, or a stop with exit 5). Exit 5 belongs only to E-CLK-ITERATION-KEY and E-CLK-AMBIGUOUS (data/error-codes.json:119-121 and 170-172). Add: the DECISION NEEDED line quotes the block's waits and escalations exactly as printed, followed by its next command unchanged.
3. Approval bullet. The trigger is a finish or status block whose waits list is not empty and is not the iteration-key ruling. Outcome is awaiting-approval with exit 5, or partial with exit 1 and the waits kept (iterclick.py:3658-3661, 3186-3191). If any label is named, name all four with their cases:
   - preview approval: a --plan-run finish (3653), a --resume finish that has only rulings (3656), and status (3189);
   - push approval, rollover approval and hand-made approval: a --resume finish (3253-3257, 3655).
   Then say the same DECISION NEEDED line serves all of them (the escalation is _NO_APPROVALS, 2921-2923, 3665).
4. Iteration-key bullet. The trigger is the stop E-CLK-ITERATION-KEY with waits ["iteration-key ruling"]. The next command already carries the ruling line (iterclick.py:915-927). A rerun with --ruling also needs --source, --by, --channel and --at (iterclick.py:3737-3744); name them as attempt-2.diff:42 does for a take-over. "No run folder made" (attempt-2.diff:63) has not been checked yet. The key is computed in state.iteration_key (state.py:579-652), and new_run needs that key (state.py:324). Confirm in the intake handler that the stop comes before new_run, or drop the clause.
5. Ambiguity bullet. Under --resume, derive stops with E-CLK-AMBIGUOUS and exit 5. Its waits list is EMPTY, and only the escalations are set (iterclick.py:2163-2170, 2219-2221, 907). So this bullet must rest on the exit 5 / stop-code half of the rule, never on waits. Keep "adopt cannot be recorded in this version" (plan Constraints line 19: ruling add is C-2).
6. Replace "not a wait" in attempt-2.diff:66. This is the same kind of error that is still open. On a --plan-run start, an ambiguous or unmapped finding does not stop (2219-2220), but finish then puts preview approval in waits (3639-3643, 3652-3653). Say instead: it is a finding in part 4 of the preview and leaves the approval wait above, not a stop.
7. Check each remaining claim against one driver line, or loosen it to a pointer to its ref:
   - attempt-2.diff:24, the ITERCLICK line format: grep the print.
   - :39, "until finish ends".
   - :41, "wave 13 uses this form only": in the design, not the driver.
   - :42, next=intake.
   - :47, what S0 does.
   - :51, "the three codes": check against state.CODE_KEYS.
   - Already confirmed, keep: :25 run-id shape (state.py:312-321), :43 one status file (iterclick.py:3201-3204), :56 contract only on --plan-run (iterclick.py:934-951), :83 ten keys and five outcomes (iterclick.py:662-671 plus run and stop at 901-911; outcomes at 913, 3185-3193, 3659-3663).
8. Run make sync-dev, then under E0: test_turn_end_marker.py, test_coordinator_protocol.py, the line count, the 32-name check and a dash grep.

Not checked by me: the ITERCLICK print format, the intake order behind "no run folder made", the wave-13 claim and what preview writes for its three codes. Step 7 names them.
