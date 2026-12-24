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
