persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b

# Reflect Reviewer card: Tier 2 reviewer 1 of 2 (UC-1, pre-execution, analyzer lens)

## What I checked

I read the brief, the plan, `source.md` and the merged requirements (MR) sections 1.2 to 1.5, 2.2, 3, 5, 6, 7 and 8.

I checked the plan's claims against these repo files:
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`: `route`, `_cmd_route`, `mark`, `place`, `main`, `_count`, `_key_idx`, `_tasks`, `_check_tree`.
- `refs/remediation.md`, `SKILL.md` (lines 90-118) and `refs/return-contract.md`.
- `src/superclaude/commands/workflow.md`, `docs/user-guide/commands.md:829`, `src/superclaude/agents/workflow-reviser.md`, `src/superclaude/output-styles/pragmatic.md:316-325` and the eleven S2 copies.
- `src/superclaude/core/WORKER-CONTRACT.md:325`.
- The tests: `test_workflow_remediation.py` (lines 1-200, 625-710, 1080-1200), `test_review_severity_rule.py`, `test_implement_severity_static.py`, `test_review_severity_mapping.py`, `test_worker_contract.py:4585-4650`, `test_workflow_reviser_readonly.py` and `test_workflow_command.py:93-103`.
- `document_review_loop_prompts.md:36-76`, the reflect `SKILL.md` panel steps and `cli/review/findings.py` and `findings_v2.py`.

I did not run anything.

**What holds.**
- The line numbers in Tasks 1 to 18 are correct. This covers the constants at lines 36 and 68, `route` at 71-112, `_cmd_route` at 125-136, `_read_regenerations` at 587, `mark` at 656 and `place` at 702-764.
- The route subparser at 1318-1334 and the place subparser at 1347-1359 are correct. So are the `refs/remediation.md`, `SKILL.md` and `refs/return-contract.md` line numbers.
- The eleven S2 line numbers in Task 15 and the tests' line ranges are correct.
- Plugin twins exist only for the six files Task 18 names.
- The five scenario sequences in Task 7 walk correctly through rows R1 to R9.
- The R1 to R9 text in Task 3 matches the spec.
- The pins on S2, the Medium bullet and O8 stay green under the planned edits.

**Tier 1 leads.** G1, G2, G4 and G6 are confirmed. G3 and G5 are confirmed as Medium, and I merged G5 into F6. I added F3, F4, F8, F9, F10 and F11 on top of the leads.

## Findings

**F1 (Blocking, Decision): Task 5 contradicts itself, and its byte-identical check has no baseline.**
- Plan line 91 adds `- route: <surgical|medium>` to the revision log for every `place` call.
- Plan line 94 requires the default route to write package files byte-identical to today's.
- `place` today builds `revision-log.md` with no route line (`remediate.py:750-757`). The spec says `--route surgical` writes today's bytes (`source.md:24`, `source.md:185`).
- Following both lines, the byte-equality test cannot pass. The affected action is the `place` default-route behaviour and its test.
- The plan also never says to capture a golden output of today's `place` before Task 5 edits it. Without one, "today's bytes" cannot be checked.
- Fix: add the route line only for `--route medium`, or drop the byte-identical claim, and record a baseline first.

**F2 (Blocking, Decision): Task 12's acceptance cannot pass at the point it is stated.**
- Plan line 191 adds `test_workflow_wording_states_the_medium_pass`. It asserts new text in `output-styles/pragmatic.md` S2 and the Medium bullet.
- Only Task 14 writes that text (plan lines 219-224, Phase 7). Task 12 depends on Tasks 8 to 11 only (plan line 189).
- Plan line 194 says the whole test file passes after Tasks 3 to 11. An executor running Task 12 in order sees a failing test.
- Fix: add `Depends on: Task 14` to Task 12, or move that test into Task 14.

**F3 (Blocking, Decision): Task 13's "existing reviser tests pass unedited" cannot pass.**
- `tests/agents/test_workflow_reviser_readonly.py:52-55` asserts the plugin copy of `workflow-reviser.md` is byte-equal to the source.
- Task 13 edits the source (plan lines 206-210). The plugin copy is refreshed only in Task 18 (plan line 267).
- After Task 13 that existing test fails until Task 18. The affected action is Task 13's acceptance run.
- Fix: refresh the twin inside Task 13, or move the existing-tests check to Task 18.

**F4 (Blocking, Decision): Task 6 reads only the `findings-v1` block, but Wave 4's default engine writes `findings-v2`.**
- Plan line 105 pins `medium-ids` to the `findings-v1` block of `document_review_loop_prompts.md:57-67`, including its `anchor` field.
- Reflect's default engine is `panel`, and every card carries a `findings-v2` block (`sc-reflect-protocol/SKILL.md:351-356`).
- `findings-v2` accepts a line with no `anchor` when valid `citations` are present (`cli/review/findings.py:35-36`, `:149-155`).
- On such reports the planned parser returns "missing findings block" and an unreadable count. The Medium pass then skips with an `unresolved` line, so the REQ-1319003 route never runs. Anchor-based dedupe and `stale` also cannot work on anchor-less lines.
- The only block fixed by the plan's own source is `findings-v1`. I did not verify whether a legacy-path `REPORT.md` contains a block. The Deviations table is the legacy `Medium:` carrier, and the plan does not say how to read it.
- Fix: Task 6 must accept both fence names, fall back to `citations[].quote` when `anchor` is absent, and name the report format it parses.

**F5 (Blocking, Missing): the plan carries none of the spec's risks or pull-request notes.**
- `source.md:211` says "Risks that the plan must carry". `source.md:213-214` (OQ-1, OQ-2), `:217` (the follow-up issue for the `gate` gap) and `:218` (issue 905) are to be named in the pull request.
- A search of the plan finds no risk section and no OQ, 905 or follow-up-issue text.
- Task 17 records only the dispositions of wording copies. Constraint line 23 mentions the scope clearance, which is OQ-4.
- Fix: add a risks section, and a task step naming OQ-1, OQ-2, the `gate` follow-up and issue 905 in the pull request.

**F6 (Blocking, Missing): the spec's final verification and one failure-injection case are absent.**
- `source.md:207` lists `uv run pytest tests/skills tests/agents -q`, `make lint`, and a run of eight named test files. Task 18 (plan lines 272-274) runs three test files, `make verify-sync` and `make sync-dev`.
- `make lint` appears nowhere in the plan. The full `tests/skills` and `tests/agents` run is never done.
- MR 8 says `tests/skills/test_review_loop_extension.py` is updated only if its wording scan hits. Nothing in the plan runs it.
- Task 7's failure-injection list (plan line 121) omits "an all-ids-rejected pass runs `release` with no placement and no final review" (`source.md:188`, MR line 332). That case should also be added.

**F7 (Medium): the spec's order "tests first (red)" is not followed.**
- `source.md:207` and MR line 346 put the tests first.
- The plan puts `remediate.py` in Phases 1 to 3 and the whole-sequence tests in Phase 4.
- Task 7's acceptance, "the scenario test fails on the code before Tasks 3 to 6" (plan line 124), cannot be shown, because Task 7 runs after those tasks.

**F8 (Medium): old text stays in `refs/remediation.md` that contradicts the new rule.**
- `remediation.md:83` still says the counter is put on the new package "when `route` reads it" and that the final call "repeats these flags unchanged". Line 88 still says that call repeats the link flags.
- Task 9 (plan lines 151-153) makes `route` ignore `regenerations`. It also repeats the link flags only when the final package is the regenerated package (`source.md:136`, MR lines 216 and 303).
- MR line 302 leaves line 83 unchanged because the test at `test_workflow_remediation.py:1158-1169` pins it. That test also pins "repeats the link flags unchanged" in section 6.
- Task 12's update list (plan line 191) does not name that test. It also does not say how to reconcile the pinned lines with Task 10's "no sentence contradicts" acceptance (plan lines 205-206).
- An executor who follows line 88 on a regenerate-then-surgical chain would overwrite `remediation_route` and `supersedes` of a placed package.

**F9 (Medium): Task 3 and Task 4 both claim the old CLI tests.**
- Task 3's acceptance (plan line 67) rewrites the tests at lines 20-185. Task 4 (plan line 81) rewrites the CLI tests at lines 132-185.
- After Task 3 the signature is keyword-only, while `_cmd_route` (`remediate.py:125-136`) still passes old positional arguments until Task 4. Those CLI tests fail between the two tasks.

**F10 (Note): Task 8's `rg` check matches whole-file lines that Task 9 changes.**
- Plan line 143 runs `rg "regenerations <n>|regenerated-already"` on `refs/remediation.md`.
- Lines 84 and 88 still match after Task 8. Task 9 rewrites them.
- The phrase "in the routing text" saves the intent, but the literal command is only clean after Task 9.

**F11 (Note): Task 4 does not say what happens when `route()` raises `ValueError`.**
- `main` catches only `RemediateError` and `OSError` (`remediate.py:1417-1424`).
- A contract with `medium_pass: used` and no `remediation_route` gives `first_review` and `medium_pass_used` together, so `route()` raises `ValueError`.
- The spec requires exit 1 with an `E-REMEDIATE-*` code (`source.md:106`, `:90`). Task 4 does not say how `_cmd_route` turns that into one, so the result would be a traceback.

**F12 (Note): Task 18 has no `Covers:` line (plan lines 265-269).** No REQ is affected.

## Correctness gaps (advisory, non-gating)

None beyond the findings above.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 adds a route line to the revision log yet requires default-route output byte-identical to today's; the log gains a line so the check cannot pass, and no golden baseline is captured first.","refs":["REQ-1319006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":91,"line_end":91,"quote":"The revision log line gains `- route: <surgical|medium>`."},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":94,"line_end":94,"quote":"byte-identical to what it writes today"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":185,"line_end":185}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 adds a test asserting new pragmatic.md S2 text that only Task 14 writes, yet claims the whole test file passes after Tasks 3 to 11; Task 12 does not depend on Task 14.","refs":["REQ-1319002","REQ-1319009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":189,"line_end":194},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":219,"line_end":224}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 13 edits workflow-reviser.md and says existing reviser tests pass, but test_agent_is_bundled_with_the_plugin_byte_for_byte fails until Task 18 refreshes the plugin twin.","refs":["REQ-1319003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":206,"line_end":210},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":267,"line_end":267},{"role":"spec","path":"tests/agents/test_workflow_reviser_readonly.py","line_start":52,"line_end":55}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 6 parses only a findings-v1 block with anchors; the default panel engine writes findings-v2 blocks whose lines may carry citations and no anchor, so real reports read as unreadable and the Medium pass skips.","refs":["REQ-1319003","REQ-1319004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":105,"line_end":105},{"role":"spec","path":"src/superclaude/skills/sc-reflect-protocol/SKILL.md","line_start":351,"line_end":356},{"role":"spec","path":"src/superclaude/cli/review/findings.py","line_start":35,"line_end":36}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The spec says the plan must carry its risks and name OQ-1, OQ-2, the gate follow-up issue and issue 905 in the pull request; the plan has no risk section and no task for these notes.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":211,"line_end":218},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":17,"line_end":25}]}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 18 omits the spec's final verification (make lint, uv run pytest tests/skills tests/agents, eight named test files); Task 7 omits the all-ids-rejected failure-injection case.","refs":["REQ-1319003"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":188,"line_end":188},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":207,"line_end":207},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":121,"line_end":121},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":272,"line_end":274}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The spec orders tests first (red) before remediate.py; the plan edits remediate.py first, and Task 7's 'fails on the code before Tasks 3 to 6' cannot be shown after those tasks ran.","refs":["REQ-1319001"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":207,"line_end":207},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":124,"line_end":124}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"refs/remediation.md lines 83 and 88 stay and say route reads the counter and the final mark always repeats the link flags, contradicting Task 9; the pin test at test_workflow_remediation.py:1158-1169 is not in Task 12's update list.","refs":["REQ-1319002","REQ-1319006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":151,"line_end":153},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":83,"line_end":88},{"role":"spec","path":"tests/skills/test_workflow_remediation.py","line_start":1158,"line_end":1169}]}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 rewrites tests at lines 20-185 including the CLI tests at 132-185 that Task 4 also rewrites; they cannot pass between the tasks because _cmd_route still uses the old call.","refs":["REQ-1319002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":67,"line_end":67},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":81,"line_end":81},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":125,"line_end":136}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 8's whole-file rg for old flags still matches remediation.md lines 84 and 88 until Task 9 rewrites them.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":143,"line_end":143},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":84,"line_end":88}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 does not say how a ValueError from route() (e.g. medium_pass used with no remediation_route) becomes an E-REMEDIATE exit 1; main catches only RemediateError and OSError.","refs":["REQ-1319008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":75,"line_end":75},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":1417,"line_end":1424}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 18 has no Covers line, so it maps to no requirement.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":265,"line_end":269}]}
```

reviewer_model_self_report: I am running as claude-gw-tier1b (Claude, context window 1M).

## Calibration (blind, calibrator class opus)

calibrated_confidence_C: 0.80

```yaml
calibration:
  per_finding:
    F1: 0.88
    F2: 0.70
    F3: 0.80
    F4: 0.65
    F5: 0.80
    F6: 0.75
    F7: 0.75
    F8: 0.80
    F9: 0.85
    F10: 0.85
    F11: 0.70
    F12: 0.90
```
