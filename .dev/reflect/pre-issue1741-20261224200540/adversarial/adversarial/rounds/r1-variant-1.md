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
