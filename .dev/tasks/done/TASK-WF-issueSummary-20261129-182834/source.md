# Summary: #922 [DOCS] Update docs/reference/model-aliases.md to describe the current model environment

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/922
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 3 hours
- spec-route: design — Simple scope with an explicit Done when criterion covering the environment facts and the policy-test regression gate; this records readiness if a spec stage is requested, not a requirement to insert a spec stage into the story's quick workflow route.

## What the issue asks for

Refresh the model reference page to describe today's environment: the three real alias values with `[1m]`, tier and named picker IDs, the Agent-call restriction and caller workarounds, failover and served-model evidence, a link to current tier contents, and review seat labels that are not tiers. PR #935 for #915 has now shipped the selection policy, agent-file route, named-failover and attribution text; preserve that work and finish the remaining facts instead of rewriting it as pending. Keep the change documentation-only: no agent migration, model-selection behavior, access rules, tier membership, review dispatch or retry behavior changes. Use stable links and symbols where practical, date/recheck counts, do not copy tier-content model names, and run the existing model-policy regression test after the edit. Mark #916's actual migration as pending, not the already-shipped #915 policy; the orchestrator will append the story's Decided block separately.

Classification follows the actual iteration-3 story: **feature/simple**, with quick workflow planning and then implementation. This corrects the scout's initial medium/bug guess: the remaining work is a bounded reference-documentation update in one area, not a behavior migration or a runtime defect requiring troubleshooting. Preserve the story's `/sc:workflow --depth quick --handoff none` → `/sc:implement` route; the accuracy analysis is evidence for that plan, not a reason to add research, troubleshooting or a new spec stage. The 3-hour estimate allocates approximately 1.5 hours to writing, 0.75 hours to source/link/count checks and the targeted regression gate, and 0.75 hours to review and shared-file coordination, within the rubric's up-to-4-hours simple band.

Current evidence is HEAD and `origin/integration` at `ad578b94820355b52f023aadb0b91e370f5c61be`. On 2026-11-29, a read of only the three selected environment variables confirmed OPUS=`claude-gw-tier1a[1m]`, SONNET=`claude-gw-tier1b[1m]`, HAIKU=`claude-gw-tier2[1m]`; launcher source confirms these conditional exports. These values identify requested tiers, not proven served backends, and must not be generalized to owners without access to those tiers. Current inventory is 49 agents plus README: 12 `sonnet`, two `opus`, three tier pins and 32 agents with no model line; do not report #916's future converted/inherit counts as already implemented.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `docs/reference/model-aliases.md` | Main edit target. Current #915 policy and route must stay; historical mapping, failover details, precise retry workaround, review-seat explanation and fragile references need the remaining refresh. |
| `src/superclaude/skills/ccsession-tag/ccsession` | Read-only source for conditional alias exports ending in `[1m]`; preserve owner-access and inherited-value qualifications. |
| `src/superclaude/skills/ccsession-tag/models.py` and `ccsession-models.json` | Sources for picker spelling, collision handling and known tier IDs. Configuration does not prove live availability. |
| `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` | Read-only evidence for named fallback, counted/immediate switches, image/effort rejection, context eligibility and sampled served-model logging. No proxy changes. |
| `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` | Link to its tier-table heading instead of duplicating tier-content model names. Preserve #915's added route and attribution section. Shared with #915/#926; keep any companion wording documentation-only and work sequentially. |
| `src/superclaude/cli/review/data/review-tiers.default.json` | Six gateway-tier aliases versus three review-seat labels; 14 display-name entries are not a served-model inventory. Preserve #915's gateway note and all runtime data; no alias/model-list changes. |
| `src/superclaude/skills/sc-implement-protocol/refs/retry.md` | Primary ladder launches all advisers on `opus`, with non-Claude picks marked `family-fallback`; fallback ladder uses the chosen rung's alias. Document this distinction, do not change it. |
| `src/superclaude/cli/reflect/runner.py`, `count_model_aliases` | Counts distinct alias-variable values, not independent backends. Describe diversity without asserting or changing reflect's default; #927 owns that change. |
| `tests/skills/test_model_alias_policy.py` | Read-only policy authority and required regression gate: `uv run pytest tests/skills/test_model_alias_policy.py`. Ordinary agents may use maintained IDs; skill/command frontmatter remains alias-only; exact worker/owner pins stay. Existing export-substring assertions also match values carrying `[1m]`; no policy relaxation is needed. |
| `src/superclaude/agents/*.md` | Dated inventory only. Do not migrate files or insert `inherit`; #916 remains OPEN and owns that work. |
| `.dev/iterations/iteration-3/stories/922.md` | Authoritative feature/simple quick route, no copied tier-content names, shared-file sequencing, and Decided block for the orchestrator to append. Its older "not yet in force" language needs explicit reconciliation with shipped #915, not reversal of the merge. |
| PR #935 / issue #915; issues #916, #926, #927 and #917 | #915 policy shipped; #916 migration pending; #926 owns tier-content changes and shared checks; #927 owns reflect-default work; #917 consumes the reference rather than duplicating the alias mapping. None expands #922 into behavior changes. |

## Analysis

- [Model-alias documentation analysis](analysis/analyze-model-aliases.md) — standard installed `/sc:analyze` pass without a depth flag; remaining gaps, shipped-policy boundary, inspection evidence and documentation-only verification plan.
- [Accuracy check](accuracy-check.md) — verdict `out_of_date`; checks the live body, its historical claims, all seven scout PR groups, and the targeted #935 merge diff. The previously unread #632 page diff removed only obsolete Sprint/Roadmap consequences.

Codegraph MCP and Auggie were unavailable. The guarded CLI readiness check reported a fresh index for this worktree, but the installed analyze command uses Grep, Glob and Read for CLI-only access. No tests or live backend probes ran in this read-only claim check. Served identity and excluded-tier downstream acceptance remain unverified, as #915 already records. The external evaluation-notes file in another worktree and present local defaults-file line contents are Not known yet. Issue #409 and upstream were not touched.

## Decided for this work (iteration 3)

- **Question:** Which environment facts the page states (six findings: the `[1m]` values, failover, tier and named ids, the Agent-call limit and its workaround, tier contents, review seat labels that are not tiers); how the policy text is marked "pending 915 and 916"; whether to quote test line numbers at all. Open: the diff of pull request 632 was not read; finding 5 (retry advisers launched on the `opus` alias, pull request 863) is only partly checked. **Decided:** The owner of this story writes the environment facts now, as the issue says, and adds one short "decided on 2026-11-27, not yet in force" list quoting D1, D4, D6, D7, D10 and D12 from the issue 915 comments. The policy sentences about what a primitive may name stay marked pending. No model names of tier contents are copied into the page. If 915 lands first, the same person rebases. Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request.
- **Scope:** Moved from Iteration 4 into Iteration 3 on 28 Nov 2026.
- **Between people:** #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once.

### Recommended answers applied on 2026-11-29

- Preserve the historical block above verbatim. Its "not yet in force" premise was superseded by merged PR #935 for #915, already present in this branch's HEAD. Describe shipped policy as current, and #916's agent migration alone as pending. Include a short dated decision list with quotes read from #915 comments and distinguish implemented policy from deferred migration; do not undo the merge or claim runtime proof.
- Use stable symbol/heading links rather than test/source line numbers. Link the tier table rather than copying tier-content model names. Any agent counts are dated observations, not a migration promise. The #632 page diff and the primary-versus-fallback retry-adviser distinction have now been checked.
- Make the smallest documentation-only companion clarifications in MODEL-TIERS.md and the review JSON note: explain suffixed alias requests and review-seat labels without changing tier contents, alias values, model ordering, runtime access or dispatch. Preserve #915's added sections and note. #926 owns the shared model-tier check; this story runs its targeted model-policy and documentation-related tests, not that later story's broader check.
- These are recommended answers applied under the user's standing 2026-11-29 instruction, not new claims of owner approval. Record them in this story and the pull request; continue without an open-scope pause.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261129-171648 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261129-171648/)
- Review report: .dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
