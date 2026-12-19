# Requirements Specification: Issue 949, single coordinator ownership at levels worktree and full (analyzer variant)

## 1. Root cause

### 1.1 Why a second owner exists

The second owner exists because Wave 8 of the claim is split by level, not by actor. `refs/claim.md:104-105` says Wave 8 runs "only when `--pipeline` is not `none`". The session that runs it is whichever session ran the claim. That session is the claim agent, which the watcher started (`cycle.py:1295` builds the prompt; `launch.py:145-166` runs `orca agent launch --worktree path:<Coordinator worktree> --surface terminal`). `cmd_launch` (`orca_worktree.py:1739-1883`) then runs `orca agent launch` into the issue worktree, with a nonce record and an `already_launched` guard. The new agent runs the stage chain.

The assumption behind this is written in `WORKER-CONTRACT.md:314`: "the coordinator starts no worker" for worktree and full, because the claim "launches its own agent". At level `none` the same contract has the coordinator run the script's `worktree` step and then `worker-start` (`WORKER-CONTRACT.md:316`). So the repo already has one coordinator-owned path and one claim-owned path, split only by this assumption.

### 1.2 What the issue gets wrong

- The watcher does not alert the coordinator and no claim worker is spawned by it. The watcher itself launches the claim agent in the Coordinator worktree. No coordinator message is sent anywhere in `launch.py:121-166`.
- The Pipeline value is not always `none`. `build_claim_prompt` maps `None`, `Worktree`, `Full` and `Full Submit` to the `--pipeline` argument (`launch.py:135-142`).
- The issue's "restricted initial agent" is a third agent, but the problem is that two owners exist. Adding a third makes the count worse before cleanup.

## 2. Decision: no initial agent

The restricted initial agent is not needed. Everything it would do is already done without an agent:

- Setup is Wave 7 (`cmd_worktree`, `orca_worktree.py:636`): create or reuse `issue-<N>`, copy the issue folder, close the plain first tab. It runs with no agent by design (`claim.md:109`).
- Pre-flight is the IR-4 preflight, the L2 hook install and the stale-prompt check, all inside `cmd_launch` before any agent starts (`orca_worktree.py:1771-1807`). They need no agent session either.
- The handoff document is `next-steps.md` and `issue-summary.md` (already copied into the worktree) plus the rendered `launch-prompt.md`.

So the smaller design is: the claim agent stops after Wave 7, and the coordinator runs the existing `launch` subcommand itself. Exactly one agent is created in the worktree, by the coordinator. Ownership follows the creator, as the project rule says ("the eligible session that creates a worktree owns its agent(s)"). This also removes the need to close an initial agent, because none exists.

Rejected alternative: coordinator `worker-start` with a brief. It would Run-bind the agent (the earlier W-01 finding), but `brief.py` has no level slot and its rows stop before `/sc:implement` (`brief.py:1-10`). The nonce parameter exists (`brief.py:52,74`), but a worktree or full agent needs the launch prompt, `already_launched` guard, preflight and L2 hook that only `cmd_launch` provides. This is a larger change and it re-opens ship-gate observations. Run-binding is left as follow-up.

## 3. Functional requirements

- FR-1. For `--pipeline worktree` and `full` (including `full --submit`), the claim runs Waves 0 to 7 and ends after Wave 7. It never runs Wave 8 or `orca agent launch`. Level `none` stays unchanged.
- FR-2. After Wave 7 reports `created` or `reused`, the claim agent writes `<D>/handoff.md` (and the copy in the worktree) with fixed lines: `level:` (`worktree`, `full` or `full-submit`), `stage:`, `worktree:` (printed path), `status: ready-to-launch`. No issue text enters the file.
- FR-3. The coordinator treats a claimed issue at these levels as owned by it. It adopts through the existing `adopt-create` row (`WORKER-CONTRACT.md:315`) before acting, then runs `orca_worktree.py launch --number <N> --source <D> --level <L> [--submit]` itself and records the result.
- FR-4. `cmd_launch` is unchanged in behaviour: preflight, L2, `publish_pending`, nonce marker, `already_launched` guard and launch record all stay. The only change is who calls it.
- FR-5. A `W-ENFORCEMENT-ABSENT` or `W-LAUNCH-FAILED` result leaves `handoff.md` at `ready-to-launch`; the coordinator reports it to the person and does not hand-start an agent (`claim.md:134` says hand-started agents are ungoverned).
- FR-6. `WORKER-CONTRACT.md:314` and `claim.md` Waves 7/8 and the "Coordinator handoff" paragraph (`claim.md:101`) are rewritten to say the coordinator launches at worktree and full.
- FR-7. A re-armed Implement claim (`already_launched`) still writes `continue.md` into the worktree copy only (`claim.md:139`); now the coordinator does it, since it ran `launch`.
- FR-8. The claim agent ends its own work after FR-2. It never launches, messages workers or closes terminals.

## 4. Notification channel

Chosen: file in the issue folder (`handoff.md`), together with the signals the coordinator already reads.

### Orca message

For: immediate delivery. Against: the claim agent has no known coordinator address (the watcher never gives it one, `launch.py:121-166`); a message to a down coordinator is lost, and the contract says nothing starts while the coordinator is down (`WORKER-CONTRACT.md:311`); WC-16 says sessions are observed, not messaged; delivery receipts are not proof of a read.

### File in the issue folder

For: the coordinator already adopts from `issue-summary.md` and `next-steps.md` in the claim checkout (`WORKER-CONTRACT.md:313`) and reads `stage.md`, `result.md` and `continue.md` by wake (`:322`, `:324`). A file survives a coordinator that is down and is read at the next wake. Against: polling latency of one wake; a stale file must be ignored once `worktree.json` holds a `launch` entry (use that as the truth, not the file).

### Watcher store entry

For: durable, already holds the `claimed` entry. Against: the coordinator treats it read-only (`WORKER-CONTRACT.md:313`); the watcher owns `dispatch.json`, so the claim agent writing it would add a second writer; it would change watcher code and tests for no gain.

If the coordinator never acts: the worktree stays with no agent and no terminal, the same state `claim.md:101` already documents for `none`. A person sees it in `orca worktree ps` with an empty `agents` list.

## 5. Cleanup of earlier agents

With no initial agent only the claim agent exists. It finishes after FR-2. No existing coordinator step closes another session's terminal (seed brief constraint), so this spec adds none as a requirement. Instead:

- FR-9. The claim agent's final output states that it is done and that its terminal can be closed. The coordinator may close an idle claim terminal only when `handoff.md` exists and the sweep report shows that session idle. If the handle cannot be identified, it reports and leaves the terminal. Failure to close never blocks or delays the launch.
- FR-10. The plain first tab in the worktree is already closed by Wave 7 (`orca_worktree.py:603-620`); no change.

## 6. Failure and retry

- Coordinator down: nothing starts, nothing duplicates. On wake it finds `handoff.md` at `ready-to-launch` and no `launch` entry.
- Coordinator stops between `adopt-create` and the launch result: row stays `reserved`; it never launches again by itself and reads `worker-list` and `worktree ps` first, as `claim.md:101` already requires.
- `orca agent launch` fails: `cmd_launch` unlinks the pending record (`orca_worktree.py:1832`). Retry is a person's decision after the warning is read.
- Timeout: the detail text already says an agent may have started (`:1834`); the coordinator must check Orca before any re-run.
- Duplicate protection: `already_launched` from the `worktree.json` entry or the git-dir mirror (`:1753-1770`) is the single guard. A second coordinator wake returns `already_launched` and launches nothing.
- Watcher re-arm: unchanged, since the watcher still starts one claim agent per claim.

## 7. Acceptance criteria

1. After a worktree or full claim, `orca terminal list` for `issue-<N>` shows zero agents until the coordinator launches; after it, exactly one.
2. The claim transcript contains no `orca agent launch` call for these levels (a grep over `claim.md` Wave 8 shows the launch call is under the coordinator duty).
3. `launch` run twice returns `already_launched` the second time and creates no second pending record.
4. Level `none` and `full submit` outputs are byte-identical to today apart from the handoff file and the launch actor.
5. A `W-ENFORCEMENT-ABSENT` result starts no agent and leaves `handoff.md` unchanged.
6. `uv run pytest`, `make lint`, `make verify-sync` pass.

## 8. Files to change

- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (Wave 7 end, Wave 8, coordinator handoff paragraph, final output).
- `src/superclaude/core/WORKER-CONTRACT.md` (issue pipeline duties, section starting line 309; the Status to command and Worktree then worker bullets).
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: no logic change expected; add only the handoff writer if kept in the script rather than the skill text.
- The plugin mirror and `.claude/` copies via `make sync-dev` only.

## 9. Tests

- `tests/skills/test_issue_orca_worktree.py`: launch called by a second process after the claim's worktree step still honours the guard; handoff file content is closed-set.
- `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_cycle.py`: prompt text unchanged (proves the watcher side needs no change).
- A text test that `claim.md` and `WORKER-CONTRACT.md` agree that the coordinator launches at worktree and full.
- `tests/hooks/test_launch_level_observations.py` re-run for the ship-gate coupling.

## 10. Not verifiable statically

- Whether a coordinator-run `orca agent launch` is accepted by the launch-level guard when the launching session differs from the claim session (OB-H1 items 2, 3, 4, 6 to 9 are unobserved per `claim.md:143`).
- Where `launch-prompt.md` is rendered and whether it still matches after the claim ends (`stale_prompt` check at `orca_worktree.py:1771`).
- Whether the coordinator's session is allowed to call `launch` under its own guard settings.
- How the claim terminal handle is identified for closing.
- Orca's behaviour for an agent launched by a supervised orchestrator (not Run-bound; no sweep supervision).
