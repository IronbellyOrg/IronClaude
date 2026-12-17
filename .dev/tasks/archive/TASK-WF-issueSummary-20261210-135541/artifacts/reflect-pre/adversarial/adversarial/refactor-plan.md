# Refactoring Plan: Merge into Base (Variant 2)

## Overview
- Base: Variant 2 (sonnet:qa), `variant-2-original.md`
- Incorporating strengths from: Variant 1 (haiku:analyzer); verified Round 2.5 invariant-probe items
- Planned changes: 10
- Risk level: Low overall (a card is assembled; no code or plan is edited)
- Output form: one merged reviewer card (markdown) at `<output-dir>/merged-reviewer-card.md`, with a verdict line, one findings table (id, final grade, claim, evidence file:line, what changes if corrected, raised by), and a list of dropped findings with reasons. Every citation below was re-read by the orchestrator; the merge-executor must copy citations exactly and add none.

## Planned Changes

### Change 1: Merge R2-F1 with R1-F1 and INV-001 into B1 (from Variant 1 and the probe)
- **Source**: Variant 1 R1-F1 ("including the before-fix run"); invariant-probe INV-001
- **Target**: Base R2-F1 (replace)
- **Rationale**: C-001, 92%; INV-001 verified (HIGH)
- **Row**: B1 | Blocking (Safety: running the Task 1 red run and the Task 4 CLI tests writes into the developer's real Run ledger) | Plan:34 says `--ledger` keeps every write inside `tmp_path`. `--ledger` moves only the ask ledger; the command always takes the Run ledger from `run_ledger.ledger_path(None)`. A complete scan in `--send` or `--check` calls `record_scan`, which takes the ledger lock (making the state folder and lock file even when no ledger exists) and writes `last_scan_at` into an existing ledger. `net-status` reads that value to decide whether the safety net lapsed, so a test run can hide a real lapse. `tests/asks/` has no conftest; only `tests/sweep/conftest.py` isolates the ledger. Moving HOME alone is not enough because `XDG_STATE_HOME` is read first. | plan:30, plan:34; `src/superclaude/cli/asks/commands.py:50-53`, `:82-83`; `src/superclaude/cli/asks/relay.py:211-212`, `:233-234`; `src/superclaude/cli/sweep/ledger.py:402-408`, `:449-451`, `:538-550`; `tests/sweep/conftest.py:45-49` | An autouse fixture in `tests/asks/test_run_discovery.py` sets `SUPERCLAUDE_RUN_LEDGER` to a file under `tmp_path` for every test, including the red run saved as `t1-red.log`; plan:34's acceptance line becomes "no file outside `tmp_path` is created or changed". | R1-F1, R2-F1 (refined by INV-001)
- **Risk**: Low

### Change 2: Replace R2-F4's binding half with R1-F2 as B2 (from Variant 1), add INV-005
- **Source**: Variant 1 R1-F2; invariant-probe INV-005
- **Target**: Base R2-F4 (split; binding half replaced)
- **Rationale**: C-002 and X-001, 95%; V2 advocate conceded in Round 1
- **Row**: B2 | Blocking (Missing: stopping relay delivery when the binding read fails) | Task 3 falls to the project lookup "when nothing is bound", but `probes.bind_run` raises the same `BindingError` for "no Run bound" and for "Orca unavailable" (a failed first call is also mapped to unavailable). An implementer who catches `BindingError` runs discovery after a failed binding read and can send to the project Run instead of the bound Run, breaking the fixed precedence. Plan:19 forbids editing `probes.py`, and the plan does not say how the two cases are told apart. The Task 4 matrix has no case for a failed binding read followed by a successful project lookup. | plan:19, plan:21, plan:64-66, plan:84-87; `src/superclaude/cli/sweep/probes.py:466-468`, `:472-482` | Project discovery runs only after a confirmed "no Run bound" (the plan names how that is told apart, for example the `no Run bound` message, since `probes.py` cannot change); an unreadable binding gives no sweep and no send, exit 1 with `scan` `failed` for `--send`, stderr and exit 0 for `--check`; Task 4 adds that mocked case. | R1-F2, R2-F4 (binding half; refined by INV-005)
- **Risk**: Low

### Change 3: Keep R2-F2 with R1-F3's clause as M1, regraded Medium
- **Source**: Variant 1 R1-F3 ("recording skips and unrelated failures")
- **Target**: Base R2-F2 (modify grade and fix)
- **Rationale**: C-003 75%; A-001 QUALIFY by both advocates
- **Row**: M1 | Medium | No task runs the default test suite or repository-wide `make lint`, and nothing records unrelated failures, although the spec's p5 line lists them. Medium, not Blocking: p5 sits in the "Effort breakdown (worker estimate, not measured)" block, and the targeted asks, sweep, contract, ruff and sync checks are present. | `source.md:10`, `source.md:16`; plan:72, plan:93-94, plan:108-111 | Task 5 adds the default suite and `make lint`, saving output under `./artifacts/` and recording skips and unrelated failures. | R1-F3, R2-F2
- **Risk**: Low

### Change 4: Keep R2-F3 as M2 (base, citations expanded)
- **Row**: M2 | Medium | Task 5's restart addition (find the Run by the `COORD-<RepoName>` prefix, then `run-use`) is not reconciled with the existing bullet that says several listed Runs with none bound means stop and report, and gives no outcome for zero or several prefix matches. | `src/superclaude/core/WORKER-CONTRACT.md:102-103`; plan:102 | Task 5 says which rule wins on restart and that zero or several matches mean stop and report. | R2-F3
- **Rationale**: Round 2, V1 withdrew Blocking; agreed Medium

### Change 5: Keep R2-F4's constraint half as M3
- **Row**: M3 | Medium | The Constraint says Orca is reached only through `orca_runner`, but Task 3 calls `probes.bind_run`, which runs Orca through its own `subprocess.run` seam. | plan:20, plan:64; `src/superclaude/cli/sweep/probes.py:342-356`, `:472-474` | Reword the Constraint to allow `probes.bind_run` for the binding read. | R2-F4 (constraint half)
- **Rationale**: both advocates Medium; V2 withdrew the "live Orca" sub-claim because plan:30 and plan:82 patch the binding separately

### Change 6: Add M4 from INV-004
- **Row**: M4 | Medium | When a Run is bound, Task 3 leaves `run_opt` empty so the sweep binds again on its own; if that second binding read fails, the sweep takes Run ids from the Run ledger, and `single_run` accepts any one id, so the relay can send to a Run other than the bound one. Medium, not Blocking: the path exists today and the plan keeps sweep selection unchanged on purpose. | plan:15, plan:22, plan:64; `src/superclaude/cli/sweep/commands.py:548-566`; `src/superclaude/cli/asks/relay.py:128-132`, `:235` | When the relay saw a bound Run, it sends only if `single_run(payload)` equals that id; otherwise it sends nothing and reports it. | invariant probe (INV-004); neither reviewer
- **Rationale**: INV-004 verified; downgraded from HIGH because the plan names the unchanged sweep as a decision

### Change 7: Add M5 from INV-003
- **Row**: M5 | Medium | The discovery step will run in `relay_command` before `relay.check`, outside the fail-open `try` of `check`. `orca_runner` raises `FileNotFoundError` when no Orca binary is found, which plan:46's failure list does not name; an uncaught exception exits 1, which under `--check` means "a complete scan found nothing". | plan:46, plan:66; `src/superclaude/cli/asks/commands.py:53-55`; `src/superclaude/cli/asks/relay.py:3-6`, `:207-216`; `src/superclaude/cli/sweep/ledger.py:215-217` | Plan:46 names a missing binary (and any other exception) as a read failure, mapped to plan:66's outcomes; Task 4's bad-input bullet adds that case. | invariant probe (INV-003); neither reviewer

### Change 8: Add M6 from INV-002
- **Row**: M6 | Medium | Task 1 patches "the `origin` lookup", but that seam is created later by Task 2 and is never named. Patching an attribute that does not exist fails the red run for the wrong reason, and an unpatched real `git` call breaks the fakes-only rule. | plan:30, plan:33-34, plan:43 | Task 2 names the origin seam; Task 1 patches it without requiring it to exist yet (or patches the subprocess call), so the red run fails for the reason plan:33 names. | invariant probe (INV-002); neither reviewer

### Change 9: Add M7 from INV-007
- **Row**: M7 | Medium | The new reads add up to 10 s (binding call) and 30 s (`run-list`) before the 110 s sweep, up to 150 s against the precheck's 120 s limit. | `src/superclaude/cli/sweep/probes.py:176-177`; `src/superclaude/cli/sweep/ledger.py:176`, `:222`; `src/superclaude/cli/asks/relay.py:28-30`; `src/superclaude/cli/asks/net.py:20` | Give discovery its own short limit or shorten `SWEEP_TIMEOUT_S` so the total stays under 120 s. | invariant probe (INV-007); neither reviewer

### Change 10: Regrade R2-F6 to Note; keep R2-F7, R2-F8; add N4 from INV-006
- **Rows**:
  - N1 | Note | Task 4's boundary-mutation check is restored in the same step and leaves no saved output, unlike Task 1's `t1-red.log`. | plan:33, plan:92 | Save the failing output under `./artifacts/`. | R2-F6
  - N2 | Note | Spec lines 35, 41 and 44 have no INF row in the tier-1 inferred-requirement matrix; the plan covers each in substance. | `source.md:35`, `:41`, `:44`; `artifacts/reflect-pre/t1-card.md:9`; plan:20, plan:22, plan:93 | Matrix completeness only. | R2-F7
  - N3 | Note | Task 5's `.claude` status check cannot fail (sync-dev output is ignored), "near 300 changed lines" has no threshold, and Task 5 has no Depends on line. | plan:19, plan:98-100, plan:110-111 | Wording and ordering only. | R2-F8
  - N4 | Note | Plan:46 says every row needs an id that fully matches `RUN_ID_RE`, then says only "a matching row with a bad id is an error", leaving open whether a non-matching row with a bad id fails the lookup. | plan:46 | State which rows are validated. | invariant probe (INV-006, wording half); neither reviewer
- **Rationale**: R2-F6 grade ceiling Note agreed by both advocates; orchestrator ruled it real (plan:92 is an acceptance criterion whose proof the same step undoes)

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | V1 labels all findings Blocking | V1 advocate conceded over-grading R1-F3 |
| R1-F2 evidence | V1 cites `source.md:12-14` | Conceded weak; replaced by plan:21, plan:64-66 |
| R2-F5 | (base) recorder always returns the id | Dropped: plan:30 asserts the id the recorder received and plan:33 makes that the red failure (conceded by V2) |
| INV-006 rollover half | Probe: old and new COORD Runs make discovery ambiguous | Dropped: "ambiguous, send nothing, name `--run`" is the fail-safe outcome plan:15 and plan:47 require |
| INV-008 | — | No defect |

## Verdict line
FAIL — 2 Blocking (B1, B2), 7 Medium (M1-M7), 4 Note (N1-N4).

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1-10 | Low | A row misstates a finding | Revert to the base card row |

## Review Status
- [x] Auto-approved (default)
- Approved by: auto
- Approval timestamp: 2026-12-10T14:30:00Z
