issue: IronbellyOrg/IronClaude#915
pr: 964
## Issue
state: OPEN
title:
> [FEATURE] Allow agent calls to accept ccsession model IDs as well as standard CC model aliases
body:
> <!-- /sc:issue feature template (simple). -->
> 
> ## Feature Summary
> 
> Allow agent calls to accept ccsession model IDs as well as standard CC model aliases. An agent call and an agent file should be able to name a tier ID or a named model ID; humans and other skills and agents must be able to use it the same way.
> 
> ## Problem Statement
> 
> Today an agent call (the `model` parameter of Claude Code's Agent tool) accepts only the Claude Code aliases `sonnet`, `opus`, `haiku` and `fable`, according to the documented interface. In a ccsession tier workspace the launcher maps `opus` to `claude-gw-tier1a`, `sonnet` to `claude-gw-tier1b`, and `haiku` to `claude-gw-tier2` (owner decision of 2026-11-05, #384). One session can run at most three or four different models through agent calls, while the company gateway serves 13 distinct models in Tiers 1 to 4.
> 
> The owner wants to run evals of agent roles across those models before choosing the final model configuration. The first consumer is the Decide module of the review engine. With aliases alone, five agent roles cannot each run on a chosen model.
> 
> ### Known facts (verified 2026-11-27 unless marked)
> 
> - The Agent-call `model` parameter takes only aliases; agent-file frontmatter takes an alias, a full ID or `inherit` (Claude Code sub-agents documentation, read 2026-11-05 as recorded in `docs/reference/model-aliases.md`). The 2026-11-05 probes covered frontmatter and `--model`, not the Agent-call parameter, so whether a ccsession ID can ride on an agent call is UNVERIFIED.
> - A named ID is not a pin. The proxy treats a request for model X as "X first, then the other models of X's best tier" (`named_fallback` in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`). Out-of-usage errors switch at once; other server errors switch on the third consecutive failure with a growing 5-minute park. The proxy logs the served model per request (`RESPONSE backend served model=...`). No setting that turns failover off was found.
> - Policy: `tests/skills/test_model_alias_policy.py` fails any agent, skill or command `model:` that is not `opus`, `sonnet`, `haiku` or `inherit`, except the three `issue-worker` pins, and allows the text `claude-gw-tier` only in those pins, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/`. A pinned tier that is not served stops with `E-TIER-UNAVAILABLE`, with no alias fallback. Correction found while drafting: the test's allow-list (`TIER_TEXT_ALLOWED`, `tests/skills/test_model_alias_policy.py` lines 38-44) also allows `src/superclaude/cli/review/data/`, where the review engine's tier file keeps the tier ids.
> - Per-model quirks exist: the first model of Tier 2b returns HTTP 400 for the default `medium` effort (#516); context windows differ.
> - The owner can use all tier models. Size: start with 3 or 4 of the most likely models and a very small number of configurations, not the full matrix.
> - Failover protocols are in the works or already done; their current state and how they interact with this change are UNVERIFIED and are part of the work.
> 
> ## User Story
> 
> As the owner, I want to run agent roles on selected ccsession models, so that I can evaluate them before choosing the final model configuration.
> 
> ## Proposed Solution
> 
> A ccsession model ID is either a tier ID (`claude-gw-tier2`, a failover ladder of models) or a named model ID (`claude-gw-<model>`, which the gateway proxy builds for every non-Claude model). Support these alongside Claude Code aliases for agent calls and agent files, using the smallest supported route established by the investigation.
> 
> ### Open questions
> 
> 1. Can an agent call carry a ccsession ID, and if not what is the smallest supported route (env remap of the three aliases, generated agent files, or one `claude -p --model` process per role)?
> 2. How do the failover protocols affect which model serves a named ID, and how is "requested versus served" recorded?
> 3. What must change in `tests/skills/test_model_alias_policy.py` if ccsession IDs become allowed in agent calls and agent files?
> 4. Which 3 or 4 models and which few configurations come first?
> 
> ## Acceptance Criteria
> 
> - [ ] Establish whether an agent call can carry a ccsession ID and implement the smallest supported route, preserving standard aliases.
> - [ ] Agent calls and agent files can name tier IDs and named model IDs; humans and other skills and agents can use them the same way.
> - [ ] Resolve and document how failover affects named IDs and how requested versus served model is recorded; do not represent a named ID as a pin.
> - [ ] Decide and test the necessary alias-policy changes, including existing unavailable-tier behavior and model-specific effort and context constraints.
> - [ ] Choose the first 3 or 4 likely models and a very small number of configurations for role evals, including the Decide module as first consumer.
> 
> ## Out of Scope
> 
> The full model/configuration matrix is not the starting scope.
> 
> ## Components Affected (from `/sc:analyze`)
> 
> - `tests/skills/test_model_alias_policy.py` — frontmatter policy and tier-text allow-list.
> - `docs/reference/model-aliases.md` — alias mapping, documented Agent-call restriction and probe limits.
> - `src/superclaude/agents/*.md` — agent frontmatter; the three issue-worker pins are current exceptions.
> - `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` — `named_fallback`, error failover and served-model audit.
> - `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` — tier ordering and model windows.
> - `src/superclaude/cli/review/data/review-tiers.default.json` — review tiers referenced by the description.
> 
> Quick static pass: codegraph index_state=fresh, checked_at=2026-11-27T17:12:30Z; graph lookups unavailable (CLI-only access), so Grep and Read were used; auggie unavailable. No live Agent-call probe was performed.
> 
> ## Related Issues/PRs
> 
> - #384 — aliases; #488 and #489 — tiers; #516 — effort; #520 and #549 — review panel engine.
> - #523 — Tier 4 model; #546 — requested-model enforcement; #517 — effort-related proxy failover. These are related candidates, not confirmed duplicates.
> - Background analysis: `.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md` (local, not yet committed).
> 
> ## Priority
> 
> Medium: planned feature to enable model-selection evaluations.
> 
> ## Fix approach
> 
> Repo: IronbellyOrg/IronClaude. Base branch: integration.
> 
> Commands, in order: `/sc:workflow` for a checked plan, then `/sc:implement` on that plan, then `/sc:pr-submit --monitor 3` when shipping is requested.
> 
> Steps, in order:
> 
> - Step 1: Probe Agent-call and agent-file support, compare the alternatives, and inspect failover and requested-versus-served evidence in `docs/reference/model-aliases.md` and `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`; choose the initial models using `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`.
> - Step 2: Implement the supported route in the affected agent definitions and calling components identified by the probe, update `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md`, and preserve tier-unavailable behavior. Assumption: the exact calling components and implementation depend on the probe; no route has yet been established.
> 
> ## Test plan
> 
> - Tests to add or change: `tests/skills/test_model_alias_policy.py` for allowed IDs and retained policy boundaries; add route-specific tests for alias compatibility, tier and named IDs, failover attribution and unsupported models. Assumption: exact test location for the calling route depends on the probe.
> - Regression gate: `uv run pytest`, `make lint` and `make verify-sync`.
> - How a reviewer verifies: run `uv run pytest tests/skills/test_model_alias_policy.py -v` and the regression gate; all pass. Run a live Agent-call/frontmatter probe for the chosen route and compare requested and served models in the proxy audit; record any unavailable environment rather than claiming a pass.
> 
> <!-- sc:issue:create template=issue-feature-simple -->
> 
## Comments (6 of 6)
comment author=ironbelly association=MEMBER at=2026-11-27T20:08:00Z
> ## Owner approvals recorded from chat, 2026-11-27
> 
> Recorded by the coordinator agent from the owner's chat messages of 2026-11-27. The owner gave these in chat; this comment only records them.
> 
> 1. **Decision D1 (partial reversal of the 2026-11-05 alias-only rule, issue 384): approved.** The owner wrote "I approve decision D1 to a partial reversal". Primitives may name tier ids and maintained named model ids. The owner did not say whether that covers agent frontmatter only or also skills and commands, so that part is still open. No other decision from the brainstorm (D2 to D13) was answered.
> 2. **Access.** ccsession and the workspace configuration hide some models from some users in the `/model` list. The owner wants skills and agents to override that limit, and accepts the risk that users edit agents if it gives better output through skills, agents and pipelines. Code check by the agent: the proxy filters only the picker list; a request for a model in no allowed tier is forwarded as sent, with no failover (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` lines 706 to 711). Whether the company gateway accepts such a request for a given user is not verified.
> 3. **Models for evals (Decide's own stage one, not this issue's pilot).** Claude Sonnet 5.5 (baseline), Claude Opus 5.5 (explicit owner direction for this eval only), Muse Wonder 1.0, GPT-6.1 Sol, Muse Ember 1.0, GPT-6.1 Terra, `glm-5.4` and `qwen4-max`, plus three two-judge panels (Luna + Ember, Terra + Ember, Haiku + Luna). The owner states `glm-5.4` and `qwen4-max` exist and are called directly by id; they are not yet in the repository's model data or the ccsession list, and Claude Code needs a restart to show them.
> 
> Related: issue 917 (the Decide skill) is recorded as blocked by this issue and by issue 916. The Decide spec, where these approvals are also recorded, is posted as two comments on issue 917.
> 
comment author=ironbelly association=MEMBER at=2026-11-27T21:06:02Z
> Owner answers for decisions D2 to D10 of the brainstorm on this issue, recorded from the owner's chat answers of 2026-11-27 (D1 and the access override are already recorded in the earlier comment on this issue, so they are not repeated here). The list of decisions is the "Owner decisions list" section of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/merged-requirements.md` (a local file, not committed).
> 
> | ID | Owner answer | How it was read |
> |---|---|---|
> | D2 | Yes, `muse-ember-1.0` exists. | It stays in stage one. The pilot's smoke call still runs; an unserved Ember stops the plan and restarts it with 3 models. |
> | D3 | Second option: the 32 agents with no `model:` line keep inheriting and get an explicit `model: inherit` line. | A completeness test can then enforce 49 explicit outcomes. Migrating any of the 32 is not approved. |
> | D4 | A: production accepts failover silently. | Named ids are no stronger than aliases in production. Eval runs still stop on substitution (D9). |
> | D5 | Yes; "I don't care about breaking anyone outside the gateway." | Read broadly: general shipped agents may require the gateway. The D4 and D5 gates on issue 916 are cleared. |
> | D6 | b: keep `opus` as owner-approved exceptions. | Applied to both `auggie-reviewer` and `eval-suite-author`. `/sc:auggie-review --revagent sonnet` still overrides per run. |
> | D7 | Follow the caller. | `sc-bare-review` keeps its alias (`model: sonnet`) and its plugin mirror stays equal. No edit. |
> | D8 | No. | Undated native ids appear only as the `--model` argument inside eval code, never in files. |
> | D9 | Yes, accepted; the pilot may run. | The stop rule (an unserved, substituted or unknown answer stops new scoring) and the budget of 364 calls (ceiling 424) stand. |
> | D10 | Keep the pin map. | The three `issue-worker` tier pins stay as exact matches with their tests and the `E-TIER-UNAVAILABLE` stop rule. |
> 
> Not yet answered: D11 (reflect's default model), D12 (per-call aliases inside skills) and D13 (named id first or tier ladder). The agent does not hold answers for them.
> 
comment author=ironbelly association=MEMBER at=2026-11-27T22:38:54Z
> Owner answers for decisions D11 to D13 of the brainstorm on this issue, recorded from the owner's chat answers of 2026-11-27. They complete the list: D1 and the access override are in the first comment on this issue, and D2 to D10 are in https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969.
> 
> | ID | Owner answer | How it was read |
> |---|---|---|
> | D11 | Change it: reflect's default orchestrator model (`_DEFAULT_MODEL = "opus"` in `src/superclaude/cli/reflect/commands.py`, line 37) is no longer Opus. | Done through a separate issue, outside 915 and 916. The owner then said to file it: https://github.com/IronbellyOrg/IronClaude/issues/927. The replacement default (`sonnet` or the caller's model) is an open question in that issue. |
> | D12 | Accept as exceptions. | The per-call aliases written inside skills (`sc-recommend`, and `sc-adversarial-protocol`) stay as listed alias exceptions until the Agent tool's allowed model list widens. Whether the `sc-adversarial-protocol` "opus or sonnet" text is a real launch value is UNVERIFIED. |
> | D13 | The recommendation is approved. | Tier ladder for the 14 agents that carry an alias today: each gets the tier its alias already resolves to, so its behavior stays the same. Named ids only where an eval gives a reason. |
> 
> All thirteen decisions are now answered. Nothing has been implemented yet: no agent file, test or policy change, and the stage-one pilot has not run.
> 
comment author=clayphi association=MEMBER at=2026-11-28T21:18:54Z
> ## Accuracy check for #915
> 
> **Verdict:** current
> 
> Checked against `origin/integration` at 44e87731900b9f092110659e434603a23dafc869, and the pull requests merged since the issue was opened (1, list truncated: no). The one merged pull request (#931) changes only planning documents under `.dev/iterations/iteration-3/`; no source, test or doc file the issue names has changed since it was filed (the last commits on those files are dated 2026-11-26 or earlier). The actionable claims still hold. Three details changed or are unsupported by the repository (rows 2, 3 and 10) and one is unverified (row 1); none of them changes the work. Checks were made with Grep, Read and read-only `gh` calls; no live Agent-call probe was run, and codegraph and auggie were not used.
> 
> | # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
> |---|---|---|---|
> | 1 | "Today an agent call (the `model` parameter of Claude Code's Agent tool) accepts only the Claude Code aliases `sonnet`, `opus`, `haiku` and `fable`, according to the documented interface." | still true as documented; the live behaviour is UNVERIFIED by this check | `docs/reference/model-aliases.md:48` records the sub-agents page (read 2026-11-05). The page's own probes did not cover the Agent-call parameter (`docs/reference/model-aliases.md:56`). A second-hand note in issue #917's spec says an Agent call with `claude-gw-glm-5.3` was refused by the tool's input check on 2026-11-27; that is not reproduced here. |
> | 2 | "In a ccsession tier workspace the launcher maps `opus` to `claude-gw-tier1a`, `sonnet` to `claude-gw-tier1b`, and `haiku` to `claude-gw-tier2`" | changed (detail) | The launcher exports the ids with a `[1m]` suffix: `src/superclaude/skills/ccsession-tag/ccsession:1115-1117` (`claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`, `claude-gw-tier2[1m]`). The proxy strips `[1m]` before routing (`local-gateway-alias-proxy.py:679` and `:707`). The reference page still shows the bare ids (`docs/reference/model-aliases.md:26-35`); issue #922 tracks that page. |
> | 3 | "the company gateway serves 13 distinct models in Tiers 1 to 4" | unsupported by the repository (the tier data lists 12) | Distinct models in Tiers 1a, 1b, 2, 2b, 3 and 4 of `src/superclaude/cli/review/data/review-tiers.default.json:5-10` and `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:41-46`: claude-opus-5-5, claude-sonnet-5-5, gpt-6.1-sol, muse-wonder-full-1.0, glm-5.3, grok-4.7, Qwen3.8-max, muse-wonder-1.0, muse-spark-1.3, gpt-6.1-terra, gpt-6-luna, claude-haiku-5-5 = 12. `muse-ember-1.0` appears only as the review seat `tier5c` (`review-tiers.default.json:13`), not in `MODEL-TIERS.md`, although issue #523 (add it as a Tier 4 model) is closed. `glm-5.4` and `qwen4-max` appear nowhere outside `.dev/` (Grep). The 13 may count Ember or a gateway list this check cannot see. |
> | 4 | "The proxy treats a request for model X as 'X first, then the other models of X's best tier' (`named_fallback` in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`)." | still true | `local-gateway-alias-proxy.py:440-457` (best position across tiers, requested model first, then the tier's others); used for named requests at `:706-710`, after the alias is swapped back to the real id. |
> | 5 | "Out-of-usage errors switch at once; other server errors switch on the third consecutive failure with a growing 5-minute park." | still true | Module docstring `local-gateway-alias-proxy.py:17-20`; defaults `:123-126` (`FAILS_BEFORE_SWITCH` 3, `PARK_SECONDS` 300, `PARK_MAX_SECONDS` 3600, all env-tunable); `model_failed` `:482-502` doubles the park each time. The immediate-switch list is wider than out-of-usage (`SWITCH_RULES` `:396-414`: rate limit, credits, retired model and others). |
> | 6 | "The proxy logs the served model per request (`RESPONSE backend served model=...`)." | still true, with a limit | `local-gateway-alias-proxy.py:1025-1048`: the model is read from the first 8 KB of the streamed reply and logged only when found. No requested-versus-served pair is written on one line; the request side is logged as `REQUEST alias=... -> real=...` (`:697`) or as `TIER ...` lines. |
> | 7 | "No setting that turns failover off was found." | still true | The only knobs are `CCSESSION_COOLDOWN_SECONDS`, `CCSESSION_FAILS_BEFORE_SWITCH` (at least 1), `CCSESSION_PARK_SECONDS`, `CCSESSION_PARK_MAX_SECONDS` and `CCSESSION_FIRST_BYTE_TIMEOUT` (`:123-140`); a Grep for failover, disable and pin finds no switch. A model in no tier is forwarded as sent with no failover (`:706-711`). |
> | 8 | "`tests/skills/test_model_alias_policy.py` fails any agent, skill or command `model:` that is not `opus`, `sonnet`, `haiku` or `inherit`, except the three `issue-worker` pins" | still true | `test_model_alias_policy.py:24` (`ALIASES`), `:29-33` (pins), `:83-101` (the frontmatter test). Agent frontmatter today: 49 agent files (README excluded), 17 with a `model:` line (12 `sonnet`, 2 `opus` on `auggie-reviewer` and `eval-suite-author`, 3 pins), 32 with none; this matches the owner's D3 and D13 counts. |
> | 9 | "allows the text `claude-gw-tier` only in those pins, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/`. ... Correction found while drafting: ... `TIER_TEXT_ALLOWED`, `tests/skills/test_model_alias_policy.py` lines 38-44 ... also allows `src/superclaude/cli/review/data/`" | still true (the correction is right) | `test_model_alias_policy.py:38-44`. The reference page describes the older list and cites stale test line numbers (`docs/reference/model-aliases.md:9` and `:18`: lines 79-97 and 36-40; the frontmatter test is now at 83-101 and the list at 38-44), and does not mention the `review/data/` entry. |
> | 10 | "Per-model quirks exist: the first model of Tier 2b returns HTTP 400 for the default `medium` effort (#516)" | changed | #516 gave `issue-worker-t3` `effort: low` when Tier 3 (GLM-5.3 first) answered HTTP 400; Tier 2b now starts with GPT-6.1 Terra, and the reference page says it is not known that Terra accepts `medium` (`docs/reference/model-aliases.md:16`). Since commit 3c590e83e (2026-11-26, issue #517) the proxy moves to the next model when one rejects the thinking effort and does not park it (`local-gateway-alias-proxy.py:423-426`, `:969`), so a 400 on `medium` no longer stops a tier request; a named request to a model that is in no tier would still fail. |
> | 11 | "Failover protocols are in the works or already done; their current state and how they interact with this change are UNVERIFIED and are part of the work." | still true (open work) | Failover is implemented in the proxy for tier and named requests (rows 4 to 7); nothing in the repository records requested versus served together. Issue #546 (requested-model enforcement) is closed; #489, #520 and #549 are open. |
> | 12 | "Related Issues/PRs: #384 aliases; #488 and #489 tiers; #516 effort; #520 and #549 review panel engine; #523 Tier 4 model; #546; #517" | still true | Live state (read-only `gh`): #384, #488, #517, #523 and #546 closed; #516 merged; #489, #520 and #549 open. #916, #917, #922, #926 and #927 are open; #917 is listed as blocked by #915, and #915 has no open blocker. |
> | 13 | Owner comment 1: "the proxy filters only the picker list; a request for a model in no allowed tier is forwarded as sent, with no failover (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` lines 706 to 711)." | still true | `local-gateway-alias-proxy.py:706-711`: `named_fallback` returns None for a model in no tier, and the request goes to `_proxy(body=body)`. Whether the company gateway accepts such a request for a given user is not verified by this check. |
> | 14 | Owner comment 1: "`glm-5.4` and `qwen4-max` ... are not yet in the repository's model data or the ccsession list" | still true | Grep for `glm-5.4` and `qwen4-max` outside `.dev/` finds nothing; issue #926 (open) covers the data change. |
> | 15 | Owner comment 3 (D11): "reflect's default orchestrator model (`_DEFAULT_MODEL = "opus"` in `src/superclaude/cli/reflect/commands.py`, line 37)" | still true (not changed yet) | `src/superclaude/cli/reflect/commands.py:37`; issue #927 (open) owns the change, and `test_reflect_default_model_is_an_alias` (`test_model_alias_policy.py:176-180`) still expects an alias. |
> | 16 | "Background analysis: `.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md` (local, not yet committed)." | cannot be checked here | The path does not exist in this worktree; the owner comments name a coordinator checkout path instead. Not needed for the work. |
> 
> ### Merged pull requests that touch this issue
> 
> | PR | Title | Relevant files | Effect on the issue |
> |---|---|---|---|
> | #931 | docs(iteration-3): add Clay's addendum epic E2B and nine story files | `.dev/iterations/iteration-3/stories/915.md`, `.dev/iterations/iteration-3/epics/E2B-clay.md`, `.dev/iterations/iteration-3/README.md` | Planning text only. The story file binds the route (probe first; policy-test allow-list rule; no headless `claude -p` route until the owner confirms; the pilot uses the agent-file route only) and moves the issue into Iteration 3. No source change. |
> 
> <!-- sc:issue:accuracy-check -->
> 
comment author=clayphi association=MEMBER at=2026-11-28T21:18:55Z
> ## Claimed by @clayphi
> 
> - **ClickUp:** skipped (no_workspace)
> - **Accuracy check:** current (see the accuracy-check comment on this issue)
> 
> ### Summary
> 
> Establish the supported route for selecting ccsession model IDs in agent calls, then align the model policy test and record a small agent-file-only pilot. Keep the owner hold on headless Claude, existing model exceptions, production failover, and evaluation invalidation rules intact.
> 
> - **Effort estimate:** 15 hours
> - **Complexity:** medium
> - **Type:** feature
> - **First next step:** `/sc:workflow .dev/issues/915/issue-summary.md --depth quick --handoff none`
> 
> ### Files
> 
> - Summary: `.dev/issues/915/issue-summary.md`
> - Next steps: `.dev/issues/915/next-steps.md`
> - Analysis: `.dev/issues/915/analysis/`
> 
> These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.
> 
> <!-- sc:issue:claim -->
> 
comment author=clayphi association=MEMBER at=2026-11-29T17:08:11Z
> A pull request merged: IronbellyOrg/IronClaude#935 on 2026-11-29, by clayphi, commit ad578b9. The closeout checked whether this issue is done, and it is not yet.
> 
> What remains:
> - Establish whether an agent call can carry a ccsession id and build the smallest supported route (delivered in part by PR #935)
> - Agent calls and agent files can name tier ids and named ids, humans and other skills the same way (delivered in part by PR #935)
> - Choose the first 3 or 4 models and run role evals with the Decide module first (no pull request yet)
> 
> Why: The pull request delivers the agent-file route, policy and failover documentation, but per-call Agent ids stay alias-only and the three-model pilot was invalid and unscored, so the issue stays open.
> 
> The issue stays open.
> <!-- sc:closeout pr=935 verdict=not_done -->
## Pull request 964
PR #964 state=MERGED files=35/35 files_truncated=no
file: .dev/research/915-effort-limits-20261201/agent-call-results.txt
file: .dev/research/915-effort-limits-20261201/call-order.txt
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-ember-high.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-ember-low.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-ember-max.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-ember-medium.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-ember-xhigh.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-glm-high.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-glm-low.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-glm-max.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-glm-medium.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-glm-xhigh.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-qwen-high.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-qwen-low.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-qwen-max.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-qwen-medium.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-qwen-xhigh.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-sol-high.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-sol-low.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-sol-max.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-sol-medium.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-sol-xhigh.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-terra-high.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-terra-low.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-terra-max.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-terra-medium.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-terra-xhigh.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-wonder-high.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-wonder-low.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-wonder-max.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-wonder-medium.md
file: .dev/research/915-effort-limits-20261201/probe-agents/p915-wonder-xhigh.md
file: .dev/research/915-effort-limits-20261201/proxy-window.txt
file: docs/reference/model-aliases.md
file: tests/skills/test_model_alias_policy.py
base: integration
merged_at: 2026-12-01T04:01:00Z
closing_references: 
checks: 6 of 6 (results of the head commit; data)
> check: Test on Python 3.10 status=COMPLETED conclusion=SUCCESS
> check: Swarm imm acceptance lane status=COMPLETED conclusion=SUCCESS
> check: Swarm inv acceptance lane status=COMPLETED conclusion=SUCCESS
> check: Lint, Plugin, Sync and Dependency Checks status=COMPLETED conclusion=SUCCESS
> check: SuperClaude Doctor Check status=COMPLETED conclusion=SUCCESS
> check: Test Summary status=COMPLETED conclusion=SUCCESS
body:
> ## Summary
> 
> Part 3 of #915: the model-specific effort limits of acceptance criterion 4, tested live through the gateway and enforced in the alias policy test.
> 
> - **Test.** Thirty agent-file calls, six gateway models (`gpt-6.1-sol`, `gpt-6.1-terra`, `muse-wonder-1.0`, `muse-ember-1.0`, `qwen4-max`, `glm-5.4`) at `low`, `medium`, `high`, `xhigh` and `max`, each with `model:` and `effort:` in the agent file and no per-call `model`. Models that share a tier were never called at the same time, so a swap inside a tier could not be hidden.
> - **Result.** 29 calls were served by the requested model (proxy log: the request line for the picker ID, then `RESPONSE backend served model=<same native model>`). `glm-5.4` at `medium` was refused with HTTP 400: "This model always engages in thinking and cannot be disabled; please use low, high, or max". That refusal also shows the agent file's `effort:` reaches the model.
> - **Policy.** `tests/skills/test_model_alias_policy.py` gains `REFUSED_EFFORTS` (`claude-gw-glm-5.4`: `medium`). An agent that names such a model must set an accepted `effort:`; with no line it inherits the caller's effort, which may be `medium`. A violating agent file was added locally, the new test failed with its path, and passed again once the file was removed.
> - **Docs.** `docs/reference/model-aliases.md` gains "Effort limits observed on 2026-12-01": the 6 by 5 table, the silent tier3 fallback for a named `glm-5.4` at `medium` (read from `_forward_tier`, not observed, because tier3 is not allowed in this workspace), and the note that `gpt-6.1-terra` accepts `medium`.
> 
> ## Evidence
> 
> `.dev/research/915-effort-limits-20261201/`: the 30 probe agent files, the call order with start times, the proxy log window, and the one agent-call error.
> 
> ## Not done here
> 
> - Context windows were not tested; they stay the configured windows of `MODEL-TIERS.md`, maximum supported context UNVERIFIED.
> - The Decide module and its role evals belong to #917 (owner direction recorded on #915: "Decide's own stage one, not this issue's pilot").
> - The `effort: low` line of `issue-worker-t3` is left unchanged, although its first model accepts `medium`.
> 
> ## Verification
> 
> `uv run pytest tests/skills/test_model_alias_policy.py` 167 passed; `make lint` clean; `ruff format --check` clean.
> 
> Refs #915
> 
> 🤖 Generated with [Claude Code](https://claude.com/claude-code)
> 
## Pull request 931
PR #931 state=MERGED files=11/11 files_truncated=no
file: .dev/iterations/iteration-3/README.md
file: .dev/iterations/iteration-3/epics/E2B-clay.md
file: .dev/iterations/iteration-3/stories/354.md
file: .dev/iterations/iteration-3/stories/721.md
file: .dev/iterations/iteration-3/stories/761.md
file: .dev/iterations/iteration-3/stories/877.md
file: .dev/iterations/iteration-3/stories/879.md
file: .dev/iterations/iteration-3/stories/901.md
file: .dev/iterations/iteration-3/stories/915.md
file: .dev/iterations/iteration-3/stories/922.md
file: .dev/iterations/iteration-3/stories/926.md
base: integration
merged_at: 2026-11-28T21:10:33Z
body:
> On 28 Nov 2026 nine issues of Clay's Iteration 3 epic E2 were moved from Iteration 4 into Iteration 3 (#901, #354, #915, #922, #879, #761, #721, #877, #926). Only the board's Iteration field changed.
> 
> This PR adds the addendum epic file (`.dev/iterations/iteration-3/epics/E2B-clay.md`), nine story files (`.dev/iterations/iteration-3/stories/<issue>.md`) and one new row in `.dev/iterations/iteration-3/README.md`. The epic's workflow text is copied from `epics/E2-clay.md`.
> 
> The story files carry Clay's instructions of 28 Nov. For example, #354 is investigate-first, and #761, #721 and #877 stop for his review.
> 
> This is documentation only and changes no code.
> 
> 🤖 Generated with [Claude Code](https://claude.com/claude-code)
> 
## Pull request 933
PR #933 state=MERGED files=51/51 files_truncated=no
file: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/TASK-WF-issueSummary-20261128-212940.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/artifacts/archive-undo.txt
file: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/artifacts/codegraph-grounding.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/return-contract.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/source.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/TASK-WF-issueSummary-20261128-231401.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/codegraph.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/extras-environment.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/final-review.txt
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/old-plan.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/plan.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/failover-inflight.pty
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/halt-after.pty
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/halt-before.pty
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/presentation-evidence.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/screen-failover-proxy.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/screen-summary.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/shared-file-gate.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prior-findings.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/re-review-brief.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/re-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/retries/T1/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/retries/T1/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/retries/T2/probe-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/retries/T2/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/retries/T2/prompt-2-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/retries/T2/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/retries/T2/review-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/revision-log.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t1-contract-tests.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t1-review.txt
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-contract-tests-fix.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-contract-tests.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-final-extras.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-format-fix.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-format.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-lint-fix.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-lint.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-proxy-tests.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-readonly-tests.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-rereview.txt
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-review.txt
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-sync-dev.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/t2-verify-sync.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/progress.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/return-contract.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261128-231401/source.md
file: src/superclaude/core/WORKER-CONTRACT.md
file: tests/skills/test_worker_contract.py
base: integration
merged_at: 2026-11-29T00:03:56Z
body:
> # Pull Request
> 
> ## Summary
> 
> Define one bounded, coordinator-owned continuation message for a worker whose latest turn ended on an API error. Positive terminal-error and idle-at-prompt evidence are both required, and automatic retries or silent failover always veto input.
> 
> ## Changes
> 
> - Add the API-error state and one continuation subsection to WORKER-CONTRACT.md, with fresh eligibility checks and explicit protected-session/wait vetoes.
> - Reuse the existing L2 send allowance: reserve durably before input, record receipt or uncertainty afterward, and never refund uncertain sends across sweeps/resumes.
> - Prevent a second generic status message or an API-error-driven restart. Preserve same-brief, settlement, approval and read-only boundaries.
> - Extend the existing static contract checks, including individual-clause removal and reversed-accounting-order checks. No proxy, observer, scheduler or runtime detector changes.
> 
> ## Related Issues
> 
> Refs #901. Live coordinator-to-worker recovery remains unverified; this delivers the iteration story's contract-and-tests scope only.
> 
> ## Skill, command or agent changes (not available yet)
> 
> Not applicable: this PR does not change a skill, command or agent.
> 
> ## Checklist
> 
> ### Git Workflow
> 
> - [x] Submitted through `/sc:pr-submit --monitor 3` to `IronbellyOrg/IronClaude`, base `integration`.
> - [x] Topic branch `clayphi/issue-901`, pushed only to fork `origin`.
> - [x] Fetched origin and verified `origin/integration` is already an ancestor of HEAD; no rebase needed and no other shared-contract change was dropped.
> - [x] Conventional commit with required attribution. Managed `.dev/tasks/` evidence included; `.dev/issues/` and generated `.claude/` excluded.
> 
> ### Code Quality
> 
> - [x] One-purpose delivery: worker contract and its matching regression test file, plus required managed task evidence.
> - [x] Existing test conventions reused; pre-existing assertions preserved; no new dependency.
> - [x] Added positive and individual-clause mutation regress
## Pull request 935
PR #935 state=MERGED files=100/140 files_truncated=yes
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/archive-undo.txt
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/codegraph-grounding.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/REPORT.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/adversarial/merged-verdict.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/artifacts/input-snapshot.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/artifacts/route-evidence.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/artifacts/scoring-notes.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/artifacts/tier_decision.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/audit.log
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/coverage-check.py
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/coverage.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/evidence-validation.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/base-selection.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/debate-rules.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/debate-transcript.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/diff-analysis.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/invariant-probe.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/merge-log.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/orchestrator-log.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/refactor-plan-review.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/refactor-plan.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/return-contract.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/compare_passes.py
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/convergence-round1.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/convergence-round2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/convergence.py
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/merge-validation.txt
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/position-bias-pre-reeval.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/position-bias.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/qual-brief.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/qual-final-tables.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/qual-pass-1.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/qual-pass-2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/qual-reeval.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/qual_tables.py
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/quant-scores.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/quant.py
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/reeval-brief.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/scoring/validate_merge.py
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/_part-header.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/_part-r2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/_part-r25.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/_part-tail.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round1-advocate-1.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round1-advocate-2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round1-advocate-3.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round1-brief.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2-advocate-1.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2-advocate-2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2-advocate-3.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2-brief.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2_5-probe-brief.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2_5r-advocate-1.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2_5r-advocate-2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2_5r-advocate-3.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/transcripts/round2_5r-brief.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/variant-1-original.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/variant-2-original.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial/variant-3-original.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/merged-output.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/merged-verdict.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/return-contract.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reuse-audit.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-briefs/reviewer-1.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-briefs/reviewer-2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-briefs/reviewer-3.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-1-calibration.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-1.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-2-calibration.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-2.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-3-calibration.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/reviewer-cards/reviewer-3.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/snapshot.py
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/t1-calibration.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/t1-card.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/verify-logs/invocations.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/return-contract.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/source.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/TASK-WF-issueSummary-20261129-023956.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/codegraph-grounding.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/codegraph.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/final-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/plan.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/re-review-brief.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/re-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T1/diff-1.patch
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T1/notes.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T1/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T1/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T2/probe-1-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T2/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T2/prompt-1-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T2/prompt-1-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T2/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T2/review-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T3/notes.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T3/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/retries/T3/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-023956/artifacts/scratch/issue915-probe-sol.md
base: integration
merged_at: 2026-11-29T17:06:15Z
body:
> # Pull Request
> 
> ## Summary
> 
> Allow maintained ccsession picker IDs through authored agent definitions while keeping skill and command frontmatter alias-only. The exposed per-call Agent model argument remains alias-only; this PR does not change the tool schema.
> 
> ## Changes
> 
> - Reuse the existing frontmatter parser and launcher's alias generator. Add one folder-boundary policy for agent files, review-tier data and a conditional, UNVERIFIED eval-slot reserve. Reject unknown/native IDs in agent frontmatter and IDs in skill/command frontmatter.
> - Preserve the three exact issue-worker pins and stop behavior. Separately enforce opus for auggie-reviewer and eval-suite-author. Keep sc-bare-review's sonnet alias and reflect's default unchanged.
> - Document the supported file route: literal maintained model frontmatter, then Agent(subagent_type) without a per-call model override. A named ID is not a pin; production retains silent failover, while evaluation stops scoring unserved, substituted or unknown identity.
> - Change only the review-tier gateway note and its three matching fixture hashes. No runtime, tier-list, production agent-model or access-rule change.
> - Preserve the checked plan, original failed checks, reviews, attempt records and exact scratch definitions under .dev/tasks. Remove only active project scratch copies before sync checks.
> 
> ## Related Issues
> 
> Refs #915. Live named-backend delivery and downstream acceptance outside allowed tiers remain unverified. Newly authored scratch agent types were unavailable in this running session; all three pilot models are INVALID and unscored. No headless, direct HTTP, generated dispatcher or environment-remapping workaround was used. The full Decide matrix, production agent migration, broad alias refresh and new GLM/Qwen placement remain with their owning issues.
> 
> ## Skill, command or agent changes (not available yet)
> 
> Maintainer work authorized by issue915: routing documentation inside ccsession-tag changes, but no skill entrypoi
## Pull request 941
PR #941 state=MERGED files=74/74 files_truncated=no
file: .dev/iterations/iteration-3/stories/922.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/REPORT.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/adversarial/merged-verdict.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/calibration-1.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/calibration-2.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/calibration-3.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/evidence-validation.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/grounding.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/input-snapshot.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/t1-calibration.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/tier_decision.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/coverage-card.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/base-selection.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/debate-transcript.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/diff-analysis.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/invariant-probe.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/merge-log.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/merged-verdict.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/refactor-plan.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/return-contract.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/variant-1-original.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/variant-2-original.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/adversarial/variant-3-original.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/merge/merged-reviewer-card.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/metrics.json
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/return-contract.yaml
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/reviewer-briefs/reviewer-1.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/reviewer-briefs/reviewer-2.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/reviewer-briefs/reviewer-3.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/reviewer-cards/reviewer-1.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/reviewer-cards/reviewer-2.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/reviewer-cards/reviewer-3.md
file: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/t1-card.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-171648/TASK-WF-issueSummary-20261129-171648.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-171648/artifacts/archive-undo.txt
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-171648/artifacts/codegraph-grounding.md
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-171648/return-contract.yaml
file: .dev/tasks/archive/TASK-WF-issueSummary-20261129-171648/source.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/TASK-WF-issueSummary-20261129-182834.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/codegraph.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/final-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/old-plan.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/owner-decisions.jsonl
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/plan.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/prior-findings.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/re-review.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/re-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/retries/T1/notes.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/retries/T1/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/retries/T1/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/retries/T2/notes.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/retries/T2/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/retries/T2/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/revision-log.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-1-links.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-1-review-input.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-1-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-1-tests.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-1.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-2-links.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-2-review-input.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-2-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-2-scope.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-2-sync.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-2-tests.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/artifacts/task-2.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/progress.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/return-contract.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261129-182834/source.md
file: docs/memory/reflect/deviation-patterns-issue-922.md
file: docs/reference/model-aliases.md
file: src/superclaude/cli/review/data/review-tiers.default.json
file: src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
file: tests/review/fixtures/panel-golden-packaged-tiers.json
base: integration
merged_at: 2026-11-30T02:52:06Z
body:
> # Pull Request
> 
> ## Summary
> 
> Refresh the model environment reference against the current launcher, proxy and shipped policy, preserving PR #935 rather than presenting its policy as pending. Only issue #916's agent migration remains pending.
> 
> ## Changes
> 
> - Document exact `[1m]` alias exports with access/inherited-value/refresh conditions, tier versus named IDs, Agent-call restrictions and authored-agent route.
> - Explain immediate/count-based failover, request-feature and context handling, gateway failures, requested-versus-served attribution limits, reviewer diversity and primary/fallback adviser launches.
> - Quote the six dated owner decisions, link maintained tier contents instead of copying names, and distinguish six gateway-tier entries from three review seats.
> - Add small documentation clarifications to MODEL-TIERS.md and the gateway note. No selection, access, model ordering, window, agent, retry or reflect-default behavior changes.
> - Refresh only the three coupled golden hash values. All parsed runtime JSON outside the gateway note and all frozen fixtures remain unchanged.
> - Include the required checked plan, one surgical plan repair, independent per-task/final reviews and evidence. The completed package is `.dev/tasks/done/TASK-WF-issueSummary-20261129-182834/`.
> 
> ## Related Issues
> 
> Fixes #922. Preserves #915 / PR #935; #916, #926 and #927 retain their separate work.
> 
> ## Skill, command or agent changes (not available yet)
> 
> No skill/command/agent execution contract or model field changes. MODEL-TIERS.md is a companion reference inside the existing ccsession package. This is not a new primitive or an evaluation proposal.
> 
> ## Checklist
> 
> - [x] Topic branch rebased onto `origin/integration`; pushed only to the fork.
> - [x] Conventional commit with required attribution.
> - [x] Required `.dev/tasks` packages and their evidence included; no `.claude/` mirrors or `.dev/issues/` files committed.
> - [x] Four delivery files only: reference page, companion document, explanatory
## Pull request 947
PR #947 state=MERGED files=99/99 files_truncated=no
file: .dev/iterations/iteration-3/stories/926.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/TASK-WF-issueSummary-20261130-031007.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/claim-evidence/accuracy-check.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/claim-evidence/analyze-ccsession-tag.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/claim-evidence/index.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/claim-evidence/scout.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/codegraph-grounding.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/codegraph.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/final-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/final-state-after.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/final-state-before.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/full-pytest.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/full-suite-limit.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/gateway-observations.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/lint.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/model-tier-check.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/REPORT.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/adversarial/merged-verdict.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/calibration-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/calibration-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/calibration-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/citation-spotcheck.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/coverage-recomputed.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/coverage.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/evidence-validation.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/input-snapshot.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/run-state.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/t1-calibration.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/artifacts/tier_decision.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/audit.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/base-selection.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/debate-transcript.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/diff-analysis.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/invariant-probe.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/merge-log.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/merged-verdict.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/refactor-plan-review.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/refactor-plan.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/return-contract.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/forced-l3-advocate-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/forced-l3-advocate-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/forced-l3-advocate-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/forced-l3-positions-advocate-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/forced-l3-positions-advocate-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/forced-l3-positions-advocate-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/round1-advocate-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/round1-advocate-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/round1-advocate-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/round2-advocate-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/round2-advocate-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/rounds/round2-advocate-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/scoring/qual-pass-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/scoring/qual-pass-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/scoring/qual-reeval.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/variant-1-original.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/variant-2-original.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/adversarial/variant-3-original.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/merge/merged-review-card.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/metrics.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/return-contract.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/reviewer-briefs/reviewer-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/reviewer-briefs/reviewer-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/reviewer-briefs/reviewer-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/reviewer-cards/reviewer-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/reviewer-cards/reviewer-2.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/reviewer-cards/reviewer-3.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/reflect-pre/t1-card.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/retries/T1/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/retries/T1/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/retries/T2/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/retries/T2/q0-head
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/sync-dev.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t1-consistency.py
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t1-lint.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t1-qa.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t1-static-check.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t1-tests.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t1.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t2-qa.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t2-static-check.json
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/t2.diff
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/artifacts/verify-sync.log
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/progress.md
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/return-contract.yaml
file: .dev/tasks/done/TASK-WF-issueSummary-20261130-031007/source.md
file: docs/memory/reflect/deviation-patterns-issue-926.md
file: docs/reference/review-panel-live7.md
file: plugins/superclaude/skills/sc-implement-protocol/refs/retry.md
file: src/superclaude/cli/review/data/review-tiers.default.json
file: src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
file: src/superclaude/skills/ccsession-tag/README.md
file: src/superclaude/skills/ccsession-tag/ccsession-models.json
file: src/superclaude/skills/sc-implement-protocol/refs/retry.md
file: tests/review/fixtures/panel-golden-packaged-tiers.json
file: tests/review/test_review_panel.py
file: tests/review/test_review_panel_live7.py
file: tests/skills/test_model_alias_policy.py
file: tests/unit/test_ccsession_tag.py
file: tests/unit/test_ccsession_tiers.py
base: integration
merged_at: 2026-11-30T17:31:18Z
body:
> # Pull Request
> 
> ## Summary
> 
> Replace the two active packaged models in place: `glm-5.3` -> `glm-5.4`, and `Qwen3.8-max` -> exact lowercase `qwen4-max`. Keep tier positions, unrelated models, configured windows and routing behavior unchanged. This is a package update, not a deployed Coder defaults migration.
> 
> ## Changes
> 
> - Update current profiles, curated picker IDs/display labels, large-context membership and review-tier names/classes. Advance the package data versions so stale caches lose to the new bundle.
> - Extend existing regression checks for both catalog generations, exact ordered tier lists, profile/picker agreement, cache precedence and maintained aliases. Refresh only the live packaged golden; frozen fixtures and runtime routing stay unchanged.
> - Update current documentation while retaining dated predecessor measurements. New models remain unscored and unpriced. Preserve the merged changes from PRs #935 and #941, including attribution, silent-failover and review-seat rules.
> - Preserve one combined observation/check for issues #915, #922 and #926 in the tracked task package. No repeated per-issue pilots.
> 
> ## Related Issues
> 
> Fixes #926. Shared check for #915 and #922. Exact vectors are for later consumers #917, #924 and #10554.
> 
> ## Skill, command or agent changes
> 
> Issue #926 authorizes this bounded model-data/documentation update. No agent pins, retry rungs, tier access, command behavior, dependencies or routing abstractions changed. The retry reference and its plugin mirror only clarify the dated external deployment state. The current targeted run and shared record provide before/after evidence; no unavailable ROI threshold or prior evaluation approval is claimed.
> 
> ## Checklist
> 
> - [x] Feature branch on the fork; no missing `origin/integration` commits after fetch.
> - [x] Conventional commit, bounded model replacement, runnable regression checks and current documentation.
> - [x] Independent task reviews and fresh final review passed; task package archived by the
## Pull request 960
PR #960 state=MERGED files=100/148 files_truncated=yes
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/TASK-WF-issue915Part2-20261130-212020.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/codegraph-grounding.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/codegraph.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardA.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/cardB.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/child-prompt.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/gold.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/questions.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/results.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/results.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/NOTE.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/launch.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/proxy-window.log
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/calls.jsonl
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-base-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-base-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-sol-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-sol-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-sol1m-receipt.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-terra-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-terra-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-wonder-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/raw/issue915-probe-wonder-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/results.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run1/results.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/cardA.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/cardB.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/child-prompt.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/launch.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/proxy-window.log
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/questions.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/calls.jsonl
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-base-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-base-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-sol-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-sol-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-sol1m-receipt.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-terra-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-terra-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-wonder-cardA.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/raw/issue915-probe-wonder-cardB.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/results.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/results.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/scratch-agents/issue915-probe-base.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/scratch-agents/issue915-probe-ember.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/scratch-agents/issue915-probe-sol.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/scratch-agents/issue915-probe-sol1m.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/scratch-agents/issue915-probe-terra.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/scratch-agents/issue915-probe-tier.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/scratch-agents/issue915-probe-wonder.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/pr-body.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/in-session-sol1m.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/launch-records.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/orca-terminal-list-20261130.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/probe-evidence.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/smoke-proxy-window.log
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/smoke-results.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/smoke-results.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/advice-3-a.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/advice-3-b.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/approach-2.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/artifacts-2/pilot/cardA.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/artifacts-2/pilot/cardB.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/artifacts-2/pilot/child-prompt.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/artifacts-2/pilot/gold.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/artifacts-2/pilot/questions.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/artifacts-2/pilot/score.py
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/attempt-2.diff
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/delta-2.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/delta-3.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/diff-1.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/diff-2.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/diff-3.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/extras-2.log
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/notes.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/prior-2.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/prior-3.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/probe-1-1.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/prompt-2-1.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/prompt-3-1.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/q0-head
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/revert-2.done
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/revert-2.log
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/review-1.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1/review-2.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T1_brief-3.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T2/diff-1.txt
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T2/notes.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T2/prompt-1-1.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T2/q0-head
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/advice-3-a.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/advice-3-b.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/approach-2.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/artifacts-2/probe/in-session-sol1m.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/artifacts-2/probe/probe-evidence.md
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/artifacts-2/probe/smoke-proxy-window.log
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/artifacts-2/probe/smoke-results.json
file: .dev/tasks/done/TASK-WF-issue915Part2-20261130-212020/artifacts/retries/T3/artifacts-2/probe/smoke-results.md
base: integration
merged_at: 2026-12-01T00:47:25Z
body:
> ## Summary
> 
> Part 2 of #915. It settles by live test whether an Agent call can carry a ccsession id, records the supported route, re-checks what pull request #935 documented about that route, and runs a small role-eval pilot of four models with the proxy log's served-model line as proof.
> 
> - **Per-call Agent `model`: no.** `Agent(model: "claude-gw-tier2")` is refused at run time with `InputValidationError ... expected one of "sonnet"|"opus"|"haiku"|"fable"` (2026-11-30). Per-call IDs stay alias-only.
> - **Agent files: yes.** `model: <tier id or named id>` in `.claude/agents/<name>.md`, then `Agent(subagent_type=...)` with no `model`. The type is listed from the turn after the file is written, and always in a session started after it exists (a same-turn call said "not found"). The earlier pilot's "not found" results may have been this timing; what caused them was not established.
> - **Served model proved by the gateway's own record.** For each named request the proxy log shows `REQUEST alias=<id> -> real=<native>` and then `RESPONSE backend served model=<native>`; for a model that belongs to a tier it also shows a `TIER ...` line. This includes a `[1m]` id and a model in no tier (`muse-ember-1.0`, which has the `REQUEST` and served lines and no `TIER` line, as expected for a model outside every tier).
> - **Pilot:** 4 models, one role (the Decide grader as a stand-in), one configuration, scored, every row valid in run 2. One run-1 row was INVALID because of my scorer's window; I fixed the window and reran the whole pilot.
> 
> ## Proxy log evidence (run 2, `artifacts/pilot/run2/proxy-window.log`, local time = proxy clock)
> 
> ```
> 2026-11-30T21:45:06 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol
> 2026-11-30T21:45:10 RESPONSE backend served model=gpt-6.1-sol
> 2026-11-30T21:45:10 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
> 2026-11-30T21:45:23 REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra
> 2026-11-30T21:45:25 RESPONSE backend served model=gp
## Timeline: closed and reopened events
