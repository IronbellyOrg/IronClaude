# Issue 949: one coordinator owns governed claim work (variant 1, architect)

## 1. Design stance

Today `none` has the coordinator adopt and run `worker-start` (`WORKER-CONTRACT.md:316`), while `worktree` and `full` have the claim agent launch an owning agent (`orca_worktree.py:1826`-`1829`, `WORKER-CONTRACT.md:314`). This variant joins them: **every governed level is adopted through the `none` coordinator path, with the level as a parameter**. The new parts are a versioned handoff document, a role field on the launch step, one brief row and one coordinator verb, so a later level or setup check is a new field or row, not a new code path.

## 2. Scope and non-goals

### In scope
- Watcher claims at `--pipeline worktree` and `full` (without `--submit`): ownership, handoff, cleanup, enforcement binding.

### Non-goals
- `none` is unchanged (`refs/claim.md:99`, `:101`).
- `full --submit` keeps today's Wave 8 launch: a supervised worker may not push or open a PR under the owner rules.
- The watcher's launch (`launch.py:145`-`166`), `PROMPT_PATTERN` (`launch.py:33`-`37`), the guard's level words and `GOVERNED_LEVELS_ALLOWED` (`launch.py:49`) are unchanged.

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
2. **Claim agent**: Waves 0 to 6 unchanged; Wave 7 creates or reuses `issue-<N>` and closes the first tab (`orca_worktree.py:636`, `:748`).
3. **Claim agent**: Wave 8 runs `launch --role setup`: IR-4 preflight, L2 install, `handoff.json` with `state: "requested"`, nonce A at level `worktree`, then the initial agent on the `setup` block of `launch-prompt.md`. It then prints its output and ends its turn.
4. **Initial agent**: runs the FR-4 checks from inside the worktree, sets `state` to `ready` (or `failed` with reasons) and ends its turn. It runs no stage command.
5. **Coordinator**, next wake: finds `handoff.json` through the `/sc:sweep` report, as it finds `stage.md` today (`WORKER-CONTRACT.md:322`); reads `claim-status`; runs `adopt-create` (`:315`).
6. **Coordinator**: runs `issue-pipeline retire --issue <N> --handoff <path>`, which closes both earlier agents and releases the initial agent's session record.
7. **Coordinator**: runs `orca_worktree.py pending --level <L>`, which returns nonce B (`orca_worktree.py:1558`-`1566`); builds `brief.build(N, stage, level=L, nonce=B)`; runs `worker-start --worktree path:<wt> --agent claude --spec <brief>`; marks the row `started`.
8. **Work agent**: follows `launch-prompt.md` (level and stage blocks unchanged), writes `stage.md`, `result.md` and `continue.md`, and sends `worker_done`. The existing Stage progress, Completion and Continuation duties apply (`WORKER-CONTRACT.md:319`-`324`).

## 5. Notification channel and handoff document

**Channel:** a durable file, not an Orca message. The coordinator discovers it at a wake as it discovers `stage.md`; while the coordinator is down the file waits, which keeps "nothing starts while the coordinator is down" (`WORKER-CONTRACT.md:311`).

**Document:** `<wt>/.dev/issues/<N>/handoff.json`. The claim agent mirrors it to `<D>/worktree.json` under the key `handoff`. Fields:

- `schema`: `"sc-handoff/v1"` (the reader refuses unknown versions)
- `issue`, `repo`, `level` (`worktree` or `full`), `stage`
- `state`: `requested` -> `ready` or `failed` -> `adopted` (after `adopt-create`) -> `retired`
- `worktree`: absolute path; `branch`
- `claim_agent`: `{"operation_id": <from the watcher store>, "terminal": <handle or null>}`
- `initial_agent`: `{"terminal": <the handle cmd_launch found>, "inode": <the pending record's inode>, "launched_at": ...}`
- `checks`: list of `{"id", "ok", "detail"}` (L1 guard, L2 state, ccsession, origin, base freshness)
- `written_by`, `updated_at`

The coordinator writes only `adopted` and `retired`. One module, `issue_pipeline/handoff.py` (`read`, `validate`, `transition`), owns the schema; writes use a temporary file and atomic replace, as `publish_pending` does (`orca_worktree.py:1546`-`1551`).

## 6. Closing and cleanup

- **Initial agent**: the coordinator's `retire` runs `orca terminal close --terminal <initial_agent.terminal>`, then removes `sessions/<id>` and `sessions/<id>.ok` matched by the recorded inode, reusing the `release` module behind `release-worker` (`cli.py:202`-`233`).
- **Claim agent**: same call. With a null handle, `retire` resolves it from `operation_id`; on failure it reports `W-CLAIM-TAB-LEFT` (a person closes the tab), never a failure, since the claim agent holds no governed work.
- `retire` closes only recorded handles and is idempotent (`already_retired`).

## 7. Enforcement binding

- Every agent gets its own single-use nonce. Nonce A (`--role setup`) binds the initial agent. Nonce B, from `pending` and placed in the brief's `[sc-launch:v1:<nonce>]` marker line (`brief.py:74`-`80`), binds the work agent at the claim level.
- The IR-4 preflight and the L2 install stay in `cmd_launch`, run once for the worktree. They are not repeated for nonce B, because the L2 hook belongs to the worktree, not to a session.
- `retire` must finish before `pending` runs, so at most one live nonce-bound agent exists in `issue-<N>` at any time.

## 8. Failure and retry

- **Re-run of the claim**: the existing `already_launched` guard (`orca_worktree.py:1757`-`1770`) also covers `--role setup`. A `handoff` entry in any state other than `failed` returns `already_launched`, and nothing is launched again.
- **Initial agent launch fails**: the pending record is unlinked as today (`orca_worktree.py:1832`) and `handoff.json` is removed with it, so a re-run is safe.
- **Initial agent reports `failed`**: the coordinator retires it, starts nothing and escalates with the failing `checks`.
- **Coordinator down after `ready`**: only an idle initial agent remains; the next wake resumes at step 5.
- **Coordinator stops between `adopt-create` and `worker-start`**: the existing `reserved`/`uncertain` rules apply (`WORKER-CONTRACT.md:315`); it never restarts by itself.
- **Re-armed Implement** (`refs/claim.md:139`): unchanged; `continue.md` reaches the work agent.

## 9. Functional requirements

- **FR-1** For `worktree` and `full` without `--submit`, Wave 8 calls `launch --role setup`. `full --submit` calls `launch` with role `work`, as today.
- **FR-2** `cmd_launch` accepts `--role {setup,work}` (default `work`). With `setup`, it renders the `setup` block and always publishes the nonce at level `worktree`.
- **FR-3** `cmd_launch --role setup` writes `handoff.json` (`state: "requested"`) before `orca agent launch`, records the handle and inode after it, and removes the file on a failed launch.
- **FR-4** The `setup` block allows only these actions: read files, check the L1 guard's effect, check the L2 state, check `origin`, check base freshness, write `handoff.json`, end the turn. It names no stage command.
- **FR-5** `brief.build` accepts `level` in {`none`, `worktree`, `full`}. For `worktree` and `full`, it emits a `launch` row ("Read .dev/issues/{N}/launch-prompt.md and follow it.") and accepts stage `implement`, and requires `nonce`. Level `none` output is byte-identical to today's.
- **FR-6** The new verb `superclaude issue-pipeline retire` closes the recorded terminals, releases the initial agent's session record, sets `state: "retired"`, and prints one closed word.
- **FR-7** The coordinator runs `worker-start` for a governed level only when `handoff.state == "retired"` and the adoption row is `created`.
- **FR-8** `handoff.py` refuses an unknown `schema`, an unknown `state`, or a backward state move.
- **FR-9** `WORKER-CONTRACT.md` Issue pipeline duties covers all levels on one adoption path, except `full --submit`.

## 10. Acceptance criteria

- **AC-1** In a test with a fake Orca, after a `worktree` claim and one coordinator wake, the fake records exactly one open terminal in `issue-<N>`, started by `worker-start`.
- **AC-2** After `retire`, no `sessions/` file with nonce A's recorded inode remains, and the brief carries nonce B, which differs from A.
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

- `tests/skills/test_issue_orca_worktree.py`: role argument, handoff writes, `already_launched` for `setup`, unlink on failure, nonce level.
- `tests/issue_pipeline/test_brief.py`: `launch` row, `implement` only at governed levels, nonce required, `none` unchanged.
- `tests/issue_pipeline/test_handoff.py`, `test_retire.py`: state machine, idempotence, only recorded handles closed.
- `tests/issue_watch/test_launch.py`, `test_cycle.py`: watcher argv unchanged.

## 13. Open risks

- **R-1** Automating the session-record release in `retire` replaces a step that is a person's action today (`refs/claim.md:130`). This needs an owner decision.
- **R-2** The claim agent's own terminal handle is not known today. Resolving it from the operation id is unverified.
- **R-3** The setup scope rests on the prompt plus level `worktree`. A dedicated `setup` guard word would be stronger but is out of scope.
- **R-4** The work agent is now a supervised worker. Whether the `result` block of `launch-prompt.md` is compatible with `worker_done` needs checking.
- **R-5** Governed agents started by `worker-start` are not covered by the OB-H1 observations taken so far.
