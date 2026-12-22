reviewer: 2
persona: qa
model_class: opus
reviewer_model_self_report: claude-gw-tier1a gateway alias (a Claude model; I cannot see the exact model id behind the alias)

All paths below are relative to /home/coder/workspaces/worktrees/IronClaude/issue-821. PLAN is .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md and SPEC is .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md.

## Findings

- R2-F1 | Blocking (Missing) | No task runs the final checks the spec requires. These are the combined `uv run pytest tests/issue_watch tests/issue_pipeline -v`, `make lint` and `make test`, plus the rule that any failure that remains is shown to fail the same way on a clean `origin/integration`. Tasks 2, 5, 6, 7 and 8 have no run command at all. The 23 new tests in Tasks 2, 5 and 6 and the new test in `tests/issue_pipeline/test_discover.py` are never required to pass. Affected action: closing the plan and Tasks 2, 5 and 6. Both targets exist in the Makefile (`lint:` runs `ruff check .`, `test:` runs `uv run pytest`). | If left, the plan can be marked done with failing new tests or a ruff error. | SPEC:251 "(7) lint and full test run"; SPEC:240 "then `make lint` and `make test`"; PLAN:79 "the existing cycle tests still pass: `uv run pytest tests/issue_watch/test_cycle.py -q`" (the last run command in the plan)
- R2-F2 | Blocking (Decision) | Task 4's code, taken literally, drops the result of `prune_consumed_log`. Today that result goes into `self.doc`, not into the local `doc`. Task 4 then calls `trim_store(doc, ...)` and assigns `self.doc = doc`, so the pruned document is replaced by the unpruned one. The existing test `test_a_saving_cycle_prunes_the_consumed_log__design_7_5` (tests/issue_watch/test_cycle.py:4989) would then fail, and Task 4's own check "the existing cycle tests still pass" cannot be met as written. Affected action: the Task 4 edit to `_commit_store`. The spec section 3.3 step 2 has the same wording. | If left, the Task 4 run fails, or a careless fix stops the 24-hour pruning of `consumed_log`. | src/superclaude/cli/issue_watch/cycle.py:2164 "self.doc = record.prune_consumed_log(doc, now)"; PLAN:73 "Call `doc, removed, size = record.trim_store(doc, keep, now)`, assign `self.doc = doc`"
- R2-F3 | Blocking (Decision) | Task 8's checks do not test the issue-line rule. The task text says the issue is named on exactly one line and that no close, fix or resolve word appears. The checks only ask that the file "holds the `Refs` line", so a body that also contains `Fixes #821`, or two lines naming the issue, still passes. Affected action: the Task 8 check on `./artifacts/pr-body.md`. | If left, a wrong body passes its check, and a closing keyword could close issue 821 even though two of its three criteria are not delivered. | SPEC:244 "names issue 821 on exactly one line ... never `Fixes`"; PLAN:134 "holds the `Refs` line, the verbatim sentence and the three limits"
- R2-F4 | Blocking (Missing) | The spec's delivery notes name two follow-ups that are named but not filed. Task 8 names only the first one, the durable completion record. The second, per-issue audit lines if the owner wants them, appears in no task and no check. Affected action: the Task 8 PR body. The fix is one sentence. | If left, the PR body leaves out a follow-up the spec requires it to name. | SPEC:246 "and per-issue audit lines if the owner wants them"; PLAN:131 "It names, without filing, the follow-up of a durable completion record"
- R2-F5 | Medium | The failed-save check "logs no warning" cannot tell good placement from bad if it reads `audit.jsonl`. When a save fails, `_conclude` writes no lines at all, because it raises before appending. Only `res.lines` holds `self.lines`. The check passes with or without the after-save placement unless it names `res.lines`. The spec's stated behaviour still holds either way, so this is Medium. | If left, the test of the warning's placement guards nothing. | src/superclaude/cli/issue_watch/cycle.py:2221 "raise OSError(\"state_dir_unwritable\")  # stderr only (FR-020)"; cycle.py:2235 "lines=lines,"; PLAN:95 "keeps the old bytes, ends with `state_dir_unwritable` and logs no warning"
- R2-F6 | Medium (consumer-unknown) | Task 8 is tagged `Covers: REQ-821002, REQ-821003`. Those are the issue's W14 filesystem check and W15 runbook rewrite, which the plan's own Constraint excludes. Task 8 only writes a sentence saying they are not delivered. I found no `Covers:` reader in the implement protocol (the grep of `~/.claude/skills/sc-implement-protocol` found only an unrelated table row), so nothing I can find depends on the tag. | If left, coverage counts overstate delivery. | PLAN:129 "Covers: REQ-821002, REQ-821003"; PLAN:19 "no state-folder filesystem check and no runbook rewrite"
- R2-F7 | Medium | The issue criterion warns that pruning must not drop an entry the in-flight cap still counts. No line in the plan answers it. No such cap exists today (per the Tier 1 search), so nothing breaks now. | If left, a later in-flight cap gets no warning that trimmed `failed` entries vanish. | SPEC:269 "pruning must not drop an entry that still counts"; PLAN:19 "no in-flight cap"
- R2-F8 | Note | After the count changes from 79 to 80, the test name `test_reasons_pin_79_names__ac14_fr020_nfr006` still says 79. The plan edits lines 42, 259, 260 and 263 but not line 258. | Only the name is stale. | tests/issue_watch/test_audit.py:258 "def test_reasons_pin_79_names__ac14_fr020_nfr006():"
- R2-F9 | Note | "Patch `write_prepared_bytes` to raise" needs two details. The function is imported inside `save`, so the patch must target `superclaude.cli.swarm.atomic`, and it must raise `OSError`, which is the only error `_commit` catches. The existing `FailingStore` (test_cycle.py:5930) is a ready alternative. | If left, the first attempt may patch the wrong module and the test errors. | src/superclaude/cli/issue_watch/record.py:450 "from superclaude.cli.swarm.atomic import write_prepared_bytes"
- R2-F10 | Note | UNVERIFIED estimate: the mixed-store test may be tight against the limit. By my count from `entry_raw`, an entry is about 620 bytes. 1,200 `claimed` entries plus 50 each of about nine protected kinds come close to 1 MiB, so "result under the limit" holds only with about five kinds. The test should assert its own size after the trim. | If left, the test may need its counts tuned. | PLAN:46 "asserts the result is under the limit"

## Checked and sound

- Test lists: test_record.py has 12 tests (2 in Task 1, 10 in Task 2), test_cycle.py has 12 (6 in Task 5, 6 in Task 6), plus one in test_discover.py and one in test_audit.py. Every name matches the spec table (SPEC:215-234) with the `__w13` suffix.
- The pinned numbers are real: `EXPECTED_NAMES` holds 79 names (test_audit.py:44-122), the 79s are at lines 42, 259, 260 and 263, `approvers_stale` sits at lines 121 and 204 and at audit.py:126, the exit check is at test_cycle.py:1219, and the issue 900 model test is at line 967.
- The named helpers exist at the stated lines: `_run` 1882, `_seed_doc` 3108, the lock test 2170, `_claimed_run` 6335, `gate_open` 8417, `_warnings_of` 9585. Every test file named in a run command exists.
- `FileStore.save` is at record.py:448-456. Its validation allows a non-ASCII `launch_login` (record.py:205-206) and any absolute `launch_cwd` (record.py:209), so the escaping check and the byte padding both work.
- The tombstone and `pending_orphan` entries both end as `already_dispatched` (cycle.py:1631-1644), so Task 6's first check can be met.
- The design document citations hold: T-15 is at line 508, the section 7.4 title is at line 490, FU-11 is at line 905, and `approvers_stale` is in the setup reason table at line 622. The PR sentence matches REQ-W13-018 word for word, and the three limits match REQ-W13-019.
- No other test pins the reason count. test_names_match_watcher.py and test_dispatch.py check membership only.

## Disagreements with the Tier 1 card

- F-03 (no final checks): confirmed, regraded from Medium to Blocking (Missing). Spec 9 step 7 and section 7.3 name the step, and it is absent.
- The Tier 1 Medium on Task 4 dropping the prune result: confirmed, regraded to Blocking (Decision). The existing test at test_cycle.py:4989 makes Task 4's own check fail as written.
- F-02 (failed-save check): confirmed Medium. The mechanism is cycle.py:2220-2221, and checking `res.lines` fixes it.
- F-04 (Covers tags): confirmed Medium, tagged consumer-unknown.
- F-09 (in-flight cap): confirmed, regraded from Low to Medium.
- Tier 1 missed R2-F3 (the issue-line rule is not checked) and R2-F4 (the per-issue audit-line follow-up is missing).

I did not check docs/designs/issue-watcher.md beyond lines 488-509 and 903-905, and I ran no code. R2-F10 rests on a hand count of bytes per entry.

orchestrator_note: every `SPEC:<n>` citation in this card is relative to the copy of the spec embedded in the reviewer brief; the real line in `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md` is n minus 43 (for example SPEC:251 is source.md:208, SPEC:246 is source.md:203, SPEC:244 is source.md:201, SPEC:240 is source.md:197, SPEC:269 is source.md:226, SPEC:215-234 is source.md:172-191). The quoted text matches at the corrected lines.

## Calibration (blind, class sonnet, appended by the orchestrator)

```yaml
calibration:
  calibrator_class: sonnet
  calibrator_diversity: full
  citation_grounding: 0.78
  coverage_completeness: 0.80
  deviation_classification_clarity: 0.65
  risk_surface_coverage: 0.80
  recommendation_actionability: 0.78
  C: 0.76
  calibrator_notes: plan and source citations held; SPEC line numbers off by 43 (corrected above); R2-F4 overgraded Blocking (a one-sentence omission, Medium fits); R2-F2 probably overgraded (the plan text is ambiguous, Task 4's own check would catch it); R2-F9 line 5930 is not the FailingStore definition (used at test_cycle.py:5885 and 5916); lint target also runs lint-architecture before ruff
```
