review: after the coordinator's changes

# Review of the changed plan (reflect-reviewer, opus)

Verdict: FAIL. K1, K2, K4, K5, K6 resolved. K3 open in part. Three more blocking gaps.

| id | Grade | Task | Finding and fix |
|---|---|---|---|
| L1 | Blocking (Decision): | 6 | A ruling with a line break or tab is refused only inside `tables.append` (lib/tables.py:36-40,144), after the waves were cleared. Run `tables.check_row` on the row before the callback; test a value with a line break. |
| L2 | Blocking (Missing): | 6 | `prepare qa` can replace a passing report without clearing a wave (lib/qa.py:95-98,187-199,239), and `apply --approved` does not check the review. Clear from wave 9 in `qa.prepare` after its refusals and before its first write; test it. |
| L3 | Blocking (Missing): | 6 | A repeated `apply --approved` that fails leaves wave 11 ended (iterplan.py:1881-1882). Clear from wave 11 after the refusals and before the first run-file write; keep the approval; test a repeat that fails. |
| L4 | Blocking (Missing): | 5 | `apply-plan.inputs.json` must be written after `apply-plan.tsv` and `start-left.txt`, or an old write plan can count as current; test a stop between them. |
| L5 | Medium: | 6 | `pairs` with no candidate pairs leaves the old link plan files (iterplan.py:993-995). Remove or empty them. |
| L6 | Medium: | 6 | `ruling approve` appends before it changes the waves (iterplan.py:1818-1832). Clear from wave 10 before the append. |

## Findings block

```findings-v1
{"id":"L1","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"so a refused ruling still moves nothing","refs":[],"claim":"A value with a line break clears waves and is then refused."}
{"id":"L2","severity":"CRITICAL","blocking":true,"category":"missing-requirement","anchor":"In `build map`, call `state.clear_from(ctx.run, 7)`","refs":[],"claim":"A new review can replace a passing one while the review wave stays ended."}
{"id":"L3","severity":"CRITICAL","blocking":true,"category":"missing-requirement","anchor":"In `build map`, call `state.clear_from(ctx.run, 7)`","refs":[],"claim":"A failed repeat of apply leaves wave 11 ended."}
{"id":"L4","severity":"CRITICAL","blocking":true,"category":"data-loss","anchor":"records beside `apply-plan.tsv`, in `apply-plan.inputs.json`","refs":[],"claim":"A record written first makes an old write plan current."}
{"id":"L5","severity":"MAJOR","blocking":false,"category":"other","anchor":"hold it for the whole verb","refs":[],"claim":"Old link files stay after pairs finds none."}
{"id":"L6","severity":"MAJOR","blocking":false,"category":"other","anchor":"hold it for the whole verb","refs":[],"claim":"A stop in ruling approve leaves wave 11 ended."}
```
