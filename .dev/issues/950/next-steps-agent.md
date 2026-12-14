# Issue 950: next steps (agent plan, 2026-12-08)

Branch ironbelly/issue-950-wp, base origin/integration. Status: plan only, nothing changed yet.

## What is open today (checked on disk, not taken from the closeout list)

| Criterion | Today | Evidence |
|---|---|---|
| 1 Active worker ending improperly is blocked | NOT BUILT. The hook never prints a block and the tests assert that. | `src/superclaude/hooks/scripts/worker-stop-guard.sh:2-9`; `tests/hooks/test_worker_stop_guard.py::test_enforce_mode_never_blocks` |
| 2 Non-workers, subagents, settled, uncertain are not blocked | DONE by never blocking anyone. Identity (open dispatch in `orca orchestration worker-list` for this terminal) and the filters exist and are tested. Fenced and S6 handoff are not detected. | script lines 125-126, 194-232; `tests/hooks/test_worker_stop_guard_identity.py` |
| 3 No loop or spam | PARTLY. `stop_hook_active` is honored. There is no per-dispatch cap or event key because nothing is ever sent. | script line 125 |
| 4 Fail open on crash, timeout, missing CLI, unreadable state | DONE and tested (exit trap, 4 s deadline, tool missing, bad JSON, no jq). Must be re-run once blocking exists. | script lines 26-32, 146-232; identity tests |
| 5 Log-only then enforce, tested kill switch | PARTLY. Modes `off`/`log`/`enforce`, file `off` beats env, tested. No enforce behavior and no live matrix. The hook is not installed on this host (`~/.claude/hooks/worker-stop-guard.sh` absent, `~/.claude/state/worker-stop/` absent), so there is no log data yet. | tests `test_mode_resolution*`; shell check 2026-12-08 |

## Owner decision first (nothing below starts without it)

On 2026-12-03 the owner deferred blocking and the enforce flip ("enforcement is decided later from the log data"). There is no log data on this host. So building the block path is a decision for the owner, not an assumption for me.

DECISION NEEDED: build the block path now, shipped dormant (it can only fire when the owner sets mode `enforce`; default stays `log`), or leave criteria 1, 3 and 5 open until log data exists. Recommendation: build it dormant. It costs little, is fully testable offline, and the owner keeps the flip.

## Steps (if the owner says build it dormant)

1. **Live read-only probe (approved class of run).** In one disposable supervised worker with the hook installed in log mode, record: (a) does `worker-list` `dispatchStatus` leave `dispatched` right after `worker_done`; (b) what a fenced worker's row shows; (c) `orca_exit` from the hook shell. Show: three lines added to `tests/hooks/fixtures/worker_stop/README.md` with dates and the raw field values. Needs the coordinator to install the hook for the probe (user-level `~/.claude`); I will not do that myself.
2. **Block emitter, enforce mode only.** In `worker-stop-guard.sh`: when identity is `yes`, mode is `enforce`, and no allow rule matched, print exactly one `{"decision":"block","reason":"..."}` line. Reason is a fixed template (task still open: continue the chain, or `worker_done`, or `ask`; if `worker_done` was already sent, reply in one line and stop). No transcript text, no ids from free text. Log mode records `decision: would-block` and prints nothing. Show: new tests in `tests/hooks/test_worker_stop_guard.py` for block, would-block, and "stdout empty in log and off".
3. **Cap and no-spam.** At most 2 blocks per dispatch id, reserved before printing with an atomic create of `~/.claude/state/worker-stop/blocks/<dispatch_id>.<n>` (no lock, no rename). Failure to reserve means allow. A new dispatch id gets a fresh cap. Show: tests for cap of 2, fresh dispatch, reserve failure allows, `stop_hook_active` true allows, repeated Stop prints at most 2 lines.
4. **Allow rules that need no transcript.** Settled = row not open (already done by identity). Fenced = `dispatch-show --task <id> --from <handle> --json` shows `capability_revoked_at` set or a changed generation (one extra bounded call, only in enforce, only after identity yes). S6 handoff = a `handoff/*.md` file under the dispatch report dir newer than the last block, found by `stat` only. If step 1 shows these cannot be seen, fall back to: do not enable these rows, say so in the README, and keep the cap of 2 as the bound (DECISION NEEDED to the owner at that point). Show: one test per rule, plus Orca error, timeout and missing CLI each allowing in enforce mode.
5. **Kill switch and rollout, tested in enforce.** Re-run the existing mode tests with the block path live: file `off` beats env `enforce`; mode `off` makes no Orca call and prints nothing; invalid value means `log`. Add the rollout text (log, then owner window, then owner flip) to `src/superclaude/core/WORKER-CONTRACT.md` near S13 or to the hook header, one short paragraph. Show: the tests above, and `make verify-sync`.
6. **Gate and PR.** `uv run pytest tests/hooks tests/cli -q`, `make lint`, `make sync-dev`, `make verify-sync`; stage `.dev/tasks` and nothing under `.claude/`. Open with `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base integration. Report the number to COORD-IronClaude.

## Not in this plan

The enforce flip itself, the live enforce matrix (P2/P3), the StopFailure retry hook, the cap_reached row writer, transcript identity. The flip and matrix need the log window the owner sets; the issue stays open for them and I will say so in the PR body.

## Size note

Steps 2 to 5 are four tasks. The assignment says to use `/sc:workflow` and `/sc:reflect` above three tasks. I will run them on this file after the owner decision and the coordinator's go, instead of before, so the heavy plan is not built for work the owner may defer again.
