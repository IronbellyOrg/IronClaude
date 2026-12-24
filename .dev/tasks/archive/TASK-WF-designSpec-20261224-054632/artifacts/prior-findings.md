# Plan review (before execution): TASK-WF-designSpec-20261224-051809

## In plain words

Background: two independent reviewers checked the plan against the code, to find faults before anything is built.
What each answer does: No answer needed.
Risks: as written, the plan would switch the side-by-side trial on before the real runs had shown that it works (finding F1).

## Verdict

FAIL: 1 blocking finding, 9 medium, 1 note. Coverage of the spec: complete on paper (`t1-card.md`, written by the plan's own author, so not independent).

## How this review ran

- Reviewers: an analyzer seat (Opus) and a QA seat (the Tier 2 name, served by the gateway's choice for it). The plan's author model (Sonnet) sat on neither.
- The shared review panel could not be resolved (its anchor seat only offered the author's model), so the two-seat rotation was used.
- Each card was re-graded blind: 0.30 and 0.30, low because nothing was executed; the cited lines held.
- The merge was not completed by the merge agent: the launch guard refused its message to an advocate. On the coordinator's direction of 2026-12-24 it was stopped, the two advocates' first answers were taken as agreeing on all points but one (the coordinator's account; their texts did not reach this session), the other grades were set here by the blocking rule, and the open point (F5) was graded by a fresh agent (Medium).
- Not run: tests, the secret scan, any Decide call.

## Deviations

| Id | Label | Grade | Finding | Smallest fix |
|---|---|---|---|---|
| F1 | HIGH | Blocking (Decision): | Task 13 switches on depth choice and the trial before the real runs prove them (`cli/asks/decision_shadow.py:36`, `skills/sc-coordinator-protocol/refs/watch.md:40`, `cli/asks/decision_decide.py:270-272`; source.md orders real runs first) | Task 13 sets only `NOT_READY`; Task 14 sets `DEPTHS_READY`, `SHADOW_ENABLED_DEFAULT`, the `watch.md` text and their tests after all three runs are READY. The three runs are hand-made decide requests, which need only `NOT_READY` (`decide/contract.py`, `switched_off`; `asks decide build --depth` stays refused, `decide_commands.py:284-285`) |
| F2 | MEDIUM | Medium: | A run never made after a first failure stays switched on | Any of the three without a READY result goes back into `NOT_READY`; unless all three are READY the depth choice and trial stay off |
| F3 | MEDIUM | Medium: | The saved log slices are not copied, though the pass rule reads them (`decide/pipeline/models.py:471-474`; plan line 202) | Copy each run's `proxy-slices/` folder too |
| F4 | MEDIUM | Medium: | No task hands over for the separate merges or the id proof | Say where the executor stops and reports, and require the proof note before Task 5 merges |
| F5 | MEDIUM | Medium: | The stand-in count is undefined for a single-model result, which has no `invalid_calls` key (`decide/contract.py:789-798`) | Null when there is no result or no such key; one test |
| F6 | MEDIUM | Medium: | No rule when the helper's transcript is missing (`decide/pipeline/quick.py:355-357`) | Where the session passes the id, evidence and slice come from the log even then; on the quick path the id comes from the transcript name, so that call stays unknown |
| F7 | MEDIUM | Medium: | `preflight_main` has no requested model, and `quick.py` already imports `preflight` | Import inside the function; pass the picker id as requested model |
| F8 | MEDIUM | Medium: | The ccsession-tag README edit has no recorded approval (source.md says it needs the coordinator's yes) | Say that the plan approval must include it, else skip it |
| F9 | LOW | Note: | The `build_request` caller is at `decide_commands.py:305`, not about 283 | Fix the number |
| F10 | MEDIUM | Medium: | Task 12 does not say that the direct-run test setup still builds a GLM seat file (`tests/review/decide/test_preflight.py:407-466`); its test criterion already requires the change | Name the update |
| F11 | MEDIUM | Medium: | Task 13 does not name the ask tests that pin the switched-off defaults (`tests/asks/test_decision_decide_commands.py:1163-1212`); its test criterion already requires the change | Name the update, with the task that now sets those switches |

## Grounding gaps

None.

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 13 switches on depth choice and the trial before the real runs of Task 14 prove them.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":184,"line_end":184,"quote":"Set `DEPTHS_READY = True` (`cli/asks/decision_decide.py:42`) and `SHADOW_ENABLED_DEFAULT = True`"}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A run never made after a first failure stays switched on.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":197,"line_end":197,"quote":"a name that failed goes back into `NOT_READY`"}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"The saved log slices are not copied although the pass rule reads them.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":197,"line_end":197,"quote":"copies each `result.json` and `models.jsonl` into `./artifacts/`"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No task hands over for the separate merges or the id proof.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":25,"line_end":25,"quote":"Merge order: the Phase 1 and Phase 2 changes each merge on their own."}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The stand-in count is undefined for a result without an invalid_calls key.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":113,"line_end":113,"quote":"or null with no result"}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No rule for a missing helper transcript.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":88,"line_end":88,"quote":"gives tokens, seconds and evidence, and `measure`"}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"preflight_main has no requested model and the import direction is not stated.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":101,"line_end":101,"quote":"turns them into the rows `grade_smoke` reads today"}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"safety","lens":"reflect-pre","claim":"The README edit has no recorded approval.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":73,"line_end":73,"quote":"and update the 5 MB statements in `src/superclaude/skills/ccsession-tag/README.md`"}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Wrong line number for the build_request caller.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":39,"line_end":39,"quote":"(about line 283)"}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 12 does not name the direct-run test setup that builds a GLM seat file.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":175,"line_end":175,"quote":"The users of the table pass with it"}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 13 does not name the ask tests that pin the switched-off defaults.","refs":[],"citations":[{"role":"plan","path":"TASK-WF-designSpec-20261224-051809.md","line_start":189,"line_end":189,"quote":"with `test_switched_off.py` expecting only `deep-opus` to be refused"}]}
```
