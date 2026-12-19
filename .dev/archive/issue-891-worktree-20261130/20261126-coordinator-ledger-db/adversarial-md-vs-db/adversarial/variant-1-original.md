# Variant A: keep closed files and dispatch.json, with the review fixes

## 1. Summary

State stays where it lives today: the watcher's `dispatch.json` (one JSON document, flock lock, atomic write at 0600, `Store` Protocol as the test seam), and three closed files a launched agent leaves in its own worktree under `.dev/issues/<N>/`: `result.md` (outcome, artifacts, pull_request), `stage.md` (one line `stage: <word>`) and `continue.md` (one line `continue: implement`). The coordinator reads them through the `/sc:sweep` report at each wake and writes GitHub only through the `superclaude issue-pipeline` verbs (`complete`, planned `advance`, `claim-status`). No new store, no new dependency. The change is a set of rules that remove the failures the three plan reviews found.

## 2. Components and where each fact lives

| Fact | Where | Written by | Read by |
|---|---|---|---|
| Entry state, approval ids, launch cwd, lease, day cap | `<state_dir>/dispatch.json` (schema_version 1, `entries`, `consumed_log`, `considered`) | watcher cycle under the flock | coordinator (read-only), `status` |
| Stage reached | `<worktree>/.dev/issues/<N>/stage.md` | launched agent | coordinator |
| Outcome of a run | `<worktree>/.dev/issues/<N>/result.md` | launched agent | coordinator, then `complete` |
| Request to continue to Implement | `<worktree>/.dev/issues/<N>/continue.md` | launched agent (level worktree, plan stage) | coordinator |
| Last Status the coordinator wrote, and when | run note: `<state_dir>/run-notes/<N>.json`, one small JSON file per issue, atomic write, 0600 | the verbs `complete` and `advance`, which only the coordinator runs | coordinator, watcher (to tell a person's move from the coordinator's) |
| Marker that a Status move was the coordinator's own | one marker comment per `advance`, posted before the Project mutation | `advance` | watcher (`advance_marker_newer`) |
| Instruction already sent | `sent` field of the run note: instruction word, run id, time | coordinator, after `orca terminal send` | coordinator |

## 3. The rules that carry the fixes

1. **Run identity.** The watcher mints a new random run id at the `pending` transition and writes it to a sidecar `<state_dir>/runs/<N>/run.json` (atomic write, 0600). It is not the approval event id: `mark_claimed` overwrites `approval_event_id` and `reset_entry` deletes the entry, so that value can change or repeat within one issue's life, and `Entry` has an exact key set (`record.py` `_ENTRY_KEYS`) so no new field goes into `dispatch.json`. `complete --run` keeps its approval-event check and adds the run id check. The launch prompt tells the agent to write `run: <id>` as the first line of every closed file; a file whose run line differs from `run.json` is stale and ignored (logged to `runs/<N>/log.jsonl`). This replaces file-time comparison and is the main addition beyond the three reviews (the reviews name consume-by-rename, the run note and the advance marker); without it the rules below fall back to mtime. Agents write each closed file to a temp name and rename it into place.
2. **Consume by rename.** When the coordinator has acted on a file it renames it: `result.md` to `result.consumed.<run>.md`, `stage.md` to `stage.consumed.<run>.md`, `continue.md` to `continue.done`. A rename is atomic on one filesystem, so a file is acted on once. The new agent of a re-armed run starts with none of the three present.
3. **Run note.** `complete` and `advance` write `run-notes/<N>.json` (`last_status`, `written_at`, `run`, `sent`). A live Status that differs from `last_status`, while no advance marker comment is newer than `written_at`, is a person's move. The run note is the single place that answers "which Status did the coordinator last write".
4. **Advance marker.** `advance` posts one comment carrying a fixed marker before it mutates the Project field. The watcher already reads own-login marker comments (`marker_comments`, `marker_in_window`), so the same predicate pattern is reused (`advance_marker_newer`).
5. **Re-arm without stranding.** The watcher saves a person's move out of In review only together with the launch outcome; on a skip or failed launch before `mark_pending` it undoes only the candidate's own re-arm effects, not the whole document, so a rate-limit cooldown written by `_rate_stop` stays.
6. **Resend guard.** Beside the run note, the coordinator reserves each instruction with `os.open(O_CREAT|O_EXCL)` on `<state_dir>/runs/<N>/instructions/<run_id>__<stage>__<kind>__<plan_hash>__<auth_rev>` (state dir, never a worktree, so `orca worktree rm` cannot delete it); the file name is the unique key, and the plan hash and authorization revision in it let a corrected plan send again. States: reserved, sent, acked, uncertain; a crash after `reserved` is `uncertain`, never auto-resent, and is listed for the coordinator at each wake. A blocked or failed stage never moves the Status, so the existing marker is also what stops the same instruction going out at every idle wake. The coordinator also holds its own `coordinator.lock` (lifetime flock plus an integer epoch checked by every coordinator verb) and writes an intent file before each GitHub write and marks it confirmed after.
7. **Gate for `/sc:implement`.** The coordinator sends it only when all hold: live Status read by `claim-status` equals Implement; approval, assignment and labels hold; the closed `continue.md` carries the current run id and is not yet consumed; `sent` does not hold Implement for this run; the agent's idle-prompt probe is true.

## 4. Event flow for `sc:implement`

Person moves Status to Implement. The next watcher cycle sees an issue in an entry state with a changed Status and re-arms it (re-arm effects as in rule 5), launches an agent at the level the claim names. A worktree-level agent finishes its plan stage, writes `stage.md` and `continue.md` with the run line, and waits. At its next wake (at most every 5 minutes, WORKER-CONTRACT WC-16) the coordinator reads the sweep report, finds the files, runs `claim-status`, applies the rule 7 gate, sends the closed `/sc:implement` instruction, records `sent`, and renames `continue.md` to `continue.done`. On `result.md` with the current run id it runs `complete`, which posts one result comment and moves Status to In review only for `succeeded`, then writes the run note and renames the file.

## 5. Benefits

- Zero new moving parts: no engine, no daemon, no schema migration tool. Everything already has tests with fake runners and a crash-injecting store (`CrashingStore`).
- Closed files are readable by any agent or person with `cat`; the audit trail is plain.
- Works offline and with the coordinator down: files wait, nothing is lost, nothing is lost on a database corruption because there is no database.
- Failure of one file loses one fact, not the ledger.
- Small blast radius for the in-flight plan (issue 891, three plan reviews already invested).

## 6. Complexity and costs

- The truth is still spread over three places: `dispatch.json`, per-issue run notes, and files inside worktrees that live in other checkouts. The coordinator must find the right worktree for each issue through the sweep report (review note M-12).
- Every rule is a convention enforced by prompt text and by the coordinator reading carefully; an agent that does not write the run line or writes it wrong is caught only by the coordinator ignoring the file, so a missing file looks like "no progress".
- No query: "which issues are in stage Plan with an unsent continuation" needs a scan of every worktree and run note.
- A second writer file (`run-notes/<N>.json`) and a second side file already exist beside the store (`launch-prompts.json`, `dry-run.json`); one more adds to the pile of small stores each with its own format and tests.

## 7. Risks

- Concurrency across worktrees: each agent writes only inside its own worktree, so writers do not collide; the coordinator's rename and the agent's overwrite can race (an agent that rewrites `stage.md` between read and rename); mitigated by the run line, not eliminated.
- Crash recovery: a crash between `orca terminal send` and writing `sent` resends once at the next wake; the instruction is idempotent only if `/sc:implement` itself refuses a second start, which is not guaranteed.
- Security: closed files are written by an agent that processes issue text; the coordinator reads only fixed words and a run id, never free text into an instruction, so injection is bounded by the closed vocabulary. The files sit in directories the agent owns, so an agent can forge a `continue.md`; the gate rule 7 (live Status and approval from GitHub) is the control, as the grant-row rule already is.
- A person editing the run note or moving worktrees breaks the link between an issue and its files.
- Clock: no rule needs file times after rule 1; the remaining time uses are `written_at` and lease windows read from one clock (the coordinator's).

## 8. Migration and testing

No migration: existing `dispatch.json` is untouched (`SCHEMA_VERSION` stays 1). The run-note directory is created on first write; its absence reads as "no Status written yet". Tests: fake runner for the verbs, a fixture worktree with the three files and a stale run id, a crash-injection test between send and `sent`, and table tests for the rule 7 gate.

## 9. Operational burden

One directory more in the state dir, nothing to install, back up or upgrade. A lost run note is rebuilt by reading the live Status and treating it as the last-written one (a person's move made during the gap is then missed once).

## 10. What this variant does not solve

- Cross-issue queries and a time-ordered history of every coordinator action beyond the audit log.
- A second coordinator reading the same facts live: nothing pushes a change; every reader polls the sweep.
- Atomic "state change plus action recorded" across `dispatch.json` and a run note: they are two files.
