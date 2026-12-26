# Panel notes, run pre-subIssue1855Part-20261225145915

- Reviewers resolved: 2 of 2 requested (template `@wonsol`, environment anthropic-only). The third seat was skipped by the resolver.
- Findings blocks valid on first parse: 2 of 2.
- Calibrated findings: 13 of 13 (per-finding values in `artifacts/reviewer-1-calibration.md` and `artifacts/reviewer-2-calibration.md`).
- Cluster agreement: 0.4835 (`panel/clusters.json`).
- Citation pre-check: 28 checked, 1 flagged. Reviewer 2, finding F3, second citation: `reviewer-briefs/reviewer-2.md` lines 549 to 558, reason `not-in-snapshot` (the file is this run's own brief, not an input). It goes to the evidence validator.
- Identity:
  - Reviewer 1: launched as `sonnet`, pinned `claude-sonnet-5-6`; the session log shows `claude-sonnet-5-6` answered; its self-report was `claude-gw-tier1b[1m]`.
  - Reviewer 2: launched as `haiku`, pinned `claude-haiku-5-5`; the session log shows `gpt-6.1-sol` answered; its self-report was `claude-fable-5-2`. Identity mismatch suspected: true.
  - The executor's own model class was not recorded at Wave 0 (unknown), so no reviewer was excluded for it.
  - This run makes no claim of verified independence between the reviewers.
- Calibrator: `confidence-calibrator` with the model override `opus`, a class neither reviewer was launched on.
