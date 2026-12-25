# Size check of the reviewer models: rules written before the run

Coordinator, q-f86305 and two added conditions, 2026-12-24. Recorded beside Stage 0; no locked file changes and no scored stage reads it. Script: `size-probe.py`. Result: `study/size-probe.json` of the study folder.

## What is sent

**This is not a full-size log.** It is the largest medium case: about 320,000 tokens by the GPT models' count and 475,000 by Haiku's. A full-size log is about 850,000 (owner, 2026-12-24). "Usable" here says only that a model read this input in time, not that it reviewed well.

To every model that can sit in a reviewer seat (the models of all combinations, and the current panel's five seats for control C1), once, through the eval's own launch path (the command line tool behind its own proxy, the prompt on standard input):

- the reviewer instructions of the study, one lens (`coverage`);
- a draft: the program-built facts-only document of the largest medium case (no model wrote it);
- that case's whole log as Stage C sends it, with one marker line 20 lines before the end;
- an ask, placed before the draft, to copy the marker.

Three run at a time, as in Stage C. The limit is the reviewer allowance of the roles file (120 s).

## What a result means (one per model)

A **server fault** is a reply that names an authentication, rate-limit or 5xx error, an overload or a connection error, or a try during which the tool had to retry the server. It is never held against the model.

| Outcome | When | Means |
|---|---|---|
| usable | a complete reply from that model, within 120 s, holding the marker | |
| too slow | such a reply took over 120 s, or a try hit the 600 s call limit, without a server retry | not usable at this size |
| cannot take the input | the tool said the input is too long, or three tries gave no complete reply for reasons that are not server faults | not usable at this size |
| input not read whole | three complete replies without the marker, and fewer input tokens counted than one per 6 characters | not usable at this size |
| marker not returned | three complete replies without the marker, but the counted input tokens show the input arrived | stop: the coordinator rules before any scored call |
| not measured | the tool never ran (no proxy), another model answered, server faults, a harness error, or the secret scanner held the call | run the check again |

Run again, the script asks only the models that are not measured, one call each: a result that counts is never asked a second time, and all tries are kept.

**Repair after the first run (2026-12-24).** The script had judged a reply by another model as "cannot take the input", against the table above. The Muse accounts were out of quota (429, coordinator) and `gpt-6.1-terra` and `gpt-6.1-sol` answered instead. A stored result resting on such a reply is now put back to "not measured", so the next run asks `muse-wonder-1.0` and `muse-spark-1.3` only. The rules themselves did not change.

A model that is not usable: its combinations are reported as **not measured**, by hand in the Task 33 result file. Nobody changes the input size after seeing results.

The plan needs 15 combinations of different models and there are exactly 15. So one model that is not usable and sits in any of them means: **stop and bring it to the coordinator**. `muse-spark-1.3` is in no combination (only in the current panel).

## What this does not show

The real command's reviewers read the log from a file in pages. This check is about the eval, which pastes the whole log into the prompt.

## Rule from the owner

The owner, chat, 2026-12-24, verbatim (relayed by the coordinator): "never double up large models in tests, only smaller Flash models or Ember Luna or haiku". Only Haiku and Luna hold two seats in a combination (X1 to X4), so no combination changes.
