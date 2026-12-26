# Base Selection: reviewer card comparison (plan review for issue 1766, part 07)

Judge: the orchestrating session. Pass 1 scored reviewer-1-card then reviewer-2-card; pass 2 scored them in reverse order.

## Quantitative Scoring (50% weight)

| Metric (weight) | reviewer-1-card | reviewer-2-card | How it was computed |
|---|---|---|---|
| Requirement coverage (0.30) | 0.7778 | 0.3333 | Share of the 9 distinct plan defects the two cards raise between them (scaffold check hole, reuse test, note names, report file, fresh flag, by-hand home, line numbers, per-test home, criterion of plan line 52): 7 and 3 |
| Internal consistency (0.25) | 0.9375 | 0.9000 | Each card says Blocking in the text and MEDIUM in the Severity column: one label conflict in about sixteen claims in reviewer-1-card, one in about ten in reviewer-2-card |
| Specificity ratio (0.15) | 1.0000 | 1.0000 | Concrete number references against vague words, counted by build_scoring_record.py |
| Dependency completeness (0.15) | 1.0000 | 1.0000 | No unresolved internal reference in either card |
| Section coverage (0.15) | 0.8000 | 1.0000 | H2 sections: 4 and 5 |
| **Quantitative score** | **0.8877** | **0.7750** | |

## Qualitative Scoring (50% weight): additive binary rubric

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in reviewer-1-card | 'Spec units audited: 18 (3 rules, 2 acceptance checks, 4 tests, 9 safety rules)' with 'Fully adherent: 14' and no finding on test homes: the per-test home rule of source line 61 and the criterion of plan line 52 were missed; conceded in round1-variant-1 (Concessions, items 1 and 3). | NOT MET | COMP-1 is not met in reviewer-2-card | A pass over the rows that counts 28 as 'Fully covered in substance' while four required behaviours have no working check does not cover the source; conceded in round1-variant-2 (Concessions, items 1 and 2). |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | Finding 1: 'Link inside `.claude/`' and 'Linked skills folder'; finding 5: an upgrade that stops 'between renaming the new folder into place and the final receipt write'. | NOT MET | COMP-2 is not met in reviewer-2-card | No evidence found - no link layout, interrupted run or other edge case is examined (searched Deviations and Notes). |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | Finding 2: 'no other listed test reaches this path'; finding 3: 'plan:49 ("Nothing else in the file changes") must allow this'. | MET | COMP-3 is met in reviewer-2-card | F3: 'The plan also forbids other test changes'; F1: 'satisfies both the before-import requirement and the required folder location'. |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in reviewer-1-card | 'Verdict: FAIL (4 blocking, 1 medium, 2 notes)'. | MET | COMP-4 is met in reviewer-2-card | 'Verdict: **FAIL**, with three blocking findings.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | 'Not checked: nothing was run, so the pass and fail predictions come from reading the code. I did not look up open pull requests (plan:24).' | MET | COMP-5 is met in reviewer-2-card | 'Nothing was edited or executed. Runtime results and external issue or pull-request status were not independently checked.' |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-card | Finding 4: 'the review rule names a missing "no output written" check as blocking': no such wording exists; finding 5's scenario is wider than the code allows (install_codegraph.py:273-278 returns early). Both conceded in round1-variant-1 (Concessions, items 4 and 6). | NOT MET | CORR-1 is not met in reviewer-2-card | 'The scaffold checks, verified-copy reuse, broken-copy download guard, missing notes, and changelog work otherwise have explicit delivery instructions' does not hold for findings C-001 to C-005; conceded in round1-variant-2 (Concessions, item 2). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card | The card states that limit itself ('The parent check does not catch this. Either handle it, or say in the plan and changelog that it is not covered'), so no fix it offers is unworkable or presented as more than it is. | MET | CORR-2 is met in reviewer-2-card | Each correction is workable: 'Use the seeded home specified by the source'; 'distinguish permitted reads of shipped resources from prohibited access to real user data' is the reworded plan line 52 both sides agreed. |
| CORR-3 | Terminology used consistently and accurately throughout | NOT MET | CORR-3 is not met in reviewer-1-card | Rows 2, 3 and 4 say 'Blocking (Decision)' in the text and MEDIUM in the Severity column; finding 5 is graded Medium although plan line 86 states the behaviour (raised to blocking by both Round 2 advocates). | NOT MET | CORR-3 is not met in reviewer-2-card | Rows F1 to F3 say 'Blocking' in the text and MEDIUM in the Severity column; F1 and F2 are filed 'Blocking (Missing)' and both were settled as Medium (conceded, round1-variant-2 Concessions, items 3 to 5). |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | The header ('4 blocking, 1 medium, 2 notes'), the table text and the blocking flags of the findings block name the same four blocking findings. | MET | CORR-4 is met in reviewer-2-card | The opening table ('three blocking findings'), 'Total deviations: 3' and the three blocking flags of the findings block agree. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Every row has an Evidence cell, for example '`init_lite.py:206` follows the whole path; `init_lite.py:233` replaces the last entry itself'. | MET | CORR-5 is met in reviewer-2-card | Every row cites full paths with line numbers, for example `tests/cli/test_install_keep.py:309-311` and `src/superclaude/cli/install_agents.py:31-39`. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Header, Deviations with one numbered write-up per finding, Adherence summary, Notes, Findings block. | MET | STR-1 is met in reviewer-2-card | Opening table, header, In plain words, Deviations, Adherence summary, Notes, Findings block. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | Four H2 sections, no orphaned subsection. | MET | STR-2 is met in reviewer-2-card | Five H2 sections, no orphaned subsection. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | Deviations hold the defects and their fixes; Notes hold what was checked and what was not. | MET | STR-3 is met in reviewer-2-card | Deviations hold the defects with their corrections; Notes hold the method and the recommendation. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card | The write-ups are numbered like the table rows (1 to 5) and the block ids F1 to F7 follow the same order. | MET | STR-4 is met in reviewer-2-card | The ids F1 to F3 link the table rows to the findings block. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-card | Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line. | MET | STR-5 is met in reviewer-2-card | Header block, deviation table, adherence summary, fenced findings-v2 block and a self-report line. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in reviewer-1-card | Direct wording: 'The check asks where the full target path ends up after following every link. The write does not follow the last link; it replaces that directory entry.' | MET | CLR-1 is met in reviewer-2-card | Direct wording: 'The first task cannot meet its acceptance criterion that no test reads outside its temporary folder.' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete references: plan:64, plan:42, plan:110, plan:86; `install_codegraph.py:343, 375-380`; `tests/cli/test_install_keep.py:432-434`. | MET | CLR-2 is met in reviewer-2-card | Concrete references: plan lines 22, 34-49, 52 and 69; `source.md:61`, `source.md:69-74`. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Each numbered write-up has one defect, its consequence and one fix. | MET | CLR-3 is met in reviewer-2-card | Each row has one subject, one consequence and one correction. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | CLR-4 is met in reviewer-1-card | Terms are explained in place: 'the receipt, the installer's record'; '`fresh` is the flag that keeps the previous version for one more run'. | MET | CLR-4 is met in reviewer-2-card | The 'In plain words' section states the result without special terms. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in reviewer-1-card | Each of the five write-ups ends with a line that starts 'Fix:'. | MET | CLR-5 is met in reviewer-2-card | Every row ends with a correction, for example 'Use the seeded home specified by the source.' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-card | No evidence found - a severity per row, no likelihood for any risk (finding 5 says only 'possibly while a session still uses it'). | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - no likelihood for any risk. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | RISK-2 is met in reviewer-1-card | A 'Fix:' line for each of findings 1 to 5. | MET | RISK-2 is met in reviewer-2-card | A correction for each of the three findings. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in reviewer-1-card | Finding 4: 'A build can keep today's order (report first) and refuse only inside the scaffold step. It passes every check while writing the report'. | MET | RISK-3 is met in reviewer-2-card | 'Risks: Following the plan would omit two required setup steps and leave one acceptance criterion impossible to satisfy.' |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | RISK-4 is not met in reviewer-1-card | No evidence found - nothing on the download or the network the codegraph installer depends on (searched Deviations and Notes). | NOT MET | RISK-4 is not met in reviewer-2-card | No evidence found - nothing on a program or service outside the repository (searched Deviations and Notes). |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | Finding 2: 'delete `current` and set `complete` to false, then assert both are restored'; finding 4: 'assert that `.dev/superclaude/context-audit.md` does not exist'. | MET | RISK-5 is met in reviewer-2-card | F3: 'Correct this acceptance criterion to distinguish permitted reads of shipped resources from prohibited access to real user data.' |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in reviewer-1-card | Finding 1: 'With `--force`, or without it if that link is broken, scaffold text replaces the entry inside `.claude/`'. | NOT MET | INV-1 is not met in reviewer-2-card | No evidence found - no boundary input is examined (searched Deviations). |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | Finding 5: 'The receipt then holds `complete=false, fresh=false`' and what the next run does with it. | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - nothing on the receipt, the links or any other state between runs. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | Finding 1: the check follows the last link while the write replaces it; finding 4: the refusal placed after the report write. | MET | INV-3 is met in reviewer-2-card | F3: the line between 'permitted reads of shipped resources' and 'prohibited access to real user data'. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | Finding 3: a build that 'lists every skipped file once one differs' against a list that must hold 'exactly the edited file'. | NOT MET | INV-4 is not met in reviewer-2-card | No evidence found - the counts it gives (30 rows, 28 covered) are not checked against anything. |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | Finding 2: the first install combined with the reuse test ('the `~/.codegraph/current` link already points at the version folder, and the receipt already says complete'). | MET | INV-5 is met in reviewer-2-card | F3: the criterion of plan line 52 combined with the required kept-file tests and 'The plan also forbids other test changes'. |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 25 | 30 | 0.83333333333333337 | 0.88770833333333332 | 0.8605208333333334 |
| reviewer-2-card | 21 | 30 | 0.69999999999999996 | 0.77500000000000002 | 0.73750000000000004 |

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
| CORR-2 | reviewer-1-card | MET | NOT MET | MET | The card states that limit itself ('The parent check does not catch this. Either handle it, or say in the plan and changelog that it is not covered'), so no fix it offers is unworkable or presented as more than it is. |
| COMP-1 | reviewer-2-card | MET | NOT MET | NOT MET | A pass over the rows that counts 28 as 'Fully covered in substance' while four required behaviours have no working check does not cover the source; conceded in round1-variant-2 (Concessions, items 1 and 2). |

## Combined Scoring

| Variant | Qualitative | Quantitative | Combined |
|---|---|---|---|
| reviewer-1-card | 0.8333 | 0.8877 | 0.8605 |
| reviewer-2-card | 0.7000 | 0.7750 | 0.7375 |

Margin: 0.1230, which is outside 0.05, so no tiebreaker was applied. The base is reviewer-1-card.

## Selected Base: Variant 1 (reviewer-1-card, persona analyzer)

**Selection rationale.** It found five of the six defects that are blocking after the debate, four of them alone, among them the one safety defect (the scaffold check can still let a write into `.claude/` through). Its fixes for the reuse test, the note names, the report file and the `fresh` flag are the repairs both Round 2 advocates agreed. Its own advocate conceded what it missed (the criterion of plan line 52, the per-test home) and one unsupported sentence.

**Strengths to preserve.** F1 (scaffold check hole) as Blocking (Safety); F2 (reuse test), F3 (note names) and F4 (report file) as Blocking (Decision); F7 (line numbers) as a Note.

**Changes from the debate.** F5 (the `fresh` flag) is raised from Medium to Blocking (Decision). The fix of F1 is replaced by the one-link-at-a-time helper of the second rebuttal. F6 (the by-hand home) is raised from a Note to Medium.

**Strengths to incorporate from reviewer-2-card.** Its F3 (the criterion of plan line 52 cannot pass) as Blocking (Decision); its F1 (per-test home) as Medium, lowered from Blocking; its F2 is the same defect as base F6 and is counted once.
