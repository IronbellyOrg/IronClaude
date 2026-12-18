reviewer: 1
persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5            # the pin, copied from panel/resolution.json
model_observed: claude-gw-tier1b    # the reviewer's own self-report; the harness maps the sonnet alias to this gateway model
mode: pre
verdict: FAIL                       # slice 0 hash checks (Tasks 1, 2, 4) can fail as written because live logs are in the frozen set
findings_from_t1_card:
  F1: upheld (blocking, Decision)
  F2: upheld (medium)
  F3: upheld (medium)
  F4: upheld (medium)
  F5: upheld (note)
  F6: upheld (note, unverified)
  F7: upheld (note)
new_findings:
  F8: "Task 27 (constants freeze) sits after the hook tasks and edits ask_format.py and possibly the hook tests, so slice C cannot be last and alone; the spec puts slice 0 and the constants before B's fixture (source.md:343-345). Medium."
checked_no_defect:
  - the 35-path allowed list count
  - helper-size arithmetic (9,486 + 2 + 109 = 9,597, under 9,600)
  - WC-20 pins at tests/skills/test_worker_contract.py:334-336 and :349
  - tests/skills/test_launch_prompt_handoff.py:240-243, :273, :277-291
  - WORKER-CONTRACT line 73 as the Task 14 edit site
  - the 11 other copies of the old sentence are not pinned by test_turn_end_marker.py
  - plugin copies exist only for the two closeout templates and the two files that carry the old sentence
reviewer_model_self_report: "claude-gw-tier1b (Claude, via the Claude Code gateway), reviewer 1 of 2, analyzer lens."
findings_block_ref: ../panel/cards/reviewer-1.md
calibrator_model_class: opus
calibrated_confidence: 0.66
