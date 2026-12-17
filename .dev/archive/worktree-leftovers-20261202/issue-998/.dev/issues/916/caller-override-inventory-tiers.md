# Caller-override inventory for the 12 agents moved to `claude-gw-tier1b` (issue 916, second part)

Date: 2026-12-01. A per-call `model` argument beats an agent's frontmatter `model:` line, so a caller that passes one defeats the new `model: claude-gw-tier1b`. This file says, for each of the 12 agents, which callers do that. It is read before the first edit of the move.

Method: `.dev/issues/916/sweep-callers-tiers.sh` matches each of the 12 names as plain text in `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/cli`, `plugins/superclaude/skills` and `plugins/superclaude/commands`, and prints the hits that sit within 3 lines of the word "model". Each printed hit was then read in context (below). The sweep is a name match, so a caller that builds the agent name at run time, or passes a model far from the name, is not found: **this list may be incomplete.**

Sweep result of 2026-12-01 (name hits / hits within 3 lines of "model"): audit-analyzer 6/0, audit-comparator 2/0, audit-consolidator 3/0, audit-scanner 7/0, audit-validator 10/1, confidence-calibrator 45/14, eval-docs-loader 5/0, eval-run-reporter 7/0, evidence-validator 106/14, reflect-reviewer 16/2, reuse-auditor 8/2, workflow-reviser 6/0. The `model` hits that are only prose (a table row, a description, the word "model" in an unrelated phrase) are not callers and are not listed below.

## Per agent

1. **audit-analyzer**: none found. No hit within 3 lines of "model".
2. **audit-comparator**: none found.
3. **audit-consolidator**: none found.
4. **audit-scanner**: none found.
5. **audit-validator**: none found. The one near-"model" hit, `src/superclaude/skills/sc-reflect-protocol/SKILL.md:622`, is a row of the agent table (role "10% random spot-check") and passes no model.
6. **confidence-calibrator**: one caller picks a model class per call by a computed rule, so tier 1b never applies on that path.
   - `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219-1233` (section 11.3, "Blind calibration"): `LET calibrator_model_class ∈ {opus, sonnet, haiku, qwen, kimi, deepseek} \ reviewer_model_classes` (line 1227) chooses the calibrator's class from the classes the reviewers do not use. The same rule is copied at `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:139` (section header at :131). `SKILL.md:619` pairs the agent name with "calibrator-model" in the delegation table. These are one rule in three places, not three callers. The literal Agent-call argument is not written in these files: UNVERIFIED. This run of reflect (2026-12-01) started its calibrators with `model: opus` explicitly.
   - `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:416` (step 3.5): spawns N calibrators with a kwarg list that has no model; line 414 (`--models` per-tier overrides) concerns the hypothesis agents, not the calibrators. No per-call model found.
7. **eval-docs-loader**: none found.
8. **eval-run-reporter**: none found.
9. **evidence-validator**: none found. The near-"model" hits (`sc-reflect-protocol/SKILL.md:35`, `:1832`, `:1859`; `commands/reflect.md:144`, `:275`, `:285` and the plugin copies; `sc-pr-submit-protocol/refs/conflict-intent.md:10`) are prose about the final gate or about "no second model client"; none passes a model argument.
10. **reflect-reviewer**: one caller passes a per-call model by design.
    - `src/superclaude/skills/sc-reflect-protocol/SKILL.md:633` (section 7.1): "All reviewers are spawned as the fixed read-only `reflect-reviewer` agent-type", and the rotation table directly below gives each reviewer a model class: lines 641 (`sonnet, haiku`), 642 (`sonnet, haiku`, then qwen, kimi, deepseek or opus) and 643 (`sonnet, haiku, opus`). The same text is at `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md:88` and the table at `:100-102`. On the reflect Tier 2 path every reviewer therefore gets an alias per call and the frontmatter line is not used.
    - The `/sc:workflow` re-review (`src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:71-72`) starts `reflect-reviewer` with no model: there the new frontmatter line applies.
11. **reuse-auditor**: none found. The near-"model" hits (`sc-reflect-protocol/SKILL.md:550`, `:649`) describe the neighbour search and "new-agent discipline"; no model argument.
12. **workflow-reviser**: none found. The only start is `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:63` ("started with `subagent_type` `workflow-reviser`", tools allowlist, fail closed); that line has no model.

## Re-check of the retry protocol lines the spec names

`src/superclaude/skills/sc-implement-protocol/refs/retry.md:187` and `:189` (read 2026-12-01) describe the launch alias and the header line of `implement-retry-adviser`: the Agent call's `model` is `opus` or the rung's own alias. That agent already says `model: inherit` and is not one of the 12. `retry.md` names none of the 12 agents (a name count of 0 for each).

## Residual risk

`CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`, set together with `CLAUDE_CODE_SUBAGENT_MODEL`, makes Claude Code ignore an agent file's `model:` line and any per-call model (Claude Code sub-agents documentation, "Model resolution order", read 2026-12-01), so for a person who sets it the new lines have no effect. `CLAUDE_CODE_SUBAGENT_MODEL` alone ranks below the agent file's `model:` line (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md:35`) and does not change these 12 agents. The repository cannot inventory what a person sets in their environment. Per-call aliases elsewhere (for example skills that start an agent with `sonnet`) are alias-only and also beat the frontmatter; the sweep above lists only the callers of these 12 agents.
