# Coordinator standing session: interface for the Coder script (interface version 1)

Issue 1399 (IronClaude) asks that a workspace restart resume the one standing coordinator session, never create a second one, and restart only the agents the coordinator needs. Coder issues 516, 531 and 552 are its sub-issues and close together with it. This page is the text the coordinator posts on Coder issue 531. It is written from the shipped verb `superclaude coordinator-standing` (`src/superclaude/cli/coord_standing/`), and the names `coordinator-standing` and the output schema `coordinator-standing/1` are provisional but frozen for interface version 1.

The edit of the Coder script `coordinator-ensure` belongs to the Coder coordinator. It is not part of the IronClaude branch, and no IronClaude task edits the Coder repository.

## What the verb does

It answers one question for one project: which Claude session is the standing coordinator, and may the script create one? Its five commands `decide`, `begin-create`, `record`, `clear` and `owned` read files and write only their own small state files (the two branch commands of issue 1368 are described in their own section below). It never launches a session, never resumes a session by id, never closes a tab, and `decide` never reads `worker-list`.

The state folder is `${HOME}/.aidev/coordinator-ensure` (option `--state-dir`). For each repo it holds:

| File | Meaning |
|---|---|
| `standing-<repo>.record.json` | the standing record: session id, who recorded it, when |
| `standing-<repo>.marker` | the creation marker, made with an exclusive create so exactly one caller wins; only a person removes it |
| `standing-<repo>.state.json` | `waiting_since` and `last_alert`, read and written only by the alert step |

## Call line

The script calls the verb by its absolute install path, because cron has no login `PATH`. The path below is the usual one of a user install; the Coder script holds the real value:

```bash
/home/coder/.local/bin/superclaude coordinator-standing decide \
  --repo "$REPO" --worktree-path "$COORD_PATH" --worktree-id "$COORD_WID" \
  --terminals-json "$TERMINALS_JSON" --worktrees-json "$WORKTREES_JSON"
```

`$TERMINALS_JSON` and `$WORKTREES_JSON` are the reply files of `orca terminal list --json` and `orca worktree list --json`, fetched fresh into new files by the script. When the Coordinator worktree does not exist, the script passes `--worktree-missing` and no terminal list (`--worktree-path` may then be left out).

### `decide` arguments

| Argument | Meaning |
|---|---|
| `--repo` (required) | repo name, for example `IronClaude`; a name that is not a plain name is refused (exit 2) |
| `--worktree-path` | path of the Coordinator worktree; required unless `--worktree-missing` is given |
| `--worktree-id` | Orca id of the Coordinator worktree (the `worktreeId` of its terminal rows) |
| `--worktree-missing` | the Coordinator worktree does not exist; no terminal list is read; cannot be combined with `--worktree-id` |
| `--terminals-json` | reply file of `orca terminal list --json`; required unless `--worktree-missing` |
| `--worktrees-json` | reply file of `orca worktree list --json`; finds the worktree id when `--worktree-id` is absent |
| `--state-dir` | folder of the record, marker and state files (default `${HOME}/.aidev/coordinator-ensure`) |
| `--tab-records-dir` | ccsession tab records (default `${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs`) |
| `--projects-dir` | saved conversations (default `~/.claude/projects`) |

Without `--worktree-missing` the call needs `--worktree-path`, `--terminals-json` and one of `--worktree-id` or `--worktrees-json`; otherwise it is a usage error (exit 2).

### Output

One JSON object on one line:

```json
{"schema": "coordinator-standing/1", "repo": "IronClaude", "answer": "keep", "session": "<id>", "extras": ["<handle>"], "candidates": [], "reason": "standing-connected", "alert": false}
```

- `answer` is one of `keep`, `wait`, `ambiguous`, `unknown`, `create`.
- `session` is the standing session id for `keep`, else null. `extras` lists the handles of every other connected Claude terminal of the Coordinator worktree; the script closes none of them.
- `candidates` (for `ambiguous`) lists `{"session_id", "last_activity", "label"}`, newest first.
- `alert` is true when the answer has been `wait` or `ambiguous` for longer than the bound (below).

### Reason codes (the closed set)

| Reason | Answer | Meaning |
|---|---|---|
| `standing-connected` | `keep` | a connected terminal runs the recorded session, or the record has just moved to its fork (below) |
| `first-seen-recorded` | `keep` | no record yet; exactly one matched, identity-passing terminal is connected, and the record was written |
| `record-no-terminal` | `wait` | a record exists and no coordinator terminal is connected yet |
| `unmatched-terminals` | `wait` | a record exists and the connected terminals match no tab record |
| `session-id-changed` | `wait` | a matched terminal runs another session id (for example after `/clear`) and none runs the recorded one or a fork that takes its place |
| `worktree-missing` | `wait` | a record exists and the Coordinator worktree is missing; a person decides |
| `marker-spent` | `wait` | the creation marker is spent and no session has appeared (a failed launch lands here) |
| `saved-evidence-blocks-create` | `ambiguous` | no record, nothing connected, no marker, but saved conversations or tab records exist for the Coordinator folder |
| `identity-check-failed` | `ambiguous` | one matched terminal, no record, and its title is not `COORD-<Repo>` or `COORD-<Repo>-<digits>` (compared case-insensitively, after dropping one exact ` · Claude Code` ending that Orca adds) |
| `several-connected-terminals` | `ambiguous` | no record and two or more matched connected terminals |
| `no-match-for-connected-terminal` | `unknown` | no record and a connected terminal has no tab record |
| `unreadable-input` | `unknown` | an input could not be read or parsed (terminal list, tab records, record, a terminal row without a handle) |
| `no-prior-session` | `create` | no record, nothing connected, no marker and no saved evidence |

`several-connected-terminals` is the one code that the plan's list of twelve left out: two matched terminals and no record needed a code of their own.

### Evaluation order

Unreadable input gives `unknown` first and writes nothing. Then, with a coordinator terminal connected: a matched terminal that runs the record's session is `keep`; with a record and no such terminal the record may move to a fork (next paragraph), else the answer is `wait`; with no record, an unmatched connected terminal gives `unknown`, several matched ones `ambiguous`, one matched terminal that fails the identity check `ambiguous`, and one that passes `keep` (the first-seen record is written). Saved evidence never overrides a connected terminal. With no coordinator terminal connected: worktree missing with a record, a record, the spent marker, saved evidence, then `create`; the marker comes before saved evidence. The only file `decide` writes besides the alert state is the standing record.

A conversation can continue under a new session id as a fork. `decide` moves the record to it (`started_by` `fork`, answer `keep`) only when every connected terminal has a tab record and exactly one terminal titled `COORD-<Repo>` or `COORD-<Repo>-<digits>` runs a session whose saved log names the recorded id in `forkedFrom` (first 1 MiB) and was written after the recorded session's log, or that log is gone. Only a direct fork counts; `/clear` leaves no such mark. Limit: a person who records the older session while only its fork is connected is overridden at the next run.

## Other commands

| Command | Arguments | Effect |
|---|---|---|
| `begin-create` | `--repo` (required), `--state-dir` | writes the creation marker; exit 0 when this call wrote it, exit 4 when it already exists. Prints `{"schema", "repo", "marker": "written" or "already-spent"}`. Takes no lock |
| `record` | `--repo` and `--session` (required), `--force`, `--worktree-path`, `--state-dir`, `--projects-dir` | a person names the standing session. Refuses (exit 2, naming `--force`) a session id that has no saved conversation for the Coordinator folder unless `--force` is given. Takes the script's lock |
| `clear` | `--repo` (required), `--record`, `--marker`, `--state-dir` | removes only the record (`--record`), only the spent marker (`--marker`), or both when both are named; with neither it is a usage error and removes nothing. Takes the script's lock |
| `owned` | `--repo` (required) | read-only report: the Run, `under_run` (worktrees of the project with a worker in the Run) and `not_under_run` (the rest). It attaches nothing, restarts nothing and never gates `decide`. Run unknown (none or several) is reported as `unknown`, never guessed |

`record` and `clear` take the lock `${HOME}/.aidev/coordinator-ensure.lock`, the lock the cron and boot runs hold, with a short wait. `decide` and `begin-create` are called by the script while it already holds that lock, so they never take it.

## Exit codes and the script's reaction

| Code | Meaning | Script |
|---|---|---|
| 0 | an answer was printed (also `unknown`) | act on the answer, below |
| 2 | usage error or refused argument | verb failure |
| 3 | internal error, or the state folder is not writable (no answer is printed) | verb failure |
| 4 | `begin-create` found the marker already spent | launch nothing |
| 5 | `record` or `clear` found the lock busy ("busy, retry"); never seen by the script | none |
| 6 | `branch-update` only: the checkout needs a person. The branch was updated but superclaude no longer loads (the answer was printed with `"starts": false`), or the update was interrupted (`merge-interrupted`, the answer was printed) | none: nothing calls `branch-update` yet |

A verb failure logs `FAIL`, sets `fail=1` and launches nothing. A missing verb, empty output, invalid JSON or an unknown schema string is also a verb failure.

## Answer to action

| Answer | Script action |
|---|---|
| `keep` | nothing to launch; log the session and the `extras` (it closes none of them) |
| `wait` | launch nothing; log the reason; when `alert` is true log a visible alert line |
| `ambiguous` | launch nothing; log the candidates; when `alert` is true log a visible alert line; a person records the standing session |
| `unknown` | launch nothing; log the reason |
| `create` | re-fetch the terminal and worktree lists into fresh files and call `decide` again on them; only if it answers `create` again, call `begin-create`; only if that exits 0, launch one session |

The second `decide` comes before `begin-create`. A failed launch keeps the marker spent: the next `decide` answers `wait` with `marker-spent`, the script launches nothing again, and a person clears the marker with `clear --marker` after looking at the failure. The script never clears it.

The 24-hour alert bound: `alert` turns true once the answer has been `wait` or `ambiguous` for longer than `COORD_WAIT_ALERT_SECS` (default 86400 seconds, 24 hours; an invalid value falls back to 86400), then at most once per 24 hours. It only raises a flag in the answer: nothing is launched or changed because of it. A `keep` or `create` answer clears the waiting time; an `unknown` neither sets nor clears it.

## Where the call goes in the script

- The branch check at the early return stays upstream, with its exit 1.
- The `other` coordinator check (a coordinator that is not this one) stays upstream of the verb.
- Missing-worktree launch path: the call comes after the `other` check and before the missing-row block, with `--worktree-missing`; `begin-create` comes immediately before `orca worktree create`.
- Session launch path: it keeps its comment, its `created` shortcut and its `other` check, and calls the verb in place of the grace and launch block.
- The script's `case` on the answer has a default branch that launches nothing.

## Conformance fixtures (the Coder test runs them with a stub verb)

1. `keep`: nothing launched, the log names the session and `extras`.
2. `wait`: nothing launched; with `alert` true an alert line is logged.
3. `ambiguous`: nothing launched, candidates logged.
4. `unknown`: nothing launched.
5. `create`, the second `decide` answers `create` again, `begin-create` exits 0: exactly one launch.
6. `create`, then the second `decide` answers something else (for example `keep`): no `begin-create` and no launch.
7. `create`, second `decide` `create`, `begin-create` exits 4: no launch.
8. the verb is missing: `FAIL`, `fail=1`, no launch.
9. the verb exits 3 (or 2): `FAIL`, no launch.
10. the verb prints empty output, invalid JSON or an unknown schema string: `FAIL`, no launch.
11. the stub answers an unlisted value (for example `launch`): the `case` default branch launches nothing.

## Coordinator branch status and update (issue 1368)

Issue 1368 asks that the Coordinator checkout follows the `master` branch. Two commands of the same verb are built for it. `branch-status` reports whether a Coordinator checkout holds everything on a named target branch. `branch-update` moves the branch forward to that target when git can do so without a merge commit and without touching local work, and reports every other outcome.

### Call lines

```bash
/home/coder/.local/bin/superclaude coordinator-standing branch-status \
  --worktree-path "$COORD_PATH" --target master

/home/coder/.local/bin/superclaude coordinator-standing branch-update \
  --worktree-path "$COORD_PATH" --target master --engine-root "$ENGINE_ROOT"
```

| Option | Command | Meaning |
|---|---|---|
| `--worktree-path` (required) | both | path of the Coordinator checkout |
| `--target` (required) | both | a plain branch name such as `master`. There is no default, because an owner question is open (see "Held for the owner"); a name that is not a plain branch name is refused (exit 2) |
| `--no-fetch` | both | skip the fetch of the target from `origin` and use the reference the clone already has |
| `--engine-root` (required) | `branch-update` | the folder the scheduled engine job scans. There is no default; a folder that does not exist is a usage error (exit 2) |
| `--python` | `branch-update` | the interpreter used for the start check (default `<worktree-path>/.venv/bin/python`) |
| `--state-home` | `branch-update` | the engine state folder, where the engine tick lock lives (default: the engine's own) |
| `--ledger` | `branch-update` | the run-ledger file whose lock is taken (default: the sweep's own) |

### Output

One JSON object on one line with schema `coordinator-branch/1`.

`branch-status` prints these keys:

| Key | Meaning |
|---|---|
| `schema` | `coordinator-branch/1` |
| `worktree_path` | the checkout that was asked about |
| `branch` | the current branch, or null for a detached head or a path that is not a checkout |
| `target` | the target branch as given |
| `state` | one of the six states below |
| `behind` | commits on `origin/<target>` that the branch does not hold, or null when not counted |
| `ahead` | commits on the branch that `origin/<target>` does not hold, or null when not counted |
| `dirty` | true when tracked files are modified or staged; information only |
| `detail` | a short explanation for a state that needs one, else an empty string |

`branch-update` prints the same keys and adds:

| Key | Meaning |
|---|---|
| `updated` | true when the branch moved |
| `reason` | one of the twelve reasons below |
| `from` | the head commit before the update, or null when there is none |
| `to` | the head commit after the call (equal to `from` when nothing moved), or null when it cannot be read |
| `starts` | true or false after an update (the start check); null when no start check ran |
| `engine_root` | the resolved `--engine-root` folder |

### States (the closed set)

| State | Meaning |
|---|---|
| `contains-target` | the branch holds every commit of `origin/<target>` (behind is 0) |
| `fast-forward-possible` | the branch is only behind: git can move it forward without a merge commit |
| `diverged` | the branch is both ahead and behind; moving it would need a merge commit, which is not built |
| `wrong-branch` | the checkout is not on the `Coordinator` branch (a detached head included) |
| `fetch-failed` | the fetch of the target failed or ran past its time limit, or with `--no-fetch` the reference `origin/<target>` is missing |
| `not-a-checkout` | the path is not a git checkout |

### Reasons of `branch-update` (the closed set)

| Reason | `updated` | Meaning |
|---|---|---|
| `updated` | true | the branch moved forward to the target commit |
| `already-contains-target` | false | state `contains-target`: nothing to do |
| `diverged` | false | state `diverged`: nothing is done, no merge commit is made |
| `wrong-branch` | false | the checkout is not on `Coordinator`, at the first look or again once the locks are held |
| `fetch-failed` | false | state `fetch-failed` |
| `not-a-checkout` | false | state `not-a-checkout` |
| `engine-busy` | false | an engine tick holds the lock of the `--engine-root` folder; nothing changed |
| `ledger-busy` | false | the run-ledger lock was not free in time; nothing changed |
| `git-refused` | false | git refused the update and changed nothing; the first lines of its message are in `detail` |
| `start-check-unavailable` | false | the `--python` interpreter is missing, or the `superclaude` it finds is not the checkout's; nothing changed and no lock was taken |
| `merge-interrupted` | true or false | the update call ran past its time limit; `updated` is true only when the head commit moved |
| `local-deletion` | false | a tracked file is deleted in the working folder and not staged; nothing changed (up to five paths in `detail`) |

### What the commands change

- `dirty` is information only and never blocks an update by itself. Git refuses an update that would overwrite a modified, untracked or ignored file, and that refusal is reported as `git-refused` with nothing changed. "Nothing changed" is promised only when git itself refused.
- A deleted file is the exception. Git does not refuse to write back a tracked file that was deleted and not staged, so `branch-update` itself returns `local-deletion` with nothing changed when any tracked file is deleted in the working folder.
- `branch-status` changes nothing in the checkout. It runs one fetch of the target from `origin` (skipped with `--no-fetch`), which writes `FETCH_HEAD`, any downloaded objects and, when the clone's fetch setting covers the target, the remote-tracking reference. Its other git calls run with optional index writes off.
- `branch-update` only ever moves the branch forward (no merge commit). While it does, it holds the engine tick lock of the `--engine-root` folder and the run-ledger lock. It then releases the run-ledger lock and checks in a new process that superclaude still loads (`starts`), using the `--python` interpreter. When that interpreter is missing or the `superclaude` it finds is not the checkout's, nothing is changed (`start-check-unavailable`).
- The command never resets, rebases, force pushes, stashes, cleans, commits, pushes or checks out another branch.

Exit codes of the two commands: 0 an answer was printed; 2 usage error or refused argument; 3 internal error, no answer printed; 6 the checkout needs a person: the branch was updated but superclaude no longer loads (the answer was printed with `"starts": false`), or the update was interrupted (`merge-interrupted`, the answer was printed).

### Limits

- The engine lock only stops an update from overlapping a tick that already holds the lock for that folder. A job loads its code before it asks for a lock, so a job that starts during an update can load a mix of old and new files.
- The state folder must be the scheduled job's own (the default, unless `--state-home` is given). A job started with `--workspace` takes one lock per project and is not covered.
- The run-ledger rebuild holds its lock only for its final file write, so the lock does not stop a rebuild that is already working. `sweep ledger --add`, the job that runs Coordinator code, holds it for its whole read and write.
- A failed start check is reported once (exit 6 and the `from` commit) and is not stored. The update is not undone, because the command never resets.
- An interrupted update can leave mixed files and a leftover git lock, which later runs report. A command killed from outside prints nothing. The git process of the update inherits the engine tick lock, so after such a kill that lock stays held until git, and any process git left behind, has ended. The run-ledger lock is not handed over: it is released at the kill while git may still be writing.
- While an update holds the locks, engine ticks for that folder are skipped and a `sweep ledger --add` call can time out.
- The `local-deletion` check is deliberately broader than "the update touches the file": any tracked file deleted and not staged stops the update. The command builds no list of the files an update touches, and git does not refuse to write a deleted file back.
- Which installed copy of superclaude the scheduled jobs and other callers run was not verified.

### Not switched on

Nothing calls either command. Calling them from the workspace script is a change in the Coder repository, which this branch does not make. Using `branch-update` on a real Coordinator checkout waits for the owner.

### Held for the owner

Two questions are open, and nothing that depends on an answer is built:

1. What "the Coordinator checkout follows `master`" means when the Coordinator branch is ahead of `master`.
2. Whether an automatic update may change code that scheduled jobs run from the Coordinator checkout.

Not built: a default target; any action on a diverged branch (a merge commit and the one-day wait before it); and, if the owner answers no to the second question, a separate installed copy for the scheduled jobs, which is outside this repository's work.

## Deploy order, resume and risks

- Install the verb on a workspace before the changed script runs there: a missing verb fails closed with no launch and exit 1. Install `/sc:handoff` before the coordinator uses the restart rule.
- Resume is met only by Orca's own restore of the tab. Resume by session id is a named follow-up, not part of this branch. Whether Coder 531 closes on the `wait` behaviour or stays open for that follow-up is for the coordinator to settle when it posts.
- First-seen risk: on a workspace with no record, an old coordinator tab that Orca restores late could be recorded as the standing session. `record` is the correction.
- Follow-up: the script's title test is case-sensitive and does not match the live title `COORD-Ironclaude-2`, while the verb's identity check is case-insensitive.
- Nothing here stages, commits or pushes `.claude/` files: that folder is gitignored output of `make sync-dev`.

## The restart rule of the coordinator

After a restart the coordinator is the standing session that `decide` reports as `keep`; it never starts another coordinator, another Run or an automatic second session, and a session that finds itself among the `extras` reports to the person and does nothing else. After `run-current` and `run-use` it runs `owned`, records the result in its run note and reports the worktrees not under the Run.

For each worktree under `not_under_run` it restarts an agent only when it must interface with it (an open claimed issue, an unmerged pull request, or work it supervises or relays for); an inactive worktree gets no agent and is named in the run note. It never attaches an existing agent or terminal to a Run. Every restart starts a new agent inside its Run with `worker-start`, and the brief names a handoff document written by the `/sc:handoff` command from the prior agent's session log (one log; with several, the most relevant).

For a worktree with a still-running old agent the order is fixed: the coordinator writes the handoff document from that agent's session log first, then closes the old agent itself under the restart close clause of its contract, then starts the new agent. It stops, closes nothing further, starts nothing for that worktree and reports to the person with the reason when: the log cannot be found, the document is not written, several old agents are live, an unsettled handoff records the handle or has a missing or unknown claim handle, or the close is not confirmed by a second read of the terminal list. A start that failed or whose reply was lost is reported once with the kept handoff document named, and is never started again for an uncertain start.

An old tab that Orca reopens after the new agent already started is handled the same way (the owner's order, "Close it too"): at a later wake the coordinator's re-count finds a second live agent in a restarted worktree; when the run note ties it to the old agent's session id (the tab record of its terminal names that session), the coordinator saves its session log into a new handoff document first, at a new path beside the first one, then closes the tab with the same checks and the same confirmation by a second terminal-list read, and keeps the one new agent. It starts no agent and sends nothing into the new agent's terminal. A second agent that the run note does not tie to the old session is reported and nothing is closed.

## The ask relay

The ask relay is the `asks` module of the Sweep Engine tick (`superclaude engine tick`). It starts no Claude session and uses no model, so the question of which model a relay session runs on does not arise. It is due every 5 minutes with the sweep (it needs the sweep module of the same tick), reads that tick's scan, and sends each unrelayed ask once with `--from ask-relay`. The old Orca automation `ironclaude-ask-net` is no longer created by any command.

`superclaude asks net-status` prints one JSON object with `engine_module` (`asks`), `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed`, and `problem` only when the list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 10 minutes old or less. A missing old job is the normal state, not a lapse. When an old job is listed, `superclaude asks retire-net` removes it (safe to run again; `--dry-run` only lists it), but only after the engine build that holds the `asks` module is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay. The tick itself is started by the host cron line, which no `superclaude` command installs.

## Owner check and choices left open

The owner closes every extra Claude tab of the Coordinator worktree except the standing one, records the standing session with `record`, and restarts. Done when:

- `decide` answers `keep` with that session, exactly one coordinator terminal is connected and `extras` is empty, and no marker was written;
- the coordinator rebinds with `run-current` and `run-use`, and the `owned` report lists every worktree of the project, with those not under the Run named;
- each needed worktree has a new agent in the Run, started with a handoff document; for a needed worktree whose old agent is still running, the coordinator first wrote the handoff document from that agent's session log, then closed the old agent itself, then started the new one;
- the inactive worktrees have no new agent and are named in the run note.

Reading of the owner's acceptance: every worktree is either under the Run or reported as left alone, and none is silently skipped. A needed worktree whose restart stops (reasons above) is reported to the person with the reason and has no new agent until that is settled.

Choices the owner's words leave open, which the coordinator confirms with the owner when it posts: no idle check before the close (the log is re-read and the document regenerated once if it grew); exactly one old agent per worktree (several: report and close nothing); a claim session is left to the handoff rule that retires it. The owner has settled the late-restored old tab ("Close it too"): it is closed after its session log is saved into a handoff document, as described above. The question of the ask relay's model is closed: the relay is a model-free engine tick module (see "The ask relay").
