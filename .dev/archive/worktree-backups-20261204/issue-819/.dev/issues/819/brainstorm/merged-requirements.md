---
topic: "Issue watcher W11: one retry of an unknown launch outcome through Orca's operation id (FU-8, owner question Q2)"
source: seed-brief.md
adversarial_status: partial
convergence_score: 0.96
base_variant: "opus:architect"
unaddressed_invariants: [INV-030, INV-031]
created: 2026-12-02
---

<!-- Merged requirements specification. Base: Variant 1 (opus:architect), file variant-1-opus-architect.md. Merge date: 2026-12-02. Executor: merge-executor. Plan: refactor-plan.md, changes P-01 to P-20, with its "Changes NOT Being Made" honoured. Contributing sources: variant-2-sonnet-refactorer.md (V2), variant-3-haiku-qa.md (V3), invariant-probe.md (INV-nnn), debate-transcript.md, debate-r2-advocate-1/2/3.md. -->

# W11: one automatic retry of an unknown launch outcome through Orca's operation id

<!-- Source: Base original (V1 title and preamble); Base modified: plain-word definitions of every internal code added at first use (plan writing rules, rubric L4), citation short names added per Change P-20 -->

Issue 819, under umbrella issue 717. In the watcher design this work is FU-8 (follow-up 8 of the design: "automatic `--retry-launch`", design line 881). Stage: spec. No code was written and no Orca command was run for this document.

**Terms used throughout.**

- **Unknown launch.** The watcher asked Orca to start a session, but the reply was lost or unreadable, so the watcher does not know whether a session started. The watcher stores such an issue's record (its *entry*) in state `unknown`.
- **Operation id.** The id Orca gives one launch. `orca agent launch ... --retry-launch <id>` asks Orca to replay that same launch instead of starting a new one. One such call is a **replay** (this document also says *retry*).
- **FU-1.** The design's follow-up 1: the planned live test against a real Orca. It has not been run. Every Orca fact in this document waits on it.
- **The design.** `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher.md`. Codes from it: NG-5 (non-goal 5, line 76: "no daemon mode, no in-cycle retry, no automatic Orca retry"); AC-9 (acceptance criterion 9, line 903); C20 (constraint row 20, line 107, the retry command form); design FR-015 (the design's functional requirement 15, the short retry form; not this document's FR-15); R27 and R33 (design rules, explained where used); T-1 to T-13 (the numbered rows of the transition table in design section 7.4, each one allowed move of an entry from one state to another; this document adds T-14 and T-15).
- **Q2.** The design's owner question 2 (line 887): which command form a retry uses. See section 7.
- **The runbook.** `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher-setup.md`.
- **U1 to U12.** The unverified assumptions listed in section 5.
- **OQ-ID and OQ-IMPL.** Two owner questions added by this document, in section 7.
- **Variants 1, 2 and 3; debate advocates; invariant probe.** The three draft specs this document merges, the three reviewers who each argued for one of them, and the fault-finding pass that checked their shared plan against the code.

**Evidence labels.** VERIFIED = read in a repo file in this session. UNVERIFIED = read only in Orca's installed JavaScript (the enrichment file) or in the design's quotation of Orca help; settled only by FU-1.

**Short names in citations.** `launch.py`, `cycle.py`, `record.py`, `audit.py` and `first_run.py` are under `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/`. Orca file names are under `/opt/Orca/resources/app.asar.unpacked/out/`. Line numbers are as read on 2026-12-02 and must be re-read before any edit.

## 1. Goal and non-goals

<!-- Source: Base modified. Goal kept. Non-goal "no change to the first launch" narrowed per Change P-04 (the prompt binding changes the first-launch save); OQ-ID non-goal added per Change P-18; "no automatic reset" from Variant 3 non-goals, implied by Change P-12 -->

**Goal.** When a claim launch ends `unknown` and Orca gave an operation id, the watcher replays that launch once with `--retry-launch <id>`, so one session exists and the entry leaves `unknown` without a person, or is reported with a clear reason why it cannot.

**Non-goals.**
- No fresh launch for an `unknown` entry, ever (Orca's own rule, UNVERIFIED; the watcher's promise, VERIFIED design NG-5 line 76).
- No second retry, no loop, no retry for an entry whose stored `operation_id` is null.
- No change to how the first launch runs, to the day cap, to the lease, or to the `reset` verb. One exception, a data change only: the first launch's `pending` save must bind the kept prompt to the entry (FR-3, section 3.2).
- No new config key. The retry switch is a reviewed code constant, as `GOVERNED_LEVELS_ALLOWED` is today (VERIFIED `launch.py:49-62`).
- No watcher-made operation id on the first launch. That is a separate owner question, OQ-ID (section 7).
- No automatic `reset`.
- Not deciding Q2 (section 7).

## 2. Functional requirements

<!-- Source: Base modified. V1 FR-1 to FR-10 kept in place and rewritten where the plan says; FR-11 to FR-15 added. Per-requirement tags follow. -->

<!-- Source: FR-1 Base modified per Change P-01 (Variant 3 "Next cycle, not the launch cycle" and FR-5 merged; Probe INV-006, INV-007, INV-008, INV-017, INV-018), Change P-02 (settle wait dropped, Probe INV-009) and Change P-07 (Orca id format, Probe INV-019) -->
- **FR-1 Reach and eligibility.** Each cycle runs one bounded recovery pass over the stored `unknown` entries whose `retry_at` is null, in ascending issue number, whether or not discovery still returns the issue. A replay is attempted for an entry only when every check below passes:
  1. the gate constant `AUTO_RETRY_ALLOWED` is True (FR-10);
  2. the store is not disabled (the kill switch);
  3. the stored `operation_id` is not null, passes `OPERATION_ID_PATTERN`, and also matches Orca's own id format `^\d{13}-[0-9a-f]{32}$` (UNVERIFIED, Orca `shared/agent-session-host-authority.js:36`); otherwise `status` shows reason `retry_id_unusable`;
  4. the issue is open;
  5. the trigger label is present;
  6. the issue has its intended owner (assignee set exactly the watcher's own login);
  7. the current approval is still the one stored on the entry; a newer approval is a definite no, not permission to change the saved request;
  8. the origin check passes;
  9. `launch_cwd` equals the configured worktree and that directory exists;
  10. the ship gate allows the level named in the kept prompt (rule R33: while `GOVERNED_LEVELS_ALLOWED` is False only Pipeline None launches; VERIFIED `launch.py:49-62`; today it is checked only before a first launch, VERIFIED `cycle.py:1171-1176`);
  11. the live Project Status and Pipeline still match the stage and level in the kept prompt (rule R27: a first launch rebuilds its prompt from the re-read item so a moved Status or Pipeline can never launch the old command, VERIFIED `cycle.py:1293-1297`; a replay may not rebuild, so it must refuse instead);
  12. `pending_at` is younger than `RETRY_MAX_AGE`, 24 hours (section 3.1);
  13. the kept prompt is the one saved for this entry (FR-3) and passes `PROMPT_PATTERN`;
  14. for an Implement launch, the condition of FR-15 holds;
  15. a complete claim-marker read found no marker (FR-6);
  16. the deadline allows a launch (FR-7).

  A read that fails (GitHub, the Project, the marker read) defers the entry to a later cycle without spending its retry. A check that is definitely false means no replay; the entry stays `unknown` with `retry_at` null and `status` shows which check failed (FR-8).

<!-- Source: FR-2 Base modified per Change P-03 (meaning of retry_at, Probe INV-003) and Variant 3 FR-3 merged per Change P-03 (failed save starts no process) -->
- **FR-2 One retry, saved first.** The record closes the retry (T-14, which writes `retry_at`) and saves it durably before the Orca call. A crash, a lost reply or a lost final save after that save never yields a second replay. A failed save starts no process. `retry_at` means "retry allowance closed at"; it is not proof that a process ran.

<!-- Source: FR-3 Base modified per Change P-04 (Probe INV-016) and Change P-08 (Variant 3 FR-4: argv only from stored values) -->
- **FR-3 Same command, same prompt.** The replay argv is the form Q2 approves, built only by `launch.retry_argv` from the stored `launch_cwd`, the stored `operation_id` and the kept prompt, and run with `cwd` = `launch_cwd`. The prompt is not rebuilt from the current Project item. The kept prompt must be one saved with this entry (section 3.2); a missing or mismatching prompt means no replay and reason `retry_no_prompt`.

<!-- Source: FR-4 Base modified per Change P-14 (accepted day-cap effect, Probe INV-013) -->
- **FR-4 No day-cap charge.** The replay changes neither `consumed_at` nor `launches` (which stays 1 for two Orca calls). Accepted effect: the day cap counts `consumed_at` in a trailing 24-hour window (VERIFIED `record.py:734`), so when the original launch never started, the real session starts at replay time, and one 24-hour span can hold the day cap plus one session start.

<!-- Source: FR-5 Base modified per Change P-07 (Variant 3 reply handling; Probe INV-004, INV-025; departs from the advocate majority on debate point X-002) -->
- **FR-5 Outcome mapping.** Only a same-id success with a consistent envelope changes the state, to `launched`. Every other reply keeps the entry `unknown` with `retry_at` set and a closed reason (section 3.3). No reply produces `abandoned` or `failed`, and no reply can reach T-4 (the design row that creates a fresh `pending`, that is, a new launch). T-15 keeps the stored `operation_id`.

<!-- Source: FR-6 Base modified per Change P-10 (Variant 3 FR-2 merged, debate point A-002) -->
- **FR-6 Marker first.** In the recovery pass the claim-marker read runs before any replay. A hit records `claimed` through T-10 (a claim marker at or after `pending_at` minus 300 seconds moves the entry to `claimed`) and no replay runs. An unreadable or incomplete marker read defers without spending. Marker absence is not proof that no session exists: the read only avoids a pointless replay, and safety rests on Orca's replay contract (U1, UNVERIFIED).

<!-- Source: FR-7 Base modified per Change P-13 (Probe INV-010) -->
- **FR-7 Deadline.** The replay starts only when `Deadline.launch_allowed()` is True and `timeout_for` returns a number; otherwise it waits for the next cycle without spending the retry. If the save of `retry_at` itself crosses the 120-second cut-off, the cycle puts the previous document back, saves it and starts no replay, as `cycle.py:1344-1350` does for `pending` (VERIFIED). A replay that starts near 120 seconds may end near 240 seconds, before the final save; the final write order of today is kept.

<!-- Source: FR-8 Base modified per Change P-12 (Variant 3 FR-8 merged; Probe INV-020, INV-032) -->
- **FR-8 Status.** `status` shows, for each `unknown` entry, a `retry_state` of `pending`, `deferred` (with the reason), `closed`, or `not_possible` (with the reason), and `retry_at`. It reads local state only, labels eligibility as last observed, and writes nothing. While the gate is on, `status` does not print the manual retry argv for an entry, because a person's run would be invisible to the store; while the gate is closed it prints it as today. After the retry is closed the text says: inspect in Orca first; `reset N --forfeit-guarantee` only after confirming no session runs. The text says "closed", never "replayed".

<!-- Source: FR-9 Base modified per Change P-14 (Probe INV-014) -->
- **FR-9 Audit and exits.** Each replay attempt writes one decision line with a closed reason from section 3.3. Every new reason joins `audit.REASON_TABLE` with its exit code (section 3.3), because `exit_for` raises `KeyError` on an unlisted reason (VERIFIED `cycle.py:507-509`).

<!-- Source: FR-10 Base modified per Change P-06 (exact definition, advocate 1 Round 2 rebuttal 3); reconciled with Change P-04 and Change P-11, which add data the gate does not hide -->
- **FR-10 Gate closed means today's behaviour.** `AUTO_RETRY_ALLOWED = False` in `launch.py`, flipped only by a reviewed commit. With the gate False the cycle, the store and `status` behave as now. The only differences are: the schema number (3); the new entry keys (`retry_at`, null except the migration stamp of FR-13, and, if option a of section 3.2 is chosen, the bound prompt written at each `pending` save); and the new `retry_state` and `retry_at` fields in `status` output.

<!-- Source: Variant 3 FR-6 and "Next cycle" section merged per Change P-09; deferral rule per Change P-01 (Probe INV-015, INV-018) -->
- **FR-11 One replay per cycle.** At most one replay attempt runs per cycle; after it the cycle halts all other dispatch work, as after a first launch (VERIFIED `cycle.py:874-875`). A deferral does not use the cycle's slot, so the next entry in order is examined and an entry that keeps deferring cannot block the ones after it.

<!-- Source: Variant 3 FR-4 and FR-7 merged per Change P-08 (V2 advocate Round 2 rebuttal 5; Probe INV-026, INV-027) -->
- **FR-12 Hostile replies.** A zero-exit error envelope is not success. The watcher never runs a command or text returned by Orca (`recoveryCommand`, `nextSteps`, `launchRequest`). The replay argv is built only by `retry_argv` from stored values. A returned id equal to the stored one is a cheap guard, not evidence of success: the Orca CLI copies the `--retry-launch` value into its own reply (UNVERIFIED, Orca `cli/agent-launch-request.js:93-94, 103`).

<!-- Source: Debate point C-010 settled per Change P-11 (V1 migration stamp, Variant 3 FR-9 inspection-only effect, V2 objection met by the P-03 meaning; Probe INV-021) -->
- **FR-13 Legacy entries.** The schema 3 migration sets `retry_at` to the migration time on every entry that is `unknown` at migration. Those entries become inspection only: their allowance is closed, and `status` says "closed", not "replayed". Until both the id-path fix (section 4.1) and W11 are live, a manual replay that a person runs is invisible to the store; the runbook says to run the printed command only while the gate is closed.

<!-- Source: Probe INV-022 per Change P-15 -->
- **FR-14 Dry run.** T-14 is never written in a dry run. A dry run reports "would retry issue N" and leaves the store and the shadow file unchanged (no shadow launch is counted), so the first-run check, which fails when a dry run changes the store bytes or exits non-zero, keeps passing (VERIFIED `first_run.py:272, 276, 300, 304`).

<!-- Source: Probe INV-030 per Change P-05 -->
- **FR-15 Implement launches.** W11 includes the root-cause repair of the Implement re-arm hazard (section 4.2): a re-arm of a `claimed` entry requires that the newest Project Status move to Implement is newer than the entry's launch. This replaces the two options this requirement first listed (owner answer OQ-IMPL, 2026-12-02: no separate defect issue; add root-cause debug and remediation to W11).

## 3. Design direction

### 3.1 Where the retry runs: the next cycle, in a bounded recovery pass

<!-- Source: Base modified. Recommendation changed from "the unknown branch of examine" to a recovery pass per Change P-01 (Variant 3 "Next cycle, not the launch cycle"); settle wait removed and age-limit reason replaced per Change P-02 (Probe INV-009); advocate 2 dissent recorded per Change P-01 and "Changes NOT Being Made" row C-005 -->

Recommendation: the next cycle, in a bounded recovery pass over stored `unknown` entries (FR-1), not inside the examine step for discovered issues.

Reasons (all VERIFIED unless marked):
- The cycle budget does not fit two launches. `LAUNCH_CUTOFF_S` is 120 seconds, `LAUNCH_TIMEOUT_S` 120 seconds and `DEADLINE_TOTAL_S` 240 seconds (`cycle.py:40-43`). A lost reply often is the 120-second timeout, after which `launch_allowed()` (`cycle.py:454-456`) is already False.
- NG-5 forbids an in-cycle retry by name (design line 76); keeping that clause intact shrinks the design change to "automatic Orca retry".
- Discovery alone does not reach every entry. Candidates are built only from discovered issues (`cycle.py:854-858`). A hook in the `launched`/`unknown` branch of examine (`cycle.py:1117-1128`, where a marker miss ends today in `_Skip("already_dispatched")`) would never reach an entry whose issue left discovery. The pass reaches it, and every FR-1 check runs fresh.
- The pass is the single place where the checks now split between examine and revalidation are reused for a replay. The owner check, the Project check and the ship gate sit in examine only (`cycle.py:1135-1137, 1163-1165, 1171-1176`); revalidation assumes a current approval exists and compares it with the stored one (`cycle.py:1214, 1226-1230`). The pass may not assume that `_launch`'s own guards are enough.
- Dissent, recorded: advocate 2 preferred no replay for an entry whose issue discovery no longer returns, with a `status` line instead, because an open, labelled and approved issue is normally discovered and the pass could start a session on an issue a person has just de-approved. The merge keeps the pass because FR-1's checks (open, label, owner, unchanged approval) answer that risk.
- No settle wait. Marker absence proves nothing, and "next cycle" already separates the two calls, so a fixed wait after the `unknown` write adds no safety.
- Age limit: `RETRY_MAX_AGE` = 24 hours from `pending_at`. The bound that matters is that Orca admits an id it has never seen as a new operation up to 24 hours old (UNVERIFIED, Orca `shared/agent-session-host-authority.js:32-33`), so an id that never reached the host could otherwise start a late session with an old prompt. Orca's replay window of about 48 hours (UNVERIFIED) is not that bound. The limit matches `STALE_AGE_S` = 86400 (`cycle.py:46`). Lease and age both use the wall clock (`cycle.py:419-420`), so a clock step moves both; section 6 tests it.

### 3.2 How the record remembers the closed retry

<!-- Source: Base modified. retry_at field and schema step kept; meaning, stale rule and operation-id rule per Change P-03 (Probe INV-003, INV-004, INV-005); prompt binding added per Change P-04 (Probe INV-016); RETRY_SETTLE removed per Change P-02; T-15 target changed per Change P-07 -->

A new nullable `Entry` field, `retry_at: datetime | None`. Null means the retry allowance is open; a time means it was closed then. It is written before the call (T-14) and kept afterwards, including after a move to `launched`. It is not proof that a process ran.

Why not reuse `launches`: `validate` rejects any `launches` outside {0, 1} and requires an exact key set (VERIFIED `record.py:189, 197`), so either choice changes the schema; an explicit field is the one a later reader understands. Why not reuse `last_reason`: `validate` checks it only as a string or null (VERIFIED `record.py:240-242`), so it cannot carry a safety fact. This is `SCHEMA_VERSION` 3 with one step registered in the existing `migrate` chain (VERIFIED `record.py:281-298`). The step adds `retry_at` to every entry (null, except the stamp of FR-13) and, under option a below, the prompt field.

**Stale rule.** `_is_stale` measures age from `updated_at` (VERIFIED `cycle.py:1509-1517`). Either T-14 and T-15 leave `updated_at` unchanged, or stale detection reads `pending_at`, so that an entry still ages into `stale` 24 hours after its first launch.

**Prompt binding (high risk, flagged in section 7).** The kept prompts live in `launch-prompts.json`, one slot per issue, written after the `pending` save and best effort: a write error is swallowed (VERIFIED `cycle.py:1343, 1351, 1547-1559`). After a re-arm or a `reset`, a failed write leaves the earlier launch's prompt in the slot, and a replay would send that prompt with the new id. Requirement: the replay prompt must be one that was saved with the entry. The design stage picks one of two ways:
- **(a) Recommended.** A nullable `launch_prompt` in the entry, written in the same `mark_pending` save, validated by `PROMPT_PATTERN`, and added in the same schema 3 step: one durable, validated place.
- **(b)** Keep the prompts file and add the entry's `pending_at` to each slot; replay only on an exact match.

Either way, a missing or mismatching prompt means no replay and reason `retry_no_prompt`. Whether Orca refuses a replay whose parameters differ is UNVERIFIED (U12).

New transitions, each one pure function and one test row, in the style of design section 7.4 (design line 481 onwards):

| # | From | Trigger | To | Fields | Function |
|---|---|---|---|---|---|
| T-14 | `unknown`, `retry_at` null | every FR-1 check passes; not a dry run | `unknown` | `retry_at` = now, `last_reason` `retry_started`; `updated_at` per the stale rule | `record.mark_retry_started` |
| T-15 | `unknown`, `retry_at` set | replay reply (section 3.3) | `launched` on a same-id success, else `unknown` | `last_reason` per section 3.3; on success `lease_expires_at` = now + 60 minutes; `operation_id` and `retry_at` kept | `record.mark_retry_outcome` |

T-14 is the write-ahead record, saved before the Orca call, exactly as `pending` is saved before the first launch (VERIFIED `cycle.py:1329-1343`). T-15 must not call `mark_unknown` with the reply's id: `mark_unknown` overwrites `operation_id` (VERIFIED `record.py:634-652`), and a refusal reply may carry no id. T-10 and T-13 (a person's `reset N --forfeit-guarantee`, which removes an `abandoned` or `unknown` entry) stay unchanged, so `claimed` and `reset` still work after a closed retry.

### 3.3 What each Orca reply does to the entry

<!-- Source: Base modified. Reply table replaced per Change P-07 (Variant 3 reply handling merged; Probe INV-004, INV-019, INV-024, INV-025, INV-027); hostile-reply row per Change P-08; reasons and exit codes per Change P-14 (Probe INV-014). Departure from the advocate majority (debate point X-002) stated per Change P-07 -->

| Replay reply (shapes UNVERIFIED) | Entry after | `last_reason` |
|---|---|---|
| Exit 0 with a consistent success envelope, and the id at the success path equal to the stored id | `launched`, new 60-minute lease (VERIFIED `record.py:629`); `retry_at` kept; then T-10 (a marker gives `claimed`) or T-9 (the sweep, when the lease ends with no marker) as today | `retry_launched` |
| Reply lost, timeout, non-JSON, or non-zero exit | `unknown`, `retry_at` set | `retry_unknown` |
| Any refusal code, including those Orca classes `failed` | `unknown`, `retry_at` set | `retry_refused` |
| Zero-exit error envelope, a different id, or returned recovery text present as an instruction | `unknown`, `retry_at` set | `retry_protocol_fault` |
| Spawn error (the Orca process never started) | `unknown`, `retry_at` set | `retry_spawn_error` |

Deliberate choices:
- The issue text says the entry "ends `claimed` or `failed`". The record's `failed` state must not be used: `failed` is the doorway to T-4, a fresh `pending` and a new session, and `validate` already rejects `failed` with `launches` 1 (VERIFIED `record.py:227-228`).
- No reply produces `abandoned` either. A refusal of the replay proves only that this replay started nothing, not that the original launch did not start (UNVERIFIED, Orca `cli/agent-launch-recovery.js:130`), and Orca classes every code it does not list as `failed`, including codes that can mean the original exists or the host is restarting (UNVERIFIED, Orca `shared/agent-launch-replay-refusal.js:122-135`). `stale` and the `retry` list of `status` cover `unknown` entries only (VERIFIED `cycle.py:1509-1517, 1634`), so an `abandoned` entry would drop out of view. A refusal may map to a terminal state only once FU-1 records a refusal code that proves the original launch never started.
- This departs from two of the three debate advocates, who wanted `abandoned` with reason `retry_refused`. The owner may revisit it; nothing here assumes an answer.
- The only way to `abandoned` after a replay is the existing sweep (T-9, reason `claim_not_observed`) when a successful replay posts no marker within the lease. That reason is ambiguous after a replay: it covers a replay session that never posted and a replay that started nothing.
- A local refusal for a malformed id (Orca's `invalid_argument`, given before any call to the host, UNVERIFIED Orca `cli/agent-launch-request.js:52-57`) is not a replay outcome. FR-1 check 3 stops it before the call.
- Any reply the watcher cannot classify falls to the `unknown` rows.

**New reasons for `audit.REASON_TABLE`** (kind and exit code are proposals that mirror the existing first-launch rows, VERIFIED `audit.py:94-102`):

| Reason | Kind, exit (proposal) | Written when |
|---|---|---|
| `retry_started` | entry, 0 | T-14, before the call; left in place only if the cycle dies before T-15 |
| `retry_launched` | entry, 0 (as `launched`) | same-id success |
| `retry_unknown` | entry, 7 (as `launch_unknown`) | lost, timeout, non-JSON, non-zero exit |
| `retry_refused` | entry, 7 | any refusal |
| `retry_protocol_fault` | entry, 7 | zero-exit error, different id, returned recovery text |
| `retry_spawn_error` | entry, 7 (as `spawn_error`) | spawn error |
| `retry_no_prompt` | skip, 0 | no bound prompt (FR-3) |
| `retry_id_unusable` | skip, 0 | id fails Orca's format (FR-1 check 3) |

Every other definite no in FR-1 reuses the existing skip reason of the same check where one exists (for example `not_approved`, `assigned_other`, `level_gated`, `revalidation_failed`, `marker_unreadable`, `budget_exhausted`). A check with no existing reason (the age limit, stage drift, a changed directory) needs a new reason name, chosen at the design stage and added to the table under the same rule. Record membership of every reason is pinned by tests, not by `validate` (VERIFIED `record.py:240-242`).

**Cycle fields and the alert streak (proposal).** A replay that ends `launched` sets `launched_issue`; any other replay result sets `attempted_issue`, as a first launch does (VERIFIED `cycle.py:1357, 1364`). Exit 7 is in `ALERT_EXITS` (VERIFIED `cycle.py:1667-1670`), so a cycle whose replay ends with exit 7 counts as bad for the three-bad-cycles alert, as a first launch that ends `unknown` does today.

### 3.4 Changes per file

<!-- Source: Base modified. File list rewritten as the union of V1 3.4, Variant 2 3.4 and Variant 3 "Change surface" with full absolute paths per Change P-20; cycle.py bullet per Change P-01; status bullet per Change P-12; record.py bullet per Changes P-02, P-03, P-04; audit.py bullet per Change P-14 -->

Line numbers are as read on 2026-12-02 and must be re-read before any edit. Every docs edit needs the owner's approval given in chat.

- **`/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/launch.py`.** `AUTO_RETRY_ALLOWED = False`, a reviewed-commit gate like `GOVERNED_LEVELS_ALLOWED` (`launch.py:49-62`). `MAX_LAUNCH_RETRIES = 1` as a named constant, not config. `retry_argv` (`launch.py:169-182`) stays the single argv builder, its form set by Q2. A check of Orca's id format (FR-1 check 3). A new pure `retry_outcome_of(result, expected_id) -> RetryOutcome`, separate from `outcome_of`, with a closed detail set and the table of section 3.3 as its test table. `Launcher` gains `retry(orca, cwd, prompt, operation_id, timeout)`; `OrcaLauncher` implements it through the injected runner, so tests use the existing fake. No new text reaches `--prompt`.
- **`/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/record.py`.** The `retry_at` field, the prompt binding of option a if chosen, schema 3 and its migration step (with the FR-13 stamp), `RETRY_MAX_AGE`, T-14 and T-15, and a pure `retry_due(entry, now) -> str | None` that returns None when due or the reason it is not. One function holds every time and state rule, so a later change of policy touches one place.
- **`/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/cycle.py`.** The recovery pass of FR-1 over stored `unknown` entries with `retry_at` null, in ascending issue number. For each entry it runs the FR-1 checks (reusing the checks of examine and revalidation, `cycle.py:1135-1176, 1214-1230`), the marker read, then, if all pass, writes T-14, saves, checks the deadline again (FR-7), calls `launcher.retry`, records T-15 and halts dispatch for the cycle (FR-11). `_launch` itself is unchanged, apart from the prompt binding of section 3.2 in the `pending` save. The prompt comes from the bound source of section 3.2, not from `_read_prompts` alone (`cycle.py:1536-1544`). In a dry run the pass reports "would retry issue N" and writes nothing (FR-14). `status_report`'s `retry` list (`cycle.py:1634-1651`) gains `retry_state` and `retry_at` (FR-8): while the gate is on, `argv` is null for every entry; while it is closed, `argv` is printed as today; once the retry is closed the text says to inspect in Orca, then `reset N --forfeit-guarantee` only after confirming no session runs.
- **`/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/audit.py`.** The new reasons of section 3.3 in `REASON_TABLE`, each with its kind and exit code.
- **`/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher.md`.** NG-5 (line 76) keeps "no daemon mode, no in-cycle retry" and replaces "no automatic Orca retry" with "at most one automatic Orca replay, next cycle, gated; never a fresh launch". AC-9 (line 903) is rewritten to the FR set above. Design FR-015 is revised to match the Q2 answer. C20 (line 107) is kept or revised with the Q2 answer. FU-8 (line 881) points here. Q2 (line 887) records the owner's answer once given; an earlier brief cited Q2 at line 873, but the file shows it at line 887. The section 7.3 diagram note "unknown: leaves only via claimed or reset" (line 478) gains the replay exit to `launched`. The section 7.4 table (line 481 onwards) gains T-14 and T-15.
- **`/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher-setup.md`.** Section 10 (exit codes and reason codes, line 345) lists the new reasons. Section 11.4 (lines 552-562) says the watcher tries the replay once by itself, how `status` shows a closed retry, that the printed command appears only while the gate is closed and is to be run only then, and that a person must inspect in Orca before any `reset N --forfeit-guarantee`. The FU-8 row (line 769) is updated.

## 4. Prerequisites

### 4.1 The operation-id path mismatch

<!-- Source: Base original (V1 section 4), modified per Change P-17: Variant 2 section 4 step list merged; correction of the seed-brief wording (debate point X-001) added -->

`OPERATION_ID_PATHS` is `("receipt","operation_id")` then `("error","operation_id")`, marked PROPOSAL, UNVERIFIED (VERIFIED `launch.py:76-82`). Orca's source suggests `result.operationId` on success and `error.data.operationId` on the lost-reply error, camelCase, on stdout (UNVERIFIED).

If FU-1 confirms that, today every real launch is recorded `unknown` with detail `no_operation_id` (VERIFIED `launch.py:401`), and `_unknown_id` (VERIFIED `launch.py:361-373`) also finds no id, so the entry stores null. W11 as specified would then never fire. The seed brief said the retry would fire on every launch; that wording is corrected here. The real danger is a partial fix: if the id is found but the success shape is still misread, every successful launch becomes a retry candidate, and the design then rests wholly on Orca's unverified no-second-session promise.

Requirement: the path fix ships first, as its own change, before or at the latest with W11. With the gate False it is useful alone. Steps:
1. Record real success and lost-reply replies in FU-1.
2. Replace `OPERATION_ID_PATHS` with the observed paths, and replace both `_assumed_shape` fixtures with the recorded replies.
3. Add a test that a recorded real success reply maps to `launched`. Only then merge W11.

### 4.2 Implement entries

<!-- Source: Probe INV-030 per Change P-05 (new subsection; the plan's "Prerequisite: Implement entries") -->

The falsifier: an Implement launch that ends `unknown` puts the earlier Status back in `seen_status` (VERIFIED `cycle.py:1359-1361`, `record.py:803-815`). If a session did start and the entry reaches `claimed` (by a marker today, or after a replay), the next cycle sees live Implement, the Implement source check passes (VERIFIED `cycle.py:1016-1025`), the entry is re-armed and removed (VERIFIED `record.py:758-776`), and the fresh-launch path can start a second Implement session.

Requirement (FR-15), decided by the owner on 2026-12-02 (OQ-IMPL: no separate issue; add root-cause debug and remediation to W11): W11 includes the repair. The design, `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/design/issue-watcher-w11-retry-design.md` section 4.9, holds the trace, the root cause (the re-arm decision never checks that the move to Implement is newer than the launch it would repeat) and the remediation, with a first test that must fail on today's code. The hazard exists in today's code without any replay.

Not verified by a run: the chain above was checked by reading `record.py:803-815`, `cycle.py:1016-1025` and `record.py:758-776`, and found consistent with the probe's reading.

## 5. Unverified assumptions

<!-- Source: Base modified. U1 to U8 kept; U5 and U6 consequences adjusted to Changes P-07 and P-02; U9 to U12 added per Change P-16 (Probe INV-031, INV-028, INV-024; advocate Round 2 Q-C); FU-1 run conditions merged from Variant 3 "Unverified assumptions" item 1 per Change P-16 -->

Every row is UNVERIFIED. FU-1 runs only on a separately approved disposable issue, and each run records an observed count of sessions and of submitted prompts.

| # | Assumption (all UNVERIFIED) | FU-1 step that settles it | If the answer is unfavourable |
|---|---|---|---|
| U1 | A replay of an id whose launch started never starts a second session or submits the prompt twice | Launch, cut the reply, confirm the session runs, replay the id, count sessions and submitted prompts | W11 is not built; gate stays False; `status` keeps printing the command for a person |
| U2 | Id sits at `result.operationId` / `error.data.operationId` on stdout with `--json` | Record one success and one lost-reply reply verbatim | Set `OPERATION_ID_PATHS` to what was recorded; W11 waits for it (section 4.1) |
| U3 | A lost reply carries an id (`retrySafe` true) | Same lost-reply run | When no id: entry stays `unknown` for a person, as today; FR-1 already excludes it |
| U4 | Unknown or expired id gives `agent_session_operation_unknown` / `_expired` | Replay a made-up valid-format id, and one older than the window | Map whatever appears to `retry_refused`; if indistinguishable from a lost reply, both stay `unknown` |
| U5 | Some refusal code proves the original launch started nothing, readable by the watcher | Provoke a refusal on a stopped host | Nothing changes: every refusal stays `retry_refused` in `unknown` (section 3.3) |
| U6 | Orca admits an unseen id as new up to 24 hours old, and replays a known id for about 48 hours | Replay an id after more than 24 hours | Shorten `RETRY_MAX_AGE` below the observed bound |
| U7 | Replay requires the same argv; Orca checks it | Replay with full argv and with the short form | Settles Q2 on evidence; pick the accepted form |
| U8 | "Same host" holds because the store and cron live on one host | Check that the state dir is not shared | Add a host check before any multi-host use |
| U9 | A replay after an Orca restart, while the original session runs, starts no second session: the host's operation record survives the restart, and an unseen id under 24 hours old is not admitted as new in that case | Launch, cut the reply, restart Orca with the session running, replay, count sessions | W11 is not built, or the replay is refused after any Orca restart since `pending_at` |
| U10 | A first launch the watcher kills at 120 seconds prints no id, so nothing is replayed (fails safe) | Force the watcher's timeout on a launch and inspect the output | If an id does appear, review FR-1 before enabling |
| U11 | Local refusals (a host without replay support, a runtime that is down) can be told apart from a lost reply | Replay on a host without replay support and with the runtime stopped | They spend the retry as `retry_unknown` or `retry_refused`; the entry stays `unknown` for a person |
| U12 | The host rejects a replay whose parameters differ from the original | Replay with a changed prompt | The prompt binding of section 3.2 is the only protection; it stays required |

## 6. Test plan

<!-- Source: Base modified. V1 named cases kept (settle-wait case removed per Change P-02; reasons renamed per Change P-07); Variant 3 matrices, Variant 2 test_t14_table, advocate 3 Round 2 acceptance list and Probe cases added per Change P-19 -->

Unit tests use a fake runner, a fixed clock, a temporary store and recorded FU-1 fixtures. Routine tests start no real session.

**Named cases (from variant 1).**
- `test_retry_first_lost_then_retry_launched`: first reply lost with an id; next cycle, no marker; replay exit 0 with the same id; entry `launched`, lease set, `retry_at` set.
- `test_retry_also_lost`: replay times out; entry `unknown`, `retry_unknown`; a third cycle starts no Orca call.
- `test_retry_refused_unknown_id`: replay reply carries `agent_session_operation_unknown`; `unknown`, `retry_refused`, no further call.
- `test_retry_skipped_marker_present`: the first launch had succeeded and the marker exists; T-10 `claimed`; the runner saw no replay argv.
- `test_retry_write_ahead_crash`: crash after the T-14 save; the next cycle makes no call.
- `test_retry_gate_closed_is_today`: gate False; outputs equal today's apart from the differences listed in FR-10.
- `test_retry_never_reaches_failed_state`: over every reply fixture, no `failed` and no `abandoned` from a reply.
- Guards, one case each: protocol fault (different id), spawn error closes the retry, age limit, bound prompt, same cwd, null id, deadline defers without spending, no day-cap charge, v2-to-v3 migration with the legacy stamp, T-14 and T-15 table rows, the four `status` retry states, real-reply id paths (after FU-1).

**Matrices (from variant 3).**
- Crash boundaries: crash before the T-14 save, after it, during the replay, and before the final save; at most one automatic replay across restarts.
- Invalid evidence: null or hostile id, invalid or missing prompt, moved directory, changed argv, approval change, unreadable marker; no unsafe call.
- Reply envelopes: real-shaped success and error, zero-exit error, malformed JSON, an id on stderr, conflicting ids, a valid id in the wrong envelope; conservative classification.
- Store and status: migration, corrupt fields, lock contention, save failure, disabled checks, stale reporting, suppression of the manual command.
- No fresh relaunch (property): across scripted failures and restarts, at most one fresh launch and one same-id replay per entry; the existing tests of T-6 (`pending` to `unknown`), T-10 and `reset` accounting still pass.

**Negative table test (from variant 2).** `test_t14_table`: `unknown` to `unknown` (T-14) and `unknown` to `launched` (T-15) are allowed; every other new state pair still raises `TransitionError`.

**Acceptance list (debate advocate 3).** `test_reservation_save_failure_starts_no_process`, `test_crash_boundary_matrix_never_reopens_retry`, `test_marker_present_claims_without_replay`, `test_marker_read_failure_defers_unspent`, `test_retained_undiscovered_entry_requires_all_current_guards`, `test_changed_or_missing_request_blocks_replay`, `test_no_id_or_truncated_timeout_output_blocks_replay`, `test_reply_envelope_matrix_requires_same_id_success`, `test_returned_recovery_text_is_never_executed`, `test_one_replay_halts_all_dispatch`, `test_deadline_age_and_day_cap_boundaries`, `test_success_lease_expiry_and_late_marker`, `test_migration_corruption_dry_run_lock_and_status_matrix`, `test_t14_table_rejects_unintended_edges`, `test_no_fresh_relaunch_across_failures_and_restarts`, `test_live_gate_requires_no_duplicate_session_or_prompt`. Where one of these names the same case as a variant 1 name or a matrix above, the two are one test.

**Cases from the invariant probe.**
- Stale prompt slot: after a re-arm with a failed prompt write, no replay, `retry_no_prompt`.
- Implement re-arm after a replay (section 4.2): no second Implement session.
- Dry run: store bytes and shadow file unchanged; "would retry issue N" reported.
- `status` prints no manual argv while the gate is on, and prints it while the gate is closed.
- A local `invalid_argument` refusal is never counted as a replay outcome; the id check stops it first.
- A stored entry whose issue left discovery is reached by the pass and still meets every FR-1 check.
- A clock step moves the lease and the age limit together without opening a second replay.

**Live.** U1 to U12, recorded in `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher-live-test.md` (not yet written).

## 7. Owner questions

<!-- Source: Base modified. Q2 kept from V1 section 7 with option C reworded per Change P-18 (Variant 2 Answer C, Variant 3 option C); OQ-ID and OQ-IMPL added per Change P-18; prompt-binding flag per Change P-04 -->

Answers recorded from chat on 2026-12-02: Q2 = A; OQ-ID = yes; OQ-IMPL = no, with root-cause debug and remediation added to W11 work; DQ-1 (a design question, see section 12 of the design document) = yes (chat, 2026-12-02 06:27 UTC: "Dq-1 yes"), so design decisions D-2, D-3 and D-6 are accepted. The questions stay below as first asked; the OQ-IMPL block is superseded by FR-15.

**Q2. When the watcher (or a person) retries a launch, which command form should it use: the full original launch command with `--retry-launch <id>` added before `--json`, or the short form `<orca> agent launch --retry-launch <id> --json`?**

- **A, full argv (C20; what `retry_argv` builds and `status` prints today).** Recommended: it matches Orca's help, "the same command from the same directory on the same host" (design line 107, UNVERIFIED), and needs no new builder.
  Answer line: `Q2: A, full original argv plus --retry-launch.` This answer lets W11 use `retry_argv` unchanged, still subject to FU-1 (U7).
- **B, short form (design FR-015).** Fewer arguments, but a new builder and a bet that Orca accepts a replay without the original arguments.
  Answer line: `Q2: B, short form.` This answer adds a second argv builder and needs FU-1 evidence that the short form replays the original operation safely.
- **C, not now.** Keep the manual retry and decide after FU-1 tries both forms (U7).
  Answer line: `Q2: C, decide after FU-1.` This answer leaves W11 unbuilt; NG-5 and AC-9 stay as written.

**OQ-ID. Do you want a follow-up to let the watcher make its own operation id on the first launch, so that a timeout is recoverable?** This is outside W11, unverified (the Orca source suggests it is feasible; that the host admits such an id as new is UNVERIFIED), and it changes the first-launch path.

- Answer line: `OQ-ID: yes.` This answer files a separate follow-up issue with its own FU-1 run (first send with a watcher-made id, a forced kill, then a replay); W11 is unchanged.
- Answer line: `OQ-ID: no.` This answer files nothing; a first launch the watcher kills at 120 seconds stays without an id and is left to a person (U10).

**OQ-IMPL. Should the Implement re-arm hazard (section 4.2) be filed as its own defect issue?**

- Answer line: `OQ-IMPL: yes.` This answer files a separate defect issue for today's code; W11's gate stays False until it is closed.
- Answer line: `OQ-IMPL: no.` This answer files nothing separately; the FR-15 condition must then be met inside the W11 change before the gate is opened.

**Flags for the owner (no answer needed now).**
- The prompt binding of section 3.2 changes the first-launch save, which the debate advocates wanted left alone; the invariant probe showed it cannot safely be avoided. The design stage chooses option a (recommended) or b.
- The reply table of section 3.3 keeps every refused replay `unknown`, against two of the three debate advocates; the owner may revisit it.

## 8. Risks

<!-- Source: Base modified. V1 risks kept (settle wait removed from the mitigation per Change P-02; doc-drift list widened per Change P-20); new risks from Changes P-04, P-05, P-07, P-11, P-16 and the plan's risk summary -->

- **Second session (high).** Everything rests on U1. Mitigation: gate constant, marker first, one retry, write-ahead record, age limit.
- **Second session across an Orca restart (high).** U9; FU-1 as first planned had no restart step. Mitigation: the U9 step is added; W11 stays unbuilt if it fails.
- **Stale prompt replayed with a new id (high).** Section 3.2. Mitigation: the bound prompt is required; the gate stays False until it exists.
- **Second Implement session (high).** Section 4.2, present in today's code. Mitigation: FR-15 and OQ-IMPL; the gate stays False until closed.
- **Partial path fix (high).** Section 4.1; ship the path fix with real fixtures first.
- **Approval withdrawn between cycles (medium).** FR-1 checks run first; the entry stays `unknown` with the reason in `status`.
- **Conservative reply table (medium).** An entry may stay `unknown` longer than needed. Reasons are text; no state edge to undo.
- **Legacy stamp (medium).** Entries `unknown` at migration are never retried automatically; they stay manual.
- **Manual replay invisible to the store (medium).** FR-8 hides the command while the gate is on; FR-13 limits the runbook advice to the gate-closed period.
- **Kept prompt lost (low).** `_remember_prompt` is best effort (VERIFIED `cycle.py:1547-1559`); no prompt means no retry, never a rebuilt one.
- **Schema bump (low).** An older watcher cannot read schema 3 (`migrate` refuses a higher version); ship as one unit.
- **Doc drift (low).** NG-5, AC-9, design FR-015, C20, FU-8, Q2, 7.3, 7.4 and runbook sections 10 and 11.4 change in the same PR, approved by the owner in chat.
