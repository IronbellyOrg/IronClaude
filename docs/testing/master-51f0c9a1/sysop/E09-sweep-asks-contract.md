# Sysop E2E Test Guide: `sweep`, `asks` and `contract` (master anchor 51f0c9a1)

Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)

- **Capability:** the coordinator's read-only report on Orca Runs, worktrees and Claude sessions (`superclaude sweep`), the relay that carries a worker's open question to its coordinator and the safety net that keeps that relay running (`superclaude asks`), and the copy of a worker's return contract that outlives its worktree (`superclaude contract keep`).
- **Audience:** system operator, that is the person who runs the coordinator session or the coordinator itself.
- **Supersedes:** nothing. No v5.0.0 guide covers these three command groups (`docs/testing/v5.0.0/sysop/` holds only E01 and E02, both about ccsession). `sweep` existed at `v6.0.0`; `asks` and `contract` did not (`git show v6.0.0:src/superclaude/cli/asks/commands.py` fails, as does the same for `cli/contract.py`).
- **Gate:** operator-only by rule, not by code. No line of these commands checks who runs them. The gates are:
  - `/sc:sweep` is "coordinator or person only" and is on the never-as-worker list (`src/superclaude/commands/sweep.md:18`, `src/superclaude/core/WORKER-CONTRACT.md:24`).
  - `asks install-net` "Needs the owner's go in chat first" (`src/superclaude/cli/asks/commands.py:73`); the command itself does not ask (`src/superclaude/cli/asks/net.py:7-8`).
  - `contract keep` is run by the coordinator at admit; "Only the coordinator writes a kept copy" (`src/superclaude/cli/contract.py:6`).
  - Every Orca call these commands make goes through the Orca binary named by `ORCA_CLI_COMMAND`, else `orca-ide` (`src/superclaude/cli/sweep/probes.py:290-292`). Part A of this guide points that variable at a path that does not exist, so no Orca call can happen.
- **Source of truth:** `src/superclaude/cli/sweep/commands.py`, `ledger.py`, `scope.py`, `asks.py`; `src/superclaude/cli/asks/commands.py`, `relay.py`, `store.py`, `net.py`; `src/superclaude/cli/contract.py`; `src/superclaude/commands/sweep.md`; `src/superclaude/core/WORKER-CONTRACT.md` (sections WC-20, S14, "Ask safety net", "Feature worktree and child worktrees"). All paths are at commit 51f0c9a1.
- **Est. time:** Part A 25 minutes. Part B is not timed (needs Orca).

## What needs what

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 8 | the installed `superclaude` for this build, `bash`, `jq` | only inside one throwaway folder under `/tmp` |
| B, steps 9 to 11 | a running Orca, a Run, a worker (and the owner's go for step 11) | Orca messages, an Orca automation |
| `/sc:sweep` slash command, step 12 | a Claude Code session (model use) | one report under `<root>/.dev/sweeps/` |

Every Part B step and step 12 is written but its expected result is marked `UNVERIFIED (not run: needs <x>)`. The author of this guide could run Part A only.

## Preconditions

- The build under test is installed and reports a version: `superclaude --version` prints `SuperClaude, version 6.1.0` (the version metadata of this anchor; it is not the `v6.1.0` tag, see the consolidated plan of this run).
- `superclaude --help` lists `asks`, `contract` and `sweep` among its commands (step 1 checks this).
- **Privilege/gate satisfied:** Part A needs none. Part B needs you to be the coordinator or the person who owns the Run, and step 11 needs the owner's go in chat.
- `jq` is on your PATH.
- **Safety.**
  - Part A runs every command with a throwaway `HOME` set for that one command only (the `sc` function below). It never touches your real `~/.claude`, `~/.local` or Orca. Do not `export HOME`.
  - Part A also sets `ORCA_CLI_COMMAND=/nonexistent/orca-for-test`, so even a host with Orca running is not called.
  - Do not run Part B against a Run you do not own. Do not run step 11 without the owner's go.

### Setup (once, keep this terminal open for the whole of Part A)

```bash
T=$(mktemp -d /tmp/e09.XXXXXX) && [ -n "$T" ] && echo "$T"
W="$T/proj" && mkdir -p "$W/.git"
sc() { env HOME="$T" ORCA_CLI_COMMAND=/nonexistent/orca-for-test \
  SUPERCLAUDE_RUN_LEDGER="$T/run-ledger.json" SUPERCLAUDE_ASK_LEDGER="$T/asks.json" \
  superclaude "$@"; }
```

`$W` is a fake checkout: the sweep only stats `.git` to decide a folder is a checkout (`src/superclaude/cli/sweep/commands.py:82-88`), so an empty `.git` folder is enough. Because it holds no real git data, the sweep will say the worktree is "not readable"; that is expected.

## What you're verifying

- The sweep refuses bad input before it writes anything, takes its Run ids from the Run ledger when no Run is bound, writes one dated report and its JSON pair, and keeps `latest.json` only in the default folder.
- The ask relay finds an open question in a worker transcript, never reads a failed scan as "nothing to relay", never relays the same question twice as new, and marks a question answered only after a person's reply.
- `contract keep` copies a return contract byte for byte, refuses unusable input with a fixed reason, never overwrites a different kept copy, and its `--check` catches an original that changed after admit.
- Where a command needs Orca and Orca is missing, the command says so and exits non-zero instead of pretending.

---

## Steps

### Step 1: The three command groups exist

**Do:**

```bash
sc --version
sc sweep --help
sc asks --help
sc contract keep --help
```

**Expected result:**

- `SuperClaude, version 6.1.0`.
- `sweep --help` lists two commands: `ledger` ("Rebuild the Run ledger that `superclaude sweep run` reads, or...") and `run` ("Collect, classify and publish one read-only report; print one...").
- `asks --help` lists `install-net`, `net-status` and `relay`.
- `contract keep --help` lists `--dispatch`, `--run`, `--from`, `--root`, `--task` and `--check`, and says `--root` is "Coordinator checkout. Always pass it".

Source: `superclaude sweep --help`, `asks --help`, `contract keep --help` run at the anchor; `src/superclaude/cli/sweep/commands.py:490-495`, `src/superclaude/cli/asks/commands.py:22-24,27,65,79`, `src/superclaude/cli/contract.py:166-193`.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 2: The sweep with no Run bound and no ledger refuses

**Do:**

```bash
sc sweep run --root "$W"; echo "exit=$?"
ls -A "$W"
```

**Expected result:** one line on standard error, then `exit=2`:

```text
Orca unavailable (binary not found: /nonexistent/orca-for-test); no Run binding could be established: pass --run <id> run "superclaude sweep ledger" first
```

Nothing is written: `ls -A "$W"` prints only `.git`. On a host where Orca runs but has no Run bound to your terminal, the first half reads `no Run bound: pass --run <id>` instead; that text comes from the code (`probes.py:478`), and this guide did not produce it (`UNVERIFIED (not run: needs Orca)`).

Source: `src/superclaude/cli/sweep/commands.py:548-566` (bind, then fall back to the ledger, then fail), `src/superclaude/cli/sweep/probes.py:472-482`; real run at the anchor, exit 2.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: Argument checks refuse before any write

**Do:**

```bash
sc sweep run --root "$W" --run run_0123456789ab --window 0h;   echo "exit=$?"
sc sweep run --root "$W" --run run_0123456789ab --window 721h; echo "exit=$?"
sc sweep run --root "$W" --run run_0123456789ab --window 31d;  echo "exit=$?"
sc sweep run --root "$W" --run notarun;                        echo "exit=$?"
sc sweep run --root "$T" --run run_0123456789ab;               echo "exit=$?"
sc sweep run --root "$W" --run run_0123456789ab --output /tmp/elsewhere; echo "exit=$?"
ls -A "$W"
```

**Expected result:** each of the six commands exits 2 and prints one line (with your own `<T>` path):

```text
invalid --window value: 0h (use <N>h or <N>d, at most 720h or 30d)
invalid --window value: 721h (use <N>h or <N>d, at most 720h or 30d)
invalid --window value: 31d (use <N>h or <N>d, at most 720h or 30d)
invalid --run value: notarun
invalid --root: <T>
invalid --output: /tmp/elsewhere (must be <T>/proj/.dev/sweeps/ or a folder below it)
```

`ls -A "$W"` still shows only `.git`.

Source: `src/superclaude/cli/sweep/commands.py:70-79` (window), `:100-111` (root), `:114-119` (Run id, pattern `run_[0-9a-f]{12}` at `probes.py:58`), `:126-150` (output); real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 4: The Run ledger: `--add`, its refusals, and a rebuild with Orca absent

**Do:**

```bash
sc sweep ledger --add run_0123456789ab; echo "exit=$?"
sc sweep ledger --add bogus;            echo "exit=$?"
sc sweep ledger --add run_0123456789ab --dry-run; echo "exit=$?"
sc sweep ledger --dry-run;              echo "exit=$?"
GEN=$(date -u -d '2 hours ago' +%Y-%m-%dT%H:%M:%SZ)
cat > "$T/run-ledger.json" <<EOF
{"version": 1, "generated_at": "$GEN", "orca": {"runs_listed": 0, "worktrees_listed": 1}, "counts": {}, "runs": []}
EOF
sc sweep ledger --add run_0123456789ab; echo "exit=$?"
sc sweep ledger --add run_0123456789ab; echo "exit=$?"
jq -c '.runs, .counts.hook_added' "$T/run-ledger.json"
```

**Expected result:**

1. With no ledger file, `--add` prints ``implausible: no readable ledger at <T>/run-ledger.json; run `superclaude sweep ledger` first`` and exits 1.
2. `--add bogus` prints a usage block ending `Error: invalid Run id: 'bogus'` and exits 2.
3. `--add ... --dry-run` prints `Error: --add cannot be combined with --dry-run or --accept-empty` and exits 2.
4. `sweep ledger --dry-run` (a rebuild, which must read Orca) prints `orca-failure: orca not found or Orca app not running` and exits 1. No ledger is written.
5. After you create the ledger file by hand (a valid ledger is version 1 with a `generated_at` time and a `runs` list; this one is dated two hours ago on purpose, see step 5), the first `--add` prints `run_0123456789ab added` (exit 0); the second prints `run_0123456789ab already in the ledger` (exit 0).
6. The last command prints one line holding `[{"id":"run_0123456789ab","source":"hook","reasons":["hook_added"],"added_at":"<UTC time>"}]` and then `1` (`hook_added` count).

`--add` makes no Orca call (its own help says so: "Append one Run id to the ledger; no Orca call").

Source: `src/superclaude/cli/sweep/ledger.py:553-589` (`add_run`), `:650-670` (`--add` branch and its two refusals), `:671-674` (rebuild path and `orca-failure`), `:179` (`_ORCA_HINT`); real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 5: A sweep that reads its Runs from the ledger

**Do:**

```bash
cd "$W" && sc sweep run; echo "exit=$?"
sleep 2
sc sweep run --window 2d >/dev/null; echo "exit=$?"
sc sweep run --output "$W/.dev/sweeps/archive" >/dev/null; echo "exit=$?"
find "$W/.dev" -type f | sort
jq -c keys "$W/.dev/sweeps/latest.json"
REPORT=$(ls -t "$W"/.dev/sweeps/*-sweep.md | head -1)
head -6 "$REPORT"
sed -n '/^## What I could not determine/,$p' "$REPORT"
```

**Expected result:**

- Each run exits 0 and the first prints one JSON object on one line. It contains `"orca_available": false`, `"window": "6h"`, a `scope` with `"worktrees": 1`, and `"report_path"` ending `/.dev/sweeps/<YYYYMMDD>-<HHMMSS>-sweep.md`. `scope.runs` is `[]`: when Orca cannot be read the sweep prints only Runs it could confirm.
- `find` lists, under `.dev/sweeps/`: two dated pairs `<stamp>-sweep.md` and `<stamp>-sweep.json`, `latest.json`, `latest.json.bak`, and under `archive/` one more `.md` and `.json` pair. `archive/` holds no `latest.json`: only the default folder gets it.
- `head -6` shows the newest top-level report, which is the one from the `--window 2d` run. It starts with `READ ONLY . observed <UTC time> . collected ...`, a `Scope:` line (`Runs none . worktrees 1 ... window 48h`; the sweep prints `2d` as hours), the line `Run ids from the Run ledger built <the $GEN time> . ledger is about 120 min old` (the age note appears because the ledger is over 90 minutes old), `Project folders: <W> . <T>/worktrees/proj`, and `Orca binary: /nonexistent/orca-for-test`.
- `jq -c keys` on `latest.json` lists `ask_coverage, asks, collected, observed_at, orca_available, report_path, rows, safety_net, schema_version, scope, sources, summary, waiting, window, worktrees`.
- The last `sed` prints the report's section "What I could not determine". It names `orca worker-list (ledger Run)` and `orca worktree ps` as `unscanned: orca unavailable`, and `git status <W>` as `unscanned: worktree not readable`. The last line of the file is `Report complete`.
- Reports older than one hour are removed by a later run in the default folder (`HISTORY_RETENTION_SECONDS = 3600`); you will not see that in 25 minutes, so it is not a step here.

Source: `src/superclaude/cli/sweep/commands.py:521-622` (the run; `:601-611` latest only in the default folder; `:47` retention), `:375-433` (`latest.json` rewritten in place, old copy to `latest.json.bak`), `src/superclaude/cli/sweep/ledger.py:697-706` (header line and the 90-minute age note, `LEDGER_STALE_MINUTES` at `:32`); real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 6: An open ask in a worker transcript appears in the sweep

A worker marks a question it needs the owner to answer with a line that starts exactly `DECISION NEEDED:` (WC-20). The sweep reads that line from the end of each transcript under `<HOME>/.claude/projects/<project folder key>/`. This step writes a two-line transcript by hand.

**Do:**

```bash
KEY=$(printf '%s' "$W" | sed -E 's/[^A-Za-z0-9]/-/g'); echo "$KEY"
mkdir -p "$T/.claude/projects/$KEY"
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
printf '%s\n' \
 "{\"type\":\"user\",\"uuid\":\"u0\",\"sessionId\":\"sess-demo-1\",\"timestamp\":\"$NOW\",\"message\":{\"role\":\"user\",\"content\":\"please start\"}}" \
 "{\"type\":\"assistant\",\"uuid\":\"u1\",\"sessionId\":\"sess-demo-1\",\"timestamp\":\"$NOW\",\"message\":{\"role\":\"assistant\",\"content\":[{\"type\":\"text\",\"text\":\"I found two ways.\\nDECISION NEEDED: Use option A or option B?\\n1. A - fast\\n2. B - safe\"}]}}" \
 > "$T/.claude/projects/$KEY/sess-demo-1.jsonl"
cd "$W" && sc sweep run | jq -c '{asks, ask_coverage, counts: .summary.counts}'
```

**Expected result:** one JSON line. `asks` holds one object with `"ask_id":"ask1:sess-demo-1:rec:u1#0"`, `"kind":"marker"`, `"row_id":"transcript:sess-demo-1"`, `"question":"Use option A or option B? 1. A - fast 2. B - safe"`, `"past_limit":false`, `"moved_on":false`. `ask_coverage` is `{"complete":true,"unknown_rows":[],"unscanned_sources":[]}`. `counts` shows `"waiting on a person":1` and every other class `0`.

The newest report has a section "Asks waiting for the owner" with a table row for the same id (`Kind` `marker`, `Past limit` `no`) and a session row whose rule is `terminal_ask`.

Source: `src/superclaude/cli/sweep/asks.py:31` (marker `DECISION NEEDED:`), `:88-108` (a marker line outside a code fence), `:111-140` (id `ask1:<session>:rec:<uuid>#<n>`); `src/superclaude/cli/sweep/probes.py:2245-2291` (transcripts read from `~/.claude/projects/<key>/*.jsonl`); real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 7: The ask relay: check, send, reply, and a failed send

**Do:**

```bash
cd "$W"
sc asks relay;           echo "exit=$?"
sc asks relay --check;   echo "exit=$?"
sc asks relay --send;    echo "exit=$?"
jq -c '.asks[] | {ask_id, delivery, resolution, run_id}' "$T/asks.json"
```

**Expected result:**

1. `asks relay` with neither flag prints a usage block ending `Error: pass --check or --send` and exits 2.
2. `--check` prints nothing and exits 0: there is one unrelayed ask, so the relay agent should run.
3. `--send` prints a JSON summary with `"scan": "complete"`, `"relayed": []`, `"skipped": []`, `"last_scan_recorded": true` and `"failed"` holding `{"ask_id": "ask1:sess-demo-1:rec:u1#0", "reason": "no single Run to send to"}`; it exits 1. No Run was named, so the relay has no inbox to send to and says so.
4. The ask ledger row is `{"ask_id":"ask1:sess-demo-1:rec:u1#0","delivery":"open","resolution":"pending","run_id":null}`.

Now answer the question as a person and scan again:

```bash
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
printf '%s\n' "{\"type\":\"user\",\"uuid\":\"u2\",\"sessionId\":\"sess-demo-1\",\"timestamp\":\"$NOW\",\"message\":{\"role\":\"user\",\"content\":\"Use option B please\"}}" >> "$T/.claude/projects/$KEY/sess-demo-1.jsonl"
sc asks relay --check; echo "exit=$?"
jq -c '.asks[] | {ask_id, delivery, resolution}' "$T/asks.json"
```

5. `--check` prints nothing and exits 1 (a complete scan found nothing to relay). The row now reads `"delivery":"open","resolution":"reply_observed"`. A later assistant message or a bare `continue` would not have counted: only a person's own reply closes a marker ask.

Now add a second question and send it with a Run named, while Orca is absent:

```bash
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
printf '%s\n' "{\"type\":\"assistant\",\"uuid\":\"u3\",\"sessionId\":\"sess-demo-1\",\"timestamp\":\"$NOW\",\"message\":{\"role\":\"assistant\",\"content\":[{\"type\":\"text\",\"text\":\"Done with B.\\nDECISION NEEDED: Merge now?\"}]}}" >> "$T/.claude/projects/$KEY/sess-demo-1.jsonl"
sc asks relay --send --run run_0123456789ab; echo "exit=$?"
sc asks relay --send --run run_0123456789ab; echo "exit=$?"
jq -c '.asks[] | select(.ask_id|endswith("u3#0")) | {delivery, resolution, run_id, duplicate_possible}' "$T/asks.json"
```

6. Both `--send` runs print `"scan": "complete"`, `"relayed": []` and `"failed"` holding `{"ask_id": "ask1:sess-demo-1:rec:u3#0", "reason": "the send was not accepted"}`, and exit 1. After the first the row is `"delivery":"uncertain"`; after the second it also has `"duplicate_possible":true`. A failed send is never counted as delivered.

Source: `src/superclaude/cli/asks/commands.py:44-62` (`--check` and `--send`, exit codes; `:48-49` the usage error); `src/superclaude/cli/asks/relay.py:200-216` (check: exit 1 only when a complete scan found nothing), `:219-255` (send; `:238-242` no single Run; `:248-254` failed send), `:151-179` (the Orca send, a failure returns "not accepted"); `src/superclaude/cli/asks/store.py:85-147` (observe; a pending ask missing from a complete scan becomes `reply_observed`), `:163-182` (`begin_relay`: a second pass marks `duplicate_possible`); `src/superclaude/cli/sweep/asks.py:76-85` (what counts as a human reply); real runs at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 8: The safety net without Orca, and `contract keep`

**Do (safety net):**

```bash
cd "$W"
sc asks net-status;                              echo "exit=$?"
sc asks install-net --workspace path:/x --dry-run; echo "exit=$?"
sc asks install-net;                             echo "exit=$?"
jq -c '.last_scan_at' "$T/run-ledger.json"
```

**Expected result (safety net):**

- `net-status` prints JSON with `"installed": null`, `"enabled": null`, `"problem": "orca automations list failed: FileNotFoundError"`, a `"last_scan_at"` time such as `2026-12-08T23:25:35+00:00` (the last complete scan from step 7) and `"lapsed": false`; it exits 1. It exits 0 only when the automation exists, is not disabled and the last scan is under 10 minutes old.
- `install-net --workspace path:/x --dry-run` prints `{"status": "failed", "reason": "orca automations list failed: FileNotFoundError"}` and exits 1 (even a dry run has to list Orca automations first).
- `install-net` without `--workspace` exits 2 with `Error: Missing option '--workspace'.`
- The ledger's `last_scan_at` is a UTC time within the last minutes: a complete scan records it, and it is the only thing the relay writes into the Run ledger.

**Do (`contract keep`):**

```bash
mkdir -p "$T/wt-a" "$T/wt-b"
cat > "$T/wt-a/return-contract.yaml" <<'EOF'
worker_contract_version: 1
worker_status: done
command: "echo demo"
report_path: /tmp/demo-report.md
artifacts: []
blocked_question: null
reason: null
EOF
printf 'worker_contract_version: 1\ncommand: x\n' > "$T/wt-b/return-contract.yaml"
cp "$T/wt-a/return-contract.yaml" "$T/wt-a/other.yaml"
D=ctx_0123456789ab; R=run_0123456789ab
sc contract keep --root "$W";                                                          echo "exit=$?"
sc contract keep --root "$W" --dispatch bad --run $R --from "$T/wt-a/return-contract.yaml"; echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --run bad --from "$T/wt-a/return-contract.yaml"; echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --run $R --from wt-a/return-contract.yaml;  echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --run $R --from "$T/wt-a/missing.yaml";     echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --run $R --from "$T/wt-b/return-contract.yaml"; echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --run $R --from "$T/wt-a/other.yaml";       echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --check;                                    echo "exit=$?"
```

**Expected result (refusals):** every command first prints `root: <W>` and then:

| Command | Output | Exit |
|---|---|---|
| no options | `Error: --dispatch, --run and --from are required` (after a usage block) | 2 |
| `--dispatch bad` | `Error: contract keep refused: bad dispatch id` | 1 |
| `--run bad` | `Error: contract keep refused: bad run id` | 1 |
| relative `--from` | `Error: contract keep refused: source path is not absolute` | 1 |
| missing file | `Error: contract keep refused: source is not readable` | 1 |
| contract with no `worker_status` | `Error: contract keep refused: source has no usable worker_status` | 1 |
| file not named `return-contract.yaml` | `Error: contract keep refused: source is not named return-contract.yaml` | 1 |
| `--check` before anything was kept | `Error: contract keep --check failed: kept folder is missing` | 1 |

Dispatch ids are `ctx_` plus 12 hex digits and Run ids `run_` plus 12 hex digits (`probes.py:58-59`).

**Do (keep, repeat, conflict, check):**

```bash
sc contract keep --root "$W" --dispatch $D --run $R --from "$T/wt-a/return-contract.yaml" --task task_demo; echo "exit=$?"
find "$W/.dev/run-contracts" -printf '%p mode=%m\n' | sort
cat "$W/.dev/run-contracts/$D/receipt.yaml"
cmp "$T/wt-a/return-contract.yaml" "$W/.dev/run-contracts/$D/return-contract.yaml" && echo BYTE-IDENTICAL
sc contract keep --root "$W" --dispatch $D --run $R --from "$T/wt-a/return-contract.yaml"; echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --check; echo "exit=$?"
sc contract keep --root "$W" --dispatch $D --run $R --check; echo "exit=$?"
printf 'worker_contract_version: 1\nworker_status: blocked\n' > "$T/wt-b/return-contract.yaml"
sc contract keep --root "$W" --dispatch $D --run $R --from "$T/wt-b/return-contract.yaml"; echo "exit=$?"
echo "# edited" >> "$T/wt-a/return-contract.yaml"
sc contract keep --root "$W" --dispatch $D --check; echo "exit=$?"
```

**Expected result (keep):**

- First keep: `root: <W>`, then `kept: <W>/.dev/run-contracts/ctx_0123456789ab/return-contract.yaml`, exit 0.
- `find` shows `.dev/run-contracts` (mode 755), the dispatch folder (mode **700**), and `receipt.yaml` and `return-contract.yaml` (both mode **600**).
- `receipt.yaml` holds, in this order: `dispatch_id`, `run_id`, `task_id: task_demo`, `source_path`, `sha256`, `source_mtime_ns`, `kept_at`, `admitted_status: done`.
- `cmp` prints nothing and `BYTE-IDENTICAL` appears: the copy is exact.
- Same keep again: `unchanged: <path>`, exit 0.
- `--check`: `ok`, exit 0. `--check` with `--run`: usage block and `Error: --check takes only --dispatch and --root`, exit 2.
- Keep with different bytes for the same dispatch: `Error: contract keep refused: a kept copy with different bytes exists for this dispatch`, exit 1. A kept copy is never overwritten.
- After you edit the original, `--check` prints `Error: contract keep --check failed: original changed after admit`, exit 1. A passing `--check` is "necessary and not sufficient": it cannot test the Run id, the source path named in the brief or the dispatch window, which only the sweep tests (`contract keep --help`, `contract.py:110-115`).

Source: `src/superclaude/cli/contract.py:166-284` (keep; `:203-213` check mode and its options; `:215-248` refusals; `:250-268` folder mode 0700, atomic write; `:270-284` receipt keys), `:110-158` (`_check_kept`), `src/superclaude/cli/sweep/models.py:24,38-49` (file names, `.dev/run-contracts`, receipt keys), `src/superclaude/cli/sweep/probes.py:843-854` (`worker_status` must be a non-empty string); `src/superclaude/cli/asks/net.py:102-121`, `:77-99` (net-status, install-net); real runs at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

---

## Part B: needs a running Orca (not run by the author)

Run these only as the owner of the Run, from the coordinator's checkout. Every expected result below is read from the code and marked `UNVERIFIED (not run: needs Orca)`.

### Step 9: Rebuild the Run ledger and sweep a real Run

**Do:**

```bash
superclaude sweep ledger --dry-run
superclaude sweep ledger
superclaude sweep run --run <your Run id>
```

**Expected result:** `UNVERIFIED (not run: needs Orca)`. From the code: the dry run prints `run ledger dry run, nothing written: <path>`, then `generated_at: ...  Runs kept: N of M listed (K worktrees)`, a `reasons:` line (`live_worktree=`, `unfinished_task=`, `new=`, `hook_added=`), three more count lines and `Runs: <ids>`. The real rebuild prints `run ledger written: <path>` and no `Runs:` line. The default ledger path is `$XDG_STATE_HOME/superclaude/run-ledger.json` (else `~/.local/state/superclaude/run-ledger.json`). The sweep prints the same one-line JSON as step 5 but with `"orca_available": true` and your Run in `scope.runs`. It calls Orca read verbs only (`ledger.py:310-379`: `run-list`, `worktree list`, `task-list`, `worker-list`).

Source: `src/superclaude/cli/sweep/ledger.py:603-620` (`_summary`), `:671-694`, `:310-379`; `src/superclaude/cli/sweep/commands.py:521-622`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 10: The kept copy is read by the sweep after the worktree is gone

**Do:** at admit, run `superclaude contract keep --root <coordinator checkout> --dispatch <ctx_...> --run <run_...> --from <abs path of the worker's return-contract.yaml> --task <task id>`; then `superclaude contract keep --root <coordinator checkout> --dispatch <ctx_...> --check`. This guide does not remove any worktree. When a worktree of that worker has been removed by whoever owns it, run `superclaude sweep run --run <run_...>` from the same checkout.

**Expected result:** `UNVERIFIED (not run: needs Orca)`. From the code: the sweep reads a kept copy only by dispatch id, only when the sweep runs from the checkout that holds `.dev/run-contracts/`, and the report shows a source row `contract <dispatch id>` read from the kept copy. A refused copy gives an `unscanned` row naming the refusal instead of a status.

Source: `src/superclaude/cli/sweep/probes.py:2218-2242` (`_kept_outcome`), `src/superclaude/core/WORKER-CONTRACT.md:300-302`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 11: Install the ask safety net (only with the owner's go)

This creates a recurring Orca automation named `ironclaude-ask-net` that runs every 5 minutes (`*/5 * * * *`), with a precheck `superclaude asks relay --check`, and starts a Claude agent (`--model sonnet`) with a fresh session when the precheck exits 0. That is paid model use. Do not run it without the owner's go in chat. This guide does not cover removing the automation; do that in Orca.

**Do:**

```bash
superclaude asks install-net --workspace path:<coordinator worktree path> --dry-run
```

and, only with the owner's go, the same without `--dry-run`, then `superclaude asks net-status`.

**Expected result:** `UNVERIFIED (not run: needs Orca)`. From the code: the dry run prints `{"status": "would-create", "argv": [...]}` where `argv` begins `automations create --name ironclaude-ask-net --trigger "*/5 * * * *" --provider claude --workspace path:...` and exits 0. The real run prints `{"status": "created"}` the first time and `{"status": "exists", "enabled": ...}` afterwards (it never switches a disabled job on). `net-status` then prints `"installed": true`, `"enabled"` true and `"lapsed": false`, and exits 0, as long as a complete scan was recorded in the last 10 minutes.

Source: `src/superclaude/cli/asks/net.py:17-26,31-54,77-99,102-121`; `src/superclaude/cli/asks/commands.py:65-91`; `src/superclaude/core/WORKER-CONTRACT.md:153-158`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 12: The `/sc:sweep` slash command

**Do:** in a Claude Code session, type `/sc:sweep --run <your Run id>`.

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session)`. From the command and skill text: the skill runs `superclaude sweep run <flags>` once, reads the report named by `report_path`, and prints the session counts (`total`, `visible`, `historical`, `bound_reached`, the per-class counts, with `(not observed in Phase 1)` after the stalled and fenced counts) and the report path. It adds no recommendation and changes nothing in Orca, git or any worktree.

Source: `src/superclaude/skills/sc-sweep-protocol/SKILL.md:21-29`; `src/superclaude/commands/sweep.md:59-72`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `sc asks relay` (no mode) | usage error, exit 2 | `asks/commands.py:48-49` | ☐ |
| `sc asks install-net` (no workspace) | usage error, exit 2 | `asks/commands.py:66-70` | ☐ |
| `sc contract keep --check --run <id>` | exit 2, `--check takes only --dispatch and --root` | `contract.py:206-207` | ☐ |
| `sc sweep run --output /tmp/elsewhere` | exit 2, output must be under `<root>/.dev/sweeps/` | `sweep/commands.py:126-139` | ☐ |
| A dispatched worker types `/sc:sweep` | the worker refuses it: the never-as-worker list names `/sc:sweep`; the body starts `guard refused:`. `UNVERIFIED (not run: needs a live Orca worker)` | `WORKER-CONTRACT.md:16,20,24` | ☐ |
| Anyone runs `asks install-net` without the owner's go | nothing in the command stops them: the command does not ask (`net.py:7-8`). The gate is the owner's go in chat. A gate that is only a rule is a finding worth noting | `net.py:7-8`; `WORKER-CONTRACT.md:155` | ☐ |

## Cleanup

Everything Part A wrote is under `$T`. Remove it (the check makes sure only a folder under `/tmp` is removed):

```bash
case "$T" in /tmp/e09.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset -f sc; unset T W KEY NOW D R
```

For Part B, remove nothing by hand except what the owner agrees to: the Run ledger, the ask ledger (`$XDG_STATE_HOME/superclaude/asks.json`), the kept copies under `<root>/.dev/run-contracts/` and the `ironclaude-ask-net` automation are real state.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for build `51f0c9a1`
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `superclaude --version` output and commit `______`
