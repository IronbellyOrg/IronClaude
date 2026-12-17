reviewer: 3
persona: refactorer
model_class: opus
self_confidence: 0.8
note: orchestrator-condensed copy of the reviewer's returned card (findings, grades and citations kept; the Checked list shortened)
findings:
  - id: F1
    grade: Blocking (Decision)
    action: Task 3 leg C and "Leg C passes against ef96fe409 or later" (plan:57)
    claim: >-
      review merge calls ledger.merge_round, which reads only findings-v1 (ledger.py:15,128; findings.py:124-139;
      findings_v2.py:1,24). A reflect findings-v2 report is marked invalid and adds no rows. Reflect's real shadow route
      uses review cluster and review verify-citations, not review merge (SKILL.md:345; callers doc line 26).
    fix: merge only the spec-panel report today; run the reflect report through findings_v2.parse_block and reflect's cluster route; mark the joint merge as waiting for issue 1002.
  - id: F2
    grade: Blocking (Decision)
    action: Task 2 legs A and B (plan:43)
    claim: Callers resolve different templates today (wonsol vs reflect-pre); asserting the difference would pass while the first goal (source.md:16, :47) is unmet and Task 5 would list the leg as "runs for real".
    fix: when templates differ the leg waits (skip or expected-fail) naming the coordinator question; it never passes on the difference.
  - id: F3
    grade: Blocking (Decision)
    action: Task 4 check "git diff origin/integration --stat lists only docs/reference/review-panel-callers.md" (plan:73)
    claim: Task 4 may run after Tasks 2 and 3 create the test file and the always-staged .dev/tasks package, so the check lists more than one file and fails; Task 5's own diff-stat expects .dev/tasks (plan:85).
    fix: limit the command to the file path, or drop "only".
  - id: F4
    grade: Blocking (Safety), unverified
    action: Task 1 reading PR state "from gh pr view output" (plan:33)
    claim: The command has no --repo IronbellyOrg/IronClaude; in a fork gh can default to the upstream parent, which the project rule forbids. Gh default repo setting not checked.
    fix: write gh pr view <N> --repo IronbellyOrg/IronClaude.
  - id: F5
    grade: Medium
    claim: Leg A cannot run literally (--kind <first or re-review> placeholder, panel_cmd.py:40-46) and depends on SUPERCLAUDE_REVIEW_ENV, T3Model01, SUPERCLAUDE_REVIEW_PANEL/TIERS and .superclaude/review-panel.json (panel.py:397-419, 464-480, 505-514). The pattern for blocking them is tests/review/test_review_default_template.py:16-21.
  - id: F6
    grade: Medium
    claim: Leg B placeholder --hard-exclude-class decides pass or fail; sonnet raises ExclusionExhausted (panel.py:546-554), opus or haiku skip a slot and change the reviewer list. Plan names no value. Leg B waits for issue 1007 anyway.
  - id: F7
    grade: Medium
    claim: Leg D may be impossible as written: v2-only rules cannot be fed to the v1 parser, and GRADING_STATEMENT may be prose, so "expected outcome read from the constant" can fail; RP-5's final interface is "Not known yet" (source.md:39).
  - id: F8
    grade: Medium
    claim: Task 5 writes "./artifacts/..." from the repo root, which can mean the project-root artifacts/ folder that is never staged; spell out the package artifacts path.
  - id: F9
    grade: Note
    claim: "Only two repo paths may change" (plan:19) contradicts the package files written by Tasks 1 and 5 and the .dev/tasks allowance at plan:85.
  - id: F10
    grade: Note
    claim: Task 4 calls spec-panel's one-reviewer fallback an "off-switch"; it is a fallback for a missing command.
