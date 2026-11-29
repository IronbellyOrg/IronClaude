# Reflect Reviewer — Deviation Findings

**Reviewer persona:** UC1 refactorer
**Model class requested:** opus
**Grounding root:** /home/coder/workspaces/worktrees/IronClaude/issue-915
**Diff scope:** plan versus source and governing story
**Timestamp:** 2026-11-29
**Verdict:** FAIL
**Total deviations:** 6 (four blocking, one Medium, one Note)

## Deviations

| ID | Category | Location | What diverged and consequence | Evidence | Label and grade |
|---|---|---|---|---|---|
| F1 | Drift | plan42,46,55 | Reserved cli/eval/slots is contradicted by framework design, which places framework code under cli/lab and campaign data slots/<env>.yaml. Rule could fail future lab slot maps and permit unused cliEval folder. Grounding searched current files but not spec. | story41; .dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md194-206,590,621; .dev/issuecleanup/b/7/scratch/i489.txt22-24; codegraph-grounding21; policy50 | HIGH; Blocking (Decision) |
| F2 | Drift | plan29,55,60 | Scratch location and cleanup not specified; project .claude/agents extras break verify-sync because sync-dev only copies, leaving no-src files. Global agents should not be used as scratch. Existing project directory absent at review time, discovery risk noted. | Makefile126-130,218-226,348-352; t1-card13 | HIGH; Blocking (Missing) |
| F3 | Drift | plan42-47 | Missing named D6 exception allow-list/test for auggie-reviewer and eval-suite-author opus, and sc-bare-review sonnet. Constraints/docs preserve values but no named policy test line; future916 migration can convert exceptions without failing. Story572 expects allow-list line removable by agent name. | story38,31; source19; plan20; src/superclaude/agents/auggie-reviewer.md6, eval-suite-author.md6; src/superclaude/skills/sc-bare-review/SKILL.md5 | HIGH; Blocking (Missing) |
| F4 | Drift | plan42,45,55 | Maintained ID authority/ordering unspecified. picker.show excludes Terra and includes image models; display_overrides includes stale IDs; review tier keys include non-gateway seats5a/b/c; Ember only reviewseat. Wrong source can reject pilot Terra or admit unmaintained IDs while fixtures pass. | ccsession-models.json130-147,160,167-168,176; review-tiers11-13; models336-378; reuse-audit37; plan23 | HIGH; Blocking (Decision) |
| F5 | Drift | plan42,45 | Adding fable lacks explicit story/source line; permits premium Tier0 frontmatter and broadens reflect alias-default guard. Fable is documented call alias, but panel/eval bans it. | policy24,176-180; test_review_panel_reflect_profile121-129; MODEL-TIERS40; SPEC-AND-CONTEXT197 | MEDIUM; minor Medium |
| F6 | Drift | plan55 | Packaged-tier hash occurs in key and both encoded resolutions. Update all instances of same hash, not just key; planned tests catch mismatch. | test_review_panel_reflect_profile77,89; panel714 | LOW; minor Note |

## Adherence summary

Eleven assigned INF rows plus three cross-slice concerns inspected. Most pilot/failover/scope requirements covered; INF011 values preserved but named policy-test exception absent. No runtime behavior credited.

## Notes

Data note edit changes tier hash; existing unrelated shadow runs use an older different hash, so no new loss there. validate_tiers accepts string note. No named gateway text outside current allowed paths found. Proxy can map gateway-listed Ember at runtime; this does not prove availability. Requested/served limitations accurately stated. Nested project-agent discovery unverified. No shell or mutation by reviewer. Full-suite headless-launch behavior and global/source mirror identity not checked. F1 depends on current draft eval design; it must be checked against actual campaign data layout, not assumed from package name alone.
