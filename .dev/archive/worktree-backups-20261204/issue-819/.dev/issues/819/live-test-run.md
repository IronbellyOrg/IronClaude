# Live test U1 to U12 for the issue watcher retry (issue 819, pull request 1069)

Written 2026-12-02 by the issue 819 worker. Nothing in this file was run by the worker: its launch-level guard blocks every command that names Orca, claude or a push. Every Orca command form below is UNVERIFIED from here (the worker cannot call Orca); check each against `orca --help` or the `orca-cli` skill of your Orca version before you rely on it.

## 0. What is being tested, and which code

The retry code (the one-time replay of an `unknown` launch with `--retry-launch <id>`) is NOT on integration yet. It is on branch `ironbelly/issue-819`, pull request 1069. Run it from this checkout, which is the only one that holds it:

- Checkout: `/home/coder/workspaces/worktrees/IronClaude/issue-819`
- Commit: the head of the branch, `6c5143951` or later (`git -C /home/coder/workspaces/worktrees/IronClaude/issue-819 log --oneline -1`).
- Run it only through `uv run` from that folder. The installed `superclaude` on the PATH (pipx) is an older build without the retry code and would test nothing.

The retry gate `launch.AUTO_RETRY_ALLOWED` is `False` in the committed code and must stay `False` in every commit. The test opens it only inside one process, with the wrapper script of section 2 (the `launch.AUTO_RETRY_ALLOWED = True` line). Nothing is written to a file in the repository.

Two parts:

- Part A (hand steps, no watcher, no GitHub issue): the Orca host's behaviour for an operation id. Settles U1, U2, U4, U5, U7, U8, U9, U10, U11, U12 (U3 and U6 cannot be settled here, see section 6).
- Part B (the watcher itself, one disposable GitHub issue): the watcher replays an `unknown` launch once through the real host. Settles the watcher side of U1 and U2.

## 1. What must be approved first (owner answers already given, 2026-12-02)

Given in chat: disposable issue approved; short watcher test run approved; "Yes run u1 - u12". Still needed from the owner, because it can stop every running session on the Orca host (the coordinator's own session included):

1. APPROVED by the owner in chat, "yes", 2026-12-02 about 17:01 UTC (relayed to the worker): an Orca restart for steps U5, U9 and U11. Run those three last. Original question: an Orca restart (steps U5, U9, U11 stop and start Orca). Yes: run those three last, after saving anything the sessions hold. No: U5, U9 and U11 are recorded NOT RUN, U9 stays unverified, and the gate cannot open (it needs U9).

Live model sessions started by this test are covered by "live model runs in a plan are approved" (owner 2026-12-02). Expect about 8 short sessions in Part A (each is told to answer one word and stop) and 1 claim session in Part B.

## 2. Setup (nothing here touches production)

Why it is safe: the test uses its own config file, its own state folder, its own approvers file and its own trigger label. The production watcher looks for the label `issue-watch:trigger`; this test only ever lists issues carrying `issue-watch:w11-test`, so no production issue can be examined or launched. Production state, config and approvers files are not read or written.

```bash
export CODE=/home/coder/workspaces/worktrees/IronClaude/issue-819
export REPO=IronbellyOrg/IronClaude
export T=/tmp/w11-livetest
export REAL_ORCA=$(command -v orca-ide || command -v orca)
export REC=$T/rec
mkdir -p $T/state $T/shim $REC
chmod 700 $T $T/state
echo "orca: $REAL_ORCA"
# 0a. which code runs (must print a path under $CODE/src)
( cd $CODE && uv run python -c "import superclaude, sys; print(superclaude.__file__)" )
# 0b. the gate in the committed code (must print False)
( cd $CODE && uv run python -c "from superclaude.cli.issue_watch import launch; print(launch.AUTO_RETRY_ALLOWED)" )
```

Create the test worktree (the launch target). Do not use the production watcher worktree. Create it through Orca with an agent, as the repository rule requires, and write its path down:

```bash
$REAL_ORCA worktree create --name w11-livetest --base-branch origin/integration --agent claude --prompt "Idle. Do nothing until told." 
$REAL_ORCA worktree list        # copy the absolute path of w11-livetest
export WT=<that absolute path>
git -C $WT remote get-url origin   # must name IronbellyOrg/IronClaude
```

That worktree's own agent is session number 1 in every count below (the baseline).

Approvers file (the account that will set the `Approved` field on the Part B issue; use the account id, not the login):

```bash
APPROVER_ID=$(gh api user --jq .id)     # change this if a different account will approve
printf '%s\n' '# w11 live test approvers' "$APPROVER_ID" > $T/approvers.txt
chmod 600 $T/approvers.txt
```

Test configuration. Copy `project_id` from the production config (`grep project_id ~/.config/superclaude/issue-watch.json`); it is the Project the disposable issue will be on:

```bash
cat > $T/issue-watch.json <<EOF
{
  "schema_version": 1,
  "enabled": true,
  "labels": { "trigger": "issue-watch:w11-test" },
  "project_id": "PVT_REPLACE_WITH_THE_PRODUCTION_PROJECT_NODE_ID",
  "owner_account_id": $APPROVER_ID,
  "worktree": "$WT",
  "approvers_file": "$T/approvers.txt",
  "state_dir": "$T/state"
}
EOF
chmod 600 $T/issue-watch.json
export CFG=$T/issue-watch.json
```

`enabled` is `true` only in this file, because a real (not dry-run) cycle refuses to run otherwise. The production config is not touched.

The wrapper that runs the branch code with the gate opened in that one process:

```bash
cat > $T/run-watch.sh <<'EOF'
#!/usr/bin/env bash
# usage: run-watch.sh <issue-watch arguments...>
cd "$CODE" || exit 2
exec uv run python - "$@" <<'PY'
import sys
from superclaude.cli.issue_watch import launch
launch.AUTO_RETRY_ALLOWED = True   # this process only; the committed value stays False
from superclaude.cli.main import main
main(["issue-watch", *sys.argv[1:]], prog_name="superclaude")
PY
EOF
chmod 700 $T/run-watch.sh
$T/run-watch.sh check-config --config $CFG      # must print: configuration is valid
```

The lost-reply shim (used only in Part B step B3; see section 5 for what it stands for):

```bash
cat > $T/shim/orca-ide <<'EOF'
#!/usr/bin/env bash
# Passes everything to the real Orca. A FIRST launch (no --retry-launch) runs for real,
# its real reply is kept in $REC, and then it is LOST: nothing on stdout, an error object
# carrying the real operation id on stderr, exit 1. Replays and every other call pass through.
case " $* " in *" agent launch "*) ;; *) exec "$REAL_ORCA" "$@" ;; esac
case " $* " in *" --retry-launch "*) exec "$REAL_ORCA" "$@" ;; esac
out=$("$REAL_ORCA" "$@" 2>"$REC/shim-launch.err"); rc=$?
printf '%s\n' "$out" > "$REC/shim-launch-real.json"
[ $rc -eq 0 ] || { printf '%s\n' "$out"; exit $rc; }
id=$(printf '%s' "$out" | jq -r "$OPID_JQ")
printf '{"error":{"operation_id":"%s"}}\n' "$id" >&2
exit 1
EOF
chmod 700 $T/shim/orca-ide
```

`OPID_JQ` is the jq path of the operation id in Orca's real success reply. It is known only after step U2 (default guess: `.receipt.operation_id`; the design text says `.result.operationId`).

Helpers for counting (UNVERIFIED forms: confirm with `$REAL_ORCA terminal --help`; if a form differs, count the same two things in the Orca window instead):

```bash
sessions() { $REAL_ORCA terminal list --worktree "path:$WT" --json | jq 'length'; }
prompt_count() { # how many times marker text $1 appears across the terminals of the test worktree
  for h in $($REAL_ORCA terminal list --worktree "path:$WT" --json | jq -r '.[].handle'); do
    $REAL_ORCA terminal read --terminal "$h" --json | grep -o "$1" | wc -l
  done | paste -sd+ | bc
}
```

## 3. Part A: the host, by hand (no watcher, no GitHub issue)

Each session in Part A gets a harmless prompt with its own marker, so a prompt typed twice is visible. Record every reply exactly as printed into `$REC`. Before each step run `sessions` and `prompt_count <marker>`; write the numbers down.

**U2. The reply shape and where the operation id sits** (do this first).

```bash
P1='W11-LIVETEST-U1 Reply with the single word READY, then stop.'
cd $WT
$REAL_ORCA agent launch --agent claude --worktree "path:$WT" --surface terminal --prompt "$P1" --json > $REC/U2-launch.json 2> $REC/U2-launch.err; echo "exit $?"
jq . $REC/U2-launch.json
```

Look for: valid JSON on stdout and a non-empty operation id; note its exact path.
- `U2: PASS` when the id is at `receipt.operation_id` (the path `OPERATION_ID_PATHS` in `launch.py` reads) and matches `^[A-Za-z0-9._:-]{1,128}$`.
- `U2: FAIL (path differs)` when the id is elsewhere (for example `result.operationId`). Do not go on to Part B. Send the real reply file to the worker: the fix is design section 9 step 1 (set `OPERATION_ID_PATHS` and the three `_assumed_shape` fixtures to the recorded shapes), a separate commit on the branch. Part A can continue.

Then: `export OPID=$(jq -r '<the path you found>' $REC/U2-launch.json)` and `export OPID_JQ='<the same path as a jq expression, for example .receipt.operation_id>'`.

**U1. Replaying the id of a launch that started never starts a second session or submits the prompt twice.**

```bash
BEFORE_S=$(sessions); BEFORE_P=$(prompt_count W11-LIVETEST-U1)
$REAL_ORCA agent launch --agent claude --worktree "path:$WT" --surface terminal --prompt "$P1" --retry-launch "$OPID" --json > $REC/U1-retry.json 2> $REC/U1-retry.err; echo "exit $?"
sleep 20
AFTER_S=$(sessions); AFTER_P=$(prompt_count W11-LIVETEST-U1)
echo "sessions $BEFORE_S -> $AFTER_S ; prompts $BEFORE_P -> $AFTER_P"; jq . $REC/U1-retry.json
```

- `U1: PASS` when sessions are equal before and after, prompts are equal before and after, and the reply came back with the same operation id (note the path: the code reads `result.operationId` and `ok` and `error.code`).
- `U1: FAIL` when either count went up. Stop everything: the retry feature is not built, the gate stays False.
- If the counts are equal but the reply has another shape, record `U1: PASS (reply shape differs: <path>)` and send the file to the worker for the `RETRY_REPLY_PATHS` fix.

**U4. An unknown or expired id.** Replay a made-up id of valid format (note: if Orca admits an unseen id as new it STARTS a session; that is itself the answer, count it):

```bash
FAKE=w11-fake-$(date +%s)
BEFORE_S=$(sessions)
$REAL_ORCA agent launch --agent claude --worktree "path:$WT" --surface terminal --prompt 'W11-LIVETEST-U4 Reply READY, then stop.' --retry-launch "$FAKE" --json > $REC/U4.json 2> $REC/U4.err; echo "exit $?"
echo "sessions $BEFORE_S -> $(sessions)"; cat $REC/U4.json $REC/U4.err
```

`U4: PASS` when Orca refuses with a code naming an unknown or expired operation (record the code text: the design expects `agent_session_operation_unknown`), `U4: ADMITTED-AS-NEW` when a session started (this is the case the 24-hour limit protects against; record it, it is not a failure of the watcher but changes the design reading of U6), `U4: FAIL` for anything else.

**U7. Replay requires the same argv.** With the id of step U2 run the short form (no agent, worktree, surface or prompt), then the full form was already run in U1:

```bash
BEFORE_S=$(sessions)
$REAL_ORCA agent launch --retry-launch "$OPID" --json > $REC/U7-short.json 2> $REC/U7-short.err; echo "exit $?"
echo "sessions $BEFORE_S -> $(sessions)"; cat $REC/U7-short.json $REC/U7-short.err
```

`U7: PASS (full form accepted, short form refused)` is the expected answer: Q2 is then settled as "full original argv plus --retry-launch". If the short form is accepted too, record `U7: PASS (both accepted)`. If the full form was refused in U1, record `U7: FAIL (full form refused)`.

**U12. A replay with different parameters is rejected.**

```bash
BEFORE_S=$(sessions)
$REAL_ORCA agent launch --agent claude --worktree "path:$WT" --surface terminal --prompt 'W11-LIVETEST-U12 a different prompt' --retry-launch "$OPID" --json > $REC/U12.json 2> $REC/U12.err; echo "exit $?"
echo "sessions $BEFORE_S -> $(sessions)"; cat $REC/U12.json $REC/U12.err
```

`U12: PASS` when it is refused and no new session started. `U12: FAIL (accepted)` when it ran: then the watcher's own prompt binding (replay only when the rebuilt prompt equals the stored one) is the only protection; say so.

**U10. A first launch cut at the watcher's 120 second limit prints no id.** Cut the client early (a real lost reply, no shim):

```bash
BEFORE_S=$(sessions)
timeout -s KILL 3 $REAL_ORCA agent launch --agent claude --worktree "path:$WT" --surface terminal --prompt 'W11-LIVETEST-U10 Reply READY, then stop.' --json > $REC/U10.out 2> $REC/U10.err; echo "exit $?"
wc -c $REC/U10.out $REC/U10.err; sleep 15; echo "sessions $BEFORE_S -> $(sessions)"
```

`U10: PASS` when both files are empty or hold no operation id (nothing would be replayed: fails safe) whether or not a session started (record which). `U10: FAIL (id printed)` when an id appears: the watcher's rule that a no-id unknown is never replayed must be reviewed before the gate opens.

**U8. Same host.**

```bash
hostname; df --output=fstype,target $T/state | tail -1; df --output=fstype,target $CODE | tail -1
```

`U8: PASS` when the state folder is on a local file system (not nfs, cifs, sshfs, 9p) and the watcher host and the Orca host are this machine. Otherwise `U8: FAIL`.

**U5, U11, U9. The runtime stopped, then restarted** (needs the owner's go on the Orca restart, section 1). Do this last.

1. Launch one more session and keep its id: repeat the U2 command with marker `W11-LIVETEST-U9` and `export OPID9=<its id>`. Record `sessions` and `prompt_count W11-LIVETEST-U9` (baseline).
2. Quit Orca completely (the way you normally do; this runbook has no command for it). Run the replay of step U1 with `$OPID9` and marker U9 while Orca is down:
   ```bash
   $REAL_ORCA agent launch --agent claude --worktree "path:$WT" --surface terminal --prompt 'W11-LIVETEST-U9 Reply with the single word READY, then stop.' --retry-launch "$OPID9" --json > $REC/U11-down.json 2> $REC/U11-down.err; echo "exit $?"; cat $REC/U11-down.json $REC/U11-down.err
   ```
   `U11: PASS` when it fails with a message that is visibly a local refusal (runtime not running), different from a lost-reply error; the watcher would count it as `retry_unknown` or `retry_refused` and leave the entry `unknown`. `U5: PASS` when the refusal text names a code the watcher could read; otherwise `U5: NOT OBSERVED (no readable refusal code)`; this changes nothing, every refusal stays `retry_refused`.
   A host without replay support (the other half of U11) is not available: record `U11: PASS (runtime down only; no host without replay support available)`.
3. Start Orca again, leave the session running, then repeat the same replay:
   ```bash
   $REAL_ORCA agent launch --agent claude --worktree "path:$WT" --surface terminal --prompt 'W11-LIVETEST-U9 Reply with the single word READY, then stop.' --retry-launch "$OPID9" --json > $REC/U9-retry.json 2> $REC/U9-retry.err; echo "exit $?"
   sleep 20; echo "sessions: $(sessions)  prompts: $(prompt_count W11-LIVETEST-U9)"
   ```
   `U9: PASS` when, after the restart, the replay starts no second session and the prompt count is unchanged. If the session did not survive the restart, record `U9: NOT RUN (the session died with Orca)` and do the step again with a session started after the restart; `U9: FAIL` when a second session or a second prompt appeared.

## 4. Part B: the watcher replays one `unknown` launch (needs U2 PASS, and U1 PASS)

### 4.1 The disposable issue (the coordinator creates it, after `init-state`)

Order matters: the store creation time must be before the approval, the trigger label before the approval, and nothing may change after the approval.

```bash
$T/run-watch.sh init-state --config $CFG        # prints: state created: /tmp/w11-livetest/state
gh label create issue-watch:w11-test --repo $REPO --description "W11 live test only; no production use" --color ededed
```

Create the issue (title and body exactly as below; then note the number as `N`):

- Title: `[W11 live test] DISPOSABLE: no work needed, delete after the run`
- Body: `Disposable issue for the issue watcher retry live test (issue 819, pull request 1069). No work is needed and nobody should work on it. It will be closed after the run.`
- Repository: `IronbellyOrg/IronClaude`
- Assignee: exactly the watcher's login (`gh api user --jq .login`), and nobody else.
- Labels: `issue-watch:w11-test` only (not `issue-watch:trigger`).
- On the Project of `project_id` (add the issue to it), with Status = `Research` and Pipeline = `None`. The claim then runs as `/sc:issue --claim N --pipeline none --stage research`, the smallest claim.
- Approval: set the issue field `Approved` to `Yes`, as the account in `$T/approvers.txt`, at least 10 seconds AFTER the label was added. Do not edit the issue, its title, its body or the Project item after that, and add no comment as another person (the watcher's own comments are fine).

```bash
export N=<issue number>
gh issue edit $N --repo $REPO --add-assignee @me
gh issue edit $N --repo $REPO --add-label issue-watch:w11-test
sleep 10
# now set the issue field Approved = Yes (an issue field, not a label)
```

### 4.2 Steps

**B1. Dry run: the watcher decides it would launch.**

```bash
$T/run-watch.sh once --dry-run --config $CFG
tail -n 5 $T/state/audit.jsonl | jq -c .
```

Look for: `would_launch: <N>` and a decision line `launched` with `"dry_run": true`. Anything else (`not_approved`, `approval_before_init`, `edited_after_approval`, `project_mismatch`, ...) names the mistake in the preparation: fix it, do not go on. If a skip names an edit after the approval, create a fresh issue.

**B2. Record the baseline** (`sessions`, `prompt_count 'issue --claim N'`, and the issue's comments `gh issue view $N --repo $REPO --comments`).

**B3. Cycle 1, the lost reply** (the shim runs the real launch, then loses the reply):

```bash
export OPID_JQ='<the jq path from U2>'
PATH=$T/shim:$PATH $T/run-watch.sh once --config $CFG ; echo "exit $?"
jq -c '.entries' $T/state/dispatch.json
tail -n 6 $T/state/audit.jsonl | jq -c .
cat $REC/shim-launch-real.json | jq .
```

Look for: exit 7, reason `launch_unknown`, the entry for `N` in state `unknown` with `operation_id` equal to the id in `$REC/shim-launch-real.json`, `launch_prompt` set to `/sc:issue --claim N --pipeline none --stage research`, `retry_at` null. A real claim session was started: `sessions` is baseline plus 1.

**B4. Cycle 2, within 15 seconds, the one replay** (the claim session posts a claim marker comment after a while; if the marker is already there when the cycle reads, the watcher records `claimed` and does not replay, which is also correct but does not test the replay; then repeat the whole Part B with a new issue and run cycle 2 faster):

```bash
PATH=$T/shim:$PATH $T/run-watch.sh once --config $CFG ; echo "exit $?"
jq -c '.entries' $T/state/dispatch.json
tail -n 6 $T/state/audit.jsonl | jq -c .
echo "sessions: $(sessions)  prompts: $(prompt_count "issue --claim $N")"
```

- `U1 (watcher): PASS` when the audit has `retry_started` then `retry_launched`, the entry is `launched` with `retry_at` set, `sessions` is still baseline plus 1, and the claim prompt count did not go up.
- `U1 (watcher): FAIL` when sessions or the prompt count went up, or the audit has `retry_protocol_fault`, `retry_unknown`, `retry_refused` or `retry_spawn_error` (record which, with the reply file; a refusal or a shape mismatch means the reply shapes `RETRY_REPLY_PATHS` need the recorded values).

**B5. Cycle 3: no second replay and no fresh launch.**

```bash
PATH=$T/shim:$PATH $T/run-watch.sh once --config $CFG ; echo "exit $?"
echo "sessions: $(sessions)"; $T/run-watch.sh status --json --config $CFG | jq .
```

Look for: no new session, no `retry_started` line, exit 0.

### 4.3 Clean up

```bash
touch $T/state/DISABLED          # stops any further test cycle
gh issue close $N --repo $REPO --comment "W11 live test finished; disposable issue closed."
gh label delete issue-watch:w11-test --repo $REPO --yes
# close the test sessions and the w11-livetest worktree in Orca, then
orca worktree rm --worktree name:w11-livetest
```

Remove the issue from the Project as well. Keep `$REC` (the recorded replies) until the worker has used them.

## 5. How the lost reply is produced

A real lost reply cannot be forced on demand: Orca itself decides when to print an error object with an operation id. Two stand-ins, both honest about what they prove:

- Part A step U10 (client killed after 3 seconds): a genuine lost reply, with no id printed. It proves what the watcher sees in the no-id case.
- Part B step B3 (the shim): the real launch runs and the session really starts, so the question that matters (does a replay of the id start a second session) is tested on a real running session. The shape of the error object is NOT Orca's: the shim writes `{"error":{"operation_id":"<real id>"}}` on stderr, which is the shape `OPERATION_ID_PATHS` assumes. So the test proves the watcher's replay logic against the real host, and does not prove U3 (that Orca's own lost reply carries an id).

## 6. Steps that cannot be settled in a short run

- U3 (a real lost reply carries an id): needs a natural Orca failure. Record `U3: NOT OBSERVED`. Not needed for the gate.
- U6 (Orca admits an unseen id for up to 24 hours, replays a known id for about 48 hours): needs an id older than 24 hours. Record `U6: NOT RUN`. The code limit `RETRY_MAX_AGE` (24 hours) stays as it is. Not needed for the gate.
- The other half of U11 (a host without replay support): no such host. Recorded as in step U11.

The coupling test `tests/issue_watch/test_auto_retry_gate.py` asks for a recorded PASS for U1, U2 and U9 only.

## 7. Where to write the results

Write one line per step in the format the coupling test reads, for example `U1: PASS sessions 2 -> 2, prompts 1 -> 1`, `U9: FAIL second session`, into `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/live-test-results.md`, with the reply files from `$REC` copied next to it (replace real logins, ids and tokens with placeholders first). Tell the worker. The worker turns it into `docs/designs/issue-watcher-live-test.md` and fixes the reply shapes in a new commit on pull request 1069. Opening the gate (`AUTO_RETRY_ALLOWED = True` in a commit) is a separate, reviewed change after that; it is not part of this test and nothing here commits it.

## 8. Blockers and who clears them

| Blocker | What it blocks | Who clears it |
|---|---|---|
| The launch-level guard of the worker session (`/sc:issue --claim` at level full `--submit`) blocks any command naming Orca, claude, ccsession, or a push or merge outside the one allowed form | The worker cannot run any step | Nobody needs to: the coordinator (or the owner) runs this file from a session without that guard |
| The retry gate `AUTO_RETRY_ALLOWED` is `False` and must stay so in every commit | Part B would never replay | Already handled: the wrapper `run-watch.sh` opens it in one process only. The committed flip is a later reviewed change, only after U1, U2 and U9 are recorded as PASS (the owner reviews that change) |
| The retry code is only on branch `ironbelly/issue-819` (pull request 1069), not on integration | Any run from another checkout or the installed `superclaude` tests nothing | The coordinator: run from `/home/coder/workspaces/worktrees/IronClaude/issue-819` with `uv run`; do not merge before the test unless the owner decides to |
| The operation-id path in the design (`result.operationId`) differs from the code (`receipt.operation_id`), and the reply shapes are assumed | Part B cannot start until U2 shows where the id really is | U2 shows it. If it differs, the worker changes `OPERATION_ID_PATHS`, `RETRY_REPLY_PATHS` and the three `_assumed_shape` fixtures in a new commit within the pull request; send the recorded reply files |
| Orca restart or stop (steps U5, U9, U11) can stop all sessions on the host | Those three steps | The owner's answer to section 1 |
| The disposable issue needs write access to the Project (add item, set Status and Pipeline) and an `Approved` field set by an account listed in `$T/approvers.txt` | Part B | The coordinator creates the issue and the approval with an account that has Project write access and is in the test approvers file |
| Orca command forms for counting sessions and reading terminals are UNVERIFIED from the worker | The counts in every step | The coordinator checks `orca terminal --help` and counts in the Orca window if the forms differ |
| U3 and U6 cannot be produced in a short run | Only those two rows | Nobody; they are recorded NOT OBSERVED and NOT RUN, and the gate does not need them |
| The pull request review wait on the merged head `6c5143951` (Augment and Codex, CI) | Nothing in this test | The worker, in progress |
