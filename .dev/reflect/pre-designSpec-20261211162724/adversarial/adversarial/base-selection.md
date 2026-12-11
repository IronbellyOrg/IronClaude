# Base Selection Report

Mode A, 2 variants, depth standard. Step 3 of the adversarial protocol (`scoring-protocol.md` A.1 to A.5; template `artifact-templates.md` Section 3).

Short names: V1 is `variant-1-original.md` (reviewer 1, persona analyzer, sonnet slot). V2 is `variant-2-original.md` (reviewer 2, persona qa, haiku slot). P is the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md`; S is the design `source.md` in the same folder. "V1:n" and "V2:n" are line numbers of the variant files. M-1 to M-10 are the merged findings of `adjudication.md`.

Adaptation note: the variants are review cards, not plans. The rubric criteria were read as they apply to a review card (for example "requirements of the source" are the defects the review must find, "mitigation" is a repair the card proposes). Every verdict below cites the card text or a checked file.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (analyzer) | V2 (qa) |
|--------|--------|---------------|---------|
| requirement_coverage | 0.30 | 0.350 (3.5 of 10, table RC) | 0.400 (4.0 of 10, table RC) |
| internal_consistency | 0.25 | 0.977 (1 contradiction in 43 claims) | 1.000 (0 contradictions in 39 claims) |
| specificity_ratio | 0.15 | 1.000 (36 concrete, 0 vague) | 0.906 (29 concrete, 3 vague) |
| dependency_completeness | 0.15 | 1.000 (9 of 9 internal references resolve) | 1.000 (14 of 14 resolve) |
| section_coverage | 0.15 | 0.400 (2 H2 of max 5) | 1.000 (5 H2 of max 5) |
| **quant_score** | | **0.709** | **0.806** |

Computation:

- V1: 0.350 x 0.30 + 0.977 x 0.25 + 1.000 x 0.15 + 1.000 x 0.15 + 0.400 x 0.15 = 0.105 + 0.244 + 0.150 + 0.150 + 0.060 = **0.709**
- V2: 0.400 x 0.30 + 1.000 x 0.25 + 0.906 x 0.15 + 1.000 x 0.15 + 1.000 x 0.15 = 0.120 + 0.250 + 0.136 + 0.150 + 0.150 = **0.806**

### RC: coverage of the ten adjudicated findings

Rule: 1 when the card states the defect of `adjudication.md` with the right cause; 0.5 when it states only part of it (the part is named); 0 when absent. A component counts as missing when the adjudicated defect names it and the card does not.

| Finding | V1 | V2 | Basis |
|---|---|---|---|
| M-1 plugin mirror (`make build-plugin` writes only `dist/`) | 1 | 0.5 | V1-F1 (V1:13-21) states the root cause (build script lines 16-17, never writes `plugins/`), the whole-tree compare and the later `PROVENANCE.md` edit. V2-F2 (V2:30) states only the `PROVENANCE.md` timing and assumes the build regenerates the copies ("without rebuilding that generated copy"): symptom right, cause wrong (diff X-001) |
| M-2 Tasks 8 and 9 whole-file runs before Task 10 | 0.5 | 0.5 | M-2 names three failing tests. V1-F2 (V1:23-27) names two (`test_settle_script_source_scan`, `NEVER_IN_A_SCRIPT`), not the template key-set test (INV-013). V2-F5 (V2:33) states the ordering and the Task 10 dependency on Task 9, names no test and not the template test |
| M-3 never-a-worker pin with no sentence in `SKILL.md` | 1 | 0 | V1-F3 (V1:29-34); V2 silent (diff C-003) |
| M-4 O9 pin through a backtick | 0 | 0.5 | V2-F4 (V2:32, V2:39) states the backtick mismatch and the literal substring checker; it does not state that the O9 row holds one phrase string, so the second "key phrase" can only be a limit (INV-012, part of M-4). V1 silent |
| M-5 new `gh pr view` line missing from `WRITE_VERB_CLASSIFICATION` | 0 | 0 | probe-only (INV-005) |
| M-6 gate 6 with no `dispatch=` | 1 | 0 | V1-F4 (V1:36-41) states DD-5, the gate table's "(or none)", P:49, `settle.sh:1142` and the Task 8 test gap. V2 silent |
| M-7 "no send ever targets a released terminal" | 0 | 1 | V2-F1 (V2:29). V1 silent |
| M-8 `make lint` absent from Task 13 | 0 | 0.5 | V2-F3 (V2:31) states `make lint`; not the CI `ruff format --check`, pre-commit ruff-format and shellcheck part (INV-008, part of M-8). V1 silent |
| M-9 repo-flag scans on new `gh pr view` / `gh issue view` wording | 0 | 0 | probe-only (INV-006) |
| M-10 re-check of 869 and 881 before the final push | 0 | 1 | V2-F6 (V2:34). V1 silent |
| **Total** | **3.5 / 10 = 0.350** | **4.0 / 10 = 0.400** | |

### IC: internal consistency

Scorable claims were counted as the falsifiable statements of the prose plus the six findings-block lines of each card (the block lines are counted because a grade in the block can contradict the prose).

- V1: 37 prose claims (opening counts and method, the coverage trace of V1:11 split into nine claims, F1 eight claims, F2 five, F3 five, F4 five, F5 one, F6 one) + 6 block lines = 43. Contradiction found: 1. V1:11 says the plan implements every design decision DD-1 to DD-13 and every gate 0 to 13 "faithfully"; V1:36-40 (F4) says the plan's gate 6 drops the gate table's "(or none)" (S:124 against P:49). Same subject, opposing claims. The block grades agree with the prose (3 blocking MAJOR, 1 non-blocking MAJOR, 2 MINOR). IC = 1 - 1/43 = 0.977.
- V2: 33 prose claims (verdict, counts, six rows with two to four claims each, four supporting checks, adherence summary, notes, recommended action) + 6 block lines = 39. Contradictions found: 0. Examined and not counted: the table labels F3 and F6 "MEDIUM" (V2:31, V2:34) while the verdict says "six blocking" (V2:9) and the block says `blocking: true` (V2:61, V2:64). The debate ruled this a label difference, not a contradiction (debate-transcript, X-003, scoring matrix: V2 60%; orchestrator reading after Round 2), because the label is information and the blocking flag is the grade. IC = 1.000.

### SR: specificity

Prose statements only (the block restates the prose). A statement is concrete when it holds a number, a file:line, a named test, verb or token; vague when it holds a vague indicator of the protocol list or its near forms ("potentially", "appropriately", "several"); a statement with neither is excluded.

- V1: 37 prose statements; 1 has neither ("I ran nothing", V1:7); 36 concrete; 0 vague (a search of V1 for the vague list finds no hit). SR = 36/36 = 1.000.
- V2: 33 prose statements; 1 has neither ("No command, test, Git operation or file modification was performed", V2:52); 29 concrete; 3 vague: V2:34 "approving the final push against potentially changed contract and lock-file rules", V2:47 "appropriately carried into Task 14", V2:48 "Several unmatched inferred rows are covered substantively". SR = 29/32 = 0.906.

### DC: internal references

External references (plan and design lines, repo files, REQ ids, the inferred coverage matrix and its `INF-060` row) are excluded, as the protocol says.

- V1: the opening counts at V1:7 point to F1 to F3 (blocking), F4 (non-blocking) and F5, F6 (notes): 3 references; block ids F1 to F6 point to prose F1 to F6: 6 references. 9 of 9 resolve. DC = 1.000.
- V2: the terms PLAN and SPEC defined at V2:22-23 and used throughout: 2; the supporting checks name F2, F4, F3, F6 and F5 (V2:38-40): 5; "the six plan defects" (V2:54): 1; block ids F1 to F6 point to the table rows: 6. 14 of 14 resolve. DC = 1.000.

### SC: section coverage

- V1 H2 headings: `## Analysis`, `## Findings block` = 2.
- V2 H2 headings: `## Analysis`, `## Deviations`, `## Adherence summary`, `## Notes`, `## Findings block` = 5 (the title is H1; `### Supporting checks` is H3).
- SC: V1 2/5 = 0.400; V2 5/5 = 1.000. This metric counts headings only; V1's two-section layout costs it 0.09 of quant score without any loss of findings.

## Qualitative Scoring (50% weight) — Additive Binary Rubric

Each cell is a Claim-Evidence-Verdict entry: the criterion is the claim, the evidence column cites the card (or the checked file), the verdict is MET (1) or NOT MET (0). Verdicts shown are the final verdicts after the two passes (see Position-Bias Mitigation).

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Covers all explicit requirements | NOT MET | Covers 3.5 of the 10 adjudicated defects (RC table); misses M-4, M-5, M-7 to M-10 | NOT MET | Covers 4.0 of 10 (RC table); misses M-3, M-5, M-6, M-9 |
| Addresses edge cases / failures | MET | V1:40 "A TASK line without `dispatch=` could pass gate 6"; V1:21 "even a working mirror step would go stale" | MET | V2:32 the literal pin fails through one backtick; V2:39 "It does not remove Markdown backticks" |
| Includes dependencies / prerequisites | MET | V1:24-25 Task 2 adds the verb, the tests change only in Task 10 "which comes after Tasks 8 and 9"; V1:27 Task 1's check is fine because no verb exists yet | MET | V2:33 "Task 10 also depends on Task 9, so following the stated dependencies prevents reaching the compatibility update" |
| Defines success / completion criteria | NOT MET | No verdict word and no statement of what must hold for the plan to pass; only F3 names a passing condition (V1:34). Searched V1:7, V1:11, V1:43-45 | MET | V2:9 "Verdict: FAIL — six blocking plan defects"; V2:54 "Correct the six plan defects before execution" |
| Specifies out-of-scope items | MET | V1:7 "I ran nothing"; V1:11 the vocabulary pin and the mapping sentence are checked and excluded; V1:27 "Task 1's matching claim (line 41) is fine" | MET | V2:47 the REQ-1209005 deferral "is not itself a defect"; V2:48 "I did not report those as missing work"; V2:52 "Runtime behaviour and the live checks remain unverified" |
| **Subtotal** | **3/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| No factual errors / hallucinated claims | MET | Every cited fact of F1 to F6 was re-checked by the orchestrator (adjudication.md line 5) and by both advocates; build script lines 16-17 and 76-77 confirm F1 (invariant-probe INV-001). The overstated "faithfully" (V1:11) is scored under criterion 4, not here | NOT MET | V2:30 rests on a false premise: the build regenerates the plugin copies. `make build-plugin` writes only `dist/plugins/superclaude` (adjudication M-1; V2's advocate conceded in Round 1) |
| Technical approaches feasible | MET | The one repair V1 proposes is feasible and is the one adjudicated: "Task 10 narrows the pin" (V1:34; adjudication M-3 repair) | NOT MET | V2's implied repair for F2 (rebuild after the `PROVENANCE.md` edit, V2:30) cannot work, because the build never writes `plugins/` (debate Round 1, V1 strength 1) |
| Terminology consistent | MET | One vocabulary throughout: blocking / not blocking / minor in prose, MAJOR / MINOR and the blocking flag in the block, all matching (diff S-004, V1 won 65%) | NOT MET | Three severity vocabularies for the same rows (HIGH / MEDIUM, "Blocking (Decision)" / "Blocking (Missing)", MAJOR) and the category "Drift" on every table row against `unpassable-check` / `missing-requirement` in the block (V2:29-34 against V2:59-64; diff S-004) |
| No internal contradictions | NOT MET | IC found one: V1:11 "implements them faithfully" against V1:36-40 (gate 6 drops "(or none)") | MET | IC 1.000; X-003 ruled a label difference |
| Claims supported by evidence | MET | Every finding carries file:line evidence (V1:14-41) and block citations (V1:50-55) | MET | Every row carries an Evidence cell with PLAN or SPEC lines (V2:29-34) and supporting checks with test lines (V2:38-39) |
| **Subtotal** | **4/5** | | **2/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Logical section ordering | MET | Summary (V1:7), coverage trace (V1:11), findings from blocking to minor (V1:13-45), block (V1:47) | MET | Verdict (V2:9), scope, analysis, deviations, supporting checks, adherence, notes, block |
| Consistent hierarchy depth | MET | Two H2 sections, findings as bold paragraphs with bullets, no orphan subsections | MET | H1 title, five H2, one H3 under `## Deviations`; no orphans |
| Clear separation of concerns | NOT MET | Coverage tracing and all six findings share one `## Analysis` section (V1:9-45) | MET | Separate `## Deviations`, `### Supporting checks`, `## Adherence summary`, `## Notes` |
| Navigation aids | NOT MET | No table of contents and no cross-reference between findings in the prose; searched V1:7-45 | MET | Defined short names PLAN and SPEC (V2:22-23); supporting checks cross-refer to F2, F4, F3, F6, F5 (V2:38-40) |
| Follows artifact conventions | MET | Persona header, analysis, `## Findings block` with valid findings-v2 lines (V1:1-56). Lapse noted: F2 gives a test file `role: spec` (V1:51) | MET | Persona header, analysis, `## Findings block` with valid findings-v2 lines (V2:1-65). Lapse noted: the post-execution "Drift" taxonomy is applied to an unexecuted plan (V2:29-34, V2:46) |
| **Subtotal** | **3/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Unambiguous language | MET | No vague-list hit in V1 (SR search) | NOT MET | V2:34 "potentially changed", V2:47 "appropriately carried", V2:48 "Several unmatched inferred rows"; label and grade disagree for F3 and F6 |
| Concrete rather than abstract | MET | Named tests, line numbers and tokens in every finding (V1:14-41) | MET | Named lines and test lines in every row (V2:29-34, V2:38-40) |
| Each section has a clear purpose | MET | Analysis = coverage trace and findings; Findings block = machine record | MET | Each heading states its content (Deviations, Supporting checks, Adherence summary, Notes) |
| Acronyms / terms defined on first use | NOT MET | DD-1 to DD-13, OI-10, `PROVENANCE.md`, REQ ids used undefined (V1:11, V1:44, V1:50) | NOT MET | PLAN and SPEC are defined, but O9, OI-1, INF-060 and REQ ids are used undefined (V2:29, V2:32, V2:59) |
| Actionable next steps | NOT MET | Only F3 names a way out (V1:34); no overall next step; searched V1:7, V1:43-45 | MET | V2:54 "Recommended action: Correct the six plan defects before execution, especially the incompatible test pin and the dependency ordering" |
| **Subtotal** | **3/5** | | **3/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| 3+ risks with probability and impact | NOT MET | Impact is given by grade; no probability anywhere; searched V1:13-45 | NOT MET | Severity column gives impact (V2:27); no probability anywhere |
| Mitigation for each risk | NOT MET | One of six findings has a repair (F3, V1:34) | NOT MET | No per-finding repair; one generic recommended action (V2:54) |
| Failure modes and recovery | NOT MET | Failure modes are stated (which check fails and why, V1:19, V1:26, V1:34, V1:40); no recovery procedure | NOT MET | Failure modes stated (V2:30, V2:32, V2:33); no recovery procedure |
| External dependencies and their failure | MET | V1:39 Orca's `DISPATCH_STATE` empty means no `dispatch=` printed (`settle.sh:1142`); V1:16 the build script's input and output | MET | V2:34 neighbouring issues 869 and 881 may change the contract and lock-file rules before the push |
| Monitoring / validation mechanism | MET | V1:41 "Task 8's tests cover only `dispatched` and `failed`", naming the missing detection test | MET | V2:31 `make lint`; V2:34 the pre-push recheck; V2:40 the three-file run after every edit group (S:333) |
| **Subtotal** | **2/5** | | **2/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence |
|-----------|----|----------|----|----------|
| Collection boundaries (empty, single, max) | MET | V1:38-40 the empty case: a TASK line with no `dispatch=` value; V1:17 the whole tree against the two copied files | NOT MET | V2:30 and V2:38 note that the test compares every file, but no empty, single or maximum case is examined |
| State interactions across components | MET | V1:24-25 the verb added to `settle.sh` meets the ban lists of the test file; V1:39 `DISPATCH_STATE` flows into gate 6 | MET | V2:30 the `PROVENANCE.md` edit against the plugin copy; V2:33 Task 2's verb against Task 10's bans |
| Guard condition gaps | MET | V1:36-41 gate 6 has no rule for a missing value before an irreversible release | MET | V2:29 no guard that a send never targets a released terminal (S:329) |
| Count divergence | MET | V1:11 the sentence split keeps the 13-token pin; V1:20 four design lines repeat the error | NOT MET | No count or range analysis; searched V2:16-54 |
| Interaction effects of combined features | MET | V1:21 Task 13's later edit leaves the copy stale even with a working mirror; V1:24-26 Task 2 combined with Tasks 8 to 10 | MET | V2:32 Task 6's copied text combined with Task 12's pin |
| **Subtotal** | **5/5** | | **3/5** | |

### Qualitative Summary

| Dimension | V1 | V2 |
|-----------|----|----|
| Completeness | 3/5 | 4/5 |
| Correctness | 4/5 | 2/5 |
| Structure | 3/5 | 5/5 |
| Clarity | 3/5 | 3/5 |
| Risk Coverage | 2/5 | 2/5 |
| Invariant & Edge Case | 5/5 | 3/5 |
| **qual_score** | **20/30 = 0.667** | **19/30 = 0.633** |

### Edge Case Floor Check

| Variant | Invariant & Edge Case score | Floor (at least 1/5) | Eligible as base |
|---|---|---|---|
| V1 | 5/5 | met | yes |
| V2 | 3/5 | met | yes |

Neither card found the probe's HIGH items INV-005 and INV-013; the floor is met on what each card does contain.

## Position-Bias Mitigation

Pass 1 read the cards in input order (V1, then V2) and applied all 30 criteria to each. Pass 2 read them in reverse order (V2, then V1) and applied all 30 again. 56 of 60 verdict pairs agreed. The four that disagreed were re-evaluated with both passes' evidence side by side:

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final | Re-evaluation |
|-----------|---------|--------|--------|-----------|-------|---------------|
| Completeness 5, out-of-scope items | V1 | MET | NOT MET | DISAGREE | MET | Pass 2 read V2's explicit "live checks remain unverified" first and judged V1's "I ran nothing" thin. V1 also names checked items it excludes (V1:11, V1:27), which is an explicit statement of what is not claimed. MET |
| Correctness 1, no factual errors | V1 | MET | NOT MET | DISAGREE | MET | Pass 2 counted "implements them faithfully" (V1:11) as a factual error. The plan's P:49 matches DD-5's own wording (S:54) and drops only the table's "(or none)" (S:124), so the sentence is an overstatement against the card's own F4, scored once under Correctness 4 and IC. No cited fact of V1 is false. MET |
| Structure 5, conventions | V2 | MET | NOT MET | DISAGREE | MET | Pass 2 weighed the post-execution "Drift" taxonomy on an unexecuted plan. The required parts of a reviewer card (header, analysis, findings-v2 block with valid lines) are all present; the taxonomy column is an extra. MET, lapse recorded |
| Edge case 1, collection boundaries | V2 | NOT MET | MET | DISAGREE | NOT MET | Pass 2 read "compares every file in the skill" (V2:38) as a maximum-size case. It is a statement of the check's scope, not an empty, single or maximum boundary examined against the plan. NOT MET |

Disagreements re-evaluated: 4
Final verdicts changed from pass 1: 0

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (sonnet: analyzer) | 0.709 x 0.50 = 0.355 | 0.667 x 0.50 = 0.333 | **0.688** | 9 of 20 diff points won (45%); 9 of 16 decided points (56%) |
| V2 (haiku: qa) | 0.806 x 0.50 = 0.403 | 0.633 x 0.50 = 0.317 | **0.720** | 7 of 20 diff points won (35%); 7 of 16 decided points (44%) |

**Margin**: 0.032 (3.2 points; 4.4% of V2's score), below the 5% threshold
**Tiebreaker applied**: Yes, level 1 (debate performance)

Tiebreaker count from the scoring matrix of `debate-transcript.md`:

- V1 won S-004, C-001, C-002, C-003, C-004, C-009, C-010, X-001, X-002 (9).
- V2 won S-002, S-003, C-005, C-006, C-007, C-008, X-003 (7).
- Both or shared: S-001, A-001, A-002, A-003 (4).

The difference (45% against 35%, or 56% against 44% of decided points) is more than 5%, so level 1 decides and levels 2 and 3 are not needed. For the record, level 2 (Correctness criteria) would also pick V1 (4/5 against 2/5).

## Selected Base: Variant 1 (sonnet: analyzer, reviewer 1 card)

### Selection Rationale

V2 scores higher before the tiebreaker (0.720 against 0.688), mostly through section count (SC 1.000 against 0.400) and structure (5/5 against 3/5). The margin is inside 5%, so the protocol selects on debate performance, and V1 won 9 diff points against V2's 7. The diff points V1 won are the high-severity ones: the root cause of the plugin defect (C-001 and X-001 at 95%), the named failing tests (C-002 at 85%), the missing `SKILL.md` sentence (C-003 at 90%) and the gate 6 gap (C-004, X-002). V1 is also the more correct card (Correctness 4/5 against 2/5): V2's plugin finding rests on a false premise that V2's advocate conceded, and its implied repair would fail. A merged card built on V1 starts from correct causes and consistent grades; V2's four unique findings are additive and do not need V1's text changed.

Honest weaknesses of the selected base: V1 misses M-4 (a blocking defect V2 found), M-7, M-8 and M-10; it has no verdict line, no overall next step, and only two sections; its "faithfully" sentence (V1:11) must be narrowed; one citation labels a test file `role: spec`.

### Strengths to Preserve from Base

1. V1-F1's root cause of M-1: the build script reads `plugins/superclaude` and writes `dist/plugins/superclaude` only (V1:16), the whole-tree compare (V1:17) and the later `PROVENANCE.md` edit (V1:21).
2. V1-F2's two named failing tests with lines (V1:24), the basis of M-2.
3. V1-F3, the never-a-worker pin with no sentence in `SKILL.md` (V1:29-34), the basis of M-3.
4. V1-F4's gate 6 evidence chain: DD-5 (S:54), the gate table (S:124), P:49, `settle.sh:1142`, Task 8's test gap (V1:36-41), the basis of M-6.
5. V1-F5 and V1-F6 as Notes N-1 and N-2 (V1:43-45).
6. V1's single grading vocabulary in prose and block.

### Strengths to Incorporate from Non-Base Variants

1. From V2, row F4 and supporting check 2 (V2:32, V2:39): the O9 backtick pin, M-4 (blocking).
2. From V2, row F1 (V2:29): the "no send ever targets a released terminal" requirement, M-7.
3. From V2, row F3 (V2:31): `make lint` absent from Task 13, M-8.
4. From V2, row F6 (V2:34): the re-check of 869 and 881 before the final push, M-10.
5. From V2, row F5 (V2:33): the dependency "Task 10 depends on Task 9" (P:158), added to M-2.
6. From V2, form: a verdict line (V2:9), short names defined before use (V2:20-23), separate sections for findings and notes, and a scope statement that the runtime checks remain unverified (V2:52).
7. From the adjudication and the invariant probe (neither card): M-5 (INV-005), M-9 (INV-006), the third failing test of M-2 (INV-013), the widening of M-8 (INV-008), the limit form of M-4 (INV-012), the repair scope of M-1 (INV-003, INV-014), and Notes N-3 to N-7.
