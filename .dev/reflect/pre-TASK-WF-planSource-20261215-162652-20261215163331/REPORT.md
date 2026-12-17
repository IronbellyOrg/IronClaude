```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.71
citations_total: 79
citations_revalidated: 43
citations_dropped: 2
citations_inferred: 2
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

# Reflect report: plan TASK-WF-planSource-20261215-162652 against its source (UC-1, pre-execution)

> **Citation budget: sampled mode**
> - `citations_revalidated: 43` — size of the re-Read sample (M ≤ 79).
> - `citations_dropped: 2` — drops observed in the sample only. This is the field that gates promotion (§14.5.2 condition 6a); promotion does not apply to this UC-1 run.
> - `citations_dropped_extrapolated: 4` — population-level estimate, `round(2 × (79 / 43))`. Recording-only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Verdict

The plan as written has 3 blocking findings, 5 Medium findings and 2 Notes (`finding_counts: {blocking: 3, label_high: 0, medium: 5, note: 2}`). The report status is `partial` only because the evidence validator dropped 2 citations (listed below); no Grounding Gap exists and `needs_human_decision` is false. This review is advisory for the workflow: it never changes the plan by itself.

Blocking rule used by the merged verdict: a finding is blocking when following the plan's text as written breaks a stated acceptance check or an existing test and the plan names no passing path; it is Medium when the plan names a passing path or the conflict rests on an unverified fact.

Fixing the three blocking findings is not enough for a passable plan: the one-create-template rule (`tests/engine/test_allowlist_asks.py:106-108`), the real `reuseSession` field in an `automations list` reply, and the removal argv shape (`tests/engine/test_allowlist_asks.py:123`) must also be settled (Medium F1/F2/F4 text below).

## Findings

### Finding F1 (Blocking, unpassable-check)

- **Claim:** Task 12 --migrate must recreate the job yet keep a disabled job disabled, but create_args hard-codes --enabled (pinned by 2 tests); ASK_CONTROL allows one create template, the paid harness needs the enabled default, and a later disable step leaves a window.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:186-192` "a job with `reuseSession: false` is recreated with `--reuse-session` and its `enabled` value is not changed to true"; `src/superclaude/cli/asks/net.py:52` ""--enabled","; `tests/asks/test_asks.py:573`; `tests/asks/test_sentinel_pins.py:155`; `tests/engine/test_allowlist_asks.py:106-108`; `src/superclaude/cli/asks/net.py:18`; `tests/paid/harness.py:571`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:209`
- **Merged from:** reviewer 1 F1 (corrected: two pins, interaction effects added)

### Finding F2 (Blocking, contradiction)

- **Claim:** Task 12 reports reuseSession and returns needs-migration when false but never says what a missing key or a missing enabled value means; existing tests compare the whole exists dict on rows with no such key, and the real list reply may lack the field.
- **[INFERRED]** The real `orca automations list --json` reply may carry no `reuseSession` field, in which case every real job reports `exists`, the migration never fires and the tests still pass; `source.md:208` marks only the Orca verbs as unverified, so the field name is an open lookup, not a stated fact.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:186-193`; `tests/asks/test_asks.py:563-566` ""status": "exists","; `tests/asks/test_asks.py:596`; `src/superclaude/cli/asks/net.py:88`; `tests/asks/test_asks.py:609`
- **Merged from:** reviewer 1 F2 (completed with the missing-field and missing-enabled cases)

### Finding F3 (Blocking, unpassable-check)

- **Claim:** Task 11 requires a test asserting --fresh-session is absent, but its acceptance search of src/ and tests/ must find no fresh-session text, so the obvious negative assertion fails the search and the plan offers no way out.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:173-180`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:202`; `src/superclaude/cli/asks/net.py:44`; `tests/asks/test_run_discovery.py:380`; `tests/lifecycle/test_launch_paths.py:281`
- **Merged from:** reviewer 2 F1 (conceded as valid and blocking by reviewer 1's advocate)

### Finding F4 (Medium, unpassable-check)

- **Claim:** Task 12 adds the migration argv to ASK_CONTROL while keeping the harness inventory test true; a [^-].* id pattern admits the harness <arg>, test_allowlist_asks.py:123 refuses a --id remove, and the recreate is not atomic. Blocking if Orca's remove takes --id.
- **[INFERRED]** If Orca's `automations remove` takes `--id` or its ids have no fixed format, this finding becomes blocking; the real verb shape has not been read.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:186`; `tests/engine/test_callsite_inventory.py:496-502` "assert admitted in ([], ["control"]), (argv, admitted)"; `tests/paid/harness.py:618` "self.orca.call("automations", "remove", self.net_id)"; `tests/engine/test_allowlist_asks.py:123`; `tests/engine/callsites.py:197`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:208`
- **Merged from:** reviewer 1 F3 (re-graded Medium by both advocates)

### Finding F5 (Medium, contradiction)

- **Claim:** Task 5 calls the answer function pure and asserts no write, but Task 4 has it write the first-seen record and Task 6 adds waiting-state writes to the decision step; passable only if those writes sit in a separate step such as waiting.py, which the plan offers but does not require.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:87` "A pure function: it writes nothing"; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:95`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:72-77`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:101-107`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:165`
- **Merged from:** reviewer 1 F4 and reviewer 2 F2 (one remedy settled)

### Finding F6 (Medium, other)

- **Claim:** Task 8 gives record and clear no state-dir, projects-dir or lock-path options and no way to find the Coordinator folder from --repo alone, so its tests and the saved-conversation check leave the implementer guessing.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:131`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:136-137`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:117`
- **Merged from:** reviewer 1 F5

### Finding F7 (Medium, other)

- **Claim:** Task 4 leaves the order unstated between 'more than one connected terminal gives ambiguous' and 'a connected terminal with no match gives unknown' when no record exists; the pinned order test does not order rules inside the connected-terminal group.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:72`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:94`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:325`
- **Merged from:** reviewer 1 F6

### Finding F8 (Medium, other)

- **Claim:** The coverage matrix omits requirement-bearing spans of source.md (133-160, 175-199, 323-328), so its coverage figure does not show complete spec coverage; an accounting defect, not evidence that the plan lacks those behaviours.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/reflect/pre-TASK-WF-planSource-20261215-162652-20261215163331/artifacts/coverage-matrix.json:18-440`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:133-160`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:175-199`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:323-328`
- **Merged from:** reviewer 2 F3 (the launch-safeguard overreach removed)

### Finding F9 (Note, missing-requirement)

- **Claim:** Task 9 defers the --help check for owned to Task 10, but Task 10's acceptance has no such check, and both tasks depend only on Task 7, so nothing verifies it.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:149`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:164-167`
- **Merged from:** reviewer 1 F7

### Finding F10 (Note, missing-requirement)

- **Claim:** The spec's follow-up that the script's case-sensitive title test misses COORD-Ironclaude-2 is not in Task 14's content list, so it may never reach the Coder coordinator.
- **Evidence (cited; sampled re-Read, see Evidence validation):** `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:196`; `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md:215`
- **Merged from:** reviewer 1 F8

## Coverage (Step 1B.0, deterministic matrix)

- Parsed requirements: 5 (all five `REQ-` ids matched by exact `Covers:` lines); `coverage_pct` 1.0.
- Inferred requirements: 34; `coverage_pct_union` 0.8718; `S_dev_density` 0.1282; `coverage_degraded: parsed-sparse` (more inferred than parsed rows), which forbids a Tier 1 stop.
- Unmapped inferred rows: INF-002, INF-003 and INF-004 are carried by the plan's Constraints on purpose (the open owner decision L3 is not decided, `.claude/` copies are never staged, no task edits the Coder repository); INF-012 ("Never launch; log every run") has no task text because the logging belongs to the Coder script; INF-031 (a contract test of the verb's output and exit codes) is covered in substance by Task 7's acceptance.
- Weak containment matches: INF-035 (the first-seen risk) matched Task 8 by word overlap but belongs to Task 14.
- Finding F8 explains that the matrix leaves spans of `source.md` (133-160, 175-199, 323-328) without rows.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | the ask-net automation change with its migration | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:7` | Task 11 (containment 0.75) |
| INF-002 | the plan must not implement or decide it | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:8` | none (best ratio 0.333) |
| INF-003 | the `.claude/` copies are made by `make sync-dev` and are never staged | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:9` | none (best ratio 0.286) |
| INF-004 | the plan must not contain a task that edits the Coder repository | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:3` | none (best ratio 0.333) |
| INF-005 | Use `uv run` for every Python command | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:10` | Task 9 (containment 0.6) |
| INF-006 | `decide`, `begin-create`, `record`, `clear`, `owned` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:67` | Task 9 (containment 1.0) |
| INF-007 | passes `--reuse-session` instead of `--fresh-session` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:68` | Task 11 (containment 1.0) |
| INF-008 | with the contract check in `tests/skills/test_worker_contract.py` updated | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:69` | Task 13 (containment 0.714) |
| INF-009 | The verb never resumes anything: it answers `wait` and relies on Orca restoring the tab | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:75` | Task 5 (containment 0.6) |
| INF-010 | the verb must be installed on a workspace before the changed Coder script runs | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:76` | Task 14 (containment 0.875) |
| INF-011 | Nothing is closed. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:108` | Task 4 (containment 1.0) |
| INF-012 | Never launch; log every run. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:109` | none (best ratio 0.5) |
| INF-013 | No launch. The answer lists `candidates` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:110` | Task 14 (containment 0.75) |
| INF-014 | Saved evidence only BLOCKS `create`; it never identifies the standing session. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:112` | Task 4 (containment 0.625) |
| INF-015 | `begin-create` writes the marker atomically and exits 0 only when it wrote it; when the marker exists it exits 4 and the script launches nothing | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:118` | Task 7 (containment 0.75) |
| INF-016 | A failed launch keeps the marker spent | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:120` | Task 14 (containment 1.0) |
| INF-017 | the verb writes the record (the standing session) and the next answer is `keep` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:121` | Task 8 (containment 0.875) |
| INF-018 | Person-run commands take the same lock file as the cron and boot runs | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:169` | Task 8 (containment 1.0) |
| INF-019 | refuses a session with no saved conversation for the Coordinator folder unless `--force` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:165` | Task 8 (containment 1.0) |
| INF-020 | comparing the repo part case-insensitively and anchored at both ends | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:102` | Task 3 (containment 1.0) |
| INF-021 | if no handle field exists, the match falls back to `unknown` (never `keep`) | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:98` | Task 2 (containment 0.667) |
| INF-022 | An unmatched terminal never produces `keep`. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:96` | Task 3 (containment 0.8) |
| INF-024 | returns a new status `needs-migration` when it is false | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:208` | Task 12 (containment 1.0) |
| INF-025 | it stays as it is, and the migration never switches a job on | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:209` | Task 12 (containment 1.0) |
| INF-026 | prints which worktrees of the project are under the Run | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:222` | Task 10 (containment 1.0) |
| INF-027 | It never gates `decide`: a failed ownership read changes nothing about the session answer. | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:222` | Task 10 (containment 0.818) |
| INF-028 | the coordinator runs `owned`, records in its run note the worktrees it adopts, and reports the ones not under the Run to the person | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:223` | Task 13 (containment 1.0) |
| INF-029 | only with the owner's go per worktree and the closure clause at `:463` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:224` | Task 13 (containment 1.0) |
| INF-030 | a coordinator session never starts another coordinator session, another Run or an automatic second session | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:229` | Task 13 (containment 1.0) |
| INF-031 | The IronClaude repo ships the same table as a contract test of the verb's output and exit codes | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:203` | none (best ratio 0.583) |
| INF-032 | the next `decide` answers `keep` with session 2471fb62 | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:282` | Task 7 (containment 0.833) |
| INF-033 | after the alert bound (default 24 hours, `COORD_WAIT_ALERT_SECS=86400` | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:109` | Task 6 (containment 1.0) |
| INF-034 | state the order for overlapping answers | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:325` | Task 5 (containment 1.0) |
| INF-035 | require the same terminal on two runs before recording | `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md:327` | Task 8 (containment 0.667) |

Postscript: no inferred row was dropped by the evidence validator (12 of the 34 rows were in the re-Read sample and all 12 were verified); `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` are therefore unchanged.

## Evidence validation

- Policy: sampled (79 citations: 45 in the merged findings, 34 inferred-requirement quotes). The sample holds every citation of the three blocking findings and the pre-check flagged citation (20), 18 of the remaining 59 chosen by a fixed hash order (30%), and 5 more as the 10% spot check, 43 in all. The separate `audit-validator` agent was not used; its 10% spot check is folded into this one sample.
- Dropped citations (a dropped citation is removed, not downgraded):
  - `F2.c4`: source.md:208 says only that the Orca verbs that edit or delete an automation are unverified; it does not back a claim about the list reply or the `reuseSession` field name.
  - `F5.c5`: plan line 81 only says an unreadable input gives `unknown` and writes no file; it does not show the write contradiction.
- The pre-check flagged one citation `missing-file` (the coverage-matrix path under the output folder, outside the input snapshot); the validator Read the file directly and confirmed lines 18-440 exist.
- Weakest kept citation: `F2.c6` (`tests/asks/test_asks.py:609`) is a row used by `net_status`, not `install_net`; the finding's wording says only that the row has no `enabled` key.

## Process and degradation notes

- Tier 2 was forced by structure: `coverage_degraded: parsed-sparse` (a table-wide pre-filter on the Tier 1 stop) and `S_domains` = 3 (rule 4 of the tier rubric); the Tier 1 card's blind calibration gave C = 0.67 (below 0.85).
- Engine: `--t2-engine panel` (the default), template `@wonsol`, 2 reviewers (sonnet class, haiku class); the third slot was skipped by the resolver. Reviewer cards calibrated by the opus class (C 0.71 and 0.70): `calibrator_diversity: full`. The debate ran through `sc-adversarial-protocol` Mode A at depth standard: convergence 1.0 after Round 2 (Round 1: 17 of 24 points), invariant probe 13 findings with 0 HIGH unaddressed.
- WARN: executor class not resolved (no flag, env or log hint); the session that built the plan ran on this host's sonnet-slot model, so the sonnet-class reviewer shares the executor's class and the anti-self-confirmation guarantee is weakened. Reviewer identity is `requested-pinned`; the reviewers' self-reports (`claude-gw-tier1b`, `claude-gw-tier2`) differ from the pinned ids, so a mismatch is suspected (the host routes through a gateway). `t2_vendor_diversity: single`.
- The Tier 1 card was written by the orchestrator inline (the root-cause and requirements agents were not spawned) and its calibration ran in parallel with Tier 2 because the structural rules fixed the tier regardless of its score.
- Memory files were not written (`memory_persist_skipped`): a UC-1 plan review yields no deviation patterns, and the tracked `docs/memory/reflect/` file would add an unrelated change to this issue's branch.
- Input drift guard: no drift (input tree hash 132b68ad6643 before and 132b68ad6643 after, 20 files).

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 79` = 0.03

## Recommendations

### Recommendation R-001: state how a recreated job stays disabled

- **File:** src/superclaude/cli/asks/net.py, tests/engine/test_allowlist_asks.py, tests/asks/test_sentinel_pins.py
- **Change:** state how a recreated job stays disabled. If `create_args` changes, give it a parameter whose default stays enabled (the paid harness at `tests/paid/harness.py:571` depends on it), keep the two pins, and say where the disabled create shape sits given that `ASK_CONTROL` allows exactly one create template (`tests/engine/test_allowlist_asks.py:106-108`). A disable step after the recreate is not enough on its own: the job can fire before it.
- **Verifier:** re-read Task 12 and Task 11; after the fix `uv run pytest tests/asks/ tests/engine/ -v` passes with exactly one create template and a disabled job left disabled
- **Linked finding(s):** F1
- **Priority:** P0

### Recommendation R-002: state that a missing `reuseSession` key keeps `exists`, and that the `exists` dict is byte-equal to today's

- **File:** src/superclaude/cli/asks/net.py, tests/asks/test_asks.py
- **Change:** state that a missing `reuseSession` key keeps `exists`, and that the `exists` dict is byte-equal to today's. Add `reuseSession` to the result only on `needs-migration`. Confirm the field name in one real `automations list` reply, and refuse to migrate when `enabled` or `reuseSession` is missing or not a boolean.
- **Verifier:** `uv run pytest tests/asks/ -v` passes with the four existing install_net tests unchanged and a new test for a row with no `reuseSession` key; one real `orca automations list --json` reply is read for the field name
- **Linked finding(s):** F2
- **Priority:** P0

### Recommendation R-003: reword the check at plan

- **File:** .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
- **Change:** reword the check at plan:180: either limit the search to production use, or require an assertion on the complete expected argument list. Keep the literal `fresh-session` pattern and keep the text Tasks 12 and 13 write in scope.
- **Verifier:** re-read Task 11 acceptance: the argv assertion and the repo-wide search no longer conflict; a search for `fresh-session` in src/ and tests/ matches only what the rewritten check allows
- **Linked finding(s):** F3
- **Priority:** P0

### Recommendation R-004: name where the removal argv goes so that `test_callsite_inventory

- **File:** .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
- **Change:** name where the removal argv goes so that `test_callsite_inventory.py:484-502` stays true, or say that test is edited. Add `tests/engine/test_allowlist_asks.py:123` to Task 12's list of tests to keep true, use a strict id pattern rather than `[^-].*`, and say how a failed create after the remove is handled.
- **Verifier:** re-read Task 12: it names the removal argv policy, `tests/engine/test_allowlist_asks.py:123` and a failed-create rule; `uv run pytest tests/engine/ -v` passes
- **Linked finding(s):** F4
- **Priority:** P1

### Recommendation R-005: say in Tasks 5 and 6 that the answer function stays write-free except the first-seen record write Task 4 requi

- **File:** .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
- **Change:** say in Tasks 5 and 6 that the answer function stays write-free except the first-seen record write Task 4 requires, and that the waiting state is written by a separate step; align Task 4's checks (plan:77, :81) and Task 10's test (plan:165) with it.
- **Verifier:** re-read Tasks 4, 5, 6 and 10: one remedy stated, and the Task 5 no-write check and the Task 10 `every answer case` test agree with it
- **Linked finding(s):** F5
- **Priority:** P1

### Recommendation R-006: give `record` and `clear` the same directory options as `decide`

- **File:** .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
- **Change:** give `record` and `clear` the same directory options as `decide`. Name how the Coordinator folder is found without `--worktree-path`, and how a test points the lock file elsewhere.
- **Verifier:** re-read Task 8: it lists the directory and lock-path options of `record` and `clear` and the Coordinator-folder lookup
- **Linked finding(s):** F6
- **Priority:** P1

### Recommendation R-007: add one explicit order for the no-record connected-terminal cases to Task 4, and add it to the order test

- **File:** .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
- **Change:** add one explicit order for the no-record connected-terminal cases to Task 4, and add it to the order test.
- **Verifier:** re-read Task 4: one stated order for the no-record connected-terminal cases and the order test lists it
- **Linked finding(s):** F7
- **Priority:** P1

### Recommendation R-008: no plan change

- **File:** artifacts/coverage-matrix.json
- **Change:** no plan change. The coverage matrix needs rows for the unmapped spans; a row may point the interface-document spans at Task 14.
- **Verifier:** regenerate the matrix with rows for source.md spans 133-160, 175-199 and 323-328 and compare the union coverage
- **Linked finding(s):** F8
- **Priority:** P2

### Recommendation R-009: move the `owned` `--help` check to Task 10's acceptance

- **File:** .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
- **Change:** move the `owned` `--help` check to Task 10's acceptance.
- **Verifier:** re-read Task 10 acceptance: it contains the `owned --help` check
- **Linked finding(s):** F9
- **Priority:** P2

### Recommendation R-010: add the follow-up to Task 14's content list

- **File:** .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
- **Change:** add the follow-up to Task 14's content list.
- **Verifier:** re-read Task 14: its content list names the case-sensitive title test follow-up
- **Linked finding(s):** F10
- **Priority:** P2

