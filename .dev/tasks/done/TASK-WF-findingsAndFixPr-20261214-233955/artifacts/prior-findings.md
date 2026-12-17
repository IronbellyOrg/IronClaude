# Reflect report (pre-execution) for plan TASK-WF-findingsAndFixPr-20261214-222106

Mode: pre. Spec: .dev/tasks/to-do/TASK-WF-findingsAndFixPr-20261214-222106/source.md. Plan: .dev/tasks/to-do/TASK-WF-findingsAndFixPr-20261214-222106/TASK-WF-findingsAndFixPr-20261214-222106.md.
Input hashes (sha256): source.md 7e21fbfd3b25ecc4c849f04926169d3396b2d281d53cb8e9c87c202e3829f730; plan 0f83c1050649dca8eed1aef457768260913255ccdcf51302d81491a99b16566c. The plan hash is the one both reviewers read: the orchestrator added two Constraints bullets after the Wave 0 snapshot and before any brief was written (artifacts/input-snapshot.wave0.yaml holds the earlier hash). The hashes were unchanged from the refreshed snapshot to the end of the run (`input_drift_detected: false`).

## What was run, and what was not (read this first)

- Tier 1: Pass 1 found no labeled ids; Pass 2 gave 30 quote-pinned inferred rows (artifacts/coverage-matrix.json); the mechanical match maps 25 of 30 (coverage_pct_union 0.8333; coverage_pct null). The five unmapped rows are covered in substance (Constraints or wording misses). Because the labeled count is 0 and the inferred count is 30, the sparse-labeling guard (`coverage_degraded: parsed-sparse`) forbade the Tier 1 stop. The blind calibration of the first-pass card (sonnet) gave C = 0.63, below 0.85, so the rubric escalated as well.
- Tier 2: the panel engine could not be used (rule D4: with this session's class excluded, the anchor slot is empty), so the legacy rotation ran with two reviewers of the fixed read-only `reflect-reviewer` agent: reviewer 1 on the haiku alias (analyzer lens), reviewer 2 on the opus alias (qa lens). Reviewer 1 reports it is an OpenAI GPT-based assistant, so its identity is unverified (the alias maps to a gateway model). Both cards were saved and blind-calibrated by a sonnet instance (C = 0.85 and 0.88; every cited line the calibrators checked held).
- The merge ran through `sc-adversarial-protocol` (a subagent invoked it with `--compare`): `merge_method: adversarial`, convergence 0.952381 (20 of 21 points agreed), status BLOCKED_BY_INVARIANTS because two high-severity items of the invariant probe were never debated (INV-001 became F-17; INV-002 is folded into F-01). Judge identity unknown (the skill's contract names none), so `judge_identity: unknown`. 17 merged findings (artifacts: adversarial/merged-output.md and adversarial/merged-verdict.yaml).
- The evidence validator (a separate agent) re-read 97 citations of the merged findings: 95 verified, 0 dropped, 2 with a wording caveat (below).
- NOT done: no test or command was run by any reviewer or by the merge; every "fails" statement comes from reading code. The memory write of section 6.3 was skipped (it would change a tracked docs file). `metrics.json` was not written.
- Independence: the orchestrator wrote the plan; both reviewers were fresh contexts that did not see the author's reasoning, and the executor class (sonnet) was excluded from the reviewers.

## Verdict

FAIL. Three Blocking findings, agreed by both cards (F-01, F-02, F-03). Status of this run: partial (invariant-blocked convergence, judge unknown, one grade dispute).

## Merged findings

Full evidence, sources and corrections: .dev/reflect/pre-findingsAndFixPr-20261214222708/adversarial/merged-output.md. "Verified" below means the evidence validator re-read the citations.

### Blocking

- F-01. Blocking (Safety), Task 11. The runbook check runs the real watcher (`engine tick --module coord_watch`) before the owner's go for the wake. That command has no dry-run mode (src/superclaude/cli/engine/cli.py:38-57), a first scan with an outstanding decision builds a bootstrap announcement (src/superclaude/cli/coord_watch/changes.py:186-191) that is sent, and it also runs the full sweep. Correction: a read-only check (`git -C <checkout> remote get-url origin` plus `orca orchestration run-list --json` showing exactly one Run whose objective starts with `COORD-<RepoName>`, with the matching rule stated), no `engine tick` before the go, and rewrite the Task 11 body and the acceptance line that names a command in `engine/cli.py`. Verified.
- F-02. Blocking (Decision), Tasks 5 and 6. Task 5 adds `read_runner` to the watcher's policy file, which breaks the inventory test at tests/engine/test_callsite_inventory.py:178, yet Task 5's own acceptance says the call-site tests must not fail; the plan moves that update to Task 6. Correction: move the expectation and the file name into Task 5. Verified.
- F-03. Blocking (Decision), Tasks 6, 7 and 10. The lookup returns `unreadable` with under 30 s left, Task 7 turns it into `run_mismatch` before `pending.tick`, and the existing test at tests/coord_watch/test_module.py:143-151 (5 s left, expects `send_uncertain` and a kept slot) would fail, with no time rule stated. Correction: state the rule (under 30 s ends `run_mismatch`, message "not enough time left", no send, no state change), name and rewrite that test, keep the send-skip coverage at the sender level (tests/coord_watch/test_send.py:144), and widen the Task 10 definition of `run_mismatch`. Verified.

### Medium (repaired by the plan workflow in its one Medium pass)

- F-04 (Task 7). A second existing test, tests/coord_watch/test_module.py:255-285, patches every process start to fail and asserts one call; the new git read breaks it. Name it and say what it must allow. Verified, except that "replaces the fixture's origin-read stub" is a forecast of the plan's own fixture change (validator caveat).
- F-05 (Tasks 1, 2, 9). Task 1's Run `created_at` fallback is an undeclared fourth departure and can drop a Run the source's fallback keeps. The two cards differed (Blocking vs Medium); the merge resolved it to Medium by calibrated weighting. Drop it or declare it.
- F-06 (Tasks 6, 7). The lookup checks time before the git read, not just before the 30 s Orca read, and the spec line "inside the watcher's 60 s" has no acceptance check. Recheck before the Orca read and add a clock test. Verified, except that the "70 s" worst case is a need, not time that passes (validator caveat); the real worst case is a skipped send, retried next tick.
- F-07 (Task 7). The lookup runs only for a valid scan (declared departure 3), so an invalid scan with a pending slot still resends it without any lookup. The departure is not strictly necessary (`ingest` already receives `ctx`). The owner picks one behaviour and a test pins it.
- F-08 (Task 7). `Unusable(RUN_MISMATCH, <kind>)` leaves no path for the lookup's message to the payload; carry both in `detail` and assert it for the three failures.
- F-17 (Tasks 2, 9; raised only by the invariant probe, not debated). The live-worktree exception does not protect a Run held in by an unfinished Task: `build_ledger` fetches workers only for Runs not already in (src/superclaude/cli/sweep/ledger.py:329-338), so such an entry has reasons `["unfinished_task"]` and no live worktree id and drops after 7 idle days even with live workers. Either fetch workers for every candidate or reword the exception in Constraints, Task 2 and Task 9, and add a test with that entry shape.

### Notes (recorded, not repaired)

- F-09 Task 7 mutation check: name the "coordinator Run absent from `scope.runs`" test as the one it must fail.
- F-10 Task 2: update the comment at src/superclaude/cli/sweep/ledger.py:52-53.
- F-11 Task 8: update the docstring of src/superclaude/cli/sweep/contract.py (it says it imports only `report`).
- F-12 Task 8: sort `sources` with a key that orders `None` safely.
- F-13 Tasks 10, 11: add "Depends on: Task 3, Task 9" (only Task 10 cites the ledger guide; validator caveat).
- F-14 Task 8: absent or non-list `rows`, `sources`, `notes` pass through unchanged (tests/sweep/test_quiet_publication.py:280-286).
- F-15 Task 7: filtering `run-list` out of the engine test log weakens the no-extra-command pin; check every call against the combined policy and assert one `run-list` per tick.
- F-16 Task 6: list the second git read in `target.py` in Constraints as a necessary departure from source.md:137-141.

Coverage-matrix notes: INF-003, INF-017 and INF-018 matched the wrong task by the mechanical rule (Tasks 2, 4/6 and 5 hold them); source.md:146 ("inside the watcher's 60 s") has no matrix row and no acceptance check (see F-06).

## Counts

finding_counts: blocking 3, label_high 0, medium 6, note 8.

## What was not verified

No test ran. The 12 other Medium items of the invariant probe (invariant-probe.md) were not independently re-verified and are not findings. Whether the gateway's haiku alias really runs the model reviewer 1 names is unknown.
