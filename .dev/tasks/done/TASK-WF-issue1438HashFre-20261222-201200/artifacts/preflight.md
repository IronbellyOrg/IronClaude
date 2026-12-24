| Model requested | Model served | Effort | Result | Reasons |
|---|---|---|---|---|
| claude-opus-5-6 | claude-opus-5-6 | high | served | - |
| claude-sonnet-5-6 | claude-sonnet-5-6 | high | served | - |
| gpt-6.1-sol | gpt-6.1-sol | high | served | - |
| muse-wonder-full-1.0 | muse-wonder-full-1.0 | high | served | - |
| glm-5.4 | glm-5.4 | high | served | - |
| grok-4.7 | grok-4.7-build | high | served | - |
| qwen4-max | qwen4-max | high | served | - |
| muse-wonder-1.0 | muse-wonder-1.0 | high | served | - |
| muse-spark-1.3 | muse-spark-1.3 | high | served | - |
| gpt-6.1-terra | gpt-6.1-terra | high | served | - |
| gpt-6-luna | gpt-6-luna | high | served | - |
| muse-ember-1.1 | muse-ember-1.1 | high | served | - |
| claude-haiku-5-5 | claude-haiku-5-5 | high | served | - |

## Study 2 (`grader-eval-1438-2`): the matrix that was frozen

The table above is the passing preflight of study 1 (13 models). Study 2 uses the same runner and the 12 rows above without `glm-5.4`; no new preflight was run.

Excluded model: `glm-5.4`. Reason: the owner said on 2026-12-23 in chat, relayed by the coordinator, "remove glm 5.4 from all testing." It was served in the preflight, so it is not removed for being unservable.

Pruned arms: 20 arms seated `glm-5.4` (1 with one seat, 9 with two, 10 with three). New counts: 12 models, 54 arms (1 gold, 3 larger, 50 smaller). Scored calls: gold 30, larger models 90, smaller models 480, together 600.

The plan asks for the owner's confirmation of a pruned matrix before the freeze. Here the owner's own order removed the model, and the coordinator ordered a new study id and freeze without a further question (message of 2026-12-23).

## The three stop cases

The preflight command does not stop by itself: it prints which models were served, and the person or agent running it stops on that table. The test `test_preflight_shows_each_stop_case_while_other_models_stay_served` in `tests/review/test_grader_evaluation.py` covers the three cases (Opus down, no larger model, no smaller model) with fakes. Only the missing Opus case is also refused by code, because the arms file then has no gold arm. The test run is in `t9-stop-cases-test.log`.
