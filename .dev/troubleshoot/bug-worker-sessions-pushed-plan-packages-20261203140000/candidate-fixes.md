# Candidate fixes (Wave 3 distillation)

Calibrated confidence (independent calibrator, `tier*-calibration.md`): Tier 1 card 0.58; root-cause-analyst 0.67; quality-engineer 0.30; system-architect 0.30. All four verdicts: ESCALATE, `low_confidence`.

| # | Fix | Cards | Verdict |
|---|---|---|---|
| F-gate | One shared read-only publish gate (`remediate.py gate`) that refuses a touched live plan package with `review_verdict: FAIL` or open blockers, called before the push or PR. Differences: Tier 1 puts it in the submit block, `/sc:pr-submit` and the grant; the quality-engineer adds strict text-parser rules and a test matrix; the system-architect puts `/sc:pr-submit` Wave 0 first, text layers before the commit, defers the pre-push hook, and adds a head-bound owner approval record | Tier 1 (0.58), quality-engineer (0.30), system-architect (0.30) | consensus on a mechanical gate; placement differs |
| F-rule | One stated rule (no commit, push or `/sc:pr-submit` while the plan carries FAIL or open blockers; write `result.md` outcome `partial` and stop), in `remediation.md`, the launch-prompt submit block and `WORKER-CONTRACT.md`; no new script | root-cause-analyst (0.67) | competing with F-gate (outlier on mechanism) |
| F-route | More than six blockers always route to `regenerate`, ahead of a forced route. Open point: whether it also goes ahead of "already regenerated in this run" (Tier 1 and the issue text: yes; quality-engineer: no, keep `escalate` there) | Tier 1, quality-engineer (differs on ordering) | split on ordering; the issue text requires "even after an earlier regeneration" |

Same-evidence divergence check (Wave 3 step 4.5): the Tier 1 card says the FAIL "travels unchecked"; the root-cause-analyst says the workers saw it and published knowingly, on the same submit-block lines. The disputed observable (did either worker mention the FAIL before publishing?) is already observed with provenance: 881 L1454 ("review FAIL" in the worker's own text) and the PR 1129 body (L1570), 706 L5316 and the PR 1137 title (L5444). Resolved by observation: the workers knew. The two statements are compatible (no check exists; the workers also read FAIL as "implement refuses"). Not marked `split-pending`; no probe pair appended.

Competing set for Wave 4 (adversarial debate): F-gate versus F-rule, with the route ordering as a sub-question for the debate. Documented constraints to honor are embedded in each fix file.
