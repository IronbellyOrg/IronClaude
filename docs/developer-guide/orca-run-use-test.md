# Orca `run-use` Test (Manual Procedure)

This is a manual procedure for one test: does the Orca `run-use` command switch a bound terminal to another Orca Run and back without losing queued messages? It is for maintainers. It runs only in a second, disposable Orca runtime that cannot reach the live Runs. The procedure was run once, on 2026-12-02, and the result is recorded in [orca-run-use-test-result.md](orca-run-use-test-result.md) with the verdict `PASS`. Run it again only for a new reason, such as a new Orca version, and record that run in the same file.

Nothing in this procedure is run by the test suite or by `/sc:implement`. The suite only checks that this text and the result file stay complete (`tests/skills/test_run_use_procedure.py`).

## Purpose

The question: when a terminal is bound to Run A, switched to Run B with `run-use` and switched back, are the messages queued in Run A still there, in the same order, in the same batch?

Why it matters: the "Run rule" in `src/superclaude/core/WORKER-CONTRACT.md` says a project uses one Orca Run, and that a second Run is made only after the owner has recorded that a disposable test showed `run-use` loses no queued messages. The test was run once, on 2026-12-02, with the verdict `PASS` in the result file; whether the owner has recorded that decision for the Run rule is not something this page shows.

Why a throwaway Orca project is not enough: the help text of `run-create` says "A Run is a namespace and home inbox." A Run belongs to the runtime, not to a project. A Run created inside a throwaway project of the live runtime would show up in the live `run-list` and share the live message store. A project is not an isolation boundary, so the test needs a second runtime.

## Hard rules

- Never create, switch, close or reset a Run, worker or terminal in the live runtime or in the live coordinator Run.
- Never touch any existing Run.
- Never use `orchestration reset`, in any runtime (never, not even for cleanup).
- The guard below must pass before every step that creates, switches, sends or acknowledges anything, and that includes adding the repository and creating the terminals (Step 0b). A failed guard ends the test with the verdict `INCONCLUSIVE`.
- The live test is run only after the owner's say-so recorded in chat. The live run waits for the coordinator's go after `/sc:implement` has created these documents; do not start it from `/sc:implement`.
- These Run ids belong to the live runtime. Each one must not appear in any command, output excerpt or result file of this test:
  - `run_194a4f5c4a71` must not appear (the live coordinator Run)
  - `run_c6c0e8864967` must not appear (an older live Run)
  - `run_3c5063203944` must not appear (an older live Run)
  - `run_71871571be85` must not appear (an older live Run)

## Isolation design

1. Disposable workspace. `T=$(mktemp -d /tmp/runuse-test.XXXXXXXX)` holds a private home directory (`$T/home`), a private data directory (`$T/data`), a throwaway repository (`$T/repo`, made with `git init`) and the log. It is removed at the end.
2. Separate runtime. The second runtime is started from a scrubbed environment, on a free port that is not 6768 (the live port):

   ```bash
   T=$(mktemp -d /tmp/runuse-test.XXXXXXXX); mkdir -p "$T/home" "$T/data" "$T/repo"
   git -C "$T/repo" init -q
   ENVV="PATH=$PATH HOME=$T/home ORCA_USER_DATA_PATH=$T/data"
   PORT=$(shuf -i 20000-40000 -n 1)   # check the port is free before use
   env -i $ENVV orca serve --no-pairing --bind 127.0.0.1 --port "$PORT" > "$T/serve.log" 2>&1 &
   echo $! > "$T/serve.pid"
   ```

   `--bind 127.0.0.1` keeps the second runtime on the local machine: without it, `--no-pairing` leaves the server listening on every network interface with no pairing (seen on the 2026-12-02 run, then fixed here). Every later `orca` call also uses `env -i $ENVV`. No variable of the live session (the terminal handle, the worktree id, the agent variables, the hook endpoint and its token) is passed through. Whether `ORCA_USER_DATA_PATH` alone makes the CLI reach a second runtime is UNVERIFIED; Step 0 proves it before anything is created.
3. Disposable workers. Workers are plain shell terminals of the second runtime, not Claude agents (no model cost, nothing that can act on a repository). One terminal is the test coordinator; at least two others are workers that send messages with fixed numbered texts, `RUNUSE-A-001`, `RUNUSE-A-002` and so on (`RUNUSE-B-001` for Run B).
4. Guard. The guard (next section) runs before every mutating step and checks the runtime id, the data path and the Run list.
5. Fallback. If the second runtime cannot be proved separate (same runtime id, same data path, or the serve command exits with code 3), do not run the test against the live runtime. Use a second machine or container reached with `--pairing-code` or `--environment`; the same guard applies to it. If neither exists, record `INCONCLUSIVE: no isolated runtime available` in the result file and tell the owner.
6. Cleanup. Stop only the second runtime, by its own pid in `$T/serve.pid`, then remove `$T`. The live runtime and its Runs are never touched, including by cleanup.

## Guard

Run both commands before every mutating step. Both are read-only. Both run in the disposable runtime, with `env -i $ENVV`:

```bash
env -i $ENVV orca status --json
env -i $ENVV orca orchestration run-list --json
```

The guard passes only when all of these hold:

- The runtime id from `orca status --json` is not `d5218d1b-e81d-43a0-ac24-d8d966aedc74` (the live runtime id read on 2026-12-01), and its data path is under `$T`.
- `orca orchestration run-list --json` is empty, or lists only Runs this test created. Every runtime starts with one built-in Run, `run_legacy_local` (objective "Legacy orchestration state (inspect only)"); it is not a Run of the live runtime and is not foreign, so it does not fail the guard, and the test never uses or changes it.
- None of the four live Run ids listed under "Hard rules" appears in that list.

If any condition fails, stop before creating or switching anything and record `INCONCLUSIVE`.

Live-session reads, from the live session, read-only. These two are the only `orca` commands in this document that run without `env -i`, and only to compare before and after (Observation O5):

```bash
orca status --json
out=$(orca orchestration run-list --json) && [ -n "$out" ] && res=$(printf '%s' "$out" | jq -e -S .result) && { printf '%s\n' "$res" | wc -l; printf '%s' "$res" | sha256sum; } || echo "LIVE READ FAILED"
```

The `run-list` read is recorded only as the line count and hash of its `.result` part (Observation O5 and Steps 0, 8 and Cleanup); its output lists live Run ids and is never pasted anywhere. Hash `.result`, not the whole reply: every reply carries a new request id, so the hash of the whole reply differs between two identical reads. A failed or empty read, or a reply with no `.result` (`jq -e` fails on `null`), prints `LIVE READ FAILED` instead of a count and a hash. It is not a valid comparison: two failed reads must never be recorded as identical. Repeat the read once; if it still fails, stop with the verdict `INCONCLUSIVE`.

## Steps

In every step, record the exact command and the raw output of the disposable runtime in the result file. The one exception is a live-session read (Step 0, Step 8 and Cleanup): its raw output lists live Run ids, so it never goes into the result file. For each live-session read, record only the line count and the hash of the `.result` part of its output, taken as in the Guard section, and later say whether the two hashes are identical (this is the evidence for Observation O5). The terminals are made in Step 0b, after the guard has passed: `COORD` is the test coordinator terminal, `W1` and `W2` are two worker terminals.

**Step 0. Prove isolation.** Run the guard. Confirm that the runtime id differs from the live one, that the data path is under `$T`, and take the first live-session read (read-only, from the live session) as a line count and a hash, as described above. If this fails, stop: `INCONCLUSIVE`.

**Step 0b. Add the repository and create the terminals.** Only after the guard of Step 0 has passed, and run the guard again right before these commands. Write each terminal handle into a shell variable (`COORD`, `W1`, `W2`):

```bash
env -i $ENVV orca repo add --path "$T/repo" --json
env -i $ENVV orca terminal create --worktree path:"$T/repo" --title coord --json
env -i $ENVV orca terminal create --worktree path:"$T/repo" --title worker1 --json
env -i $ENVV orca terminal create --worktree path:"$T/repo" --title worker2 --json
```

**Step 1. Create Run A and Run B.** From `COORD`, with the guard passing:

```bash
env -i $ENVV orca orchestration run-create --objective "runuse test A" --from "$COORD" --json
env -i $ENVV orca orchestration run-create --objective "runuse test B" --from "$COORD" --json
```

Note both Run ids. Because `run-create` binds, `COORD` ends bound to Run B.

**Step 2. Bind to Run A and queue messages.** Bind `COORD` to Run A, then have the workers send known messages into Run A, including at least one multi-message batch (two or more messages before the first `check`):

```bash
env -i $ENVV orca orchestration run-use --id "$RUN_A" --from "$COORD" --json
env -i $ENVV orca orchestration send --run "$RUN_A" --from "$W1" --subject RUNUSE-A-001 --json
env -i $ENVV orca orchestration send --run "$RUN_A" --from "$W2" --subject RUNUSE-A-002 --json
env -i $ENVV orca orchestration send --run "$RUN_A" --from "$W1" --subject RUNUSE-A-003 --json
env -i $ENVV orca orchestration check --terminal "$COORD" --peek --json
env -i $ENVV orca orchestration check --terminal "$COORD" --all --json
```

Record the Run id, and the message ids and texts, from `--peek` and `--all`. Do not acknowledge.

**Step 3. Switch to Run B without acknowledging.**

```bash
env -i $ENVV orca orchestration run-use --id "$RUN_B" --from "$COORD" --json
env -i $ENVV orca orchestration run-current --from "$COORD" --json
env -i $ENVV orca orchestration send --run "$RUN_B" --from "$W1" --subject RUNUSE-B-001 --json
env -i $ENVV orca orchestration check --terminal "$COORD" --peek --json
```

Record `run-current` and what `--peek` shows.

**Step 4. Switch back to Run A.**

```bash
env -i $ENVV orca orchestration run-use --id "$RUN_A" --from "$COORD" --json
env -i $ENVV orca orchestration run-current --from "$COORD" --json
env -i $ENVV orca orchestration check --terminal "$COORD" --json
env -i $ENVV orca orchestration check --terminal "$COORD" --peek --json
```

Record `run-current`, the plain `check` result (delivery id and batch contents) and `--peek`. Compare with Step 2: same messages, same order, same batch?

**Step 5. Acknowledge.** Take the `deliveryId` from the plain `check` of Step 4 and repeat until the queue ends:

```bash
env -i $ENVV orca orchestration check --terminal "$COORD" --ack "$DELIVERY_ID" --json
```

Repeat with the new delivery id each time, until `deliveryId` is null. Record each batch.

**Step 6. Fenced caller.** From a worker terminal that is not the bound coordinator, try to read and to switch:

```bash
env -i $ENVV orca orchestration check --terminal "$W1" --run "$RUN_A" --json
env -i $ENVV orca orchestration run-use --id "$RUN_A" --from "$W1" --json
```

Record the exact error text and code (expected shape: `consumer_fenced`; anything else is recorded as seen) and whether any Run state changed afterwards (`env -i $ENVV orca orchestration run-show --id "$RUN_A" --json`). Also record what a second terminal gets when two terminals ask to hold the same Run (`W1` and `W2` both run the `run-use` line above).

**Step 7. Restart repeat.** If the second runtime restarts cleanly, stop it by its own pid (`kill "$(cat "$T/serve.pid")"`), start it again with the serve line of the isolation design, run the guard, and repeat Steps 2 to 4 once. If it does not restart cleanly, record that and go on to Cleanup.

**Step 8. Read the live runtime again.** From the live session, read-only: run the two live-session reads once more, record the line count and the hash of each as in Step 0, and compare with Step 0.

## Observations

Record each as one row in the result file: command, raw output excerpt, reading.

- **Observation O1.** Does `run-use` switch a bound terminal to another Run and back? Copy the Run id from `run-current` before, after the switch and after the switch back.
- **Observation O2.** Are queued messages lost? Copy the message ids and texts visible before the switch and after switching back, and say whether any batch was replayed or reordered.
- **Observation O3.** What does `check` say right after each switch: the delivery id, the batch contents, empty or not, and which Run it reads.
- **Observation O4.** What does a fenced caller see: the exact error text and code (for example `consumer_fenced`), and whether it changes any Run state. Seen on the 2026-12-02 run: a `check` from a terminal that is not bound to the Run is refused with `consumer_fenced`, but a `run-use` from another plain terminal is not refused. It takes the Run over without refusal, the earlier coordinator is left unbound, and a second terminal then takes it from the first. Record what happens, whatever it is.
- **Observation O5.** Did anything in the live runtime change? Compare the live `run-list` read before and after by the line count and hash of its `.result` part (never paste the live output), identical or not.

Verdict values (the first `Verdict:` line of the result file holds exactly one):

- `PASS`: no message lost, the switch and the return work, and the live runtime is unchanged.
- `FAIL`: a message was lost, reordered or replayed, or anything in the live runtime changed.
- `INCONCLUSIVE`: isolation could not be proved, the guard failed, or a step could not be completed.
- `NOT RUN`: nobody has run the procedure. The result file shipped in this state until the run of 2026-12-02.

`PASS` and `FAIL` need every header field of the result file filled, a disposable runtime id that differs from the live runtime id, and an output excerpt for all five observations.

## Cleanup

Stop only the second runtime, remove the temporary directory, and confirm the live runtime did not change:

```bash
kill "$(cat "$T/serve.pid")"
rm -rf "$T"
```

Then, from the live session, read-only, run `orca orchestration run-list --json` once more, record its line count and hash, and confirm they match the read taken before the test. Do not stop, reset or close anything else.
