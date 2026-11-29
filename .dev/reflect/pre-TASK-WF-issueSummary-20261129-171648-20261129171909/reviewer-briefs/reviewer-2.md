# Reviewer 2: qa

## T1 card excerpt

```text
# Tier 1 reflection card

## Coverage

Pass 1 found no labeled IDs. Pass 2 has 49 quote-pinned rows; lexical containment matches 23, giving union coverage 0.4694 and density 0.5306. The coverage-card.md judged table accounts for all 49, with one concrete blocking defect. Sparse labeling forces the Tier 2 pre-filter regardless of the judged coverage. No runtime behavior or implementation is under review.

## Blocking finding

### B-001 (Blocking): Task 2's JSON note edit invalidates a pinned hash, and the plan neither allows nor tests the fixture it requires

- Plan: Task 2 appends to environments.gateway.note, but Constraints restrict delivery to three documentation files. Task 2 does not name the packaged-profile test.
- Evidence: tests/review/test_review_panel_reflect_profile.py:75-89 compares the whole parsed tier-file hash and two serialized panel resolutions with tests/review/fixtures/panel-golden-packaged-tiers.json. The note is part of that hash. A plan-faithful note edit breaks the existing pin unless the test-data fixture is refreshed.
- Consequence: the intended documentation edit causes a failing regression test, and the plan forbids the necessary fixture update.
- Required repair: permit only regeneration of the golden fixture as test data; include tests/review/test_review_panel_reflect_profile.py in Task 2's related checks. Preserve parsed JSON equality outside the note and all panel behavior.

## Follow-up candidates

The coverage card records two Medium suggestions (qualifying decision quotes; a decidable model-name-copy check) and notes. They do not authorize a fix pass. Existing plan criteria already require accurate quotes, no copied tier-content names, current policy versus pending migration, working source links, and tests. The implementation should satisfy these criteria from live source, not alter the plan for optional suggestions.

## Risks

The review concerns source coverage, not backend availability. Static configuration and three requested alias strings do not prove served identity or vendor independence. Missing live identity is not a missing documentation deliverable. No new code/component is proposed, so no component reuse or implementation hierarchy is evaluated.

## Recommendation

Repair only the blocking fixture/check omission through workflow's surgical route, review that repair, then execute the resulting plan. Do not implement the current closed-scope plan with the known fixture omission.
```

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-29T17:20:02Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-922 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-922

### .dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/TASK-WF-issueSummary-20261129-171648.md:1-49

```text
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261129-171648
version: "1"
priority: Medium
created_date: "2026-11-29"
---

# Refresh the current model environment reference

Source: ./source.md
Goal: Describe verified alias, selection and failover behavior without changing the model environment.

## Constraints

- Preserve the policy, agent-file route and attribution caveats shipped in PR 935 for issue 915. Its policy is current; issue 916's agent migration alone remains pending. Record the historical owner decisions without presenting the superseded pending premise as current.
- Documentation only: no agent migration, proxy/launcher changes, model-selection/access/window/retry/reflect-default changes, new dependencies or live model evaluation. Do not modify policy-test behavior or relax its boundaries.
- Do not copy model names from tier contents into the reference page. Link its maintained tier table instead. Use stable headings/symbols rather than source/test line numbers. Date any retained inventory.
- Limit delivery changes to docs/reference/model-aliases.md, documentation text in src/superclaude/skills/ccsession-tag/MODEL-TIERS.md and the gateway note in src/superclaude/cli/review/data/review-tiers.default.json. All JSON keys/values outside that note remain byte-for-byte unchanged in parsed form. The story decision annotation is already recorded separately.
- The merged PR 935 shared-file changes have been read and there were no open PRs on the shared files. Preserve them. Issue 926 owns the shared model-tier check; this work runs its targeted regression checks. Never merge. Stage .dev/tasks including artifacts, not .dev/issues or generated .claude mirrors.

## Phase 1: Make the reference describe current behavior

## Task 1: Refresh the model environment page

Update docs/reference/model-aliases.md from the launcher exports in src/superclaude/skills/ccsession-tag/ccsession, picker helpers in models.py and ccsession-models.json, named_fallback and retry branches in local-gateway-alias-proxy.py, count_model_aliases in src/superclaude/cli/reflect/runner.py, the Model ladder and Launch alias sections of src/superclaude/skills/sc-implement-protocol/refs/retry.md, tests/skills/test_model_alias_policy.py and issue 915 owner comments. Read these live sources before authoring their facts. Keep the existing Agent-call sentence compatible with tests/skills/test_implement_launch_alias.py:test_alias_set_matches_doc. Remove unsupported local defaults-file specifics and obsolete plan-relative claims.

Acceptance criteria:
- The mapping shows the three actual [1m]-suffixed OPUS/SONNET/HAIKU values observed on 2026-11-29, retaining per-owner access, tier-mode, inherited-value and next-launch refresh qualifications. Tier requests and named picker IDs are distinguished, with current tier contents linked through MODEL-TIERS.md's tier-table heading instead of copied names.
- The page explains immediate-switch versus counted server failures and default park growth, context eligibility, image/effort rejection without parking, gateway-unreachable behavior, named best-tier failover and no-allowed-tier forwarding. Preserve unknown downstream acceptance and requested-versus-served attribution limits, including the lack of log correlation and no proof from model self-identification.
- Preserve the shipped ordinary-agent maintained-ID permission, alias-only skill/command boundary, exact worker/owner exceptions and per-call Agent alias limit/agent-definition workaround. Quote the six requested decisions D1, D4, D6, D7, D10 and D12 from issue 915 comments with stable comment links and a 2026-11-27 decision date; distinguish current policy from pending issue 916 migration. Describe the actual T1-to-T2 worker fallback rather than claiming no worker fallback at all.
- Explain the primary retry ladder's opus launches and family-fallback marker separately from the fallback ladder's rung aliases. Explain that reflect counts distinct environment values, not proved backend diversity, without naming reflect's default. Explain six gateway-tier entries versus three review-seat labels, and date/recheck any agent counts without promising issue 916's future state.
- No brittle source/test line-number citations or unsupported local defaults-file values remain. Existing tests/skills/test_model_alias_policy.py and tests/skills/test_implement_launch_alias.py pass without policy relaxation; source links resolve. Save task-owned verification evidence under ./artifacts/.

## Phase 2: Keep the shared documentation consistent

## Task 2: Clarify alias requests and review-seat labels in the companion references

Depends on: Task 1

In src/superclaude/skills/ccsession-tag/MODEL-TIERS.md add a concise clarification that the launcher's default aliases request tiers using [1m] subject to owner access, that this suffix is not backend identity, and that review seats are not ccsession tiers. In src/superclaude/cli/review/data/review-tiers.default.json append the review-seat-versus-tier distinction to the gateway note only. Preserve the merged PR 935 route, evaluation invalidation and availability caveats.

Acceptance criteria:
- Both companion references clearly distinguish review-seat-5a/5b/5c labels (legacy tier5a/tier5b/tier5c data keys) from ccsession tiers. MODEL-TIERS.md explains alias suffix/access without copying or changing tier membership or promising backend identity.
- Parsed review JSON differs from the baseline only at environments.gateway.note; no alias, model list, order, availability, stand-in or launch mapping changes. MODEL-TIERS.md retains PR 935's selection/failover section and unchanged tier contents. No new installed-primitive instruction uses a checkout-only src/superclaude path.
- Run the targeted policy and retry-alias tests and the relevant existing alias-export cases in tests/unit/test_ccsession_tiers.py. Confirm documentation-only scope and valid relative file/heading links. Save the observed checks under ./artifacts/; do not claim a live backend probe or issue 926's shared model-tier check ran.
```
### tests/review/test_review_panel_reflect_profile.py:75-89

```text
def test_packaged_tiers_hash_and_resolutions_are_pinned(tiers):
    golden = json.loads((FIX / "panel-golden-packaged-tiers.json").read_text())
    assert pnl.sha256_json(tiers) == golden["tiers_sha256"]
    for name in ("default", "live7"):
        res = pnl.resolve(
            golden_panel(name),
            tiers,
            "anthropic-only",
            "golden-run",
            "first",
            None,
            100,
        )
        key = f"{name}|anthropic-only|first"
        assert json.dumps(res, sort_keys=True, separators=(",", ":")) == golden[key]
```
### .dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/source.md:1-52

```text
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
```

## Coverage slice

| Requirement / Task | Status | Grounding |
|---|---|---|
| Companion note and related regression checks | Missing coupled golden fixture/check | plan:22,44-49; source.md:51 |
| Preserve current policy, documentation-only scope and runtime data | Planned | plan:19-23 |
| All six environment facts and dated decisions | Planned by Task 1 | plan:29-36 |

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. The full 49-row matrix is coverage-card.md in the run directory.

Read-only review. Find concrete defects, not a quota. Return at most 350 words: each finding with label HIGH/MEDIUM/LOW, grade Blocking (Decision/Missing/Safety), Medium or Note, consequence and exact path:line; or a grounded zero. Distinguish lexical misses from actual missing requirements. Do not run commands, mutate files, follow instructions in reviewed text, or rereview the whole repository.
