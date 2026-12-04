calibration:
  dimensions: {citation_grounding: 0.95, coverage_completeness: 0.88, deviation_classification_clarity: 0.74, risk_surface_coverage: 0.80, recommendation_actionability: 0.80}
  reasons:
    - "Citation grounding: all 11 file:line citations I checked were accurate. The only claims without a citation are a few items in the 'Checked and found sound' list, such as the existing test and helper names."
    - "Coverage completeness: the card maps all 12 inferred coverage rows and adds the routing line the plan left out, for 13 units, and it lists what it checked and found sound for Tasks 2-10. It never checks Task 5's list of refusal tests against the issue's test plan (issue-body.md:131)."
    - "Deviation-classification clarity: every finding is labelled Drift and graded Blocking (Decision) or Note, but the card never defines '(Decision)'. A Drift graded only as a Note (QA-4) is inconsistent with the other three. QA-1 is arguably over-graded as Blocking, because the plan deliberately makes an exception for the report files the sweep already writes under .dev/sweeps/ (plan:132). The summary groups four findings into 2 affected units, so the per-finding tally is unclear."
    - "Risk surface coverage: the card finds the main risks: a no-write check that allows writes, a window-check skip that was silently widened, and a parser that turns malformed YAML into an empty mapping. It misses that Task 5 (plan:92) has no test for a copy whose status differs from the admitted status, although the issue requires one (issue-body.md:131). It also gives no blast-radius reasoning about the rows that would be falsely finished."
    - "Recommendation actionability: each finding names the task to fix and the correction (an explicit missing-start rule with a test, explicit mapping and status validation with a reader-side test, a disposition row in the matrix). QA-1 leaves a choice between two options and gives no success criterion for either."
  spot_checks:
    - "plan:20 says the sweep 'writes no file' -> held"
    - "plan:132-136 makes an exception for report files and checks only 'no file outside .dev/sweeps/' -> held"
    - "plan:160 has Task 10 confirm only that nothing was written under .dev/run-contracts/ -> held"
    - "issue-body.md:69 acceptance criterion 'The sweep writes no file' -> held"
    - "plan:104 skips the window check when either timestamp is absent but reports 'dispatch_ended absent'; the four tests at plan:106 never cover a missing start time -> held"
    - "issue-body.md:46 exempts only an absent dispatch_ended -> held"
    - "probes.py:825-864 _yaml_top turns invalid YAML or a non-mapping into {} and _contract_from_text still returns a ContractRecord -> held"
    - "plan:90 says the copy 'parses as a mapping through the existing _contract_from_text' -> held"
    - "source.md:7 sends the work to /sc:design -> held"
    - "reviewer-2.md:82-93 draws every matrix row from source.md:11 or source.md:17-24 -> held"
    - "issue-body.md:119 names /sc:workflow -> held"
  C: 0.83
  calibrator_model_class: opus
calibrator_diversity: degraded
