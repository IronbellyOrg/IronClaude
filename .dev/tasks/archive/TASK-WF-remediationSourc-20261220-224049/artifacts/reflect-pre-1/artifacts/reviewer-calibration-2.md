# Calibration Report (reviewer 2 card, qa, haiku)
Source: confidence-calibrator agent, persisted by the parent on receipt. Rubric: reflection-rubric.md (five dimensions). Structural assertions skipped.

| Dimension | Score | Note |
|---|---|---|
| Citation grounding | 0.95 | every cited line verified (source.md:9,17,32; plan:45,62,68,94-98; Makefile:47-50; matrix lines) |
| Coverage completeness | 0.90 | finds the one acceptance item with no task (type errors) |
| Deviation-classification clarity | 0.50 | grades do not all hold up (qa-1 and qa-3 over-graded) |
| Risk surface coverage | 0.70 | two real verification gaps; misses that probe_before.txt partly evidences pre-fix behaviour and that no gate runs mypy |
| Recommendation actionability | 0.75 | no concrete command in qa-1's fix; qa-2's names a saved result and a baseline |

Stage-2: mean 0.76, no gate or cap. **Calibrated: 0.76** (self-reported hint 0.92). **Verdict**: ESCALATE (low_confidence; practical effect: lower weight on this card's grades).

Grade check: qa-2 Blocking(Missing) JUSTIFIED: source.md:32 reads "No new lint or type errors introduced"; Task 5 lists pytest, make lint and ruff format only; Makefile:48-50 `lint` runs lint-architecture and `ruff check .`; mypy is a dev dependency (pyproject.toml:55) with a [tool.mypy] section (:210-218), and .github/workflows/test.yml has no mypy step; the coverage matrix marks INF-009 unmatched; with no gate running mypy the baseline is unknown, so a baseline comparison is needed. qa-1 Blocking NOT justified, Medium is right (spec has no fail-before item; probe_before.txt evidences six of nine None cases). qa-3 Medium NOT clearly justified, Note fits (the behaviour is covered by Task 5's two-row test and report.py is out of scope). Corrected: qa-1 Medium, qa-2 Blocking, qa-3 Note; FAIL verdict stands on qa-2 alone.
