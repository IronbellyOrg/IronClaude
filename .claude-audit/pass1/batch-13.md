# Batch 13 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/run_ledger/fixtures/run_create_stdout.json` — raw `orca orchestration run-create` output captured 2026-11-26; no loader found (pattern `run_create_stdout` in src/, tests/, docs/, scripts/, plugins/, .github/: 0 hits); same payload is embedded in `posttooluse_run_create.json`; only `.dev/` history names it.

## Keep (verified legitimate)

- `tests/review/grader_eval/studies/grader-eval-1438-2/shipping.json` — committed shipping figures of the current grader study (referenced by: tests/review/test_grader_evaluation.py:1306)
- `tests/run_ledger/fixtures/posttooluse_run_create.json` — recorded hook payload for the run-ledger hook test (referenced by: tests/run_ledger/test_hook.py:75)
- `tests/skills/decide/fixtures/counterexample.json` — invented bad-card fixture for the Decide suite (referenced by: tests/skills/test_decide_pipeline_suite.py:252)
- `tests/skills/decide/fixtures/exemplar-replay.json` — invented replay fixture for the Decide suite (referenced by: tests/skills/test_decide_pipeline_suite.py:197)
- `tests/skills/decide/fixtures/manifest.json` — sha256 list of the four Decide fixtures (referenced by: tests/skills/test_decide_protocol.py:55, folder `iterdir` check against the manifest)
- `tests/skills/decide/fixtures/owner-chat.txt` — invented owner chat message fixture (referenced by: tests/skills/test_decide_protocol.py:73)
- `tests/skills/decide/fixtures/record.md` — invented decision record fixture (referenced by: tests/skills/test_decide_protocol.py:69)
- `tests/skills/fixtures/api_error_halt/PROVENANCE.md` — says where the five capture files came from (companion of the fixtures loaded at tests/skills/test_api_error_detection_run.py:24; no code opens it by name)
- `tests/skills/fixtures/api_error_halt/failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl` — transcript of the failover session (referenced by: tests/skills/test_api_error_detection_run.py:26)
- `tests/skills/fixtures/api_error_halt/failover-inflight.pty` — raw terminal bytes, request in flight (referenced by: tests/skills/test_api_error_detection_run.py:29)
- `tests/skills/fixtures/api_error_halt/halt-after.pty` — raw terminal bytes after the retry (referenced by: tests/skills/test_api_error_detection_run.py:28)
- `tests/skills/fixtures/api_error_halt/halt-before.pty` — raw terminal bytes of the API error screen (referenced by: tests/skills/test_api_error_detection_run.py:27)
- `tests/skills/fixtures/api_error_halt/halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl` — transcript of the halt session (referenced by: tests/skills/test_api_error_detection_run.py:25)
- `tests/skills/fixtures/coordinator_return/early_stop.md` — sample coordinator result block, stopped early (referenced by: tests/skills/test_coordinator_return_contract.py:77)
- `tests/skills/fixtures/coordinator_return/normal.md` — sample coordinator result block, normal finish (referenced by: tests/skills/test_coordinator_return_contract.py:69)
- `tests/skills/fixtures/issue_create/issue-438.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded by number at :55)
- `tests/skills/fixtures/issue_create/issue-702.json` — sanitized issue body, half of the 702/723 pair (referenced by: tests/skills/test_issue_create_kinds.py:55, f-string `issue-{number}.json`; 702 named at :41)
- `tests/skills/fixtures/issue_create/issue-721.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded at :55)
- `tests/skills/fixtures/issue_create/issue-722.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded at :55)
- `tests/skills/fixtures/issue_create/issue-723.json` — sanitized issue body, half of the 702/723 pair (referenced by: tests/skills/test_issue_create_kinds.py:55, f-string `issue-{number}.json`; 723 named at :41)
- `tests/skills/fixtures/issue_create/issue-771.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded at :55)
- `tests/skills/fixtures/issue_create/issue-834.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded at :55)
- `tests/skills/fixtures/issue_create/issue-848.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded at :55)
- `tests/skills/fixtures/issue_create/issue-881.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded at :55)
- `tests/skills/fixtures/issue_create/issue-899.json` — sanitized issue body, distractor (referenced by: tests/skills/test_issue_create_kinds.py:44, loaded at :55)
- `tests/skills/fixtures/issue_create/new-from-723.md` — draft description used as the new issue in the duplicate test (referenced by: tests/skills/test_issue_create_kinds.py:59)
- `tests/skills/fixtures/iteration_plan_return/early_stop.md` — sample iteration-plan result block, stopped (referenced by: tests/skills/test_iteration_plan_return_contract.py:83, loaded by name at :78)
- `tests/skills/fixtures/iteration_plan_return/normal.md` — sample iteration-plan result block, complete (referenced by: tests/skills/test_iteration_plan_return_contract.py:83, loaded at :78)
- `tests/skills/fixtures/iteration_plan_return/partial.md` — sample iteration-plan result block, waiting (referenced by: tests/skills/test_iteration_plan_return_contract.py:83, loaded at :78)
- `tests/skills/fixtures/precedent/session_cut.jsonl` — cut session transcript of agent spawns (referenced by: tests/skills/test_issue_precedent.py:2320)
- `tests/skills/fixtures/review_brief_t07_original.txt` — byte copy of an original review brief (referenced by: tests/skills/test_review_prompt_overrides.py:78)
- `tests/skills/fixtures/review_brief_t09_original.txt` — byte copy of an original review brief (referenced by: tests/skills/test_review_prompt_overrides.py:78)
- `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl` — 8 real review claims for the stop-rule replay (referenced by: tests/skills/test_stoprule_script.py:2129)
- `tests/skills/fixtures/stoprule/ctl-r1/review3-expected.json` — expected anchored/late-found mark per claim (referenced by: tests/skills/test_stoprule_script.py:2148)
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v2.md` — spec version 2 of the replayed review (referenced by: tests/skills/test_stoprule_script.py:2106)
- `tests/skills/fixtures/stoprule/ctl-r1/spec-v3.md` — spec version 3 of the replayed review (referenced by: tests/skills/test_stoprule_script.py:2107)
- `tests/skills/fixtures/stoprule/spec-panel-armb-base.md` — frozen copy of the spec-panel command used as a baseline (referenced by: tests/skills/test_spec_panel_stoprule.py:24)
- `tests/skills/iteration_clickup/fixtures/config/team-example.json` — sample ClickUp team config (referenced by: tests/skills/iteration_clickup/test_config.py:10)
- `tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json` — sample published handoff story list (referenced by: tests/skills/iteration_clickup/test_plan.py:52, folder read by `read_handoff`)
- `tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json` — invented shape of the Iteration 4 plan (referenced by: tests/skills/iteration_clickup/planrun.py:14)
- `tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json` — expected ClickUp items (referenced by: tests/skills/iteration_clickup/test_preview_iteration4.py:32)
- `tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json` — scrubbed preview record (referenced by: tests/skills/iteration_clickup/test_preview_iteration4.py:25)
- `tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md` — scrubbed preview text (referenced by: tests/skills/iteration_clickup/test_preview_iteration4.py:28)
- `tests/skills/iteration_plan/fixtures/recorded/issue-web-12.json` — scrubbed GitHub issue read (referenced by: tests/skills/iteration_plan/test_gh.py:123, and the folder glob at test_gh.py:339)
- `tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json` — shape of the Iteration 4 plan for the replay (referenced by: tests/skills/iteration_plan/replay_data.py:16)
- `tests/skills/iteration_plan/fixtures/recorded/repo-web.json` — scrubbed GitHub repository read (referenced by: tests/skills/iteration_plan/test_gh.py:100)
- `tests/skills/iteration_plan/fixtures/team-sample.json` — sample team file (referenced by: tests/skills/iteration_plan/conftest.py:134)
- `tests/swarm/fixtures/bare_review_v1/basic_findings.raw.txt` — sample reviewer output with findings (referenced by: tests/swarm/test_bare_review_parity.py:163)
- `tests/swarm/fixtures/bare_review_v1/freeform_fallback.raw.txt` — sample reviewer essay for the fallback path (referenced by: tests/swarm/test_recipe_bare_review.py:59)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the three `.pty` files are raw terminal bytes and were checked by reference only, not read; the four `.jsonl` files were read as the first 160 characters of each line; no test was run.

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
