# Diff Analysis: Requirements Spec Comparison (Issue 949)

## Metadata
- Generated: 2026-12-01T00:00:00Z
- Variants compared: 3 (A, B, C)
- Total differences found: 65
- Categories: structural (10), content (18), contradictions (8), unique (18), shared assumptions (11)
- Taxonomy levels: L1 surface, L2 structural, L3 state mechanics (state, guard, boundary, invariant, concurrency, transition); one level per S/C/X/A point, highest applicable wins

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|------|-----------|-----------|-----------|----------|-------|
| S-001 | Overall organization | 13 numbered sections: design stance, scope/non-goals, roles table, 9-step sequence, handoff document, cleanup, enforcement, failure, FR, AC, files, tests, open risks | 10 numbered sections led by a root-cause section, then decision, FR, notification channel, cleanup, failure, AC, files, tests, not-verifiable | Unnumbered: Scope and Grounding, FR-1 to FR-8 (long prose), Acceptance Criteria and Tests, Files to Change | Medium | L1 |
| S-002 | Opening section | "Design stance" (joins levels through the `none` coordinator path) | "Root cause" with "What the issue gets wrong" subsection | "Scope and Grounding", flagged "a proposed contract, not a description of implemented behavior" | Medium | L2 |
| S-003 | Requirement granularity | 9 one-line FRs, each testable alone | 9 short FRs with file and line anchors | 8 FRs, each a multi-clause paragraph that bundles several rules | Medium | L2 |
| S-004 | Acceptance criteria form | 6 labelled ACs (AC-1 to AC-6), several tied to stubs and snapshot tests | 6 numbered criteria, tied to `orca terminal list` and grep checks | 5 compound criteria (concurrency, crash injection, rejection set) | Low | L1 |
| S-005 | Roles and sequence artifacts | Roles table plus a 9-step end-to-end sequence | None; actor split is carried in prose | None; actors are carried in state names in FR-5 | Medium | L2 |
| S-006 | Risk / unknown handling | Section 13 "Open risks" (R-1 to R-5) | Section 10 "Not verifiable statically" (5 items) | No separate section; caveats sit inside FR text and the rollout line | Medium | L2 |
| S-007 | State machine presentation | `state` field with `requested`, `ready`/`failed`, `adopted`/`retired`; FR-8 forbids backward moves | One value only: `status: ready-to-launch`, plus the `launch` entry in `worktree.json` as truth | Named transitions in FR-5: claimed, worktree-ready, handed-off, coordinator-agent-started, cleaned-up; "Errors retain the last committed state" | High | L3 |
| S-008 | Alternatives analysis | None shown; "Design stance" asserts one design | "Rejected alternative" plus a for/against list for three notification channels | None shown | Medium | L2 |
| S-009 | Non-goals | Explicit "Non-goals" list | Not listed; implied by FR-1 | Not listed; one sentence ("Preserve `none` and `full --submit`") | Low | L1 |
| S-010 | Path citation style | Relative `file:line` | Relative `file:line` | Absolute paths, e.g. `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/cli/issue_watch/launch.py:145-166` | Low | L1 |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity | Level |
|---|-------|-------------------|-------------------|-------------------|----------|-------|
| C-001 | Initial (setup) agent | Kept: claim agent runs `launch --role setup`; initial agent has "its own nonce, level `worktree`", runs checks, writes handoff, no stage command | Dropped: "The restricted initial agent is not needed"; claim "ends after Wave 7" | Kept: "retain a short-lived initial agent" that "must not execute stages" | High | L2 |
| C-002 | Who starts the execution agent, and how | Coordinator runs `adopt-create`, `retire`, `pending`, then `worker-start --worktree path:<wt> --agent claude --spec <brief>` | Coordinator runs the existing `orca_worktree.py launch --number <N> --source <D> --level <L>` itself; no brief | Coordinator reserves via `adopt-create`, then creates the worker with a coordinator brief carrying the nonce marker | High | L2 |
| C-003 | Handoff document | `handoff.json`, schema `sc-handoff/v1`, 5 states, `checks` list, mirrored under `handoff` in `worktree.json` | `handoff.md` with 4 fixed lines (`level:`, `stage:`, `worktree:`, `status: ready-to-launch`) | `handoff.json` (17+ fields, SHA-256 `inputs`, `outcome`) plus a second file `coordinator-handoff.json` for progress | Medium | L2 |
| C-004 | Notification channel | Durable file found "through the `/sc:sweep` report"; no Orca message | File chosen after weighing Orca message, file, and watcher store entry | File is the notification; "optional messages only accelerate discovery"; watcher data read-only | Low | L2 |
| C-005 | Cleanup of earlier agents | New `issue-pipeline retire` verb closes the initial and claim terminals, releases the initial agent's session record, idempotent | No cleanup requirement; coordinator "may close an idle claim terminal" only when the sweep shows it idle, never blocking launch | "prove the initial and claim sessions stopped and close their recorded terminals" before execution starts; `cleaned-up` state; verify absence on replay | High | L3 |
| C-006 | Session-record release | Automated in `retire` (flagged as R-1, needs owner decision) | Not applicable (no initial agent) | Not automated: "needs a narrowly authorized host-side path"; otherwise `cleanup-blocked` and escalate | Medium | L3 |
| C-007 | Nonce and enforcement binding | Nonce A for the initial agent (level `worktree`), nonce B from `pending` for the work agent; IR-4 and L2 run once | Single nonce through unchanged `cmd_launch`; guard acceptance for a coordinator-run launch listed as unverified | Separate nonce per governed session, "Persist the execution nonce before startup"; `pending` not idempotent so retries use saved intent | High | L3 |
| C-008 | Atomicity and concurrency of records | Temp file plus atomic replace; `handoff.py` refuses backward state move; `retire` before `pending` so one live nonce-bound agent | Relies on `already_launched` as "the single guard" | Issue lock across checkouts, expected `revision` (stale writers get `conflict`), fsync of file and directory, mode 0600, deterministic `handoff_id` | High | L3 |
| C-009 | Duplicate-start and retry guard | `already_launched` extended to `--role setup`; failed launch unlinks the pending record, "re-running the claim is safe" | `already_launched` from `worktree.json` or git-dir mirror; failure retry "is a person's decision"; timeout means check Orca first | Setup launch "must not occupy the execution `launch` entry"; "ambiguous startup blocks another attempt"; legacy entries block automatic conversion | High | L3 |
| C-010 | Coordinator-side crash and lost reply | Coordinator stops between `adopt-create` and `worker-start`: existing `reserved`/`uncertain` rules; never restarts itself | Row stays `reserved`; reads `worker-list` and `worktree ps` first | Lost reply needs `worker-list` reconciliation: one match repairs state, zero or several need a person; "Missing heartbeats are not proof of death" | Medium | L3 |
| C-011 | Coordinator availability check | None; file waits if coordinator is down | None; file waits ("nothing starts, nothing duplicates") | "Before either new agent starts, verify the primary coordinator is available; absence or uncertainty queues the request" | Medium | L3 |
| C-012 | Brief builder change | `brief.build` gains `level`, a `launch` row, stage `implement`, required `nonce`; `none` output byte-identical | No change; brief path rejected as "a larger change"; Run-binding left as follow-up | "Extend the brief builder with validated level-aware stage rows and a handoff reference" | Medium | L2 |
| C-013 | `cmd_launch` change | Adds `--role {setup,work}`; setup writes `handoff.json` before `orca agent launch` | "unchanged in behaviour"; only the caller changes | Setup identity kept apart from execution entry; execution entry extended with handoff, Dispatch, terminal, nonce, start-intent | Medium | L2 |
| C-014 | Treatment of the issue's premises | Accepts the issue's initial-agent design without comment | Corrects it: watcher "does not alert the coordinator", Pipeline value "is not always `none`" | Notes the watcher starts the claim session "rather than notifying the coordinator" | Medium | L2 |
| C-015 | Approval boundary | Not addressed | Not addressed | "Ownership transfer grants no additional approval"; `approval_event_id` bound; stale approval rejected | Medium | L3 |
| C-016 | Re-armed Implement (`continue.md`) | Unchanged; `continue.md` reaches the coordinator-owned work agent | Coordinator now writes `continue.md` into the worktree copy because it ran `launch` | "Existing progress and continuation rules remain enforced" | Low | L2 |
| C-017 | Tests | Per-file lists (role argument, `handoff.py`, `retire`, brief, watcher argv regression) | Adds text-agreement test for `claim.md` and `WORKER-CONTRACT.md` and re-run of `test_launch_level_observations.py` | Extends four test files; adds crash and concurrency cases beside adoption tests | Low | L2 |
| C-018 | Files to change | Adds new `handoff.py`, `retire` verb in `cli.py`, `launch-prompt.md` setup block | Only `claim.md` and `WORKER-CONTRACT.md`; `orca_worktree.py` "no logic change expected" | `orca_worktree.py`, `claim.md`, `launch-prompt.md`, `brief.py`, `worker-brief.txt`, `WORKER-CONTRACT.md` | Low | L1 |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact | Level |
|---|-------------------|-------------------|-------------------|-------------------|--------|-------|
| X-001 | Does an initial agent exist? | "Initial agent \| claim agent (`launch --role setup`) \| `issue-<N>`" | "The restricted initial agent is not needed." | "retain a short-lived initial agent" | High: decides the number of agents, nonces and cleanup steps | L2 |
| X-002 | Scope of `full --submit` | "`full --submit`: keeps today's Wave 8 launch unchanged." | "For `--pipeline worktree` and `full` (including `full --submit`), the claim runs Waves 0 to 7 and ends after Wave 7." | "Preserve `none` and `full --submit`." (handoff field `submit: false`) | High: A and C leave submit on the claim-launch path; B moves it to the coordinator | L3 |
| X-003 | Launch mechanism for the execution agent | "then runs `worker-start --worktree path:<wt> --agent claude --spec <brief>`" | "Rejected alternative: coordinator `worker-start` with a brief." | "include its marker in the coordinator brief" | High: B rejects the path A and C build on; the two cannot share a base | L2 |
| X-004 | Closing the claim agent's terminal | "The verb closes the initial agent's terminal and the claim agent's terminal" | "No existing coordinator step closes another session's terminal ... so this spec adds none as a requirement." | "prove the initial and claim sessions stopped and close their recorded terminals" | Medium: A and C make closure a required step; B makes it optional and non-blocking | L3 |
| X-005 | Whether a retried launch is safe | "no handoff entry is written, and re-running the claim is safe." | "Retry is a person's decision after the warning is read." (detail text says "an agent may have started") | "Never remove pending state merely because a response timed out." / "ambiguous startup blocks another attempt" | High: A's unlink-and-retry can start a second agent after a timeout that actually started one | L3 |
| X-006 | Is `already_launched` enough to stop a duplicate? | "the existing `already_launched` guard ... also covers `--role setup`" | "`already_launched` ... is the single guard." | "Current launch deduplication checks a launch entry before starting, but writes that entry afterward" | High: C says the shared guard has a check-then-write gap that A and B rely on | L3 |
| X-007 | Releasing the dead initial session's record | `retire` "releases the initial agent's session record" (automated, flagged R-1) | Not needed | "Current release instructions require a person; implementing dead-session cleanup needs a narrowly authorized host-side path" | Medium: A automates a step C says only a person may do | L3 |
| X-008 | Brief builder extension | FR-5: "`brief.build` accepts `level` in {`none`, `worktree`, `full`}" | "`brief.py` has no level slot and its rows stop before `/sc:implement`"; "This is a larger change" | "Extend the brief builder with validated level-aware stage rows" | Medium: B excludes work that A and C require | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | `retire` verb: closes only handles recorded in the handoff, idempotent (`already_retired`), and `retire` must finish before `pending` so at most one live nonce-bound agent exists | High |
| U-002 | A | Versioned handoff schema (`sc-handoff/v1`, reader refuses unknown versions) with a module that refuses unknown or backward states | Medium |
| U-003 | A | Roles table and 9-step sequence that show who acts, where, and under which enforcement | Medium |
| U-004 | A | Open risks that the others miss: `result` block vs `worker_done` compatibility (R-4), OB-H1 coverage gap for `worker-start` agents (R-5) | Medium |
| U-005 | A | Byte-identical regression ACs: `brief.build(N, "plan")` unchanged and a snapshot test for `full --submit` argv | Medium |
| U-006 | B | Root-cause analysis: Wave 8 "split by level, not by actor", plus a list of what the issue gets wrong | High |
| U-007 | B | Smallest design: no new agent; "Ownership follows the creator" so nothing needs closing | High |
| U-008 | B | For/against comparison of three notification channels, including that the claim agent has no known coordinator address | Medium |
| U-009 | B | "Not verifiable statically" list (guard acceptance when launcher differs from claim session; coordinator's own guard settings) | Medium |
| U-010 | B | `W-ENFORCEMENT-ABSENT` or `W-LAUNCH-FAILED` leaves `handoff.md` unchanged and forbids a hand-started agent (ungoverned) | Medium |
| U-011 | C | Coordinator availability precheck before either new agent starts; no substitute coordinator elected | Medium |
| U-012 | C | Handoff integrity rules: SHA-256 of inputs, immutable once published, symlink-free parents, mode 0600, deterministic `handoff_id` | High |
| U-013 | C | Concurrency control: issue lock shared across claim checkouts, expected-`revision` check returning `conflict`, fsync of file and directory | High |
| U-014 | C | Lost-reply reconciliation through `worker-list`: one match repairs, zero or several go to a person; `adopt-mark` replays read first | High |
| U-015 | C | Approval carry-over rule: ownership transfer grants no extra approval; `approval_event_id` and current claim eligibility rechecked | Medium |
| U-016 | C | Crash-injection test plan (before and after nonce publication, startup, adoption marking, mirror writes, cleanup) | Medium |
| U-017 | C | Setup launch identity kept separate from the execution `launch` entry; legacy entries block automatic conversion | Medium |
| U-018 | C | Installed-path rule: installed instructions cite installed locations, not source-checkout paths | Low |

## Shared Assumptions

| # | Agreed Point (all three) | Unstated Preconditions | Classification | Level |
|---|--------------------------|------------------------|----------------|-------|
| A-001 | The coordinator, not the claim agent, owns the execution agent at `worktree` and `full` | There is exactly one live coordinator for the repo, it wakes on a schedule, and it can tell which coordinator is "primary"; none of the three says how a coordinator is identified or woken | UNSTATED [SHARED-ASSUMPTION] | L3 |
| A-002 | A durable file in the issue folder is the notification | The coordinator can read the claim checkout and the worktree paths; the file is fully written before the writing agent ends; a partial or torn file is detected. Only C covers torn writes (atomic replace, fsync) | UNSTATED [SHARED-ASSUMPTION] | L3 |
| A-003 | `adopt-create` gives start-at-most-once | Two coordinator wakes cannot reserve the same row at once; the adoption store serializes concurrent callers. A and B cite the row rules; C adds a lock | UNSTATED [SHARED-ASSUMPTION] | L3 |
| A-004 | `already_launched` (or an equivalent entry check) prevents a second agent | The check and the entry write cannot interleave across the watcher's re-armed claim and the coordinator. C states the check-before, write-after gap, so this is contradicted for A and B | CONTRADICTED | L3 |
| A-005 | The watcher side stays unchanged (it still launches one claim agent in the Coordinator worktree with the same prompt) | The claim agent reads the updated `claim.md` (installed copy, not a stale one) when the watcher starts it; a re-armed claim cannot run while the coordinator launches | UNSTATED [SHARED-ASSUMPTION] | L2 |
| A-006 | Level `none` is left alone | `none` shares no code path with the changed `brief.py`, `claim.md` Wave 7, or `launch-prompt.md`. A and B add byte-identical or unchanged-argv tests; C only lists "unchanged `none`/submit behavior" | STATED | L2 |
| A-007 | The launch-level guard and L2 hook will accept the new launch (new role or coordinator as launcher) | Enforcement observations (OB-H1) exist for the new launcher; A (R-3, R-5), B ("Not verifiable statically") and C ("observed governed-worker binding before rollout") all flag it | STATED | L3 |
| A-008 | The handoff carries facts and references, never executable issue text | The reader never interprets handoff fields as instructions; A has a closed `checks` list, B "No issue text enters the file", C "never executable issue text" | STATED | L2 |
| A-009 | The Wave 7 worktree `issue-<N>` is a clean place to start one agent (created or reused) | A reused worktree holds no leftover agent, pending record, or stale `launch-prompt.md`; B lists the stale-prompt check as unverified, C persists canonical worktree identity, A is silent | UNSTATED [SHARED-ASSUMPTION] | L3 |
| A-010 | The approval that authorised the claim still holds when the coordinator starts the agent later | No time limit or approval revocation between claim and a coordinator wake; only C rechecks ("current claim eligibility", "stale approval"); A and B do not | UNSTATED [SHARED-ASSUMPTION] | L3 |
| A-011 | The claim agent ends its turn after writing the handoff and does not act again | No resume or re-prompt of the claim session once the coordinator is starting the work agent; A says "ends its turn", B "never launches, messages workers or closes terminals", C requires proof sessions "stopped"; none states what stops a resumed session | UNSTATED [SHARED-ASSUMPTION] | L3 |

## Summary
- Total structural differences: 10
- Total content differences: 18
- Total contradictions: 8
- Total unique contributions: 18
- Total shared assumptions: 11 (STATED 3, UNSTATED 7 promoted as [SHARED-ASSUMPTION], CONTRADICTED 1)
- Highest-severity items (High): S-007; C-001, C-002, C-005, C-007, C-008, C-009; X-001, X-002, X-003, X-005, X-006; U-001, U-006, U-007, U-012, U-013, U-014
- Promoted [SHARED-ASSUMPTION] points: A-001, A-002, A-003, A-005, A-009, A-010, A-011
- Contradicted shared assumption: A-004
