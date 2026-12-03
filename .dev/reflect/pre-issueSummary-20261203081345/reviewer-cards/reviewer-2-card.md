persona: qa
model_class: haiku
model: claude-gw-tier2
model_observed: reviewer reports itself as "OpenAI ChatGPT; exact backend model identifier is not exposed" (identity not verified; the harness pinned the haiku alias)

## Verdict
FAIL. The plan drops a required restart check, leaves one required template check unenforced, and specifies the wrong outcome for an existing negative test.

## Findings

R2-1. Blocking (Missing). The plan excludes S04-F10's kill-and-restart check without an approved deferral; static template checks cannot show a restart finishes the original file without a second file.
- Plan: TASK-WF-issueSummary-20261203-080938.md:24 "The runtime kill-and-restart test of stub-first files ... is out of scope"
- Requirement: .dev/issues/782/plan-sources/section-04.md:105 "A kill test after the stub write leaves a file that a reader labels incomplete and a re-run finishes without a second file."
- [Grounded]. Fix: add the check, or get an explicit scope decision assigning it to a later deliverable and stop marking S04-F10 fully covered.

R2-2. Blocking (Missing). The planned tests do not enforce "every writing step names a template": they check template references that exist, not writing steps that omit them.
- Plan: :79 "every wave row that names a template names an existing one"; source.md:11 "every writing step names a template"
- [Grounded]. Fix: identify the writing steps explicitly and add a check with a negative case that rejects a writing step without a template reference.

R2-3. Blocking (Decision). Task 7 names the wrong test for its expected outcome. The removal test (tests/skills/test_worker_contract.py:1930 `with pytest.raises(AssertionError):`) passes when the checker raises; removing the command from the real contract should fail the positive membership test.
- Plan: :105 "Removing `/sc:coordinator` from the contract sentence makes the removal test for it fail."
- [Grounded]. Fix: require the positive membership test to fail against a contract missing the command, and the removal test to pass by catching the rejection.

R2-4. Note. Constraint at plan:19 "Edit only under `src/superclaude/` and `tests/`" conflicts with Task 8's plugin copy (plan:111); intent is clear. [Grounded]. Fix: state the copy as an exception.

R2-5. Note. Plan:52 "one row per file of Tasks 1 and 2 plus `SKILL.md` is not listed" is garbled. [Grounded]. Fix: "one row per file created by Tasks 1 and 2; do not list SKILL.md itself."

## Judgement of T1 candidates
F1 rejected (fallback "a later child of 716" at plan:41). F2 changed to Note (R2-4). F3 rejected (source does not require a docs or changelog entry; the worktrees test checks its own entry only). F4 confirmed Note (R2-5). F5 rejected.

## Checked
The brief, source.md, the plan, accuracy-check.md, the T1 card, section-04.md lines 36-130, SPEC and DECISIONS flow rows, and by Grep and Read the closeout command and skill, file-table helpers, worker-contract list and negative test, dual-surface checks, routing checks, command docs and the worktrees changelog check. Audited all ten coverage rows: INF-003 omits the restart requirement; INF-005 overstates coverage of the writing-step check. No shell or tests run.

reviewer_model_self_report: OpenAI ChatGPT; exact backend model identifier is not exposed.
