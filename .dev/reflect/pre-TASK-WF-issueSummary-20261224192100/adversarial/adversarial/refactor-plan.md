# Refactoring plan for the merged review

Base: variant B (opus:qa card), `variant-2-original.md`. Output: `../merged-review.md`.

Changes to apply to the base (auto-approved):

The merged card keeps one findings table with columns: id, grade, claim, evidence, fix. Final ids and grades:

- R-01 Blocking (Decision): late output text for an ask or resume counts as an answer too widely. Source B-F1, A#2; fix of B as agreed: accept late text only from a whole-file Read (no offset, no limit), a plain `cat <path>`, or JSON with a non-empty `result.answer`. Add from INV-001: the read itself must not be an error and a placeholder for an empty or unchanged file answers nothing.
- R-02 Blocking (Missing): one question split across two reads of the ledger (A#1, B-F4; debate X-001 settled Blocking). Fix: a printed copy of a pending Bash ask is not recorded again, by the same copy rule the sweep uses (INV-003).
- R-03 Blocking (Decision): empty text after cleanup settles a question (A#3).
- R-04 Blocking (Decision): `_file_asks` still lets a notice drop a question file written before it, so the question returns under a second id (B-F3, raised to Blocking in round 2 by both).
- R-05 Blocking (Decision): a plain answer such as `1` parses as JSON and can be rejected (B-F5, raised to Blocking in round 2 by both). Fix: the JSON rule applies only to an object with a `result` object.
- R-06 Blocking (Missing): no combined check with issue 1685 (B-F6, raised to Blocking in round 2 by both). Fix: the plan says whichever change merges second runs both issues' tests; this task states whether 1685 is in its base.
- R-07 Medium: the plan does not state the cutoff for a late check reply when no completion notice is seen (B-F2). Fix: asks waiting when the check command's own result arrived.
- R-08 Medium: a background command that checks and then asks must have its late text split at the receipt like its own result (INV-004).
- R-09 Medium: a reply already returned by `ask --resume` may show again in a later check and close a second question (INV-005, unverified).
- R-10 Medium: tests should use the record shapes observed in real transcripts (INV-006).
- R-11 Medium, follow-up candidate, outside this issue's three cases: a printed `DECISION NEEDED:` question is already dropped by a later background notice today (INV-002, `_marker_asks`); the plan keeps that behaviour on purpose.

Verdict of the merged card: FAIL (6 Blocking, 4 Medium in the plan, 1 follow-up).

Changes not made: the narrower fix of A for R-01 (only limit Bash commands) is rejected: a partial read passes it.
