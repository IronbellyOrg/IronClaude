# Issue 916 follow-up: reflect's per-call model choices (owner decision, no edit made)

Date: 2026-12-01. Written for the pull request description to quote. The reflect protocol (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`) is not edited by this follow-up.

## What the protocol documents

- Section 7.1 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:631`, "Reviewer composition rules"): "All reviewers are spawned as the fixed read-only `reflect-reviewer` agent-type" (`:633`), and the rotation table directly below gives each reviewer a model class: `sonnet, haiku` for two reviewers (`:641`), `sonnet, haiku`, then a third class or `opus`, for three (`:642`), and `sonnet, haiku, opus` with `--strategy enterprise` (`:643`).
- Section 11.3 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219`, "Blind calibration"): the calibrator's class is chosen by a rule, `calibrator_model_class ∈ {opus, sonnet, haiku, qwen, kimi, deepseek} \ reviewer_model_classes` (`:1227`), so it differs from every reviewer's class when it can.

## What is UNVERIFIED

- UNVERIFIED: the literal Agent-call argument for `confidence-calibrator`. Neither section writes an Agent call with a `model` argument; the inventory says so (`.dev/issues/916/caller-override-inventory-tiers.md:17`, "The literal Agent-call argument is not written in these files: UNVERIFIED"). The same file records that one run of reflect on 2026-12-01 started its calibrators with `model: opus` (same line), which is one observed run, not a rule of the text.
- UNVERIFIED: the statement that the `/sc:workflow` re-review path starts `reflect-reviewer` with no model, so that the new `claude-gw-tier1b` line applies there (`.dev/issues/916/caller-override-inventory-tiers.md:24`). It is a reading of `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:71` ("Agent type `reflect-reviewer`, started with the Agent tool, read-only"), a line that names the agent and says nothing about a model; no run was observed.

## What a per-call model does

A per-call model beats the agent file's `model:` line (Claude Code sub-agents documentation, "Model resolution order", as recorded in `.dev/issues/916/caller-override-inventory-tiers.md:34`). So wherever reflect passes a model for `reflect-reviewer` or `confidence-calibrator`, `claude-gw-tier1b` does not apply on that path. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`, set together with `CLAUDE_CODE_SUBAGENT_MODEL`, overrides every agent file and every per-call model for a person who sets it, and the repository cannot inventory that (`.dev/issues/916/caller-override-inventory-tiers.md:34`).

## Why nothing was changed

This is a design choice of the reflect protocol, not stale text: reviewers on different model classes and a calibrator class that differs from them are the mechanisms that stop one model's bias from stacking (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:633` and `:1219`). Changing it would change reflect's behaviour (which models review and calibrate), so this follow-up, which changes text only, leaves both sections as they are.

## Question for the owner

Should reflect keep passing a per-call model for `reflect-reviewer` and `confidence-calibrator` (the reviewer and calibrator classes stay heterogeneous, and tier 1b does not apply on those paths), or should it leave the model to each agent file (both agents then run on tier 1b unless the person's environment overrides it, and the heterogeneity rules of sections 7.1 and 11.3 need another way to be met)?
