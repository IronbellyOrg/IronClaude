```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 17
citations_revalidated: 17
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: a second review, of the rebuilt plan to make the secret scanner catch the passwords it misses (issue 1741), before any code is changed.
What each answer does: No answer needed here; the coordinator is asked at plan approval.
Risks: run as written, two checks in the plan could not be met or would refuse ordinary text, so the plan is edited first.

## Verdict

FAIL: 2 blocking findings, 6 medium, 4 notes. The claim, plan lines and fix of each:

| Finding | Grade | What is wrong | Plan lines | Fix |
|---|---|---|---|---|
| M1 | Blocking | The \no flag\ and removal checks for the empty words and reference forms after a plain name cannot be met: the unchanged pattern already flags them. | 22-23, 41, 43, 53 | Cut \the five empty literals; each reference form, also inside a code span\ from 53 and test those in Task 2 with quoted or underscore-joined names (78, all five words), with removal tests for both rules (80). Task 1 keeps the list, grouped-number and \is\ tests. |
| M2 | Blocking | A quote or backtick that closes a span opened before the name (`token=` in backticks, then prose) is read as opening a value, so ordinary prose is newly refused. | 35-36, 53, 110 | When the same mark is already open before the name on that line and the mark is followed by a space or punctuation, read no quoted value; add quiet tests for that shape. |
| M3 | Medium | Task 4's miss list is inaccurate: it omits semicolons, \and\/\or\, trailing marks and spaced phrases, and the `$(` / `${` line is false for plain names. | 39, 45, 108, 115 | Say \missed by the added check\, add those cases, correct the `$(` line. |
| M4 | Medium | Nothing says how an opening quote or backtick with no closing mark is read. | 35-37 | Say it is read as an unquoted run; add a catching test. |
| M5 | Medium | `max_new_token: 4096` becomes newly refused, with no limit or quiet test. | 42, 63, 110 | State it as a limit in Task 4, or exempt it and add a quiet test. |
| M6 | Medium | No plan line asks the coordinator to confirm the accepted false refusal at plan approval. | 19-25, 110 | Add one line under Constraints asking for that confirmation. |
| M7 | Medium | \No false alarm remains\ clashes with the accepted limits of Task 4; no saved issue is known to trigger it. | 91, 96, 97, 110 | A false alarm outside Task 4's \Refused although harmless\ list is a fault; count those inside it as accepted limits and report a non-zero total to the coordinator. |
| M8 | Medium | A bold list with a short first name (`password: **a,bc**`) is newly refused. | 39, 45, 53 | Strip leading emphasis marks in the list test. |
| N1 | Note | The reviewer brief's matrix omits obligations; the plan itself carries tests-first and caller tests. | 31, 52, 55 | No plan change. |
| N2 | Note | \Closing brackets\ could be read to include `>`, breaking the placeholder exemption. | 39, 43 | Say `>` is not removed. |
| N3 | Note | The asterisk catching case works only if the value holds a digit or symbol. | 45, 51 | Say so at 51. |
| N4 | Note | A trailing comma after `\token\: null` hides its removal test; list quiet tests need a short first name. | 53, 69, 80 | Word the test texts that way. |

## Coverage

Parsed 5 of 5 issue criteria map to a task (1.0); the inferred rows are in reflection-card.md (union 1.0). Inferred rows outnumber parsed rows, so the second review tier was required.
