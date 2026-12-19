# Recommendation for issue #757: a model-free sweep watcher that wakes the coordinator only on change

**Update 2026-11-24 (later): read `risk-tests/results.md` first.** The owner answered the five questions and four risk tests ran (3 runs each) before any build. They change this document: a cron send needs `--from <coordinator handle>`; the health limit becomes 25 minutes and the cadence a stamp-gated 11 minutes; the wake fingerprint drops three more fields; the owner's current wait command misses the wake (measured 3 of 3); and a 3-minute idle wait makes the model re-read its context about 5 to 16 times as often as today, so it does not save tokens. Sections 1 to 5 below are the earlier text and are not edited.

Status (earlier text): the design is complete and debated. It is not ready to build until the owner answers five questions (section 4) and one live test passes. No live Orca call, no commit and no GitHub action was made.

Full design brief: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/merged-requirements.md` (replacement contract text is in its section "Contract wording"). Debate record: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/nested/adversarial-1/adversarial/`.

## 1. The recommended design

**What runs outside the session, and where.**
- A new command, `superclaude coord-watch tick`, run by the system cron daemon every 5 minutes. No model is involved. Cron is running on this host (checked with `pgrep` and `crontab -l`). `CronCreate` is rejected because it is a model-run, session-only scheduler.
- The cron line uses absolute paths, sets `ORCA_CLI_COMMAND` to the shim the issue watcher already uses under cron (`/home/coder/.config/orca/linux-orca-cli-shim/orca`), and runs `flock -n <root>/.dev/sweeps/watch/cron.lock timeout -k 5s 120s superclaude coord-watch tick --root <root>`. The tick takes its own second lock, `state.lock`, on a different file. One shared file would make every tick skip itself.
- The new code is a new package, `src/superclaude/cli/coord_watch/`, next to the sweep package. It imports the sweep's collectors, classifier and JSON builder. It never calls `_publish`, so it writes no report and the sweep package still has exactly one writer and 10 read-only Orca commands (`probes.py:49-60`). A wake is an Orca write, so it cannot live in the sweep package.

**How state is compared and stored.**
- State file: `<root>/.dev/sweeps/watch/state.json`. That folder is gitignored (`.gitignore:256`), so the file never shows up in the sweep's own git reading. Writes go to a temp file, then fsync, then `os.replace`. A state file that is unreadable, has an unknown field, names another root, is a symlink or is over 4 MiB is renamed `state.bad-<time>` and the tick starts a fresh baseline, so nothing needs manual repair.
- The comparison is a hash of the facts that matter: per row its class, waiting kind, rule and policy; Orca and source health; worktree frozen state and packages; and the contract fields (path, worker status, question, reason, command). Left out because they change every tick or on every worker edit: timestamps, ages, evidence text, notes, and the dirty and unpushed flags.
- A first-time outstanding decision is keyed `<row>|<waiting kind>|<rule>`. A key is forgotten only after the row has been out of the waiting class for 2 ticks, so one bad read does not wake twice. A move into or out of "could not determine" wakes only after 2 ticks.
- The first tick records a baseline silently and wakes only if a decision is already waiting.

**How the coordinator is woken.**
- One Orca mailbox message: `orca orchestration send --to run:<id> --type status --subject "[coord-watch] ..." --payload {source, version, run, event_id, ...}`. `status` is already in the coordinator's wait types (`WORKER-CONTRACT.md:102`). The body names only the row, the class change and the waiting kind. It never holds a path, the word "complete" or worker text, because a status that names a report path sets S9 (`WORKER-CONTRACT.md:109`).
- `orca terminal send` and `SendMessage` are rejected: typing needs an idle-prompt judgment cron cannot make (`WORKER-CONTRACT.md:136-138`), and `SendMessage` is a model tool.
- Delivery is at least once. The saved baseline moves only after the send exits 0. A failed send keeps a pending event with a stable `event_id` and retries it first on the next tick. The coordinator skips an `event_id` it already recorded as swept.
- The coordinator tells the watcher which Run to watch with `superclaude coord-watch set-run <id>` right after each bind. A new binding re-baselines the watcher. The Run id is not put in the crontab, because Runs change (#755).

**What changes in the contract (WC-16, `WORKER-CONTRACT.md:290`, and "Liveness supervision").**
- Remove "Phase 1 adds this duty, not a scheduler". Say that the cron-run watcher sends the wake.
- `/sc:sweep` runs only on a `[coord-watch]` wake, on any message other than `heartbeat`, or on a wait timeout while the watcher is unhealthy. A healthy empty timeout and a heartbeat-only wake run nothing and print nothing.
- A wake that arrives inside the 5-minute cap is deferred, not dropped: the run-notes line says `deferred <event_id>` before the ack, and `swept <event_id>` after the pass.
- The watcher is healthy only if its Run matches, its last tick is at most 15 minutes old, its last outcome is `unchanged`, `woke` or `rebased`, and no pending event is older than about 300 seconds. `coord-watch status --run <id>` returns that as exit 0 or 1.
- Line 109 gets a rule, placed before the ack and S9 clauses, that recognizes a valid `[coord-watch]` status and never treats it as an ack, a completion or a stall proof. "The sweep." (line 111) stays in the session unchanged. `docs/designs/orchestrator-mode.md:686` repeats the old sentence and needs the same edit.
- The three phrases pinned at `tests/skills/test_worker_contract.py:171-173` stay.

## 2. Main risks and how each is handled

| Risk | Mitigation |
|---|---|
| The idle coordinator still costs model turns: about 12 silent wait timeouts an hour plus one per heartbeat batch (`WORKER-CONTRACT.md:102,111`) | The PR says so plainly. Out of scope: the issue keeps the in-session re-arm. A 3600000 ms idle wait is a follow-up that must state a failure-detection bound. |
| The owner's recurring 10-minute in-session prompt keeps printing "Nothing has changed". It lives in the owner's memory, outside the repo | Owner decision 3. Without it, acceptance criterion 1 is not met. |
| The owner's own wait command leaves out `status`, so a wake would sit unread up to an hour | Owner decision 2. The contract wait at line 102 already includes `status`. |
| A hand-added crontab line is lost: the crontab blocks say "managed: rewritten on every boot" | Install through the managed (Coder template) path, or as a gated step in the issue-watch dispatcher that does not hold its lock for 120 seconds. Owner decision 1. |
| A watcher that looks fresh but fails every send | The closed health rule above, checked at each timeout. |
| Coordinator rebinds to a new Run and the watcher stays silent | `set-run` writes a new generation, which re-baselines. A Run mismatch without a new generation counts as unhealthy. |
| A wake is swallowed by the 5-minute cap | Deferred, not dropped, with `deferred` and `swept` notes. |
| Orca is down, rows vanish and old decisions wake again later | With Orca down the tick does not compare, keeps the baseline and records `orca_down`. |
| A second writer creeps into the sweep package | Boundary tests: AST scan, the pinned 10-command allowlist, one writing module and one process start in the new package. |

## 3. What I could not verify (UNVERIFIED)

- UNVERIFIED: that `orchestration send --to run:<id>` from cron, with no terminal and no Run binding, is accepted and wakes the coordinator's `check --wait`. Every variant depends on it. The send help only says "a sender in no Run must use run:<id>".
- UNVERIFIED: that `check --wait` returns at once when an unacked delivery is already waiting.
- UNVERIFIED: that `orca-ide`, which the sweep probes call by default, reaches the Orca runtime from cron, or that the shim works for the sweep's read commands. The issue watcher uses the shim from cron; nothing was run through it for this brief.
- UNVERIFIED: that `git` is on the PATH of the line that gets installed, and which socket or authentication environment a headless send needs.
- UNVERIFIED: that the model follows the new contract text (the health check, deferred and swept). A live test samples it once; nothing enforces it.
- UNVERIFIED: that `CronCreate` is session-only with a 30-day expiry (the repo only holds the allowlist string at `orca_worktree.py:890`); the exact text of the current 10-minute prompt; that Orca accepts `--timeout-ms 3600000` (seen only in the owner's memory).
- UNVERIFIED: the 4 MiB limit, the 300 s pending age and the 120 s outer timeout are starting values. The names `coord-watch`, `set-run` and `watch/` are proposals.
- Not settled by the debate: whether a change that is only "quiet" moves the baseline (INV-003), and one Run per watcher when a coordinator owns several (INV-021).
- Protocol notes: the brainstorm skill file gives 350K tokens per proposal for a deep run and its agent-spec reference gives 35K. The skill file's figure would refuse every deep run, so I used the reference's. Also, the reference writes agent instructions in single quotes while the adversarial skill says double quotes. I treated single quotes as quoted.

## 4. Open owner decisions (none was decided here)

1. Install path: the managed crontab template, or a gated step in the issue-watch dispatcher.
2. Replace the owner's wait command in memory with the line-102 wait.
3. Retire the in-session recurring prompt, or narrow it to `ListAgents`, the PR check and `notify_when_idle`. Only retiring it meets criterion 1 as written.
4. Accept the idle cost above, or order the follow-up that moves liveness reads outside the session.
5. Authorize one live headless send from cron to a scratch Run, plus the deferred-then-swept check, before any build.

## 5. Best next step: `/sc:workflow @.dev/issues/757/worker-brainstorm/merged-requirements.md`

- The design and the replacement contract text are already chosen, so the remaining work is a multi-file implementation plan with checks, not a dialogue about architecture, which is what `/sc:design` is for.
- The plan should start with the live send test (decision 5) and the install path (decision 1), and hold the contract edit until decisions 2 and 3 are answered.
- Ask the owner the five questions in chat first. The plan can be written before the answers, but it cannot be built.
