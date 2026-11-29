# Base Selection Report

Variants: Variant 1 = reviewer-1 card (analyzer; requested alias class sonnet), Variant 2 = reviewer-2 card (qa; requested alias class haiku), Variant 3 = reviewer-3 card (refactorer; requested alias class opus). Alias classes are requests; no served backend is claimed.

## Quantitative Scoring (50% weight)

Computed by `scoring/quant.py` (rules in its docstring), run twice with identical output (`scoring/quant-scores.md`). No LLM judgment in this layer.

| Metric | Weight | Variant 1 (reviewer-1, analyzer) | Variant 2 (reviewer-2, qa) | Variant 3 (reviewer-3, refactorer) |
|--------|--------|-------------------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.2273 (5/22 INF rows) | 1.0000 (22/22) | 0.2727 (6/22) |
| internal_consistency | 0.25 | 0.9000 (1 - 2/20; X-008, X-009) | 1.0000 (1 - 0/13) | 0.9565 (1 - 1/23; X-010) |
| specificity_ratio | 0.15 | 1.0000 (20 concrete / 0 vague) | 1.0000 (13/0) | 1.0000 (23/0) |
| dependency_completeness | 0.15 | 1.0000 (1/1) | 1.0000 (1/1) | 1.0000 (1/1) |
| section_coverage | 0.15 | 0.7500 (3/4 H2) | 1.0000 (4/4 H2) | 0.7500 (3/4 H2) |
| **quant_score** | | **0.7057** | **1.0000** | **0.7334** |

Requirement list: the 22 quote-pinned inferred rows INF-001..INF-022 of `coverage.md` (source.md has no formal requirement IDs; protocol section/topic fallback). Known limitation, recorded before base selection and not adjusted afterwards: Variant 2's RC of 1.0 comes from its stated audit range "INF001-020" plus "source line24" (`variant-2-original.md:19`), which the metric credits mechanically; it does not prove substantive coverage. Substance is weighed in the qualitative layer (Variant 2 Completeness C1 is NOT MET there). Sensitivity check: if Variant 2's RC is lowered to the next-highest card's value (0.2727), its quant score is 0.7818 and its combined score 0.7742, still the highest (margin 0.038 < 0.05, so the tiebreaker would apply; level 1, debate points won as a single-variant winner in the Round 2 matrix, is V2 11 against V1 6, so Variant 2 stays the base).

## Qualitative Scoring (50% weight) — Additive Binary Rubric

30 binary criteria x 3 variants, Claim-Evidence-Verdict, two independent evaluators in opposite orders (Pass 1: V1, V2, V3, `scoring/qual-pass-1.md`; Pass 2: V3, V2, V1, `scoring/qual-pass-2.md`), disagreements settled by an independent re-evaluator (`scoring/qual-reeval.md`). Tables generated mechanically by `scoring/qual_tables.py` (`scoring/qual-final-tables.md`); "(P1=P2)" = both passes agreed, "(re-eval)" = final verdict from the re-evaluation. Evidence cells are cut at 200 characters; the full CEV row is at the pointer. Two cells (T5 for V1 and V2) are restored by hand from `qual-pass-1.md:58-59` because the generator split them on a quoted table pipe.

### Completeness (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| C1 Covers all explicit requirements | NOT MET (P1=P2) | V1:24 "Seven assigned INF rows audited; four adherent, three mapped to nonblocking concerns." The source has 22 units (`.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/cov… [full: qual-pass-1.md C1/V1] | NOT MET (P1=P2) | V2:19 "22 units audited: INF001-020 plus model availability and no-allowed-tier question from source line24." No story row is audited; STORY:38 ("the D6 exception and its allow-list line in the polic… [full: qual-pass-1.md C1/V2] | NOT MET (P1=P2) | V3:24 "Eleven assigned INF rows plus three cross-slice concerns inspected." SRC:24's no-allowed-tier question and the SRC:16 / SRC:21 rows are not audited. [full: qual-pass-1.md C1/V3] |
| C2 Addresses edge cases and failure scenarios | MET (P1=P2) | V1:15 "Task3 check fails if scratch remains."; V1:18 "Choosing picker.show alone rejects pilot Terra." [full: qual-pass-1.md C2/V1] | MET (P1=P2) | V2:15 "Probe omits gateway acceptance for a model in no allowed tier ... Executor can pass planned checks without answering a named probe question or explaining inability to verify it." [full: qual-pass-1.md C2/V2] | MET (P1=P2) | V3:16 "project .claude/agents extras break verify-sync because sync-dev only copies ... Existing project directory absent at review time, discovery risk noted."; V3:18 "Wrong source can reject pilot … [full: qual-pass-1.md C2/V3] |
| C3 Includes dependencies and prerequisites | MET (P1=P2) | V1:16 "#916/#917 consume route from PR."; V1:17 "Original [] is valid start-only evidence; story imposes start-only gate." [full: qual-pass-1.md C3/V1] | MET (P1=P2) | V2:24 "B001 not upheld: shared-file gate returned [] before planning; story50 says lead checked start permission. Completed prerequisite need not become a task."; V2:25 "PR publication remains govern… [full: qual-pass-1.md C3/V2] | MET (P1=P2) | V3:17 "future916 migration can convert exceptions without failing"; V3:20 "Packaged-tier hash occurs in key and both encoded resolutions." [full: qual-pass-1.md C3/V3] |
| C4 Defines success/completion criteria | MET (P1=P2) | V1:19 "must not require path existence; record assumption in PR." V1:15 names the missing step ("explicit artifact copy and removal from active folder before sync") and its check ("Task3 check fails … [full: qual-pass-1.md C4/V1] | MET (P1=P2) | V2:29 "Add the no-allowed-tier gateway question to probe and coverage matrix, requiring observed result or explicit evidence-backed inability to verify, without lifting headless hold." [full: qual-pass-1.md C4/V2] | MET (re-eval) | V3:20 "Update all instances of same hash, not just key; planned tests catch mismatch."; V3:17 "no named policy test line; future916 migration can convert exceptions without failing. Story572 expects … [full: qual-pass-1.md C4/V3, qual-reeval.md] |
| C5 Specifies what is explicitly out of scope | MET (P1=P2) | V1:28 "Dynamic discovery and actual Agent schema not live-verified by reviewer." [full: qual-pass-1.md C5/V1] | MET (P1=P2) | V2:19 "No runtime/gateway/pilot success credited." [full: qual-pass-1.md C5/V2] | MET (P1=P2) | V3:28 "Nested project-agent discovery unverified ... Full-suite headless-launch behavior and global/source mirror identity not checked." [full: qual-pass-1.md C5/V3] |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| K1 No factual errors or hallucinated claims | MET (re-eval) | V1:18 "picker.show lacks Terra; one_million_context has it; Ember in review data only."; V1:19 "framework spec has campaign `slots/<env>.yaml`, not src."; V1:15 "sync-dev copies without pruning" [full: qual-pass-1.md K1/V1, qual-reeval.md] | MET (P1=P2) | V2:15 cites "source.md:24 assigns question to probe; plan:21 preserves forwarding, :29-34 cover other questions, :55-59 cover availability but not this case". Checked: SRC:24 reads "whether the gatew… [full: qual-pass-1.md K1/V2] | NOT MET (P1=P2) | V3:15 "Reserved cli/eval/slots is contradicted by framework design, which places framework code under cli/lab and campaign data slots/<env>.yaml", citing SPEC 194-206, 590, 621. SPEC:194 gives only a… [full: qual-pass-1.md K1/V3] |
| K2 Technical approaches feasible with stated constraints | MET (P1=P2) | V1:15 "explicit artifact copy and removal from active folder before sync"; V1:19 "must not require path existence; record assumption in PR"; V1:28 "No source mutation." Neither correction needs headl… [full: qual-pass-1.md K2/V1] | MET (P1=P2) | V2:29 "requiring observed result or explicit evidence-backed inability to verify, without lifting headless hold." [full: qual-pass-1.md K2/V2] | MET (P1=P2) | V3:17 "no named policy test line"; V3:16 "Scratch location and cleanup not specified"; V3:20 "Update all instances of same hash, not just key". [full: qual-pass-1.md K2/V3] |
| K3 Terminology consistent and accurate | NOT MET (P1=P2) | V1:16-19 "MEDIUM; minor Medium", V1:20 "LOW; minor Note" ("minor Medium" is not a grade). V1:16 is categorized "Drift" while the same cell says "so not missing publication task". The calibrator noted… [full: qual-pass-1.md K3/V1] | MET (P1=P2) | V2:15 "Drift" ... "MEDIUM; Blocking (Missing)"; V2:24-25 "not upheld" used for both rejected candidates. Under the grading rules the label is information, not the grade (`.dev/tasks/to-do/TASK-WF-iss… [full: qual-pass-1.md K3/V2] | NOT MET (P1=P2) | V3:19 "MEDIUM; minor Medium", V3:20 "LOW; minor Note", while the header uses "one Medium, one Note" (V3:9). The calibrator noted "muddled minor labels" (`.dev/tasks/to-do/TASK-WF-issueSummary-2026112… [full: qual-pass-1.md K3/V3] |
| K4 No internal contradictions | NOT MET (P1=P2) | V1:24 corrects a header statement ("Reviewer header said three Medium") that V1:9 does not contain. V1:17 asserts a gap ("No repeated shared-file gate before later Task3 edit") while the same cell sa… [full: qual-pass-1.md K4/V1] | MET (P1=P2) | V2:9 "**Total deviations:** 1" = one row at V2:15; V2:19 "21 substantively covered; one missing"; V2:8 "**Verdict:** FAIL" rests on the one Blocking row. [full: qual-pass-1.md K4/V2] | NOT MET (P1=P2) | V3:15 "Reserved cli/eval/slots is contradicted by framework design" graded "HIGH; Blocking (Decision)", against V3:28 "F1 depends on current draft eval design; it must be checked against actual campa… [full: qual-pass-1.md K4/V3] |
| K5 Claims supported by evidence or rationale | MET (P1=P2) | V1:15 "Makefile:218-226,109-130,351-352; plan29,55,60; project CLAUDE never-stage rule"; V1:18 "ccsession-models.json129-161; review-tiers5-13; models361-378". [full: qual-pass-1.md K5/V1] | MET (P1=P2) | V2:15 "source.md:24 assigns question to probe; plan:21 preserves forwarding, :29-34 cover other questions, :55-59 cover availability but not this case." [full: qual-pass-1.md K5/V2] | MET (P1=P2) | V3:17 "story38,31; source19; plan20; src/superclaude/agents/auggie-reviewer.md6, eval-suite-author.md6; src/superclaude/skills/sc-bare-review/SKILL.md5"; V3:20 "test_review_panel_reflect_profile77,89… [full: qual-pass-1.md K5/V3] |
| **Subtotal** | **3/5** | | **5/5** | | **2/5** | |

### Structure (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| T1 Logical section ordering | MET (P1=P2) | V1:1-9 header, V1:11 "## Deviations", V1:22 "## Adherence summary", V1:26 "## Notes". [full: qual-pass-1.md T1/V1] | MET (P1=P2) | V2:11 "## Deviations", V2:17 "## Adherence summary", V2:21 "## Notes", V2:27 "## Required correction". [full: qual-pass-1.md T1/V2] | MET (P1=P2) | V3:11 "## Deviations", V3:22 "## Adherence summary", V3:26 "## Notes". [full: qual-pass-1.md T1/V3] |
| T2 Consistent hierarchy depth | MET (P1=P2) | V1:1 "# Reflect Reviewer — Deviation Findings"; H2 at V1:11, V1:22, V1:26; no H3. [full: qual-pass-1.md T2/V1] | MET (P1=P2) | V2:1 H1; H2 at V2:11, V2:17, V2:21, V2:27; no H3. [full: qual-pass-1.md T2/V2] | MET (P1=P2) | V3:1 H1; H2 at V3:11, V3:22, V3:26; no H3. [full: qual-pass-1.md T2/V3] |
| T3 Clear separation of concerns | MET (P1=P2) | V1:13 table holds the findings; V1:24 "Seven assigned INF rows audited"; V1:28 "Dynamic discovery and actual Agent schema not live-verified by reviewer." [full: qual-pass-1.md T3/V1] | MET (P1=P2) | V2:29 under "## Required correction"; V2:19 coverage; V2:23-25 dispositions of rejected candidates. [full: qual-pass-1.md T3/V2] | MET (P1=P2) | V3:13 table; V3:24 "Eleven assigned INF rows plus three cross-slice concerns inspected"; V3:28 caveats. [full: qual-pass-1.md T3/V3] |
| T4 Navigation aids present | MET (P1=P2) | V1:24 "F1 is broken check independent of INF row." [full: qual-pass-1.md T4/V1] | MET (P1=P2) | V2:23 "No-allowed-tier question produces F1." [full: qual-pass-1.md T4/V2] | MET (P1=P2) | V3:28 "F1 depends on current draft eval design". [full: qual-pass-1.md T4/V3] |
| T5 Follows conventions of the artifact type | MET (P1=P2) | V1:3-9 persona, model class, grounding root, diff scope, timestamp, verdict, total; V1:13 deviations table header with ID, Category, Location, What diverged and consequence, Evidence, Label and grade. [full: qual-pass-1.md:58] | MET (P1=P2) | V2:3-9 header; V2:13 table header with ID, Category, Location, What diverged, Evidence, Label and grade; consequence in V2:15 "Executor can pass planned checks without answering a named probe question". [full: qual-pass-1.md:59] | NOT MET (re-eval) | V3:24 "Eleven assigned INF rows plus three cross-slice concerns inspected. Most pilot/failover/scope requirements covered" [full: qual-pass-1.md T5/V3, qual-reeval.md] |
| **Subtotal** | **5/5** | | **5/5** | | **4/5** | |

### Clarity (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| L1 Unambiguous language | MET (P1=P2) | V1:15 "Task3 check fails if scratch remains."; V1:20 "comment will become stale". Searched V1:1-28 for hedges: none. [full: qual-pass-1.md L1/V1] | MET (P1=P2) | V2:29 "Add the no-allowed-tier gateway question to probe and coverage matrix, requiring observed result ...". "can pass" (V2:15) states a definite capability of the plan, not a hedge. [full: qual-pass-1.md L1/V2] | NOT MET (P1=P2) | V3:15 "Rule could fail future lab slot maps"; V3:16 "Global agents should not be used as scratch." The debate classed the "could fail" consequence SPECULATIVE (`transcripts/round2-advocate-3.md:9`). [full: qual-pass-1.md L1/V3] |
| L2 Concrete rather than abstract | MET (P1=P2) | V1:15 "explicit artifact copy and removal from active folder before sync"; V1:18 "picker.show lacks Terra; one_million_context has it". [full: qual-pass-1.md L2/V1] | MET (P1=P2) | V2:15 "source.md:24 assigns question to probe; plan:21 preserves forwarding, :29-34 cover other questions, :55-59 cover availability but not this case." [full: qual-pass-1.md L2/V2] | MET (P1=P2) | V3:18 "picker.show excludes Terra and includes image models; display_overrides includes stale IDs"; V3:20 "Update all instances of same hash, not just key". [full: qual-pass-1.md L2/V3] |
| L3 Each section has a clear purpose | MET (P1=P2) | V1:24 opens "Seven assigned INF rows audited"; V1:28 opens with the B001/B002 disposition and lists verification limits. [full: qual-pass-1.md L3/V1] | MET (P1=P2) | V2:27 "## Required correction"; V2:19 "22 units audited ..."; V2:23-25 one bullet per disposition. [full: qual-pass-1.md L3/V2] | MET (P1=P2) | V3:24 "Eleven assigned INF rows plus three cross-slice concerns inspected."; V3:28 lists checks made and not made. [full: qual-pass-1.md L3/V3] |
| L4 Acronyms and domain terms defined | NOT MET (P1=P2) | No evidence found: searched V1:1-28. "INF rows" (V1:24), "B001 and B002" (V1:28), "UC1" (V1:3) and "picker.show" (V1:18) are never defined. [full: qual-pass-1.md L4/V1] | NOT MET (P1=P2) | No evidence found: searched V2:1-29. "INF001-020" (V2:19), "B001"/"B002" (V2:24-25) and "UC1" (V2:3) are never defined. [full: qual-pass-1.md L4/V2] | NOT MET (P1=P2) | No evidence found: searched V3:1-28. "INF011" (V3:24), "D6" (V3:17), "Tier0" (V3:19) and "t1-card13" (V3:16) are never defined. [full: qual-pass-1.md L4/V3] |
| L5 Actionable next steps identified | MET (P1=P2) | V1:19 "must not require path existence; record assumption in PR"; V1:15 "explicit artifact copy and removal from active folder before sync". [full: qual-pass-1.md L5/V1] | MET (P1=P2) | V2:29 "Add the no-allowed-tier gateway question to probe and coverage matrix ...". [full: qual-pass-1.md L5/V2] | MET (P1=P2) | V3:20 "Update all instances of same hash, not just key". [full: qual-pass-1.md L5/V3] |
| **Subtotal** | **4/5** | | **4/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| R1 At least 3 risks with probability and impact | NOT MET (P1=P2) | No evidence found: searched V1:13-20 (table), V1:24, V1:28. Labels only, e.g. V1:15 "HIGH; Blocking (Decision)". [full: qual-pass-1.md R1/V1] | NOT MET (P1=P2) | No evidence found: searched V2:13-15, V2:19, V2:23-25, V2:29. V2:15 "MEDIUM; Blocking (Missing)" is the only rated item. [full: qual-pass-1.md R1/V2] | NOT MET (P1=P2) | No evidence found: searched V3:13-20, V3:24, V3:28. Labels only, e.g. V3:15 "HIGH; Blocking (Decision)". [full: qual-pass-1.md R1/V3] |
| R2 Mitigation for each identified risk | NOT MET (P1=P2) | V1:18 (F4) ends at "Choosing picker.show alone rejects pilot Terra." with no fix; V1:17 (F3) and V1:16 (F2) state no mitigation. Only F1 (V1:15) and F5 (V1:19) imply or state one. [full: qual-pass-1.md R2/V1] | MET (P1=P2) | V2:15 (the one risk) and V2:29 "Add the no-allowed-tier gateway question to probe and coverage matrix, requiring observed result or explicit evidence-backed inability to verify". [full: qual-pass-1.md R2/V2] | NOT MET (P1=P2) | V3:15 (F1), V3:18 (F4) and V3:19 (F5) state consequences but no fix; only V3:20 (F6) states one. [full: qual-pass-1.md R2/V3] |
| R3 Failure modes and recovery procedures | MET (P1=P2) | V1:15 "Task3 check fails if scratch remains" with the missing recovery step "explicit artifact copy and removal from active folder before sync". [full: qual-pass-1.md R3/V1] | MET (P1=P2) | V2:15 "Executor can pass planned checks without answering a named probe question or explaining inability to verify it."; V2:29 "requiring observed result or explicit evidence-backed inability to veri… [full: qual-pass-1.md R3/V2] | MET (P1=P2) | V3:20 "Packaged-tier hash occurs in key and both encoded resolutions. Update all instances of same hash, not just key; planned tests catch mismatch."; V3:16 "project .claude/agents extras break verif… [full: qual-pass-1.md R3/V3] |
| R4 External dependencies and failure scenarios | MET (re-eval) | V1:19 "Reserved shipped eval-slots path is new assumption; framework spec has campaign `slots/<env>.yaml`, not src. Harmless reserve but must not require path existence; record assumption in PR." [full: qual-pass-1.md R4/V1, qual-reeval.md] | MET (P1=P2) | V2:15 "Probe omits gateway acceptance for a model in no allowed tier. Reading local forwarding is not downstream acceptance." [full: qual-pass-1.md R4/V2] | MET (P1=P2) | V3:17 "future916 migration can convert exceptions without failing"; V3:15 "Rule could fail future lab slot maps". [full: qual-pass-1.md R4/V3] |
| R5 Monitoring or validation mechanism | MET (P1=P2) | V1:15 "Task3 check fails if scratch remains" (the PLAN:60 `make verify-sync` run), evidence "Makefile:218-226 ... 351-352". [full: qual-pass-1.md R5/V1] | MET (P1=P2) | V2:29 "requiring observed result or explicit evidence-backed inability to verify". [full: qual-pass-1.md R5/V2] | MET (P1=P2) | V3:20 "planned tests catch mismatch". [full: qual-pass-1.md R5/V3] |
| **Subtotal** | **3/5** | | **4/5** | | **3/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| E1 Boundary conditions for collections | MET (P1=P2) | V1:18 "Maintained-ID data union/order unspecified. picker.show lacks Terra; one_million_context has it; Ember in review data only.", citing "models361-378" (order-dependent suffixing, confirmed at `s… [full: qual-pass-1.md E1/V1] | NOT MET (P1=P2) | No evidence found: searched V2:15 (F1), V2:19, V2:23-25, V2:29. [full: qual-pass-1.md E1/V2] | MET (re-eval) | V3:16 "Existing project directory absent at review time, discovery risk noted." [full: qual-pass-1.md E1/V3, qual-reeval.md] |
| E2 State variable interactions across component boundaries | MET (P1=P2) | V1:15 "Scratch project definitions must be discoverable under .claude/agents, but verify-sync rejects definitions absent from src; sync-dev copies without pruning." Checked: `Makefile:126-130` copies… [full: qual-pass-1.md E2/V1] | NOT MET (re-eval) | V2:15 "Probe omits gateway acceptance for a model in no allowed tier. Reading local forwarding is not downstream acceptance." No state variable named: searched V2:15, V2:19, V2:23-25, V2:29. [full: qual-pass-1.md E2/V2, qual-reeval.md] | MET (P1=P2) | V3:16 "project .claude/agents extras break verify-sync because sync-dev only copies, leaving no-src files"; V3:28 "Data note edit changes tier hash". [full: qual-pass-1.md E2/V3] |
| E3 Guard condition gaps | MET (P1=P2) | V1:18 "Maintained-ID data union/order unspecified ... Choosing picker.show alone rejects pilot Terra."; V1:20 "Existing issue workers have Write/Bash jobs; harmless probe prompt unspecified." [full: qual-pass-1.md E3/V1] | MET (P1=P2) | V2:15 "Executor can pass planned checks without answering a named probe question or explaining inability to verify it." [full: qual-pass-1.md E3/V2] | MET (P1=P2) | V3:17 "no named policy test line; future916 migration can convert exceptions without failing." [full: qual-pass-1.md E3/V3] |
| E4 Count divergence scenarios | NOT MET (P1=P2) | No evidence found in the plan audit: searched V1:15-20, V1:24, V1:28. V1:24 "Reviewer header said three Medium but table has four" concerns the card itself. [full: qual-pass-1.md E4/V1] | NOT MET (P1=P2) | No evidence found: searched V2:15, V2:19, V2:23-25, V2:29. [full: qual-pass-1.md E4/V2] | MET (P1=P2) | V3:20 "Packaged-tier hash occurs in key and both encoded resolutions. Update all instances of same hash, not just key". PLAN:55 says "update only that hash"; Grep finds 3 `tiers_sha256` occurrences i… [full: qual-pass-1.md E4/V3] |
| E5 Interaction effects when features combine | MET (P1=P2) | V1:15 "Task3 check fails if scratch remains."; V1:20 "tests/skills/test_implement_launch_alias.py27-35 says ALIASES lacks fable, comment will become stale." [full: qual-pass-1.md E5/V1] | NOT MET (P1=P2) | No evidence found: searched V2:15, V2:19, V2:23-25, V2:29. V2:23 "Agent-call portion overlaps INF002" is an audit-unit overlap, not a plan interaction. [full: qual-pass-1.md E5/V2] | MET (P1=P2) | V3:19 "Adding fable ... permits premium Tier0 frontmatter and broadens reflect alias-default guard." Checked: `tests/skills/test_model_alias_policy.py:24` (ALIASES) and `:180` (reflect guard uses ALI… [full: qual-pass-1.md E5/V3] |
| **Subtotal** | **4/5** | | **1/5** | | **5/5** | |

### Qualitative Summary

| Dimension | Variant 1 | Variant 2 | Variant 3 |
|-----------|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 | 4/5 |
| Correctness | 3/5 | 5/5 | 2/5 |
| Structure | 5/5 | 5/5 | 4/5 |
| Clarity | 4/5 | 4/5 | 3/5 |
| Risk Coverage | 3/5 | 4/5 | 3/5 |
| Invariant & Edge Case Coverage | 4/5 | 1/5 | 5/5 |
| **qual_score** | **23/30 = 0.7667** | **23/30 = 0.7667** | **21/30 = 0.7000** |

Source: `scoring/position-bias.md` (computed by `scoring/compare_passes.py`, run twice, identical).

### Edge Case Floor Check

| Variant | Invariant & Edge Case score | Floor (>= 1/5) |
|---------|-----------------------------|----------------|
| Variant 1 | 4/5 | eligible |
| Variant 2 | 1/5 | eligible (at the floor; only E3 MET) |
| Variant 3 | 5/5 | eligible |

Floor not suspended (no variant at 0/5).

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| C4 Defines success/completion criteria | V3 | MET | NOT MET | DISAGREE | MET (re-eval: F6 states fix and check; F3 names the missing line and test) |
| K1 No factual errors | V1 | NOT MET | MET | DISAGREE | MET (re-eval: every cited fact checks out; "harmless" is a severity judgment the debate regraded, not a factual claim) |
| T5 Follows artifact conventions | V3 | MET | NOT MET | DISAGREE | NOT MET (re-eval: no "Fully adherent: N" count, `~/.claude/agents/reflect-reviewer.md:89-93`) |
| R4 External dependencies and failure scenarios | V1 | MET | NOT MET | DISAGREE | MET (re-eval: V1:19 names the eval-framework design and the existence-check failure) |
| E1 Collection boundaries | V3 | MET | NOT MET | DISAGREE | MET (re-eval: V3:16 names the empty/absent project agents folder; re-evaluator's own reading, neither pass cited V3:16 for E1) |
| E2 State interactions across components | V2 | NOT MET | MET | DISAGREE | NOT MET (re-eval: two hops for one request, no shared state variable named) |

Disagreements re-evaluated: 6 of 90 criterion-variant pairs. Final verdicts that differ from both passes: 0. The E1/V3 final verdict rests on a line neither pass cited for that criterion; it is recorded as the re-evaluator's reading (`scoring/qual-reeval.md`).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate points won (single-variant winner, Round 2 matrix) |
|---------|---------------|--------------|-----------------|-------------------|
| Variant 1 (reviewer-1, analyzer) | 0.3528 | 0.3833 | **0.7362** | 6 (C-001, C-002, C-010, X-001, X-002, X-010) |
| Variant 2 (reviewer-2, qa) | 0.5000 | 0.3833 | **0.8833** | 11 (S-003, S-004, S-005, S-007, S-009, C-004, C-006, C-007, X-005, X-006, X-009) |
| Variant 3 (reviewer-3, refactorer) | 0.3667 | 0.3500 | **0.7167** | 7 (S-001, C-003, C-005, C-008, C-009, X-004, X-007) |

**Margin**: 14.71% (0.8833 - 0.7362), above the 5% threshold.
**Tiebreaker applied**: No. (Under the RC sensitivity check in the quantitative section the margin would fall to 3.8%, and tiebreaker level 1, debate points won, would still select Variant 2.)

## Selected Base: Variant 2 (reviewer-2, qa)

### Selection Rationale

Variant 2 has the highest combined score (0.8833), eligible under the edge-case floor, with a 14.71% margin and no tiebreaker. Its lead rests on three things: the quantitative layer (full section coverage, no intra-card contradiction, and an RC credit that is partly mechanical, see the limitation above), Correctness 5/5 (its one finding is factually grounded: `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/source.md:24` against plan `:21`, `:29-34`, `:55-59`), and the structure all three advocates chose as the merged card's template (Round 2 S-003, S-004, S-005, S-007, S-009 won by V2 3/3, 3/3, 3/3, 3/3, 2/3; `scoring/convergence-round2.md`). Its weaknesses are large and must be compensated in the merge: it carries one finding only, its "21 substantively covered" claim hides C-001, C-003 and C-005 (conceded, `transcripts/round2-advocate-2.md:18-21`), and its Invariant & Edge Case score is at the floor (1/5). Choosing it as base does NOT mean its verdict basis is the merged basis: the merged verdict is determined by the debate (Round 2: blocking set C-001, C-003, C-004, C-005, all 3/3), not by base selection.

### Strengths to Preserve from Base

1. The Required correction section with a checkable success condition (`variant-2-original.md:27-29`; S-003, 3/3), extended to every upheld finding.
2. Full repository-relative citations in Location and Evidence (`variant-2-original.md:15`; S-004, S-005, 3/3).
3. A header count that matches the table (`variant-2-original.md:9`; S-006, X-008).
4. An explicit audit-unit list that names `source.md:24` (`variant-2-original.md:19`; S-007, 3/3), extended to the story's cross-issue rows (`.dev/iterations/iteration-3/stories/915.md:29-42`) and to conflicts between plan steps; its "21 substantively covered" count is NOT carried (conceded).
5. One bullet per disposition in Notes (`variant-2-original.md:23-25`; S-009).
6. Finding C-004 (V2 F1), Blocking (Missing), 3/3, with its correction reworded per the invariant resolution round (INV-002, INV-004, INV-019).
7. The rejections of candidates B-001 and B-002 (C-006, C-007: Not-a-defect, 3/3).

### Strengths to Incorporate from Non-Base Variants

1. From Variant 1, F1 (C-001, Blocking-Decision, 3/3): the scratch-agent lifecycle against `make verify-sync`, with V1's remedy (copy to `./artifacts/`, remove from `.claude/agents/` before sync); deduplicated with Variant 3 F2 (lead rule 7), adding V3's discovery risk, the no-global-scratch warning and V3's plan line 55 location (INV-017).
2. From Variant 1, F4 (C-002, Medium, 3/3): the unspecified maintained-ID source and order, with Variant 3 F4's hazard detail and the single boundary agreed in the resolution round (INV-010).
3. From Variant 1, F5's remedy for C-003 (state the reserve as unverified; no existence check; no replacement location), keeping the entry (INV-012), recorded through plan docs and staged artifacts (INV-015).
4. From Variant 1, F6 first clause (C-010, Note, 3/3) and second clause (stale comment, folded under C-008).
5. From Variant 1 and Variant 3: a consequence column (S-002, V1+V3, 3/3).
6. From Variant 3, F1 on its corrected basis (C-003, Blocking-Decision, 3/3): the plan's stated reason for the reserve is unsupported because the check the story names was not run; V3's "contradicted by cli/lab" and "could fail future lab slot maps" claims are rejected.
7. From Variant 3, F3 (C-005, Blocking-Missing, 3/3), D6 only: the named exact-value exception line for `auggie-reviewer` and `eval-suite-author` (INV-013, INV-020); the D7 `sc-bare-review` part is dropped.
8. From Variant 3, F5 (C-008, Medium, 3/3): adding `fable` widens the frontmatter and reflect-default guards with no source or story line.
9. From Variant 3, F6 (C-009, Note, 3/3): the packaged-tier hash occurs three times.
10. From Variant 3: a header grade breakdown (S-001, 3/3).
