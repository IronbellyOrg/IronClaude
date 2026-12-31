# Live 7-reviewer panel (`@live7`)

Issue #346. This page records the panel shape for the live gateway, the `tier2b` model list and how to switch the panel on. The experiment data behind the shape is on the `346Claude-ab-experiment-artifacts` branch under `.dev/research/346-review-loop-experiments/` (`p19/rep/RESULTS.md`, `p19/pn1-variants/RESULTS.md`, `p19/roi/ROI-OF-EXTRA-REVIEWS.md`).

## Shape

| slot | tier | count | strategy | role |
|---|---|---|---|---|
| `t1b` | `tier1b` | 1 | fixed | anchor; first model of the tier (Claude Sonnet 5.6) |
| `t2` | `tier2` | 1 | random | parallel reviewer |
| `t2b` | `tier2b` | 1 | random | parallel reviewer |
| `t3` | `tier3` | 2 | random | parallel reviewers |
| `t4` | `tier4` | 2 | random | parallel reviewers drawn from GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5 and Grok 4.7 (`distinct_across_slots` keeps the two draws different) |

Seven reviewers, one Sonnet anchor and six parallel. The file is `src/superclaude/cli/review/data/review-panel.live7.json`; `@live7` is unchanged by the default-panel change described in the next section.

## Which models a panel may seat

GLM is never chosen as a review seat; a seat launched as haiku can still be answered by GLM when every other Tier 2 model has failed.

`review panel resolve` applies these rules to every panel, packaged or your own:

- A model whose id holds `glm` is left out of every seat and backup list. The tier lists still name it, and a call by name still reaches it.
- No large model is seated twice in one panel, and a seated large model is not listed as another seat's backup. Flash models, Muse Ember, GPT Luna and Claude Haiku may hold more than one seat. The program gives such a model more than two seats only when no other usable model is left. In normal work this refusal is an engineering choice.
- Tier 3 lists GLM 5.4 and Qwen 4 Max, so a panel that needs two Tier 3 seats fills the second from the `gateway` environment's Tier 3 stand-ins, which are Tier 2 models: `gpt-6.1-sol`, `grok-4.7`, `muse-wonder-1.0`. The result marks such a seat `stand_in: true`. When an earlier seat already holds Qwen 4 Max, both Tier 3 seats are stand-ins.
- When no different model is left for a seat, the command stops with a message that names the tier, for example `no model available for tier3: no different model is left for this seat (add one to environments.gateway.stand_ins.tier3 in the tier file)`. With `--strict-distinct` or `--hard-exclude-class` the seat is skipped and recorded in `skipped_slots` instead; the fixed anchor still stops.
- A custom tier file written before this change may need `environments.gateway.stand_ins.tier3` for `@classic` and `@live7`.
- Only seats are guaranteed distinct. Two seats can list the same unused backup, and a seated Qwen 4 Max can have no backup.

## The default panel (`@wonsol`, provisional)

With no template argument, no `SUPERCLAUDE_REVIEW_PANEL` and no `review-panel.json`, `superclaude review panel resolve` resolves the 3-reviewer `wonsol` panel. The default is chosen by reference: `src/superclaude/cli/review/data/review-default.json` (`{"schema": "review-default/1", "template": "wonsol"}`) names a packaged template, and `default_template_name()` in `src/superclaude/cli/review/panel.py` reads it. Changing `template` to `classic` switches the default back with no code change; a pointer with a wrong schema, a malformed name or a name with no packaged template fails with an error that names `review-default.json`. The lookup order is unchanged: explicit path, `SUPERCLAUDE_REVIEW_PANEL`, `.superclaude/review-panel.json` of the project, `~/.superclaude/review-panel.json`, then the pointer.

The default environment is `gateway`; Claude only is an explicit choice (`--env anthropic-only` or `SUPERCLAUDE_REVIEW_ENV=anthropic-only`). The default reaches reflect's pre-work check and the document review loop, not reflect's post-work check or `superclaude reflect run`.

| template | reviewers | what it is |
|---|---|---|
| `@wonsol` (the default) | 3: `t5a` anchor, `t5b`, `t5c` | `muse-wonder-1.0` (fixed anchor, falls back to `claude-sonnet-5-6`), `gpt-6.1-sol`, `muse-ember-1.1` |
| `@classic` | 4: `t1b` anchor, `t2`, `t3` x2 | the previous production default (1x Tier 1b anchor + 1x Tier 2 + 2x Tier 3) |
| `@live7` | 7 | the panel described above |

The three `wonsol` slots use the new tiers `tier5a` (`muse-wonder-1.0`, then `claude-sonnet-5-6`), `tier5b` (`gpt-6.1-sol` only) and `tier5c` (`muse-ember-1.1` only) in `review-tiers.default.json`. Each of `tier5b` and `tier5c` lists exactly one model so that its `random` slot is deterministic.

These three tiers are review-panel seats, not ccsession tiers. Their `alias` values (`review-seat-5a`, `review-seat-5b`, `review-seat-5c`) are deliberately not in the `claude-gw-tier<N>[1m]` form of the real gateway picker names used by `tier1a` to `tier4`: `review panel resolve` only copies them into its output and telemetry, and nothing in this repository launches a reviewer through them. `ccsession-models.json` and the Coder central defaults define Tiers 0 to 4 only, so no Tier 5 picker entry or `T5*Model` slot exists, and none is needed. The model each reviewer must run is the resolution's `model` field.

- In the `gateway` environment the default resolves to `muse-wonder-1.0`, `gpt-6.1-sol` and `muse-ember-1.1`.
- In the `anthropic-only` environment, chosen explicitly, it resolves to `claude-sonnet-5-6` for the anchor and `claude-haiku-5-5` stand-ins for the other two, so that environment runs no wonder, sol or ember model.
- A re-review (`--kind re-review`) resolves only the anchor. That reviewer changes from the Tier 1b model (Claude Sonnet 5.6) to `muse-wonder-1.0` in the `gateway` environment and stays `claude-sonnet-5-6` in `anthropic-only`.

**Status: provisional.** The owner ordered this default change although the confirming test did not meet its pre-registered bar: the found-fraction lead over the control was +0.099 and +0.109 with lower bounds -0.004 and -0.006, and the panel took 1.56 times the control's time. Only the model mix ships. The seat lenses, table caps and briefs of the evaluation harness are not part of this change, so the product panel chooses models only.

## What the experiments support

The experiments ran this shape with Claude Haiku 5.5 standing in for every non-Sonnet tier (the `anthropic-only` environment resolves `live7` to exactly 1 Sonnet + 6 Haiku). On one spec and a 44-defect ledger, blind-scored:

| panel | fixed per run (of 44) | weighted residual |
|---|---|---|
| 1 Sonnet + 3 Haiku (the shape of the `@classic` panel, the default before `@wonsol`) | 15.7 and 15.3 (two batches of 6) | 63.0 and 63.0 |
| 1 Sonnet + 6 Haiku (this shape) | 19.3 and 17.7 (two batches of 6) | 53.0 and 56.8 |

Pooled over both batches the extra Haiku reviewers add about 3 fixed defects per run (p = 0.013); the second batch alone is +2.3 (p = 0.17). These are Haiku stand-ins: the live Tier 2, 2b and 3 models are not Haiku, and Tier 4 mixes GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5 and Grok 4.7 (Haiku 5.5 is a real Tier 4 model). The live-environment evals in `346Claude-ab-experiment-artifacts:.dev/research/346-review-loop-experiments/p20/live-evals/` exist to measure that.

## `tier2b`

`tier2b` is declared in `review-tiers.default.json` with the gateway alias `claude-gw-tier2b[1m]` and, in packaged order, `gpt-6.1-terra`, `glm-5.4`, `qwen4-max`, `muse-wonder-1.0`. The owner-supplied 2026-11-11 list used `glm-5.3` and `Qwen3.8-max`; issue 926 replaces them in place on 2026-11-30, not as a new measurement of the historical experiment. `anthropic-only` still resolves it to the Haiku stand-in.

Packaged Tier 3 is GLM 5.4 and Qwen 4 Max, and Tier 4 remains GPT-6 Luna, Muse Ember 1.1 (added in second place by issue 523), Claude Haiku 5.5 and Grok 4.7 (issue 488 layout, with issue 926's in-place GLM/Qwen replacements). `tier2b` adds Terra beyond what the two Tier 3 seats can draw (their stand-ins include Muse Wonder 1.0), and no large model is drawn twice (see "Which models a panel may seat"). Whether the slot earns its place is a question for the live evals.

Packaged membership is not a deployed Coder change. Defaults inspected on 2026-11-30 still name
the old pair; the owner-filed follow-up must update slots, short aliases and model order together
without changing unrelated order/windows (issue 924 decision 10). Profile/picker 1M and external
slot 850K (Tier 2) / 900K (Tiers 2b/3) remain configuration, not verified replacement maxima.
Gateway metadata supplied no maximum limits. Tiny direct HTTP 200 responses reported the new IDs;
agent-file discovery, independent backend identity and quality remain unverified. The one issue
915/922/926 check is owned by issue 926; these observations do not rerun or relabel the old experiments.

No LiteLLM gateway entry is needed: the `claude-gw-*` aliases are built in the workspace by the ccsession shim (`local-gateway-alias-proxy.py`) from `ccsession-models.json` (version `2026-12-10.1` in the 6.4.0 release) and the workspace's `T<N>Model0M` env slots. This change adds Tier 2b to `MODEL-TIERS.md` and `ccsession-models.json`; the workspace needs the Coder central defaults that carry the Tier 2b slots (20261110-1 or later), and the gateway must serve the real model ids listed above.

A tier can still be declared as a placeholder (`"placeholder": true` with an empty `models` list): it validates, takes the environment's stand-in where one exists, and otherwise fails closed with `no model available for <tier> (placeholder tier: ...)`.

## Using it

```bash
superclaude review panel resolve --template @live7 --env anthropic-only --run-id demo
superclaude review panel resolve --template @live7 --env gateway --run-id demo   # seven reviewers; needs the Tier 2b slots in the workspace to run
```

`@NAME` selects a packaged template `review-panel.NAME.json`. `SUPERCLAUDE_REVIEW_PANEL=@live7` does the same for every review command, and a project file `.superclaude/review-panel.json` still takes precedence over the packaged default as before.

## Graders

A grader is the model that marks each review claim as blocking or minor. Two packaged templates each seat one grader:

| template | seat | model in the `gateway` environment |
|---|---|---|
| `@grader-a` | `tier5a`, fixed | `muse-wonder-1.0` |
| `@grader-b` | `tier5c`, fixed | `muse-ember-1.1` |

```bash
superclaude review panel grader --judge-model claude-opus-5-6 --run-id demo
superclaude review panel grader --judge-model claude-opus-5-6 --candidates @grader-b --run-id demo
superclaude review panel aggregate --mode majority seat-a.json seat-b.json
```

Neither command calls a model.

`review panel grader` picks a grader from another model family than the judge and prints it as JSON (`review-grader-resolution/1`). A model's family is its entry in the `classes` map of the tier file; a model with no entry is refused. A template is accepted only when it uses no stand-in seat and its models equal a setup listed in `src/superclaude/cli/review/data/review-grader-evaluated.json`, the setups that passed the study.

| option | meaning |
|---|---|
| `--judge-model` | model id of the judge; required, repeatable |
| `--candidates` | templates (`@NAME` or a file), comma separated, tried in order; default every packaged `grader-*` template in name order |
| `--run-id` | review loop id; required |
| `--env` | environment; default `gateway`, and `SUPERCLAUDE_REVIEW_ENV` is not read |
| `--tiers` | tier file (whole-file replacement) |
| `--evaluated` | another list of passing setups |

When no template fits, the command exits 1 with `FamilyCollision` and one reason for each template. With the packaged files:

- in the `gateway` environment a judge that is not a Muse model gets `@grader-a`; name `@grader-b` to seat Muse Ember;
- a Muse judge is refused;
- in the `anthropic-only` environment every judge is refused.

`review panel aggregate` combines the verdicts of several seats. Each seat file is a JSON object that maps a claim id to `true` (blocking) or `false` (minor), and all files must hold the same claim ids. It prints the mode, the seat names (from the file names) and, for each claim, `verdict` (`null` on a split), `score` (the share of seats saying blocking) and `votes`. `--mode` is `majority`, `unanimous` or `average`. In the study only `majority` could make a setup pass (its rule was frozen that way); the other two modes are reported only.

The study itself runs through `superclaude review grader-eval` (`freeze`, `preflight`, `run`, `score`, `verify`). Its report is [comparison.md](../../tests/review/grader_eval/comparison.md).

## Seating models in tests and evals

**In tests and evals, no panel or combination seats the same model twice unless it is a Flash model, Muse Ember, GPT Luna or Claude Haiku. Every other model gets one seat.**

The owner set this rule on 2026-12-24, after the grader study `grader-eval-1438-2`; that study's two-seat result stays in its report as history. The panel code now refuses such a doubled seat (see "Which models a panel may seat"). A test or eval that seats models some other way still has to follow the rule itself.
