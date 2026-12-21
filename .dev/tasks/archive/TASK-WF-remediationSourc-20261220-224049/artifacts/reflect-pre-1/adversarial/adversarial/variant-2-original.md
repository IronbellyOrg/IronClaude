# Reviewer 2 card (persona qa, model class haiku). Saved by the orchestrator on receipt (HTML escapes turned back into plain characters; PKG = .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049).
reviewer: 2
persona: qa
model_class: haiku
verdict: FAIL
calibration_hint: 0.92
findings:
  - id: qa-1
    grade: Blocking
    blocking_reason: Missing
    claim: >
      Blocking (Missing): The policy-test task requires proof that the new tests
      fail before the fix, but supplies no step that makes that check observable.
      The task depends on both production edits already being complete. Its only
      command runs the tests against the current, fixed code.
    evidence:
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:45
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:62
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:68
    consequence_if_corrected: >
      The executor would have a defined way to produce the required before-fix
      failure evidence, rather than recording only an after-fix pass. This changes
      the required acceptance procedure.
    suggested_fix: >
      Add an explicit, non-destructive procedure for running the new tests against
      the original production code and saving the failure evidence. Alternatively,
      split test creation and the before-fix run into a step before the production
      edits, then retain the after-fix run after those edits.
  - id: qa-2
    grade: Blocking
    blocking_reason: Missing
    claim: >
      Blocking (Missing): The final verification task does not check the required
      absence of new type errors. It names tests, lint checks and formatting
      checks, but no type-check result or comparison against an earlier result.
      The Makefile's lint target runs architecture checks and Ruff, not a type
      checker.
    evidence:
      - PKG/source.md:32
      - PKG/TASK-WF-remediationSourc-20261220-224049.md:94-98
      - Makefile:47-50
    consequence_if_corrected: >
      Final acceptance would require evidence for type correctness as well as
      lint and formatting. The currently listed checks do not establish the
      complete acceptance item.
    suggested_fix: >
      Add a concrete type-check procedure and name its saved result. If existing
      type errors are allowed, specify how the executor distinguishes existing
      errors from errors introduced by this change.
  - id: qa-3
    grade: Medium
    blocking_reason: null
    claim: >
      Medium: The coverage matrix omits two requirement-bearing spans. The spec
      says an exempt record must never replace an earlier freezing record.
      Separately, it says a non-frozen row must print "unknown", never "not frozen".
      Neither requirement appears in the matrix. The matrix's quoted result-by-case
      requirement includes only the mixed-code case, not the output wording.
    evidence:
      - PKG/source.md:9
      - PKG/source.md:17
      - PKG/artifacts/reflect-pre-1/artifacts/coverage-matrix.md:5-15
      - PKG/artifacts/reflect-pre-1/artifacts/coverage-matrix.md:21-29
    consequence_if_corrected: >
      The coverage inventory would include these preservation requirements and
      show whether existing checks cover them. This finding identifies incomplete
      traceability, not an observed implementation failure.
    suggested_fix: >
      Add entries for preserving an earlier freezing record and preserving the
      displayed "unknown" value. Link each to a concrete preservation check or
      mark it uncovered, then update the coverage totals.
checked:
  - >
    The three production edits in the spec map directly to the first two tasks (source.md:11-15; plan lines 31-54).
  - >
    All seven acceptance items have task coverage except the type-error portion reported above. Policy cases map
    to the policy-test task, waiting explanation cases to the rule-4 task, worktree cases and the full sweep suite
    to the final task, and file restrictions appear in both the constraints and the final acceptance check
    (source.md:26-32; plan lines 19-21, 64-98).
  - >
    The policy case count is correct: four failed exemptions, four blocked exemptions and one blocked-question
    exemption make nine cases expecting no policy. Three failed controls, two blocked controls, two mixed-code
    cases and one resume-code control make eight cases expecting frozen (plan lines 64-67).
  - >
    The waiting explanation task correctly lists four exempt cases and three freezing cases. The worktree task
    specifies two separate tests with concrete assertions (plan lines 77-81, 92-95).
  - >
    Every task names a command or evidence artifact and at least one check that can reject wrong work. The
    identified exceptions are the missing before-fix execution procedure and missing type verification (plan lines
    33-37, 49-54, 66-69, 79-82, 94-98).
  - No commands were run and no files were changed. This was a pre-execution review; passing tests and type correctness remain unverified.
reviewer_model_self_report: "The serving model identifier is not exposed to me; I cannot independently verify the assigned haiku model class."
