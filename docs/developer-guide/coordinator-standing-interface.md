# Coordinator standing session: interface for the Coder script (interface version 1)

Issue 1399 (IronClaude) asks that a workspace restart resume the one standing coordinator session, never create a second one, and restart only the agents the coordinator needs. Coder issues 516, 531 and 552 are its sub-issues and close together with it. This page is the text the coordinator posts on Coder issue 531. It is written from the shipped verb `superclaude coordinator-standing` (`src/superclaude/cli/coord_standing/`), and the names `coordinator-standing` and the output schema `coordinator-standing/1` are provisional but frozen for interface version 1.

The edit of the Coder script `coordinator-ensure` belongs to the Coder coordinator. It is not part of the IronClaude branch, and no IronClaude task edits the Coder repository.

## What the verb does

It answers one question for one project: which Claude session is the standing coordinator, and may the script create one? It reads files and writes only its own small state files. It never launches a session, never resumes a session by id, never closes a tab, and `decide` never reads `worker-list`.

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
| `standing-connected` | `keep` | a connected terminal runs the recorded session |
| `first-seen-recorded` | `keep` | no record yet; exactly one matched, identity-passing terminal is connected, and the record was written |
| `record-no-terminal` | `wait` | a record exists and no coordinator terminal is connected yet |
| `unmatched-terminals` | `wait` | a record exists and the connected terminals match no tab record |
| `session-id-changed` | `wait` | a matched terminal runs another session id (for example after `/clear`) and none runs the recorded one |
| `worktree-missing` | `wait` | a record exists and the Coordinator worktree is missing; a person decides |
| `marker-spent` | `wait` | the creation marker is spent and no session has appeared (a failed launch lands here) |
| `saved-evidence-blocks-create` | `ambiguous` | no record, nothing connected, no marker, but saved conversations or tab records exist for the Coordinator folder |
| `identity-check-failed` | `ambiguous` | one matched terminal, no record, and its title is not `COORD-<Repo>` or `COORD-<Repo>-<digits>` (compared case-insensitively) |
| `several-connected-terminals` | `ambiguous` | no record and two or more matched connected terminals |
| `no-match-for-connected-terminal` | `unknown` | no record and a connected terminal has no tab record |
| `unreadable-input` | `unknown` | an input could not be read or parsed (terminal list, tab records, record, a terminal row without a handle) |
| `no-prior-session` | `create` | no record, nothing connected, no marker and no saved evidence |

`several-connected-terminals` is the one code that the plan's list of twelve left out: two matched terminals and no record needed a code of their own.

### Evaluation order

Unreadable input gives `unknown` first and writes nothing. Then, with a coordinator terminal connected: a matched terminal that runs the record's session is `keep`; with a record and no such terminal the answer is `wait`; with no record, an unmatched connected terminal gives `unknown`, several matched ones `ambiguous`, one matched terminal that fails the identity check `ambiguous`, and one that passes `keep` (the first-seen record is written). Saved evidence never overrides a connected terminal. With no coordinator terminal connected: worktree missing with a record, a record, the spent marker, saved evidence, then `create`; the marker comes before saved evidence. The only file `decide` writes besides the alert state is the first-seen record.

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

## Deploy order, resume and risks

- Install the verb on a workspace before the changed script runs there: a missing verb fails closed with no launch and exit 1. Install `/sc:handoff` before the coordinator uses the restart rule.
- Resume is met only by Orca's own restore of the tab. Resume by session id is a named follow-up, not part of this branch. Whether Coder 531 closes on the `wait` behaviour or stays open for that follow-up is for the coordinator to settle when it posts.
- First-seen risk: on a workspace with no record, an old coordinator tab that Orca restores late could be recorded as the standing session. `record` is the correction.
- Follow-up: the script's title test is case-sensitive and does not match the live title `COORD-Ironclaude-2`, while the verb's identity check is case-insensitive.
- Nothing here stages, commits or pushes `.claude/` files: that folder is gitignored output of `make sync-dev`.

## The restart rule of the coordinator

After a restart the coordinator is the standing session that `decide` reports as `keep`; it never starts another coordinator, another Run or an automatic second session, and a session that finds itself among the `extras` reports to the person and does nothing else. After `run-current` and `run-use` it runs `owned`, records the result in its run note and reports the worktrees not under the Run.

For each worktree under `not_under_run` it restarts an agent only when it must interface with it (an open claimed issue, an unmerged pull request, or work it supervises or relays for); an inactive worktree gets no agent and is named in the run note. It never attaches an existing agent or terminal to a Run. Every restart starts a new agent inside its Run with `worker-start`, and the brief names a handoff document written by the temporary `/sc:handoff` command from the prior agent's session log (one log; with several, the most relevant).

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
