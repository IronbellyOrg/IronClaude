# Sysop E2E Test Guide: `superclaude observe` (v6.4.0, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints `SuperClaude, version 6.4.0`). Carried forward from the 51f0c9a1 guide; `src/superclaude/cli/observe/` has no diff between 51f0c9a1 and v6.4.0. Only the version strings changed; steps 1 to 7 and 9 were re-run at the tag (see Preconditions).

- **Capability:** `superclaude observe` is a read-only terminal dashboard for Orca workers (Orca is the app that runs agent terminals). It shows the worker ledger Orca reports (what each worker is doing, how fresh that is, how many rows were collected against reported), lists coordinator questions of one named Run, shows facts from the sweep file, and can write a plain-text record and a versioned JSON snapshot. `--fixture <name>` replays a synthetic data set instead of calling Orca, so the screens and files can be tested with no Orca at all.
- **Audience:** system operator / administrator (the person who watches other people's and agents' workers).
- **Supersedes:** no v5.0.0 guide (`docs/testing/v5.0.0/sysop/` holds only E01 and E02). Operator reference: `docs/user-guide/observer.md`.
- **Gate:** the command is read-only: "It never writes to Orca: no key and no option maps to an Orca call" (`superclaude observe --help`; `src/superclaude/cli/observe/commands.py:1-6`). Live mode needs a reachable Orca on the host; `--fixture` needs nothing. `--questions` is refused unless `--run <id>` is given and the source is live (`commands.py:198-212`), and it is switched on by constants that are `True` at v6.4.0 (`QUESTION_GATE_PASSED`, `QUESTION_LINK_PASSED`, `commands.py:67,70`). The only Orca reads the code builds are `orca orchestration worker-list --json --limit 100` and, for questions, `orca orchestration check --all --types question --run <id> --json` (`src/superclaude/cli/observe/adapter.py:29,32,177,188`).
- **Source of truth:** `superclaude observe --help` at v6.4.0; `src/superclaude/cli/observe/{commands,collector,view,render,export,parse,adapter}.py`, `fixtures/*.json`, `snapshot.schema.json`; `docs/user-guide/observer.md`.
- **Est. time:** 30 minutes.

## Which steps need what

Steps 1 to 9 use `--fixture` and need nothing: no Orca, no GitHub, no model, no network. A stand-in `orca` on `PATH` (step 3) proves no Orca call is made. Step 8 needs a real terminal (a pseudo terminal works). Step 10 is live and is marked UNVERIFIED (not run: needs Orca).

## Preconditions

- v6.4.0 installed: `superclaude --version` prints `SuperClaude, version 6.4.0` (tag `v6.4.0`, f06c16c61). If your `PATH` still holds an older install, the snapshot `producer.version` in step 2 shows that older version and the guide is not testing v6.4.0. For the re-run recorded here the command was the checkout's `.venv/bin/superclaude` (v6.4.0), because the `superclaude` on this host's `PATH` was still 6.1.0.
- `jq` and `bash`. A UTF-8 terminal for the box-drawing steps.
- **Privilege/gate satisfied:** none for fixture replay. Live mode needs a host where the Orca command answers (`orca status` is the check Orca itself documents; not run here).
- **Safety.** Every command runs with `HOME="$H"` for a folder this guide creates in `/tmp`, and with `-u ORCA_TERMINAL_HANDLE` and a stand-in `orca` first on `PATH`, so a real Orca is never reached even from an Orca terminal. Never `export HOME`. The only deletion is a guarded `rm -rf` of that folder at the end.

## What you're verifying

- A fixture replay prints the plain-text record, labelled as synthetic, with the counts the fixture holds, and writes nothing unless you ask for a snapshot.
- The snapshot is a versioned JSON file with mode 0600.
- The width, ASCII and sweep options do what `--help` says; bad values are refused with exit 2.
- The interactive screen answers the documented keys and never writes to Orca; `e` writes a record file with mode 0600.
- The gate: no option can make a replay call Orca, and `--questions` is refused without `--run` or with `--fixture`.

---

## Steps

### Step 1: set up and read the help

**Do:**

```bash
H=$(mktemp -d /tmp/e08.XXXXXX) && echo "H=$H"
case "$H" in /tmp/e08.*) ;; *) echo "H not under /tmp"; false ;; esac
mkdir -p "$H/home" "$H/bin" "$H/out"
cat > "$H/bin/orca" <<EOF
#!/bin/bash
echo "\$*" >> "$H/orca-calls.log"
exit 1
EOF
chmod 755 "$H/bin/orca"; : > "$H/orca-calls.log"
ob() { env -u ORCA_TERMINAL_HANDLE PATH="$H/bin:$PATH" HOME="$H/home" superclaude observe "$@"; }
ob --help | sed -n 1,6p
ob --help | grep -E '^  --(once|width|ascii|fixture|run|snapshot|questions|sweep-dir|sweep-max-age|help)'
```

**Expected result:** `H=/tmp/e08.<random>`. The help starts `Usage: superclaude observe [OPTIONS] [COMMAND] [ARGS]...`, then `Read-only terminal observer for Orca workers.`, and lists exactly these ten options: `--once`, `--width [160|116|80]`, `--ascii`, `--fixture TEXT`, `--run TEXT`, `--snapshot FILE`, `--questions`, `--sweep-dir DIRECTORY`, `--sweep-max-age FLOAT RANGE` (default `1200.0; x>0`) and `--help`. Source: real `--help` at v6.4.0; `commands.py:467-532`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: the fixture record, and the snapshot

**Do:**

```bash
ob --fixture base --once --snapshot "$H/out/snap.json" > "$H/out/base.txt"; echo "exit=$?"
wc -l < "$H/out/base.txt"
sed -n 1,7p "$H/out/base.txt" | cut -c1-150
grep -n 'dispatchId=w-001' "$H/out/base.txt" | cut -c1-120
stat -c '%a %s' "$H/out/snap.json"
jq -r 'keys | join(",")' "$H/out/snap.json"
jq -c '{schemaVersion,producer,source,scope,counts,collection,page,rows_n:(.rows|length)}' "$H/out/snap.json" | cut -c1-500
```

**Expected result:** (real run at v6.4.0; record built by `record_text`, `commands.py:259-285`; header `view.py:1349-1361`)

- `exit=0`, then `87` lines.
- Line 1 starts `ORCA OBSERVER  mode=fixture  SYNTHETIC FIXTURE base, not Orca data  scope=all  as of HH:MM:SS` (the time is the time you ran it).
- The next lines: `worker-list OK 0s  messages UNVERIFIED (not read)`; `collected 80 / reported 80  scope=all  source counts: active 54 / reclaimable 0 / retained 13 / released 13  runs seen: 8  SETTLED unavailable (no sou...`; `screen filter: none  historical rows on screen: hidden  (this record lists every collected row)`; `Human questions: source UNVERIFIED, 0 rows interpreted, not "no questions"`; `worker-reported, not questions`; `sweepState=stale | sweepAgeSeconds=<a large number>`. The sweep age keeps growing with the calendar because the fixture's sweep file has a fixed date; `stale` is expected.
- Row lines such as `8:dispatchId=w-001 | run=run-b | workerState=idle | dispatchStatus=active | terminalState=active | outcome=none | nextAction=none | liveness=alive (terminal) | evidenceAge=...h | ...` (the age in hours also grows with time).
- The snapshot: `600 <about 60000>` (real run `600 59767`; the size can differ a little with the time); keys `collection,counts,cycle,generatedAt,page,producer,rows,schemaVersion,scope,source,sweepAgeSeconds,sweepState`; `schemaVersion` 1, `producer` `{"name":"superclaude-observe","version":"6.4.0"}`, `source.namespace` `fixture:base`, `counts` `{"active":54,"reclaimable":0,"released":13,"retained":13}`, `collection` `{"changedDuringRead":false,"collected":80,"duplicatesIgnored":0,"state":"COMPLETE"}`, `page` `{"hasMore":false,"limit":100,"total":80}`, 80 rows. Each row has the keys `dispatchId, dispatchStatus, evidence, hostId, hostKind, liveness, nextAction, outcome, provider, role, runId, stage, sweepLifecycle, taskId, terminalState, workerState`. Source: `export.py` (`write_atomic` mode 0600), `snapshot.schema.json`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: a replay calls no Orca and writes nothing under HOME

**Do:**

```bash
wc -l < "$H/orca-calls.log"
find "$H/home" -type f | wc -l
```

**Expected result:** `0` and `0`. The stand-in `orca` logs every call and no replay made one (`FixtureSource`, `commands.py:179-181`); `--once` with no `--snapshot` writes only to stdout (`commands.py:259-285`), and the snapshot above went to the path you named under `$H/out`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: widths, ASCII and colour

**Do:**

```bash
ob --fixture base --once --width 80 --ascii > "$H/out/w80.txt"; echo "exit=$?"
wc -l < "$H/out/w80.txt"; sed -n 1,4p "$H/out/w80.txt"
grep -c 'COORDINATOR QUESTIONS' "$H/out/w80.txt"
LC_ALL=C grep -c -P '[^\x00-\x7F]' "$H/out/w80.txt"
ob --fixture base --once --width 116 | sed -n 1,2p | cut -c1-80
ob --fixture base --once --width 160 | sed -n 1,2p | cut -c1-80
ob --fixture base --once --width 80 | LC_ALL=C grep -c $'\x1b'
```

**Expected result:** (real run; `commands.py:273-277`; `docs/user-guide/observer.md` "Widths, colour and ASCII")

- `exit=0`, `24` lines (the screen height of a non-terminal), then the first four lines:

  ```text
  ORCA OBSERVER  SYNTHETIC FIXTURE base, not Orca data  scope=all        READ ONLY
  +- COORDINATOR QUESTIONS ------------------------------------------------------+
  | Human questions: source UNVERIFIED, 0 rows interpreted, not "no questions"   |
  | 26 historical hidden (h)                                                     |
  ```

- `COORDINATOR QUESTIONS` appears `1` time; the count of non-ASCII lines in the `--ascii` output is `0`.
- At 116 and 160 columns the first line is `ORCA OBSERVER  SYNTHETIC FIXTURE base, not Orca data  scope=all`, padded out to the width and ending `READ ONLY`, and the second line starts with a box-drawing frame (`┏━ COORDINATOR QUESTIONS ...`).
- The piped output holds no escape codes: the last command prints `0`. A screen-text run has no `mode=` and no `as of` part (`view.py:1362-1367`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: the sweep file age

**Do:**

```bash
ob --fixture base --once --sweep-max-age 99999999 | grep -n sweepState
ob --fixture base --once --sweep-max-age 10 | grep -n sweepState
ob --fixture base --once --sweep-max-age 0; echo "exit=$?"
```

**Expected result:** (real run; `commands.py:523-532`)

```text
7:sweepState=ok | sweepAgeSeconds=<large number>
7:sweepState=stale | sweepAgeSeconds=<large number>
Usage: superclaude observe [OPTIONS] [COMMAND] [ARGS]...
Try 'superclaude observe --help' for help.

Error: Invalid value for '--sweep-max-age': 0.0 is not in the range x>0.
exit=2
```

A limit of 0 is refused so the stale check cannot be switched off.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: other fixtures

**Do:**

```bash
for v in empty source-loss injection historical uneven question-cap-100 missing-fields long-identifiers shared-unmapped duplicate-out-of-order; do
  ob --fixture "$v" --once > "$H/out/v-$v.txt" 2>&1
  echo "$v exit=$? lines=$(wc -l < "$H/out/v-$v.txt") | $(sed -n 1p "$H/out/v-$v.txt" | cut -c1-100)"
done
sed -n 7,9p "$H/out/v-empty.txt"
sed -n 8,10p "$H/out/v-injection.txt" | cut -c1-90
```

**Expected result:** (real run) every variant exits 0 and its first line reads `ORCA OBSERVER  mode=fixture  SYNTHETIC FIXTURE <name>, not Orca data  scope... as of ...`. Line counts: `empty` 9, `source-loss` 12, `injection` 10, `historical` 16, `uneven` 87, `question-cap-100` 8, `missing-fields` 12, `long-identifiers` 11, `shared-unmapped` 10, `duplicate-out-of-order` 10. `empty` says `scope=bound  one Run only` and holds the lines `no observed items in this source window; not proof none exist` and `worker-list returned 0 workers in scope=bound`. `question-cap-100` and `missing-fields` say `scope unknown`. The `injection` fixture prints its worker states as plain text (for example `workerState=link text`, `nextAction=[bold]x[/bold]`): markup in Orca data is not interpreted. The fixture folder also holds `golden-*.json` variants (`golden-success`, `golden-stale`, `golden-missing`, `golden-contradictory` and four `golden-question-*`), which no run covered: UNVERIFIED (not run: no hand check was derived for them).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: refusals

**Do:**

```bash
ob --fixture nosuch --once; echo "exit=$?"
ob --questions --once; echo "exit=$?"
ob --questions --run run_0123456789ab --fixture base --once; echo "exit=$?"
ob --questions --run 'bad id' --once; echo "exit=$?"
ob --width 100 --once --fixture base; echo "exit=$?"
ob --fixture base < /dev/null; echo "exit=$?"
ob --fixture base --once --snapshot /proc/nope/snap.json > /dev/null; echo "exit=$?"
wc -l < "$H/orca-calls.log"
```

**Expected result:** (real run; `commands.py:53-56,74-79,198-212,259-285,430-439,445-464`)

| command | message | exit |
|---|---|---|
| `--fixture nosuch` | `Error: Invalid value for '--fixture': unknown fixture variant: 'nosuch'` (after the usage lines) | 2 |
| `--questions --once` | `--questions needs --run <runId>: it reads the questions of one named Run only` | 2 |
| `--questions --run run_0123456789ab --fixture base` | `--questions needs a live source; it cannot be combined with --fixture` | 2 |
| `--questions --run 'bad id'` | `Error: Invalid value for '--run': run-id: malformed run id` | 2 |
| `--width 100` | `Error: Invalid value for '--width': '100' is not one of '160', '116', '80'.` | 2 |
| `--fixture base` with no terminal on standard input | `interactive mode needs a terminal on standard input; use --once` | 2 |
| `--snapshot /proc/nope/snap.json` | `snapshot failed: [Errno 2] No such file or directory: '/proc/nope'` (the record still printed) | 1 |

The last line prints `0`: not one refusal reached Orca.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: the interactive screen (real terminal)

**Do:** in a real terminal (at least 80 columns wide; 120 is better), run the replay without `--once`. Set a throwaway home so the `e` key writes under it.

```bash
env -u ORCA_TERMINAL_HANDLE PATH="$H/bin:$PATH" HOME="$H/home" XDG_STATE_HOME="$H/state" superclaude observe --fixture base
```

Press, in this order: `j`, `j`, `Enter`, `d`, `Esc`, `m`, `e`, `q`.

**Expected result:** (keys from `src/superclaude/cli/observe/view.py:1643-1702`; `docs/user-guide/observer.md` "Keys"; a pseudo terminal drive of `j j Enter Esc m e q` was run when this guide was first written, at 51f0c9a1, and showed the points below; the keys code is unchanged at v6.4.0 but this step was `UNVERIFIED (not re-run at v6.4.0: needs a real terminal)`)

- The screen is a full-screen view headed `ORCA OBSERVER  SYNTHETIC FIXTURE base, not Orca data  scope=all` and `READ ONLY`, with a footer `j/k move  Enter detail  / filter  h history  e export  q quit  shown <n>/54` (the number depends on the screen height; `shown 24/54` at 40 lines).
- `j` and `k` move the selection; `Enter` opens the inspector (every id in full; the footer changes to `j/k move  d/u scroll  r rec  w watcher  x fold  e export  q quit`); `d` and `u` scroll it; `Esc` closes it. `/` filters rows, `h` shows or hides historical rows.
- `m` marks now: the text `changed since HH:MM (0)` appears.
- `e` exports: a file `observe-<time>.txt` appears in `$H/state/superclaude/observe/` with mode `600`, and the screen shows a message starting `exported`. In the run at 51f0c9a1 the file held 87 lines and began with the same first line as the `--once` record. No `snapshot.json` is written by a fixture session unless `--snapshot` is given (`commands.py:426`).
- `q` (or Ctrl-C) quits and restores the terminal. There is no refresh key.
- Check afterwards: `find "$H/state" -type f -printf '%m %P\n'` prints one line like `600 superclaude/observe/observe-2026-12-08T23-37-59Z.txt`, and `wc -l < "$H/orca-calls.log"` still prints `0`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: `--run` with a replay

**Do:**

```bash
ob --fixture base --once --run run-b | sed -n 1p | cut -c1-110
ob --fixture base --once --run run-b | wc -l
```

**Expected result:** the first line is the same as without `--run` (`... scope=all  as of ...`) and the line count is `87`: a fixture replay accepts a valid `--run` but keeps the fixture's own scope (real run at v6.4.0; the code path was not traced). Against a live Orca `--run <id>` is documented to read one Run only (`observe --help`): see step 10.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: live mode

**Do:** on a host where Orca is running, in a terminal that holds a Run: `superclaude observe --once`, then `superclaude observe`, then `superclaude observe --run <run id> --questions --once`.

**Expected result:** UNVERIFIED (not run: needs a live Orca; calling Orca was out of bounds for this run). Per code: the first line starts `ORCA OBSERVER  mode=live` and has no `SYNTHETIC FIXTURE` part (`view.py:1349-1361`); live mode makes only the two kinds of read named in the gate line above, at most every 15 seconds and at most 5 calls per read (`observe --help`); a live interactive session rewrites `snapshot.json` in `${XDG_STATE_HOME:-~/.local/state}/superclaude/observe/` once per read cycle (`commands.py:349-358,426`; `export.py:21,251-259`), mode 0600; with `--questions` the lines list the messages of type `question` of that one Run and no body is kept in the record or snapshot (`observe --help`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `--questions` with no `--run` | refused, exit 2 (step 7) | `commands.py:204-205` | ☐ |
| `--questions` with `--fixture` | refused, exit 2 (step 7) | `commands.py:202-203` | ☐ |
| any replay with a stand-in `orca` on `PATH` | zero Orca calls (steps 3 and 7) | `commands.py:179-181` | ☐ |
| `--sweep-max-age 0` | refused, so the stale check cannot be turned off (step 5) | `commands.py:523-532` | ☐ |
| `superclaude observe` on a host with no Orca | UNVERIFIED (not run: would need a host without Orca); the first read fails and the screen says the source is unavailable | n/a | ☐ |

## Cleanup

```bash
case "$H" in /tmp/e08.*) rm -rf -- "${H:?}" ;; *) echo "skip $H" ;; esac
```

## Overall result

☐ **PASS**: `observe` replays, records and refuses as above for v6.4.0
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
