# Review environment audit: is the default `gateway` everywhere?

Read-only audit. Source read: `origin/integration` after `git fetch origin -q` (via `git grep` and `git show`). Commands run from `/home/coder/workspaces/worktrees/IronClaude/issue-1007` (HEAD 8c7b36b63; its installed `superclaude` has the same `select_env` as integration, checked in the G-Q1 uv cache copy of panel.py lines 506-514). Line numbers are those of `origin/integration`; I read each file at the line before citing it, except where marked UNVERIFIED.

## Verdict

DEFAULT IS GATEWAY EVERYWHERE: no

## (a) Default environment of `superclaude review panel resolve`

Chosen by one function, `select_env` in `src/superclaude/cli/review/panel.py:505-514`:

1. `--env` if given.
2. else `$SUPERCLAUDE_REVIEW_ENV` if non-empty.
3. else `gateway` only when `$T3Model01` is non-empty (lines 512-513).
4. else the literal `"anthropic-only"` (line 514).

So there is no constant "default env". The default is anthropic-only unless `T3Model01` happens to be exported. The `--env` option itself has `default=None` (`panel_cmd.py:34-38`), the help text says "default: $SUPERCLAUDE_REVIEW_ENV, gateway when T3Model01 is set, else anthropic-only", and `panel_cmd.py:115` calls `pnl.select_env(env)`. The tier file has no `default` or `launch` key naming a default environment: `review-tiers.default.json` has only `environments.gateway` (available "all", `stand_ins {}`, `launch {}`) and `environments.anthropic-only` (see (c)). No other code defines a default env (grep for `select_env` finds only panel.py:505, panel_cmd.py:115 and tests).

Real runs (issue-1007, `@wonsol`, `--run-id audit-default`):

| Command | environment | reviewers (model, stand_in) |
|---|---|---|
| `env -u SUPERCLAUDE_REVIEW_ENV -u T3Model01 ... resolve` (neither set) | anthropic-only | claude-sonnet-5-5 false; claude-haiku-5-5 true; claude-haiku-5-5 true |
| `... --env gateway` | gateway | muse-wonder-1.0 false; gpt-6.1-sol false; muse-ember-1.0 false |
| `... --env anthropic-only` | anthropic-only | same as the first row |
| `T3Model01=x`, no `--env`, no var | gateway | not printed |
| `SUPERCLAUDE_REVIEW_ENV=anthropic-only` | anthropic-only | not printed |
| no `--template`, neither set | anthropic-only | not printed |

Note: the command you gave unsets only `SUPERCLAUDE_REVIEW_ENV`. In this agent shell `T3Model01=glm-5.3` is exported, so that exact command would print `gateway`. I also unset `T3Model01` to prove the true fallback. In any ccsession workspace that has a Tier 3 slot, the default is therefore gateway by accident of an unrelated variable; in any shell or CI job without it, the default is anthropic-only.

## (b) Callers that pass `--env` or set the variable

| Caller | file:line | What it does | Value |
|---|---|---|---|
| reflect skill, shadow step 1 (UC-1 `--t2-engine shadow`/`panel`) | `src/superclaude/skills/sc-reflect-protocol/SKILL.md:340` | Passes `--env anthropic-only` in the `review panel resolve --template @reflect-pre ...` command | anthropic-only, hard coded |
| spec-panel loop prompt | `src/superclaude/rules/prompts/document_review_loop_prompts.md:71` (mirror `plugins/superclaude/rules/prompts/document_review_loop_prompts.md:71`) | Runs `superclaude review panel resolve --run-id <loop id> --kind ...` with no `--env` | falls to `select_env` (T3Model01 rule) |
| `src/superclaude/commands/spec-panel.md`, `spec-panel-stoprule.md` and plugin copies | only the title line matches; they route through the loop prompt above (see `docs/reference/review-panel-callers.md`) | no env set | same fallback |
| workflow skill | no hit for `review panel`, `--env` or the variable in `src/superclaude/skills` or `commands`; it reaches reflect only through `/sc:reflect` (legacy engine by default) | none | n/a |
| `src/superclaude/cli/reflect/` | no hit for `SUPERCLAUDE_REVIEW_ENV` or `--env` | none | n/a |
| G-Q1 runner | `/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-all.sh:39` | Exports `SUPERCLAUDE_REVIEW_ENV=anthropic-only` for every `claude` call, with `ANTHROPIC_DEFAULT_OPUS/SONNET/HAIKU_MODEL` pinned to `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5` (lines 35-38) | anthropic-only |
| G-Q1 preflight | same file, line 61 | Sets the variable and also passes `--env anthropic-only` to `resolve --template @wonsol --strict-distinct`; output saved to `.../20261202-gq1/pins-wonsol-resolve.txt` (line 2: `"environment": "anthropic-only"`) | anthropic-only |
| docs | `docs/reference/review-panel-live7.md:69` (`--env anthropic-only` example) and `:70` (`--env gateway` example) | documentation commands | both |
| tests | see the test section below | | |

No other file under `src`, `plugins` or `docs` sets `SUPERCLAUDE_REVIEW_ENV` (grep over src, plugins, tests, docs). `docs/guides/suites-guide.md:454` mentions an "Anthropic-only tier" for eval suites, unrelated to the review panel.

## (c) Where a Claude stand-in replaces a non-Claude seat

Defined in `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.3.0):

| What | Where | Effect |
|---|---|---|
| `environments.anthropic-only.stand_ins` | tiers json, `anthropic-only` block (line 36 onward): `tier2`, `tier2b`, `tier3`, `tier4`, `tier5b`, `tier5c` each `["claude-haiku-5-5"]`; `available` is the four Claude ids; `launch` maps them to opus, sonnet, haiku, fable | Only for the anthropic-only environment. `resolve_slot` (`panel.py:524-575`) reaches stand-ins only when no model of the tier is `available` (or all are excluded by hard exclude/strict distinct); it then marks `stand_in: true`. `panel.py:662` passes `environment.get("stand_ins", {}).get(tier, [])`. |
| `environments.gateway.stand_ins` | `{}` with `available: "all"` | No stand-in exists in gateway. If an exclusion empties a tier, gateway raises `ExclusionExhausted` or `NoModelAvailable` instead of substituting. |
| `aliases.tier5a.models = ["muse-wonder-1.0", "claude-sonnet-5-5"]` | tiers json alias block | Not a stand-in but a model-list fallback, in every environment. It takes effect only when `muse-wonder-1.0` is unavailable or excluded (gateway: `--hard-exclude-class muse`, or a strict-distinct clash). Result has `fallback_depth 1`, `stand_in false`, so telemetry does not flag it. In anthropic-only it is the only candidate, so the anchor is Sonnet. |
| `aliases.tier1b.models = ["claude-sonnet-5-5", "gpt-6.1-sol", "muse-wonder-full-1.0"]` | tiers json alias block | Claude is listed first. A `fixed` slot picks the first available model, so the anchor of `@classic`, `@live7`, `@reflect-pre` is Sonnet 5.5 even in gateway (not a stand-in; `docs/reference/review-panel-live7.md:33` says so). |
| `aliases.tier4.models` lists `claude-haiku-5-5` second | tiers json alias block | Claude model in the normal gateway pool, not a stand-in. |

Default paths that can reach a stand-in: every path through `select_env` that falls to anthropic-only (no `--env`, no variable, no `T3Model01`): `review panel resolve` with the default template `@wonsol` (seats 2 and 3 become Haiku), the spec-panel loop prompt, any `--template @classic|@live7|@reflect-*`. The reflect shadow step reaches it with an explicit anthropic-only.

## (d) Defaults to anthropic-only, to an `ANTHROPIC_*` alias set, or documented otherwise

- `panel.py:506` docstring, `panel.py:514` return, `panel_cmd.py:37` help text: default is anthropic-only unless `T3Model01`.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md:340`: hard-coded anthropic-only (see (b)).
- `review-panel.reflect-pre.json:5` and `review-panel.reflect-pre-x2.json:5` (descriptions): "In anthropic-only it resolves to sonnet, haiku, opus", "executor sonnet in anthropic-only". Descriptive text, not behavior.
- `review-panel.live7.json:5` description mentions the anthropic-only resolution (my grep output was cut; UNVERIFIED beyond "In the anthropic-only environment it resolves to 1 S...").
- `docs/reference/review-panel-live7.md:31-33,39,69-70`: documents both environments for the default panel, lists anthropic-only in the first example, and never says which environment the command defaults to.
- `docs/reference/complexity-evaluator-evaluation.md:19`: lists `--env` among flags; default not stated (UNVERIFIED beyond the first characters of that line).
- `docs/reference/review-panel-callers.md`: documents callers; the default environment is not stated.
- ANTHROPIC_* alias sets (`ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL`): used by the reflect legacy engine (`src/superclaude/cli/reflect/runner.py:41-43`, `commands.py:28-35`, `SKILL.md:127,232`), `sc-brainstorm-protocol`, `ic`, and `ccsession` (`ccsession:1115-1117` exports `claude-gw-tier1a/1b/2[1m]`). They pick models for the legacy rotation, not the panel environment; `select_env` does not read them. The G-Q1 runner pins them to Claude ids (run-all.sh:35-38). I found no code that maps an `ANTHROPIC_*` set to an environment name.
- Tier-file note: `environments.anthropic-only.note` calls it "This experiment environment", yet it is the code default.

## Tests that pin the current default

- `tests/review/test_review_panel.py:331-341` `test_select_env_precedence`: asserts `select_env(None, {"T3Model01": ""}) == "anthropic-only"` (line 340) and `select_env(None, {}) == "anthropic-only"` (line 341), plus the T3Model01 gateway case (339) and variable over T3Model01 (334-337).
- `tests/review/test_review_cli.py:103-109` `test_panel_resolve_gateway_when_t3model01_is_set`: encodes the T3Model01 rule.
- `tests/cli/reflect/test_shadow_skill_contract.py:246` and `tests/cli/reflect/test_shadow_exit_script.py:27`: pin the exact `--env anthropic-only` argument list of the reflect skill command (SKILL.md:340). Must change with the skill.
- Not pinning the default, they only name the environment explicitly: `tests/review/test_review_cli.py` (lines 60, 81, 96, 186, 270), `test_review_panel.py`, `test_review_panel_exclusion.py`, `test_review_panel_live7.py`, `test_review_panel_reflect_profile.py`, `test_review_reflect_templates.py:22` (`ENV = "anthropic-only"`), `test_review_telemetry.py:36`, `test_review_loop_end_to_end.py:91`, `test_review_default_template.py:48`. They stay valid if the environment stays defined.
- Fixtures `tests/review/fixtures/panel-golden-default-live7.json`, `panel-golden-packaged-tiers.json`, `review-tiers.frozen-1.0.0.json`: golden outputs keyed `<template>|anthropic-only|<kind>`. A gateway golden needs adding if the default changes; existing keys stay valid.

Not verified: whether `tests` set `SUPERCLAUDE_REVIEW_ENV` through a conftest or autouse fixture (grep found only `test_review_cli.py:105` delenv and `test_review_panel.py:334-335`, so none found); whether the Coder template or `ccsession` exports `SUPERCLAUDE_REVIEW_ENV` (no hit in `src/superclaude/skills/ccsession-tag/ccsession`; the Coder template is outside the repo, UNVERIFIED); whether `plugins/` mirrors the reflect SKILL.md line 340 (my grep of `plugins` for `panel resolve` found only the loop prompt, so probably not, UNVERIFIED).

## Table of every place that is not gateway by default

| file:line | current behavior | what must change |
|---|---|---|
| `src/superclaude/cli/review/panel.py:505-514` | `select_env` falls to `"anthropic-only"` when `T3Model01` is empty; gateway only by that side variable | Return `"gateway"` as the final default; drop the `T3Model01` branch; fix the docstring. Keep `--env` and `SUPERCLAUDE_REVIEW_ENV` overrides. |
| `src/superclaude/cli/review/panel_cmd.py:37` | Help text states the T3Model01 rule and anthropic-only | Reword: "default: $SUPERCLAUDE_REVIEW_ENV, else gateway". |
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md:340` | `--env anthropic-only` hard coded in the shadow resolve command | Drop the flag or pass `--env gateway`. The same step's `ExclusionExhausted` and `@reflect-pre-x2` handling assumes Sonnet is the anchor under anthropic-only; re-check it in gateway, where there are no stand-ins and exhaustion raises. |
| `src/superclaude/rules/prompts/document_review_loop_prompts.md:71` and the `plugins/superclaude/...` mirror | No `--env`; inherits the T3Model01-dependent default | No edit needed once `select_env` defaults to gateway; optionally state "default environment is gateway". |
| `src/superclaude/cli/review/data/review-tiers.default.json`, `anthropic-only` block and `note` | Defines the Claude-only stand-in set (tier2, tier2b, tier3, tier4, tier5b, tier5c) and calls itself "This experiment environment" | May stay as an explicit opt-in, but must not be reachable by default. Optionally add a validated `default_environment: gateway` key so the data file names the default. |
| `review-tiers.default.json`, alias `tier5a` fallback to `claude-sonnet-5-5` | Claude fallback after `muse-wonder-1.0` in every environment | Owner call: remove it if "no Claude-only stand-in" includes this fallback; otherwise document it as a model-list fallback. |
| `review-panel.reflect-pre.json:5`, `review-panel.reflect-pre-x2.json:5`, `review-panel.live7.json:5` | Descriptions treat anthropic-only as the reference case | Reword with gateway first. |
| `docs/reference/review-panel-live7.md:31-33,39,69-70` | Anthropic-only example first; the command default is never stated | State the default as gateway; put the gateway example first. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-all.sh:39,61` and `pins-wonsol-resolve.txt` | Runs G-Q1 with anthropic-only and Claude-pinned aliases | Conflicts with the owner requirement; decide whether G-Q1 stays an explicit opt-in experiment or moves to gateway. |
| `tests/review/test_review_panel.py:331-341`, `tests/review/test_review_cli.py:103-109` | Pin the anthropic-only fallback | Rewrite to expect gateway with nothing set. |
| `tests/cli/reflect/test_shadow_skill_contract.py:246`, `tests/cli/reflect/test_shadow_exit_script.py:27` | Pin `--env anthropic-only` in the reflect skill command | Update with the skill. |
