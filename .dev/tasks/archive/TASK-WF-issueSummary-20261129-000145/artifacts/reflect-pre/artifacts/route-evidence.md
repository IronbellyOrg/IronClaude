# Scope and grounding evidence

## Shared-file prerequisite

Before claim on 2026-11-28, the story's exact gh pr list command on IronbellyOrg/IronClaude returned [] for open PRs touching MODEL-TIERS.md or review-tiers.default.json. This is a captured tool result, persisted after the initial calibration; it is not a fresh check for later writes. Story lane order 915, 922, 926 remains authoritative.

## Agent surface documentation

Context7 /websites/code_claude query returned official https://code.claude.com/docs/en/sub-agents: Agent model accepts aliases sonnet/opus/haiku/fable, not full IDs or inherit; frontmatter accepts full IDs or inherit. Per-call model overrides frontmatter.

A second Context7 query returned official https://code.claude.com/docs/en/agent-sdk/subagents: existing agent directories are watched, but a directory created after startup needs restart. This is documentation, not a live discovery probe.

## Scope answer

The user relayed Clay's answer on 2026-11-29: skills and commands stay alias-only; only agents and named data folders accept model IDs. PR wording: 'recommended answer applied, Clay can change it'. Headless hold unchanged.

## Negative evidence

Glob **/slots/*.yaml found no shipped slot-map in this checkout, and Grep slot-map/slots under src/superclaude/cli/eval found no hit. Reserved location in the plan is a proposed policy data boundary, not proof of an implemented eval framework or a verified existing slot-map location.
