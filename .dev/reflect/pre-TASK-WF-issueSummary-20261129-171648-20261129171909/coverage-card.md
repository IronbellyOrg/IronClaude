# Coverage card (UC-1, Wave 1B input artifact)

Input to the orchestrator, not a chat report. Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-171648/TASK-WF-issueSummary-20261129-171648.md`. Algorithm: `~/.claude/skills/sc-reflect-protocol/refs/coverage-mapping.md` (two-pass extraction, deterministic matcher). Short citations below: `source.md:N` and `plan:N` mean those two files.

```yaml
contract_version: 1.9.0
status: partial                 # card stage: Wave-5 evidence-validator gate not yet run
mode: pre
tier_reached: 1
confidence_calibrated: null     # no calibrator run at card stage
citations_total: 49             # one per INF row; finding evidence is cited inline
citations_revalidated: 49       # every INF quote re-matched to its source.md line by script
citations_dropped: 0
citations_inferred: 3           # the three claims prefixed [INFERRED] below
citation_budget_policy: sampled # citations_total > 20
coverage_degraded: parsed-sparse   # Step 1B.2b guard: inferred_count 49 > parsed_count 0
```

Run state: index_state=fresh, checked_at=2026-11-29T17:17:56Z, worktree_root and projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-922`. Codegraph was not used: the mapping is text-to-text. HEAD is `ad578b94820355b52f023aadb0b91e370f5c61be`, the merge of PR #935, matching the plan's baseline.

## Parsed requirements

Pass 1 (regex `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b`, fenced code skipped) found **zero** IDs in `source.md` and zero in the plan. `parsed_total_count = 0`, so the parsed-only `coverage_pct` is `null` (undefined, not 0). Note that this is not `coverage_undefined`: Pass 2 produced 49 valid rows.

The only labeled tokens in the source are the historical decision labels D1, D4, D6, D7, D10 and D12 (issue #915 comments) and issue/PR numbers. None match the regex, so they are not Pass-1 rows. They are captured through INF-036 and INF-044.

Tasklist side (`R_tasklist`, no requirement-ID references embedded). Items are the plan's two tasks, each matched as heading plus body plus acceptance criteria. The five constraint bullets C1 to C5 are not tasks, so the matcher ignores them. They are used only in the judged column and an informational ratio.

| Item | Plan lines |
|---|---|
| Task 1 Refresh the model environment page | plan:27-36 (body :29, AC1-AC5 :32-:36) |
| Task 2 Clarify alias requests and review-seat labels (depends on Task 1) | plan:40-49 (body :44, AC1-AC3 :47-:49) |
| C1 preserve PR 935 policy; 916 alone pending | plan:19 |
| C2 documentation only | plan:20 |
| C3 no tier-content names; stable symbols; date inventory | plan:21 |
| C4 delivery limited to three files; JSON parsed-equal outside the note | plan:22 |
| C5 PR 935 read; no open PRs; 926 owns shared check; never merge; staging | plan:23 |

## Inferred requirements (Pass 2)

Method: full read of `source.md`; each row is a verbatim substring (at most two sentences) re-matched to its line by script (`/tmp/reflect-922-cov/cov.py`, scratch only). Zero rows were dropped. Matcher: case-fold, strip a fixed stopword set (articles, conjunctions, prepositions, auxiliaries, plus this/that/these/those/it/its/which), unique content words, and match when at least 0.6 of the quote's content words occur in one task. The best ratio wins and a tie goes to the first task. Below 0.6 the result is `none`, and the best ratio is shown for audit. Pure string arithmetic. Parsed spans: none exist, so no row was dropped as a duplicate.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | the three real alias values with `[1m]` | source.md:11 | Task 1 (0.8000) |
| INF-002 | tier and named picker IDs | source.md:11 | Task 1 (1.0000) |
| INF-003 | the Agent-call restriction and caller workarounds | source.md:11 | none (best Task 1 0.4000) |
| INF-004 | failover and served-model evidence | source.md:11 | Task 1 (1.0000) |
| INF-005 | a link to current tier contents | source.md:11 | Task 1 (0.7500) |
| INF-006 | review seat labels that are not tiers | source.md:11 | Task 1 (1.0000) |
| INF-007 | PR #935 for #915 has now shipped the selection policy, agent-file route, named-failover and attribution text; preserve that work and finish the remaining facts instead of rewriting it as pending. | source.md:11 | none (best Task 1 0.5455) |
| INF-008 | Keep the change documentation-only: no agent migration, model-selection behavior, access rules, tier membership, review dispatch or retry behavior changes. | source.md:11 | Task 1 (0.6111) |
| INF-009 | Use stable links and symbols where practical | source.md:11 | none (best Task 1 0.3333) |
| INF-010 | date/recheck counts | source.md:11 | Task 1 (1.0000) |
| INF-011 | do not copy tier-content model names | source.md:11 | Task 1 (0.6667) |
| INF-012 | run the existing model-policy regression test after the edit | source.md:11 | Task 2 (0.7143) |
| INF-013 | Mark #916's actual migration as pending, not the already-shipped #915 policy | source.md:11 | Task 1 (0.8182) |
| INF-014 | the orchestrator will append the story's Decided block separately | source.md:11 | none (best Task 1 0.2857) |
| INF-015 | Preserve the story's `/sc:workflow --depth quick --handoff none` → `/sc:implement` route; the accuracy analysis is evidence for that plan, not a reason to add research, troubleshooting or a new spec stage. | source.md:13 | none (best Task 1 0.3043) |
| INF-016 | These values identify requested tiers, not proven served backends, and must not be generalized to owners without access to those tiers. | source.md:15 | none (best Task 1 0.5455) |
| INF-017 | do not report #916's future converted/inherit counts as already implemented | source.md:15 | none (best Task 1 0.5000) |
| INF-018 | Current #915 policy and route must stay; historical mapping, failover details, precise retry workaround, review-seat explanation and fragile references need the remaining refresh. | source.md:21 | none (best Task 1 0.5000) |
| INF-019 | Read-only source for conditional alias exports ending in `[1m]`; preserve owner-access and inherited-value qualifications. | source.md:22 | Task 1 (0.8571) |
| INF-020 | Configuration does not prove live availability. | source.md:23 | Task 2 (0.6000) |
| INF-021 | Read-only evidence for named fallback, counted/immediate switches, image/effort rejection, context eligibility and sampled served-model logging. No proxy changes. | source.md:24 | Task 1 (0.8000) |
| INF-022 | Link to its tier-table heading instead of duplicating tier-content model names. Preserve #915's added route and attribution section. | source.md:25 | Task 1 (0.6250) |
| INF-023 | Shared with #915/#926; keep any companion wording documentation-only and work sequentially. | source.md:25 | none (best Task 2 0.4545) |
| INF-024 | Six gateway-tier aliases versus three review-seat labels; 14 display-name entries are not a served-model inventory. Preserve #915's gateway note and all runtime data; no alias/model-list changes. | source.md:26 | Task 1 (0.6786) |
| INF-025 | Primary ladder launches all advisers on `opus`, with non-Claude picks marked `family-fallback`; fallback ladder uses the chosen rung's alias. Document this distinction, do not change it. | source.md:27 | none (best Task 1 0.5238) |
| INF-026 | Counts distinct alias-variable values, not independent backends. Describe diversity without asserting or changing reflect's default; #927 owns that change. | source.md:28 | none (best Task 1 0.5556) |
| INF-027 | Read-only policy authority and required regression gate: `uv run pytest tests/skills/test_model_alias_policy.py`. | source.md:29 | none (best Task 1 0.5625) |
| INF-028 | Ordinary agents may use maintained IDs; skill/command frontmatter remains alias-only; exact worker/owner pins stay. | source.md:29 | Task 1 (0.6250) |
| INF-029 | Existing export-substring assertions also match values carrying `[1m]`; no policy relaxation is needed. | source.md:29 | none (best Task 1 0.4615) |
| INF-030 | Dated inventory only. Do not migrate files or insert `inherit`; #916 remains OPEN and owns that work. | source.md:30 | none (best Task 1 0.2308) |
| INF-031 | Its older "not yet in force" language needs explicit reconciliation with shipped #915, not reversal of the merge. | source.md:31 | none (best Task 1 0.2727) |
| INF-032 | None expands #922 into behavior changes. | source.md:32 | none (best Task 1 0.2000) |
| INF-033 | #917 consumes the reference rather than duplicating the alias mapping. | source.md:32 | none (best Task 1 0.5714) |
| INF-034 | Served identity and excluded-tier downstream acceptance remain unverified, as #915 already records. | source.md:39 | none (best Task 1 0.5455) |
| INF-035 | The external evaluation-notes file in another worktree and present local defaults-file line contents are Not known yet. | source.md:39 | none (best Task 1 0.4615) |
| INF-036 | adds one short "decided on 2026-11-27, not yet in force" list quoting D1, D4, D6, D7, D10 and D12 from the issue 915 comments. | source.md:43 | Task 1 (0.6500) |
| INF-037 | The policy sentences about what a primitive may name stay marked pending. | source.md:43 | none (best Task 1 0.2500) |
| INF-038 | No model names of tier contents are copied into the page. | source.md:43 | Task 1 (1.0000) |
| INF-039 | If 915 lands first, the same person rebases. | source.md:43 | none (best Task 1 0.1667) |
| INF-040 | Where the answer says the issue owner decides, Clay decides at the start of the story: record the answer here and in the pull request. | source.md:43 | none (best Task 2 0.2308) |
| INF-041 | #915, #922 and #926 all edit MODEL-TIERS.md and review-tiers.default.json (same owner, Clay): one pull request or run in sequence; #926 records the check once. | source.md:45 | none (best Task 2 0.5000) |
| INF-042 | Preserve the historical block above verbatim. | source.md:49 | none (best Task 1 0.2000) |
| INF-043 | Describe shipped policy as current, and #916's agent migration alone as pending. | source.md:49 | Task 1 (0.9000) |
| INF-044 | Include a short dated decision list with quotes read from #915 comments and distinguish implemented policy from deferred migration; do not undo the merge or claim runtime proof. | source.md:49 | none (best Task 1 0.4500) |
| INF-045 | Use stable symbol/heading links rather than test/source line numbers. Link the tier table rather than copying tier-content model names. | source.md:50 | Task 1 (0.6471) |
| INF-046 | Any agent counts are dated observations, not a migration promise. | source.md:50 | Task 1 (0.6250) |
| INF-047 | Make the smallest documentation-only companion clarifications in MODEL-TIERS.md and the review JSON note: explain suffixed alias requests and review-seat labels without changing tier contents, alias values, model ordering, runtime access or dispatch. Preserve #915's added sections and note. | source.md:51 | Task 1 (0.6452) |
| INF-048 | #926 owns the shared model-tier check; this story runs its targeted model-policy and documentation-related tests, not that later story's broader check. | source.md:51 | Task 2 (0.6471) |
| INF-049 | Record them in this story and the pull request; continue without an open-scope pause. | source.md:52 | none (best Task 2 0.2222) |

Dropped INF rows (quote not found at its cited line): none.

## Coverage summary

```yaml
parsed_total_count: 0
parsed_matched_count: 0
coverage_pct: null                    # parsed-only, undefined (parsed_total 0)
inferred_count: 49
matched_count_union: 23               # containment >= 0.6 against a single task
total_count_union: 49
coverage_pct_union: 0.4694
unmapped_requirements: []
unmapped_requirements_union: [INF-003, INF-007, INF-009, INF-014, INF-015, INF-016, INF-017, INF-018, INF-023, INF-025, INF-026, INF-027, INF-029, INF-030, INF-031, INF-032, INF-033, INF-034, INF-035, INF-037, INF-039, INF-040, INF-041, INF-042, INF-044, INF-049]   # 26 rows
missing_implementations_count: 0      # no abstract symbols touched; documentation-only
S_dev_density_mechanical: 0.5306      # (26 + 0) / 49; > 0.20 would route to T2 by the row-5 rule
coverage_degraded: parsed-sparse
coverage_undefined: false
```

**How to read the mechanical numbers.** The matcher is lexical. 26 `none` rows is mostly vocabulary mismatch: the plan says "per-call Agent alias limit" where the source says "restriction". It also says "Explain the primary retry ladder's opus launches" where the source says "Primary ladder launches all advisers". It is not 26 missing requirements. I judged every row against the live plan text (table below). Result: **39 covered** (18 of those marked `*`, a lexical miss with the substance present), **10 accounted otherwise**, **0 truly unmapped**. Three of the ten are partial (INF-024, INF-048, INF-049) and one of them produces the blocking finding.

### Judged coverage, every row accounted

`*` marks a lexical miss where the substance is present. AC locus: Task 1 AC1-AC5 = plan:32-36, Task 2 AC1-AC3 = plan:47-49, C1-C5 = plan:19-23.

| INF id | Judged status | Plan locus and reason |
|---|---|---|
| INF-001 | COVERED | T1 AC1 |
| INF-002 | COVERED | T1 AC1 |
| INF-003 | COVERED* | T1 AC3 "per-call Agent alias limit/agent-definition workaround"; T1 body pins `test_alias_set_matches_doc` |
| INF-004 | COVERED | T1 AC2 |
| INF-005 | COVERED | T1 AC1 (tier-table heading link) |
| INF-006 | COVERED | T1 AC4, T2 AC1 |
| INF-007 | COVERED* | C1, T1 AC3 |
| INF-008 | COVERED | C2 |
| INF-009 | COVERED* | C3, T1 AC5 |
| INF-010 | COVERED | C3, T1 AC4 |
| INF-011 | COVERED (see M-002) | C3, T1 AC1; no decidable check for names already on the page |
| INF-012 | COVERED | T1 AC5, T2 AC3 |
| INF-013 | COVERED | T1 AC3, C1 |
| INF-014 | OUT-OF-PLAN | Orchestrator-owned; the Decided block is already at source.md:41-52; C4 says the annotation is recorded separately |
| INF-015 | COVERED-BY-FORM | Plan front matter `depth: quick`; two tasks; no research or spec stage added |
| INF-016 | COVERED* | T1 AC1 (per-owner access), AC2 (requested versus served) |
| INF-017 | COVERED* | T1 AC4 |
| INF-018 | COVERED* | C1; sub-items map to AC1 (mapping), AC2 (failover), AC4 (retry workaround, review seats), AC5 (fragile references) |
| INF-019 | COVERED | T1 AC1 |
| INF-020 | COVERED | T2 body (availability caveats preserved), T1 AC2 |
| INF-021 | COVERED | T1 AC2 (immediate versus counted, park growth, context, image/effort, unreachable, named failover); C2 no proxy change |
| INF-022 | COVERED | T1 AC1, T2 AC2 |
| INF-023 | COVERED* | C5, T2 "Depends on: Task 1" (plan:42) |
| INF-024 | PARTIAL (N-001) | Six versus three: T1 AC4; data preserved: T2 AC2. "14 display-name entries are not a served-model inventory" appears in no AC |
| INF-025 | COVERED* | T1 AC4 (primary-ladder opus and `family-fallback` marker separate from fallback-ladder rung aliases) |
| INF-026 | COVERED* | T1 AC4 (distinct environment values, no default named) |
| INF-027 | COVERED* | T1 AC5, T2 AC3; test file named, `uv run pytest` form not spelled (CLAUDE.md covers it) |
| INF-028 | COVERED | T1 AC3 |
| INF-029 | COVERED* | T1 AC5 "without policy relaxation", C2; hazards in N-003 |
| INF-030 | COVERED* | C2, T1 AC4 |
| INF-031 | COVERED* | C1, T1 AC3 |
| INF-032 | COVERED* | C2 |
| INF-033 | BY-DESIGN | Consumer-side expectation for #917; the page keeps one mapping; no #922 edit needed |
| INF-034 | COVERED* | T1 AC2 (unknown downstream acceptance preserved) |
| INF-035 | COVERED* | T1 body "Remove unsupported local defaults-file specifics"; the page cites no evaluation-notes file |
| INF-036 | COVERED (see M-001) | T1 AC3 (six decisions, comment links, 2026-11-27); "not yet in force" label deliberately dropped |
| INF-037 | SUPERSEDED | By INF-043 (source.md:49); C1 correctly treats policy as current |
| INF-038 | COVERED (see M-002) | C3, T1 AC1 |
| INF-039 | RESOLVED | #915 landed: HEAD `ad578b948` is the merge of PR #935; C5 records that its shared-file changes were read |
| INF-040 | SUPERSEDED | By INF-049 (source.md:52); residual PR record is out of plan (N-004) |
| INF-041 | COVERED* | C5, T2 dependency, C4 |
| INF-042 | COVERED-BY-SCOPE | C4 limits edits to three delivery files; story and source.md are untouched |
| INF-043 | COVERED | C1, T1 AC3 |
| INF-044 | COVERED* (see M-001) | T1 AC3, C1, T2 AC3 (no live-probe claim) |
| INF-045 | COVERED | C3, T1 AC1, T1 AC5 |
| INF-046 | COVERED | T1 AC4 |
| INF-047 | COVERED | T2 body, T2 AC1, T2 AC2 |
| INF-048 | PARTIAL (B-001) | Targeted tests named in T2 AC3, but the documentation-edit-coupled `tests/review` golden is neither in the test set nor allowed by C4 |
| INF-049 | PARTIAL, mostly OUT-OF-PLAN (N-004) | Story annotation exists but is an unstaged edit outside `.dev/tasks`; the PR record belongs to story step 10 |

### Historical Decided block reconciliation

Historical block: source.md:43-45. Later recommended answers: source.md:49-52. The plan must follow the later answers and must not resurrect "pending 915".

| Historical element (source.md) | Later answer | Plan result |
|---|---|---|
| :43 list "decided on 2026-11-27, not yet in force" quoting D1, D4, D6, D7, D10, D12 | :49 short dated decision list; shipped policy is current, only #916's migration pending | Reconciled. Plan:34 keeps the list and date and drops the "not yet in force" label. Residual: M-001 |
| :43 policy sentences about what a primitive may name "stay marked pending" | :49 superseded: policy shipped in PR #935, already in HEAD | Not resurrected. Plan:19 states the policy is current. The live page already marks only agent migration as #916's (page:9) |
| :43 no tier-content model names on the page | :50 reaffirmed | Persists in plan:21 and plan:32. No decidable check (M-002) |
| :43 "If 915 lands first, the same person rebases" | #915 landed (merge `ad578b948`) | Resolved; no rebase step needed. Plan:23 |
| :43 "Clay decides... record the answer here and in the pull request" | :52 recommended answers applied under the standing instruction, not new owner approval | Story annotation present (`git diff` shows +1 line in the story file). PR-body record is story step 10, outside the plan (N-004) |
| :43 open: PR 632 diff unread; retry advisers (PR 863) partly checked | :50 both now checked | Closed. Primary versus fallback ladder is T1 AC4 (plan:35) |
| :43 whether to quote test line numbers | :50 stable symbol/heading links, no line numbers | plan:21, plan:36. Concrete leftovers in Risks R-006 |
| :45 #915/#922/#926 share two files; sequence; #926 records check once | :51 #926 owns the shared check; #922 runs targeted tests | plan:23, T2 dependency (plan:42). Test-set gap is B-001 |
| :44 scope moved from Iteration 4 to 3 | informational | Not a requirement |

### Source content that is not a requirement (accounted)

Header and metadata source.md:1-9; effort allocation :13; observed evidence values and inventory :15 (the three `[1m]` values, 49 agents: 12 sonnet, two opus, three tier pins, 32 without a model line). I verified the inventory live on 2026-11-29: 50 files including README, 12/2/3 explicit and 17 with a model line. Analysis pointers :34-37, which are relative links that do not resolve from the plan folder (N-004); the Codegraph/Auggie availability note :39; Decided-block scope line :44.

Plan content with no source.md trace, checked against live files: AC2's "default park growth", "gateway-unreachable behavior" and "no-allowed-tier forwarding" are real (proxy `PARK_SECONDS` and `PARK_MAX_SECONDS` at local-gateway-alias-proxy.py:125-126, doubling at :497-500, unreachable "not switching" at :853-856; analysis/analyze-model-aliases.md:17). The "T1-to-T2 worker fallback" in AC3 is traced only to a live file (M-003).

## Findings

Blocking means following the plan as written leaves a source requirement unmet or breaks the repository's own checks. Medium means a decidable-check or accuracy gap with a contained consequence. Note means a minor gap that does not change the delivery's correctness.

### B-001 (Blocking): Task 2's JSON note edit invalidates a pinned hash, and the plan neither allows nor tests the fixture it requires

- Source requirement: INF-047 (clarify "the review JSON note", source.md:51); INF-048 ("targeted model-policy and documentation-related tests", source.md:51); INF-008 (no runtime data changes).
- Plan: Task 2 appends to `environments.gateway.note` (plan:44, AC2 plan:48). C4 limits delivery to the page, MODEL-TIERS.md and "the gateway note in the JSON" (plan:22). T2 AC3 runs only the policy test, the retry-alias test and `tests/unit/test_ccsession_tiers.py` export cases (plan:49).
- Live evidence. `sha256_json` hashes the whole parsed tier file with sorted keys (`src/superclaude/cli/review/panel.py:579-582`), and `resolve()` records it as `tiers_sha256` (`panel.py:714`). `tests/review/test_review_panel_reflect_profile.py:75-77` asserts `pnl.sha256_json(tiers) == golden["tiers_sha256"]`, with the golden at `tests/review/fixtures/panel-golden-packaged-tiers.json:4`. I recomputed it read-only: the hash at HEAD equals the golden (`97740ba4eb18...`), and the same file with one sentence appended to the gateway note hashes to `43271a6fb16c...`, which does not. The #915 precedent confirms the coupling. Commit `496664ed2` changed `review-tiers.default.json` (1 line) and that golden fixture (3 lines in, 3 out) together. Nothing else in the repo outside `.dev` references the hash.
- Consequence: a plan-faithful implementation turns `test_packaged_tiers_hash_and_resolutions_are_pinned` red. The plan's checks do not run it, so it surfaces only at PR CI. The implementer's only ways out are to edit the fixture (violating C4's closed file list) or to skip the JSON note (violating source.md:51). I did not execute the test; the conclusion rests on the assertion and the recomputed hashes.
- Fix: amend C4 and Task 2 to allow regenerating `tests/review/fixtures/panel-golden-packaged-tiers.json` as test data only, with the three changed lines limited to the hash and the resolution strings that embed it. Add `uv run pytest tests/review/test_review_panel_reflect_profile.py` to T2 AC3. Keep the "parsed JSON differs only at `environments.gateway.note`" check.

### M-001 (Medium): quoting the six decisions needs qualifiers, and the plan names none

- Source requirement: INF-036, INF-044. Plan: T1 AC3 (plan:34) says to quote D1, D4, D6, D7, D10 and D12 "with stable comment links and a 2026-11-27 decision date".
- I verified the comments read-only with `gh api repos/IronbellyOrg/IronClaude/issues/915/comments`. The six are in three comments, all created 2026-11-27 (UTC), authored by `ironbelly`, each recording the owner's chat answers:
  - D1: `https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7227206185`
  - D4, D6, D7, D10: `https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969`
  - D12: `https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7229502249`
- The D2-D10 comment ends with a "Not yet answered" line that names D11, D12 and D13, so linking D12 to it would be wrong. D12 is only in 7229502249.
- D1's own record says the owner "did not say whether that covers agent frontmatter only or also skills and commands, so that part is still open". The shipped policy resolved it narrowly: skill and command frontmatter stay alias-only (page:9-10). A short quote "Primitives may name tier ids and maintained named model ids" placed beside that boundary reads as a contradiction.
- D12's row carries a qualifier ("until the Agent tool's allowed model list widens") and an UNVERIFIED note on the `sc-adversarial-protocol` text. A short quote drops both.
- Consequence: the page misstates the scope of D1 or D12, or contradicts its own Allow-list section. Fix: add to AC3 that each quote keeps its own qualifier, that D1's skill/command scope was left open and the shipped policy applies to agent definitions only, and the link map above. The page should also say the comments are the coordinator's record of owner chat answers, not verbatim owner text.

### M-002 (Medium): "do not copy tier-content model names" has no decidable check, and the page already carries names

- Source requirement: INF-011, INF-038, INF-045. Plan: C3 (plan:21), T1 AC1 (plan:32).
- Live page (`docs/reference/model-aliases.md`): line 18 "GPT-6.1 Terra first" and "GLM-5.3 and Qwen3.8 Max" (Allow-list); line 45 `glm-5.3`, `claude-opus-5-5`, `claude-sonnet-5-5`; line 73 "Claude Sonnet 5.5"; line 74 "GPT-6.1 Terra" and `glm-5.3`. Lines 45, 73 and 74 are rewritten under other criteria (defaults-file specifics, reflect and retry bullets). Line 18 is not named for any edit, and it sits in the Allow-list that C1 says to preserve. Those names predate PR #935: `git log -S` on the page for "Qwen3.8 Max" returns only `4eb75698d` (#385) and `167184c6b` (#518). Line 11 lists named picker IDs (`claude-gw-gpt-6.1-sol` and others) that INF-002 requires, and the plan does not say whether those count as copied names.
- [INFERRED] Without a rule the implementer or QA either leaves line 18's names (breaking the story rule) or edits Allow-list text the plan says to preserve.
- Fix: add one AC: after the edit, any model name that appears in the `names` map of `review-tiers.default.json` appears on the page only inside the named-picker-ID examples; the line-18 tier descriptions are replaced by a link to MODEL-TIERS.md or kept by an explicit recorded decision.

### M-003 (Note, supported addition): AC3's worker-fallback correction has no source trace

- Plan:34 last sentence ("Describe the actual T1-to-T2 worker fallback rather than claiming no worker fallback at all"). Nothing in source.md asks for it. It is supported by live `sc-issue-protocol/refs/tiers.md`: line 28 ("The only fallback is from `issue-worker-t1` to `issue-worker-t2`"), line 34 (the T1 to T2 heading), line 42 (runs once, T1 only), line 46 (stop `E-TIER-UNAVAILABLE`), line 52 (no alias fallback).
- The page does not claim "no worker fallback at all". It says the protocol stops and there is "no alias fallback" (page:19), which is true for T2 and T3 and for T1 after the T2 fallback also fails. The accurate change is narrower than the plan's phrasing.
- Consequence: small; a reviewer who reads only source.md sees an unrequested edit to a preserved section. Fix: reword AC3 as "state that T1 alone falls back once to T2, T2 and T3 have none, and there is never an alias fallback", and cite tiers.md.

### N-001 (Note): INF-024's inventory warning is absent

source.md:26 says the 14 display-name entries are not a served-model inventory (also accuracy-check row 7). T1 AC4 (plan:35) and T2 ACs cover only six gateway entries versus three seat labels. Consequence: a reader may take the 14-name map as served models. Fix: one clause in AC4. I verified the live counts: six gateway aliases, three `review-seat-5a/5b/5c` aliases under keys `tier5a/5b/5c`, 14 `names` entries.

### N-002 (Note): the page's lede becomes false after Task 1

`docs/reference/model-aliases.md:3` says "The mapping section is dated history, not current export evidence; the broader refresh belongs to issue #922." No AC updates it. Consequence: the delivered page contradicts itself. Fix: add it to T1 AC1 or AC5.

### N-003 (Note): three test-coupling hazards, only one named in the plan

(a) `tests/skills/test_implement_launch_alias.py:200-204` needs exactly one line containing "takes the aliases", with the backticked set equal to the agent aliases; the plan names this test. (b) `tests/skills/test_model_alias_policy.py:269-281` needs the contiguous strings `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a`, `...SONNET_MODEL=claude-gw-tier1b`, `...HAIKU_MODEL=claude-gw-tier2` to remain in the page; a table-only rewrite would fail it, while `[1m]` suffixed text is fine. (c) `tests/swarm/test_coder_tier_env_2026_10.py:128-130` cites the page's "Known consequences" section in a docstring; renaming the heading leaves a stale pointer without failing. (a) and (b) are caught by the planned test runs. Fix: add (b) and (c) to Task 1's body.

### N-004 (Note): traceability and process items outside the plan

- `source.md:34-37` links `analysis/analyze-model-aliases.md` and `accuracy-check.md` relatively. They resolve in `.dev/issues/922/`, not in the plan folder (checked), so an executor reading only the plan folder cannot follow them. The plan embeds the needed facts, so this does not block.
- INF-049 and INF-040 ask to record decisions in the pull request. That is story step 10 (`/sc:pr-submit`), outside the plan. The story annotation (`.dev/iterations/iteration-3/stories/922.md`, +1 line) is a working-tree modification; the plan's staging sentence covers only `.dev/tasks`. Owner: the orchestrator.

## Risks

- R-001. The mechanical `S_dev_density` of 0.5306 exceeds 0.20 and the parse-density guard fires (`parsed-sparse`). Both are artifacts of zero labeled IDs and a lexical matcher. The judged residual is three partial rows. Do not read the 26 `none` rows as 26 gaps.
- R-002. The decision quotes depend on a live GitHub read. Use the explicit fork form (`gh api repos/IronbellyOrg/IronClaude/...`), never `{owner}/{repo}` or a bare `gh` default, per the repo's fork rule. The plan does not state this.
- R-003. The three `[1m]` values are dated observations from source.md:15 (2026-11-29, a read of only those three variables). The page must date them and keep the per-owner access and inherited-value qualifications (plan:32).
- [INFERRED] R-004. Shared-file concurrency with #926 is unchecked at implement time: plan:23 records "no open PRs" as of planning, and the story's own start gate re-checks it.
- [INFERRED] R-005. MODEL-TIERS.md headings are numbered (`## 1. Tiers at a glance`, line 52), so an anchor link breaks if #926 renumbers them. The plan's link check runs once at delivery.
- R-006. Concrete leftover line-number citations for the "no brittle citations" criterion (T1 AC5), from a live grep of the page: line 18 ("line 6"), line 19 ("lines 34 and 40"), line 43 ("lines 923-935"), line 45 ("Line 92", "line 37", "line 93", "line 23", "line 94", "line 25"), line 73 ("lines 291-310", "lines 38-39"), line 74 ("lines 48, 37, 69 and 67" and "lines 162, 164, 168, 169 and 172"). The line 19 citation is already stale: the stop and no-alias-fallback sentences are now at `refs/tiers.md` lines 46 and 52, and line 34 is the T1 to T2 heading.
- R-007. Evidence limits. No tests ran; no backend probe; no repo file changed except this card. Scratch scripts are in `/tmp/reflect-922-cov/`. `gh` was used read-only against the fork for #915 comment text and metadata.

## Recommendation

Do not run `/sc:implement` on this plan yet. Patch the plan first, then re-run the quick coverage check. The source is otherwise well covered (39 of 49 rows substantively, 0 unmapped), and the residual is small.

1. **Required (B-001).** Add the golden fixture `tests/review/fixtures/panel-golden-packaged-tiers.json` to C4 as test data to regenerate, and add `tests/review/test_review_panel_reflect_profile.py` to Task 2 AC3.
2. **Strongly advised (M-001, M-002).** Add the D-comment link map and qualifiers to Task 1 AC3, and add a decidable check for tier-content names.
3. **Optional (M-003, N-001 to N-003, N-004).** Single-clause edits; none changes scope.

On routing: the mechanical rule escalates to T2 (0.5306), but the judged picture is one blocking plan defect with a known fix and no unmapped requirement. A Tier 1 verdict of "fix B-001, then proceed" is proportionate. The orchestrator makes the call.
