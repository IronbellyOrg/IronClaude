# Reflect report: pre-execution review of the plan for issue 1088

- Mode: UC-1 (pre-execution). Tier reached: 2. Status: partial (see "Why partial").
- Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031039/source.md
- Tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031039/TASK-WF-issueSummary-20261211-031039.md
- Verdict: FAIL. The plan covers every requirement, but five acceptance checks or required steps would make a correct implementation fail. They are cheap to repair (reword three checks, narrow one test selector, add one test-file edit and one gate entry).
- Merged confidence 0.80. Calibrated confidence of the first-pass card 0.77 (reviewer cards 0.73 and 0.64).
- Tier 2 reason: the plan touches three domains (code, docs, tests), so rule 4 of the tier rubric escalates whatever the confidence.

## Coverage (UC-1)

All five requirement ids (REQ-1088001 to REQ-1088005) are on Covers lines of the plan; four inferred requirements (INF-001 to INF-004, from the spec narrative) are also covered. coverage_pct 1.00 (parsed), 1.00 (union). No requirement is missing from the plan.

## Findings (merged verdict; each citation re-Read by the evidence validator)

Full text: .dev/reflect/pre-issueSummary-20261211031749/adversarial/merged-verdict.yaml

### Blocking (5)

- M-1 Task 4: its acceptance search for `entry` in refs/result.md finds the English word at lines 27 and 29 ("escalations entry"); the check cannot pass on a correct edit. Fix: allow those two lines.
- M-2 Task 6: its acceptance search allows `entry` only in the owner-decision sentence, but PROVENANCE.md:84 (and the plugin twin) say "the never-as-worker entry". Fix: allow that use.
- M-3 Task 15: its search allows `entry` hits only in removal tests, but tests/skills/test_closeout_protocol.py keeps unrelated hits at lines 293-308, 2223 and 4096-4102. Line 1611 is not a hit. Fix: narrow the search terms and name the allowed hits.
- M-4 Task 14: its run `-k "check or result_template or entry or why_token"` also selects seven parametrized not-merged cases (lines 4547-4576, 4604-4617, 4630-4659, 4662-4695) that only Task 15 removes; after Task 1 they fail. Fix: move their removal into Task 14 or drop the bare `entry` term.
- M-5 Tasks 1, 14 and 16: Task 1 deletes settle.sh line 1161, which tests/skills/test_worker_contract.py:4308-4312 lists as a classified line; test_classification_table_has_no_stale_entries (line 4320) then fails. No task edits that file and the Task 16 gate does not run it. Fix: delete that key, check the neighbouring closeout keys, and add the file to the Task 16 gate.

### Medium (4)

- M-6 Item-count leftovers no planned search finds: SKILL.md:72 "three item fields", SKILL.md:91 "the other two items", design doc lines 182, 237-238, 500.
- M-7 Task 14 points at `_settle_why_tokens` for the 18-to-16 count; the second pin is at test line 3835.
- M-8 Line numbers and hit sets hold at HEAD 8ba750f63 only (behind origin/integration); Task 16 says two files are not held here, but they exist and only their closeout text is absent. Re-run the searches and the full tests after the rebase.
- M-9 SKILL.md step (d) must keep the pinned phrase "never changes the `ISSUE` line" (tests at 4490-4491) when "the entry" is dropped; Task 5 prescribes no wording.

### Notes (3)

- M-10 Interim mismatch between Task 2 and Task 3 (pattern `both`, table still `all three`).
- M-11 The Task 16 grep over plugins/superclaude is clean only because no coordinator copy exists there today.
- M-12 Task 16 does not say its `./artifacts/` path is relative to the plan package.

Rejected: a first-pass worry that `make sync-dev` needs a pre-existing mirror (Makefile:109-121 creates it).

## Deviations (UC-1 has no diff): none.

## Grounded vs inferred

Citations: 32 total, 32 re-Read, 0 file:line citations failed, 3 claim fragments dropped and corrected (a wrong statement in M-8 and two stale notes). Inferred-tagged: 0.

## Grounding and degraded components

- degraded_components: codegraph (graph:stale, floor Grep/Read used), env-aliases n/a, panel (ExclusionExhausted tier5a: legacy reviewer rotation ran), t2_model_class_diversity degraded (executor class excluded, 2 reviewers), t2_vendor_diversity single, executor-calibrator partition degraded (both sonnet class), adversarial base scoring inline (single evaluator), Round 2 skipped by unanimous agreement, reviewer 2 self-reported a model that does not match the requested class (identity_mismatch_suspected).
- Round 2.5 invariant probe found three HIGH items that the debate had not examined (M-4, M-5 and the Task 16 gate); they were verified by the orchestrator and added to the verdict.

## Why partial

Citations dropped (3 fragments) and the degraded components above. The findings themselves are grounded.

## Recommendation

The routing rule (`remediate.py route --blocking 5 --label-high 0 --medium 4 --regenerations 0`) printed `regenerate`: five blocking findings is above the surgical limit of three. Workflow Wave 4R therefore builds one replacement package from the old source plus these findings, archives the old package, and has the new plan reviewed again.
