# Reflect report (UC-1, pre-execution): issue 801 plan

- Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/TASK-WF-issueSummary-20261203-121700.md
- Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/source.md
- Tier reached: 2 (forced by coverage_degraded: parsed-sparse; the spec labels no requirement IDs, so all 5 requirements are inferred)
- Verdict: FAIL, 1 blocking finding. finding_counts: blocking 1, label_high 0, medium 1, note 6
- Calibrated confidence: 0.71 (cards 0.68, 0.62, 0.82). Convergence: 0.88 (15 of 17 points; quick-depth debate, one round)
- Coverage (union): 5 of 5 requirements land in a task
- Degraded: calibrator_diversity degraded (no class disjoint from the reviewers); reviewer 2 self-reported GPT where haiku was requested (identity_mismatch_suspected); reverse-order scoring pass and invariant probe skipped by depth quick

## Blocking
### F1 Task 2 has no exception for decision or approval questions
Task 2 (plan lines 43, 46-48) says a coordinator MUST escalate a worker's question to the person only after four lookups, and that a question one of them answers "is answered from that source and is not escalated". That covers every worker question, including scope and priority decisions and the plan-approval ask (WORKER-CONTRACT.md:61, :417). WC-18 item 5 (WORKER-CONTRACT.md:369) sends a question to the person when "the answer needs a decision (scope, priority, a change, an outward action)", and source.md:12 requires writing the rule "without weakening its read-only peer or human-approval limits".
Fix: add one sentence and one acceptance bullet to Task 2 saying the four checks apply to questions of fact only and that a decision or approval goes to the person as WC-18 item 5 says; pin it with a RULE_PHRASES entry in Task 4.

## Medium
### F2 Task 3 narrows the approval limit to "chat go"
Plan line 56 says "the person's own chat go stays the only approval". The contract accepts approvals that are not given in chat (WORKER-CONTRACT.md:300, :417), and WC-18 says "MUST NOT replace the person's typed go" (:367). Plan line 59 already says only "the person's own go".
Fix: write "the person's own go, as section 4 defines it" in Task 3 and in Constraint 2.

## Notes
- F3: name WC-16 in WC-21's opening sentence (WORKER-CONTRACT.md:344 lists coordinator escalations; that the list is not exhaustive is the reviewers' reading, [INFERRED]).
- F4: Task 3 puts the peer question "as part of the code and docs checks"; this keeps the peer ask before the web search and does not break WC-18 (WORKER-CONTRACT.md:365).
- F5: Task 1's "hold" clause is not in source.md but spells out "escalate before accepting".
- F6: Task 5's order test should be limited to the question clause and match whole words (plan lines 79-83).
- F7: `-k "escalate"` selects only the new entries (the word appears in test_worker_contract.py only inside string literals, at lines 3743, 4162 and 4207; pytest was not run to confirm the selection).
- F8: WC-21 must not repeat the WC-16 cap sentence (test_worker_contract.py:1835-1846). No reviewer read the three other test files named in Task 5; Task 5's run is the check.

## What was checked and found clean
Placement after WC-18 against the scans at test_worker_contract.py:1648-1652, :1684-1691, :1638-1645, :1701-1706; WC-21 is unused in the repo; no item the owner dropped is added; WC-3, WC-13 and WC-17 are untouched.

## Artifacts
Cards: reviewer-cards/ (3 cards, calibration.yaml). Debate: adversarial/adversarial/ (diff-analysis.md, debate-transcript.md, base-selection.md, refactor-plan.md, merged-verdict.md, merge-log.md, return-contract.yaml). Merged verdict: adversarial/merged-verdict.yaml. Tier 1 card: artifacts/tier1-card.md.
