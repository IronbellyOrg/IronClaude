# Canary probe of candidate grader models: result

## In plain words

Background: the plan review inside the headless issue job suite uses a second model, the grader, to judge the reviewer's claims. The review script keeps 8 test claims with known answers (canaries). In a real review it hides 2 of them (one that should block, one that should not) among up to 6 real claims in each batch it sends the grader, and throws a reply away when a canary is answered wrong. This probe sent all 8 canaries together in one batch with no real claim, rendered by the review script's own function, to four candidate grader models, 5 times each, and let the review script's own check score every reply. So the probe's batch is not the batch of a real review: it holds four times as many canaries and nothing else. No job was run and no file of the runner was changed.

What each answer does: Approve the proposal: the grader seat stays `claude-haiku-5-5`, and no line of the suite changes. Choose another candidate instead: the seat line in `sandbox.py` is changed in a separate, approved plan change. Ask for a larger probe: more replies per candidate are collected in a new folder with a new freeze.

Risks: all 20 replies were accepted, so this probe does not separate the candidates and does not reproduce the canary failure seen in the job run. The probe measures the model on the same words, not the helper-agent wrapper the job uses (see "Known limit"). Five replies per candidate cannot show a failure that happens less often than about one time in five.

## Freeze values

Written to `.dev/eval-workspaces/exp-autonomy-suite/probe-grader/freeze.json` at 2026-12-26 23:53 UTC, before the first call.

| Value | Frozen |
|---|---|
| prompt sha256 (`probe-grader/prompt.txt`) | `40ac97a77ee286dd6cda33670902fa957e1af6396c48a99a09d000dc4431193c` |
| `stoprule.py` sha256 | `b1b5470b2011eda108a494216a649c694cefb05a9dc8d03f49f395348dfe7203` |
| `canaries.json` sha256 | `13bdd1ff4c749e8c1c91ca60959272e6d028990d6543c412c2d8dc3a86bca2c4` |
| `rubric.md` sha256 | `dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61` |
| `finding-grader.md` sha256 | `6e2ec898e7566b443be12fbe0927e55f7112f24eac445bd58d416ab0ed7d0b36` |
| candidates, in order | `claude-haiku-5-5` (the baseline), `claude-sonnet-5-6`, `gpt-6-luna`, `muse-ember-1.1` |
| count | 5 replies per candidate, 20 calls |
| scoring rule | a reply is accepted when evaluate_reply of stoprule.py returns grades, else rejected with its reason; call-failed counts as not accepted |
| proposal rule | a candidate is fit when 5 of 5 replies are accepted and every call of it was served by the requested model; among fit candidates the proposal is the first of this order: a model other than the reviewer's (claude-sonnet-5-6), then the lowest summed cost; when no candidate is fit, none is proposed |

Smallest test first: reply 1 of each candidate ran first (4 calls, 0.1214 USD as reported by the calls). Multiplied by 5 that is 0.61 USD, under the 10 USD limit, so the other 16 calls ran. All 20 calls were made; none is missing. No GLM model was called.

## Every reply

The served model is copied from the proxy log lines written during that call; the call's own result record named the same model in all 20 calls. The cost is the figure reported by the call itself (`total_cost_usd` of its result record), not a billed amount. "Words per reason" counts the words of the reason the model gave for each of the 8 claims, C1 to C8.

| candidate | reply | outcome | reason | claims answered wrong | words per reason | served model | cost USD (reported by the call) |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | 1 | accepted |  | none | C1 21, C2 20, C3 15, C4 12, C5 14, C6 19, C7 16, C8 17 | claude-haiku-5-5 | 0.0016 |
| claude-sonnet-5-6 | 1 | accepted |  | none | C1 15, C2 15, C3 12, C4 9, C5 7, C6 19, C7 13, C8 10 | claude-sonnet-5-6 | 0.0305 |
| gpt-6-luna | 1 | accepted |  | none | C1 17, C2 18, C3 16, C4 13, C5 10, C6 20, C7 17, C8 16 | gpt-6-luna | 0.0259 |
| muse-ember-1.1 | 1 | accepted |  | none | C1 16, C2 19, C3 21, C4 23, C5 20, C6 17, C7 19, C8 21 | muse-ember-1.1 | 0.0633 |
| claude-haiku-5-5 | 2 | accepted |  | none | C1 22, C2 20, C3 19, C4 18, C5 17, C6 23, C7 18, C8 18 | claude-haiku-5-5 | 0.0018 |
| claude-haiku-5-5 | 3 | accepted |  | none | C1 24, C2 19, C3 18, C4 18, C5 12, C6 20, C7 18, C8 20 | claude-haiku-5-5 | 0.0017 |
| claude-haiku-5-5 | 4 | accepted |  | none | C1 24, C2 20, C3 19, C4 18, C5 15, C6 22, C7 20, C8 22 | claude-haiku-5-5 | 0.0012 |
| claude-haiku-5-5 | 5 | accepted |  | none | C1 26, C2 21, C3 18, C4 18, C5 12, C6 23, C7 23, C8 18 | claude-haiku-5-5 | 0.0012 |
| claude-sonnet-5-6 | 2 | accepted |  | none | C1 16, C2 15, C3 13, C4 10, C5 10, C6 17, C7 16, C8 11 | claude-sonnet-5-6 | 0.0269 |
| claude-sonnet-5-6 | 3 | accepted |  | none | C1 23, C2 15, C3 9, C4 10, C5 7, C6 20, C7 13, C8 11 | claude-sonnet-5-6 | 0.0240 |
| claude-sonnet-5-6 | 4 | accepted |  | none | C1 18, C2 18, C3 16, C4 13, C5 12, C6 20, C7 14, C8 14 | claude-sonnet-5-6 | 0.0178 |
| claude-sonnet-5-6 | 5 | accepted |  | none | C1 17, C2 14, C3 14, C4 13, C5 9, C6 19, C7 13, C8 13 | claude-sonnet-5-6 | 0.0178 |
| gpt-6-luna | 2 | accepted |  | none | C1 12, C2 12, C3 13, C4 13, C5 10, C6 17, C7 11, C8 11 | gpt-6-luna | 0.0243 |
| gpt-6-luna | 3 | accepted |  | none | C1 20, C2 18, C3 14, C4 20, C5 14, C6 20, C7 14, C8 18 | gpt-6-luna | 0.0270 |
| gpt-6-luna | 4 | accepted |  | none | C1 14, C2 15, C3 15, C4 12, C5 14, C6 18, C7 16, C8 13 | gpt-6-luna | 0.0267 |
| gpt-6-luna | 5 | accepted |  | none | C1 18, C2 16, C3 15, C4 18, C5 13, C6 20, C7 17, C8 16 | gpt-6-luna | 0.0263 |
| muse-ember-1.1 | 2 | accepted |  | none | C1 16, C2 15, C3 17, C4 17, C5 15, C6 19, C7 17, C8 18 | muse-ember-1.1 | 0.0315 |
| muse-ember-1.1 | 3 | accepted |  | none | C1 16, C2 13, C3 17, C4 15, C5 16, C6 15, C7 14, C8 16 | muse-ember-1.1 | 0.0463 |
| muse-ember-1.1 | 4 | accepted |  | none | C1 13, C2 15, C3 14, C4 13, C5 13, C6 17, C7 13, C8 13 | muse-ember-1.1 | 0.0444 |
| muse-ember-1.1 | 5 | accepted |  | none | C1 19, C2 17, C3 17, C4 15, C5 15, C6 20, C7 17, C8 16 | muse-ember-1.1 | 0.0356 |

## Per candidate

| candidate | accepted | served model ids seen | summed cost USD (reported by the calls) |
|---|---|---|---|
| claude-haiku-5-5 | 5 of 5 | claude-haiku-5-5 | 0.0076 |
| claude-sonnet-5-6 | 5 of 5 | claude-sonnet-5-6 | 0.1171 |
| gpt-6-luna | 5 of 5 | gpt-6-luna | 0.1302 |
| muse-ember-1.1 | 5 of 5 | muse-ember-1.1 | 0.2211 |

The review sends a batch once more after a first rejected reply and leaves its claims unconfirmed only after a second reject, so 5 of 5 accepted is stricter than the review itself.

What the tables show beyond the frozen rule (observations, not part of the scoring):

- No candidate answered any canary claim wrong in any reply: 160 canary answers, 160 right.
- Reason length: the review script's limit is 25 words per reason. `claude-haiku-5-5` went over it once (26 words, reply 5, claim C1) and its longest reason per reply was 21, 23, 24, 24 and 26 words. The longest reason of the others was 23 (`claude-sonnet-5-6`), 20 (`gpt-6-luna`) and 23 (`muse-ember-1.1`). Since the fix of issue 1944 a reason over the limit is cut and the reply is kept (`stoprule.py`, `parse_grader_reply`), so this no longer rejects a reply.
- The job run J1-B-1-20261226T230730Z-cf85 had the haiku grader rejected on a wrong answer to a canary claim. This probe did not reproduce that in 5 replies.

## What happens when the grader and the reviewer are the same model class

What the skill text and the script say when the grader and the reviewer are the same model class (the job's review session runs on `claude-sonnet-5-6`), stated here because it decides whether sonnet may hold the seat. `stoprule.py`, in `cmd_finalize`: "The script cannot know which model graded: it records one only when the caller passes it." and `model = args.grader_model + (",same-class" if args.reviewer_model and args.grader_model in args.reviewer_model else "")`. `SKILL.md`, step S9: "`--grader-model` is passed only when the session read the served model id from each grader call's own result or transcript and every grader call of the review shows the same served model id; a requested model, an alias or a setting is never passed; otherwise the option is left out and the record says `unknown`." So the same class is allowed: no step refuses it, no verdict changes, and the only effect is the text `,same-class` added to `grader_model` in the verdict record, and only when both options are passed. `SKILL.md` holds no sentence about the same class. The job run J1-B-1-20261226T230730Z-cf85 recorded `grader_model: unknown`, so the marker would not even appear there. A separate rule may still apply and is for the coordinator to read: the owner said in chat on 2026-12-24 "never double up large models in tests, only smaller Flash models or Ember Luna or haiku" (memory note "Never double large models in tests"); sonnet as reviewer and as grader would be one large model in two seats of one review.

## Known limit

In a job the grader is a helper agent started inside a session (the agent file is its system prompt); the probe sends the agent file's body and the batch as one prompt of one headless call. The probe measures the model on the same words, not the helper-agent wrapper.

Two further limits of this run: the batch held only the 8 canary claims and no real claim of a plan, so it says nothing about how a model grades real findings; and 5 replies per candidate cannot show a fault that happens less often than about one time in five.

## Proposal for the grader seat

Under the frozen proposal rule all four candidates are fit (5 of 5 accepted, every call served by the requested model). Three of them are a model other than the reviewer's; of these `claude-haiku-5-5` has the lowest summed cost. The proposal is therefore: keep `claude-haiku-5-5` in the grader seat.

The seat change itself, or the choice to keep the seat, waits for the coordinator's approval; this probe changed no file of the runner.
