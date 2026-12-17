# Base Selection Report

Topic: model ids in agent calls and agent files (parent issue 915, sub-issue 916). Variants: V1 = `variant-1-sonnet-architect.md` (architect lens), V2 = `variant-2-haiku-refactorer.md` (refactorer lens), V3 = `variant-3-sonnet-qa.md` (QA lens), all in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/` (called AD below). Method: `refs/scoring-protocol.md` of the adversarial protocol (quantitative 50 percent plus qualitative 50 percent, dual-pass position-bias check, tiebreaker). Debate inputs: `AD/debate-transcript.md` (written just before this file) and `AD/rounds/invariant-resolution.md`.

How the counts were made: the counts below were computed by reading the three files with a small script (run with `uv run python`, kept in a private temporary folder and deleted) plus `grep`, and cross-checked by reading. Requirement ids, issue numbers and heading counts are real counts, not estimates. Where a number is approximate, the text says so.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (sonnet:architect) | V2 (haiku:refactorer) | V3 (sonnet:qa) |
|--------|--------|-----------------------|-----------------------|----------------|
| requirement_coverage (RC) | 0.30 | 0.964 (27 of 28) | 0.964 (27 of 28) | 0.929 (26 of 28) |
| internal_consistency (IC) | 0.25 | 0.861 (1 - 5/36) | 1.000 (1 - 0/43) | 0.833 (1 - 5/30) |
| specificity_ratio (SR) | 0.15 | 1.000 (179 / 179) | 0.990 (99 / 100) | 1.000 (179 / 179) |
| dependency_completeness (DC) | 0.15 | 1.000 (about 108 of 108) | 1.000 (1 of 1) | 1.000 (about 58 of 58) |
| section_coverage (SC) | 0.15 | 1.000 (12 of 12) | 0.917 (11 of 12) | 0.917 (11 of 12) |
| **quant_score** | | **0.9546** | **0.9753** | **0.9244** |

quant_score = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC.
- V1: 0.30 x 0.9643 = 0.2893; 0.25 x 0.8611 = 0.2153; 0.15 x 1.000 = 0.1500; 0.15 x 1.000 = 0.1500; 0.15 x 1.000 = 0.1500. Sum = 0.9546.
- V2: 0.30 x 0.9643 = 0.2893; 0.25 x 1.000 = 0.2500; 0.15 x 0.990 = 0.1485; 0.15 x 1.000 = 0.1500; 0.15 x 0.9167 = 0.1375. Sum = 0.9753.
- V3: 0.30 x 0.9286 = 0.2786; 0.25 x 0.8333 = 0.2083; 0.15 x 1.000 = 0.1500; 0.15 x 1.000 = 0.1500; 0.15 x 0.9167 = 0.1375. Sum = 0.9244.

### RC: requirement coverage (source requirements = the six questions of the launch brief and their sub-items, plus the "usable by humans and by skills and agents" requirement; 28 items)

Source: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/00-LAUNCH-BRIEF.md`, Step 3. The brief has no numbered requirement ids, so the protocol's edge rule applies (topic matching). Each item was matched by keyword pattern, then checked by reading. One pattern miss was corrected by reading (V3, item 6b: V3 section 6.3 is headed "Order (risk-ordered, each a separate PR step...)" and lists steps 1 to 8, so item 6b is met; the pattern looked for the word "batch").

| # | Requirement | V1 | V2 | V3 |
|---|---|---|---|---|
| 1a | Proxy failover: `named_fallback`, parks, third consecutive failure | yes | yes | yes |
| 1b-i | IronClaude issues and PRs (384, 488, 489, 516, 523, 546, 551): at least 4 cited | yes (6: 384, 489, 516, 523, 546, 551) | yes (4: 489, 523, 546, 551) | yes (6: same as V1) |
| 1b-ii | Coder repo issues, read only (445, 477, 494): at least 1 cited | no (0 of 3) | yes (3 of 3) | no (0 of 3) |
| 1c | What is finished and what is in progress | yes | yes | yes |
| 1d | How failover changes which model serves a named id | yes | yes | yes |
| 1e | How requested versus served is recorded | yes | yes | yes |
| 1f | Unverified items marked UNVERIFIED | yes | yes | yes |
| 2a | Which of the four policy checks change | yes | yes | yes |
| 2b | Allow-list change | yes | yes | yes |
| 2c-i | New invariant: id must be on a maintained list | yes | yes | yes |
| 2c-ii | New invariant: a named id has a recorded fallback rule | yes | yes | yes |
| 2c-iii | New invariant: no dated Anthropic ids | yes | yes | yes |
| 2d | Safe migration order | yes | yes | yes |
| 3a | Access treated as granted | yes | yes | yes |
| 3b | How a run discovers a model that is not served | yes | yes | yes |
| 3c | Stop with `E-TIER-UNAVAILABLE`, no alias fallback | yes | yes | yes |
| 4a | Three or four models with evidence | yes | yes | yes |
| 4b | A very small number of configurations | yes | yes | yes |
| 4c | Arithmetic for the number of runs | yes | yes | yes |
| 5a | Choice among the four routes | yes | yes | yes |
| 5b | Smallest supported route named | yes | yes | yes |
| 5c | Fallback routes named | yes | yes | yes |
| 5d | Minimal test for the id-on-the-Agent-call route | yes (T1, with steps) | yes (route table: repeat the existing probe; thin) | yes (FR-050; offline snapshot UNVERIFIED, manual checklist fallback) |
| 6a | Agent counts (12 sonnet, 2 opus, 3 pins, 33 none) | yes | yes | yes |
| 6b | Order of the agent migration | yes | yes | yes (see note above) |
| 6c | What the owner must decide first | yes | yes | yes |
| 6d | The two opus agents (`auggie-reviewer`, `eval-suite-author`) | yes | yes | yes |
| T1 | Usable by humans and by other skills and agents | yes (P2, resolver verbs) | no (grep for "human": 0; advocate 2 conceded this in Round 1, concession 3) | no (grep for "human": 0; one function, no human-facing interface) |
| | **Total** | **27 / 28** | **27 / 28** | **26 / 28** |

Honest note: a pass here means "the topic is addressed", not "addressed well". The depth is scored in the qualitative layer. The gap that matters most is that V1 and V3 never mention the three Coder issues the brief said to start from.

### IC: internal consistency

Claim unit: the numbered requirements (FR plus NFR ids), because each is a specific, falsifiable statement. Counts by reading: V1 28 FR + 8 NFR = 36; V2 35 FR + 8 NFR = 43; V3 23 FR on their own lines + FR-060 and FR-061 written inline + 5 NFR = 30. A contradiction is an opposing claim, requirement-versus-constraint conflict or impossible sequence inside the same variant. Sources: `AD/diff-analysis.md` plus my own re-read.
- V1, 5 contradictions: X-001 (step 2 widens check 1, but its own D1 asks the owner to confirm the reversal later); X-002 (principle P1 says an id is written once, yet FR-001 copies `expected_fallback` data that already lives in `ccsession-models.json`); X-010 (its own totals are 744 calls, yet it says the plan is "about 2 percent" of the 1,170-call pilot); X-012 (check 4 "Unchanged for now", yet N6 lets a Markdown `--model` carry a catalog id such as `claude-sonnet-5-5`, which check 4 rejects); A-018 (N5 tests catalog family `opus`, yet its own D3 says `claude-gw-tier1a` reaches Opus 5.5).
- V2, 0 contradictions found. Its errors are about facts, not about its own text (see Correctness K1).
- V3, 5 contradictions: X-001 (6.3 step 1 widens the test before its own D1 mandate); X-004 (FR-020 labels a list hit SERVED with zero model calls, while its own section 3 says an unserved id "shows up only as a gateway error on the first call"); X-006 (FR-061 demands an eval result per role, but section 4 varies only the judge); X-013 (`OWNER_APPROVED_OPUS` "empty by default" versus seeded with two agents); X-014 (915 "does not touch agent files except the canary", but the canary is step 3 of the 916 list).
- IC: V1 = 1 - 5/36 = 0.8611; V2 = 1 - 0/43 = 1.0000; V3 = 1 - 5/30 = 0.8333.
- Sensitivity: if V2 were charged one contradiction anyway, IC = 0.9767, quant = 0.9695, combined = 0.8847. The order and the tiebreaker outcome below do not change.

### SR: specificity ratio

Counted over substantive lines (headings, blank lines and table separator lines excluded). Concrete line = contains a digit, a code span, a `claude-` id or an `FR-` id. Vague line = contains one of the protocol's vague words (appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard).
- V1: 209 lines; 179 concrete; 0 vague; SR = 179 / 179 = 1.000.
- V2: 257 lines; 99 concrete; 1 vague ("where appropriate", FR-025); SR = 99 / 100 = 0.990.
- V3: 190 lines; 179 concrete; 0 vague; SR = 179 / 179 = 1.000.
- Not used in the score, for information: concrete lines as a share of all substantive lines are V1 0.856, V2 0.385, V3 0.942. V2 is written as short plain sentences with few ids and no test names, which the protocol formula does not penalise but the Clarity dimension does.

### DC: dependency completeness

References checked: FR and NFR cross-references, the V1 families N1 to N8, T1 to T8 and D1 to D7, and "section N" references. External references (the risk evaluation "spec section 13", file line numbers, URLs) are excluded by protocol. Reference counts are mentions minus one definition each, so approximate. A script confirmed that every referenced id has a definition (FR-060 and FR-061 in V3 are defined inline in sections 6.2 and 6.3; D7 in V1 is defined as "D7 (outside 916, noted only)").
- V1: about 108 references (FR and NFR about 21, N about 15, T about 32, D about 14, section about 26); all resolve; DC = 1.000.
- V2: 1 reference in total (FR-011 points to FR-004); it resolves; DC = 1.000. V2 has no section cross-references at all, so this metric has almost nothing to test.
- V3: about 58 references (FR and NFR about 33, D 7, section about 18); all resolve; DC = 1.000.
- DC does not separate the variants. A reference that should exist but does not (for example V1's N6 against check 4) is a consistency defect, counted under IC.

### SC: section coverage (top-level H2 headings)

- V1: 12 (sections 0 to 11).
- V2: 11 (Decision and evidence boundary; sections 1 to 6; Parent/sub-issue split; Non-functional requirements and acceptance; Risks; Evidence locations and remaining unknowns).
- V3: 11 (sections 0 to 10).
- max = 12, so SC = V1 1.000, V2 0.917, V3 0.917.

## Qualitative Scoring (50% weight): Additive Binary Rubric

30 criteria over six dimensions (Completeness, Correctness, Structure, Clarity, Risk Coverage, Invariant and Edge Case Coverage), 5 each. Every verdict follows Claim, Evidence, Verdict: the Claim is the criterion in the first column read as "this is met in variant X"; the Evidence cell holds a quote or a section reference, or says what was searched; MET needs evidence, and no evidence means NOT MET. Verdicts shown are the final ones after the dual pass (see Position-Bias Mitigation); the five cells where pass 1 and pass 2 disagreed are marked.

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Covers all explicit requirements | NOT MET | Searched all sections: no mention of Coder issues 445, 477, 494 or IronClaude issue 488 (grep count 0); RC 27 of 28 | NOT MET | No mention of 384, 488 or 516; no requirement for a human or skill interface (grep "human": 0); RC 27 of 28 | NOT MET | No Coder issues (grep 0); no human or skill interface (grep "human": 0); RC 26 of 28 |
| Addresses edge cases and failures | MET | FR-009 "`UNKNOWN` (cannot tell, for example no log line)"; FR-003 INVALID rows | MET | FR-008 "INVALID-MODEL-UNKNOWN"; FR-019 "A transport timeout also stops this attempt" | MET | Section 2.4 edge-case table (8 id cases); section 8 stub-gateway failure tests |
| Includes dependencies and prerequisites | MET | Section 9 "Dependency: 916 starts after 915 steps 1 to 5 are done. 915 can finish without 916." | MET | Parent/sub-issue split: "Issue 916 depends on that support and owner decisions" | MET | Section 7 "916 may not start step 3 until 915 step 3 (widened rule) has merged" |
| Defines success or completion criteria | MET | FR-016 stop rule after 24 runs; PASS column of T1 to T8; NFR-008 | MET | "Acceptance requires all four smoke checks, accountable served evidence and the 12-attempt pilot report" | MET | "Done when the 2.5 test list is green and the route tests are recorded"; an `Accept:` line on every FR |
| Specifies what is out of scope | MET | Section 10 "Not built yet (on purpose)", e.g. "A model-policy hook (546 and 551 were dropped...)" | MET | "Keep Decide's implementation and broad model comparisons outside both issues unless separately authorized"; "Skipped deliberately: full model matrix..." | MET (pass 2 disagreed) | Section 2.1 "it is NOT in scope for 915 or 916"; section 4.3 grid "is NOT planned"; FR-004 "separate issue". No dedicated list |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| No factual errors or hallucinated claims | NOT MET | "about 2 percent" (5.3; 744 of 1,170 is 64 percent, X-010); "three slots (four with `fable`)" (6.1; only three `ANTHROPIC_DEFAULT_*` variables exist, X-009); FR-004 counts the `TIER ... answered` line as served evidence (X-016); cites `panel.py:153` (verified spot is `panel.py:72`) | NOT MET (pass 1 MET) | FR-018 stops a run when an id is absent from the live picker listing, but the proxy builds aliases for hidden models (`transform_models`, proxy lines 327 to 387); advocate 2 withdrew it in Round 2 | NOT MET | FR-020 returns SERVED from a list (X-004); NOT_ON_LIST stop (hidden models route); FR-010 `gateway_alias` alone (`assign_aliases` is ordered, `models.py` 361 to 378); `awk` clock-string join (A-005, withdrawn) |
| Technical approaches are feasible within stated constraints | NOT MET (pass 2 disagreed) | FR-004 flags `contaminated` only if a foreign model appears, so same-model foreign traffic is credited; NFR-002 forbids the proxy change that would close the gap (X-003); second proxy T8 is UNVERIFIED | MET | FR-025 reuse of `ClaudeProcess`; FR-009 "If isolation cannot prove attribution, stop scoring and add request correlation" | NOT MET | FR-020 and NFR-004 "zero model calls" cannot establish SERVED; FR-061 cannot be met by a judge-only pilot (X-006) |
| Terminology used consistently and accurately | MET | SERVED, SUBSTITUTED, UNSERVED, UNKNOWN used the same way in FR-009, FR-010, FR-011 and T6 | MET | "INVALID-MODEL-SUBSTITUTION" and routes (a) to (e) used the same way in FR-008, FR-019, FR-020 and the route table | NOT MET | Glossary defines "Served" as "the model the backend says answered", yet FR-020 labels a list hit SERVED |
| No internal contradictions (cross-checked with IC) | NOT MET | 5 found: X-001, X-002, X-010, X-012, A-018 (IC section) | MET | 0 found (IC 1.000) | NOT MET | 5 found: X-001, X-004, X-006, X-013, X-014 (IC section) |
| Claims supported by evidence or rationale | MET | Section 0 defines PROVEN, CITED, UNVERIFIED; table 2.1 Evidence column ("Issue 392 closed 2026-11-10, PR 481") | MET (pass 2 disagreed) | "Evidence locations and remaining unknowns" lists source paths; reasons are given ("The proxy's successful-forwarding line records its choice, not independent backend confirmation"); no per-claim line numbers, on purpose | MET | Evidence columns with line numbers; VERIFIED and UNVERIFIED marks (section 0) |
| **Subtotal** | **2/5** | | **4/5** | | **1/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Logical section ordering | MET | Questions 1 to 5 are sections 2 to 6, tests section 7, question 6 section 8, then split (9), not built (10), risks (11); forward references name their section | MET | Sections 1 to 6 in the brief's order, then split, NFR and acceptance, risks, evidence | MET | Sections 1 to 6 in the brief's order, split (7), test inventory (8), risks (9), unknowns (10) |
| Consistent hierarchy depth | MET | H2 sections 0 to 11 with numbered H3 (2.1 to 8.5) | MET | 11 H2 and no H3; no orphaned subsections | MET | H2 sections 0 to 10 with numbered H3 |
| Clear separation of concerns | MET | Mechanism tests (7), split (9), not built (10), risks (11) each stand alone | MET | One section per question; the bundling is inside single FRs, not between sections (S-003) | MET | Requirements (1 to 6), split (7), test inventory (8), risks (9), unknowns (10) |
| Navigation aids present | MET | About 26 "section N" references; FR, NFR, N, T and D ids all resolve (DC) | NOT MET | 0 section references, 1 FR cross-reference among 44 id mentions, no table of contents or index | MET | About 18 section references; glossary (0); consolidated UNVERIFIED list (10); test inventory (8) |
| Follows conventions of the artifact type | MET | FR-001 to FR-028 and NFR-001 to NFR-008 | MET | FR-001 to FR-035, NFR-001 to NFR-008, acceptance paragraph | MET | FR and NFR with an `Accept:` line per FR (numbering has gaps, S-002) |
| **Subtotal** | **5/5** | | **4/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Unambiguous language | MET | 0 vague words (SR section); verdict names fixed in FR-009 | NOT MET | FR-025 "Use the existing restricted reviewer profile where appropriate" (the protocol's own banned phrase); FR-014 "necessary dispatch metadata" | MET | 0 vague words; MUST and SHOULD used on purpose (FR-004, FR-015 are SHOULD) |
| Concrete rather than abstract | MET | T1 to T8 table with commands, e.g. `claude -p --model claude-gw-glm-5.3 "say OK"` | NOT MET | FR-018 "Resolve current model data, actual proxy model listing and usable tiers before role work" names no function, file, command or test; route tests are one-line cells (S-005) | MET | e.g. `uv run pytest tests/skills/test_model_alias_policy.py::test_frontmatter_model_is_on_the_maintained_list -v` |
| Each section has a clear purpose | MET | e.g. "4.1 The problem the proxy creates" | MET | Headings state the question, e.g. "3. Access and models that are not served" | MET | e.g. "3. Access: discovering a model that is not served (question 3)" |
| Acronyms and domain terms defined on first use | NOT MET (pass 2 disagreed) | PROVEN, CITED, UNVERIFIED are defined, but FR, NFR, "tier id", "named id" and "park" are used with no definition (sections 0 and 2.1) | NOT MET | Only UNVERIFIED is defined; "picker id", "launch value", "tier1a" and "park" are not | MET | Section 0: glossary of "alias", "Tier id", "Named id", "Native id", "Served", plus FR, NFR, UNVERIFIED, VERIFIED |
| Actionable next steps and decision points | MET | Section 8.4 owner decisions D1 to D7, each with options and a recommendation | MET | FR-032 owner decisions 1 to 5 and a six-step migration order | MET | Section 6.4 D1 to D6 and a six-step order in 2.6 |
| **Subtotal** | **4/5** | | **2/5** | | **5/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| At least 3 risks with probability and impact | MET | Section 11: 10 risks with Likelihood and Impact | MET | Risks table: 7 rows with Likelihood and Impact | MET | Section 9: 11 rows with Likelihood and Impact |
| Mitigation for each risk | MET | Mitigation on all 10 rows, e.g. "Strict-mode INVALID rule (FR-003), served-model parse (FR-006), preflight (FR-009)" | MET | All 7 rows, e.g. "Prove isolated evidence first; otherwise add correlation before scoring" | MET | All 11 rows, e.g. "Run alone on the shim; FR-004 for a requested-name line; later add a run id" |
| Failure modes and recovery procedures | MET | NFR-003 "one stated revert command" per step; T gate "no route is supported and the work stops with an owner question" | MET | Each migration step has "Revert by ..."; FR-023 "report an incomplete pilot" | MET | Per-step "Revert:" lines in 2.6; "Stop rule ... drop it before C2 and C3 and recompute" |
| External dependencies and their failure scenarios | MET | "A newer Claude Code build changes the Agent enum or flags ... T1 on every upgrade"; "Catalog goes stale as tiers change (three changes in two months)" | MET | "Model listing or rollout is stale ... require real smoke success" | MET | "Claude Code upgrade changes the Agent enum or precedence"; "Effort-reject phrase changes at the gateway" |
| Monitoring or validation mechanism | MET | "`catalog_digest` in every record, preflight at the start of each run"; T1 on every upgrade | MET | NFR-006 data digests and served observations; NFR-008 separate attempted, valid, invalid, unavailable counts | MET | FR-050 recheck per upgrade; FR-031 run-row schema with `test_run_row_schema` |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Invariant and Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| Boundary conditions for collections (empty, single, maximum) | MET | Empty: FR-009 "UNKNOWN ... no log line". Maximum: FR-015 "limited to these 4 models and 8 cells"; FR-016 stop rule | MET | Empty: "Missing or ambiguous served evidence makes it INVALID-MODEL-UNKNOWN". Maximum: FR-023 "at most two owner-authorized replacement attempts" | MET | Empty: edge table `model: ""` FAIL. Maximum: FR-030 refuses a plan above 30 runs. Small: "3 models: 9 + 3 + 6 = 18 runs" |
| State variable interactions across component boundaries | MET | Section 2.2 "shared failure counts and parks across sessions on one proxy process"; FR-017 spacing; T8 dedicated proxy | MET | FR-009 "A child-only GW_PROXY_LOGFILE override does not reconfigure an already-running shared proxy"; FR-027 "a later ccsession launch may overwrite remaps" | MET | FR-003 AMBIGUOUS "when another request ... falls in the same window and the shim is shared"; failover table 1.1 |
| Guard condition gaps (missing validation, unguarded type assumptions) | MET | FR-006 "A name that cannot be mapped gives UNKNOWN, never SERVED"; N1 to N8 including the N8 mutation test | MET | FR-013 "The tool allows fable today; the existing policy set omits it"; FR-015 negative fixtures | MET | FR-014 `[1m]` rejection; FR-013 `DATED_ID`; edge table (collision suffix, lowercase, id outside every tier) |
| Count divergence (off-by-one, inclusive or exclusive) | MET | Section 8.1 "50 (51 files; README.md is not an agent)"; "17 agents plus 1 skill plus 1 mirror = 19 edit points" | MET | FR-031 "50 agents as the inventory, not 51; README.md is not an agent"; "60 card evaluations, not 60 independent configurations" | MET | Section 6.1 "50 agents (51 files, README.md is not one). 17 have a model: line ... 33 have none"; plan recount to 18 runs |
| Interaction effects when components combine | MET | FR-023 never sets `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` "because _FORCE also blocks any model chosen per call"; 3.1 widens check 1 and narrows check 2 together | MET | FR-034 "A migrated frontmatter id is not effective if every caller still overrides it with sonnet"; FR-026 keeps reflect's launch contract apart | MET | Section 6.2 "installed agents run in OTHER projects"; 2.1 shows what each of the four checks does to the neighbouring tests |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 4/5 | 4/5 | 4/5 |
| Correctness | 2/5 | 4/5 | 1/5 |
| Structure | 5/5 | 4/5 | 5/5 |
| Clarity | 4/5 | 2/5 | 5/5 |
| Risk Coverage | 5/5 | 5/5 | 5/5 |
| Invariant and Edge Case Coverage | 5/5 | 5/5 | 5/5 |
| **qual_score** | **25/30 = 0.8333** | **24/30 = 0.8000** | **25/30 = 0.8333** |

Honest note: Risk Coverage and Invariant and Edge Case Coverage do not separate the three, because those criteria test whether a topic is addressed and all three address each one. The independent invariant probe (31 findings, 23 unaddressed) shows what all three still miss in common, for example nobody handles an empty or one-model preflight list or a proxy log file that does not exist yet (INV-019), nor the log-write timing that INV-001 describes. The real separation is in Correctness (V2 has the fewest errors) and in Clarity and Structure (V3 and V1 are better written, V2 is thinner).

## Position-Bias Mitigation

- Pass 1 evaluated the variants in input order: V1, then V2, then V3. Pass 2 evaluated them in reverse: V3, then V2, then V1. Each pass covered all 30 criteria for each variant (90 verdicts per pass).
- Agreed: 85 of 90. Disagreed: 5. Each disagreement was re-evaluated with an explicit side-by-side comparison of both passes' evidence; the re-evaluation verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final (re-evaluation basis) |
|-----------|---------|--------|--------|-----------|-----------------------------|
| Correctness: approaches feasible | V1 | NOT MET | MET | DISAGREE | NOT MET. T8 (a second proxy) is UNVERIFIED and FR-004's timestamp slice stays the default if it fails; that slice credits a same-model foreign request, so the approach does not hold under its own constraint NFR-002 |
| Correctness: no factual errors | V2 | MET | NOT MET | DISAGREE | NOT MET. Pass 1 read FR-018 as a design rule. It rests on a claim about the proxy (absence from the picker means not served) that `transform_models` contradicts, and advocate 2 withdrew it. This is the only verdict that changed from pass 1 |
| Correctness: claims supported | V2 | MET | NOT MET | DISAGREE | MET. The criterion accepts "evidence or rationale within the document"; V2 gives reasons and a list of source paths, although no per-claim line numbers |
| Clarity: terms defined on first use | V1 | NOT MET | MET | DISAGREE | NOT MET. Pass 2 credited section 2.2's explanation of a named id; FR, NFR, "tier id" and "park" are still never defined |
| Completeness: out of scope stated | V3 | MET | NOT MET | DISAGREE | MET. No dedicated list, but explicit statements ("NOT in scope for 915 or 916", "NOT planned") satisfy "specifies what is out of scope" |

Disagreements re-evaluated: 5
Final verdicts changed (from pass 1): 1
Final verdict equals pass 1 in 4 of the 5 cases and pass 2 in 1.

Sensitivity (stated because it matters): scores if only one pass were used. Pass 1 alone gives qual V1 25, V2 25, V3 25 (combined 0.8939, 0.9043, 0.8789; V2 first by 1.0 point). Pass 2 alone gives V1 27, V2 23, V3 24 (combined 0.9273, 0.8710, 0.8622; V1 first by 5.6 points, outside the tiebreak band). The protocol uses the re-evaluated final verdicts, which give the figures in the next sections. The ordering of the top two therefore depends on five borderline judgments.

## Edge-Case Floor Check (Invariant and Edge Case Coverage dimension)

| Variant | Score on the dimension | Floor (at least 1/5) | Eligible as base |
|---------|------------------------|----------------------|------------------|
| V1 | 5/5 | pass | yes |
| V2 | 5/5 | pass | yes |
| V3 | 5/5 | pass | yes |

No variant is excluded and the floor does not need to be suspended. As the honest note under the qualitative summary says, this dimension does not separate the variants. The independent invariant probe (`AD/invariant-probe.md`) is the real edge-case check: its 4 HIGH items were converted into requirements that every candidate base must receive (see "Corrections the merge must make").

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker (share of 79 points) |
|---------|---------------|--------------|-----------------|----------------------------------------|
| V1 (sonnet:architect) | 0.4773 | 0.4167 | **0.8939** | 11.4% (9 of 79) |
| V2 (haiku:refactorer) | 0.4876 | 0.4000 | **0.8876** | 59.5% (47 of 79) |
| V3 (sonnet:qa) | 0.4622 | 0.4167 | **0.8789** | 29.1% (23 of 79) |

Computation: V1 = 0.5 x 0.9546 + 0.5 x 0.8333 = 0.4773 + 0.4167 = 0.8939. V2 = 0.5 x 0.9753 + 0.5 x 0.8000 = 0.4876 + 0.4000 = 0.8876. V3 = 0.5 x 0.9244 + 0.5 x 0.8333 = 0.4622 + 0.4167 = 0.8789.

**Margin**: top two are V1 (0.8939) and V2 (0.8876): 0.0063, which is 0.63 points and below the 5 point (0.05) threshold. All three finalists lie within 1.5 points of each other. Scores are close, and I do not claim the score picks a winner.
**Tiebreaker applied**: Yes.

### Tiebreaker (protocol A.4, step 1: debate performance)

Counting rule: each of the 79 rows of the Scoring Matrix in `AD/debate-transcript.md` has one primary winner, either the sole winning variant or the first-named component of a MERGE. Counts of primary wins:

| Variant | Structural (9) | Content (34) | Contradictions (16) | Assumptions (20) | Total of 79 | Of which sole wins |
|---------|----------------|--------------|---------------------|------------------|-------------|--------------------|
| V1 | 3 | 4 | 0 | 2 | 9 | 0 |
| V2 | 1 | 20 | 13 | 13 | 47 | 24 |
| V3 | 5 | 10 | 3 | 5 | 23 | 5 |

Primary winner per row (so the counts can be audited; for rows whose winner text opens with a rule instead of a variant label, the primary is the variant that supplied that rule):
- V1 (9): S-006, S-007, S-008, C-004, C-015, C-024, C-029, A-009, A-020.
- V3 (23): S-001, S-002, S-003, S-005, S-009, C-010, C-011, C-012, C-014, C-016, C-017, C-019, C-020, C-027, C-031, X-002, X-010, X-013, A-001, A-005, A-006, A-013, A-017.
- V2 (47): S-004; C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-013, C-018, C-021, C-022, C-023, C-025, C-026, C-028, C-030, C-032, C-033, C-034; X-001, X-003, X-004, X-005, X-006, X-007, X-008, X-009, X-011, X-012, X-014, X-015, X-016; A-002, A-003, A-004, A-007, A-008, A-010, A-011, A-012, A-014, A-015, A-016, A-018, A-019.
- Sole wins (one variant, no MERGE): V2 S-004, C-003, C-008, C-022, C-025, C-028, C-030, C-033, C-034, X-001, X-005, X-006, X-008, X-009, X-012, X-016, A-002, A-008, A-010, A-012, A-014, A-015, A-016, A-019 (24); V3 S-002, S-003, C-017, C-031, A-013 (5); V1 none.
- Rows that closed as MERGE: 50 of 79. The tie-break outcome does not depend on how MERGE rows are credited, because V2 leads under both measures below.

Cross-check with a second measure: how many of the 79 winning answers include material from each variant (named components): V1 39, V2 72, V3 51. Both measures rank V2 first, V3 second, V1 third. Step 1 is decisive (V2 59.5 percent against V1 11.4 percent), so steps 2 and 3 are not needed; for the record, step 2 (correctness count) would also give V2 (4 of 5 against V1's 2 of 5).

## Selected Base: Variant 2 (haiku:refactorer)

### Selection Rationale

1. By the protocol, V2 is selected through the tiebreaker, not through the raw score. V1 is ahead by 0.6 points (0.8939 against 0.8876), inside the 5 point band, and V2 won far more debate points (47 against 9; 24 sole wins against none).
2. The debate itself reached the same view. In Round 2 the V1 advocate wrote that V2 is "the best backbone for 915" and the V3 advocate backed "V2 order and boundaries, V1 gates and N8, V3 acceptance lines". V2 is the sole winner of the points the debate turned on: owner approval before widening the policy test (X-001, A-012), stop on a substituted or unserved answer (X-005, C-022), drop the unmeetable per-role eval gate (X-006), the 50-agent inventory with explicit outcomes (X-008, C-028), the caller-override inventory (A-010), the Decide readiness gate (A-015) and the judge-only four-configuration pilot (C-008).
3. V2 has the fewest internal contradictions (0, against 5 for V1 and 5 for V3) and the fewest factual errors (one, FR-018, against four for V1 and several for V3). A merge from V2 starts from a design whose order of work is already right.
4. Merge asymmetry: V2's weaknesses are about presentation (no per-FR acceptance line, no cross-references, no definitions, bundled FRs, no test names) and are fixed by adding material from V3. The errors in V1 and V3 (a third id list, widening before the mandate, SERVED from a list, an eval gate that cannot be met) would need deleting and re-ordering, which is harder to do cleanly in a merge.
5. Caveats, stated plainly: the score gap is within noise; if the five borderline verdicts had all gone the way of pass 2, V1 would lead by 5.6 points and be selected outright (see Position-Bias Mitigation). V2 also has real gaps: it cites only 4 of the 7 IronClaude issue numbers and says nothing about a human or skill entry point (RC 27 of 28), FR-018 is wrong, and its Clarity score is the lowest (2 of 5).

### Strengths to Preserve from Base (V2)

1. Owner approval before the policy test is widened, with additive tests and unused support code first (X-001, C-018, A-012; V2 migration order steps 1 to 4).
2. Reuse of `ClaudeProcess`, the ccsession model data and the engine tier data; no new catalog, role map or CLI verbs (S-004, C-001, X-002).
3. Evidence honesty: only the `RESPONSE backend served model=` line is backend evidence; the early 8192-byte slice caveat; unknown evidence is never filled with the requested id (U-011, C-025, X-016, C-023).
4. Stop on an unserved, substituted or unknown answer, never an alias rescue, no automatic switch to another route (C-022, X-005, C-002).
5. The judge-only first pilot of four configurations (C0 plus three swaps), the Decide readiness gate and the cap of two replacements (C-008, A-015, U-010, U-013, C-009).
6. Caller-override inventory before each 916 batch and the 50-agent inventory with an explicit outcome for each (U-009, A-010, C-028, X-008; FR-031 to FR-035).
7. Reflect's alias-only launch contract kept separate, and "a process is not a subagent" with the restricted reviewer profile (C-034, U-014, U-015, C-001).
8. Only `sonnet` and `haiku` remapped in route (b), never `opus` (C-003, X-009).
9. The 915 and 916 split with the canary wholly in 916 and Decide outside both (C-032, X-014).
10. Correct run arithmetic: 12 attempts, 360 calls conditional on the 30-call assumption, 364 with smoke (C-009, X-010).

### Strengths to Incorporate from Non-Base Variants

From V3 (QA lens):
1. An `Accept:` line on every requirement, one rule per FR, continuous numbering; split V2's FR-019 and FR-023 (S-002, S-003; Round 2 advocate 2 conceded the split).
2. The id edge-case table (U-018): collision suffix `-2`, `[1m]` never in frontmatter, lowercased `Qwen3.8-max`, an id outside every tier, native id, Opus id, empty or quoted value, `inherit` (C-011, C-014; adopted by advocate 2 in Round 2).
3. The test inventory with names, plus the all-eleven-tests impact table (S-005, U-019, C-017), reusing the `shim` fixture and `StandInGateway` (`tests/unit/test_ccsession_tiers.py`), labelled as proposals, not coverage.
4. The outside-ccsession gate (U-017, C-031, A-013) in V2's wording: keep portable alias or inherit behavior until the owner approves a narrower environment, and each migrated agent states its outside behavior (FR-060). Still an unresolved point; the merge should present both sides.
5. FR-052 (adopt a route only after a named-id pass) with the pilot ids, not `claude-gw-glm-5.3`, in route tests (U-022, C-006, A-001).
6. The frontmatter-only tier-text rule and the eight-digit `DATED_ID` check (C-012, C-014); the Opus set as a labelled legacy baseline, not an approval (X-013).
7. Effort handling: EFFORT_REJECTED as a row reason and one named constant for the reject phrase (U-020, C-027); the merge must also say how route (d) sets effort (INV-005).
8. The 30-run plan guard and the three-model recompute to 18 runs (U-023, C-009).
9. The plain-words glossary (S-001), the consolidated UNVERIFIED list (S-007) and the "Done when" lines (S-009).
10. NO_ACCESS as a discovery reason, with one crosswalk from discovery classes to service classes (U-021, S-006).
11. The proxy `REQUEST` log line kept as a separate later issue (U-024, X-003).
12. The maintained list computed with `assign_aliases` from `review-tiers.default.json`, with the runtime check from the live picker list (X-002, C-010, INV-014).

From V1 (architect lens), only the parts Round 2 kept:
1. The cheap-first mechanism test order with the stop gate (S-005) and the one-line route (a) recheck that records `claude --version` (C-004).
2. One code home for `E-TIER-UNAVAILABLE`: a single tested function with a fixed message and exit code, delivered as V2's shared dispatch check, not as three CLI verbs (A-020, C-020).
3. The `route` field in the run record (kept by advocates 2 and 3 in Round 2).
4. The N8 mutation test: fixtures with a dated id, an unlisted named id and an Opus default must each fail (U-003).
5. Never-Opus computed from resolved tier membership, including `claude-gw-tier1a` and the `opus` alias (C-015, A-018); the `eval_only` flag was dropped with the catalog.
6. Evidence marks PROVEN, CITED, UNVERIFIED, each tied to a test or an owner question (S-007).
7. The "Not built yet" list (S-008) and the union of owner decisions D1 to D7, including the note that reflect's `_DEFAULT_MODEL = "opus"` is outside 916 (C-029).
8. The worked Sonnet 5.5 fallback: tier1b first, so gpt-6.1-sol then muse-wonder-full-1.0, with the live check left UNVERIFIED (U-006).
9. The stop rule "more than 1 INVALID run means fix access or parks before expanding" and the park-wait rule (U-008, X-011).
10. Steps 1 to 3 touch no agent, command or skill file, with one revert per step (U-007).
Not taken from V1 because Round 2 dropped them: the model catalog file, the role map file, the resolver CLI verbs, Option R, the default-panel cell, the production warning mode, the timestamp-slice fallback, the fourth `fable` slot and the "2 percent" claim.

### Corrections the merge must make to the base

These come from Round 2 and from `AD/rounds/invariant-resolution.md`; they feed Step 4 (the refactor plan).
1. Replace FR-018's unconditional stop on listing absence with LISTED versus SERVED: listing is discovery only, and a hidden entry is not unavailability (C-021, X-004).
2. Add a negative write test for the restricted reviewer profile; the flag only removes two arguments (C-001).
3. INV-001: wait until the proxy health reply shows `active` = 0 before reading the log size; a missing log file is size 0; a call with no `served model=` line after the settle is UNKNOWN, never SUBSTITUTED. Add rotation-aware capture (A-006, C-024).
4. INV-014: the maintained list is `src/superclaude/cli/review/data/review-tiers.default.json`; say that tier membership by model name is not in `ccsession-models.json` and that Ember's real tier is an owner and Coder question, UNVERIFIED.
5. INV-026: call the four-model pilot STAGE ONE, state that 13 models are not reached, and give the expansion rule (smoke call at real effort; GLM-5.3, Grok 4.7 and text-only cases first; Opus only as an explicit owner-named cell).
6. INV-027: 916 batches wait for owner decision D4 or ship with a served-model check; until then migrated agents keep alias behavior where failover must not change the model.
7. Add a test of the child's effective base URL (A-003) and a code path for `E-TIER-UNAVAILABLE` (A-020).
8. State how a human or skill invokes the shared function through the existing command boundary (RC item T1), and cover the brief's starting issues that V2 omits: IronClaude 384, 488, 516 (RC item 1b-i, only 4 of 7 cited).
9. Replace "where appropriate" in FR-025 with a concrete rule, and add cross-references and a table of contents (Clarity and Structure gaps).


