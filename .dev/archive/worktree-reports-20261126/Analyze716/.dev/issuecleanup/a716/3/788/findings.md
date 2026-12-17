# #788 (C7): Worker start: Task, worker-start, issue link, Dispatch id, worktree check, unknown-outcome handling

Checked against master f2894fc44 (2026-11-24). Plan files read read-only from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`. Static analysis: `.dev/issuecleanup/a716/3/analyze/analyze-report.md`.

## Relevancy

The need is real, but half of it is already written as prose on master and the other half rests on two conflicting designs.

Already on master:
- Reserve before starting. `src/superclaude/core/WORKER-CONTRACT.md:298`: create the adoption row (`adopt-create`) before `worker-start`, start only on `created`, mark `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, mark `uncertain` when it does not, and "never start again for an `uncertain` row: settle it by reading `worker-list`". Code: `src/superclaude/cli/issue_pipeline/approval_record.py:235` (`adopt_create`), `:268` (`adopt_mark`), docstring `:1-14`; verbs in `cli.py:113,124`; tests `tests/issue_pipeline/test_approval_record.py`, `test_approval_crash.py`, `test_approval_concurrency.py`. This already covers the "no second Dispatch for one issue" part of the first fault-injection check and the "Dispatch id stored" part, but in the adoption row, not in `issues/<repo-key>__<N>.json`.
- Worktree, then worker. `WORKER-CONTRACT.md:299` creates the worktree with `orca_worktree.py` and runs `worker-start --worktree path:<exact path> --agent claude --spec <brief>` straight after.
- Brief. `src/superclaude/cli/issue_pipeline/brief.py:52-80` and `templates/worker-brief.txt` (PRs #584, #591, #707).
- Watcher side of an unknown launch outcome: `src/superclaude/cli/issue_watch/launch.py:75-95,376-394` records `unknown` and never relaunches (a different layer from the coordinator's `worker-start`).

Not on master:
- `worker-start --task` (the contract uses `--spec`, which creates the Task itself); no `task-create` path.
- `request-show` and `worker-start --retry-request` use: both verbs exist in the installed Orca (`orca orchestration request-show --help`, `worker-start --help` list `--retry-request`), and `src/superclaude/cli/observe/adapter.py:39` names `--retry-request` only as a read-side flag. No coordinator step uses them (grep over `src/superclaude`).
- `orca reference add/find/list`: no use anywhere in `src/superclaude`. The verb exists and takes full issue or PR URLs plus `--worktree` (`orca reference add --help`).
- `worktree ps` before start: `WORKER-CONTRACT.md:111` uses it only in the 5-minute sweep (`--agent-wait`), not as a start check.
- No `/sc:coordinator` skill (the plan names `sc-coordinator-protocol`, SPEC.md:178); C1 (#782) and C4 (#785) are the skeleton and are open.
- The state file `issues/<repo-key>__<N>.json` does not exist in code (grep `repo-key`).

Issue text that is stale (UNVERIFIED items marked): the "Watch out" line that only a person-opened or authorized coordinator may run `worker-start` is stale. `WORKER-CONTRACT.md:71` now reads "whether a person opened it or a script started it" (PR #736, merged 2026-11-23; #735, #752 and #754 follow). WC-8 (`WORKER-CONTRACT.md:40`) and WC-13 (`:63`) still correctly bar commands and workers. The 2026-11-24 backlog review on #716 already says this.

## Value

Gives the coordinator a safe, restartable start: no double worker for one issue (the worst failure, a second agent in one worktree), a recoverable unknown outcome, and a record that survives a coordinator restart. Depends on it: C5 (#786, Run binding; a `worker-start` fails with `consumer_fenced` when unbound), C8 (#789, stores its hash in the same record), C9 (#790, the template is what C7 hands over), C19 (#800, settling). Without it the written rules in `WORKER-CONTRACT.md:298` stay a prose promise with no `request-show` step, so a lost `worker-start` reply ends in `uncertain` and a person settles it by hand; nothing breaks, it is slower and error-prone at the planned 20 or more issues a day (#777).
Per piece: the unknown-outcome handling (S02-F25) and the worktree-liveness check (S06-F10) carry the value; the Task-from-handoff form (`--task`) is a convenience over the working `--spec` route; the issue link (S06-F9) adds a second store.

## Contradictions

1. Record name: C7 stores the Dispatch id in `issues/<repo-key>__<N>.json`. SPEC FR-29 (`SPEC.md:231`) and FR-84 (`SPEC.md:244`) say that file is the one adoption record and that the `adopt-create` row and `adopt-mark` store "are not kept". Master (after PR #700) still has the adoption rows and the contract text of FR-84 (1) was never applied: `WORKER-CONTRACT.md:298` still names `adopt-create`/`adopt-mark`. So C7's done-when line points at a file the code does not create, and following FR-84 would delete code that works. The owner must pick one record before C7 is built.
2. Issue link (S06-F9): project `CLAUDE.md` ("Orca: ... `--issue`, `--pr` and other Orca link flags are never passed for this repo until `orca worktree current --json` shows the fork's project id"). Open bug #780 says Orca still reports `github:superclaude-org/superclaude_framework`. `orca reference add` is a link operation; whether it resolves through the project id is UNVERIFIED. Also SPEC FR-29 (`SPEC.md:231`) keeps ONE adoption record per issue; `reference add` would be a second store (the issue's own watch-out says so).
3. WC-8 and WC-13 (`WORKER-CONTRACT.md:40,63`): C7 must stay in the coordinator session only. It does not contradict them; the issue's own watch-out is correct on that point. FR-27 (`SPEC.md:229`) says a script-started coordinator never runs `worker-start` ("a script may start it at depth 0 (never `worker-start`)"); that is the opposite of master after #736 (`WORKER-CONTRACT.md:71`, the coordinator "plans, creates Tasks, starts workers"). The plan row is stale; master wins.
4. FR-21 (`SPEC.md:211`) "an unknown launch receipt never relaunches" versus C7 S02-F25 "retries only with the same request id". Not a conflict if the retry is Orca's idempotent `--retry-request`, which is the same request, not a relaunch. It needs that wording and an owner nod; the watcher twin (W11, #819) asks the same question for the watcher, "retry once through Orca's operation id", and its answer is "chosen in chat".
5. PR #690 (issue-plan/remaining mode) closed unmerged and the owner's baseline rejected the plan-request transport (backlog comment on #716). C7 does not use it.

## Conflicts with other open issues

- #786 (C5, Run lifecycle): blocked by, and overlaps. A worker start needs the bound Run (`consumer_fenced`); C5's done-when needs C7's start.
- #755 (coordinator created multiple Runs; set a Run rule): overlap with C5 more than C7; C7's state file must hold the Run id that #755 decides.
- #819 (W11, watcher retry of an unknown launch through Orca's operation id): overlap in principle (same Orca mechanism, different caller: watcher launch versus coordinator `worker-start`). Decide the retry form once.
- #699 (claim script creates the worktree without an agent): overlap and risk. The "worktree, then worker" step (`WORKER-CONTRACT.md:299`) is the thing #699 questions; S06-F10 (`worktree ps` liveness check) is a guard for the same one-live-agent-per-worktree problem.
- #770 (watcher hands each claim to the coordinator): blocks C7 in practice; nothing tells the coordinator a claim exists, so C7 has no trigger.
- #771 (wire closeout and worktrees into the finish) and #800 (C19): follow C7; no conflict.
- #780 (Orca registers the repo under the upstream project id): blocks S06-F9.
- #782 (C1) and #785 (C4): blocked by; the skill skeleton is the place C7's steps live.
- #788 and #716: umbrella; the 2026-11-22 owner note holds only C8's report-entry line and C14, not C7.
- #733 (unattended `/sc:implement`): no overlap; C7 starts only research, spec, plan and debug workers today (`WORKER-CONTRACT.md:297`).

## Recommended priority

P2: it is the core of the Phase 2 cluster, but it cannot start before the skill skeleton (C1, C4) and the single-record ruling, and nothing is failing today because the contract prose already prevents a double start.

## Recommended complexity and size

complex, L: several Orca verbs with fault-injection tests, a state-record decision, and live Orca checks (the exact `request-show` shape is UNVERIFIED, only help text was read); three of its four pieces are small, the record decision and tests make it large.

## Suggested action

keep open with changes: (1) drop or park S06-F9 (`orca reference add/find`) until #780 is fixed and the owner rules on link operations; (2) replace `issues/<repo-key>__<N>.json` with the record the owner picks (the adoption row on master, or FR-29's file with FR-84 applied); (3) delete the stale "only a person-opened coordinator" watch-out (PR #736); (4) say that S02-F25's retry is `worker-start --retry-request` with the same id, not a relaunch.
