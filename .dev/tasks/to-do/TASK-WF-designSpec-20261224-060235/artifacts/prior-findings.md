# Review of the narrowed plan TASK-WF-designSpec-20261224-055608

One fresh reviewer (reflect-reviewer, Opus; the plan's author runs on another model). Not the two-seat panel used on the wider plan. Transcribed from the reviewer's reply. No test was run.

Verdict: PASS with notes. Blocking 0, Medium 3, Note 2.

| Id | Label | Grade | Finding | Smallest fix |
|---|---|---|---|---|
| F1 | MEDIUM | Medium: | Task 6 does not say where in `judge.md` the card rules go; the card writer only gets the part above `## Comparison` (`skills/sc-decide-protocol/refs/stages.md:49-50`), and lines 39-40 sit under `## Sensitivity` | All card-writing rules, including the `Inference` premise rule, go above `## Comparison`; the comparison test reads only that part |
| F2 | MEDIUM | Medium: | Task 7 refreshes a pinned agent hash that needs the owner's yes (`tests/agents/test_agent_frontmatter_policy.py:50`) | The coordinator supplies the owner's yes for the collector change and it is quoted beside the new hash |
| F3 | MEDIUM | Medium: | After a failed real run the installed copy still allows the unproven names; a request naming nothing would start `standard` (`cli/review/decide/contract.py:192`) | After a failed or stopped run the coordinator reinstalls from `integration`, or from the branch with the names put back |
| F4 | LOW | Note: | Task 4 points at card field names as if they were file names (`decide/pipeline/claims.py:54-66`) | Say field names |
| F5 | LOW | Note: | The trial section of `watch.md` keeps a reason that is no longer true | None needed; the pull request text may mention it |

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 6 does not say that the card rules go above the Comparison heading of judge.md.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-055608.md","line_start":101,"line_end":101,"quote":"In `refs/roles/judge.md` give the three option kinds"}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"safety","lens":"reflect-pre","claim":"Task 7 refreshes a pinned agent hash without the owner's yes the pin asks for.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-055608.md","line_start":114,"line_end":114,"quote":"The tool pins in `tests/review/test_decide_seat_files.py`"}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"safety","lens":"reflect-pre","claim":"After a failed real run the installed copy keeps unproven configurations switched on.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-055608.md","line_start":147,"line_end":147,"quote":"a name without a READY result, failed or never run, goes back into `NOT_READY`"}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 names field names as file names.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-055608.md","line_start":76,"line_end":76,"quote":"Saved files use the names `pipeline/claims.py` reads"}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A kept sentence of the trial section becomes untrue.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-055608.md","line_start":20,"line_end":20,"quote":"the trial section of `refs/watch.md` stays as it is"}]}
```
