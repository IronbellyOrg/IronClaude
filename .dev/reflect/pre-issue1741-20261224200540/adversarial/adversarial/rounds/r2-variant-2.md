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
