b71fb65636aec67e63216c9a41beb1cbf18a9dd3

## family: summary-cap-shape

defect form: The pool of a summary kind (diff, prompt, review) is every non-raw file of that registry kind with no test that the file has summary shape, so a raw copy sets the summary cap.

command: grep -n -E 'POOL|pool|SUMMARY_KINDS|summary-cap|keyword|kinds|good_all|summary' scripts/measure_evidence_limits.py tests/evidence/test_measure_limits.py

before:
scripts/measure_evidence_limits.py:7:size. It then derives every number the later tasks read: a limit per kind, the summary cap of each
scripts/measure_evidence_limits.py:8:summary kind, the saved-prompt margin, the limit for any ``.dev/`` file and the commit-range
scripts/measure_evidence_limits.py:57:# Summary kinds: a registry kind supplies the samples where one matches, otherwise a name keyword.
scripts/measure_evidence_limits.py:58:SUMMARY_KINDS: dict[str, tuple[tuple[str, ...], re.Pattern[str] | None]] = {
scripts/measure_evidence_limits.py:284:    good_all = [s for s in report.package_samples if not s.raw]
scripts/measure_evidence_limits.py:285:    for name, (kinds, keyword) in SUMMARY_KINDS.items():
scripts/measure_evidence_limits.py:286:        pool = [
scripts/measure_evidence_limits.py:288:            for s in good_all
scripts/measure_evidence_limits.py:289:            if s.kind in kinds
scripts/measure_evidence_limits.py:290:            or (keyword and keyword.search(s.path.rsplit("/", 1)[-1]))
scripts/measure_evidence_limits.py:292:        d = add_derived(report, Derived(f"summary-cap:{name}", len(pool)))
scripts/measure_evidence_limits.py:294:            d.lines = max(s.lines for s in pool)
scripts/measure_evidence_limits.py:295:            d.bytes = max(s.bytes for s in pool)
scripts/measure_evidence_limits.py:296:            d.note = "largest example " + setters(pool, "lines", 1)
tests/evidence/test_measure_limits.py:73:            f"{pkg(i)}/t{i}-pytest-summary.md": lines(n),
tests/evidence/test_measure_limits.py:102:    for name in ("limit:unknown", "summary-cap:pytest", "saved-prompt-margin",

coupled sites:
- scripts/measure_evidence_limits.py lines 58-66 (SUMMARY_KINDS table: which registry kinds feed diff, prompt and review).
- scripts/measure_evidence_limits.py lines 284-290 (good_all and the pool comprehension: no shape test).
- scripts/measure_evidence_limits.py lines 99-105 and 150-160 (Sample and measure: Sample holds no header flag, so a pool cannot test summary shape).
- tests/evidence/test_measure_limits.py lines 62, 67, 70 and 71 (build_repo fixtures review-N.md, prompt-1-N.md, plan.diff, attempt-N.diff have no header line, so once the pool needs it they would give insufficient samples and break every test that expects no stop).
- tests/evidence/test_measure_limits.py lines 93-105 (test_legit_old_plan_and_prior_findings_are_accepted: expects exit 0 and no stops).

after: scripts/measure_evidence_limits.py:7:size. It then derives every number the later tasks read: a limit per kind, the summary cap of each
after: scripts/measure_evidence_limits.py:8:summary kind, the saved-prompt margin, the limit for any ``.dev/`` file and the commit-range
after: scripts/measure_evidence_limits.py:57:# Summary kinds: a registry kind supplies the samples where one matches, otherwise a name keyword.
after: scripts/measure_evidence_limits.py:58:SUMMARY_KINDS: dict[str, tuple[tuple[str, ...], re.Pattern[str] | None]] = {
after: scripts/measure_evidence_limits.py:78:# The summary header line of the plan's Task 3: a file that carries it has summary shape.
after: scripts/measure_evidence_limits.py:287:    # Summary caps: the largest legitimate summary-shaped example of the matching kind (no
after: scripts/measure_evidence_limits.py:288:    # headroom). A registry-kind file is summary-shaped when it carries the summary header
after: scripts/measure_evidence_limits.py:289:    # line; a review decision record is whole in the review summary, so it needs no header.
after: scripts/measure_evidence_limits.py:290:    good_all = [s for s in report.package_samples if not s.raw]
after: scripts/measure_evidence_limits.py:291:    for name, (kinds, keyword) in SUMMARY_KINDS.items():
after: scripts/measure_evidence_limits.py:292:        pool = [
after: scripts/measure_evidence_limits.py:294:            for s in good_all
after: scripts/measure_evidence_limits.py:295:            if (s.kind in kinds and (s.header or name == "review"))
after: scripts/measure_evidence_limits.py:296:            or (keyword and keyword.search(s.path.rsplit("/", 1)[-1]))
after: scripts/measure_evidence_limits.py:298:        d = add_derived(report, Derived(f"summary-cap:{name}", len(pool)))
after: scripts/measure_evidence_limits.py:300:            d.lines = max(s.lines for s in pool)
after: scripts/measure_evidence_limits.py:301:            d.bytes = max(s.bytes for s in pool)
after: scripts/measure_evidence_limits.py:302:            d.note = "largest example " + setters(pool, "lines", 1)
after: tests/evidence/test_measure_limits.py:48:HEADER = "raw: .dev/evidence/pkg/prompt-1-1.md\n"  # the summary header line of Task 3
after: tests/evidence/test_measure_limits.py:76:            f"{pkg(i)}/t{i}-pytest-summary.md": lines(n),
after: tests/evidence/test_measure_limits.py:105:    for name in ("limit:unknown", "summary-cap:pytest", "saved-prompt-margin",
after: tests/evidence/test_measure_limits.py:175:def test_summary_cap_of_prompt_and_diff_ignores_raw_copies(tmp_path):
after: tests/evidence/test_measure_limits.py:189:    for name in ("summary-cap:prompt", "summary-cap:diff"):
after: tests/evidence/test_measure_limits.py:191:    assert any("summary-cap:prompt" in s for s in report.stops)
after: tests/evidence/test_measure_limits.py:194:def test_file_with_the_summary_header_line_is_a_summary_sample(tmp_path):
after: tests/evidence/test_measure_limits.py:208:    prompt = report.row("summary-cap:prompt")
after: tests/evidence/test_measure_limits.py:210:    review = report.row("summary-cap:review")
