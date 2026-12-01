# Issue 916 follow-up: reflect's per-call model choices (D12 exceptions, no edit made)

Date: 2026-12-01. Written for the pull request description to quote. The reflect protocol (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`) is not edited by this follow-up.

## What the protocol documents

- Section 7.1 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:631`, "Reviewer composition rules"): "All reviewers are spawned as the fixed read-only `reflect-reviewer` agent-type" (`:633`), and the rotation table directly below gives each reviewer a model class: `sonnet, haiku` for two reviewers (`:641`), `sonnet, haiku`, then a third class or `opus`, for three (`:642`), and `sonnet, haiku, opus` with `--strategy enterprise` (`:643`).
- Section 11.3 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219`, "Blind calibration"): the calibrator's class is chosen by a rule, `calibrator_model_class ∈ {opus, sonnet, haiku, qwen, kimi, deepseek} \ reviewer_model_classes` (`:1227`), so it differs from every reviewer's class when it can.

## What is UNVERIFIED

- UNVERIFIED: the literal Agent-call argument for `confidence-calibrator`. Neither section writes an Agent call with a `model` argument; the inventory says so (`.dev/issues/916/caller-override-inventory-tiers.md:17`, "The literal Agent-call argument is not written in these files: UNVERIFIED"). The same file records that one run of reflect on 2026-12-01 started its calibrators with `model: opus` (same line), which is one observed run, not a rule of the text.
- UNVERIFIED: the statement that the `/sc:workflow` re-review path starts `reflect-reviewer` with no model, so that the new `claude-gw-tier1b` line applies there (`.dev/issues/916/caller-override-inventory-tiers.md:24`). It is a reading of `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:71` ("Agent type `reflect-reviewer`, started with the Agent tool, read-only"), a line that names the agent and says nothing about a model; no run was observed.

## What a per-call model does

A per-call model beats the agent file's `model:` line (Claude Code sub-agents documentation, "Model resolution order", as recorded in `.dev/issues/916/caller-override-inventory-tiers.md:34`). So wherever reflect passes a model for `reflect-reviewer` or `confidence-calibrator`, `claude-gw-tier1b` does not apply on that path, except when the class passed is `sonnet`, which resolves to tier 1b in a tier workspace (see the decision below). `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`, set together with `CLAUDE_CODE_SUBAGENT_MODEL`, overrides every agent file and every per-call model for a person who sets it, and the repository cannot inventory that (`.dev/issues/916/caller-override-inventory-tiers.md:34`).

## Why nothing was changed

This is a design choice of the reflect protocol, not stale text: reviewers on different model classes and a calibrator class that differs from them are the mechanisms that stop one model's bias from stacking (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:633` and `:1219`). Changing it would change reflect's behaviour (which models review and calibrate), so this follow-up, which changes text only, leaves both sections as they are.

## Decision: D12 exceptions (answered, no owner question left)

Owner decision D12 on issue 915 ("Accept as exceptions.", https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7229502249) keeps per-call aliases written inside skills as listed exceptions until the Agent tool's allowed model list widens. The D12 comment names `sc-recommend` and `sc-adversarial-protocol`. On 2026-12-01 the supervising session relayed in chat that the same decision covers the two per-call sites of `sc-reflect-protocol` named above (section 7.1 and section 11.3), so they are recorded here and in `docs/reference/model-aliases.md` (the D12 row) as listed exceptions. This is the supervising session's word in chat, not a statement in the D12 comment.

- The reflect protocol is not changed: reflect keeps passing a per-call model class for `reflect-reviewer` and `confidence-calibrator`, so reviewer classes stay heterogeneous and the calibrator class stays disjoint from them.
- In a tier workspace a `sonnet` per-call alias resolves to `claude-gw-tier1b[1m]` (`docs/reference/model-aliases.md:12`), so a site that picks `sonnet` still runs on tier 1b. The other classes resolve to their own tiers (`opus` to `claude-gw-tier1a[1m]`, `haiku` to `claude-gw-tier2[1m]`, same table, lines 11 and 13), which is the intended heterogeneity.
- The two UNVERIFIED items above stay UNVERIFIED: no run has been observed that settles the literal calibrator argument, or the `/sc:workflow` re-review path.
