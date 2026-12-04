# Blind calibration of reviewer 1 card (confidence-calibrator, sonnet class)

Card: .dev/reflect/pre-issuesummary-20261203223840/reviewer-cards/reviewer-1-card.md (self-reported 0.92)

| Dimension | Score |
|---|---|
| Citation grounding | 0.88 |
| Coverage completeness | 0.60 |
| Deviation-classification clarity | 0.68 |
| Risk surface coverage | 0.82 |
| Recommendation actionability | 0.50 |

C = 0.70 (delta -0.22). Verdict ESCALATE (low_confidence); the card is a finding list with no coverage map or recommendations.

Per finding (calibrator):
- R1-1 Blocking (Safety): evidence supported; over-graded by about one level, because plan:22 states the exposure and scopes hardening out, and the config file is itself a local trust root.
- R1-2 Blocking (Safety): supported (plan:144 covers only the directory; CODEOWNERS self-ownership not in Task 10 acceptance); grade appropriate; rests on standard CODEOWNERS semantics, untested.
- R1-3 Blocking (Decision): supported by apply_org_rulesets.py:640-642, 682-683, 699-701, 859-860; strongest finding; premise that IronbellyOrg/IronClaude lists those ids is inferred, not live-verified.
- R1-4 Blocking (Missing): supported; over-graded (completion framing, plan scopes it on purpose; issue's full "Done when" text not seen by the reviewer).
- R1-5 Medium: supported by tests/docs/test_branch_protection_rulesets.py:140-144 and :152; fair, arguably higher for Form A because the failure is certain.
- F-verdicts: F1 crash real (cycle.py:422 passes `config.approvers_file`); F3 supported by source.md:13 and plan:20; the F2 conflict between plan:117 and plan:120 was not visible to the calibrator on Read (unverified; the orchestrator read plan:117 and plan:120 and sees the wording difference).
