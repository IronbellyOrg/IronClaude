## What was tried

Nothing has been changed yet. On 2026-11-27 the owner asked for the page `docs/reference/model-aliases.md` (the owner decision of 2026-11-05 on how `opus`, `sonnet` and `haiku` map to ccsession tiers, issue 384) to be checked against the pull requests merged since. The check found the page is out of date as a description of today's model environment. Findings, each checked on 2026-11-27:

1. **Last real edit was 2026-11-12** (pull request 518, issue 488, the tier changes). The only later commit to the page is pull request 632 of 2026-11-17, whose title is a removal of the roadmap family; its diff was not read.
2. **Tier names differ in detail.** The page's mapping table says `claude-gw-tier1a`, `claude-gw-tier1b` and `claude-gw-tier2`. This workspace exports `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a[1m]`, `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b[1m]` and `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2[1m]` (the `[1m]` suffix is missing from the page).
3. **Failover is not described.** Since the page was last edited: pull request 481 (2026-11-10) retries server errors then switches models, including for named models; pull request 738 (2026-11-23) fails over when a text-only model rejects an image; pull request 865 (2026-11-26) moves on when a model rejects the thinking effort. The page's "Known consequences" lists only reflect reviewer diversity and the implement retry ladder.
4. **Aliases are not the preferred or only way to choose a model any more.** Of the 50 Markdown files in `src/superclaude/agents/` (count includes `README.md`): 12 say `model: sonnet`, 2 say `model: opus`, none say `model: haiku`, 3 pin a tier id (`issue-worker-t1`, `-t2`, `-t3`) and 33 have no `model:` line (counted 2026-11-27). The engine's own tier file `src/superclaude/cli/review/data/review-tiers.default.json` names 14 models and nine tier entries, and the gateway proxy also builds named ids `claude-gw-<model>`. The page mentions none of these beyond the three pins.
5. **The Agent-call limit still stands and is worked around.** Pull request 863 (2026-11-26, issue 393) records that the Agent call's `model` takes only `opus`, `sonnet`, `haiku` or `fable`, and launches every retry adviser on the `opus` alias with a `family-fallback` note. The page does not record this.
6. **Review labels are not tiers.** Pull requests 637 and 660 (2026-11-18 and 2026-11-19) say the review `tier5` seat names are labels, not ccsession tiers; the page does not say so.

Scores (the writer's judgement from the evidence above, scale 1 to 5): staleness 4 (the rule that agent files use aliases is still enforced by `tests/skills/test_model_alias_policy.py`, but the page's description of the environment is missing six verified changes); urgency 3 (nothing breaks today, but agents and spec writers read this page as the current rule, and the Decide spec in issue 917 relied on it).

Overlap with open issues: issue 915 (agent calls accept ccsession model IDs) and issue 916 (refactor agents to ccsession IDs) both list this page under their fix steps (step 2), but neither lists it in its acceptance criteria, both wait on owner decisions, and neither covers refreshing the environment facts above. So the policy part of the page will change under 915 and 916; the environment facts need their own update.

## Relevant files and links

- `docs/reference/model-aliases.md` (the page)
- `tests/skills/test_model_alias_policy.py` (the rule the page documents)
- `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` and `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (tiers, named ids, failover)
- `src/superclaude/cli/review/data/review-tiers.default.json`
- Issues: 384 (original decision), 488 (tier change), 915, 916 (policy changes), 393 and pull request 863 (adviser launch), 481, 738, 865 (failover)
- Evaluation notes: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`

## Done when

`docs/reference/model-aliases.md` describes the model environment as it is on the day it is merged: the three aliases and their real values (with `[1m]`), tier ids and named ids, the Agent-call alias-only limit and how callers work around it, the failover rules and how to see the served model, the current tier contents, and the review seat labels that are not tiers. Every line number and count it quotes is rechecked. It states which parts wait on issues 915 and 916 and does not pre-empt their decisions. `uv run pytest tests/skills/test_model_alias_policy.py` still passes.

## Pick-up note

Do the environment facts first; leave the "what a primitive may name" policy text to the outcome of issues 915 and 916 (they will rewrite it), and mark it as pending there. The page quotes test line numbers (for example lines 36-40, 79-97, 135-157) that may have drifted; check each against the file. Do not touch issue 409 or the upstream repository.
