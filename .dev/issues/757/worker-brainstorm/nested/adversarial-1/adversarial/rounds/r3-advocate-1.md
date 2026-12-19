# Round 3: advocate for Variant 1 (opus:architect), final arguments

Sources re-read: `WORKER-CONTRACT.md:96-140,284-292` (cited `WC:`), memory `coordinator-never-stop-polling.md` (`mem:`), `issue-body.md:24-35` (`issue:`).

## The 8 HIGH items

**INV-001 (rebind leaves state failed closed).** (a) Real. A rebind is expected (`mem:15`, "A re-run of `run-use`"). (b) A Run in `current-run` that differs from the state's `run` is a **re-baseline**, not a refusal. The watcher records a silent baseline with `outcome=rebased` and wakes only if decisions are already waiting (same rule as the first tick). It drops any pending event for the old Run and logs it; it never retargets one. Fail-closed stays for a wrong root, a symlink, a wrong version or an oversize file. Test: two ticks around a Run switch give `rebased`, then `unchanged`, with 0 sends when nothing waits. Residual: a non-decision change made during the rebind gap is folded into the new baseline. The coordinator's own pass at bind covers it.

**INV-008 (live wait omits `status`).** (a) Real. `WC:102` lists `status`. `mem:15` runs `--types worker_done,escalation,question`. (b) WC-16 adds this: "the watcher's wake is a `status`; the coordinator's wait must be the one at line 102, or a wait whose `--types` includes `status`." The memory command is outside the repo, so correcting it is an **owner decision**, flagged in the PR body. Residual: until the owner edits `mem:15`, a wake can wait up to an hour.

**INV-011 (fresh but failing watcher).** (a) Real. I proposed the outcome check in R2 and it was lost. (b) Healthy means all of: the state's `run` equals the current Run, the last tick is at most 15 minutes old, and its outcome is `unchanged`, `woke` or `rebased`. The outcomes `send_failed`, `no_run` and `orca_down` are unhealthy. `coord-watch status --run <id>` exits 0 when healthy and 1 otherwise, so the model reads one exit code. Test: three failing sends make `status` exit 1. Residual: the real detection bound is 15 to 20 minutes (INV-016).

**INV-014 (the 5-minute cap swallows a wake).** (a) Real. `WC:111` and `WC:290` cap the pass, and `WC:105` acks after the notes line. (b) Add this to WC-16: "A `[coord-watch]` wake that arrives inside the 5-minute cap is deferred, not dropped. Its notes line records `deferred <event_id>`. The first pass the cap allows runs `/sc:sweep` before anything else. A timeout with a deferred event is not empty." The contract text test pins "deferred, not dropped". Residual: a delay of up to 5 minutes.

**INV-027 (the in-session CronCreate prompt keeps firing).** (a) Real. `mem:15` orders that prompt, and it is outside the repo. (b) This is an **owner decision**. The PR body states that the watcher replaces the prompt's sweep-and-report part. The owner retires that part, or narrows the prompt to the duties the watcher cannot do: ListAgents, PR checks, and renewing `notify_when_idle`, which are model tools. Criterion 1 (`issue:26`) is checked only after the owner acts, and that check is an explicit item in the PR test plan. Residual: a narrowed prompt still spends a turn every 10 minutes, but prints nothing when nothing has changed.

**INV-028 (a timeout still costs a turn).** (a) Real as cost, wrong as a criterion breach. Out of Scope keeps the in-session re-arm (`issue:34`, `WC:290`). The "tick" in criterion 1 is the scheduled check (`issue:26`). (b) Out of scope. A healthy empty timeout runs a `status` exit-code check and the re-arm, and prints nothing. The 3600000 ms wait remains a follow-up that must state a detection bound. Residual: about 12 small turns an hour.

**INV-029 (heartbeats and "The sweep." cost turns).** (a) Real. (b) Out of scope. `heartbeat` is part of the contract wait (`WC:102`). The liveness rules depend on it (`WC:109`, S0-S11 at `WC:117-130`). "The sweep." is liveness supervision, and the consensus keeps it unchanged. This change only guarantees that these turns print nothing. Moving liveness reads into the watcher is a separate follow-up for the owner to decide. Residual: one turn per heartbeat batch and per capped sweep.

**INV-030 (a first-time decision can be missed).** (a) Real, as the sum of INV-001, 008, 011 and 014. (b) The four fixes above. The contract text test also pins their phrases: "re-baseline", "includes `status`", "unhealthy", "deferred, not dropped". The D-2 gate adds one live check: a `[coord-watch]` wake sent to a live coordinator ends with a notes line that shows `/sc:sweep` ran. Residual: that the model follows the contract text is not mechanically enforced. The live check samples it once.

## MEDIUM items that must be resolved in this change

- **INV-005:** add the verb `coord-watch set-run <id>`. It validates the id with `RUN_ID_RE`, creates the folder with mode 0700 and writes the file temp-then-rename. The coordinator calls it, so the watcher's code is the only writer.
- **INV-010:** when `orca_available` is false, the tick does not diff, keeps the baseline and decision keys, and records `orca_down` (unhealthy).
- **INV-013:** a state file that fails closed is renamed to `state.bad-<ts>` (its own file), and the tick re-baselines with `outcome=reset`, which counts as unhealthy for one tick. Nothing manual.
- **INV-023:** the wake body names only the row id, the class change and the waiting kind. It never quotes contract question, reason or report values.
- **INV-004:** a tick with a pending event still collects. A new difference is merged into the pending event under the same event id, so one send covers both.
