# Remediation source: issue 890 blocking-recall numerator and joint-report inputs

Source report: `.dev/troubleshoot/bug-wonsol-severity-recall-numerator-20261201082802/REPORT.md`. Issue summary: `.dev/issues/890/issue-summary.md` (local-only, not in the repository: working notes kept under `.dev/issues/890/` in the checkout that claimed issue 890; `.dev/issues/890/` is not committed; the same facts are in this file and in the source report).

## Summary
Fix the blocking-recall numerator in two archived analysis scripts, add regression tests, and document (not fabricate) the missing stronger-panel inputs. Archived figures are not rewritten without the owner's approval.

## Files to change (all under `.dev/eval-workspaces/tasklist-review-panel/`)
- `20261116-severity-test/analyze_s.py`: lines 27 and 45 (build per-document blocking-ID sets; `blk` = size of intersection of `gt_covered_blocking` with that set); line 64 consumer unchanged.
- `20261116-levers-report/joint_report.py`: lines 43 and 97, same fix; line 147 consumer unchanged.
- `20261116-levers-report/tests/test_joint_report.py`: keep the 3 existing tests; add a mixed blocking/non-blocking case (unknown ID, duplicate covered ID, a zero-blocker document excluded).
- A severity regression test next to `analyze_s.py` (synthetic score and ground-truth fixtures; S 0.058 and Z0 0.025 on the committed data as an optional data check).
- `20261116-levers-report/run-joint.sh`: add a header comment listing the six required stronger-panel source sets (scoring, runs, invalid-runs), and that they are absent from the repository.
- `20261116-levers-report/READING.md`: add one plain note that REPORT.md cannot be rebuilt from the repository because those inputs are absent, and that loss is not established.

## Acceptance
- `uv run pytest .dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py` passes, including the new mixed-ID test; the new severity test passes.
- Recomputation over committed data gives S 0.058 and Z0 0.025; G1, G2, G4 pass, G3 fails, decision unchanged.
- `results/metrics.json`, `results/report.md`, `RESULTS.md`, levers `REPORT.md`, `metrics.json` are byte-unchanged (restatement awaits owner approval).
- `src/superclaude/cli/review/data/review-default.json` and `review-panel.wonsol.json` unchanged.
- No claim anywhere that the joint report was rebuilt or that the inputs are permanently lost.

## References
Both files are local-only working notes kept under `.dev/issues/890/` in the checkout that claimed issue 890; `.dev/issues/890/` is not committed, so they are not in the repository.
- `.dev/issues/890/analysis/analyze-tasklist-review-panel.md`
- `.dev/issues/890/accuracy-check.md`

## Pipeline Hardening
Not applicable: evaluation-evidence scripts, no runtime pipeline boundary.
