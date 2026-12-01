# Merge Log

- Base: Variant 3 (haiku:backend), `variant-3-haiku-backend.md`
- Plan: `refactor-plan.md` (14 planned changes, 8 changes not made)
- Output: `../merged-output.md` (283 lines, limit 330)
- Merge date: 2026-12-01

## Planned changes

| # | Title | Status | Reason |
|---|---|---|---|
| 1 | Root-cause section with the counterfactual table | APPLIED | Section 2.3, before the answers: V2 2.1 to 2.4 facts, the round2-advocate-2 table (0.6818/0.7407/0.5556 and 0.5745/0.5918/0.5510), RC1 to RC5. |
| 2 | Fresh baseline numbers and method | APPLIED | Section 2.1 replaces the base's "reported, not reproduced" text with `measurements.md` counts and the `remeasure.py` method (`:98`, `:103`, `:144` checked); section 2.2 quotes the issue's counts as given. |
| 3 | Small marker plus plain bullets instead of whole-body JSON | APPLIED | Section 5.1: `sc:issue:criteria v1` marker with issue, `body_sha256`, `items`, `items_sha256`; heading; `- REQ-<N><ddd>:` bullets; closing marker. |
| 4 | Heading and section rules | APPLIED | Section 5.2 rules 1 to 4: V1 heading list, bold lines, out-of-scope/non-goals/follow-up/optional section end, `<details>` skipped, other sub-headings skipped, unindented continuations joined. |
| 5 | Neutralise incidental ID tokens | APPLIED | Section 5.2 rule 7 (U+2011, hashed rendered text) and the no-incidental-token test in section 8. |
| 6 | One captured body per run and a hash check at append | APPLIED | Sections 5.3 and 5.4: single `gh` fetch, `body_sha256` in the marker, `append` refuses a mismatched criteria file, re-claim replaces in place, plans keep snapshots; V3 revision STOP removed. Added the detail that `extract` removes an earlier `criteria.md` on failure, to close INV-002 as the plan states. |
| 7 | Script in the issue skill; reflect unchanged | APPLIED | Sections 1, 5.3 and 5.7: `sc-issue-protocol/scripts/issue_criteria.py`; reflect gets only a doc note; receipt field and 1.10.0 bump dropped. |
| 8 | Plan-template citation rule and schema-min grep | APPLIED | Section 5.6: `Covers:` only, one full ID per token, no ranges, deferrals name text; gate line after `quality-gates.md:29`; plugin mirrors named. |
| 9 | Carry after design for every route | APPLIED | Sections 5.4 and 5.5: Wave 5 step 2 rule on the final `next-steps.md` chain, `--output` plus one idempotent append, installed copy first then project copy, fail open. Added the fallback path `.dev/issues/<N>/design-spec.md` for chains with no brainstorm step so every route has a target. |
| 10 | Bugs | APPLIED | Section 3 Q4 and section 4: `Expected Behavior` extracted, simple bugs bypass reflect, carry into `remediation-source.md` is follow-up 3 (source verified at `remediation-handoff.md:67`, `:101`); advocate 3 dissent recorded. |
| 11 | Central-system fit | APPLIED | Section 6: consumes `--depth`, keeps review-risk rows, overlap list (S_scope, S_domains, row 4, composite_score, watcher `--depth standard`) to follow-up 1, plan-depth caveat (issue 915), no second rule. |
| 12 | Tests and evals | APPLIED | Section 8: ID pin test, extractor fixtures from real shapes, real-regex parse check, uncited, ID-only and ID-in-Constraints plans, no-block invariance, plugin mirror equality. |
| 13 | Success measurement | APPLIED | Section 10: spec-plus-tasklist hash key, issue-derived key also reads the marker in the spec snapshot, five targets. |
| 14 | Follow-up issues | APPLIED | Section 9: tier alignment blocked by 923; matcher reproducibility plus criterion text and unmapped-row severity; bug-plan carry. |

Totals: 14 APPLIED, 0 PARTIAL, 0 SKIPPED.

Changes not made (plan table, 8 rows): none of the rejected approaches appears in the merged design; section 4 lists them as rejected.

## Post-merge validation

**Heading hierarchy.** One H1; H2 sections 1 to 10 in the required order; H3 only under sections 2 (2.1 to 2.3) and 5 (5.1 to 5.7). The `## Acceptance criteria (...)` line at line 94 is inside a `text` fence (the block example), not a document heading. No level is skipped. 19 `<!-- Source: -->` comments, one before each section or significant block.

**Internal references.** Every "section N", "N.M", "5.2 rule K" and "follow-up 1/2/3" reference resolves to an existing heading, rule or follow-up. The INV table has all 39 probe rows. Every repository `file:line` cited was re-read in this session (`coverage-mapping.md:43-45, 53-54, 89-91, 211-223`; reflect `SKILL.md:278, 284, 394-399, 420-432, 460, 994-1017`; `quality-gates.md:24-41`; `input-parse.md:43`; workflow `SKILL.md:91`; `00_mdtm_template_simple_task.md:13`; `claim.md:14, 43, 54-64, 61, 66-74, 81, 89, 109`; `chains.md:7, 11-16, 27-39, 54`; `commands/design.md:23, 26`; `remediation-handoff.md:67-101`; `worker-brief.txt:22-28`; `install_skill.py:39-52`; `sc-implement-protocol/SKILL.md:92`; `test_issue_protocol.py:111, 147-157, 839-855`; `reflection-rubric.md:88, 100`; `Makefile:112-123`; `remeasure.py:98, 103, 144`; issue templates `:16-21`). Figures from other worktrees (issue 915, 922, 926 runs) are attributed to V1 and V2, not re-read.

**Contradiction re-scan.** No new contradiction found. Interpretations recorded:
- Debate point C-011 ("no block for free-form") is read as "no quote content"; the merge writes a marker-only empty block (`items=0`), as V1 section 6 and V2 section 7 both do, so the measurement can tell "no criteria" from "carry lost". The gate line applies only when `items` is above 0, so the two statements agree.
- "Reflect changes no behavior" (section 1) and "reflect evals added" (section 8) agree: evals and a pinning test are not behavior.
- `append` refusing (exit 3) and the chain failing open agree: a refusal writes nothing and the chain prints the unchecked warning.
- INV-010 is left as an accepted risk because the plan adopts no refusal rule and the advocates split; no new rule was added.
- Three UNVERIFIED items from the sources are now resolved and were dropped: the file troubleshoot hands to workflow (`remediation-handoff.md:67`, `:101`), whether a test pins the `chains.md` rows (`test_issue_protocol.py:839-855`), and whether `make sync-dev` copies `scripts/` (`Makefile:112-123`). All other source UNVERIFIED items are kept in section 10.
