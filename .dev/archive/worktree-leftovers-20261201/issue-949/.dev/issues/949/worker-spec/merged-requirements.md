---
title: "Issue 949: single coordinator ownership of governed claim work (requirements specification)"
issue: 949
generated_by: sc:adversarial
adversarial_status: partial
convergence_score: 0.915
convergence_gate: BLOCKED_BY_INVARIANTS
base_variant: C
unresolved_conflicts:
  - C-001
  - C-005
  - X-001
  - X-004
---
<!-- Provenance: This document was produced by /sc:adversarial (merge step, Step 5) -->

<!-- Base: Variant C -->

<!-- Incorporated from: Variant A, Variant B, plus merge-authored text and the coordinator's gap notes (Changes 22 to 25) -->

<!-- Merge date: 2026-12-01 -->

# Issue 949: Coordinator-Owned Handoff Contract (requirements specification)

<!-- Source: Base (original, modified) — header status line kept; document now a requirements specification -->

Status: this is a proposed contract, not a description of implemented behavior. A later design step consumes it. It states what must be true, not how the code does it. Where a variant gave mechanism (the `retire` verb, the `--role` flag, the `handoff.py` module), it is kept as a proposed contract and labelled so.

Reading rules:

- Text tagged "applies if OD-1 = keep" depends on whether an initial agent exists (Section 8, OD-1). Text tagged OD-2, OD-3 or OD-4 depends on that decision. This document settles none of them.
- Convergence: 0.915 on the diff-point score only. The gate is BLOCKED_BY_INVARIANTS because 11 high-severity invariants are unaddressed (Section 7).
- Citation convention: `$SRC` is `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude`. A citation marked UNVERIFIED was not re-read during the merge.

## 1. Root cause and what the issue gets wrong

<!-- Source: Variant B, Section 1 (1.1, 1.2), merged per Change #1 -->

### 1.1 Why a second owner exists

Wave 8 of the claim is split by level, not by actor. `$SRC/skills/sc-issue-protocol/refs/claim.md` (Wave 8, about line 104; UNVERIFIED line) runs Wave 8 only when `--pipeline` is not `none`, and whichever session ran the claim runs it. That session is the claim agent, which the watcher started. At level `none` the worker contract has the coordinator run the script's `worktree` step and then `worker-start` (`$SRC/core/WORKER-CONTRACT.md:316`). At `worktree` and `full` it says the claim launches its own agent and "the coordinator starts no worker for them" (`$SRC/core/WORKER-CONTRACT.md:314`). So the repository holds one coordinator-owned path and one claim-owned path, split only by that sentence.

### 1.2 What the issue gets wrong

1. The watcher does not alert the coordinator. The watcher itself launches the claim agent with `orca agent launch --worktree path:<Coordinator worktree> --surface terminal`; no coordinator message is sent anywhere in `$SRC/cli/issue_watch/launch.py:121-166`.
2. The Pipeline value is not always `none`. `build_claim_prompt` maps `None`, `Worktree`, `Full` and `Full Submit` to the `--pipeline` argument (`$SRC/cli/issue_watch/launch.py:135-142`).
3. Wave 8 is "split by level, not by actor" (1.1). The issue's "restricted initial agent" is a third agent, while the root problem is two owners; adding a third raises the count before cleanup. Whether the initial agent should exist is OD-1 (Section 8), not settled here.

## 2. Scope, non-goals and constraints

<!-- Source: Base (original), "Scope and Grounding" — kept as the source-grounded statement of the dedup gap -->

### 2.1 Scope

For watcher claims at `worktree` and `full` without submit, transfer execution exclusively to the project's primary coordinator. Whether a short-lived initial agent is retained is OD-1.

The watcher currently starts the claim session in its configured worktree and does not notify the coordinator: `$SRC/cli/issue_watch/launch.py:145-166`. Launch deduplication checks a launch entry before starting but writes that entry afterward, and a timeout removes the pending record despite possible startup: `$SRC/skills/sc-issue-protocol/scripts/orca_worktree.py:1757` (check), `:1863` (write), `:1832-1834` (unlink on failure or timeout, with the text "an agent may have started").

The reservation contract is conservative: only a newly created adoption row permits startup; reserved or uncertain rows require reconciliation (`$SRC/core/WORKER-CONTRACT.md:315`; the base also cites `$SRC/cli/issue_pipeline/approval_record.py:235-298`, UNVERIFIED). Preserve that rule.

<!-- Source: Variant A, Section 2 "Non-goals", merged per Change #2 -->

### 2.2 Non-goals

- Level `none` is unchanged (`claim.md:99`, UNVERIFIED line).
- The watcher's launch (`launch.py:145-166`), `PROMPT_PATTERN` and `GOVERNED_LEVELS_ALLOWED` stay unchanged (A-005 ACCEPT at 70; line numbers for the last two UNVERIFIED).
- `full --submit`: the base position is to preserve it as it is today. This is not a decision: see OD-3.

<!-- Source: Merge-authored per Change #3 (no variant source; seed brief constraints K3 and K4) -->

### 2.3 Constraints

- K-1 Approvals are given only through chat or a dashboard response; no file approval.
- K-2 No worker pushes, opens a pull request or comments on the issue.
- K-3 Worktrees are created only through Orca at its default location.
- K-4 No Orca link flags (`--issue`, `--pr`) are used for this repository.
- K-5 Edit `src/superclaude/`, then run `make sync-dev`; never stage `.claude/` mirrors.
- K-6 <!-- Source: Base (original), closing installed-path paragraph (U-018) --> Installed instructions reference installed or project primitive locations (for example `~/.claude/skills/<name>/SKILL.md`), not source-checkout paths. Watcher prompt validation is retained.
- K-7 Each project has one coordinator; when it is down nothing starts (`$SRC/core/WORKER-CONTRACT.md:311`).

## 3. Terms

<!-- Source: Merge-authored per Change #4 (all three variants fail Clarity 4) -->

Each definition is from the files the variants cite. "To confirm" marks a definition the merge could not source.

- **IR-4 preflight**: the check `enforcement_preflight(wt)` that `cmd_launch` runs before publishing a launch record; its failure gives `W-ENFORCEMENT-ABSENT` (`orca_worktree.py:1779-1796`).
- **L2 hook install**: `install_l2(wt)` and `l2_status(wt)`, the pre-push hook claim and its read-only recheck; the answer is advisory unless `IR7_REFUSE` is on (`orca_worktree.py:1799-1807`).
- **Launch-level guard**: the hook that refuses commands in a governed session by a text pattern, best effort (`WORKER-CONTRACT.md:319`). Its source was not read (to confirm).
- **OB-H1 observations**: the list of launch-level guard observations, many still unobserved (items 2, 3, 4, 6 to 9, L2 live refusal); cited from `refs/claim.md:143` (UNVERIFIED line) and the seed brief.
- **WC-13**: the worker-contract rule that a supervised worker may not run `worker-start`, `dispatch`, `task-create`, `agent launch` or `worktree create --agent` (seed brief; clause text to confirm).
- **WC-16**: the coordinator loop rule (`WORKER-CONTRACT.md:307`): the sweep and `/sc:sweep`, re-armed waits; person-started sessions are observed, never messaged.
- **Adoption row**: the record created by `adopt-create` before `worker-start` and marked `started` (with the Dispatch id) or `uncertain` by `adopt-mark` (`WORKER-CONTRACT.md:315`).
- **Dispatch**: Orca's record of one `worker-start`; its id is unique and appears in `worker-list`.
- **Nonce**: the single-use value in the `[sc-launch:v1:<nonce>]` marker that binds one governed session to its launch record (`orca_worktree.py:1810, 1828`).
- **Governed path**: starting an agent through `cmd_launch` or `worker-start`, which publish a nonce and an adoption row; `orca agent launch` run by hand is not governed (`orca_worktree.py:1839-1842`).
- **Launch entry**: the `launch` key in `worktree.json` and its git-dir mirror that `already_launched` reads (`orca_worktree.py:1753-1770`).
- **W-01**: an earlier review finding that the launched second agent is not Run-bound (seed brief). **Run**: an Orca grouping of Dispatches that a coordinator binds with `run-use` (see 4.4).

## 4. Roles and end-to-end sequence

<!-- Source: Variant A, Sections 3 and 4, merged per Change #5 (rewritten to the base's states) -->

### 4.1 Roles


| Role                                   | Started by       | Location             | Scope                                                          | Enforcement                      |
| -------------------------------------- | ---------------- | -------------------- | -------------------------------------------------------------- | -------------------------------- |
| Watcher                                | cron             | none                 | builds and launches the claim prompt                           | none                             |
| Claim agent                            | watcher          | Coordinator worktree | claim Waves 0 to 7; person-style session (outside WC-13)       | none                             |
| Initial agent (applies if OD-1 = keep) | claim agent      | `issue-<N>`          | setup and preflight only; writes the handoff                   | its own nonce, level `worktree`  |
| Coordinator                            | person or script | Coordinator worktree | adopts the issue, closes earlier agents, starts the work agent | not governed                     |
| Work agent                             | coordinator      | `issue-<N>`          | runs the stage chain from `launch-prompt.md`                   | a fresh nonce at the claim level |


### 4.2 End-to-end sequence


| Step                                                                                    | Actor         | Action                                                                                                                                                                                                                                                                                                                                                                          | State after this step                           |
| --------------------------------------------------------------------------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| 1                                                                                       | Watcher       | Launches `/sc:issue --claim <N> --pipeline <worktree|full> --stage <s>` in the Coordinator worktree (`launch.py:140`, `:153-166`).                                                                                                                                                                                                                                              | claimed                                         |
| 2                                                                                       | Claim agent   | Waves 0 to 6 unchanged; Wave 7 creates or reuses `issue-<N>` and closes the first tab.                                                                                                                                                                                                                                                                                          | worktree-ready                                  |
| 3 (applies if OD-1 = keep)                                                              | Claim agent   | Verifies the primary coordinator is available (FR-1.5); runs `launch --role setup`: preflight, L2 install, handoff `requested`, nonce A at level `worktree`, then the initial agent; ends its turn.                                                                                                                                                                             | worktree-ready (initial start intent persisted) |
| 4 (applies if OD-1 = keep)                                                              | Initial agent | Runs the setup checks inside the worktree, sets the handoff to `ready` or `failed`, ends its turn; runs no stage command.                                                                                                                                                                                                                                                       | handed-off                                      |
| 5                                                                                       | Coordinator   | At its next wake, finds the handoff through the `/sc:sweep` report (as it finds `stage.md`, `WORKER-CONTRACT.md:322`), reads `claim-status`, rechecks approval, runs `adopt-create`.                                                                                                                                                                                            | handed-off                                      |
| 6 (applies if OD-1 = keep for the initial agent; the claim terminal applies either way) | Coordinator   | Closes the earlier agents by recorded identity only, after proving them stopped, or records `cleanup-blocked` (FR-8; OD-2).                                                                                                                                                                                                                                                     | handed-off                                      |
| 7                                                                                       | Coordinator   | Starts the work agent (OD-4 decides the verb; see 4.3 and FR-6). With `worker-start`: `pending` publishes nonce B once, the nonce and start intent are written into the handoff, `brief.build` is called with `level`, a `launch` row, stage `implement` and nonce B, then `worker-start --worktree path:<wt> --agent claude --spec <brief>` runs; the row is marked `started`. | coordinator-agent-started                       |
| 8                                                                                       | Work agent    | Follows `launch-prompt.md`; writes `stage.md`, `result.md` and `continue.md`; reports `worker_done`. Stage progress, Completion and Continuation duties apply (`WORKER-CONTRACT.md:319-324`).                                                                                                                                                                                   | coordinator-agent-started                       |
| 9                                                                                       | Coordinator   | Verifies removal of temporary terminals and dead-session bindings; records the handover (FR-8, 5.4).                                                                                                                                                                                                                                                                            | cleaned-up                                      |


Step 7 rests on the launch-level guard accepting a coordinator-started governed agent; that is INV-006 and RK-1.

<!-- Source: Merge per Change #22 — coordinator's notes (gap-probe.md GAP-1), not debated by the advocates -->

### 4.3 A Task and a Dispatch id for worktree and full claims

Provenance: this subsection and 4.4 come from the coordinator's own notes (`Coordinator/.dev/issues/949/draft-notes.md` lines 28-35 and `Coordinator/.dev/issues/766/run-id-research.md`, not re-read here) and from `gap-probe.md`. The three advocates did not debate them.

- GAP-1-R1 For `worktree` and `full` without submit, the coordinator starts the work agent only with `worker-start`, after `adopt-create`. This replaces the sentence "the coordinator starts no worker for them" (`WORKER-CONTRACT.md:314`). `orca agent launch` stays for the claim agent and for `full --submit` and `none` as today. Test: a text-agreement test on the contract plus a `worker-list` row with a Dispatch id after a simulated claim.
- GAP-1-R2 The coordinator-side start path never runs `cmd_launch` for a coordinator-owned level; `cmd_launch` stays the claim-time path only. Test: an argv snapshot shows `worker-start`, not `orca agent launch`.
- GAP-1-R3 A claim that cannot reach a coordinator ends with the handoff ready and no Task; closeout then records `task: not_reached` with that reason, not a fault. Test: closeout on a handoff-only issue ends with a stated status.
- Reason: closeout finds a worker's Task only through `--dispatch`; `cmd_launch` runs `orca agent launch` (`orca_worktree.py:1826-1829`), which creates no Task, so a launched agent's closeout item always ends `not_reached` (INV-014, INV-015).
- The claim agent's terminal and the initial agent's terminal never have a Task, whichever start is chosen.
- Lean after this evidence: the coordinator starts the work agent with `worker-start`. The choice stays an owner decision (OD-4).

<!-- Source: Merge per Change #23 — coordinator's notes (gap-probe.md GAP-2), not debated -->

### 4.4 One Run per coordinator

- GAP-2-R1 The coordinator holds exactly one Run for work it starts (the Run it is bound to). After a restart it rebinds with `run-use` to the Run named by the last `execution` entry in the handoff. It never runs `run-create` for a claim wake.
- GAP-2-R2 At each wake, for every claim with a started Dispatch, the coordinator reads `worker-list --run <that Run>` and `task-list --run` (read-only, no bind), so a finished worker in another Run is seen even when `check` is fenced. Test: a fixture with a settled row in an unbound Run is found and routed to a person, not dropped.
- GAP-2-R3 The brief tells the work agent nothing about Runs. The coordinator never takes a Run id from a file or the brief; the Run id comes from Orca (INV-018).
- Open issues 755 and 786 own the Run rule. This specification depends on them and states only the minimal rule above meanwhile (INV-016).

## 5. Notification channel and handoff document

<!-- Source: Variant B, Section 4, merged per Change #7 -->

### 5.1 Channel choice


| Channel                  | For                                                                                                                                                                                                                               | Against                                                                                                                                                                                                                                                                                                      |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Orca message             | Immediate delivery.                                                                                                                                                                                                               | The claim agent has no known coordinator address (the watcher gives none, `launch.py:121-166`). A message to a down coordinator is lost, and nothing starts while the coordinator is down (`WORKER-CONTRACT.md:311`). WC-16: sessions are observed, not messaged. A delivery receipt is not proof of a read. |
| File in the issue folder | The coordinator already adopts from `issue-summary.md` and `next-steps.md` (`WORKER-CONTRACT.md:313`) and reads `stage.md`, `result.md`, `continue.md` at each wake (`:322`, `:324`). A file survives a coordinator that is down. | One wake of latency. A stale file must be ignored once `worktree.json` holds a `launch` entry; that entry is the truth.                                                                                                                                                                                      |
| Watcher store entry      | Durable; already holds the `claimed` entry.                                                                                                                                                                                       | The coordinator treats the store as read-only (`WORKER-CONTRACT.md:313`); a claim agent write adds a second writer to `dispatch.json`; it changes watcher code and tests for no gain.                                                                                                                        |


Conclusion (all three variants agree): the file is the notification; optional messages only speed up discovery, and a missing message cannot lose work. If the coordinator never acts, the worktree stays with no work agent, visible in `orca worktree ps` with an empty `agents` list. Watcher dispatch data stays read-only.

<!-- Source: Variant A, Section 5, merged with Base FR-2/FR-3/FR-4, per Change #8 (one file; replaces the base's two-file split) -->

### 5.2 One versioned handoff file

One file replaces the base's two files (`handoff.json` and `coordinator-handoff.json`). Its absolute location is discoverable from the watcher claim context. The location is a design question: candidates are the worktree issue directory (`<worktree>/.dev/issues/<N>/handoff/<handoff_id>.json`, GAP-4-R2) and the claim checkout issue directory (base FR-3). The requirements below hold for either.

The file has two parts.

- Setup part, immutable once published: `schema` (`sc-handoff/v1`), `handoff_id`, `repo`, positive integer `issue`, `approval_event_id`, `stage`, `level`, `submit: false`, `worktree_path`, `worktree_id`, `branch`, `claim_session_id`, `initial_session_id` and `initial_terminal` (OD-1 = keep), `created_at`, `inputs`, `preflight`, `outcome` (`ready|blocked|failed`). `inputs` maps each required claim artifact to its absolute path and SHA-256. `preflight` records each named check, its result and a fixed reason code.
- Progress part, mutable under the `revision` check: `state`, `revision`, `claim`, `initial`, `execution`, `cleanup`, `coordinator_id`, `handoff_sha256`, `updated_at`, nullable `error_code`.

Rules:

- The reader refuses an unknown `schema` and a backward state move.
- A conflicting retry of the setup part is refused, not overwritten. The field partition must be exact: an update of the progress part must not be able to change setup evidence (RK-6).
- The first write uses exclusive create on the final name (INV-003).
- The record holds facts and references, never executable issue text or approval (A-008 ACCEPT).
- Handoff fields are data; the coordinator validates the record and its worker reads it before any stage.

<!-- Source: Merge per Change #24 — coordinator's notes (gap-probe.md GAP-3), not debated -->

### 5.3 Key every attempt by Dispatch id

- GAP-3-R1 Before the start the record is keyed by `handoff_id`. After `adopt-mark started` it carries `dispatch_id` and `run_id`, read from Orca (`worker-list`), never from a file. A lookup by worktree returns a list (the coordinator's notes report 12 of 162 worktrees spanning Runs, one spanning 13; not re-checked here). The coordinator accepts a record only when its `dispatch_id` equals Orca's row (INV-017).
- GAP-3-R2 A second attempt in the same worktree under another Run writes a new entry. It never overwrites or clears the earlier one. Test: two attempts, two Runs, one worktree.

<!-- Source: Merge per Change #25 — coordinator's notes (gap-probe.md GAP-4), not debated -->

### 5.4 The handoff in the worker contract; the handover record

- GAP-4-R1 `WORKER-CONTRACT.md` gains a "Handoff" duty with this fixed order: the claim agent writes the handoff and ends; the coordinator reads it; the coordinator reserves; the coordinator starts the work agent; the coordinator closes the old terminal by recorded handle only.
- GAP-4-R2 The handoff holds: `handoff_id`, repo, issue, approval event id, stage, level, worktree path and id, the old agent's terminal handle and session id, the input files with SHA-256, what was done and what remains, and a `dispatch_id`/`run_id` pair the coordinator fills from Orca after the start. Layout: one file per attempt, with a pointer `.dev/issues/<N>/handoff/by-dispatch/<dispatch_id>` after the start. The human-readable `handoff.md` and `new-session-prompt.md` of past manual takeovers (issue-468, issue-766, issue-891, issue-942, run-ledger; named in the coordinator's notes) are bodies the coordinator copies in, never the source of identity (INV-020).
- GAP-4-R3 The record of a handover is a `cleanup` entry: old handle, who closed it, time, result (`closed`, `already_gone`, `blocked`), and a note in the issue's work report. It does not depend on an Orca Task (INV-019). Test: closing a terminal that has no Task still leaves the entry.

## 6. Functional requirements

<!-- Source: Base (original, restructured) — FR-1 to FR-8 split to one testable line each per Change #9 (Variant A style); additions per Changes #6, #10 to #14 -->

Group labels are the base's eight topics. Each line carries one label so other sections can cite it.

### FR-1. Roles and authority

- FR-1.1 The claim agent performs the existing claim checks and worktree preparation.
- FR-1.2 (applies if OD-1 = keep) The initial agent may inspect copied inputs, perform setup and enforcement preflight, publish its handoff and exit.
- FR-1.3 (applies if OD-1 = keep) The initial agent must not execute stages, create subordinate agents, commit, push, or write issue or Project state. It must not launch, message or close agents (WC-13, INV-007).
- FR-1.4 Only the primary coordinator creates the execution worker, in the exact prepared worktree.
- FR-1.5 Before either new agent starts, verify that the primary coordinator is available. Absence or uncertainty queues the request without startup. The lookup mechanism is unspecified (INV-011, RK-9).
- FR-1.6 No substitute coordinator is elected.

### FR-2. Handoff record (setup part, see 5.2)

- FR-2.1 The setup part holds the fields listed in 5.2.
- FR-2.2 `inputs` maps each required claim artifact to its absolute path and SHA-256; `preflight` records each named check, result and fixed reason code.
- FR-2.3 The coordinator validates the record; its worker reads it before any stage.
- FR-2.4 The record contains facts and references, never executable issue text or approval.
- FR-2.5 Successful publication makes the setup part immutable; a conflicting retry is refused, not overwritten.
- FR-2.6 The `preflight` checks are a closed enum, and each check is traced to the requirement that allows it (a ccsession check is not allowed where FR-1.2 does not list it; this avoids Variant A's contradiction A-3).

### FR-3. Durable notification and progress (progress part, see 5.2)

- FR-3.1 The file is created by the claim script before any new agent starts. A validated helper makes later role-authorized updates; the coordinator reads it at every wake.
- FR-3.2 Its absolute location is discoverable from the watcher claim context.
- FR-3.3 <!-- Source: Base (original, modified) — hedge "where applicable" replaced per Change #14 --> Required keys per role object: `claim` (operation id, session id, terminal or null); `initial` (session id, terminal, launch time; OD-1 = keep); `execution` (Dispatch id, terminal, nonce, start-intent id). A key not yet known is `null`.
- FR-3.4 A `null` identity blocks any identity-dependent action.
- FR-3.5 Notification delivery is file discovery. Optional messages only accelerate discovery; a missing message cannot lose work.
- FR-3.6 Watcher dispatch data stays read-only.

### FR-4. Atomicity and validation

- FR-4.1 `handoff_id` is derived deterministically from repository, issue, approval event, stage and worktree identity.
- FR-4.2 Updates are serialized under an issue lock shared across claim checkouts.
- FR-4.3 An update requires the expected `revision`; a stale writer receives `conflict` and nothing changes.
- FR-4.4 Validate closed enums, identity matches, canonical worktree membership and symlink-free artifact parents.
- FR-4.5 Write JSON through an exclusive same-directory temporary file, flush and fsync, atomically replace, then fsync the directory.
- FR-4.6 A record containing session identifiers has mode 0600.
- FR-4.7 A malformed record is rejected, not treated as absent.
- FR-4.8 Every helper call returns one JSON result with `status` (`advanced|already|blocked|conflict|failed`), `state`, `revision` and a fixed `reason`.
- FR-4.9 Multiple files are not one transaction: recovery reconciles durable identities before advancing. The base's recovery text is not a complete algorithm (RK-7).
- FR-4.10 The adoption store serializes concurrent callers (A-003).

### FR-5. State transitions and retries

- FR-5.1 claimed: bind the watcher claim and approval event. Repeating the same identity returns `already`; changed inputs require review.
- FR-5.2 worktree-ready: reuse the existing worktree lookup, finish copying inputs, persist canonical identity. A retry never creates another matching worktree. Persist the initial-start intent before launch (OD-1 = keep); an ambiguous startup blocks another attempt.
- FR-5.3 handed-off: validate a ready handoff and its digest. The notification already identifies the request, so the coordinator can discover publication after either agent dies.
- FR-5.4 handed-off: before execution startup, prove the earlier sessions stopped, and close their recorded terminals or record `cleanup-blocked` (OD-2). A ready file alone is insufficient.
- FR-5.5 coordinator-agent-started: require a reserved adoption, current claim eligibility, fresh enforcement checks and a confirmed coordinator-owned Dispatch. Replay repairs records and never starts again.
- FR-5.6 cleaned-up: verify removal of temporary terminals and dead-session bindings. Retain the handoff, notification tombstone, adoption and execution launch identity. Replay verifies absence and succeeds without deleting more resources.
- FR-5.7 Errors retain the last committed state plus a reason; they never reset it to `claimed`.

### FR-6. Adoption and launch binding

- FR-6.1 Reserve through `adopt-create` before the execution start; only `created` authorizes the call.
- FR-6.2 The adoption stays keyed by issue and stage in its existing store; the handoff links its approval event and worktree.
- FR-6.3 Existing rows reconcile; they are not deleted to permit a new claim.
- FR-6.4 `adopt-mark started` records the confirmed Dispatch; an ambiguous response becomes `uncertain`.
- FR-6.5 A repeated mark first reads the row and accepts an identical settled value without issuing an invalid transition.
- FR-6.6 <!-- Source: Variant A, Section 4 step 7 and FR-5, merged per Change #6 --> The coordinator publishes the execution nonce once through `pending`, writes the nonce and start intent into the handoff, builds the brief with `level`, a `launch` row ("Read .dev/issues/{N}/launch-prompt.md and follow it."), stage `implement` and that nonce, then starts the worker with `worker-start` on the exact worktree. The verb is OD-4.
- FR-6.7 `pending` publishes afresh on every call, so it is not idempotent. A retry reuses the saved intent and does not call it again (C-007).
- FR-6.8 Never remove pending state merely because a response timed out (X-005).
- FR-6.9 Level `none` brief output stays byte-identical (A-006 ACCEPT at 90).
- FR-6.10 <!-- Source: Variant A, FR-2 and FR-3, merged per Change #10 --> (applies if OD-1 = keep) `cmd_launch` accepts one `--role {setup,work}` argument, default `work`. With `setup` it renders the setup block of `launch-prompt.md` and publishes the nonce at level `worktree`. The failed-launch file removal in Variant A is not kept (X-005).
- FR-6.11 (applies if OD-1 = keep) The setup identity is kept apart from the execution `launch` entry. The execution entry and worktree mirror add handoff, Dispatch, terminal, nonce and start-intent identity, and keep level, submit and time. Legacy entries block automatic conversion and require reconciliation (U-017).
- FR-6.12 Each governed session has its own nonce. The execution nonce is persisted before startup and its marker is in the coordinator brief.
- FR-6.13 Preserve the IR-4 checks, the L2 installation and check with its advisory policy, and session binding.
- FR-6.14 <!-- Source: Variant B, FR-5, merged per Change #12 --> A `W-ENFORCEMENT-ABSENT` or `W-LAUNCH-FAILED` result leaves the handoff unchanged. The coordinator reports to the person; nobody starts an agent by hand, because a hand-started agent is ungoverned (`orca_worktree.py:1839-1842`; the base cited `claim.md:134`, UNVERIFIED line).
- FR-6.15 Eligibility (approval, assignment, labels) is rechecked at the coordinator's start (A-010 REJECT outcome; C-015).

### FR-7. Execution semantics

- FR-7.1 `brief.build` accepts `level` in {`none`, `worktree`, `full`}; for `worktree` and `full` it emits the `launch` row, accepts stage `implement`, and requires `nonce`. It keeps its closed-input and nonce validation.
- FR-7.2 `worktree` keeps its implementation approval boundary; `full` keeps its authorized chain.
- FR-7.3 Ownership transfer grants no additional approval.
- FR-7.4 Workers invoke stages through their skills and report to the coordinator; they do not launch workers or perform coordinator completion writes.
- FR-7.5 Existing progress and continuation rules remain enforced.
- FR-7.6 <!-- Source: Variant B, FR-7, merged per Change #13 --> For a re-armed Implement claim, the coordinator writes `continue.md` into the worktree copy only (`claim.md:139`) and reaches the agent through the recorded terminal. If no handle is recorded it reports and does not guess (INV-012).
- FR-7.7 The brief carries a handoff reference, which includes the Dispatch id once known (INV-021).

### FR-8. Failure recovery and cleanup

- FR-8.1 Claim death after worktree creation leaves discoverable intent.
- FR-8.2 (applies if OD-1 = keep) Initial death before handoff blocks execution; after a durable handoff the coordinator can finish adoption.
- FR-8.3 Coordinator downtime leaves records queued.
- FR-8.4 A lost `worker-start` reply requires `worker-list` reconciliation: one matching Dispatch repairs state; zero or several matches require a person, never an automatic second start.
- FR-8.5 Missing heartbeats are not proof of death.
- FR-8.6 Cleanup targets only recorded, freshly verified temporary identities.
- FR-8.7 <!-- Source: Variant A, Section 6 and FR-6 (without automated release), merged per Change #11 --> Cleanup acts only on identities recorded in the handoff. A second run reports `already_retired` and changes nothing. No execution nonce is published until cleanup has finished or been recorded as `cleanup-blocked` (the choice between them is OD-2). The `retire` verb name is a proposed contract.
- FR-8.8 Close terminals and confirm session termination before removing their pending, session and approval bindings.
- FR-8.9 Never remove the execution worker's binding, and never blanket-delete a store.
- FR-8.10 Releasing a dead session's record stays a person's step (`refs/claim.md:130`, UNVERIFIED line; C-006 at 89, X-007 at 99). A dead-session path needs a narrowly authorized host-side route that does not weaken live-session protection. If none exists, record `cleanup-blocked`, retain evidence and escalate.
- FR-8.11 Preserve transcripts and ownership tombstones.
- FR-8.12 The unresolved handle case (claim terminal handle null) is not resolved from `operation_id` (unverified, RK-3); the coordinator reports and leaves the terminal.
- FR-8.13 The handover is recorded as in GAP-4-R3 (5.4).
- FR-8.14 The tension between "cleanup finishes first" (FR-8.7) and "`cleanup-blocked` is the usual outcome" (FR-8.10) is recorded under OD-2 (INV-009) and is not resolved here.

## 7. Invariants that the design must satisfy

<!-- Source: Merge per Change #15 (invariant-probe.md) and its Addendum (gap-probe.md); mandatory section -->

The invariant probe found 13 items (2 addressed, 11 unaddressed; 6 high) and the gap probe 8 more (INV-014 to INV-021). Together: 21 findings, 18 unaddressed, of which 11 are HIGH (INV-001, 002, 003, 004, 006, 013, 014, 015, 016, 017, 019) and 7 MEDIUM. This is why `convergence_gate` is BLOCKED_BY_INVARIANTS. "Named open risk" means the design may not claim to have solved it. The base's 5/5 on edge cases is a rubric result, not a claim of completeness.

### 7.1 HIGH items

- **INV-001 (resumed claim session).**
  - Requirement: the coordinator starts the execution agent only after the recorded claim and initial sessions are shown not live. Test: a stub holding a live claim session expects a refusal and an escalation.
  - Named open risk RK-4: after the start nothing fences a claim session that a person resumes or types into; the design can only detect it (INV-013 counting).
- **INV-002 (default first tab).**
  - Requirement: the first tab Orca opens is closed, or recorded as a non-agent, in every path that creates the worktree. On the claim path Wave 7 closes it (`orca_worktree.py:603-620`, UNVERIFIED line).
  - Named open risk RK-5: no variant covers a coordinator-created worktree; this stays open until the design covers it.
- **INV-003 (`already_launched` gap).**
  - Requirement: create a start-intent record with exclusive create on its final name before `orca agent launch` or `worker-start`; a timeout never removes it; an existing intent blocks the next start. Test: inject a timeout after the create and assert a second start is refused.
  - The existing unlink at `orca_worktree.py:1832` is not an acceptable retry path.
- **INV-004 (re-armed claim).**
  - Requirement: a claim run that finds a handoff, a launch entry or an adoption row for the same issue and stage starts no agent and writes no new handoff. Test: the watcher re-run stub.
  - Named open risk RK-12: the watcher side is unchanged (A-005), so this check lives in the claim's instructions, not in code the watcher runs. A person's Status move re-arms the claim (`WORKER-CONTRACT.md:324`).
- **INV-006 (guard acceptance).**
  - Not statically verifiable. Requirement: a guard or L2 refusal fails closed (FR-6.14). Rollout condition: observed governed-worker binding for a coordinator-started agent (the OB-H1 items) before the change ships.
  - Named open risk RK-1.
- **INV-013 (sufficiency).** The design guarantees at most one agent started through governed paths (`cmd_launch` or `worker-start`, counted by nonce publication and adoption rows) for one issue worktree. It does not guarantee exactly one active agent, because `orca agent launch` is an ordinary command that any session or person can run, and the nonce and `already_launched` checks cannot see such a session. The acceptance test counts two numbers: (a) governed starts for the issue, at most 1; (b) live agent sessions in the worktree from the terminal list and `worker-list`, expected 1 and reported, not enforced. Records (launch entries, adoption rows, session files) are not counted as agents (INV-009). The seed brief's "exactly one active agent" (SC1) is restated this way in AC-1. Falsifying conditions: INV-001, 002, 004, 003 and 006.
- **INV-014 (closeout reach).** Closeout settles a worktree or full claim's Task only with a Dispatch id. Requirement: the start is `worker-start` (4.3, OD-4). If it is not, the task item ends `not_reached` and the spec must say so (GAP-1-R3).
- **INV-015 (Dispatch id location).** Requirement: the Dispatch id is recorded in the handoff and the adoption row where closeout and the sweep find it, and it is passed to `/sc:closeout --dispatch` (FR-3.3, 5.3). The handoff written before the start cannot hold it; it is filled after `adopt-mark started`.
- **INV-016 (one Run).** Requirement: GAP-2-R1 to R3 (4.4). Named open risk RK-10: the Run rule is owned by issues 755 and 786, and the effect of `run-use` is unverified in the coordinator's notes.
- **INV-017 (many attempts per worktree).** Requirement: lookups by worktree return a list; zero, one and many attempts are all handled; a record is accepted only when its `dispatch_id` equals Orca's row; a second attempt writes a new entry (5.3).
- **INV-019 (handover record).** Requirement: a `cleanup` entry records old handle, who closed it, time and result, with no Task needed (GAP-4-R3). `cleanup-blocked` needs an evidence field for a handle that was never recorded (INV-008).

### 7.2 MEDIUM items

- **INV-007** Cite the contract clause that lets the coordinator close another session's terminal, or do not close it. The setup agent must not launch, message or close (WC-13).
- **INV-008** State the rule for zero, one and many recorded sessions, including several claim terminals after a re-armed claim.
- **INV-009** The invariant counts live agents. A stale session record that only a person can release must not be counted as a second agent.
- **INV-010** Name one authoritative count and the reconciliation order among the launch entry, the adoption row and the terminal list or `worker-list`.
- **INV-011** Define "primary coordinator"; give the handoff an expiry or recheck; fence a coordinator that returns after a replacement has acted.
- **INV-018** The Run id comes from Orca, never from a file or the brief (GAP-2-R3); the `worker-start` result may lack a Run id, so read it back with `worker-list`.
- **INV-020** A bridge rule: an old agent asked for `handoff.md` writes a file the coordinator ignores, unless 5.4 (GAP-4-R2) makes those files bodies only. `WORKER-CONTRACT.md:314` and `:316` currently say the opposite and must change.

### 7.3 Addressed findings, with residual

- **INV-005** (one nonce binds one session; publication precedes start): addressed by FR-6.7 and FR-6.12. Residual: when an initial agent is retained, its nonce binding and the work agent's binding must not overlap in one worktree (unspecified).
- **INV-012** (`continue.md` loop with a different start path): addressed by FR-7.6. Residual: the coordinator needs the work agent's terminal handle, which a `cmd_launch`-started agent only gives through `find_handle` (`orca_worktree.py:1851`, may be `None` and then `W-LAUNCH-NOT-CCSESSION`).
- **INV-021** (brief finds its handoff after a Run change; low): addressed in intent by FR-7.7; otherwise it falls under INV-015.

### 7.4 Assumptions carried from the debate

<!-- Source: Merge per Change #16 (scoring-matrix.md) -->


| ID    | Assumption                                                  | Outcome                         | Feeds                |
| ----- | ----------------------------------------------------------- | ------------------------------- | -------------------- |
| A-001 | Coordinator identity and wake discovery are specified       | QUALIFY                         | FR-1.5, INV-011      |
| A-002 | Atomic replace, fsync; an invalid record blocks             | QUALIFY                         | FR-4.5, FR-4.7       |
| A-003 | The adoption store serializes concurrent callers            | QUALIFY                         | FR-4.10              |
| A-004 | `already_launched` alone is a duplicate guard               | REJECT                          | prohibition; INV-003 |
| A-005 | The watcher argv stays unchanged and tests pin it           | ACCEPT                          | 2.2                  |
| A-006 | Level `none` is protected by byte-identical tests           | ACCEPT                          | FR-6.9               |
| A-007 | The guard accepts the new launcher                          | ACCEPT (all flag the OB-H1 gap) | INV-006              |
| A-008 | Handoff fields are data, never executable text              | ACCEPT                          | FR-2.4               |
| A-009 | A reused worktree is checked for leftover records or agents | QUALIFY                         | FR-5.2               |
| A-010 | Approval is not rechecked at start                          | REJECT                          | FR-6.15              |
| A-011 | Ending a turn stops a session                               | QUALIFY                         | INV-001              |


Prohibitions from the REJECT rows: do not treat `already_launched` as the only guard against a duplicate; do not start without rechecking eligibility.

## 8. Open decisions for the owner

<!-- Source: Merge per Change #17 (scoring-matrix.md unresolved points; Variant B for U-007 and X-002; Change #22 evidence for OD-4); mandatory section -->

**This merge does not settle any decision in this section.** Text that depends on a decision is tagged with the decision ID. The base's kept position on a point is the base's, not a ruling.

Convergence reached 0.915 on the diff-point score only. The four unresolved points (C-001, C-005, X-001, X-004) all turn on one question: whether an initial agent exists and how earlier sessions are closed.

### OD-1: does an initial agent exist (C-001, X-001)

- Options: (a) keep it (Variants A and C); (b) drop it, so the claim ends after Wave 7 and the coordinator starts the only agent (Variant B; the smallest design, U-007).
- Debate: unresolved at 50, no majority; each advocate held 55 to 60 in round 2. Both keep-advocates lowered their confidence and conceded the added value is not shown (A: "That benefit is small"; C: "has not demonstrated enough additional value").
- Lean: toward (b), because it needs the least machinery and removes the cleanup problem. The lean is weak, and the issue text asks for the role (seed brief Q4).
- If (b): delete the lines tagged "applies if OD-1 = keep" (4.1 row, steps 3 and 4, FR-1.2, FR-1.3, FR-6.10, FR-6.11, FR-8.2, `initial` keys) and use Variant B's file list (Section 10).

#### User Decision: Option B
### OD-2: how earlier agents are closed (C-005, X-004)

- Options: (a) closure required, by recorded identity, after proving the sessions stopped; else `cleanup-blocked` and escalate (C); (b) closure optional, only for an idle claim terminal, never blocking (B); (c) required closure through a `retire` verb that acts on recorded handles (A).
- Debate: unresolved at 50; round 2 C 60, B 55 to 60, A 55.
- Settled outside this decision: no automated release of dead-session records (C-006 at 89, X-007 at 99).
- Lean: a slight edge to (a), five to ten points only.
- Dependencies: depends on OD-1 (without an initial agent only the claim terminal exists); sets whether a blocked cleanup delays the start (INV-009, FR-8.14).
#### User Decision: a
### OD-3: `full --submit` (X-002)

- Options: (a) it stays on the claim-launch path as today (Variant A; the base; the seed brief says to preserve it unless analysis shows a change is needed); (b) it moves to the coordinator with the other governed levels (Variant B).
- Debate: B won at 60; B and C chose B in round 2 (C moved from A); A held at 75. B's argument: `--submit` is only a prompt flag legal with level `full` (`orca_worktree.py:796, 1923, 1934, 1950`, UNVERIFIED), so the launched agent opens the PR whoever calls `launch`; keeping the claim as launcher leaves two owners at a governed level. C's reservation: equal prompt rendering does not settle authorization or scope. A's reason for keeping it: a supervised worker may not push or open a PR under the owner rules.
- Lean: toward (b), confidence 55 to 60. The owner never said whether submit counts as part of `full`.
- If (a): AC-6 applies. The base text keeps (a) only because it is the base.
#### User Decision: Option B 

### OD-4: who starts the work agent, `worker-start` or `cmd_launch` (X-003, C-002 family)

- Options: (a) the coordinator uses `adopt-create`, `pending`, `brief.build` and `worker-start` (Variants A and C; won C-002 and X-003 at 80); (b) the coordinator runs `orca_worktree.py launch` itself with no brief (Variant B).
- New evidence from the coordinator's notes (Change #22, not debated): only `worker-start` creates a Task and a Dispatch id, so closeout's task item (`--dispatch`) works only under (a); under (b) INV-014 stays open and the base's "confirmed coordinator-owned Dispatch" (FR-5.5) cannot be met.
- Lean: toward (a). It stays an owner decision.
- If (b): Section 10 shrinks to `claim.md` and `WORKER-CONTRACT.md`, and no brief change is made.
#### User Decision: Option A

### Other items the owner should see

- AC-1 is reworded on purpose (INV-013): at most one governed start, with the live-agent count reported. This weakens the seed brief's SC1 ("exactly one active agent").
- Cleanup of dead-session records stays a person's step.
- Run ownership depends on open issues 755 and 786.

## 9. Acceptance criteria and tests

<!-- Source: Variant A, Section 10, merged per Change #18 (labelled ACs); base criteria 2 to 4 kept as AC-2 to AC-4 -->

### 9.1 Acceptance criteria

- AC-1 (reworded, INV-013) Each affected level produces one ready handoff and at most one governed start for the issue worktree. The test reports the live agent count from the terminal list and `worker-list` (expected 1; reported, not enforced). Temporary sessions are stopped, or `cleanup-blocked` is recorded, before execution begins.
- AC-2 (FR-4, FR-5) Concurrent claims, duplicate wakes, stale revisions and replay after every transition yield at most one start per role.
- AC-3 (reworded, INV-004) Running the claim twice produces at most one governed start.
- AC-4 (FR-6.7, FR-6.8) Crash injection before and after nonce publication, startup, adoption marking, mirror writes and cleanup: an ambiguous outcome never triggers a blind retry.
- AC-5 (FR-2, FR-4) Reject wrong repository or worktree, changed input hashes, malformed JSON, symlinks, stale approval and reused session identity.
- AC-6 (FR-7, FR-6.9) Verify stage boundaries, nonce binding, enforcement refusal, unchanged `none`, and repeated cleanup preserving unrelated sessions.
- AC-7 (Variant A AC-5) With a `failed` handoff, no `pending` call and no `worker-start` call is made.
- AC-8 (Variant A AC-4) `brief.build(N, "plan")` output is byte-identical to before the change.
- AC-9 (Variant A AC-6; applies only while OD-3 = keep) `full --submit` makes the same argv calls as before (snapshot test).
- AC-10 (INV-003) A timeout injected after the start-intent create leaves the intent in place and a second start is refused.
- AC-11 (INV-017, GAP-3-R2) Two attempts under two Runs in one worktree write two entries; neither overwrites the other.
- AC-12 (GAP-1-R2) After a simulated claim at `worktree`, an argv snapshot shows `worker-start` and `worker-list` shows a row with a Dispatch id (while OD-4 = (a)).

<!-- Source: Base (original) test file list, plus Variant B tests per Change #19 -->

### 9.2 Tests and gates

- Extend `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/skills/test_issue_orca_worktree.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/issue_watch/test_launch.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/issue_watch/test_cycle.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/issue_pipeline/test_brief.py`. Add crash and concurrency cases beside the existing adoption tests.
- <!-- Source: Variant B, Section 9, merged per Change #19 --> A text test that `claim.md` and `WORKER-CONTRACT.md` name the same launch owner at `worktree` and `full`.
- Re-run `tests/hooks/test_launch_level_observations.py` (ship-gate coupling; path UNVERIFIED).
- A fail-closed test for FR-6.14 (an enforcement-absent result starts no agent and leaves the handoff unchanged).
- Gates: `uv run pytest`, `make lint`, `make verify-sync`, and observed governed-worker binding before rollout (INV-006).

## 10. Files to change

<!-- Source: Base (original) file list, tagged "applies if OD-1 = keep"; Variant B list shown as the alternative -->

Applies if OD-1 = keep and OD-4 = (a):

- `$SRC/skills/sc-issue-protocol/scripts/orca_worktree.py`: record lifecycle and recovery; the `--role` seam (FR-6.10).
- `$SRC/skills/sc-issue-protocol/refs/claim.md`: scoped setup and notification.
- `$SRC/skills/sc-issue-protocol/templates/launch-prompt.md`: separate setup from execution.
- `$SRC/cli/issue_pipeline/brief.py` and `$SRC/cli/issue_pipeline/templates/worker-brief.txt`: governed briefs.
- `$SRC/core/WORKER-CONTRACT.md`: coordinator adoption, the Handoff duty and cleanup duties.
- Proposed by Variant A, depending on the design step: a new `issue_pipeline/handoff.py` and a `retire` verb in `issue_pipeline/cli.py`.

Alternative if OD-1 = drop and OD-4 = (b) (Variant B's smaller list): `$SRC/skills/sc-issue-protocol/refs/claim.md` (end of Wave 7, Wave 8, the coordinator handoff paragraph, final output) and `$SRC/core/WORKER-CONTRACT.md` (Issue pipeline duties); `orca_worktree.py` with no logic change beyond an optional handoff writer.

Development copies and the plugin mirror change only through `make sync-dev`; they are not staged.

## 11. Open risks and not verifiable statically

<!-- Source: Variant A, Section 13, merged per Change #20; probability values are estimates, not measurements -->

### 11.1 Risk register


| ID    | Risk                                                                                                                      | Probability (estimate) | Impact                                                                             | Mitigation or decision                                     |
| ----- | ------------------------------------------------------------------------------------------------------------------------- | ---------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| RK-1  | The launch-level guard may refuse a coordinator-started governed agent (INV-006)                                          | Medium                 | Requests wait with nothing started, or a person starts an ungoverned agent by hand | Fail closed (FR-6.14); observe real binding before rollout |
| RK-2  | Whether the `result` block of `launch-prompt.md` fits `worker_done` (Variant A R-4)                                       | Medium                 | The work agent's completion is not consumed                                        | Check before design is fixed                               |
| RK-3  | The claim agent's terminal handle is not known; resolving it from `operation_id` is unverified (Variant A R-2, INV-008)   | High                   | A claim terminal stays open                                                        | Report and leave the terminal (FR-8.12)                    |
| RK-4  | A resumed or typed-into claim session after the start (INV-001)                                                           | Low                    | A second live agent                                                                | Detect and count (INV-013); no fence exists                |
| RK-5  | Coordinator-created worktree path leaves the default first tab unhandled (INV-002)                                        | Medium                 | An unowned second agent                                                            | Design must cover this path                                |
| RK-6  | One file holds immutable setup and mutable progress; a wrong partition lets an update overwrite setup evidence (Change 8) | Low                    | Setup evidence lost                                                                | Exact field partition; revision check                      |
| RK-7  | Lock and fsync behavior, and the recovery for "not one transaction", are unspecified (the base conceded this)             | Medium                 | Torn state after a crash                                                           | Design a full recovery algorithm; crash tests (AC-4)       |
| RK-8  | OB-H1 observations do not cover agents started by `worker-start` (Variant A R-5)                                          | High                   | Enforcement unobserved for the new path                                            | Observe before rollout                                     |
| RK-9  | The coordinator availability lookup has no named mechanism (INV-011)                                                      | Medium                 | Wrong "primary" or split brain                                                     | Define "primary", add expiry or recheck                    |
| RK-10 | The Run rule is owned by issues 755 and 786; effect of `run-use` is unverified (INV-016)                                  | Medium                 | A finished worker is never consumed                                                | Minimal rule in 4.4; depend on 755 and 786                 |
| RK-11 | Automating release of dead-session records would replace a person's step (Variant A R-1, restated)                        | n/a                    | Owner rule broken                                                                  | Owner decision, OD-2; no automation                        |
| RK-12 | The re-armed-claim check lives in the claim's instructions, not in watcher code (INV-004)                                 | Medium                 | A second agent after a Status move                                                 | Claim reads existing handoff and stops                     |


<!-- Source: Variant B, Section 10, merged per Change #21 -->

### 11.2 Not verifiable statically

1. Whether the launch-level guard accepts a coordinator-run launch when the launching session differs from the claim session (OB-H1 items 2, 3, 4, 6 to 9 are unobserved; INV-006).
2. Whether the coordinator's own guard settings allow `launch` (INV-006).
3. Where `launch-prompt.md` is rendered and whether it still matches after the claim ends (the `stale_prompt` check at `orca_worktree.py:1771`).
4. How the claim terminal handle is identified for closing (INV-008, RK-3).
5. Orca's behavior for an agent launched by a supervised orchestrator (not Run-bound; no sweep supervision).