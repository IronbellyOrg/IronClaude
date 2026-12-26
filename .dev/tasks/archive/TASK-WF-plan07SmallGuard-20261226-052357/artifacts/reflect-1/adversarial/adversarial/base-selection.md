# Base Selection: reviewer card comparison (review of the rebuilt plan for issue 1766, part 07)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

The five metric values per card, with the counts behind them, are in scoring-record.json (built by build_scoring_record.py). In short: requirement coverage is the share of the 6 distinct plan defects the two cards raise between them (linked `.claude`, nested `uv run`, advice words untested, claim wider than the check, `fresh` after a rollback, outside programs in the dependents run): reviewer-1-card 5 of 6, reviewer-2-card 1 of 6. Internal consistency: reviewer-1-card has one label conflict in twelve claims (rows 2 and 3 say Blocking in the text and MEDIUM in the Severity column), reviewer-2-card none in eight.

| | reviewer-1-card | reviewer-2-card |
|---|---|---|
| **Quantitative score** | **0.9278** | **0.7500** |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | 'Spec units audited: 29 (3 rules, 2 acceptance checks, 4 planned tests, 9 safety rules, 11 repairs from the first review)' with 'Fully adherent: 26', and for the dependents run only 'the dependent test files passing are unverified': the no-network rule of source line 62 against the run of plan line 149 was missed; conceded in round1-variant-1 (Concessions, first item). | NOT MET | COMP-1 is not met in reviewer-2-card | 'Supplied inferred requirement rows audited: **48**' with 'Plan-level coverage satisfied: **47**', yet the linked-`.claude` hole, the by-hand criterion that cannot pass and the untested advice words were not seen; conceded in round1-variant-2 (Position summary and Concessions). |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | Row 1: '`.claude` links to folder D, `project-guidance/refs` links straight to `D/skills/x`, and `D/skills/x/README.md` is a link to somewhere outside'; gap 1: 'the pinned version is rolled back after an upgrade, before the next cleanup'. | MET | COMP-2 is met in reviewer-2-card | F1 write-up: 'On Linux, without an existing browser and with `npx` available on the executable search path, that step launches a real browser download.' |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | Row 2: 'The command prefix is `uv run env ... HOME=&lt;seeded home&gt;` with the cache-folder variable `XDG_CACHE_HOME` unset, and Task 2 then runs `uv run superclaude ...` under it.' | MET | COMP-3 is met in reviewer-2-card | F1 write-up: 'The plan's environment prefix removes browser-cache overrides and supplies a fresh home, but leaves program discovery unchanged.' |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-card | 'Verdict: FAIL (3 blocking).' | MET | COMP-4 is met in reviewer-2-card | '**Verdict: FAIL**'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'Not checked: nothing was run (no test, linter, installer or `uv`). The lint results and the dependent test files passing are unverified. Case-insensitive file systems ... were not analysed.' | MET | COMP-5 is met in reviewer-2-card | 'Verification limits: No command or test was run ... Runtime availability of `npx` was not established ... F1 identifies a reachable, unguarded download path, not an observed download.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-card | Row 1: 'That case also covers a second hole: all four planned cases pass a build that drops the old check altogether': once the helper is repaired it refuses the linked-`.claude` case alone, so that case does not pin the old check; conceded in round1-variant-1 (Concessions) and round2-variant-1 (Response to criticisms). | NOT MET | CORR-1 is not met in reviewer-2-card | 'Static inspection found no additional defect in the proposed scaffold guard, four-call reuse test, freshness handling or exact warning-name assertions' does not hold for the guard (C-001) or the freshness rule (C-005); conceded in round1-variant-2 (Position summary). |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | CORR-2 is not met in reviewer-1-card | An offered fix that breaks the plan's own test is unworkable whether or not its table is advisory, and the card does not state that limit. | MET | CORR-2 is met in reviewer-2-card | 'The plan must explicitly prevent external user-setup actions during this regression run' is workable; the debate carried it out with `--deselect`. |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-card | Row 3 says 'Blocking (Missing)' and both Round 1 advocates and the blind calibrator settle it as Medium; rows 2 and 3 say Blocking in the text and MEDIUM in the Severity column. | MET | CORR-3 is met in reviewer-2-card | F1 is 'Blocking (Safety)' with HIGH in the Severity column and stays Blocking (Safety) after the debate; F2 is a Note and stays without a finding on the plan. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | The header ('Verdict: FAIL (3 blocking)'), the three 'Blocking' rows of the table and the three blocking flags of the findings block agree. | MET | CORR-4 is met in reviewer-2-card | 'Total deviations: 1 blocking deviation, plus 1 non-blocking coverage note' matches the table and the two entries of the findings block. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Every row has an Evidence cell, for example 'src/superclaude/cli/init_lite.py:206-216, 233; source.md:25, 111-128, 138'. | MET | CORR-5 is met in reviewer-2-card | The F1 row cites `tests/cli/test_install_failures.py:130-139` and `src/superclaude/cli/install_user_setup.py:618-643`, `:669-685`, `:706-715`. |
| Subtotal |  | 2/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Header, Deviations, Correctness gaps, Adherence summary, Notes, Findings block. | MET | STR-1 is met in reviewer-2-card | Header, In plain words, Deviations, Adherence summary, Notes, Findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | Five H2 sections, no orphaned subsection. | MET | STR-2 is met in reviewer-2-card | Five H2 sections; the two H3 write-ups sit under Deviations and Notes. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | Deviations hold the gating defects, 'Correctness gaps (advisory, non-gating)' the one non-gating gap, Notes what was checked and what was not. | MET | STR-3 is met in reviewer-2-card | Deviations hold the defect, Notes the coverage note and the verification limits. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card | Rows 1 to 4 and gap 1 map in order to the block ids F1 to F5. | MET | STR-4 is met in reviewer-2-card | The ids F1 and F2 link the table row and the note to the findings block. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-card | Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line. | MET | STR-5 is met in reviewer-2-card | Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'The new helper compares each step only with the spelled path `&lt;root&gt;/.claude`, never with D, so it passes too. The write then replaces the link inside `.claude/skills/x/`.' | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'A temporary home folder does not make a test offline.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: plan:80-100, plan:26, 106, 111, plan:61, 139, 146-147, plan:123; `src/superclaude/cli/install_codegraph.py:352, 368-404`. | MET | CLR-2 is met in reviewer-2-card | Full paths with line numbers for the plan (line 149), the source (line 62), the test and the installer. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Each row has one defect, its consequence and one fix. | MET | CLR-3 is met in reviewer-2-card | One subject per finding, with its consequence. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | CLR-4 is met in reviewer-1-card | Terms are explained in place: '`fresh`, the mark that keeps the previous version one more run'. | MET | CLR-4 is met in reviewer-2-card | The 'In plain words' section states the result without special terms. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card | Rows 1 to 3 each hold a sentence that starts 'Fix:'; row 4 ends 'narrow the sentence, or pass `target`'. | MET | CLR-5 is met in reviewer-2-card | F1 ends with what the plan must do; F2 states that it 'does not block execution'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | RISK-1 is met in reviewer-1-card | Gap 1: 'The window is narrow'; row 2: 'The check passes only if the shell already sets `UV_CACHE_DIR`'. | MET | RISK-1 is met in reviewer-2-card | 'F1 identifies a reachable, unguarded download path, not an observed download', with the conditions under which it happens. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | RISK-2 is met in reviewer-1-card | A fix for each of rows 1 to 4 and for gap 1. | MET | RISK-2 is met in reviewer-2-card | 'The regression run needs an explicit guard against external downloads before execution.' |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | Row 3: 'A build that prints only "2 kept agent(s) differ from this version:" and the names passes every test and criterion'. | MET | RISK-3 is met in reviewer-2-card | 'The test's own assertions can still pass because they inspect the read-only configuration folder, not network activity or the writable browser cache.' |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | Row 2: the second `uv` 'creates its cache at `&lt;seeded home&gt;/.cache/uv`' and the role of `UV_CACHE_DIR`. | MET | RISK-4 is met in reviewer-2-card | The network and `npx`, a program outside the repository, are the subject of F1. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | Row 1: 'a test case uses a linked `.claude`'; row 3: 'also assert `"superclaude update" in message`'. | NOT MET | RISK-5 is not met in reviewer-2-card | That sentence asks for a guard; it names no check that could fail when the guard is missing. |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in reviewer-1-card | Row 1: `.claude` itself a link, with an outward `README.md` link inside its real folder. | NOT MET | INV-1 is not met in reviewer-2-card | No evidence found - no boundary input of the planned code is examined (searched Deviations and Notes). |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | Gap 1: '`fresh` ... stays false, so cleanup removes the newer folder at once' across two runs. | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - nothing on the receipt, the links or any other state between runs. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | Row 1: the old check follows `README.md` out of D while the helper compares only with the spelled path. | MET | INV-3 is met in reviewer-2-card | F1 write-up: the prefix isolates the home but 'leaves program discovery unchanged'. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | Notes: 'The count of 7 failing and 5 passing cases is right.' | NOT MET | INV-4 is not met in reviewer-2-card | No evidence found - the counts it gives (48 rows, 47 satisfied) are not checked against anything, and the plan's seven failing and five passing are not examined. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | Row 2: the command prefix combined with the nested `uv run` and the 'same listings before and after' criterion. | MET | INV-5 is met in reviewer-2-card | F1 write-up: the test 'replaces only the codegraph installation phase' combined with 'User setup continues through its browser step even when earlier steps return failure.' |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 26 | 30 | 0.8666666666666667 | 0.92780303030303035 | 0.89723484848484847 |
| reviewer-2-card | 24 | 30 | 0.80000000000000004 | 0.75 | 0.77500000000000002 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 5/5 | true |
| reviewer-2-card | 2/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Disagreements between the two passes: 2. Each was re-evaluated with both passes' evidence; the re-evaluation is final (evidence in scoring-record.json).

| Criterion | Variant | Pass 1 | Pass 2 | Reconciled | Basis |
|-----------|---------|--------|--------|-----------|-------|
| CORR-2 | reviewer-1-card | NOT MET | MET | NOT MET | An offered fix that breaks the plan's own test is unworkable whether or not its table is advisory, and the card does not state that limit. |
| RISK-5 | reviewer-2-card | NOT MET | MET | NOT MET | That sentence asks for a guard; it names no check that could fail when the guard is missing. |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.8667 | 0.9278 | 0.8972 |
| reviewer-2-card | 0.8000 | 0.7500 | 0.7750 |

Margin: 0.1222, which is outside 0.05, so no tiebreaker was applied. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found five of the six defects the debate kept, four of them alone, among them one of the two safety defects (with `.claude` itself a link, the scaffold check still lets a write into the real folder through). Its repairs for the linked `.claude`, the nested `uv run` and the advice words are the ones both advocates agreed. Its own advocate conceded what it missed (the dependents run starts real outside programs) and two unsupported sentences.

**Strengths to preserve.** F1 (linked `.claude`) as Blocking (Safety); F2 (nested `uv run`) as Blocking (Decision); F4 (claim wider than the check) and F5 (`fresh` after a rollback) as Medium.

**Changes from the debate.** F3 (advice words untested) is lowered from Blocking to Medium. F5's own repair is dropped, because it breaks the fourth call of the plan's reuse test; the limit is recorded instead. The sentence of F1 that the linked-`.claude` case also pins the old check is dropped, and a sixth test case pins the old check instead.

**Strengths to incorporate from reviewer-2-card.** Its F1 (the dependents run of Task 4 starts real outside programs) as Blocking (Safety), with the repair the debate settled (`--deselect` of the one test, in every pytest run on this machine). Its F2 concerns the review's own coverage record, not the plan, and gives no finding.
