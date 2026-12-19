# Refactoring Plan: merge into Variant A (issue 950 worker Stop hook)

## Overview

- Base variant: A (`blind/variant-A.md`, 116 lines), selected in `base-selection.md` (combined 0.9240 vs C 0.9117, B 0.9101; tiebreaker: debate points).
- Incorporated variants: B and C, plus three inputs that arrived after the debate and are authoritative for this merge: the Round 2.5 dispositions in `debate/probe-resolution.md`, the coordinator addendum (message msg_a00e11671d0b, file `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/addendum-468-case.md`, 21 lines, the issue 468 stall), and the seed brief's coordinator evidence 1 to 4.
- Planned changes: 22 (R-01 to R-22). Rejected alternatives: 10 (section "Changes NOT being made").
- Overall risk: Medium. Most changes add rules to A's skeleton. R-06, R-07 and R-19 change a decision A, B and C all agreed on, so they carry the highest review risk.
- Output target for the merge executor: `/home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/issues/950/worker-spec/nested/adversarial-1/merged-output.md`, and the log `.../adversarial/merge-log.md`.

## Ground rules for the executor

1. Keep A's section order and its numbered exception table. Add sections in the places named below.
2. Cite the worker contract by rule id (WC-3, WC-5, WC-12, WC-14, WC-15, S5, S6) and by section name, NOT by line number: the installed copy `~/.claude/WORKER-CONTRACT.md` (359 lines) is older than the source `src/superclaude/core/WORKER-CONTRACT.md` (375 lines), so the two disagree on line numbers.
3. Use these verified repo facts: the installer list is `_FRESHNESS_SCRIPTS` at `src/superclaude/cli/install_hooks.py:42` (iterated at `:269`); `hooks.json` already has `SubagentStart` and `SubagentStop` (`:159`, `:179`) and no `Stop`; `tests/cli/test_install_hooks.py:999` asserts `settings["hooks"]["Stop"] == [user_stop]` against the real hooks.json and breaks once `Stop` is registered; `:217` and `:1184` assert only the user entry at index 0 and need a recheck; `tests/hooks/` holds `test_launch_level_guard*.py`.
4. Use the installed hook path `~/.claude/hooks/worker-stop-guard.sh`; name the repo path `src/superclaude/hooks/scripts/worker-stop-guard.sh` only in the installer section. Replace every home-directory spelling that the blind copy rewrote.
5. Label every new name NEW and every claim without a file read UNVERIFIED. Keep the evidence labels EVIDENCE (observed this session), GATED (enforce blocked until a named live check), ACCEPTED (a stated limit the owner can overrule).
6. Never mention model names. Do not add commit, push or outward actions.
7. Write the output in stub-first, section-by-section order.

## Planned Changes

### R-01 Identity: current preamble (replaces A's first-entry rule)
- Source: C "Worker identity" item 2, B "I3 and I4", debate C-013 and A-002, probe INV-012.
- Target: A "Worker identity", S-preamble.
- Approach: replace. Preamble candidates come only from real user-message events (entry type and role; tool results and compaction summaries excluded; field names UNVERIFIED, P1 captures fixtures). Search the latest 256 KiB tail first, then the first 64 KiB. Take the LATEST candidate. Its Task ID and Dispatch ID must equal the Orca row for this handle (`dispatch-show`: `assignee_handle` = handle, `status` = `dispatched`, same dispatch, generation consistent). Mismatch or no candidate: fall back to `worker-list` pages (at most 3, newest first, `--limit 20`) matched on `agentTerminalHandle`; still nothing means unknown, allow. Never fall back to an older candidate. A pasted preamble fails because the Orca row names the assignee.
- Rationale: the dispatch preamble says a settled worker is re-engaged "with a fresh preamble + TASK block ... as new input", so the first entry goes stale (A-002, REJECTED by all three advocates); the contract file does not contain that text.
- Risk: Medium.

### R-02 Identity: per-signal failure table
- Source: B "Worker identity" table (I1 to I4) and "Delivery state" table.
- Target: A "Worker identity" and "Delivery state" (add a table to each).
- Approach: insert. Columns: signal, false positive, false negative, action on doubt. Signals: payload without `agent_id` (defensive only: Stop does not carry it), env handle, Task and Dispatch IDs from the preamble, Orca row, `worker-list` fallback.
- Risk: Low.

### R-03 Identity: drop the session-id gate
- Source: debate and probe INV-006. This OVERRIDES the scorer's item 7 and B's I2.
- Target: A "Worker identity".
- Approach: modify. `CLAUDE_CODE_SESSION_ID` equality is not a gate. The payload `session_id` and the env value (if set) are log diagnostics only. Reason: the env value inside a hook subprocess is not observed (only `ORCA_*` inheritance is evidenced by the user-level Orca hook at `~/.claude/settings.json:99`), and the handle plus the Orca row already bind the session.
- Risk: Low.

### R-04 EVIDENCE block
- Source: `debate/probe-resolution.md`, "New evidence".
- Target: A, new subsection "Observed Orca facts" under "Worker identity".
- Approach: insert. State, as EVIDENCE with the date 2026-11-30 and "run from a worker shell, not a hook shell": `dispatch-show` gives `status: dispatched`, `consumer_generation: 1`, null `completed_at` and `capability_revoked_at` while live, about 200 ms, 1.5 KB; `worker-list` works without `--run` or `--from`, returns `agentTerminalHandle`, `dispatchId`, `taskId`, `dispatchStatus`, `workerState`, `terminalState`, about 230 ms and 55 KB at `--limit 20`, 276 KB at `--limit 100`, 762 rows, newest first; the worker's own row showed `terminalState: retained` after a person typed into the terminal, so never filter on `active`; `ask --resume <message_id>` is the resume form (`orca orchestration ask --help`); `--timeout-ms` default 600000, maximum 1800000, a timeout leaves the question pending. GATED: the same calls from inside a hook subprocess.
- Risk: Low.

### R-05 Delivery state
- Source: C "Delivery state", B D1 to D3.
- Target: A "Delivery state".
- Approach: modify. Orca row first (terminal state, `completed_at`, or `capability_revoked_at` means settled or fenced). A transcript `worker_done` counts as sent only when a matching tool result shows a successful receipt; a failed or ambiguous send is unknown and allows. First verified `consumer_generation` is stored; a different value later means re-claimed or fenced: allow and log (probe INV-005). Transcript lag: an empty or stale tail is unknown, allow (A-003, GATED on P2 capture).
- Risk: Medium.

### R-06 Pending ask at Stop is a BLOCK (coordinator addendum; changes A, B and C)
- Source: addendum 468 case, change 1 and acceptance (a); seed brief coordinator evidence 1; debate X-001.
- Target: A "Exceptions and allow-list": delete E7 ("pending ask allowed") and the paragraph "Ask timeout and resume"; add a "Block causes" table (see R-07).
- Approach: replace. WC-14 lets a turn end only "while blocked in the preamble's `ask`", that is, while the command is still running; no Stop event happens then. At a Stop event an unanswered or unresumed ask means the worker abandoned the wait, so the hook blocks with the resume form `orca orchestration ask --resume <message_id>`. The hook builds the command from the message ID alone and never quotes transcript text (injection). Unknown message ID: allow and log. One block per message ID; it counts toward the dispatch cap. Facts from the 468 case: the ask returned after about 590 s with "ask timeout; question is still pending ... Resume waiting; do not ask again"; the worker ended its turn; the reply came 22 minutes later and sat unread for about 7 more minutes.
- Risk: High (reverses the first acceptance criterion's allow).

### R-07 Exception table and block causes
- Source: A E1 to E9, probe INV-010, INV-017.
- Target: A "Exceptions and allow-list".
- Approach: restructure into two tables. Allow table: E1 `stop_hook_active`; E2 `agent_id` (defensive); E3 mode `off`; E4 identity unknown (person and coordinator sessions); E5 settled; E6 fenced; E7 (S6, formerly E8) interrupt AND a later handoff write with the same Task and Dispatch IDs, searched in the last 16 entries; E8 cap reached. Block table: B1 no `worker_done` and no coordinator-visible report (this also covers a worker that reported in plain text on its screen instead of `ask` or `worker_done`: three such workers were seen in one session, per the addendum); B2 pending ask at Stop (R-06). Causes found in one Stop event are combined into one reason and one block.
- Risk: Medium.

### R-08 Loop and spam control
- Source: C "Block message and loop/spam control", debate X-005, probe INV-002 to INV-004, INV-010.
- Target: A "Block message and loop/spam control" (replace the `.count` file).
- Approach: replace. Cap: 2 blocks per verified dispatch ID, a new verified dispatch gets a fresh allowance, a generation change alone does not. State under `~/.claude/state/worker-stop/dispatch/<dispatch_id>/` (NEW; permissions 0700 and 0600; reject symlinks and wrong owner): `state.json` (version, task ID, dispatch ID, first generation, blocks, last event key), `events.jsonl`, `lock/`. Event key = hash of dispatch ID plus the last transcript entry id or offset (UNVERIFIED field). One nonblocking lock attempt by atomic directory creation; a lock older than 10 s is removed once by atomic rename, other contention allows. Under the lock: validate, reserve `blocks+1`, atomic replace with fsync, then emit; a crash after reservation may lose one reminder and never refunds. Log mode never reserves (one would-block row per event key). `stop_hook_active` true allows and is not counted. Unreadable Orca row means unknown identity and no state change. Directories older than 14 days are removed by the hook (at most 20 per run).
- Risk: Medium.

### R-09 Hook I/O contract
- Source: C "Block message".
- Target: A "Block message and loop/spam control".
- Approach: add. Read only `session_id`, `transcript_path`, `stop_hook_active`, `agent_id` (if present) and `hook_event_name`; ignore `last_assistant_message` and unknown fields; malformed input allows. Allow, log-only and error: empty stdout, exit 0. Block: one JSON `{"decision":"block","reason":...}` on stdout, exit 0; never JSON with exit 2; no `additionalContext`.
- Risk: Low.

### R-10 Block message
- Source: debate C-007, probe INV-009.
- Target: A block message paragraph.
- Approach: modify. Two sentences, no ids by default. Default: the Orca task is still open; continue the `Command:` chain, or send `worker_done` per WC-5, or ask the coordinator through the preamble's `ask`; "if you already sent worker_done, reply with one line and stop; never send it twice". Pending-ask variant: "Your ask <message_id> is still pending: resume it with `orca orchestration ask --resume <message_id>`; do not ask again." The handoff hint ("write the handoff file first") only when this turn's prompt is the S6 interrupt.
- Risk: Low.

### R-11 Mode and kill switch
- Source: A "Log-only rollout", debate C-004, C-012, X-003, probe INV-001, INV-002.
- Target: A "Log-only rollout and kill switch".
- Approach: modify. Values `off`, `log`, `enforce`. The account-wide file `~/.claude/state/worker-stop/mode` with value `off` always wins. Otherwise env `SUPERCLAUDE_WORKER_STOP_GUARD` (NEW; replaces `SC_WORKER_STOP_GUARD`), then the file, then `log`. Invalid or unreadable means `log`. No `disabled` file. Every log row records `mode_source` and the mode file's mtime. Only the owner or a maintainer flips the mode; the spec forbids a worker from writing it; this is a behavioural rule, not a security boundary (same-account permissions cannot stop it).
- Risk: Low.

### R-12 Budgets
- Source: debate C-005, evidence in R-04.
- Target: A installer section and "Delivery state".
- Approach: modify. hooks.json timeout 5 s (as the launch guard, `hooks.json:120-121`); internal deadline 4 s covering parse, Orca, lock, fsync and log; each Orca call at most 3 s, no retry; stdout caps 64 KiB for `dispatch-show` and 256 KiB for `worker-list`; transcript scan caps 256 KiB tail and 64 KiB head. Measured 200 to 230 ms from a worker shell; hook shell UNMEASURED, so P1 logs elapsed ms before any tightening.
- Risk: Low.

### R-13 Log contents
- Source: C "Log-only rollout", B yes/no/unknown per signal.
- Target: A decisions.jsonl description.
- Approach: modify. One JSON line per event key: version, time, session ID, task ID, dispatch ID, mode, `mode_source`, each signal as yes/no/unknown, decision, reason code, blocks, elapsed ms, `orca_exit`, ask message ID, diagnostics (env session id, payload session id). No transcript text, tokens or report contents. Rotate at 1 MiB keeping one prior file. A logging failure allows.
- Risk: Low.

### R-14 Installer, hooks.json and tests
- Source: A section, C fixtures, B file list.
- Target: A "Installer, hooks.json and tests changes".
- Approach: modify and extend. Keep A's list and the `:999` finding (rewrite the assertion to: the user hook is kept and the framework hook appears exactly once after two installs; recheck `:217` and `:1184`); add the Orca-shaped user `Stop` coexistence test; add `tests/hooks/test_worker_stop_guard.py` fixtures for malformed settings, duplicate install, concurrency, crash after reservation, corruption, stale lock, Orca timeout, no jq, invalid mode, and a check that the script never touches `~/.claude/state/launch-level/`. Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/`.
- Risk: Low.

### R-15 Rollout phases and promotion gate
- Source: A P1 to P3, B promotion rule, C live matrix, probe INV-020.
- Target: A "Log-only rollout".
- Approach: merge. P1 log. P2 live Orca matrix: positive control (seeded dispatched worker stops early is a would-block), negative controls (person session, coordinator session, settled worker), pending ask at Stop, ask timeout and resume, S6 interrupt, omitted `worker_done`, coexistence with the user-level Orca Stop hook, parallel Stop hooks, a coordinator idle sweep during a block (S3), `orca_exit=0` from the hook shell, Stop-time transcript completeness capture, preamble and entry-shape fixtures. P3 only after the owner sets a window with zero would-block lines on the negative controls.
- Risk: Medium.

### R-16 Risks with likelihood and impact
- Source: A Risks, B Risks, probe, base-selection item 10.
- Target: A "Risks and what could break existing agent flows".
- Approach: rewrite as a table with likelihood and impact for each row: preamble or transcript drift, lagging transcript (false block, WC-5 double send), self-disable, S3 sweep and L1 to L4 nudges reading a block as idle, S6 or `Autocompact` stop (a block spent on an exhausted context), huge last entry, lock leak, same-turn parallel Orca Stop hook, hook-shell Orca access, S12 API-error halt (UNVERIFIED whether a Stop event fires; likely `StopFailure`), coordinator-ordered stop that is not `consumer_fenced`.
- Risk: Low.

### R-17 Non-goals
- Source: probe INV-018, INV-019, INV-017.
- Target: A, new section "What this hook does not do" after "Risks".
- Approach: insert. Turns that never reach Stop (crash, kill, Ctrl-C, API error through `StopFailure`, context exhaustion, `/exit`) stay with the coordinator sweep (S3, S6, S8, S9, S12). After the cap the hook stops and sends nothing; the reason text steers the worker to `worker_done` or `ask`; cap-reached counts are logged. A Stop hook alone cannot make "ALL workers always work through their coordinator"; it narrows the clean-stop path. The hook never sends an Orca message, heartbeat or `status`, and never calls `check` (it consumes mail) or `task-list` (a worker gets `run_required`).
- Risk: Low.

### R-18 Acceptance criteria
- Source: seed brief Success Criteria, addendum acceptance (a) and (b).
- Target: A "Acceptance-criteria mapping" (table).
- Approach: extend to seven rows: the five seed criteria with the first one rewritten (a pending ask is permitted only while its command is running; at a Stop event it is blocked), plus (6) a worker whose `ask` timed out and who tries to stop is blocked once with the resume command, plus (7) a reply to an idle worker is followed by a screen check and, if needed, a nudge within one wake (second work item, R-19).
- Risk: Medium.

### R-19 Second work item: delivering an answer to an idle worker (coordinator side)
- Source: addendum change 2 and acceptance (b); WC-12; `WORKER-CONTRACT.md` "Answers and acks" (A1 to A4) and the S3 and S5 rows; issue 942 captures.
- Target: A, new section "Second work item (outside the hook)".
- Approach: insert. State the gap: a reply goes to the worker's inbox, an idle worker does not read it, Orca's wake is best effort; no Stop hook can close it. Requirements: (1) after every reply the coordinator reads the worker's screen within one minute and confirms the worker is working; (2) if idle, it types the answer into the terminal (the L2 nudge; the current A3 step fires only at 5 minutes); (3) the `/sc:sweep` report flags a worker that is idle while one of its asks has an answer that is not acknowledged. Idle must be established as the contract and the issue 942 captures require: an empty `❯` row alone is not proof (a busy session shows one too); a grey suggestion, a placeholder and typed text all read as `❯ <text>`; use the absence of the spinner and of `esc to interrupt`, and never type into a busy, S11 or S4 session. File targets: `src/superclaude/core/WORKER-CONTRACT.md` (the "Answers and acks" paragraph and the S5 row), `src/superclaude/skills/sc-sweep-protocol/SKILL.md` (UNVERIFIED which script computes the report: find it with a search before planning), and the coordinator guidance that applies the contract. This is a contract change, so it needs its own plan and the owner's go; it is not part of the hook's code.
- Risk: Medium.

### R-20 Open questions for the owner (replace A's four)
- Source: A, B and C questions, probe, addendum.
- Target: A "Open questions for the owner".
- Approach: replace with six questions, each with one line per answer saying what it would do: (1) who flips to `enforce` and over what window; (2) a worker-written marker (a NEW WC row) or the unchanged contract; (3) a companion `StopFailure` hook for turns that end on an API error; (4) a cap-reached signal visible to the coordinator (needs a sender, which this design forbids); (5) an exception or marker for a coordinator-ordered stop that is not `consumer_fenced` (L4, L5 recorded stop); (6) confirm that file `off` beats env `enforce`.
- Risk: Low.

### R-21 Decision summary
- Source: all of the above.
- Target: A "Decision summary".
- Approach: rewrite to include: the three layers; resolvers; the new block causes; pending ask at Stop blocks; log mode default; the second work item; the status of evidence (what is observed and what is gated).
- Risk: Low.

### R-22 Provenance and status header
- Target: top of the merged document.
- Approach: insert a short header: issue 950, date 2026-11-30, status `partial` (three accepted or gated limits: INV-018, INV-019, INV-020, plus the hook-shell gate of INV-007), the debate convergence note, and the provenance comments required by the skill (`<!-- Source: ... -->` per section).
- Risk: Low.

## Changes NOT being made

| Diff point | Rejected approach | Why the base or merged rule is better |
|---|---|---|
| C-004 | B's `disabled` file as a third off switch | One value `off` in the mode file does the same job with one fewer file to misread (B conceded) |
| C-004 | C's file-only mode with no env var | A per-session env value is the only way to test enforce on one worker (A); file `off` still wins |
| X-001 | C's silent allow of a timed-out ask | Repeats the stranded timeout; the addendum now requires a block |
| X-002 | B's OR rule (interrupt text or a handoff file) | WC-15 writes a handoff after every `Command:` line, so a file alone would excuse a mid-chain stop |
| X-003 | C's invalid mode means `off` | A typo would silently disable the guard and its diagnostics |
| X-004 | B's list name `_SCRIPTS` | The real name is `_FRESHNESS_SCRIPTS` (`install_hooks.py:42`) |
| X-005 | C's lifetime cap of 1; A's cap of 3 | Cap of 2 per verified dispatch fits one omitted-done block plus one pending-ask block, and a re-engaged worker gets a fresh allowance |
| C-005 | C's 1 s Orca budget; B's 6 s hook timeout | Measured 200 to 230 ms in a worker shell but unmeasured in the hook; 3 s per call inside a 5 s hook leaves headroom |
| A-002 | A's and B's first-entry-only preamble | Contradicted by the dispatch preamble's re-engage text |
| C-003 | A's and B's plain `<sid>.count` file | No lock, no reserve-before-emit, no crash rule |

## Risk Summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| R-06, R-07 | High | A worker is blocked when it should stop (or a stranded ask is missed) | Mode `off`; log mode never blocks |
| R-01, R-05, R-08, R-15, R-18, R-19 | Medium | Identity or delivery misread; contract change needs a plan | `unknown` always allows; the contract item is a separate plan |
| All others | Low | Wording or documentation only | Edit the spec |

## Review Status

Auto-approved (non-interactive, `--unattended`). Approval: auto-approved, 2026-11-30.
