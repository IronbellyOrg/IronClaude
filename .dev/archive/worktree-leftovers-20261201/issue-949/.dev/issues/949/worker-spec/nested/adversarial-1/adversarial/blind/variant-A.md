# Issue 949: one coordinator owns governed claim work (variant 1, architect)

## 1. Design stance

Today `none` has the coordinator adopt and run `worker-start` (`WORKER-CONTRACT.md:316`), while `worktree` and `full` have the claim agent launch an owning agent (`orca_worktree.py:1826`-`1829`, `WORKER-CONTRACT.md:314`). This variant joins them: **every governed level is adopted through the `none` coordinator path, with the level as a parameter**. The new parts are a versioned handoff document, a role field on the launch step, one brief row and one coordinator verb, so a later level or setup check is a new field or row, not a new code path.

## 2. Scope and non-goals

### In scope
- Watcher claims at `--pipeline worktree` and `--pipeline full` (without `--submit`).
- Changes to who owns the issue worktree, the handoff document, cleanup of the earlier agents, and how enforcement binds to the coordinator-created agent.

### Non-goals
- `--pipeline none`: unchanged (`refs/claim.md:99`, `:101`).
- `full --submit`: keeps today's Wave 8 launch unchanged. A supervised worker may not push or open a PR under the owner rules, and the brief says to preserve this path.
- The watcher's own launch of the claim agent (`launch.py:145`-`166`) and `PROMPT_PATTERN` (`launch.py:33`-`37`) stay as they are.
- No new launch-level word in the guard. Ship-gate status (`GOVERNED_LEVELS_ALLOWED`, `launch.py:49`) is unchanged.

## 3. Roles

| Role | Started by | Location | Scope | Enforcement |
|---|---|---|---|---|
| Watcher | cron | none | builds and launches the claim prompt | none |
| Claim agent | watcher | Coordinator worktree | Waves 0 to 7, then Wave 8 with role `setup` | person-style session (outside WC-13) |
| Initial agent | claim agent (`launch --role setup`) | `issue-<N>` | setup and pre-flight only; writes the handoff | its own nonce, level `worktree` |
| Coordinator | person or script | Coordinator worktree | adopts the issue, retires earlier agents, starts the worker | not governed |
| Work agent | coordinator (`worker-start`) | `issue-<N>` | runs the stage chain from `launch-prompt.md` | a fresh nonce at the claim level |

## 4. End-to-end sequence

1. **Watcher**: launches `/sc:issue --claim <N> --pipeline <worktree|full> --stage <s>` in the Coordinator worktree (`launch.py:140`, `:153`-`166`).
2. **Claim agent**: Waves 0 to 6 unchanged. Wave 7 creates or reuses `issue-<N>` and closes the plain first tab (`orca_worktree.py:636`, `:748`).
3. **Claim agent**: Wave 8 runs `orca_worktree.py launch --role setup`. That runs the IR-4 preflight and the L2 install, publishes nonce A at level `worktree`, and launches the initial agent with the `setup` block of `launch-prompt.md`. Before the agent starts, it writes `handoff.json` with `state: "requested"`.
4. **Claim agent**: prints its final output and ends its turn. It launches nothing else.
5. **Initial agent**: runs the setup checks listed under FR-4 from inside the worktree. It then sets `handoff.json` to `state: "ready"` (or `"failed"` with reasons) and ends its turn. It runs no stage command.
6. **Coordinator**, on its next wake: finds `handoff.json` through the `/sc:sweep` report, which already locates `stage.md` and `result.md` (`WORKER-CONTRACT.md:322`). It reads `claim-status`, then runs `adopt-create` (`WORKER-CONTRACT.md:315`).
7. **Coordinator**: runs `issue-pipeline retire --issue <N> --handoff <path>`. The verb closes the initial agent's terminal and the claim agent's terminal and releases the initial agent's session record.
8. **Coordinator**: runs `orca_worktree.py pending --level <worktree|full>`, which returns nonce B (`orca_worktree.py:1558`-`1566`). It builds the brief with `brief.build(N, stage, level=L, nonce=B)`, then runs `worker-start --worktree path:<wt> --agent claude --spec <brief>` and marks the adoption row `started`.
9. **Work agent**: reads `launch-prompt.md` (the level and stage blocks are unchanged), writes `stage.md`, `result.md` and `continue.md`, and sends `worker_done`. The coordinator's existing Stage progress, Completion and Continuation duties apply unchanged (`WORKER-CONTRACT.md:319`-`324`).

## 5. Notification channel and handoff document

**Channel:** a durable file, not a message. The claim agent sends nothing over Orca. The coordinator discovers `handoff.json` at a wake, exactly as it discovers `stage.md` today. If the coordinator is down, the file waits. This keeps the rule "nothing starts while the coordinator is down" (`WORKER-CONTRACT.md:311`).

**Document:** `<wt>/.dev/issues/<N>/handoff.json`. The claim agent mirrors it to `<D>/worktree.json` under the key `handoff`. Fields:

- `schema`: `"sc-handoff/v1"` (the reader refuses unknown versions)
- `issue`, `repo`, `level` (`worktree` or `full`), `stage`
- `state`: `requested`, then `ready` or `failed`, then `adopted` or `retired`
- `worktree`: absolute path; `branch`
- `claim_agent`: `{"operation_id": <from the watcher store>, "terminal": <handle or null>}`
- `initial_agent`: `{"terminal": <the handle cmd_launch found>, "inode": <the pending record's inode>, "launched_at": ...}`
- `checks`: list of `{"id", "ok", "detail"}` (L1 guard, L2 state, ccsession, origin, base freshness)
- `written_by`, `updated_at`

The coordinator writes only the `adopted` and `retired` states. The schema lives in one module, `issue_pipeline/handoff.py`, which provides `read`, `validate` and `transition`. Writes go through a temporary file and an atomic replace, the same pattern `publish_pending` uses (`orca_worktree.py:1546`-`1551`).

## 6. Closing and cleanup

- **Initial agent**: retired by the coordinator through `retire`. The verb runs `orca terminal close --terminal <initial_agent.terminal>`. It then removes `sessions/<id>` and `sessions/<id>.ok`, chosen by matching the recorded inode, using the existing `release` module behind `release-worker` (`cli.py:202`-`233`).
- **Claim agent**: retired in the same call. When `claim_agent.terminal` is null, `retire` resolves the handle from the `operation_id`. If that fails, it reports `W-CLAIM-TAB-LEFT`, which a person fixes by closing the tab. That is never a failure, because the claim agent holds no governed work.
- `retire` closes only handles recorded in `handoff.json` and never touches any other terminal. It is idempotent: a second run on `state: "retired"` prints `already_retired`.

## 7. Enforcement binding

- Every agent gets its own single-use nonce. Nonce A (`--role setup`) binds the initial agent. Nonce B, from `pending` and placed in the brief's `[sc-launch:v1:<nonce>]` marker line (`brief.py:74`-`80`), binds the work agent at the claim level.
- The IR-4 preflight and the L2 install stay in `cmd_launch`, run once for the worktree. They are not repeated for nonce B, because the L2 hook belongs to the worktree, not to a session.
- `retire` must finish before `pending` runs, so at most one live nonce-bound agent exists in `issue-<N>` at any time.

## 8. Failure and retry

- **Re-run of the claim**: the existing `already_launched` guard (`orca_worktree.py:1757`-`1770`) also covers `--role setup`. A `handoff` entry in any state other than `failed` returns `already_launched`, and nothing is launched again.
- **Initial agent launch fails**: today's path applies. The pending record is unlinked (`orca_worktree.py:1832`), no handoff entry is written, and re-running the claim is safe.
- **Initial agent reports `failed`**: the coordinator retires it, starts nothing, and escalates to the person with the failing `checks`.
- **Coordinator down after `ready`**: an idle initial agent is left with no active work. The next wake resumes at step 6.
- **Coordinator stops between `adopt-create` and `worker-start`**: the existing `reserved`/`uncertain` row rules apply (`WORKER-CONTRACT.md:315`). The coordinator never starts again by itself.
- **Re-armed Implement** (`refs/claim.md:139`): unchanged. `continue.md` reaches the coordinator-owned work agent.

## 9. Functional requirements

- **FR-1** For `worktree` and `full` without `--submit`, Wave 8 calls `launch --role setup`. `full --submit` calls `launch` with role `work`, as today.
- **FR-2** `cmd_launch` accepts `--role {setup,work}` (default `work`). With `setup`, it renders the `setup` block and always publishes the nonce at level `worktree`.
- **FR-3** `cmd_launch --role setup` writes `handoff.json` with `state: "requested"` before `orca agent launch`, and records the initial agent's handle and inode after it.
- **FR-4** The `setup` block allows only these actions: read files, check the L1 guard's effect, check the L2 state, check `origin`, check base freshness, write `handoff.json`, end the turn. It names no stage command.
- **FR-5** `brief.build` accepts `level` in {`none`, `worktree`, `full`}. For `worktree` and `full`, it emits a `launch` row ("Read .dev/issues/{N}/launch-prompt.md and follow it.") and accepts stage `implement`, and requires `nonce`. Level `none` output is byte-identical to today's.
- **FR-6** The new verb `superclaude issue-pipeline retire` closes the recorded terminals, releases the initial agent's session record, sets `state: "retired"`, and prints one closed word.
- **FR-7** The coordinator runs `worker-start` for a governed level only when `handoff.state == "retired"` and the adoption row is `created`.
- **FR-8** `handoff.py` refuses an unknown `schema`, an unknown `state`, or a backward state move.
- **FR-9** `WORKER-CONTRACT.md` Issue pipeline duties covers all levels on one adoption path, except `full --submit`.

## 10. Acceptance criteria

- **AC-1** After a `worktree` claim with every external effect stubbed, `orca worktree ps` shows exactly one agent in `issue-<N>`, started by `worker-start`.
- **AC-2** `pending/` holds no record for nonce A after `retire`, and the work agent's brief carries nonce B, which differs from A.
- **AC-3** Running the claim twice produces one `orca agent launch` call in total.
- **AC-4** `brief.build(N, "plan")` output is byte-identical to before the change.
- **AC-5** With `handoff.state == "failed"`, no `worker-start` and no `pending` call is made.
- **AC-6** `full --submit` makes the same argv calls as before (snapshot test).

## 11. Files to change

- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (`cmd_launch`, `build_parser`)
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (new `setup` block)
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (Wave 8, the coordinator handoff paragraph)
- `src/superclaude/cli/issue_pipeline/brief.py`, `templates/worker-brief.txt`
- New `src/superclaude/cli/issue_pipeline/handoff.py`; `cli.py` (the `retire` verb)
- `src/superclaude/core/WORKER-CONTRACT.md` (Issue pipeline duties); then `make sync-dev`

## 12. Tests to add

- `tests/skills/test_issue_orca_worktree.py`: the role argument, `handoff.json` writes, `already_launched` for role `setup`, unlink on failure, nonce level `worktree`.
- `tests/issue_pipeline/test_brief.py`: the `launch` row, `implement` allowed only at governed levels, nonce required, level `none` unchanged.
- `tests/issue_pipeline/test_handoff.py` and `test_retire.py`: state machine, idempotence, closing only recorded handles.
- `tests/issue_watch/test_launch.py` and `test_cycle.py`: a regression showing the watcher's argv is unchanged.

## 13. Open risks

- **R-1** Automating the session-record release in `retire` replaces a step that is a person's action today (`refs/claim.md:130`). This needs an owner decision.
- **R-2** The claim agent's own terminal handle is not known today. Resolving it from the operation id is unverified.
- **R-3** The setup scope rests on the prompt plus level `worktree`. A dedicated `setup` guard word would be stronger but is out of scope.
- **R-4** The work agent is now a supervised worker. Whether the `result` block of `launch-prompt.md` is compatible with `worker_done` needs checking.
- **R-5** Governed agents started by `worker-start` are not covered by the OB-H1 observations taken so far.
