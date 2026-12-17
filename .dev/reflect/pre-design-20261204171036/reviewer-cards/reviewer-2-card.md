persona: qa
model_class: haiku
model: claude-gw-tier2 (haiku alias)

(Persisted by the orchestrator from the reflect-reviewer agent's returned card. Paths shortened: PLAN = .dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md, SPEC = .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md, TESTS = tests/skills/test_worker_contract.py. The agent labelled each finding's severity MEDIUM in its table while grading QA-1 to QA-4 Blocking in the text; the Blocking grade is the one that counts.)

## Verdict
FAIL. The plan omits three required verification deliverables and carries a vocabulary check that rejects a required state token.

## Findings

QA-1. Blocking (Missing). The required paper accounting acceptance run has no execution step or acceptance criterion. Task 5 adds phrase-based walkthrough cases, which do not calculate the fixture's released, retained, waiting, unexplained and outside-the-rule totals. Consequence if corrected: the implementer must perform and record the paper walkthrough under the standing order with revised fixture outcomes and totals. Evidence: SPEC:17 preserves and revises the paper run; SPEC:330-342 defines it; PLAN:88-90 (Task 5 acceptance) require only tests and lint.

QA-2. Blocking (Missing). The required standalone design-document test (`test_closeout_design_records_terminal_settlement`) is omitted. Dropping the closeout-command pin is explained by issue 1209, but that does not authorize dropping this test; Task 7's reference to the existing F12 test does not replace it. Consequence if corrected: add the automated check for section 9. Evidence: SPEC:328; PLAN:96 (five-test list), PLAN:112 (Task 7); the existing test checks only the opening and the F12 row, TESTS:4666-4679.

QA-3. Blocking (Missing). No task requires running the full 15-file contract-consumer regression group before committing; the plan names the contract test and three other files. Consequence if corrected: completion must include the full group and its results. Evidence: SPEC:352 identifies the group, SPEC:366 requires running it before committing; PLAN:99-100, :111-112, :123-124 stay narrower.

QA-4. Blocking (Decision, broken-plan check). The planned closed-vocabulary test accepts exactly the marks, codes and `by-dispatch`, excluding the required backticked state `waiting-on-person`; following the draft makes `test_settlement_vocabulary_is_closed` fail while the contract contains the required state. Inherited from the source. Consequence if corrected: the test must distinguish states from marks and codes, or include the state token. Evidence: PLAN:35 requires `waiting-on-person`, PLAN:96 excludes it; SPEC:17, :195, :325.

QA-5. Medium. The coverage matrix cites only source lines 15 to 40; no distinct rows for later requirement-bearing instructions (design-document edit, its named standalone test, the full regression-group run), so the aggregate containment score can stand in for body-level coverage. Evidence: artifacts/coverage-matrix.json:123-124; SPEC:210, :328, :366.

## Coverage assessment
Section 0: the plan covers the three release conditions, no separate question, reporting afterwards, retention on other outcomes, release and readback safeguards, the line 446 exception, O9, the Never entry and the conditional issue-1209 hand-over (PLAN:19-24, :32-38, :63, :120). Incomplete because section 0 preserves the paper acceptance run, which the plan does not schedule (QA-1).
Slice: INF-008 covered; INF-009 covered; INF-010 covered; INF-011 incomplete (paper run and design-document test missing); INF-012 covered in substance (unmatched word score is not a defect); INF-013 covered.
All eight tasks have observable acceptance criteria, but QA-1 to QA-3 are omitted checks and QA-4 is a conflicting check. The source runs to line 434, beyond the brief's 423-line boundary; the reviewer read the remainder (SPEC:433: accounting code is replaced by a paper run plus pinned phrases).
Best-practice grade: 3 of 5. Ten QA units audited: six adherent, four drift.

## What I checked
Read the full plan and source; the brief, grounding notes and matrix; CONTRACT 422-457; TESTS 4655-4689 and 5225-5394; docs/designs/issue-closeout-coordinator-route.md 1-35. No commands run; live Orca behaviour and issue 1209's landing status unverified.

reviewer_model_self_report: OpenAI ChatGPT; the exact runtime model identifier is not exposed, so the haiku assignment cannot be confirmed independently.
