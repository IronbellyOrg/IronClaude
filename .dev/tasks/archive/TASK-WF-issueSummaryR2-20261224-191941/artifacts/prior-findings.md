# Pre-execution review of the regenerated plan for issue 1717

## In plain words

Background: the second plan to stop choosing GLM automatically was reviewed before any code changed.
What each answer does: No answer needed here; one question is with the coordinator.
Risks: one blocking fault and six Medium faults are to be repaired.

## Verdict

FAIL. 1 blocking, 6 Medium, 3 Note. All five requirements are covered (parsed coverage 1.0).

## Findings

| id | grade | task | claim | fix |
|---|---|---|---|---|
| M1 | Blocking (Decision), waiting for the coordinator | 1 | The plan accepts that a review seat launched as `haiku` can fall back to GLM, although review panels must not use GLM (`.dev/issues/1717/decisions.md:18`, `src/superclaude/skills/ccsession-tag/ccsession:1223`). | Make the exception need the plan approval, or add work that closes it. |
| M2 | Medium | 1 | Failing tests are not named (`tests/review/test_review_panel.py:196-203`, `test_review_panel_live7.py:158-160`, `decide/test_eval_templates.py:79-92`); the two gateway first-review saved results must be recorded again (`test_review_panel_exclusion.py:60-74`). | Name them and say the two entries are recorded again. |
| M3 | Medium | 1 | A direct `resolve_slot` call whose only model is already seated is not defined (`src/superclaude/cli/review/panel.py:556-563`, `tests/review/test_review_panel.py:215-216`). | Say it raises `ExclusionExhausted` and `resolve` turns that into the stop message. |
| M4 | Medium | 3 | Setting the Haiku variable breaks `tests/review/decide/test_decide_arm.py:354`, and a new model literal breaks `tests/skills/test_model_alias_policy.py:332-354`. | Change that assertion and reuse `case_audit.READER_MODEL` (`src/superclaude/cli/review/decide/eval/case_audit.py:86`). |
| M5 | Medium | 2 | The swarm tests make one live call when all three proxy settings are present (`tests/swarm/test_openai_compat.py:627-638`). | Run them with `env -u T2ProxyKey`. |
| M6 | Medium | 2 | The pool-too-small message does not say GLM slots are not counted (`src/superclaude/cli/swarm/commands.py:633-638`). | Require the message to say so. |
| M7 | Medium | 2 | The filter also affects every real swarm run (`src/superclaude/cli/swarm/commands.py:740`), which is not listed as a known limit. | List it. |
| M8 | Note | 6 | A too-large reply goes straight back only for the first model tried. | Reword. |
| M9 | Note | 6 | Existing routing tests expect GLM first. | Covered by the test update. |
| M10 | Note | 6 | The model picker still lists GLM first. | Leave it. |

## Limits of this review

The default review panel could not be used, so two reviewers ran (opus and haiku). Of 27 cited lines 1 was dropped (the reflect fallback list cited under M7 is not the swarm list); M8 is about the first-listed model, not the first one tried. The merge ran at quick depth without debating helpers. No test or project code was run.

## Findings block

```findings-v1
{"id": "M1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "which a tier workspace answers from Tier 2, where GLM is the last backup", "claim": "A review seat launched as haiku can fall back to GLM, which the rule for review panels forbids, and the plan accepts it silently."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the test supplies the gateway stand-ins to the frozen tier file, which is not edited", "claim": "Tests that will fail are not named and two saved gateway results must be recorded again."}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`resolve` raises `ExclusionExhausted`; it never returns a shorter panel.", "claim": "The behaviour of a direct resolve_slot call with its only model already seated is not stated."}
{"id": "M4", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to `claude-haiku-5-5` in the session environment", "claim": "The change breaks an existing Decide assertion and the model-name policy test."}
{"id": "M5", "severity": "MAJOR", "blocking": false, "category": "safety", "anchor": "`uv run pytest tests/swarm/ tests/cli/reflect/` passes.", "claim": "The swarm tests can make one live model call when the proxy settings are present."}
{"id": "M6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A pool that is now smaller than the worker count keeps raising `ModelPoolTooSmallError`.", "claim": "The error message does not tell the user that GLM slots are not counted."}
{"id": "M7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Known limits, to be named in the pull request:", "claim": "GLM can no longer be chosen for a real swarm run, and this is not listed."}
{"id": "M8", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "A reply that says the request is too large still goes straight back to the caller.", "claim": "True only for the first model tried."}
{"id": "M9", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Update `tests/unit/test_ccsession_tiers.py`", "claim": "Existing tests expect GLM first."}
{"id": "M10", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "GLM is tried last on tier and slot requests", "claim": "The picker still lists GLM first."}
```

