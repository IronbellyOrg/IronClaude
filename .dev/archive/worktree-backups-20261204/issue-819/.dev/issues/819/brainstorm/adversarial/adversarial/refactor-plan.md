# Refactoring Plan

All paths: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/adversarial/`. Evidence files: `debate-transcript.md` (DT), `diff-analysis.md` (D), `invariant-probe.md` (INV-nnn), `debate-r1-advocate-n.md`, `debate-r2-advocate-n.md`.

## Overview

- Base variant: Variant 1 (`variant-1-opus-architect.md`, opus:architect), combined score 0.964.
- Incorporated from: V3 (`variant-3-haiku-qa.md`), V2 (`variant-2-sonnet-refactorer.md`), and the invariant probe.
- Changes planned: 20 (P-01 to P-20). Rejected alternatives: 8 (section "Changes NOT being made").
- Overall risk: Medium (additive text and requirements; the largest risk is P-04, which changes first-launch data).
- Writing rules for the merge: keep V1's section order and numbering; keep the VERIFIED and UNVERIFIED labels; give every file as a full absolute path when it is listed as a change target; plain English; no em dashes; define FU-1, NG-5, AC-9, T-n and Q2 at first use (V1 failed L4).

## Planned Changes

### P-01 Where the retry reaches (V3, probe INV-017)
- Source: V3 "Next cycle, not the launch cycle", FR-5; R2-1 Q-B check list; R2-3 Q-B.
- Target: V1 section 3.1 and 3.4 (`cycle.py` bullet) and FR-1.
- Approach: replace "hook in the `launched`/`unknown` branch of `_examine`" with a bounded pass over stored `unknown` entries whose `retry_at` is null, in ascending issue number. A deferral (failed read) does not use the cycle's one slot; an actual replay attempt does, and the cycle halts after it as `cycle.py:874-875` does for a launch. Checks before a replay (all must pass; a failed read defers without spending, a definite no means no replay and `status` shows why): gate on; store not disabled; issue open; trigger label present; intended owner; current approval still the stored one; origin ok; `launch_cwd` equals the configured worktree and exists; the R33 ship gate for the level in the kept prompt (INV-007); the live Status and Pipeline still match the kept prompt's stage (INV-008); `pending_at` younger than the age limit; the kept prompt is the one saved for this entry (P-04); a complete marker read with no hit.
- Rationale: `cycle.py:854-858` builds candidates only from discovered issues. Advocates 1 and 3 want the pass, advocate 2 does not (2 of 3, DT C-005, A-004). Advocate 2's worry (a session for an issue just de-approved) is answered by the full check list.
- Risk: Medium (new loop; the single place where the checks of `_examine` and `_revalidate` must be reused, INV-006).

### P-02 Eligibility numbers (V1, probe INV-009)
- Source: V1 3.1; R2-1 rebuttal 1; R2-2 Q-A.
- Approach: drop `RETRY_SETTLE`; keep `RETRY_MAX_AGE` but set it to 24 hours from `pending_at`, with the reason that Orca admits an unseen id as a new operation up to 24 hours old (`/opt/Orca/resources/app.asar.unpacked/out/shared/agent-session-host-authority.js:32-33`, UNVERIFIED), not the 48-hour replay window.
- Risk: Low.

### P-03 Spent mark and its meaning (V1, V3, probe INV-003, INV-005)
- Source: V1 3.2; R2-3 Q-A.
- Approach: keep one nullable `retry_at` and the schema 3 step in `migrate`. Define it as "retry allowance closed at; not proof that a process ran". Written before the call (T-14), kept after. T-14 and T-15 must not change `updated_at`, or stale detection must read `pending_at`, so an entry still ages into `stale` 24 hours after the first launch (INV-005). `status` text says "closed", never "replayed".
- Risk: Low.

### P-04 Bind the prompt to the entry (probe INV-016, HIGH)
- Source: probe INV-016 (`launch-prompts.json` holds one slot per issue, written best effort after the `pending` save, `cycle.py:1343, 1351, 1547-1559`).
- Approach: the replay prompt must be one that was saved with the entry. State the requirement and give the design stage two ways to meet it, with a recommendation: (a) a nullable `launch_prompt` in the entry, written in the same `mark_pending` save and validated by `PROMPT_PATTERN`, added in the same schema 3 step (recommended: one durable validated place); (b) keep the prompts file and add the entry's `pending_at` to each slot, replaying only on an exact match. Either way a missing or mismatching prompt means no replay and reason `retry_no_prompt`.
- Rationale: without a binding, a failed prompt write after a re-arm or `reset` replays the earlier launch's prompt with the new id. This touches the first-launch write, which the advocates wanted left alone; the probe shows it cannot be avoided safely.
- Risk: High (first-launch data change). Flag for the owner in the open questions.

### P-05 Implement re-arm hazard (probe INV-030, HIGH)
- Source: probe INV-030; `cycle.py:1359-1361`, `record.py:803-815`, `cycle.py:1016-1025`, `record.py:758-776`.
- Approach: add section "Prerequisite: Implement entries" stating the falsifier: an Implement launch that ends `unknown` restores the earlier `seen_status`; if a session did start and the entry reaches `claimed` (by a marker today, or by a replay), the next cycle can re-arm and launch a second Implement session. Requirement: before W11 is enabled, an entry that leaves `unknown` for `launched` or `claimed` after an Implement launch must put `seen_status` back to Implement (the kept prompt carries `--stage implement`), or W11 refuses to replay an Implement launch. The hazard exists in today's code without any replay, so recommend a separate defect issue; W11 stays gated until it is closed. Not verified by a run: the orchestrator read `record.py:803-815`, `cycle.py:1016-1025` and `record.py:758-776` and found the probe's chain consistent.
- Risk: High.

### P-06 Gate constant (V1)
- Keep `AUTO_RETRY_ALLOWED = False` in `launch.py`, flipped only by a reviewed commit. Define "gate closed behaves as today" exactly: the only differences are the schema number and the new null keys (concession by advocate 1, rebuttal 3).
- Risk: Low.

### P-07 Reply table (V1 3.3, V3, probe INV-004, INV-019, INV-024, INV-025, INV-027)
- Source: V1 3.3; V3 reply handling; DT X-002.
- Approach: replace the table with: same-id exit 0 success with a consistent envelope gives `launched` with a new 60-minute lease (`record.py:629`) and keeps `retry_at`; every other reply keeps the entry `unknown` with `retry_at` set and a closed reason: `retry_unknown` (lost, timeout, non-JSON, non-zero exit), `retry_refused` (any refusal code, including those Orca classes `failed`), `retry_protocol_fault` (zero-exit error envelope, a different id, returned recovery text present as an instruction), `retry_spawn_error`. No reply produces `abandoned` or `failed` until FU-1 records a refusal code that proves the original launch never started. T-15 keeps the stored `operation_id` (it must not call `mark_unknown` with the reply's id, INV-004). A local `invalid_argument` refusal for a malformed id is not a replay outcome (INV-019): the id check must match Orca's `^\d{13}-[0-9a-f]{32}$` before the call, else no replay and `status` shows `retry_id_unusable`. Equality of the returned id with the stored one is a cheap guard, not evidence of success (INV-027).
- Rationale: a replay refusal "proves no effects" of that call only (`cli/agent-launch-recovery.js:130`); `stale` and `retry` cover `unknown` only (`cycle.py:1509-1517, 1634`). This departs from two of three advocates (DT X-002); say so in the merged text and leave it to the owner.
- Risk: Medium.

### P-08 Hostile replies (V3)
- Source: V3 FR-4, FR-7; R2-2 rebuttal 5.
- Approach: add the rule "a zero-exit error envelope is not success; the watcher never runs a command or text returned by Orca (`recoveryCommand`, `nextSteps`, `launchRequest`)". The replay argv is built only by `retry_argv` from stored values.
- Risk: Low.

### P-09 One replay per cycle (V3)
- Add FR: one replay attempt per cycle, then the cycle halts for other dispatch work (`cycle.py:874-875`); deferrals do not use the slot (see P-01).
- Risk: Low.

### P-10 Marker semantics (V3, A-002)
- Add FR: a claim marker in the retry cycle records `claimed` (T-10) and no replay runs; marker absence is not proof that no session exists; the marker read only avoids a pointless replay; safety rests on Orca's replay contract (UNVERIFIED U1). An unreadable marker read defers without spending.
- Risk: Low.

### P-11 Legacy entries (DT C-010)
- The migration sets `retry_at` to the migration time on every existing `unknown` entry (V1's stamp, V3's inspection-only effect, with V2's objection met by the meaning in P-03). Also state INV-021: until the id-path fix and W11 are both live, a manual replay is invisible to the store; the runbook says to run the printed command only while the gate is closed.
- Risk: Medium.

### P-12 `status` (V1, V3, probe INV-020, INV-032)
- Output per `unknown` entry: `retry_state` of `pending`, `deferred` (with reason), `closed`, `not_possible` (with reason), and `retry_at`. While the gate is on, `status` does not print the manual retry argv for an entry (a person's run would be invisible to the store); while the gate is closed it prints it as today. Text after the retry is closed: inspect in Orca first; `reset N --forfeit-guarantee` only after confirming no session runs. `status` reads local state only and labels eligibility as last observed.
- Risk: Medium.

### P-13 Deadline (V1 FR-7, probe INV-010)
- The replay starts only when `Deadline.launch_allowed()` is true and a timeout is available. If the save of `retry_at` crosses the cut-off, the cycle restores the previous document and starts no replay, as `cycle.py:1344-1350` does for `pending`. A replay that starts near 120 seconds may end at 240 seconds before the final save; say so and keep the final write order of today.
- Risk: Low.

### P-14 Day cap, exits and reasons (probe INV-013, INV-014)
- State the accepted effect: the replay does not touch `consumed_at` or `launches` (FR-4), so a 24-hour window can hold the cap plus one session start when the original never started. Add every new reason to `audit.REASON_TABLE` with its exit code and say how `attempted_issue`, `launched_issue` and the three-bad-cycles streak treat a replay; an unlisted reason raises `KeyError` in `exit_for` (`cycle.py:507-509`).
- Risk: Low.

### P-15 Dry run (probe INV-022)
- T-14 is never written in a dry run; a dry run reports "would retry issue N" and leaves the store and the shadow file unchanged, so `first_run` keeps passing.
- Risk: Medium.

### P-16 Unverified table (V1 section 5, probe INV-031, INV-024, INV-028)
- Keep V1's U1 to U8; add U9 replay after an Orca restart (does the host ledger survive; is an unseen id admitted as new within 24 hours); U10 a watcher-killed first launch prints no id (confirms the A-003 fail-safe); U11 local refusals (host without replay support, runtime down) are distinguishable from a lost reply; U12 whether the host rejects a replay whose parameters differ. FU-1 runs only on a separately approved disposable issue, with an observed count of sessions and of submitted prompts (V3 item 1).
- Risk: Low.

### P-17 Id-path prerequisite (V1 section 4)
- Keep V1's wording (the retry never fires today because the stored id is null; the danger is a partial fix) and add V2's step list (record real replies; replace `OPERATION_ID_PATHS` and both `_assumed_shape` fixtures; ship before W11) and a test that a recorded real success reply maps to `launched`. Correct the wording of the seed brief where it said the retry would fire on every launch (X-001).
- Risk: Low.

### P-18 Owner questions (V1 section 7, V2, V3)
- Q2 as V1 wrote it, with options A (full argv, recommended), B (short form), C (not now: keep the manual retry and decide after FU-1 tries both forms; W11 stays unbuilt). Each option gets its answer line. Add a second, separate owner question: "Do you want a follow-up to let the watcher make its own operation id on the first launch (so a timeout is recoverable)?" with answer lines, marked outside W11, unverified, and changing the first-launch path (all three advocates, R2 Q-C). Add a third: "Should the Implement re-arm hazard (P-05) be filed as its own defect issue?"
- Risk: Low.

### P-19 Test plan (V1 section 6, V3, V2, probe)
- Union: V1's named cases; V3's crash-boundary matrix, reply-envelope matrix, store and status matrix, and the no-fresh-relaunch property; V2's `test_t14_table` negative test; R2-3's list of 16 names; new probe cases: stale prompt slot (INV-016), Implement re-arm after replay (INV-030), dry-run byte preservation (INV-022), status argv suppression while the gate is on (INV-020), local `invalid_argument` not counted as a replay outcome (INV-019), a retained entry whose issue left discovery (P-01), clock step on lease and age (INV-009).
- Risk: Low.

### P-20 Documents and files (V1 3.4, V2, V3)
- Union of change targets, each as a full absolute path: `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/launch.py`, `.../cycle.py`, `.../record.py`, `.../audit.py` (reasons table), `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher.md` (NG-5 line 76, AC-9 line 903, FR-015, C20 line 107, FU-8 line 881, Q2 line 887, the 7.3 note line 478, the 7.4 table), `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher-setup.md` (sections 10 and 11.4, FU-8 row). Note that V1 cited Q2 at line 873 in the brief and line 887 in the file; use 887. Line numbers are as read on 2026-12-02 and must be re-read before any edit. Docs edits need the owner's approval given in chat.
- Risk: Low.

## Changes NOT Being Made

| Diff point | Alternative | Why the base approach or the merged one is better |
|---|---|---|
| C-001 | V2 reuse `last_reason` as the spent mark | `validate` checks it only as a string or null (`record.py:240-242`); V2 conceded in Round 2 |
| C-004 | V2 detail guard (`timeout` or `op_unknown` only) | the entry stores no `detail` (`record.py:644-652`) and a stored id already means one was parsed; V2 conceded |
| C-010 | V3 saved host and request identity before the first call | one-host store; `launch_cwd` is already stored; all three advocates dropped it; the one real need (the prompt) is P-04 |
| C-001 | V3 `retry_spent` plus `retry_result` | `retry_at` plus a reason in `last_reason` covers both (advocate 3 conceded) |
| C-004 | V1 `RETRY_SETTLE` 10-minute wait | marker absence proves nothing; "next cycle" already separates the calls (advocates 1, 2, 3) |
| C-002, X-002 | `abandoned` with `retry_refused` or `retry_failed` | a refused replay proves nothing about the original launch (INV-025) and `abandoned` is in no status list (INV-032) |
| C-005 | V2 "no replay for undiscovered entries" | the bounded pass with every check is safe and reaches the entries; advocate 2's dissent is recorded |
| C-003 | V2 and V3 "process gate only" | the repo's own pattern is a reviewed-commit constant (`launch.py:49-62`) |

## Risk Summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| P-04 prompt binding | High | a stale prompt replayed with the new id | gate stays False; spec only |
| P-05 Implement re-arm | High | a second Implement session | W11 not enabled until closed |
| P-07 reply table | Medium | an entry stays `unknown` longer | reasons are text; no state edge to undo |
| P-11 legacy stamp | Medium | old entries never auto-retried | none needed; they stay manual |
| P-01, P-12, P-15 | Medium | extra loop, status and dry-run edges | gate False |
| others | Low | wording | edit |

## Handling of the invariant probe

- HIGH: INV-016 becomes P-04 (requirement and design options); INV-030 becomes P-05 (prerequisite and separate defect); INV-031 becomes P-16 U9 (cannot be closed by text; it needs the live test and stays on the return contract).
- MEDIUM: INV-006 and INV-007 and INV-008 in P-01; INV-009 in P-02; INV-017 in P-01; INV-020 and INV-032 in P-12; INV-021 in P-11; INV-022 in P-15; INV-024 in P-16 U11; INV-025 in P-07.
- LOW: INV-003 and INV-005 in P-03; INV-004 and INV-019 and INV-027 in P-07; INV-010 in P-13; INV-013 and INV-014 in P-14; INV-018 in P-01.
- ADDRESSED already (kept as stated): INV-001, 002, 011, 012, 015, 023, 026, 028, 029, 033, 034.

## Review Status

Auto-approved (non-interactive run).
