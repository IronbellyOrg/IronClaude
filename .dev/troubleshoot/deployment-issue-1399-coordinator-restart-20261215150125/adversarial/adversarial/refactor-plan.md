# Refactoring Plan

## Overview
- Base variant: variant-3 (root-cause-analyst, `variant-3-original.md`), selected by the A.4 tiebreaker (base-selection.md).
- Incorporated from: variant-1 (devops-architect) and variant-2 (system-architect).
- Total planned changes: 10 (CH-01 to CH-10); changes not being made: 7 (NM-01 to NM-07).
- Overall risk: Medium. Most changes add a rule or a test; CH-01 and CH-05 change when the verb answers `create`.
- Merge output: `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/merged-output.md`. All paths below are relative to the base text unless a path is given.

## Planned Changes

### CH-01 Durable block on `create` (from variant-1, "Proposed change", `create` verdict)
- Target: base "Proposed change", answer `create`.
- Change: `create` additionally requires no saved conversation in the Coordinator folder's project entry and no ccsession tab record for the Coordinator worktree folder, besides no record, no coordinator tab and no launch marker. These evidence sources are used only to BLOCK `create` (answer `wait` or `ambiguous`), never to identify the standing session (base rule kept).
- Rationale: debate points C-001 and C-002 (advocates 1 and 3 agree the base would create again on the first restart after deployment on an existing workspace: record file empty, nothing connected); concession 1 of advocate 3.
- Integration: replace the base `create` line.
- Risk: Medium. A stale record or conversation blocks creation indefinitely; mitigated by CH-06 (clear-record command and alert).

### CH-02 `unknown` verdict, fail closed, absolute path (from variant-1, "Proposed change" and Risks)
- Target: base answer list and the "Paired Coder change" paragraph.
- Change: add the answer `unknown` (any unreadable Orca answer or file); the Coder script calls the verb by absolute path (cron has no login PATH) and launches nothing when the verb is missing or exits non-zero.
- Rationale: A-004 (variants 1 and 2 state it, variant 3 does not); S-002 won by variant 1 (65%).
- Integration: insert.
- Risk: Low. A host with no verb installed gets no coordinator until installed; to be logged by the script.

### CH-03 Completion criterion (from variant-1, "Test plan")
- Target: base "Test plan".
- Change: add "Owner check: restart this workspace and see session 2471fb62 recorded as the standing session and resumed (reconnected) with exactly one coordinator terminal."
- Rationale: COMP-4 scored NOT MET for variant-3 (no statement of what counts as done); the owner's acceptance names session 2471fb62.
- Integration: append.
- Risk: Low.

### CH-04 Test location and contract test (from variant-1 S-004 and variant-2 C-007)
- Target: base "Files" and "Test plan".
- Change: tests go in `tests/cli/` (existing folder); add variant-2's contract test "an unparseable Orca answer yields no launch" and variant-1's "create once, then `wait`" sequence; keep the base's 2026-12-13 shape with 30 old tab records.
- Rationale: C-007 unresolved, resolved here as the union of the three test lists; S-004 won by variant-1.
- Integration: append.
- Risk: Low.

### CH-05 Keep reporting extras (from variant-2 X-002, and variant-1)
- Target: base answer `keep`.
- Change: when the standing session is connected and more than one Claude terminal is connected in the Coordinator worktree, the answer stays `keep` for the session but also carries `extras:[handles]` for the script to log (the script's current WARN at `coordinator-ensure:125`); nothing is closed.
- Rationale: X-002 won by variant-1 (65%, variants 1 and 2 report extras); advocate 1 and 2 argue the pile is the issue's symptom and variant-3 drops its signal.
- Integration: modify.
- Risk: Low.

### CH-06 Bounded wait, alert and clear-record (from variant-2 A-001 and variant-3 risks)
- Target: base answer `wait` and Risks.
- Change: `wait` logs on every run, and after a bound (default 24 hours, a configured value, to be confirmed by the owner) the script raises one rate-limited alert to a person and still launches nothing; add a verb subcommand to clear the record (person-run only) for a deliberately closed or stale standing session.
- Rationale: A-001 (all three advocates QUALIFY: `wait` needs a bound and an alert), the stale-record risk named by variants 1 and 3.
- Integration: insert.
- Risk: Medium. The bound is a decision for the owner; until it is set the alert is off and only logging stays.

### CH-07 Identity guard and marker order (shared assumptions A-002 and A-003)
- Target: base "Proposed change" (`keep` records the first-seen terminal) and `create`.
- Change: (a) before recording a first-seen connected terminal as the standing coordinator the verb checks that its session is the coordinator (session name `COORD-<Repo>` or the launch prompt) and not an automation, claim or sweep session; otherwise the answer is `ambiguous`; (b) the launch marker is written BEFORE the launch under the existing lock that cron and the boot run share (`/usr/local/bin/aidev-startup:188-198`), and a failed launch keeps the marker spent: the script logs loudly and never retries by itself, and a person clears it with the CH-06 command.
- Rationale: A-002 and A-003 settled in the debate: all three variants leave them open; the boot run takes the same lock (parent-verified, debate-transcript.md).
- Integration: insert.
- Risk: Medium. The "keeps the marker spent on a failed launch" choice trades a missed creation for no double creation; it is flagged as an owner decision.

### CH-08 Ownership as a separate card (from variant-2 C-004, C-006, S-003)
- Target: base scope statement ("Not covered") and a new section.
- Change: add "Ownership of ALL worktrees (separate card)": levels L0 report, L1 `run-current` then `run-use` and a run-note record, L2 takeover with a new agent and the owner's go per worktree, L3 attach without a new agent "not possible with today's Orca CLI" (owner decision); Run discovery from `run-current` with `discover_project_run` as fallback and the "Standing Ironbrain/Ironeye" naming gap; the measured `owned` report is a separate subcommand and never gates the session answer.
- Rationale: C-004 and C-006 unanimous for variant-2; S-003 unresolved, resolved here by keeping `owned` out of the session verb; the owner's wanted behaviour includes ownership, so dropping it silently would hide an unmet requirement (REQ-1399002).
- Integration: append.
- Risk: Medium. The owner must decide on L3.

### CH-09 Ask-net (P3) plan (from variant-2 C-005, X-003)
- Target: base scope statement.
- Change: keep `net.py:44` out of this fix but record the plan: finish Sweep Engine cutover step 2 (FU-7, `docs/developer-guide/sweep-engine.md:125,149`); if the job is re-enabled earlier, recreate it with `--reuse-session`; do not claim P3 as a cause (no `session-created` at an automation time, job `enabled: false`).
- Rationale: C-005 unresolved; X-003 unanimous for variant-3 on the evidence, variant-2 on the plan.
- Integration: append.
- Risk: Low.

### CH-10 Correct the wording that scored down (CORR-3) and the headline
- Target: base "Proposed change".
- Change: call the verb "read-mostly (its only writes are the standing record, the launch marker and, when the person runs it, the clear command)" instead of "read-only"; use "record" for the standing-coordinator file, "marker" for the launch marker and "tab records" for ccsession files, consistently.
- Rationale: CORR-3 NOT MET for variants 1 and 3 on the same ground.
- Integration: modify.
- Risk: Low.

## Changes NOT Being Made

| ID | Diff point | Non-base approach | Why the base approach is kept |
|---|---|---|---|
| NM-01 | C-001 | variant-1 pins the standing session from a record-matched single connected terminal and treats a tab record as "a previous coordinator exists" | tab records survive closed tabs (`ccsession:744-773`); used only as a block (CH-01) |
| NM-02 | C-002 | variant-2 allows `create` while no standing id exists | the id is set only when a coordinator is seen connected, so a launch never seen connected can be repeated; the base marker is kept |
| NM-03 | S-003 | variant-2's three-part output (`session`, `standing_id`, `owned`) in one verb | a failed ownership read would block the session answer (conceded by its own advocate); ownership moves to CH-08 |
| NM-04 | X-003 | variant-2's headline that the ask-net job is a deciding actor | no tab was created at an automation time and the job is `enabled: false`; CH-09 keeps only the plan |
| NM-05 | S-004 | variant-2 edits `src/superclaude/core/WORKER-CONTRACT.md` in this fix | installed core file read by other projects; the restart rule already exists (`:101-103`); the ownership rule belongs to the ownership card |
| NM-06 | C-003 | variant-1's `ambiguous <ids>` without time and label | the base list with last-activity time and label lets a person choose |
| NM-07 | S-001 | variant-1's verb name `superclaude coordinator-ensure decide` is not forced on the base | names are provisional (variant-2 notes the clash with the planned `coordinator` group); the module name is chosen at implementation time |

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| CH-01 | Medium | stale evidence blocks creation | clear command (CH-06) |
| CH-02 | Low | no coordinator on a host without the verb | install the verb |
| CH-03, CH-04, CH-09, CH-10 | Low | text and tests only | revert the text |
| CH-05 | Low | extra log line | revert |
| CH-06 | Medium | wrong bound floods or hides alerts | alert off until the owner sets the bound |
| CH-07 | Medium | a failed launch leaves no coordinator | person clears the marker |
| CH-08 | Medium | scope creep into Orca limits | the card is separate and optional |

## Open decisions carried to the report (not decided by this plan)
- Owner decision: the alert bound of CH-06, the failed-launch marker rule of CH-07, and L3 of CH-08.
- Unverified inputs: `orca agent launch` argument forwarding (resume by id), whether saved but unconnected tabs are visible to the script (TL-all), and the restore trigger (M1-TRIGGER); the diagnosability-tasklist.md rows stay pending.

## Review Status
Auto-approved (not `--interactive`). Timestamp: 2026-12-15 (parent clock at write time, no separate approval step).
