# Brainstorm: asks from terminals with no Orca Dispatch (issue 980)

Run mode: unattended, lean. The adversarial nested run (`sc-adversarial-protocol`) was NOT run: the default model rotation includes opus, which the owner forbids, and the evidence needed is code reading, not debate. The comparison below is a single-author weighing and is marked as such. Codegraph MCP tools were unavailable; Read, Grep and Bash (read-only) were used.

## Seed brief

Problem: a worker session with no live Dispatch cannot use `orca orchestration ask` (`dispatch_inactive`), cannot send `worker_done`, and its terminal-only asks (plain text, interactive selection) are seen by the coordinator only by chance. The coordinator then assumed an approval (949) or relayed hours late (942).
Constraints: approvals only by chat or dashboard; coordinator never stops polling; a grey suggestion is never an ask or an answer; no Opus in any test.
Success: every real ask reaches the owner within a stated time; no grey suggestion relayed; measurable by a paid suite.

## Evidence (all read in this checkout, 2026-12-01)

- E1. A worker run is only a session with an Orca preamble carrying Task and Dispatch IDs; any other session is "ordinary" and may not send lifecycle messages: `src/superclaude/core/WORKER-CONTRACT.md:11`.
- E2. WC-14 lets a turn end only after `worker_done`, while blocked in `ask`, on `consumer_fenced`, or for the S6 handoff: `WORKER-CONTRACT.md:70`. It binds only workers with a preamble, so a terminal-typed task is outside it.
- E3. The coordinator wait covers `question`, `escalation`, `decision_gate` etc. but these are Orca messages only; screen-only asks never appear: `WORKER-CONTRACT.md:106-115`.
- E4. The sweep runs once per wake or timeout, at most every 5 minutes, with one worker-list, one `worktree ps --agent-wait` and a stat per contract; screen reads and transcript tails run only for workers a trigger fired for: `WORKER-CONTRACT.md:117`.
- E5. S3 idle at prompt requires "no pending ask" and escalates L1, L2, L3, L5 (third episode); S4 is `agentWait` non-null and says "never answer the prompt": `WORKER-CONTRACT.md:128-129`. A terminal-only ask is idle at an empty prompt, so S3 handles it as a stalled worker (nudge it), not as an ask for the owner. This is the structural gap.
- E6. Typing into a terminal is limited to the answer-copy case with a positive idle identification: `WORKER-CONTRACT.md:144`.
- E7. The sweep package is read-only by design: `ALLOWED_ORCA` templates (`src/superclaude/cli/sweep/probes.py:54-59`, includes `worktree ps --agent-wait`), "every open is a read" (module docstring, per `.dev/issues/950/worker-design/design-addendum-answer4.md:95`), and a forbidden-verb scan that rejects `ask`, `send`, `check`, `reply` strings (addendum line 109).
- E8. The sweep already reads transcript tails: last 256 KiB, partial first line dropped, `read_transcript_tail` / `_transcript` at `src/superclaude/cli/sweep/probes.py:819-867`, with `session_id`, `last_record_ts`, `tail_complete`. It already maps tabs to sessions through `<state>/ccsession/orca-tabs/` (`_tab_map`, `probes.py:951`).
- E9. Classification: non-null `agentWait` gives waiting (`src/superclaude/cli/sweep/classify.py:226-234`); working needs `agentWait` present and null (`classify.py:253-266`); what a non-null `agentWait` means is marked UNVERIFIED in the code itself (`classify.py:255-256`).
- E10. Orca facts from `--help`: `ask` takes `--timeout-ms` max 1800000, default 600000, a timeout leaves the question pending and is resumed with the message ID; a new question from an active Dispatch defaults to the Run mailbox. `worker-start` takes `--task|--spec` and `--agent|--terminal`; terminal reuse needs `--worktree`; failed or outcome_unknown exits 1. `terminal read --screen` renders the screen, and a `draft` field holds UI-only composer text "never to be treated as a submitted instruction" (UNVERIFIED that Claude Code grey suggestions land in `draft`; issue 942 says they appear as plain `❯ text`).
- E11. Adoption row is reserved before `worker-start` and an unready start is marked uncertain: `WORKER-CONTRACT.md:303-304` (per the issue; not re-read here, UNVERIFIED line).
- E12. Issue launch path uses `orca agent launch`, not `worker-start`: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:48-61` (per the issue text, not re-read, UNVERIFIED line).
- E13. 950 design: hook writes a closed-key row `~/.claude/state/worker-stop/dispatch/<dispatch_id>/cap_reached.json` under a lock, no-replace publish, never sends; the sweep reads one fixed path per unsettled Orca row after trust checks (owner, mode, size 4096): design-addendum-answer4.md lines 45-75 and 103-120. Keyed by Dispatch ID, so it does not exist for a session with no Dispatch.
- E14. Existing real-CLI eval tooling: `superclaude eval run --suite real` drives `claude` through a PTY harness, `claude` is a hard-required binary, per-eval timeout 120 s default, ephemeral HOME (`src/superclaude/cli/eval/suites/real.yaml:16-33`). `tests/skills/test_api_error_recovery_run.py` named in the task does NOT exist in this checkout (find returned nothing): UNVERIFIED how it gates paid runs. No existing paid-run flag found by grep.

## Candidates

1. Start every worker as an Orca Dispatch.
   Helps: `ask` and `worker_done` work; WC-14 applies. Fails: the owner types tasks into existing terminals by hand and after a Dispatch settles (cases 1 to 3 of the issue); `start_unknown` on terminal reuse leaves no bound Dispatch (issue item 6); it cannot catch Claude Code's own interactive selection (`AskUserQuestion`, the "Push merge?" prompt), which is a UI prompt, not an Orca call. Also depends on the Orca side fix of `start_unknown` (outside this repo). Verdict: keep as the rule for coordinator-started workers, but it cannot be the fix.
2. New Dispatch for each task typed into an existing terminal.
   Helps: restores the control path for the typed task. Fails: the typed text is produced by the owner or coordinator outside `worker-start`; making the coordinator wrap each one means the coordinator must know of every typed task (it does not for owner-typed ones), `--terminal` reuse is the exact path that returned `start_unknown`, and WC-6 forbids sending a retry brief into an old Dispatch. Same UI-prompt blind spot. Verdict: reject as the main fix; useful where the coordinator itself dispatches.
3. Screen watcher in the coordinator loop (idle worker plus recommendation or selection prompt).
   Helps: sees everything the owner sees, including selections. Fails: S4 text says never answer, and the issue's own workaround (Monitor, 4 hard-coded terminals, 60 s, regex on "My recommendation") is this approach and misses selections; grey suggestions render as plain `❯ text` (issue 942), so a screen regex is the exact place the false positive arises; every poll costs a terminal read per worker; the screen has no history, so an ask scrolled off between polls is lost. Verdict: demote to a confirmation step, never the trigger.
4. Worker-side relay file or row read by the sweep (like 950 `cap_reached`).
   Helps: cheap, read-only, fits the sweep's rules (E7, E13). Fails: needs someone to write the row; a worker with no preamble does not know to; keying by Dispatch ID (E13) excludes exactly these sessions, so the key must become session ID; it still depends on the worker obeying an instruction, which an ordinary session does not carry. Verdict: right transport, wrong writer. Combine with 5.
5. Hook converting a terminal-only ask into a row or Orca message.
   Claude Code hooks fire deterministically: a PreToolUse on `AskUserQuestion` (the selection prompt) and a Stop hook (turn ended; inspect the last assistant message for a trailing question or recommendation block). A hook that only writes a closed-key row `ask_pending.json` keyed by session ID (same discipline as E13: no send, fail open, 0600, no-replace publish) works for any session including ordinary ones, needs no worker cooperation, and cannot be fooled by a grey suggestion because a suggestion is never an assistant message or tool call. Fails: hook installation per host (a settings change that needs the owner's go), a Stop hook cannot tell a rhetorical question from an ask (it flags, the coordinator judges), and the Stop hook of 950 is not shipped yet (UNVERIFIED), so it would be a second hook or an extension of that one. Verdict: best push signal, phase 2.
6. Transcript-based ask detection in the sweep (the better find).
   The sweep already reads each session's transcript tail and maps tabs to sessions (E8). A pending `AskUserQuestion` shows as an assistant `tool_use` with no matching `tool_result` after it, and a plain-text ask shows as the last assistant record with `stop_reason` end_turn whose text carries a recommendation or question marker, with no later user record. Grey suggestions and typed-but-unsent input are UI state and are not in the transcript, so the 942 false positive is excluded by construction. No worker cooperation, no new hook, no Dispatch needed, and the sweep stays read-only (it already opens transcripts, E7, E8). Adds a new row kind `terminal_ask` to the report; the coordinator loop (already running the sweep every 5 minutes, E4) turns it into an owner message. Fails: 5 minute sweep cadence (accepted by the contract) means up to about 5 to 10 minutes latency; transcript record shapes are Claude Code internals (UNVERIFIED for the installed version; the first paid test case verifies it); a marker heuristic for plain text asks can miss unusual phrasing (the owner cannot see misses). Verdict: recommended primary trigger.
7. Contract fix (small, no code): change S3. Today an idle worker with a terminal ask is nudged (L1 to L3) and its question is not treated as a person ask; add one rule: before any L2 or L3 nudge, an S3 worker whose last assistant turn ends with an ask goes to the owner as an ask first. This is the coordinator behavior the 949 incident violated (assumed the grant covered it). Cheap, and independent of the above.

## Recommendation (single author, UNVERIFIED by debate)

Layered, smallest first:
A. Contract rule (7): an idle terminal whose last turn is an ask is relayed to the owner verbatim, never answered by assumption, never covered by an earlier grant.
B. Detector (6): sweep emits `terminal_ask` rows from transcript tails, for every Orca terminal, Dispatch or not. Coordinator loop relays each new row to the owner once (dedupe by session ID plus the assistant record uuid).
C. Confirmation read (3, limited): after a `terminal_ask` row, one `terminal read --screen` to attach the exact visible options for a selection prompt, and to confirm the prompt is still pending (no later user record). Not a trigger.
D. Rule (1) for coordinator-started workers, and fix `start_unknown` adoption (tracked by 788, outside this issue).
E. Phase 2 (5): hook-written `ask_pending.json` keyed by session ID, reusing the 950 state folder rules, if B proves too slow or too lossy in the paid suite. Decision for the owner.

Why not 4 or 5 first: they need an installed writer, B needs none and reuses code that already reads transcripts. Why not 3 first: screen text is where grey suggestions live.

## Delivery time the owner should see

Contract sweep minimum interval 5 minutes (E4). Proposed limit: a real ask appears in front of the owner within 10 minutes of the worker's turn ending (one sweep period of 5 minutes plus one relay turn), 15 minutes when the coordinator is mid-turn (turn length capped by the test at 4 minutes). This is a proposal; it is not measured.

## Part 2: paid test suite design

See SUMMARY-FOR-ISSUE.md for the table; details here.

Harness: a throwaway Orca Run, a scratch git worktree under Orca's default location, one coordinator Claude session (the real `COORD` role, started by the harness with the repository coordinator instructions) and one or two worker Claude sessions in separate terminals. A pytest module `tests/paid/test_terminal_asks_real.py` (NEW, proposed) drives them with `orca` CLI read-only checks plus terminal sends for the test's own stimulus. It reuses the PTY driver idea of `src/superclaude/cli/eval/pty_driver.py` only if no Orca is available; with Orca it uses `orca terminal send/read`. Observation point: "owner-visible" means a line the coordinator printed to its own terminal that carries the ask text and the marker `[ASK-RELAY]` (the test's coordinator brief requires this marker for any relayed ask), read with `orca terminal read --screen` on the coordinator terminal plus the coordinator transcript.

Gate: skipped unless BOTH the env var `IRONCLAUDE_PAID_RUN=1` and the pytest option `--paid-run` are set (NEW names; no existing flag was found, E14). `pytest.mark.paid_real` is excluded by default via `-m "not paid_real"` in `addopts` (UNVERIFIED current pytest config). Also requires `--max-usd` (default 25) which the harness enforces by summing the cost in each session's transcript usage (UNVERIFIED that transcripts carry cost; fallback is a call counter).

Models: coordinator sonnet (pinned ccsession tier, not alias opus), workers haiku for the plain cases and sonnet for the selection case; never opus, never default. The harness asserts the resolved model id of every session transcript does not contain `opus` and fails the run before any case if it does.

Stop rule: stop the whole run on the first harness error (Orca unreachable, session did not start), when spend reaches the cap, or after two failed cases. A failed case is reported, not retried more than once, and the retry counts against the call budget.

Cases C1 to C6 are in the summary table.
