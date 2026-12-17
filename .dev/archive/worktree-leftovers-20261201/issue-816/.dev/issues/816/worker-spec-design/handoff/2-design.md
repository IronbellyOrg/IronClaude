# Handoff 2: /sc:design
- Command: /sc:design .dev/issues/816/worker-spec/merged-requirements.md --type architecture --format spec --unattended --report-dir .dev/issues/816/worker-spec-design
- Task ID: task_2f7b42246c19   Dispatch ID: ctx_ae2de7d92e38
- worker_status: succeeded. Deliverable: .dev/issues/816/worker-spec-design/design-report.md (401 lines, sections 0 to 14); contract: .dev/issues/816/worker-spec-design/return-contract.yaml
- Review: review/citation-review.md (review 1 FAIL, 2 blocking fixed; review 2 PASS).
- New facts found by grounding (design section 2): G-1 two exact-text status tests (test_cli.py:950, :1090) are missing from the requirements' regression list; G-6 the requirements' reason for rejecting cycle_id de-duplication is false (decision and warning lines carry cycle_id); also exit 1 never reaches audit.jsonl, and the partial first line of a budget cut must not count as a damaged line (DD-13).
- Owner questions: not answered. Section 9 maps each to its switch point; section 10 lists 8 amendments (A-1 to A-8) to the requirements for a human to accept.
- Applied coordinator message IDs: none (no coordinator mail received).
- Next: none (last Command: line). Send worker_done per WC-5.
