# Model and combination results (2026-12-31 to 2027-01-01)

Which single models, and which groups of models working in parallel, find the planted defects in a
specification or task plan, and what do they use in time, tokens and cost? This page holds one study
run with `superclaude review combo-eval`. Its files are in `tests/review/combo_eval/study-920/`.

Read it as a screen on 12 model-written cases. It is not grounds to replace Sonnet.

## What was compared

- **Single models:** `claude-sonnet-5-6` (`sonnet`) and `claude-sonnet-5-5` (`sonnet55`) as the two
  baselines, both served under their own names; `claude-haiku-5-5`, `gpt-6.1-sol`, `gpt-6.1-terra`,
  `gpt-6-luna`, `muse-ember-1.1`, `muse-wonder-1.0`, `qwen4-max` and `grok-4.7` (served as
  `grok-4.7-build`, an accepted name).
- **Combinations:** five groups of two or three calls on the same document. Each model reads it
  alone, and their findings are then joined. No model sees another's findings and nothing
  adjudicates between them. The groups came from the shipped review panel and from earlier model
  evaluations, not all of them specification or task-plan reviews. `wonder-sol-ember` was named as
  the primary arm before the run.
- **Cases:** 12. Five specifications and five task plans hold 8 planted defects each, 4 of them
  blocking; one specification and one plan are clean. Each case ran 3 times.
- **Who wrote and checked:** `claude-opus-5-6` wrote the documents and their answer keys and also
  judged the reports, blind to which model wrote them. `muse-wonder-full-1.0` checked every key item
  and disagreed with none. A second judge (`gpt-6.1-sol`, or `muse-wonder-1.0` for GPT reports)
  re-graded 95 reports and differed on none.
- **No model was removed** before the run.

## Result

On the main measure, blocking recall, one row has a verdict: `luna` is **worse** than `sonnet`.
Every other verdict reads **not resolved**, including every combination's and `luna` against
`sonnet55`. `ember-sonnet` gets no verdict against `sonnet`, because it contains that model.
No model or combination was shown to be better than either Sonnet. "Not resolved" means the study
cannot tell the two apart; it does not show they are equal.

Most arms found nearly every planted blocking defect, and there are only 10 defect cases. Every arm
but the primary one is corrected for testing many arms, and the first threshold (0.0042 against
`sonnet`) is close to the smallest p-value 10 cases can produce (0.0020), so only a near-unanimous
difference can pass.

## The table

Copied from `tests/review/combo_eval/study-920/results/score.md`.

| arm | seats | valid runs of attempted | blocking recall | all-defect recall | precision | false pass | false block | tokens | seconds, seats in parallel (derived) | seconds, seats summed | cost (USD, client estimate) | tokens of invalid runs | blocking recall against sonnet | blocking recall against sonnet55 | Pareto mark |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet | claude-sonnet-5-6 | 36 of 36 | 1.000 | 0.983 | 1.000 | 0.000 | 0.000 | 18911 | 67.6 | 67.6 | 0.1147 | 0 | is the baseline | +0.008 [+0.000, +0.025] not resolved | yes |
| sonnet55 | claude-sonnet-5-5 | 36 of 36 | 0.992 | 0.979 | 1.000 | 0.000 | 0.000 | 21536 | 92.1 | 92.1 | 0.1435 | 0 | -0.008 [-0.025, +0.000] not resolved | is the baseline | no |
| haiku | claude-haiku-5-5 | 32 of 36 | 0.968 | 0.975 | 0.907 | 0.000 | 0.250 | 43540 | 153.8 | 153.8 | 0.0177 | 161545 | -0.032 [-0.065, -0.009] not resolved | -0.023 [-0.056, +0.000] not resolved | no |
| sol | gpt-6.1-sol | 36 of 36 | 1.000 | 0.942 | 0.997 | 0.000 | 0.000 | 11200 | 111.2 | 111.2 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.008 [+0.000, +0.025] not resolved | yes |
| terra | gpt-6.1-terra | 36 of 36 | 0.983 | 0.938 | 0.937 | 0.000 | 0.000 | 7399 | 28.8 | 28.8 | not recorded | 0 | -0.017 [-0.050, +0.000] not resolved | -0.008 [-0.050, +0.025] not resolved | yes |
| luna | gpt-6-luna | 36 of 36 | 0.808 | 0.708 | 0.988 | 0.000 | 0.000 | 8639 | 55.9 | 55.9 | not recorded | 0 | -0.192 [-0.292, -0.100] worse | -0.183 [-0.283, -0.092] not resolved | yes |
| ember | muse-ember-1.1 | 36 of 36 | 0.983 | 0.963 | 0.902 | 0.000 | 0.167 | 24190 | 58.5 | 58.5 | not recorded | 0 | -0.017 [-0.042, +0.000] not resolved | -0.008 [-0.025, +0.000] not resolved | yes |
| wonder | muse-wonder-1.0 | 36 of 36 | 0.992 | 0.967 | 0.881 | 0.000 | 0.500 | 20233 | 83.7 | 83.7 | not recorded | 0 | -0.008 [-0.025, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | yes |
| qwen | qwen4-max | 35 of 36 | 0.967 | 0.946 | 0.935 | 0.000 | 0.167 | 19395 | 140.8 | 140.8 | not recorded | 14278 | -0.033 [-0.075, +0.000] not resolved | -0.025 [-0.050, +0.000] not resolved | no |
| grok | grok-4.7 | 33 of 36 | 0.983 | 0.921 | 0.973 | 0.000 | 0.000 | not recorded | 636.7 | 636.7 | not recorded | not recorded | -0.017 [-0.050, +0.000] not resolved | -0.008 [-0.025, +0.000] not resolved | not computed |
| wonder-sol-ember | muse-wonder-1.0, gpt-6.1-sol, muse-ember-1.1 | 36 of 36 | 1.000 | 0.975 | 0.878 | 0.000 | 0.500 | 55623 | 138.1 | 253.3 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.008 [+0.000, +0.025] not resolved | no |
| ember-sonnet | muse-ember-1.1, claude-sonnet-5-6 | 36 of 36 | 1.000 | 0.992 | 0.903 | 0.000 | 0.167 | 43101 | 76.8 | 126.1 | not recorded | 0 | contains the baseline | +0.008 [+0.000, +0.025] not resolved | no |
| haiku-luna-luna | claude-haiku-5-5, gpt-6-luna, gpt-6-luna | 32 of 36 | 0.991 | 0.986 | 0.895 | 0.000 | 0.250 | 60695 | 161.4 | 258.6 | not recorded | 231128 | -0.009 [-0.028, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | no |
| ember-luna-luna | muse-ember-1.1, gpt-6-luna, gpt-6-luna | 36 of 36 | 1.000 | 0.975 | 0.889 | 0.000 | 0.333 | 41341 | 72.5 | 163.1 | not recorded | 0 | +0.000 [+0.000, +0.000] not resolved | +0.008 [+0.000, +0.025] not resolved | no |
| haiku-qwen | claude-haiku-5-5, qwen4-max | 32 of 36 | 0.991 | 0.991 | 0.897 | 0.000 | 0.500 | 63419 | 189.2 | 302.8 | not recorded | 240964 | -0.009 [-0.028, +0.000] not resolved | +0.000 [+0.000, +0.000] not resolved | no |

### Blocking recall tests

| arm | baseline | cases | cases won / lost | sign test p | p after Holm correction | detectable change (unadjusted normal approximation) | smallest two-sided sign-test p at this case count | first Holm threshold | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet55 | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0042 | not resolved |
| haiku | sonnet | 9 | 0 / 3 | 0.2500 | 1.0000 | 0.047 | 0.0039 | 0.0042 | not resolved |
| sol | sonnet | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0042 | not resolved |
| terra | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.047 | 0.0020 | 0.0042 | not resolved |
| luna | sonnet | 10 | 0 / 9 | 0.0039 | 0.0469 | 0.144 | 0.0020 | 0.0042 | worse |
| ember | sonnet | 10 | 0 / 2 | 0.5000 | 1.0000 | 0.031 | 0.0020 | 0.0042 | not resolved |
| wonder | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0042 | not resolved |
| qwen | sonnet | 10 | 0 / 3 | 0.2500 | 1.0000 | 0.052 | 0.0020 | 0.0042 | not resolved |
| grok | sonnet | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.047 | 0.0020 | 0.0042 | not resolved |
| wonder-sol-ember | sonnet | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0042 | not resolved |
| haiku-luna-luna | sonnet | 9 | 0 / 1 | 1.0000 | 1.0000 | 0.026 | 0.0039 | 0.0042 | not resolved |
| ember-luna-luna | sonnet | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0042 | not resolved |
| haiku-qwen | sonnet | 9 | 0 / 1 | 1.0000 | 1.0000 | 0.026 | 0.0039 | 0.0042 | not resolved |
| sonnet | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| haiku | sonnet55 | 9 | 0 / 2 | 0.5000 | 1.0000 | 0.044 | 0.0039 | 0.0038 | not resolved |
| sol | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| terra | sonnet55 | 10 | 1 / 1 | 1.0000 | 1.0000 | 0.054 | 0.0020 | 0.0038 | not resolved |
| luna | sonnet55 | 10 | 0 / 8 | 0.0078 | 0.1016 | 0.151 | 0.0020 | 0.0038 | not resolved |
| ember | sonnet55 | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| wonder | sonnet55 | 10 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0020 | 0.0038 | not resolved |
| qwen | sonnet55 | 10 | 0 / 3 | 0.2500 | 1.0000 | 0.036 | 0.0020 | 0.0038 | not resolved |
| grok | sonnet55 | 10 | 0 / 1 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| wonder-sol-ember | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| ember-sonnet | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| haiku-luna-luna | sonnet55 | 9 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0039 | 0.0038 | not resolved |
| ember-luna-luna | sonnet55 | 10 | 1 / 0 | 1.0000 | 1.0000 | 0.023 | 0.0020 | 0.0038 | not resolved |
| haiku-qwen | sonnet55 | 9 | 0 / 0 | 1.0000 | 1.0000 | 0.000 | 0.0039 | 0.0038 | not resolved |

`score.md` also has every measure's mean difference from each baseline with its 95% interval, and
the same figures case by case.

## How to read the columns

| column | meaning |
|---|---|
| arm, seats | A model or combination and the calls joined for it. A model listed twice is called twice. |
| valid runs of attempted | Valid runs, of 36 (12 cases, 3 repeats). A combination's run is invalid when any of its calls is. A case enters an arm's figures only with at least 2 valid repeats. A single valid run of another case is counted here but enters no figure, and is not in the tokens of invalid runs. |
| blocking recall | Share of the planted blocking defects that a finding marked blocking matches. |
| all-defect recall | Share of all planted defects that any finding matches. |
| precision | Of the distinct findings marked blocking, the share the judge did not grade "not real". |
| false pass | Share of runs on defective documents in which nothing was marked blocking. |
| false block | Share of clean-document runs with a blocking finding graded "not real". |
| tokens | Input, cache read, cache write and output per run, over every attempt of every seat. `not recorded` when an attempt recorded none. |
| seconds, seats in parallel | The slowest seat's time, retries included. It is derived: the calls of a group were not timed as one. |
| seconds, seats summed | The seats' times added up, retries included. |
| cost | Claude Code's own estimate in USD per run, over every attempt. It is not a bill. |
| tokens of invalid runs | Tokens of the runs that do not count. `not recorded` when one of their attempts recorded none. |
| against a baseline | Mean difference in blocking recall, its 95% interval and the verdict. `contains the baseline` means the group includes that Sonnet, so no verdict is given. |
| Pareto mark | `yes` when no other arm is at least as good on blocking recall, precision, tokens and parallel seconds and better on one. It is worked out only on the 10 cases that enter every arm's figures (all but S2 and T6), so it can disagree with the averages in this table. |

## Invalid runs and missing values

- `claude-haiku-5-5`: 4 runs left out the required findings section (S2 repeats 1 and 2, T3 repeat
  3, T6 repeat 1). `haiku`, `haiku-luna-luna` and `haiku-qwen` therefore read 32 of 36, and S2 does
  not count for them.
- `qwen4-max`: 1 run left out the section (S2 repeat 1).
- `grok-4.7`: all 3 repeats of T6 hit the 900-second limit, each on both tries. Four more calls (S1,
  S6, T1, T3) hit it once and succeeded on the retry. A timed-out attempt records no tokens, so
  `grok`'s tokens, tokens of invalid runs and token differences read `not recorded`, and it gets no
  Pareto mark. The waiting time of the retried calls is in its seconds.
- **Cost is `not recorded`** for every arm that calls a model other than a Claude one: no list or
  managed price was reported for those calls.
- No time or quality column is `not recorded` for any arm.

## Limits

- A join of findings is not the full `/sc:spec-panel` or `/sc:reflect` pipeline. Those add ledgers
  and debate, and `superclaude review caller-eval` measures them.
- Arms that share a model are not independent of each other.
- A wrong finding that two seats both report counts twice against precision, unless it matches a key
  item.
- No repeated-Sonnet control was run, because the seating rule does not allow Sonnet twice. So no
  combination's gain is separated from the gain of extra calls.
- The documents and answer keys are model-written, and may be easier than real documents.
- The case author, `claude-opus-5-6`, comes from the same maker as the Claude models under test. It
  is also the judge.
- The key checker, `muse-wonder-full-1.0`, shares a model family with `muse-wonder-1.0` and
  `muse-ember-1.1`, which are under test.
- Six documents came back longer than the 300-line limit; only empty lines were removed from them
  (S1, T1, T2, T4, T5, T6). T1 was then rewritten once by the same author to drop three real product
  and place names.
- Times were measured on one shared machine with up to three calls at once, and include Claude
  Code's start-up.

## Add a model or run it again

Copy the study's inputs into a new folder, and leave `freeze.json`, `preflight.json` and `results/`
behind. The committed folder then keeps scoring and rebuilding as it is.

```bash
old=tests/review/combo_eval/study-920
new=tests/review/combo_eval/study-new
mkdir "$new"
cp -r "$old/study.json" "$old/cases" "$old/keys" "$new/"
# edit $new/study.json: add {"id": "<name>", "seats": ["<model id>"]} to "arms";
# add the model id under "families" if the tier file does not list it
uv run superclaude review combo-eval preflight --study "$new" --out "$new/preflight.json"
uv run superclaude review combo-eval freeze --study "$new"
uv run superclaude review combo-eval run --study "$new" --out "$new/results"
uv run superclaude review combo-eval score --study "$new" --results "$new/results"
```

This calls every model again. To rebuild the committed table without calling any model:

```bash
uv run superclaude review combo-eval score --study "$old" --results "$old/results" --replies-only
```

## Relation to `caller-eval`

`caller-eval` measures the two commands `/sc:spec-panel` and `/sc:reflect` end to end with a fixed
model. `combo-eval` varies the model and measures one review call per seat. It imports
`caller-eval`'s judge prompt, pass rules and figure code and changes none of them.

## Changes after the study

Code review of the pull request changed four things after the run. The score files and the tables
above were rebuilt from the saved grades with `score --replies-only`: no model was called, and the
study was not frozen or run again. `freeze --check` now names the changed files
(`combo_eval/run.py`, `score.py`, `study.py` and `combo_eval_cmd.py`).

- The detectable change now uses the two-sided value (1.960, not 1.645), like the sign test beside
  it. Its figures rose by about 13%. No p-value or verdict changed.
- Time, tokens and cost now count every attempt, not only the one that succeeded. Only `grok` is
  affected: its seconds rose from 527.5 to 636.7, and its tokens (54389 before) read
  `not recorded`.
- A pilot run now calls only the reports its score grades. No figure changed.
- A key check resumes an earlier answer only for the same model, document and key. No figure
  changed.

The command also loads the study modules only when a subcommand runs, so that `superclaude` still
starts on a system without `fcntl`.
