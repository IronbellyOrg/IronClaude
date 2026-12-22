# Base Selection: reflect reviewer-card comparison (second review of the issue 618 plan)

## Quantitative Scoring (50% weight)

Source requirements for the review (17): the 11 earlier blocking and Medium findings (B1 to B4 and M5 to M11 at spec:192-205) and the 6 Tier 1 candidate findings F1 to F6 of `t1-card.md`. Details are in `quant.json` next to this file.

| Metric | Weight | variant-1-original | variant-2-original |
|--------|--------|--------------------|--------------------|
| Requirement coverage (RC) | 0.30 | 0.9412 (16 of 17; F6, the placeholder-consumer risk, not raised) | 0.8824 (15 of 17; F3 and F4 not addressed) |
| Internal consistency (IC) | 0.25 | 1.0 (0 contradictions in about 45 claims) | 1.0 (0 contradictions in about 160 claims) |
| Specificity ratio (SR) | 0.15 | 1.0 (38 concrete, 0 vague) | 1.0 (130 concrete, 0 vague) |
| Dependency completeness (DC) | 0.15 | 1.0 (4 of 4 internal references resolve) | 1.0 (13 of 13 resolve) |
| Section coverage (SC) | 0.15 | 1.0 (3 of 3 H2 sections) | 1.0 (3 of 3 H2 sections) |
| quant_score | | 0.982353 | 0.964706 |

## Qualitative Scoring (50% weight): additive binary rubric

Both evaluation passes (pass 1 in input order, pass 2 in reverse order) are in `pass1.json` and `pass2.json`; the reconciled record is `scoring-record.json`. The single authoritative scoring block follows (generated and validated by `validate_scoring.py`; do not edit it).

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Variant 1 audits only the 11 earlier-finding revision requirements, not all explicit requirements of the source spec. | Adherence summary: 'Spec units audited: 11 mandatory revision requirements ... All 12 tasks were also read'; no coverage of the spec section 9 verification rows or REQ-618001 to 006. | MET | Variant 2 audits the spec broadly, including the verification table, earlier findings and acceptance criteria. | Adherence summary: 'Spec units audited: 55 ... 14 verification rows ... 11 earlier findings ... REQ-618001 to REQ-618006' plus a row-by-row spec-section-9 table. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Variant 1 examines failure scenarios of the plan's checks (missing uvx, symlink, CRLF). | Earlier findings 6 and 10 and Notes: 'The unspecified helper executables in the missing-`uvx` probe do not establish an impossible check'. | MET | Variant 2 covers many edge cases and failure scenarios. | Row 5 (random mktemp name containing Z), row 13 (PATH lacking bash), row 14 (line-number shift). |
| COMP-3 | Includes dependencies and prerequisites | MET | Variant 1 identifies a missing prerequisite in a task's dependency list. | Deviation 3: 'declares only the version-file task as a dependency, but its acceptance check also calls the launcher created by the launcher task' (plan:43-45, plan:164). | MET | Variant 2 identifies dependency and prerequisite gaps. | Row 3: 'Depends on: Task 1 ... launcher is created in Task 2'; Row 4: Task 5 and Task 6 'no link between them'. |
| COMP-4 | Defines success/completion criteria | NOT MET | Variant 1 gives a verdict but no completion criteria for resolving its findings. | No evidence found - searched sections: Deviations, Adherence summary, Earlier findings, Notes; only 'Verdict: FAIL' and counts. | MET | Variant 2 defines pass conditions for each spec check. | Table 'Can it pass where it sits?' mapping spec:142-155 to plan bullets, plus per-row 'Fix:'. |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Variant 1 does not state what its review excludes beyond a closing no-commands remark. | No evidence found - searched sections: header, Adherence summary, Notes; only 'No commands were run and no files were changed'. | MET | Variant 2 states what it did not file or verify. | 'REQ-618005 ... I filed no row' and 'Not verified: whether `make lint-architecture` passes today'. |
| Subtotal |  | 2/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | Variant 1's claims check against the plan and spec (plan:28, plan:59, spec:199, spec:213 verified); severity is arguable but no factual error found. | Deviation 1: 'The constraint says no task stages anything, but the launcher acceptance check explicitly requires the staging command for scripts/ruff.sh' - matches plan:28 and plan:59. | NOT MET | Variant 2 row 7 contains a verified factual error about .gitignore. | Row 7: 'root `artifacts/` folder, which `.gitignore` does not ignore' - but .gitignore line 86 has `*.log`, which ignores `./artifacts/t11-vg4-forms.log`. |
| CORR-2 | Technical approaches are feasible with stated constraints | NOT MET | Variant 1's one suggested approach is feasible. | Compared both passes: the only approach the report proposes is the clause 'needs an explicit scope that separates formatter changes from evidence files and generated copies' (row 2), which is not a concrete approach; rows 1 and 3 propose none; and the premise of row 2 (Task 11 cannot pass its own seven-path check) was shown not to hold under the executor's tracked-diff rule (advocates and calibrator agree: a wording ambiguity). No specific feasible technical approach is evidenced, so the criterion is NOT MET. | MET | Variant 2's proposed fixes are feasible. | Row 2 'locate the item by its `**VG-4**` text'; row 11 'archive of origin/integration into a fresh /tmp directory'. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Variant 1 uses its severity and category terms consistently. | Header 'Total deviations: 3 ... two blocking findings and one note' matches the table (two HIGH Blocking, one LOW Note). | MET | Variant 2 uses severity and category terms consistently. | 'Total deviations: 14 (2 Blocking, 9 Medium, 3 Note)' matches rows 1-2, 3-11, 12-14. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | Variant 1 has no internal contradiction in its counts or verdicts. | 'Fully resolved 10 / Partly resolved 1 / Open 0' equals the 11 listed earlier findings; only M5 is Partly resolved. | MET | Variant 2's counts are internally consistent. | 'Fully adherent: 41 ... Drift: 14' = 55 audited units. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Variant 1 backs each finding with file:line evidence and rationale. | Every table row has an Evidence column, e.g. 'plan:28, plan:59; spec:199, spec:213'. | MET | Variant 2 supports each row with citations and marks inference. | Row 6: 'plan:66; .pre-commit-config.yaml:119-123' with '[INFERRED: package entry point not read]'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Variant 1 orders sections logically. | Deviations table, then Adherence summary, Earlier findings, Notes. | MET | Variant 2 orders sections logically. | Deviations, Adherence summary with earlier findings and verification table, Notes. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Variant 1 keeps a consistent heading hierarchy. | Single level of '##' sections under the title; no orphaned subsections. | MET | Variant 2 keeps a consistent hierarchy. | Three '##' sections under the title. |
| STR-3 | Clear separation of concerns between sections | MET | Variant 1 separates findings, resolution status and non-defect notes. | Separate sections: '## Deviations', '## Adherence summary', '## Notes'. | MET | Variant 2 separates findings, coverage table and notes. | '## Deviations', '## Adherence summary', '## Notes'. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Variant 1 provides citation keys and cross-references. | 'Citation keys: plan / spec' and 'See finding 1.' in item 5. | MET | Variant 2 cross-references rows and plan/spec lines. | 'see row 8', 'Line-locator defect (row 2)'. |
| STR-5 | Follows conventions of the artifact type | MET | Variant 1 follows the reflect-reviewer deviation-report convention. | Header fields, deviation table with Category/Location/Severity and the four-category count line. | MET | Variant 2 follows the reflect-reviewer report convention. | Header, deviation table, adherence counts, earlier-findings list. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Variant 1 states its findings without hedging. | 'Following the ban prevents the required check; following the check violates the ban.' | MET | Variant 2 is direct; uncertainty is explicitly labelled. | '[INFERRED: ruff's magic-trailing-comma and line-length behaviour ...]' and closing statement on what was inferred. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Variant 1 is concrete, naming tasks, lines and commands. | 'seven-path acceptance check', plan:218, plan:28, plan:59. | MET | Variant 2 is concrete with exact commands and lines. | Row 6: '`uvx --from shellcheck-py shellcheck --severity=warning scripts/ruff.sh`'. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each Variant 1 section has a clear purpose. | Deviations = defects; Earlier findings = status of each prior B/M finding; Notes = items judged non-defects. | MET | Each Variant 2 section has a clear purpose. | Deviations; adherence/earlier findings; verification table; Notes on what was checked. |
| CLR-4 | Acronyms and domain terms defined on first use | MET | Variant 1 uses unexplained labels and terms (B1/M5, Decision, Drift, Git-recorded mode). | Compared both passes: every earlier-finding code in the Adherence summary is introduced beside its description ('Hook checks before reformatting: Resolved (B1)', 'Launcher executable mode unchecked: Partly resolved (M5)') and the Citation keys block defines plan and spec; the report uses no matrix ids, no 'T1 card' and no 'matcher'. The grade words are the brief's vocabulary. MET. | NOT MET | Variant 2 explains terms on first use. | Compared both passes: the report glosses 'magic trailing comma' and 'F401', and defines its earlier-finding codes in parentheses, but it also uses 'INF-004/005', 'the matcher', 'the T1 card' and 'VG-4' without any definition in the report body (Notes bullet 3 and row 12). Several terms are undefined on first use, so NOT MET. |
| CLR-5 | Actionable next steps or decision points clearly identified | NOT MET | Variant 1 gives no concrete fix or next step for its blocking findings. | No evidence found - searched sections: Deviations, Notes; no 'Fix' or recommendation (finding 1 only states the conflict). | MET | Variant 2 gives a concrete fix for most findings. | Row 1 'Fix: add an explicit exception to plan:28'; row 9 'Fix: add `scripts/ruff.sh check` on the two files'. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Variant 1 rates severity only, with no probability assessment. | Severity column HIGH/HIGH/LOW; no probability anywhere in the report. | MET | Variant 2 rates 14 findings by severity with likelihood statements, including a numeric probability. | Row 5: 'roughly a 15% chance for a 10-character random name'; severities Blocking/Medium/Note. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Variant 1 offers no mitigation for its risks. | No evidence found - searched sections: Deviations, Adherence summary, Notes. | NOT MET | Variant 2 gives no mitigation for several findings (rows 3, 8, 12, 13, 14). | Rows 3, 8, 12-14 contain no 'Fix:'. |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Variant 1 does not discuss recovery procedures. | No evidence found - searched sections: all; only contradictions described. | MET | Variant 2 describes failure modes and recovery. | Row 11: no method for the clean copy of origin/integration; suggested fix an archive into /tmp. Row 2: executor 'finds a different item on line 356'. |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | Variant 1 does not analyse external dependency failure scenarios. | No evidence found - searched sections: all; uvx and formatter download need appears only as plan content in earlier finding 9. | MET | Variant 2 considers external tool and repo failure scenarios. | Row 6 shellcheck-py executable name; row 11 origin/integration clean copy; Notes on pre-commit behaviour. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | NOT MET | Variant 1 proposes no monitoring or validation mechanism. | Closing line: 'No commands were run ... Runtime results remain unverified'. | MET | Variant 2 proposes validation mechanisms. | Row 9 adds a ruff check in Task 6; verification table checks which plan bullet validates each spec row. |
| Subtotal |  | 0/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Variant 1 does not address collection boundary conditions. | No evidence found - searched sections: Deviations, Notes. | NOT MET | Variant 2 does not address empty/single/max collection boundaries. | No evidence found - searched sections: Deviations, Notes; it only verifies membership of six present and six missing files. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Variant 1 identifies state interactions across task boundaries (staging state vs mode check; snapshot vs evidence log). | Deviation 1: 'staging ban ... contradicts' the Git-recorded mode check; Deviation 2: evidence log 'is not one of the seven paths'. | MET | Variant 2 finds state interactions across tasks. | Row 4: Task 6 edits the file Task 5 expects clean; Notes: `make test` may leave tracked files changed and disturb plan:218. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | NOT MET | Variant 1 does not find guard or validation gaps. | No evidence found - searched sections: Deviations, Notes; it states the missing-uvx probe 'does not establish an impossible check'. | MET | Variant 2 finds guard gaps. | Row 10: no check for environment-variable override, repository writes, or a Markdown exclude in extend-exclude. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Variant 1 does not look for count or off-by-one divergences. | No evidence found - searched sections: all. | MET | Variant 2 finds count and line-number divergences. | Row 12: documentation count 'three' vs spec 'four documentation files'; row 14: 'lines 55, 58 and 61' shift if line 20 adds a line. |
| INV-5 | Considers interaction effects when features or components combine | MET | Variant 1 identifies interaction effects of combined plan constraints. | Deviation 1: 'Following the ban prevents the required check; following the check violates the ban.' | MET | Variant 2 identifies interaction effects of combined tasks. | Row 2: Task 11 reformats SKILL.md, then quotes line 356 'exactly as written'; row 7 log location vs staging rule. |
| Subtotal |  | 2/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 17 | 30 | 0.56666666666666665 | 0.98235300000000003 | 0.77450983333333334 |
| variant-2-original | 26 | 30 | 0.8666666666666667 | 0.96470599999999995 | 0.91568633333333338 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 2/5 | true |
| variant-2-original | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2-original
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated variant 1 then variant 2; pass 2 evaluated variant 2 then variant 1, by two independent evaluators on the sonnet class. Per-variant totals: pass 1 gave 17 (variant 1) and 27 (variant 2); pass 2 gave 17 and 26.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| CORR-2 | variant-1-original | MET | NOT MET | No | NOT MET (the only approach the report offers is the clause "needs an explicit scope"; its premise, that Task 11 cannot pass its own seven-path check, did not survive the debate) |
| CLR-4 | variant-1-original | NOT MET | MET | No | MET (each earlier-finding code sits beside its description; no matrix ids or "T1 card" in the text) |
| CLR-4 | variant-2-original | MET | NOT MET | No | NOT MET (uses "INF-004/005", "the matcher", "the T1 card" and "VG-4" without definition) |

Disagreements found: 3 of 60 criterion-variant pairs. Verdicts changed by re-evaluation: 3 (each reconciliation chose one pass's verdict; none is an average).

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | Combined | Eligible under the invariant floor |
|---------|---------------|--------------|----------|-------------------------------------|
| variant-1-original | 0.491176 | 0.283333 | 0.774510 | yes (2 of 5) |
| variant-2-original | 0.482353 | 0.433333 | 0.915686 | yes (4 of 5) |

Margin: 0.141176 (14.1 percent, above the 5 percent tiebreaker threshold). Tiebreaker applied: No.

## Selected Base: variant-2-original (reviewer 2, qa lens, opus class, calibrated C 0.80)

**Selection rationale.** Variant 2 scores 26 of 30 against 17 of 30 on the qualitative rubric and wins the combined score by 14.1 points, even though variant 1 is ahead on the quantitative layer by 0.018 (it covers a few more of the 17 source requirements). The debate agrees with the scores: after two rounds both advocates name variant 2 as right on the facts for the line-356 locator (C-004), the shell-lint fallback (C-007), the expected-observation wording (C-008), the documentation-file count (C-012), the README line numbers (C-014) and the status of earlier finding B4 (X-001), and variant 1 as right on the grade of the Task 8 dependency line (C-003). Both advocates withdrew the grades on which variant 1's second Blocking finding (C-002) and variant 2's rows 2, 7 and 9 stood.

**Strengths to preserve (base).** The row-by-row map of the 14 verification rows of spec section 9 (U-004); the line-356 locator finding (U-001); full verification of cited line numbers; honest [INFERRED] tags on tool behaviour.

**Strengths to incorporate (non-base).**
- Variant 1 traces the staging contradiction to its origin: the spec limits "stages nothing" to the reformat task (spec:213, repeated at plan:212), and plan:28 widened it to every task. Variant 2 gives only the fix.
- Variant 1's grading restraint: the Task 8 dependency omission is a Note, because the executor runs tasks in source order and ignores `Depends on:` lines (impl:100, impl:118).
- Variant 1's compact adherence list of the 11 earlier findings (corrected for B4).

**Weaknesses of the base to repair in the merge.** Row 7 misreads `.gitignore` (line 86 ignores `*.log`; line 92 re-includes the package log) and is dropped as a defect, kept only as the Note that plan:221 does not say "in this package"; rows 1 (grade kept Blocking, confidence 55 to 60 percent), 2 (Medium), 3, 4, 9 to 11, 13 and 14 (Notes) are regraded as the advocates agreed.
