# Adversarial Debate Transcript

## Metadata
- Depth: standard; rounds completed: 2, plus the invariant probe (round 2.5)
- Agreement: 10/10 points (100%); threshold 80%
- Status: BLOCKED_BY_INVARIANTS (INV-001, HIGH, unaddressed)
- Focus: correctness, coverage, deviation classification; advocates: 2
- Round 2 used fresh subagents: a launch guard blocks messaging an agent that is already running.

## Round 1
# Round 1: advocate for variant 1 (analyzer)

Old-scanner behaviour below was run on made-up texts.

## Position
Both cards rightly block on plan:53. Variant 1 is more useful: it covers more of the fault, gives a fix, and finds three more real gaps in the plan.

## Steelman of variant 2
It states the contradiction exactly: the old pattern stays (plan:22), a quiet test must use a text the old pattern does not flag (plan:23), so the empty-word exemption changes no result and its removal test cannot fail (plan:53). It cites the spec, stays narrow, and does not overclaim. It alone checked the brief's coverage matrix and says plainly what it could not verify.

## Strengths of variant 1
- Plan:53: `token: null`, `token: "none"`, `password is "true"` are all flagged by the old scanner. The fix (move those checks to Task 2, where `"token": null` and `db_token: null` are unflagged) makes them testable. The removal tests must move too: plan:80 asks for them only for the three narrowing rules.
- Task 4 list (plan:108-115): semicolons and "and"/"or" also split lists (plan:45), trailing marks are stripped first, and plain names the old pattern catches are not "missed". Plan:115 requires each limit to be true, so copying plan:108 as written fails it.
- Unclosed quote: plan:37-38 do not say what to read. `password: "ab,cdefgh` is unflagged today, so a pair-requiring implementation keeps missing it.
- `max_new_token: 4096` is unflagged today. Plan:63 lets the added check reach it and plan:42 exempts only grouped numbers. A new refusal that no limit or quiet test names.

## Weaknesses of variant 2
- Names only the five empty literals. Plan:53 also asks for "each reference form"; unquoted `token: $TOKEN`, `$(id)`, `${AB}` are already flagged.
- No fix for its blocker.
- Silent on the three gaps above.
- Its second finding is about the reviewer brief, not the plan. Following the plan is unchanged.

## Concessions
- My findings block overclaims: not EACH reference form is unmeetable. `token: "$( x )"`, `token: ${A,,}` and `token: "$A $B"` are unflagged today, so those exemptions can be tested (whether `"$A $B"` counts as "wholly variables" depends on reading spaces as allowed). Only the unquoted single-token forms cannot.
- "No plain-name text can show the empty-word exemption" rests on the core keeping leading spaces; plan:39 strips only trailing marks.
- I ran no code for the card and did not check the matrix omissions.

## Shared assumptions
**A-002: QUALIFY.** Lists, grouped numbers (`token: 1,000`), the "is" rule, placeholders and the Task 2 removal tests can be met as written. Plan:53 "each reference form" cannot be met for the plain unquoted `$NAME`, `$(cmd)` or `${NAME}` forms; only unusual spaced or comma forms work.

**A-003: QUALIFY.** Inputs exist: commit f8f076baa, `.dev/issues/1741/candidates.json`, `index_line` at fetch_candidates.py:142. "No longer held = 0" holds by plan:22. Risk neither card raised (not run against the saved data): plan:91 counts added-check flags inside already-held texts and calls a false alarm a fault, and plan:97 requires none left, while plan:110 accepts that harmless code and calls are refused. `token: get_token()` in a saved issue would make those collide. The plan should exclude the accepted limits from "false alarm".

## Table
| Point | Right variant | Grade | Confidence |
|---|---|---|---|
| S-001 | 1 | Note | 0.8 |
| C-001 | 1 | Blocking-Decision (unmeetable check) | 0.95 |
| C-002 | 1 | Medium | 0.8 |
| C-003 | 1 | Medium | 0.85 |
| C-004 | 1 | Medium | 0.9 |
| C-005 | 2 | Note | 0.7 |
| X-001 | both (they measure different things) | Note | 0.8 |
| X-002 | 1 | Note | 0.7 |
| A-002 | both partly; 1 closer | Blocking-Decision (same fault as C-001) | 0.85 |
| A-003 | neither | Medium (unverified on real data) | 0.6 |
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

## Round 2
# Round 2 rebuttal: advocate for variant 1 (analyzer)

Old-scanner results were run on made-up texts.

## Answers to criticisms of card 1
- "The fix is too narrow": conceded. Today's scanner also flags `token: ${AB}`, `token: $(id)` and `token: <name>`. All reference forms must move, not only bare `$NAME`.
- The wording of the miss list, the unclosed quote and `max_new_token: 4096`: variant 2 accepts them as Medium. No change.

## (a) Missing coordinator confirmation: real gap, Medium (I change from Note)
source.md:68 asks for two things: a written limit (done, plan:110) and "have the coordinator confirm it at plan approval". No plan line asks for the second, so the plan can be approved without anyone noticing the accepted refusal. Not blocking: the code and the checks come out the same, and source.md ships with the plan.
Fix, one line under Constraints: "Coordinator to confirm at plan approval: an explanation after a quoted or underscore-joined name and a colon is refused."

## (b) "No false alarm remains" against accepted limits: Medium
plan:91 and plan:97 require zero false alarms; plan:110 accepts some. A clash needs a NEW flag, so it can only come from the added check (quoted name, underscore name, spaced quoted value): for example `db_token = get_token()`, unflagged today and refused by design. I counted underscore names followed by code or a call in the 687 saved issues: 0. Quoted-name shapes are unchecked. So the clash is possible, not shown.
Fix:
- plan:91: "A false alarm outside the 'Refused although harmless' list of Task 4 is a fault: tighten ... One inside that list is kept and counted as an accepted limit."
- plan:96: add "accepted limit" to the verdict totals.
- plan:97: "No false alarm outside those limits remains."

## (c) Exact repair of plan:53: Blocking-Decision
Cause: after a plain name the old pattern already flags the empty literals and every reference form, also after "is". A list, a grouped number (`token: 1,000`) and a spaced value after "is" (`token is "a b c"`) can be unflagged today, so those stay.
- plan:53, replace the second and third sentences' scope: "Tests show no flag for: comma and semicolon lists of names (as now); ordinary sentences with "is" (as now); grouped numbers. The `is` rule, the list rule and the grouped-number rule each has a test that fails when it is removed. The empty-literal and reference rules are tested in Task 2." Cut "the five empty literals; each reference form, also inside a code span".
- plan:78: "a quoted or underscore-joined name followed by each of the five empty literals and by a command substitution, braced variable, upper-case variable and placeholder, also inside a code span".
- plan:80: "Each of the three narrowing rules, the empty-literal rule and the reference rule has a test that fails when it is removed."
Why it works: `db_token: null`, `"token": null`, `db_token: $TOKEN` and `"token": <name>` are all unflagged today, and removing either rule would flag them in the added check (values of four or more characters).

## Changed table rows
| Point | Right variant | Grade | Confidence |
|---|---|---|---|
| C-001 | both on the fault; 1 on scope and repair (its first fix was too narrow) | Blocking-Decision | 0.95 |
| C-005 | 2 (confirmation); rest n/a | Medium | 0.8 |
| A-002 (QUALIFY) | both partly | Blocking-Decision (same repair as C-001) | 0.95 |
| A-003 (QUALIFY) | neither card; both round 1s raised it | Medium | 0.75 |
# Round 2 rebuttal: advocate for variant 2 (qa)

Repair texts were run through today's scanner (made-up values).

## Criticisms of card 2
- Only the empty literals named: conceded. Plain-name reference forms are flagged too.
- No fix offered: conceded.
- Silent on the miss list, the unclosed quote and `max_new_token: 4096`: conceded, all Medium.
- The second finding judges the reviewer brief, not the plan: conceded (already in round 1).
- Missing coordinator confirmation (source.md:68): variant 1 now agrees it is Medium. Their one-line fix is right.

## Repair of plan:53, 78, 80: accept
- Unflagged today: `db_token: null`, `"token": null`, `db_token:` with none, "true", false, string, `$TOKEN`, `$(id)`, `${TOK}`; `"token": <name>`; code-span forms.
- Removing either rule would flag them: each value has four or more characters, and no other exemption covers them as written without a trailing comma.
- The rules kept in Task 1 can be tested: `token: abc,defgh`, `token: "ab,cdefg"`, `token: 1,000`, `token is "a b c"` are unflagged today.
- Two limits on test texts (Note): `"token": null,` with a trailing comma is also exempted by the list-start rule (plan:73), so its removal test could not fail. `token: alpha,beta` is flagged today, so list quiet tests need a short first name (plan:23 already forces this).
- plan:78 already names the empty literal and the four reference forms. The change there is only "each of the five" and "inside a code span".

## Repair of plan:91, 96, 97: accept with one addition
- It removes the clash with plan:110. `db_token = get_token()` is unflagged today, so it is a real new refusal that the list covers.
- Gap: the coordinator asked "so that normal issues are not refused more often" (source.md:55). "code, calls, objects" is broad, so ordinary saved issues could be newly refused and still pass. Add to plan:97: "An accepted-limit total above zero is reported to the coordinator."
- Still Medium: I know of no saved issue that triggers it.

## Changed table rows
| Point | Right | Grade | Confidence |
|---|---|---|---|
| C-001 | both on the fault; 1 on scope and on the revised repair | Blocking-Decision | 0.97 |
| C-005 | 2 (confirmation); rest n/a | Medium | 0.85 |
| A-002 (QUALIFY, was REJECT) | both partly; 1 closer | Blocking-Decision (same repair as C-001) | 0.95 |
| A-003 (QUALIFY) | neither card; both round 1s raised it | Medium | 0.8 |

## Round 2.5
See invariant-probe.md: 7 findings; 4 unaddressed (1 HIGH, 1 MEDIUM, 2 LOW).

## Scoring Matrix
| Point | Level | Winner | Confidence | Evidence |
|---|---|---|---|---|
| S-001 | L1 | 1 | 80% | carries fixes |
| C-001 | L3 | 1 | 95% | variant 2 conceded scope; variant 1 conceded its fix was too narrow |
| C-002 | L2 | 1 | 85% | variant 2 conceded |
| C-003 | L3 | 1 | 75% | variant 2 conceded |
| C-004 | L3 | 1 | 85% | variant 2 conceded |
| C-005 | L1 | 2 | 75% | only the missing confirmation changes anything |
| X-001 | L1 | both | 80% | they measure different matrices |
| X-002 | L1 | 1 | 75% | variant 2's count does not match its rows |
| A-002 | L3 | 1 (both partly) | 90% | both advocates QUALIFY |
| A-003 | L2 | neither card | 70% | both round 1 statements raised the clash of plan:97 with plan:110 |

## Convergence Assessment
- Points resolved: 10 of 10; taxonomy levels covered: L1, L2, L3.
- Blocked by INV-001. No further round at standard depth.
