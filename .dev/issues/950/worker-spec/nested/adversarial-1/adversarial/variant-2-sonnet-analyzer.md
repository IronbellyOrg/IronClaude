# Variant 2 (analyzer): worker Stop hook for issue 950

Evidence read: `seed-brief.md`, `enrichment/codebase-context.md`, `accuracy-check.md`, `~/.claude/WORKER-CONTRACT.md` (lines 40-79, 122-135), `launch-level-guard.sh` (1-40, 318-343), `install_hooks.py` (60-139, plus a grep), `hooks.json` (40-69, 150-192), and a grep of `tests/cli/test_install_hooks.py`. Anything else is marked UNVERIFIED. Names marked NEW are proposed here, not seen in the repo.

## Decision summary

Root cause: WC-14 ("no turn ends between chain steps", `WORKER-CONTRACT.md:70`) is prose. The contract defines a worker only as a session that received a preamble with Task ID and Dispatch ID (`seed-brief.md` Known Context, `accuracy-check.md` row 6), so no file or env var says "I am a worker". The hook must therefore build identity from several weak signals and block only when all agree.

Decision:
1. Add one framework `Stop` hook, `worker-stop-guard.sh` (NEW), registered in `hooks.json` and listed in `_SCRIPTS`.
2. Block only when four identity signals agree and the delivery check shows neither `worker_done` nor a pending ask. Any signal that is missing, unreadable or contradictory means allow.
3. Ship in log mode. A kill switch (file or env, both NEW) works without editing `settings.json`.
4. The hook never calls `check`, never sends, never heartbeats, never reads the screen (brief evidence 1, 2).
5. The contract stays unchanged for v1. A worker-written marker (WC-18 style) is a later, optional upgrade that would turn a heuristic into a certainty (see owner questions).

## Worker identity (which source, how combined, what happens when missing)

Required signals, all must hold. The hook evaluates them cheapest first and allows at the first failure.

| # | Signal | False positive (hook thinks worker, is not) | False negative (misses a real worker) | Hook action on failure or doubt |
|---|---|---|---|---|
| I1 | Event is the top-level `Stop` (not `SubagentStop`, no `agent_id` in payload). Source: payload semantics, `accuracy-check.md` row 17 | None for top-level. | If `agent_id` is absent from a subagent payload (UNVERIFIED live) a subagent is treated as top level. The hook is registered only under `Stop`; `SubagentStop` already has its own entry (`hooks.json:179-190`) and gets none from us. | Allow when `agent_id` or `agent_type` present. |
| I2 | `ORCA_TERMINAL_HANDLE` set, and `CLAUDE_CODE_SESSION_ID` equals payload `session_id` (observed, `codebase-context.md`) | Person-started Orca terminals have the same env, so I2 alone proves nothing. | A worker whose env was stripped is missed, which is safe. | Allow if either is empty or they differ. |
| I3 | First user turn of `transcript_path` carries an Orca preamble with a Task ID and Dispatch ID (`WORKER-CONTRACT.md:11` via `accuracy-check.md` row 6) | A person who pastes a preamble into a session, or a transcript that quotes one later. Mitigated by reading only the first user entry and requiring I4. | Preamble text format change, compacted or truncated transcript, unreadable file. The exact preamble wording is UNVERIFIED here, so the regex must be copied from a live dispatch before implementation. | Allow if the file is unreadable, the first entry cannot be parsed, or ids are absent. Bounded read: first 64 KiB and last 256 KiB only. |
| I4 | `orca orchestration dispatch-show --task <id> --from <handle> --json` (verb and flags seen in `codebase-context.md`) returns `status` live (`dispatched`), `assignee_handle` equal to `ORCA_TERMINAL_HANDLE`, `completed_at` and `capability_revoked_at` null | Stale row if Orca lags. | Orca CLI error, timeout or a changed JSON shape. | Allow on any non-zero exit, timeout (wrap in `timeout 3`), bad JSON or missing field. |

Combination: I1 AND I2 AND I3 AND I4. I3 supplies the ids, I4 turns a text claim into an Orca-held fact keyed by the terminal handle, so a pasted preamble fails I4. The launch-level bound record (`sessions/<sid>`, `launch-level-guard.sh:335`) is NOT used: it covers only claim-script launches, level-none workers get no marker, and a bound record means "restricted by launch level" (brief evidence 3). It is not read and not written. Coordinator and person sessions never carry a dispatch preamble, so I3 fails and they are no-ops. If the 949 nonce design merges, a bound record could be added as an extra positive hint only, never as a requirement.

## Delivery state (worker_done sent, pending ask, timed-out ask)

Evaluated only after identity passes. Any "yes" allows.

| Signal | Meaning | False positive (says settled or asking, is not) | False negative | On doubt |
|---|---|---|---|---|
| D1 dispatch-show from I4: `status` not `dispatched`, or `completed_at` set | `worker_done` accepted. Authoritative. | Orca marks completion on another event. | Lag between send and row update. | I4 is re-read once; if it says live, fall to D2. |
| D2 transcript tail (last 256 KiB): a `worker_done` command in a Bash tool call | Sent, acceptance unknown. | A quoted or failed send (a `worker_done` string in prose or an error) lets the worker stop early. That is the safe direction. | Tool-call encoding differs (UNVERIFIED). | Allow if the match is a tool call and not an error result; otherwise treat as unknown and continue to D3. |
| D3 transcript tail: the last `ask` tool call has no result yet, or its result text says the wait timed out and a message ID is present, with no later resume of that ID | Pending or timed-out ask (coordinator evidence 1). | An ask whose reply already arrived but whose transcript marker is old. | Result wording unknown (UNVERIFIED). | Open ask: allow, silent. Timed-out, unresumed: block once with a different reason ("resume ask `<id>`", see next section). Unparseable ask text: allow. |

Orca keeps asks as open `question` rows (`WORKER-CONTRACT.md:130`, S5), but no seen verb lets a worker list them without `check`, so D3 uses the transcript (UNVERIFIED that a safe verb is absent).

## Exceptions and allow-list

All below return allow (exit 0, no output), each logged with its reason:
- **S6 handoff** (`WORKER-CONTRACT.md:70`, `:131`): allow when the last user entry in the transcript contains a handoff request ("handoff file") or a `handoff/<n>-<command>.md` file (WC-15, `:71`) under the report directory is newer than the last user entry. The report directory comes from the brief's `Report directory` line (name seen at `:65`; exact format UNVERIFIED). Both checks are weak; either true allows (false positive = missed block, safe).
- **consumer_fenced**: allow if `capability_revoked_at` is set (I4 fails), or the transcript tail has a `consumer_fenced` check result. The hook never calls `check` (it consumes mail, brief Known Context).
- **Settled**: D1/D2. **Pending ask**: D3 open. **Subagent stop**: I1. **Coordinator and person sessions**: I3 fails. **`stop_hook_active=true`**: allow immediately, before any other work (`accuracy-check.md` rows 16-17).
- **Ask-timeout resume**: see below; at most one block, then silent.

## Block message and loop/spam control

Mechanism: exit 0 with JSON `{"decision":"block","reason":...}` (`accuracy-check.md` row 17). Reason text, at most 3 lines, with no ids that could be wrong:
- Default: "Your Orca task is still open: no worker_done was sent and no ask is pending. Continue the Command: chain, or send worker_done per WC-5. If your coordinator asked for a handoff, write the handoff file first."
- Timed-out ask: "Your ask timed out and is not resumed. Resume the same message ID with the preamble's ask command. Do not create a new ask."

Control:
1. `stop_hook_active=true` allows (checked first).
2. Persisted counter `~/.claude/state/worker-stop-guard/<session_id>.count` (NEW path; the session id is validated with the same pattern as `ll_valid_sid`, `launch-level-guard.sh:33`). At most 2 blocks per session (NEW constant); the third attempt allows and logs `cap`. One block per stop chain follows from rule 1.
3. Counter write failure means allow, not block. Counter increments only when a block is actually emitted in enforce mode.
4. No sends, no heartbeats, no nudges from the hook; cap 8 of Claude Code is never approached.

## Log-only rollout and kill switch

Modes (NEW): `off`, `log`, `enforce`. Default `log`: the hook computes the full decision, appends one JSON line to `~/.claude/state/worker-stop-guard/log.jsonl` (NEW: time, session id, decision, reason code, each signal I1-I4/D1-D3 as yes/no/unknown, Orca call duration) and exits 0 with no output.

Resolution order: env `SUPERCLAUDE_WORKER_STOP_GUARD` (NEW) if set, else the file `~/.claude/state/worker-stop-guard/mode` (NEW), else `log`. A file named `disabled` in that directory forces `off`. The env var is read from the hook process environment, so it affects only sessions started with it; the file is the global switch. Only the owner or a person flips the file. A worker session must not (WC-9 forbids outward action; editing local state is not named, so treat it as forbidden by this spec). Promotion to enforce needs the log to show, over a window the owner sets, zero would-block lines on person, coordinator or settled sessions, and a live Orca check: one dispatched test worker that stops early is flagged, and one that ends via `worker_done` or `ask` is not (`codebase-context.md` gap: no live Stop run yet).

## Installer, hooks.json and tests changes (file by file)

- `src/superclaude/hooks/scripts/worker-stop-guard.sh` (NEW): bash, `set -u -o pipefail`, `umask 077`, all failure paths exit 0, never exit 1 or 2 (house style, `install_hooks.py:82-88`). No jq means allow. Uses `timeout 3` around the Orca call.
- `src/superclaude/hooks/hooks.json`: add `"Stop"` with one entry, command `~/.claude/hooks/worker-stop-guard.sh`, timeout 6 (Orca's user hook has 10, `codebase-context.md`; Stop hooks run in parallel, so ours must not depend on it). Leave `SubagentStop` (`hooks.json:179`) and all other entries untouched.
- `src/superclaude/cli/install_hooks.py`: add `"worker-stop-guard.sh"` to `_SCRIPTS` with a comment (list at `:99`, entries `:82-98`). The merge already iterates every event generically (`:386`), so no merge code changes; do not edit `launch-level-guard.sh`.
- `tests/cli/test_install_hooks.py`: add `test_real_hooks_json_registers_worker_stop_guard` (same shape as `:830` tests) and a coexistence test: seed target `Stop` with the Orca-style command, install twice, assert both present and one framework entry. Existing `test_case_3` (`:188-217`) already preserves a user `Stop` hook and is the template.
- `tests/cli/test_verify_sync_hooks.py`: extend for the new script (packaged, listed, mirrored; exact assertions UNVERIFIED, not read).
- New hook tests (NEW file, e.g. `tests/hooks/test_worker_stop_guard.py`), table-driven with a fake `orca` on PATH and fixture transcripts: each row of the identity and delivery tables, each exception, loop cap, kill switch, missing jq, Orca timeout.
- `make sync-dev` then `make verify-sync` after editing `src/`.

## Risks and what could break existing agent flows

- Orca preamble drift silently disables identity (safe, but the guard looks healthy). Mitigation: log `i3=unknown` rate and alert in review of the log.
- A real worker legitimately ending a turn in a case not listed (a blocked gate reported through `worker_done failed` is covered by D1/D2; a person typing into a worker session mid-run is not). Mitigation: log mode first, cap of 2.
- Latency: one Orca call per stop of a candidate worker only (I1-I3 are local and cheap), 3 s bound.
- Transcript reads are size-bounded; a huge last entry could hide the `worker_done`, giving a false block. D1 is the backstop.
- Injecting a block reason into a subagent-heavy command run: avoided by I1.
- The Orca Stop hook is untouched; no ordering dependence.

## Acceptance-criteria mapping

- Blocked once with short reason: identity table + delivery table + block message + cap.
- Person, subagent, settled, fenced, handoff, pending-ask allowed: exceptions section and I1/I3/D1-D3.
- `stop_hook_active` allows, at most one block per chain, persisted counter: loop control rules 1-3.
- Additive, idempotent, coexists with Orca Stop: installer section and tests.
- Rollout and kill switch with live verification: log-only section.

## Open questions for the owner

1. Is one block on a timed-out unresumed ask acceptable, or must that case stay fully silent (then it is left to the coordinator's idle sweep, S3 `:128`)?
2. Does the owner accept a transcript parse (I3, D2, D3) as v1, or should a contract edit (worker writes a marker file after `worker_done` and before `ask`) come first?
3. Who flips the mode file, and what log window and would-block threshold promote log to enforce?
4. Is a cap of 2 blocks per session right?
5. Should the bound launch-level record be an added positive hint when issue 949 merges, given it implies launch-level restrictions?
