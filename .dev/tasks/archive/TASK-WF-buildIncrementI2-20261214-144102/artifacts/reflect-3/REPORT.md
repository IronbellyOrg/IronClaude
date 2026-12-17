# Reflect re-review report (review 3 of 3, the cap): plan TASK-WF-buildIncrementI2-20261214-144102

Verdict: FAIL, 1 blocking finding open. Scope of this review: the seven blocking findings of the previous plan plus the text changed since, as the brief asked ("changed lines plus prior blockers"). Not a full review of the plan.

Review history for this request (all read-only reviewers, three model classes, shortened form: no blind calibration agent, no `sc-adversarial-protocol` debate, no separate evidence-validator agent; the orchestrator merged the returns by hand):

- Review 1, plan `TASK-WF-buildIncrementI2-20261214-141042` (20 tasks): 15 blocking, 2 labelled HIGH, 10 medium, 1 note. Report: `.dev/tasks/archive/TASK-WF-buildIncrementI2-20261214-141042/artifacts/reflect-1/REPORT.md`. Route: regenerate.
- Review 2, plan `TASK-WF-buildIncrementI2-20261214-143041` (23 tasks): 14 of the 15 resolved; 7 blocking (one of them the earlier exit-code finding, still open), 7 medium, 2 notes. Route: regenerate (the counter was 1; more than six blockers).
- Review 3, this plan (23 tasks): all 7 earlier blockers resolved (both reviewers agree; each cited the plan line and read the code it names). One new blocking finding, below. Counts of this review: blocking 1, label_high 0, medium 4, note 3.

## Open blocking finding

- R3-F1 Blocking (Decision), tasks 17 and 19 (reviewer A, sonnet; reviewer B, opus, did not raise it): `lib/closeout.py` lines 153 to 164 add a "wave N is not built" escalation for every wave in `state.UNBUILT_WAVES` that has a record line, and `outcome_of` makes the outcome `partial` whenever any escalation exists. Task 17 removes only wave 11 from `unbuilt_waves`, so waves 8 and 12 stay unbuilt (I-3). The acceptance cases "a clean apply that wrote rows leaves `outcome` `complete`" (Task 17) and "the wave 11 part ends `complete`" (Task 19) cannot pass: a clean I-2 run ends `partial` with only the wave 8 and wave 12 items. Smallest fix: say that in both tasks and assert `partial` with exactly those two "not built" escalations and no other.

## Medium and note findings (follow-up candidates, never repaired as such)

- Task 11: a requirement that was filtered out (`without <kind>`, switched off) has no journal state; say its dependent rows are filtered too, listed in `apply-log.md` with `requires <id>`, and subtracted by the count rule (reviewer B).
- Task 12: state that the approved-since-planning check comes after the closed-issue check (so an approved and then closed issue is `skipped-closed`, not `drift`) (reviewer B).
- Task 7: `Gh.write` should also check that the label `--input` body holds exactly the configured trigger label (reviewer B).
- Task 9: say how a person id is told from an iteration title in a `move` value: the value equals an id in `cfg["people"]` (reviewer A).
- Notes: Task 13 and 19 "refusal seen" column for rows restricted only through `requires`; Task 17 should name `tests/skills/test_iteration_plan_protocol.py` line 195 (it reads `vocab["unbuilt_waves"]`); Task 10's "writes a wave 11 line" should read "the verb no longer writes it" (intake still writes it until Task 17).

Grounding: codegraph index state `unresolved`; Grep and Read only.
