# Error codes

The 32 codes, each with the sentence the person is told. Print that sentence at any stop of kind stop (`SKILL.md`, `## Error handling`). The meaning of each code and its plan-run and S9 variants stay in `data/error-codes.json`. Exit "none" means no block is printed.

| Code | Exit | Kind | Steps | Told |
|---|---|---|---|---|
| `E-CLK-NOT-A-PERSON-SESSION` | none | stop-no-block | before S0 | This skill only runs in a session a person started, so it did not run. |
| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0 | No run with that id exists in the team state folder; check the run id and the state folder. |
| `E-CLK-RUN-LOCKED` | 4 | stop | any writing step | Another run holds the lock; wait for it to end, or take it over by name if you are sure it is dead. |
| `E-CLK-CONFIG-MISSING` | 2 | stop | S0 | The team file was not found; create it or pass the path with the config flag. |
| `E-CLK-CONFIG-INVALID` | 2 | stop | S0 | The team file breaks a rule at the key path shown; fix that key and start again. |
| `E-CLK-NO-TOKEN` | 2 | stop | S0 | The ClickUp token is not set; set it in the shell that runs Claude Code. It is never asked for in chat. |
| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume | The planning run is not ready or has changed since this run began; finish the plan and get it approved, then start a new ClickUp run. |
| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2 | A planning file has a shape this skill does not know, or one story sits on two tasks; fix the plan and start again. |
| `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 | The planning skill is not installed; install it, or correct the text worker or planning scripts setting, and start again. |
| `E-CLK-AUTH` | 4 | stop | any step with a ClickUp call | The token's account cannot read or write the list; check the token's user and its access to the workspace. |
| `E-CLK-LIST` | 2 | stop | S0 | The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id. |
| `E-CLK-NO-DUE-DATE` | 2 | stop | S0 | The plan has no end date for this iteration, so no due date can be set; add the end date to the plan. |
| `E-CLK-WRITER` | 4 | stop | S0 | The token's account and the writer in the team file must be the same person. |
| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 | The state folder or one iteration's records cannot be trusted at the path shown; nothing was written for that iteration. |
| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start | This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again. |
| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 | The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none. |
| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. |
| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again. |
| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 | ClickUp asked us to slow down; run resume after the time shown. |
| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 | A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again. |
| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp. |
| `E-CLK-WORKER-STALLED` | 4 | stop | S3 | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume. |
| `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text for the item shown failed the rule shown twice; run resume to try that step again. |
| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay. |
| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup | The files you approved have changed since, so nothing was written; read the new preview and approve again. |
| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so nothing was written; send the approval line first. |
| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand. |
| `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 | A ClickUp task looks like one of our items but is in no record; import its receipt. |
| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe | ClickUp did not answer after a create was sent; run resume, which checks first. Nothing is sent twice. |
| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 | ClickUp refused one change, for the item and call shown; the other changes went on. |
| `E-CLK-DRIFT` | 1 | finding | S6 to S8 | Someone changed this item since the preview, so it was left alone; a new run shows a new preview. |
| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 | An item exists twice in ClickUp; close the extra task by hand with a comment. Nothing is deleted. |
