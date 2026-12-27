review: after the second repair

# Final check of the part 3 plan (reflect-reviewer, opus)

Verdict: FAIL. L1 to L4 and L6 resolved. L5 is wrong.

| id | Grade | Task | Finding and fix |
|---|---|---|---|
| N1 | Blocking (Decision): | 6 | L5 deletes `questions.tsv`, which comes from the cards and not from the pairs (links.py:436-454). Instead call `links.apply_links(ctx.run, {}, False)` between the clear and the end of wave 4; test that the four pair files hold no rows and `questions.tsv` holds the current cards' questions. |
| N2 | Medium: | 6 | A `--relayed-by` value with a line break is refused inside the append, after wave 10 is cleared. Run `tables.check_row` on the approval row before the clear. |

## Findings block

```findings-v1
{"prior":"L1","status":"resolved"}
{"prior":"L2","status":"resolved"}
{"prior":"L3","status":"resolved"}
{"prior":"L4","status":"resolved"}
{"id":"N1","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"remove the link plan files that `apply links` writes in `plan/`","refs":[],"claim":"Open questions are dropped from the plan."}
{"id":"N2","severity":"MAJOR","blocking":false,"category":"other","anchor":"call `state.clear_from(run, 10)` after its refusals","refs":[],"claim":"A refused approval can still clear waves."}
```
