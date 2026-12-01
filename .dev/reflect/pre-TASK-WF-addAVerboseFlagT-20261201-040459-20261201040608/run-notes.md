# Scratch reflect run for issue 898: what ran and what did not

Ran: Wave 0 (parse, input snapshot), Wave 1B (two-pass requirement extraction, parse-density guard), Wave 2 (tier decision) by the orchestrator in this session.
Not run: Wave 1A grounding chain beyond the workflow's own grounding note, Wave 1C single-agent reflection, Wave 1D blind calibration, Waves 3 to 7 (Tier 2 reviewers, merge, validator, report). The evidence this run exists to produce is the tier decision, which is fixed at Wave 2, and a Tier 2 run on a throwaway plan would only spend tokens.
Consequence: calibrated confidence C was never measured, so `composite_score` is an inline estimate and `fired_rule_number: 8` rests on the pre-filter, which is authoritative whatever C is. No REPORT.md and no return-contract.yaml exist for this run, so the workflow contract for the scratch package records `reflect_status: skipped`.
