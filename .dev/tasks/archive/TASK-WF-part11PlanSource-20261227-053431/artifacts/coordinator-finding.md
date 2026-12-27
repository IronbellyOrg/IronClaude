review: coordinator decision on the approval ask (2026-12-27)

The coordinator's words (msg_9d256f88c044): "1766 part 11: B. Keep the behaviour exactly: only OSError is caught around the save step, as the callers do today; my condition was no change in behaviour. Narrow it, have the changed lines reviewed, and send me the new hash. Build nothing before my approval. The task is still yours."

| Id | Grade | Finding |
|---|---|---|
| C1 | Blocking (Decision) | Plan lines 19, 49 and 51 accept that a non-OSError from the save step is reported per file in four installers. Only OSError may be caught around the save step. |

## Findings block
```findings-v1
{"id":"C1","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"with one accepted exception: in core, commands, agents and templates an error from the save step that is not an `OSError`","refs":[],"claim":"The coordinator requires that only OSError is caught around the save step, as today."}
```
