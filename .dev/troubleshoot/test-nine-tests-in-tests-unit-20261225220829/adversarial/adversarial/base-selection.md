# Base Selection

## Metadata

- Candidates: variant-1-original (fixture only), variant-2-original (fixture plus guard test)
- Depth: quick (one debate round)
- Selected base: variant-2-original

## Quantitative Scoring (50% weight)

| Metric | Weight | variant-1-original | variant-2-original |
|---|---|---|---|
| Requirement coverage | 0.30 | 1.00 | 1.00 |
| Internal consistency | 0.25 | 1.00 | 1.00 |
| Specificity ratio | 0.15 | 1.00 | 1.00 |
| Dependency completeness | 0.15 | 1.00 | 1.00 |
| Section coverage | 0.15 | 1.00 | 1.00 |
| Quantitative score | | 1.00 | 1.00 |

Both variants have six second-level sections, no vague wording (searched), no contradiction and every cited file resolves, so the quantitative layer does not separate them.

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 (input order) | Pass 2 (reverse order) | Final | Reason |
|---|---|---|---|---|---|
| STR-1 | variant-1-original | MET | NOT MET | MET | The constraint the last section quotes is already stated in the proposed change, so no section depends on later text. |
| STR-1 | variant-2-original | MET | NOT MET | MET | Same reason. |

The two passes agreed on the other 58 verdicts. Pass files: pass-1.json, pass-2.json, reconcile.json in this folder.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit requirements from source input is met in Variant 1 | Proposed change: 'One file, one fixture: tests/skills/test_issue_research_runner.py lines 35-38' (no runner edit, no test removed); Test plan: 'One full make test exits 0'; Re-frame: 'The frozen research runner must not be edited'. | MET | Covers all explicit requirements from source input is met in Variant 2 | Proposed change: 'One file, two places: tests/skills/test_issue_research_runner.py' (fixture restore plus one added test; no runner edit, no test removed); Test plan: 'One full make test exits 0.' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in Variant 1 | Code handles the no-prior-entry case: 'if before is None: sys.modules.pop("models", None)'; Risks: 'Nothing in the suite fails if the restore is later removed or a new runner test file forgets to import the fixture'. | MET | Addresses edge cases and failure scenarios is met in Variant 2 | Risks: 'The guard test proves nothing when it runs apart from the planting tests (for example alone, or on another worker in a parallel split); it then passes trivially.' Code handles 'leaked is None'. |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in Variant 1 | Proposed change: 'The fixture keeps its name because tests/skills/test_issue_research_jev.py:24 imports it by name, so both files are covered.' Constraints section lists the freeze rules of RUNBOOK.md:91 and :28. | MET | Includes dependencies and prerequisites is met in Variant 2 | Proposed change: 'The fixture keeps its name because tests/skills/test_issue_research_jev.py:24 imports it by name, so both files are covered.' Constraints section lists the freeze rules of RUNBOOK.md:91 and :28. |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in Variant 1 | Test plan: 'The 2.25 s reproduction command gives 3 passed.' and 'One full make test exits 0.' | MET | Defines success/completion criteria is met in Variant 2 | Test plan: 'The 2.25 s reproduction command gives 3 passed.', the three-file pytest command 'passes, including the new guard test', and 'One full make test exits 0.' |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in Variant 1 | 'No new test is added.'; Risks: 'Other names the runner registers (score, fetch_candidates, the check script) stay'; Re-frame: the repair belongs in the tests, 'not in run.py'. | MET | Specifies what is explicitly out of scope is met in Variant 2 | Risks: 'Other names the runner registers (score, fetch_candidates, the check script) stay; nothing imports them by bare name.'; Re-frame: the repair belongs in the tests, 'not in run.py'. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims is met in Variant 1 | Checked against source: run.py:87 reads 'sys.modules[spec.name] = module'; the fixture is at test_issue_research_runner.py:35-38; test_issue_research_jev.py:24 imports default_config_dir; proxy line 212 imports models. All match the variant. | MET | No factual errors or hallucinated claims is met in Variant 2 | Checked against source: run.py:87 matches the quote; the fixture is at lines 35-38; the test file already has 'import sys', 'from pathlib import Path' and 'ROOT = Path(__file__).resolve().parents[2]', which the guard test uses. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in Variant 1 | Proposed change edits only a test fixture ('One file, one fixture'), saving and restoring sys.modules['models'] around each test; the frozen run.py is untouched, as RUNBOOK.md:91 requires. | MET | Technical approaches are feasible with stated constraints is met in Variant 2 | Both edits are in one test file ('One file, two places'); the guard test needs only names the file already defines (sys, Path, ROOT); the frozen run.py is untouched, as RUNBOOK.md:91 requires. |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in Variant 1 | 'fixture', 'restore', 'frozen runner', 'planting test' and 'the nine' keep one meaning from the Problem statement through Risks and Test plan; no term changes meaning between sections. | MET | Terminology used consistently and accurately throughout is met in Variant 2 | 'guard test', 'restore', 'planting tests' and 'frozen runner' keep one meaning across Proposed change, Evidence, Risks and Test plan; no term changes meaning between sections. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions is met in Variant 1 | Title says 'fixture only' and Proposed change says 'No new test is added'; Risks then states the matching consequence, 'Nothing in the suite fails if the restore is later removed'. No statement conflicts with another. | MET | No internal contradictions is met in Variant 2 | Evidence says the guard 'would fail when the file runs in order' without the restore; Risks says it 'passes trivially' when run apart; Test plan says it 'fails when the file runs whole'. These agree with each other. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in Variant 1 | Evidence section: 'Captured run: 2 failed, 1 passed in 2.25s ... (repro-min-before.log)' and 'Probe log: the entry becomes a pytest temporary path after test_the_panel_judges_the_union_and_combines_the_kinds'. | MET | Claims supported by evidence or rationale within the document is met in Variant 2 | Evidence section: 'Captured run: 2 failed, 1 passed in 2.25s ... (repro-min-before.log)' and 'Without the restore, the entry at the end of the file is a temporary copy, so the guard test would fail when the file runs in order.' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in Variant 1 | Re-evaluated against both passes. Pass 1 cites the order Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints to honor. Pass 2 objects that the constraints section comes last. The constraint it holds is already stated where it is needed: the code comment in 'Proposed change' reads 'The frozen runner registers models.py by bare name and never removes it.', so no earlier section depends on text that only appears later. The last section is a quoted-source appendix. | MET | Logical section ordering is met in Variant 2 | Re-evaluated against both passes. Pass 1 cites the order Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints to honor. Pass 2 objects that the constraints section comes last. The constraint it holds is already stated where it is needed: the code comment in 'Proposed change' reads 'The frozen runner registers models.py by bare name and never removes it.', so no earlier section depends on text that only appears later. The last section is a quoted-source appendix. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in Variant 1 | One level-1 title, six level-2 sections, and two level-3 subsections ('Restrictions / decisions that constrain the fix', 'Re-frame signals') both under 'Documented constraints to honor'. No orphaned subsection. | MET | Consistent hierarchy depth is met in Variant 2 | One level-1 title, six level-2 sections, and two level-3 subsections ('Restrictions / decisions that constrain the fix', 'Re-frame signals') both under 'Documented constraints to honor'. No orphaned subsection. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in Variant 1 | Cause is only in 'Problem statement', code only in 'Proposed change', logs only in 'Evidence', weaknesses only in 'Risks', checks only in 'Test plan', quoted rules only in 'Documented constraints to honor'. | MET | Clear separation of concerns between sections is met in Variant 2 | Cause is only in 'Problem statement', the two code changes only in 'Proposed change', logs in 'Evidence', weaknesses in 'Risks', checks in 'Test plan', quoted rules in 'Documented constraints to honor'. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | NOT MET | Navigation aids present is not met in Variant 1 | No evidence found - searched sections Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints. No table of contents, index or section-to-section reference; only file:line citations of outside files. | NOT MET | Navigation aids present is not met in Variant 2 | No evidence found - searched sections Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints. No table of contents, index or section-to-section reference; '(same change as Fix 1)' points at another document. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in Variant 1 | Has the usual parts of a fix proposal: 'Problem statement', 'Proposed change' with the exact code, 'Evidence', 'Risks', 'Test plan', and the constraints it must honor. | MET | Follows conventions of the artifact type is met in Variant 2 | Has the usual parts of a fix proposal: 'Problem statement', 'Proposed change' with the exact code, 'Evidence', 'Risks', 'Test plan', and the constraints it must honor. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in Variant 1 | Statements are flat: 'One file, one fixture', 'No new test is added.', 'One full make test exits 0.' No 'might', 'should consider' or 'as appropriate' in any section. | MET | Unambiguous language is met in Variant 2 | Statements are flat: 'One file, two places', 'It cannot fail falsely', 'One full make test exits 0.' No 'might', 'should consider' or 'as appropriate' in any section. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in Variant 1 | Gives the exact file and lines ('tests/skills/test_issue_research_runner.py lines 35-38'), the full replacement fixture code, and the exact pytest command in Test plan. | MET | Concrete rather than abstract is met in Variant 2 | Gives the exact file and lines ('The fixture at lines 35-38'), the full fixture code, the full new test 'test_no_runner_test_leaves_a_copy_of_models_behind', and the exact pytest command. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose is met in Variant 1 | Each heading names its one job: 'Problem statement' (cause), 'Proposed change' (the edit), 'Evidence' (logs), 'Risks', 'Test plan', 'Documented constraints to honor'. Each can be summed up in one sentence. | MET | Each section has a clear purpose is met in Variant 2 | Each heading names its one job: 'Problem statement' (cause), 'Proposed change' (the two edits), 'Evidence' (logs), 'Risks', 'Test plan', 'Documented constraints to honor'. Each can be summed up in one sentence. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in Variant 1 | Title uses 'planting file' and 'always-on fixture' with no definition; 'the frozen runner' appears in the code comment before the freeze is explained in the last section; 'CI' and 'the session tool' are never defined. | NOT MET | Acronyms and domain terms defined on first use is not met in Variant 2 | Title uses 'planting file', 'always-on fixture' and 'guard test' with no definition; 'the frozen runner' appears in the code comment before the freeze is explained in the last section; 'the session tool' is never defined. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in Variant 1 | Proposed change gives the code to paste at lines 35-38; Test plan lists three checks to run, including 'uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py ...'. | MET | Actionable next steps or decision points clearly identified is met in Variant 2 | Proposed change numbers the two edits ('1. The fixture at lines 35-38', '2. One new test at the end of the same file') with code to paste; Test plan lists four checks to run. |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant 1 | Risks section has two bullets only ('Nothing in the suite fails if the restore is later removed ...' and 'Other names the runner registers ... stay'), and neither gives a probability. | NOT MET | Identifies at least 3 risks with probability and impact assessment is not met in Variant 2 | Risks section has two bullets only ('The guard test proves nothing when it runs apart from the planting tests ...' and 'Other names the runner registers ... stay'), and neither gives a probability. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | Provides mitigation strategy for each identified risk is not met in Variant 1 | The first risk, 'Nothing in the suite fails if the restore is later removed or a new runner test file forgets to import the fixture', is stated with no mitigation; 'No new test is added.' | NOT MET | Provides mitigation strategy for each identified risk is not met in Variant 2 | The first risk, 'The guard test proves nothing when it runs apart from the planting tests ... it then passes trivially', is stated with no mitigation; the text only adds that it 'cannot fail falsely'. |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | Addresses failure modes and recovery procedures is not met in Variant 1 | No evidence found - searched sections Risks, Test plan, Documented constraints. A failure mode is named (restore removed) but no recovery or rollback step is given anywhere. | NOT MET | Addresses failure modes and recovery procedures is not met in Variant 2 | No evidence found - searched sections Risks, Test plan, Documented constraints. A failure mode is named (guard passes trivially when run apart) but no recovery or rollback step is given anywhere. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in Variant 1 | Risks: 'a new runner test file forgets to import the fixture ... only in a one-process full run (CI splits files across processes)'; and the frozen runner's other registered names 'stay; nothing imports them by bare name'. | MET | Considers external dependencies and their failure scenarios is met in Variant 2 | Risks: the guard 'proves nothing when it runs ... on another worker in a parallel split; it then passes trivially'; and the frozen runner's other registered names 'stay; nothing imports them by bare name'. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | NOT MET | Includes monitoring or validation mechanism for risk detection is not met in Variant 1 | Contradicting text in Risks: 'Nothing in the suite fails if the restore is later removed or a new runner test file forgets to import the fixture, except the nine tests themselves, and only in a one-process full run'. | MET | Includes monitoring or validation mechanism for risk detection is met in Variant 2 | Proposed change adds 'test_no_runner_test_leaves_a_copy_of_models_behind'; Test plan: 'With the restore lines removed again ... the guard test fails when the file runs whole.' |
| Subtotal |  | 1/5 |  |  | 2/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-original verdict | variant-1-original claim | variant-1-original evidence | variant-2-original verdict | variant-2-original claim | variant-2-original evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | Addresses boundary conditions for collections is not met in Variant 1 | No evidence found - searched sections Problem statement, Proposed change, Evidence, Risks, Test plan. The code has an 'if before is None' branch, but no text discusses empty, single-element or maximum-size cases. | NOT MET | Addresses boundary conditions for collections is not met in Variant 2 | No evidence found - searched sections Problem statement, Proposed change, Evidence, Risks, Test plan. The code has 'before is None' and 'leaked is None' branches, but no text discusses empty, single-element or maximum-size cases. |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in Variant 1 | Problem statement: load_module 'registers every file it loads in sys.modules under the bare file name and never removes it'; the proxy's 'import models (line 212) reuses the temporary copy'. The fixture restores that shared entry. | MET | Handles state variable interactions across component boundaries is met in Variant 2 | Problem statement: load_module 'registers every file it loads in sys.modules under the bare file name and never removes it'; the proxy's 'import models (line 212) reuses the temporary copy'. The fixture restores that shared entry. |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in Variant 1 | Risks names the missing guard: 'Nothing in the suite fails if the restore is later removed or a new runner test file forgets to import the fixture, except the nine tests themselves'. | MET | Identifies guard condition gaps is met in Variant 2 | Risks names where the guard does not hold: 'The guard test proves nothing when it runs apart from the planting tests (for example alone, or on another worker in a parallel split); it then passes trivially.' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Covers count divergence scenarios is not met in Variant 1 | No evidence found - searched sections Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints. No off-by-one or inclusive/exclusive range case is discussed. | NOT MET | Covers count divergence scenarios is not met in Variant 2 | No evidence found - searched sections Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints. No off-by-one or inclusive/exclusive range case is discussed. |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in Variant 1 | Problem statement: the nine tests 'fail in a one-process full test run and pass alone'; Proposed change: the fixture is imported by test_issue_research_jev.py:24, 'so both files are covered'. | MET | Considers interaction effects when features or components combine is met in Variant 2 | Problem statement: the nine tests 'fail in a one-process full test run and pass alone'; Evidence: the guard 'would fail when the file runs in order'; Risks covers the guard run 'alone, or on another worker in a parallel split'. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-original | 22 | 30 | 0.73333333333333328 | 1 | 0.8666666666666667 |
| variant-2-original | 23 | 30 | 0.76666666666666672 | 1 | 0.8833333333333333 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-original | 3/5 | true |
| variant-2-original | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2-original
<!-- END VALIDATED SCORING -->

## Tiebreaker

The combined scores are 0.8667 and 0.8833, a margin of 1.67 percentage points, inside the 5% band, so the tiebreaker applies. Level 1 (debate performance): Variant 2 won three of the seven debated points (C-001, C-003, X-001) and Variant 1 won none; two points were conceded as equal and two stayed unresolved. Level 1 settles it for variant-2-original.

## Selection Rationale

Both variants make the same fixture change, which is the repair. Variant 2 adds one test that fails when the leak returns, the only criterion (RISK-5) on which the two differ. The debate left two points open (S-001: layout, presentation only; C-002: wording of the remaining-risk statement), so convergence is 5 of 7 (71%), below the 80% threshold. The selection is forced by score and flagged for review.

## Strengths to Preserve from the Non-Base Variant

- Variant 1's risk line that a new runner test file that forgets to import the fixture is not protected.
- Variant 1's plain statement that the fixture alone is the repair; the guard is a detector, not part of the cure.

## Weaknesses of the Base to Repair in the Merge

- "It cannot fail falsely" is too strong: a module with no file path would raise. Use a tolerant lookup and soften the sentence.
- Say that the guard only proves something when it runs last in its file after the planting tests, in the same process.
- Save the remove-the-restore check as a log file, not as a sentence.
