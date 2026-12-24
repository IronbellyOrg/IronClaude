# Final review of the built tasks, before the pull request (2026-12-23)

## In plain words

Background: four independent reviewers read the whole change. Each task had passed its own review; these faults show only when the parts meet.
What each answer does: the question to the coordinator decides whether the full multi-step Decide run is fixed in this pull request or switched off until a follow-up.
Risks: merging as it is would replace the coordinator's working single-model Decide step with a run that stops at its own pre-check.

Verdict of all four: FAIL. Checked again by the session: F-A and F-D (offline, real log line formats), F-B (the command list has no such command), and what `integration` runs today (only the single-model `v0`).

## Blocking

- **F-A. `standard` and `deep` stop at the pre-check.** The served model of `haiku` (collector and blind reader) is always `unknown`; the skill text asks for a `REQUEST` line that the proxy never writes for tier names. (`sc-decide-protocol/SKILL.md:39`, `pipeline/models.py:360-377`, `pipeline/preflight.py:290-295`)
- **F-B. Debate and sensitivity have no command.** `pipeline/debate.py` and `sensitivity.py` are called only by tests. (`refs/stages.md:12-14`)
- **F-C. Installed text does not give the file formats or card rules** (`evidence.json`, `legend-map.json`, option kinds, `none: <reason>`, banned words); the collector has no Write tool. (`refs/stages.md`, `templates/card.json`, `pipeline/evidence.py:40-53`, `cards.py`)
- **F-D. A seat that reads a file is recorded `unknown`** (two requests for one model look like overlapping calls). (`pipeline/models.py:372`)
- **F-E. Full-pipeline calls record no time or tokens**, so the trial's `standard`/`deep` cost columns and every full-pipeline eval arm are empty or invalid. (`refs/stages.md:35-39`, `eval/decide_arm.py:268-292, 623`)
- **F-F. The two trial runs start together**, and their test calls to the same model can overlap in the shared log. (`sc-coordinator-protocol/refs/watch.md:43`; not reproduced)

## Notes

- `options_hash` in a results line is the hash of an empty list for every relayed question (`asks/decide_commands.py:1013`).
- A pick of a newly proposed option is counted as a failed run (`asks/decision_decide.py`, `_pick`).
- Nothing tells the worker a results file appeared in its folder, so it may never be committed (`refs/watch.md:50`).
- `artifacts/lr6_probe.py` still calls GLM 5.4 and would now run `standard` in full; it must not be run as it is.
- A comment in `eval/decide_arm.py:179` says the decide commands start no child program; the evidence check starts `gh`.
- `deep-opus` is offered but its judge seat file is not shipped (`SKILL.md:22`); `judge.md` and the card check disagree on two points; `claims` needs three commands the stage table does not name; a pre-check is never reused outside the eval.
- The index still holds removed or older test files: stage with `git add -A` on the source folders before committing.
