# E2E Test Guide, `superclaude swarm` (`v6.4.0`, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61; `superclaude --version` prints 6.4.0). Supersedes `docs/testing/master-51f0c9a1/user/D10-swarm.md`, which stays as history.

- **Supersedes:** `docs/testing/v5.0.0/user/D14-swarm.md` (the v5.0.0 guide). The `/sc:swarm-wizard` part of that guide moved to `D13-cleanup-audit-swarm-wizard.md`. This guide was rebuilt by re-running every free step of D14 at the tag; what changed is listed under "What changed since the v5.0.0 guide".
- **Capability:** `superclaude swarm` sends one review prompt about one target file to several model "workers" (2 to 4), normalizes each answer with the lens recipe (a lens is a bundled review recipe such as `bare-review`), merges them into `merged.md` and writes a `return-contract.yaml` (the run's result file) that names the recommended next command. `validate-lenses`, `scaffold` and `validate` check the lens registry and job files, `status` and `logs` read a run's folder, `attach` and `kill` manage a detached tmux run (tmux is a terminal multiplexer that keeps a session alive after you leave). With `--transport stub` the whole thing runs in-process with fixed one-line answers: free, no proxy, no model.
- **Audience:** end user / operator
- **Source of truth (all paths at the tag, `src/superclaude/cli/swarm/...`):** `commands.py` (`validate_cmd` `:289`, `validate_lenses_cmd` `:460`, lens shortcut checks `:1164-1224`, detached launcher `:1268-1390`, `run_cmd` `:1610-2293`, resume `:2569-3040`, `status_cmd` `:3250`, `logs_cmd` `:3721`, `attach_cmd` `:3846`, `kill_cmd` `:4052`, `scaffold_cmd` `:4243`); `tmux.py:93-210`; `tui.py:74-94,241-280`; `preflight.py:117,142,1184-1240`; `models.py:65,331`; `lenses/__init__.py:108`; `transports/openai_compat.py:149-165`; `superclaude swarm --help` and the `--help` of each of its eight subcommands
- **Est. time:** Tier A: 2 minutes. Tier B: 15 minutes (no model call, no proxy). Tier C: 15 minutes (not run by the guide author).

## Which steps need what

| Tag | Meaning |
|---|---|
| `[FREE]` | Read-only. Writes nothing. |
| `[LOCAL-WRITE]` | Writes only under `/tmp/d10`. No network, no model. Uses the `stub` transport. |
| `[TMUX]` | Also needs `tmux` on your `PATH`, and you are not already inside a tmux session. |
| `[TTY]` | Needs a real interactive terminal. |
| `[PROXY]` | Needs T2 proxy credentials from your operator; paid model calls. |

Tier A and Tier B (Steps 1 to 16) were run by the guide author at the tag; the TUI step was run under a pseudo-terminal (`script`), not in a hand-held terminal. Tier C (Step 17) was **not run**: its expected result is `UNVERIFIED (not run: needs proxy credentials and paid model calls)` with the code-derived part spelled out.

## Preconditions

- `superclaude` at this build installed for your user: `superclaude --version` prints `SuperClaude, version 6.4.0` (the tag v6.4.0, commit f06c16c61).
- A throwaway home for `superclaude` itself. `swarm` does not need your home, but to be safe define this once in your terminal (it changes nothing outside your shell session) and read every `superclaude` below as `sc` if you want the protection:

  ```bash
  sc() { HOME="$TH" superclaude "$@"; }; TH=$(mktemp -d)
  ```

  (The guide author ran every step with a throwaway home.)
- A bash shell. `/tmp/d10` does not exist (`[ ! -e /tmp/d10 ] && echo OK` prints `OK`). Every file Tier B creates is under `/tmp/d10`.
- Steps 14 and 15 only: `tmux` on your `PATH`, and you are not inside a tmux session (`echo "${TMUX:-unset}"` prints `unset`). The detached, attach and kill paths refuse to run inside tmux (`tmux.py:93-107`).
- Step 13 only: a real interactive terminal (not a pipe, not an IDE output pane), because the `--tui` dashboard draws only when standard output is a TTY (`tui.py:74-94`).
- Run Tier B in one terminal, in the order given: later steps read the folders the earlier ones create.
- Tier B never calls a model. `--lens` runs use the `stub` transport by default: it answers every worker in-process with a fixed one-line body (`swarm run --help`, `--lens` option text). A stub run proves the plumbing, not a review.
- Tier C only (Step 17): proxy credentials issued by your operator in your shell: `T2ProxyUrl`, `T2ProxyKey` and at least three `T2Model0N` slots (`T2Model01`..`T2Model09`) (`transports/openai_compat.py:149-165`).

## What you're verifying

- `validate-lenses` reports `registry OK (9 entries inspected, 8 validated)`: eight bundled lenses plus the `custom` entry, which it skips.
- `scaffold --lens <name>` prints a starter job file (JSON) that `validate` accepts as is, with the `stub` transport and empty `target.path` / `output.dir`; `validate` exits 0 on a good file, 1 on a rule failure, 2 on unreadable or invalid JSON.
- A fresh `swarm run` writes the full output set into `--output`: `.swarm-state.json`, `manifest.json`, `execution-log.jsonl`, `execution-log.md`, one `.final.md`, one `.meta.json` and one `.raw.md` per worker, `merged.md`, `return-contract.yaml` and **`done.json`** (the finished-run marker; new compared with the v5.0.0 guide, `commands.py:2272-2284`).
- `--transport stub` can be named explicitly and gives the same file set as the `--lens` default (Step 6).
- `status` prints one `status: phase=... job_id=... updated=...` line (plus `terminal_status=` when the run is finished) and exits 0 for running or `success`, 1 for `partial` / `failed`, 2 for usage errors; `logs` prints the Markdown or JSONL event log.
- `--detached` starts a tmux session `swarm-<job_id>` and returns at once; **the detached run now produces the full output set** (Step 14). `attach` and `kill` exit 0 when no session exists; `kill --output` writes `done.json` with `terminal_status: killed`.
- `--tui` draws a live `SUPERCLAUDE SWARM` dashboard on a TTY and does nothing on a pipe; it cannot be combined with `--detached` or `--resume`.
- Rejected: `--lens custom` (in `run` and `scaffold`), unknown lens names, and the flag `--custom-prompt-dir`, which does not exist. Custom prompts go in a job file with `"lens": "custom"` and a `custom_prompt_dir` field.
- A target with fewer than 50 non-whitespace bytes stops the run before dispatch (`preflight.py:117,142`; edge cases).
- **Observed-as-coded at the tag** (record, do not mark FAIL):
  - With the `stub` transport every worker is labelled `lens-default-model-0`: one stub transport serves all slots, bound to the first model name.
  - `return-contract.yaml` still has empty `started` and `finished` fields (Step 8).
  - The log ends at the `dispatched` transition: the normalize and merge steps write no log events (Step 10).

Settings this guide does not exercise: `--target-line-cap`, `--timeout-sec`, `--label`, `--force-relens` beyond one edge row, `--auto-inject-guard`, `status --watch` beyond one step, `logs --follow` on a running job, and the seven lenses other than `bare-review`. All are listed by `superclaude swarm run --help`, `status --help` and `logs --help`.

## What changed since the v5.0.0 guide (D14)

| Item | v5.0.0 guide | This guide (v6.4.0) | Evidence |
|---|---|---|---|
| Version line | `SuperClaude, version 5.0.0` | `SuperClaude, version 6.4.0` | Step 1 run |
| Fresh run output | no `done.json` (only `kill --output` wrote it) | `done.json` is written by every finished run: `{"atomic_write": true, "contract_path": "<out>/return-contract.yaml", "terminal_status": "success"}` | Step 6 and 8 runs; `commands.py:2272-2284` |
| `--detached` | child ran without `--output`, so the folder held only `.swarm-detached-spec.json` and `status` exited 2 | child is started with `--output <folder> <snapshot>` (`commands.py:1347-1356`): the folder gets the full set and `status` reports `terminal_status=success` | Step 14 run |
| File count after a `--tui` run | 14 visible entries | 15 visible entries (`ls | wc -l`) or 16 with `ls -A`, because of `done.json` | Step 13 run |
| `--tui` dashboard | rows could vanish on an empty poll | the dashboard keeps at most four events per worker and keeps each worker's row | `tui.py:241-280` |
| Wizard | Step 18 of this guide | moved to `D13-cleanup-audit-swarm-wizard.md` | |
| Contract version | `'1.0'` | `'1.0'` (unchanged) | Step 8 run |

## What changed since the master-51f0c9a1 guide

- Only `src/superclaude/cli/swarm/reduce.py` (and a docstring in `recipes/bare_review_v1.py`) changed between 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 and v6.4.0 (`git diff --stat`). Steps 1 to 16 and the edge cases were re-run at the tag (editable install, `env -i` throwaway home, tmux present, the `--tui` step under `script`) and every line matched the old expected results; only the version line differs.
- New in Step 8: the `artifacts:` block of `return-contract.yaml` is filled from the files that exist when the contract is written: `manifest_path`, `state_path`, `event_log_jsonl`, `event_log_md`. `done_sentinel` stays `''` because `done.json` is written after the contract (`reduce.py:644-660` at the tag; `models.py:1531-1578`, `Artifacts`). Before this change a fresh run left all five empty.

---

## Steps

### Tier A: free smoke (read-only)

#### Step 1, Version and subcommands `[FREE]`

**Do:**

```bash
superclaude --version
superclaude swarm --help | sed -n '/^Commands:/,$p' | awk '{print $1}'
superclaude swarm run --help | grep -E -- '^  --(stdin|lens|resume|target|output|transport|reviewers|detached|tui) '
```

**Expected result:**

```text
SuperClaude, version 6.4.0
Commands:
attach
kill
logs
run
scaffold
status
validate
validate-lenses
  --stdin                         Consume the JobSpec JSON document from stdin
  --lens TEXT                     Shortcut: dispatch with the named lens (e.g.
  --resume TEXT                   T06.04 / FR-015 -- resume a prior swarm job
  --target PATH                   Override target.path on the resolved
  --output DIRECTORY              Override output.dir on the resolved JobSpec.
  --transport [openai_compat|stub]
  --reviewers INTEGER             B-1 -- override the bare-review reviewer
  --detached                      T07.11 / FR-014 -- launch the run inside a
  --tui                           INV-012 / FR-1 -- render a live Rich
```

The full `run` help says `--lens` defaults the transport to `stub`, `--reviewers` takes 2 to 4, and `--tui` is fresh-run only, needs a TTY and excludes `--detached`. It has no `--custom-prompt-dir`. (source: real run at the tag)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2, `validate-lenses` `[FREE]`

**Do:**

```bash
cd /tmp
superclaude swarm validate-lenses; echo "exit=$?"
superclaude swarm validate-lenses --warning-mode; echo "exit=$?"
```

**Expected result:**

```text
validate-lenses: registry OK (9 entries inspected, 8 validated)
exit=0
validate-lenses: registry OK (9 entries inspected, 8 validated)
exit=0
```

Nine registry entries (`bare-review`, `refactor-find`, `edge-case-hunt`, `spec-completeness`, `feasibility-probe`, `troubleshoot-hypothesis`, `doc-completeness`, `reflect-review`, `custom`); `custom` is not validated. `--warning-mode` changes only the failure branch (exit 0 instead of 1). (source: real run at the tag; `commands.py:460`; the nine names are the ones the `unknown lens` message in Step 5 lists, minus `custom`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3, `scaffold` piped into `validate` `[FREE]`

**Do:**

```bash
superclaude swarm scaffold --lens bare-review | superclaude swarm validate /dev/stdin; echo "exit=${PIPESTATUS[*]}"
superclaude swarm scaffold --lens bare-review | grep -E '"(lens|count|kind|path|dir|amalgamation_mode)":'
```

**Expected result:**

```text
validate: /dev/stdin OK
exit=0 0
    "kind": "cli"
  "lens": "bare-review",
    "count": 3,
    "kind": "stub",
    "kind": "file",
    "path": "",
    "dir": "",
  "amalgamation_mode": "normalize+merge",
```

The starter file uses the `stub` transport, three workers named `lens-default-model-0`..`2`, and empty `target.path` and `output.dir` that you must fill before a run. The `job_id` is `lens-bare-review-<8 hex characters>`, new on each call. (source: real run at the tag; `commands.py:4243`, `289`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local runs with the stub transport (no model call)

#### Step 4, Create the sandbox and the review target `[LOCAL-WRITE]`

**Do:** run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/d10 ] || echo "STOP: remove /tmp/d10 first"
mkdir -p /tmp/d10 && cd /tmp/d10
printf '# Sample\n\nThis file is the review target for the D10 swarm guide.\n\n- item one\n- item two\n' > target.md
tr -d ' \n\t' < target.md | wc -c
sha256sum target.md
```

**Expected result:** no `STOP` line, then `68`, then `53bc3adf543a836c2a15bed9a6df0a5d387ed77b4f38e8bee3952e7878ae777a  target.md`. A target needs at least 50 non-whitespace bytes or preflight stops the run (edge cases). The stub answer depends on the prompt, so this exact file gives the exact hashes shown in Step 8 (the contract records the first 12 characters of the checksum, `53bc3adf543a`). (source: real run at the tag; `preflight.py:142`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5, Rejected lens names, `--custom-prompt-dir` and flag conflicts `[FREE]`

**Do:** (these write nothing)

```bash
cd /tmp/d10
superclaude swarm run --lens custom --target /tmp/d10/target.md --output /tmp/d10/neg; echo "exit=$?"
superclaude swarm run --lens custom --custom-prompt-dir /tmp/d10 --target /tmp/d10/target.md --output /tmp/d10/neg; echo "exit=$?"
superclaude swarm scaffold --lens custom; echo "exit=$?"
superclaude swarm run --lens nope --target /tmp/d10/target.md --output /tmp/d10/neg; echo "exit=$?"
superclaude swarm run --lens bare-review --reviewers 5 --target /tmp/d10/target.md --output /tmp/d10/neg; echo "exit=$?"
superclaude swarm run --lens bare-review --tui --detached --target /tmp/d10/target.md --output /tmp/d10/neg; echo "exit=$?"
ls -d /tmp/d10/neg 2>/dev/null || echo "no /tmp/d10/neg"
```

**Expected result:**

```text
swarm run: --lens custom is not a shortcut (FR-021 escape hatch); supply a spec file with custom_prompt_dir set instead
exit=2
Usage: superclaude swarm run [OPTIONS] [SPEC_PATH]
Try 'superclaude swarm run --help' for help.

Error: No such option '--custom-prompt-dir'.
exit=2
swarm scaffold: --lens custom is not scaffoldable (FR-021 escape hatch); author a spec by hand with custom_prompt_dir set and validate via ``swarm validate``
exit=2
swarm run: unknown lens 'nope'; known lenses: bare-review, refactor-find, edge-case-hunt, spec-completeness, feasibility-probe, troubleshoot-hypothesis, doc-completeness, reflect-review
exit=2
swarm run: --reviewers must be an integer in [2, 4] (got 5); legacy AC-1.4 invariant
exit=2
swarm run --tui: --tui is mutually exclusive with --detached (the live dashboard requires a foreground run)
exit=2
no /tmp/d10/neg
```

(source: real run at the tag; custom and unknown `commands.py:1216-1224`, scaffold `4270`; reviewers `1818`; `--tui` with `--detached` `1747`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6, Stub run with `--lens bare-review`, default and explicit `--transport stub` `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d10
superclaude swarm run --lens bare-review --target /tmp/d10/target.md --output /tmp/d10/sw1; echo "exit=$?"
ls -A /tmp/d10/sw1
superclaude swarm run --lens bare-review --transport stub --target /tmp/d10/target.md --output /tmp/d10/sw1s; echo "exit=$?"
diff <(ls -A /tmp/d10/sw1) <(ls -A /tmp/d10/sw1s) && echo "same file set"
```

**Expected result:**

```text
swarm run: dispatched job (mode=lens, workers=3, results=3)
exit=0
.swarm-state.json
bare-review-00-lens-default-model-0.final.md
bare-review-00-lens-default-model-0.meta.json
bare-review-00-lens-default-model-0.raw.md
bare-review-01-lens-default-model-0.final.md
bare-review-01-lens-default-model-0.meta.json
bare-review-01-lens-default-model-0.raw.md
bare-review-02-lens-default-model-0.final.md
bare-review-02-lens-default-model-0.meta.json
bare-review-02-lens-default-model-0.raw.md
done.json
execution-log.jsonl
execution-log.md
manifest.json
merged.md
return-contract.yaml
swarm run: dispatched job (mode=lens, workers=3, results=3)
exit=0
same file set
```

Nothing on stderr. The `done.json` is new compared with v5.0.0. (source: real run at the tag; run flow `commands.py:1610-2293`; done marker `commands.py:2272-2284`; default transport `models.py:331` is `openai_compat` for a job file, while `--lens` and `scaffold` choose `stub`, per `swarm run --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7, Note the job id `[FREE]`

**Do:**

```bash
cat /tmp/d10/sw1/.swarm-state.json; echo
grep -o '"job_id": "[^"]*"' /tmp/d10/sw1/manifest.json
```

**Expected result:** the state file holds `"job_id": "lens-bare-review-<8 hex>"`, `"state": "terminal"` and an `updated` UTC time; `manifest.json` holds the same `job_id`. Write it down: later steps call it `<JOB>`. (source: real run at the tag; state writes `commands.py:2265-2270`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8, Read the contract, the merged file, one review and the done marker `[FREE]`

**Do:**

```bash
cd /tmp/d10
grep -E '^(contract_version|status|lens|workers_requested|workers_succeeded|workers_failed|amalgamation_mode|merged_path):' sw1/return-contract.yaml
grep -o '/sc:adversarial --compare <existing-review>,' sw1/return-contract.yaml
grep -c '^## From ' sw1/merged.md
grep -A1 '^## Verdict' sw1/bare-review-00-lens-default-model-0.final.md
ls sw1/*.raw.md 2>/dev/null | wc -l
grep -E '^(started|finished):' sw1/return-contract.yaml
cat sw1/done.json
grep -A5 '^artifacts:' sw1/return-contract.yaml
```

**Expected result:**

```text
contract_version: '1.0'
status: success
lens: bare-review
workers_requested: 3
workers_succeeded: 3
workers_failed: 0
amalgamation_mode: normalize+merge
merged_path: /tmp/d10/sw1/merged.md
/sc:adversarial --compare <existing-review>,
3
## Verdict
stub:lens-default-model-0:f34b2ba56163e1cf
3
started: ''
finished: ''
{
  "atomic_write": true,
  "contract_path": "/tmp/d10/sw1/return-contract.yaml",
  "terminal_status": "success"
}
artifacts:
  manifest_path: /tmp/d10/sw1/manifest.json
  state_path: /tmp/d10/sw1/.swarm-state.json
  event_log_jsonl: /tmp/d10/sw1/execution-log.jsonl
  event_log_md: /tmp/d10/sw1/execution-log.md
  done_sentinel: ''
```

The four filled `artifacts:` paths are absolute and each file exists (`ls` them); `done_sentinel` is empty on purpose: the contract is written before `done.json` (`reduce.py:644-660`). `--resume` (Step 12) writes the contract again and leaves the same four paths. `recommended_next_command` is `/sc:adversarial --compare <existing-review>,<the three .final.md paths> --suspect-source <the same three paths>`: replace `<existing-review>` with your own review file before you run it. `merged.md` has one `## From <model> (<ms>ms)` section per worker. Each review is the bare-review template with an empty findings table and the stub's one-line verdict. The three `.raw.md` files hold the exact transport text before normalization. Observed-as-coded: every worker is `lens-default-model-0`; `started` and `finished` stay empty. (source: real run at the tag; done marker `commands.py:2272-2284`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9, `status` and its exit codes `[FREE]`

**Do:** (replace `<JOB>` with the Step 7 job id)

```bash
cd /tmp/d10
superclaude swarm status --output /tmp/d10/sw1; echo "exit=$?"
superclaude swarm status --output /tmp/d10/sw1 --job <JOB>; echo "exit=$?"
superclaude swarm status --output /tmp/d10/sw1 --job wrong-id; echo "exit=$?"
superclaude swarm status --output /tmp/d10; echo "exit=$?"
superclaude swarm status --output /tmp/d10/sw1 --watch --watch-interval 0.1; echo "exit=$?"
```

**Expected result:**

```text
status: phase=terminal job_id=<JOB> updated=<UTC time> terminal_status=success
exit=0
status: phase=terminal job_id=<JOB> updated=<UTC time> terminal_status=success
exit=0
swarm status: job_id mismatch -- requested 'wrong-id', state carries '<JOB>'
exit=2
swarm status: state file not found: /tmp/d10/.swarm-state.json
exit=2
status: phase=terminal job_id=<JOB> updated=<UTC time> terminal_status=success
exit=0
```

`terminal_status=` is the contract's `status` and appears only once the phase is `terminal`; `partial` or `failed` gives exit 1 (edge cases). `--watch` stops at once on a finished job. (source: real run at the tag; `commands.py:3076-3090,3144-3173`; `swarm status --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10, `logs` in Markdown and JSONL `[FREE]`

**Do:**

```bash
cd /tmp/d10
superclaude swarm logs --output /tmp/d10/sw1; echo "exit=$?"
superclaude swarm logs --output /tmp/d10/sw1 --jsonl --lines 2 | cut -c1-40; echo "exit=${PIPESTATUS[0]}"
superclaude swarm logs --output /tmp/d10/sw1 --tail | wc -l; echo "exit=${PIPESTATUS[0]}"
superclaude swarm logs --output /tmp/d10/nope; echo "exit=$?"
```

**Expected result:** eight lines of the form `- [<time>] <event> worker=<n>: <fields>`: one `wave_transition` (`from=preflight_ok to=dispatching workers_requested=3`), a `worker_start` (`timeout_sec=180`) and a `worker_done` (`attempts=1 elapsed_ms=... http_code=200 model_id=lens-default-model-0 model_label=lens-default-model-0 status=success`) per worker, and a final `wave_transition` (`from=dispatching results_collected=3 success_count=3 to=dispatched`); the order of the worker lines can differ between runs; then `exit=0`. Then:

```text
{"event_type": "worker_done", "payload":
{"event_type": "wave_transition", "paylo
exit=0
8
exit=0
swarm logs: output directory not found: /tmp/d10/nope
exit=2
```

`--tail` (JSONL plus follow) prints the whole log and returns at once because the job is already `terminal`. The log ends at `dispatched`: the normalize and merge steps write no events. (source: real run at the tag; `commands.py:3721`, `3761`; `swarm logs --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11, Job-file and stdin input modes `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d10
superclaude swarm scaffold --lens bare-review -o /tmp/d10/job.json; echo "exit=$?"
superclaude swarm validate /tmp/d10/job.json; echo "exit=$?"
superclaude swarm run /tmp/d10/job.json --target /tmp/d10/target.md --output /tmp/d10/sw6; echo "exit=$?"
superclaude swarm scaffold --lens bare-review | superclaude swarm run --stdin --reviewers 2 --transport stub --target /tmp/d10/target.md --output /tmp/d10/sw7; echo "exit=$?"
ls /tmp/d10/sw7 | grep -c 'final.md$'
```

**Expected result:**

```text
swarm scaffold: wrote starter spec for lens 'bare-review' to /tmp/d10/job.json
exit=0
validate: /tmp/d10/job.json OK
exit=0
swarm run: dispatched job (mode=spec-file, workers=3, results=3)
exit=0
swarm run: dispatched job (mode=stdin, workers=2, results=2)
exit=0
2
```

`--target`, `--output` and `--transport` override the job file in every input mode; `--reviewers 2` sets the worker count. (source: real run at the tag; input modes `commands.py:1164-1224`; `swarm run --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12, `--resume` of a finished job `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d10
sha256sum sw1/*.raw.md > raw-before.sha256
superclaude swarm run --resume <JOB> --output /tmp/d10/sw1; echo "exit=$?"
sha256sum sw1/*.raw.md > raw-after.sha256
cmp raw-before.sha256 raw-after.sha256; echo "raw-inventory-and-bytes=$?"
ls sw1/*.raw.md | wc -l
superclaude swarm run --resume wrong-id --output /tmp/d10/sw1; echo "exit=$?"
grep -E '^(status|lens):' /tmp/d10/sw1/return-contract.yaml
grep -A1 '^recommended_next_command:' /tmp/d10/sw1/return-contract.yaml
```

**Expected result:**

```text
swarm run --resume: job_id=<JOB> workers=3 skipped=3 redispatched=0
exit=0
raw-inventory-and-bytes=0
3
swarm run --resume: job_id mismatch -- requested 'wrong-id', manifest carries '<JOB>'
exit=2
status: success
lens: bare-review
recommended_next_command: /sc:adversarial --compare <existing-review>,/tmp/d10/sw1/bare-review-00-lens-default-model-0.final.md,/tmp/d10/sw1/bare-review-01-lens-default-model-0.final.md,/tmp/d10/sw1/bare-review-02-lens-default-model-0.final.md
  --suspect-source /tmp/d10/sw1/bare-review-00-lens-default-model-0.final.md,/tmp/d10/sw1/bare-review-01-lens-default-model-0.final.md,/tmp/d10/sw1/bare-review-02-lens-default-model-0.final.md
```

All three workers have a `success` meta file, so none is sent again; `merged.md` and the contract are written again. The raw files keep identical bytes. YAML may wrap the next command differently; its parsed value is what matters. Replace `<existing-review>` before using it. (source: real run at the tag; `_run_resume_branch` `commands.py:2569`, mismatch `2680`, summary line `3033`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13, `--tui` on a terminal and on a pipe `[LOCAL-WRITE]` `[TTY]`

**Do:** (in a real interactive terminal)

```bash
cd /tmp/d10
superclaude swarm run --lens bare-review --target /tmp/d10/target.md --output /tmp/d10/sw4 --tui; echo "exit=$?"
ls -A /tmp/d10/sw4 | wc -l
superclaude swarm run --lens bare-review --target /tmp/d10/target.md --output /tmp/d10/sw5 --tui | cat; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:** first command: for under a second a box titled `SUPERCLAUDE SWARM` with a line `job: lens-bare-review-<8 hex>    state: <phase>    workers: 3    elapsed: <s>` and a table with columns `#`, `Model`, `Status`, `Elapsed`, one row per worker (`lens-default-model-0`, `success` or `running`); then the box stops and `swarm run: dispatched job (mode=lens, workers=3, results=3)` and `exit=0` print. `ls -A | wc -l` prints `16` (the Step 6 set, now with `done.json`, plus the hidden state file). Second command (standard output is a pipe): no box, only the `dispatched job` line and `exit=0`. The author's check of the first command ran under a pseudo-terminal, where two frames were drawn (workers 0 and 1 `success`, worker 2 `running`, then all three `success`, with `state: dispatching` in the last frame); on a real terminal the frames overwrite each other. Row retention across empty polls and the bound of four events per worker come from `tui.py:241-280`. (source: real run under `script` at the tag; TTY check `tui.py:74-94`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14, `--detached` launch `[LOCAL-WRITE]` `[TMUX]`

**Do:** (outside tmux)

```bash
cd /tmp/d10
echo "${TMUX:-unset}"; command -v tmux
superclaude swarm run --lens bare-review --target /tmp/d10/target.md --output /tmp/d10/sw2 --detached; echo "exit=$?"
for i in $(seq 1 30); do [ -f /tmp/d10/sw2/done.json ] && break; sleep 1; done
ls -A /tmp/d10/sw2
tmux ls 2>/dev/null | grep -c '^swarm-'
superclaude swarm status --output /tmp/d10/sw2; echo "exit=$?"
```

**Expected result:**

```text
unset
/usr/bin/tmux
swarm run: detached job_id=lens-bare-review-<8 hex> session=swarm-lens-bare-review-<8 hex> mode=lens
exit=0
.swarm-detached-spec.json
.swarm-state.json
bare-review-00-lens-default-model-0.final.md
bare-review-00-lens-default-model-0.meta.json
bare-review-00-lens-default-model-0.raw.md
bare-review-01-lens-default-model-0.final.md
bare-review-01-lens-default-model-0.meta.json
bare-review-01-lens-default-model-0.raw.md
bare-review-02-lens-default-model-0.final.md
bare-review-02-lens-default-model-0.meta.json
bare-review-02-lens-default-model-0.raw.md
done.json
execution-log.jsonl
execution-log.md
manifest.json
merged.md
return-contract.yaml
0
status: phase=terminal job_id=lens-bare-review-<8 hex> updated=<UTC time> terminal_status=success
exit=0
```

(`command -v tmux` may print another path.) The parent stages the job file (with your overrides) as `.swarm-detached-spec.json` and starts `tmux new-session -d -s swarm-<job_id>` running `<python> -m superclaude.cli.main swarm run --output <folder> <snapshot>` in the output folder. Because the child now gets `--output`, it writes the same set as a foreground run. With the stub the session closes within a second, so `tmux ls` shows no `swarm-` session (`0`) by the time the loop ends. Inside tmux the launch exits 2 with `swarm run --detached: tmux is not available (missing on PATH or already nested inside a tmux session); detached mode requires tmux` (edge cases). (source: real run at the tag; detached branch `commands.py:1268-1390`, child argv `commands.py:1347-1356`; tmux `tmux.py:93-177`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15, `attach` and `kill`, with a stand-in tmux session `[LOCAL-WRITE]` `[TMUX]`

Because the Step 14 session ends at once, this step uses plain tmux sessions named like swarm sessions (`swarm-<id>`); `attach` and `kill` look only for that name (`tmux.py:108-137`).

**Do:**

```bash
cd /tmp/d10
superclaude swarm attach lens-bare-review-00000000; echo "exit=$?"
superclaude swarm kill lens-bare-review-00000000; echo "exit=$?"
superclaude swarm kill 'bad:id'; echo "exit=$?"
tmux new-session -d -s swarm-d10-standin 'sleep 600'
superclaude swarm kill d10-standin --output /tmp/d10/sw3; echo "exit=$?"
tmux has-session -t swarm-d10-standin 2>/dev/null && echo "still live" || echo "session gone"
ls -A /tmp/d10/sw3; cat /tmp/d10/sw3/done.json; echo
superclaude swarm status --output /tmp/d10/sw3; echo "exit=$?"
superclaude swarm kill d10-standin --output /tmp/d10/sw3; echo "exit=$?"
```

**Expected result:**

```text
swarm attach: no live tmux session for job_id='lens-bare-review-00000000' (looked for 'swarm-lens-bare-review-00000000')
exit=0
swarm kill: no live tmux session for job_id='lens-bare-review-00000000' (looked for 'swarm-lens-bare-review-00000000'); treating as already-terminated
exit=0
swarm kill: invalid job_id: job_id 'bad:id' contains tmux-illegal characters: [':']
exit=2
swarm kill: terminated tmux session 'swarm-d10-standin' for job_id='d10-standin'
exit=0
session gone
.swarm-state.json
done.json
{
  "atomic_write": true,
  "contract_path": "",
  "terminal_status": "killed"
}

status: phase=terminal job_id=d10-standin updated=<UTC time>
exit=0
swarm kill: no live tmux session for job_id='d10-standin' (looked for 'swarm-d10-standin'); treating as already-terminated
exit=0
```

With no `return-contract.yaml` the `status` line has no `terminal_status=` and exits 0 ("status unknown"). `kill --output` creates the folder if needed and writes the terminal state and `done.json` even when no session was live.

Then attach to a live session (interactive):

```bash
tmux new-session -d -s swarm-d10-attach 'sleep 600'
superclaude swarm attach d10-attach; echo "exit=$?"
```

Your terminal switches to the tmux session (an empty pane running `sleep`). Press `Ctrl-b` then `d` to detach: you are back in your shell and `exit=0` is printed. Then run `superclaude swarm kill d10-attach` (exit 0). `UNVERIFIED (not rehearsed by the author: needs a hand-held terminal)`; by code reading, attach runs `tmux attach-session -t swarm-<id>` and returns its exit code. (source: real run of the first block at the tag; attach `commands.py:3846-3900`, `tmux.py:178-199`; kill `commands.py:4052-4120`, `tmux.py:200-210`; id rules `tmux.py:108-123`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16, `openai_compat` without credentials `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d10
env -u T2ProxyUrl -u T2ProxyKey -u T2Model01 -u T2Model02 -u T2Model03 -u T2Model04 -u T2Model05 -u T2Model06 -u T2Model07 -u T2Model08 -u T2Model09 superclaude swarm run --lens bare-review --transport openai_compat --target /tmp/d10/target.md --output /tmp/d10/px0; echo "exit=$?"
ls -A /tmp/d10/px0
superclaude swarm status --output /tmp/d10/px0; echo "exit=$?"
```

**Expected result:**

```text
swarm run: cannot construct 'openai_compat' transport -- T2 proxy env contract incomplete; missing: T2ProxyUrl, T2ProxyKey, T2Model01..9. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot.
exit=1
.swarm-state.json
manifest.json
status: phase=preflight_ok job_id=lens-bare-review-<8 hex> updated=<UTC time>
exit=0
```

The proxy settings are read after preflight and before dispatch, so the folder keeps the manifest and a `preflight_ok` state; no worker is started. `openai_compat` is also the transport of a job file that does not name one; `--lens` and `scaffold` choose `stub`. (source: real run at the tag; `commands.py:1965`; default `models.py:331`; message `transports/openai_compat.py:149-165`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: proxy run (not run by the guide author)

#### Step 17, Real reviewers through the T2 proxy `[PROXY]`

**Do:** (credentials in your shell as listed in Preconditions; three proxy calls)

```bash
cd /tmp/d10
for v in T2ProxyUrl T2ProxyKey T2Model01 T2Model02 T2Model03; do [ -n "$(printenv "$v")" ] && echo "$v set" || echo "$v MISSING"; done
superclaude swarm run --lens bare-review --transport openai_compat --target /tmp/d10/target.md --output /tmp/d10/px1; echo "exit=$?"
ls /tmp/d10/px1
superclaude swarm status --output /tmp/d10/px1; echo "exit=$?"
grep -E '^(status|workers_succeeded|workers_failed):' /tmp/d10/px1/return-contract.yaml
grep -E '^  (model_id|status|http_code):' /tmp/d10/px1/return-contract.yaml
```

**Expected result:** `UNVERIFIED (not run: needs proxy credentials and paid model calls)`. By code reading: five `set` lines (stop if any is `MISSING`). Then `swarm run: dispatched job (mode=lens, workers=3, results=3)` and `exit=0`. The folder holds the Step 6 file set, with the per-worker files named `bare-review-00-<T2Model01 value>`, `-01-<T2Model02 value>`, `-02-<T2Model03 value>` (characters other than letters, digits, `.`, `_`, `-` become `-`); worker `n` uses slot `T2Model0<n+1>`. Each `.final.md` holds real review text in the bare-review template; its findings are the model's judgement and are not fixed. The `status` line ends `terminal_status=success` (exit 0) when all three workers succeed, `partial` or `failed` (exit 1) otherwise; each worker's `status` is one of `success`, `timeout`, `parse_error`, `proxy_error`. With fewer than three model slots the run stops before dispatch: `swarm run: cannot construct 'openai_compat' transport -- T2 model pool has <n> model(s) but the job requests 3 worker(s); ...` and exit 1. (source: `commands.py:1965`; `transports/openai_compat.py:149-165,237-264`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

For the plain-language Claude Code guide to this command (`/sc:swarm-wizard`), see `D13-cleanup-audit-swarm-wizard.md`.

---

## Edge cases (optional but recommended)

Run these from `/tmp/d10` after Step 16. All rows were run at the tag and printed the text shown.

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` `printf 'tiny\n' > tiny.md; superclaude swarm run --lens bare-review --target /tmp/d10/tiny.md --output /tmp/d10/e1; echo "exit=$?"; ls -d /tmp/d10/e1` | `swarm run: preflight FAILED (1 rule(s))`, `  - imm4.target_too_small @ target.path: Target has 4 non-whitespace byte(s) after truncation; IMM-4 requires ≥50. STOP before dispatch.`, `exit=1`, and `ls` reports no `e1` folder | `preflight.py:117,142` | ☐ |
| `[FREE]` `superclaude swarm run --lens bare-review --target /tmp/d10/target.md --output /tmp/d10/target.md; echo "exit=$?"` | `Error: Invalid value for '--output': Directory '/tmp/d10/target.md' is a file.` and `exit=2` | `swarm run --help` (`--output DIRECTORY`) | ☐ |
| `[FREE]` `superclaude swarm run --lens bare-review --stdin </dev/null; echo "exit=$?"` | `swarm run: SPEC_PATH, --stdin, and --lens are mutually exclusive` and `exit=2` | `commands.py:1164` | ☐ |
| `[FREE]` `superclaude swarm run --force-relens --lens bare-review; echo "exit=$?"` | `swarm run: --force-relens requires --resume; it re-resolves the lens from the current registry on the resume path only` and `exit=2` | `commands.py:1731` | ☐ |
| `[FREE]` `superclaude swarm run --resume <JOB> --tui --output /tmp/d10/sw1; echo "exit=$?"` | `swarm run --tui: --tui is not supported with --resume (v1 scope = fresh-run only; resume does not enter the TUI loop)` and `exit=2` | `commands.py:1704` | ☐ |
| `[FREE]` `printf '{not json' > bad.json; superclaude swarm validate bad.json; echo "exit=$?"` | `validate: bad.json is not valid JSON (line 1, col 2): Expecting property name enclosed in double quotes` and `exit=2` | `commands.py:289` | ☐ |
| `[LOCAL-WRITE]` `sed 's/"kind": "stub"/"kind": "http"/' job.json > bad3.json; superclaude swarm validate bad3.json; echo "exit=$?"` | `validate: bad3.json FAILED (1 rule(s))`, `  - json_schema @ transport.kind: 'http' is not one of ['openai_compat', 'stub']`, `exit=1` | `commands.py:289` | ☐ |
| `[LOCAL-WRITE]` `sed 's/"count": 3/"count": 9/' job.json > c9.json; superclaude swarm run c9.json --target /tmp/d10/target.md --output /tmp/d10/e2; echo "exit=$?"` | a warning line `INV-005 / OQ-007 V1 warn-with-defaults: workers.count=9 exceeds configured pool size=3; clamping workers.count to 3 for job_id=lens-bare-review-<8 hex>.`, then `swarm run: dispatched job (mode=spec-file, workers=3, results=3)` and `exit=0` (`validate` accepts `count: 9`) | `preflight.py:1184-1240` | ☐ |
| `[LOCAL-WRITE]` `cp -r sw6 sw6p; sed -i 's/^status: success$/status: partial/' sw6p/return-contract.yaml; superclaude swarm status --output /tmp/d10/sw6p; echo "exit=$?"` | `status: phase=terminal job_id=... updated=... terminal_status=partial` and `exit=1` | `swarm status --help` | ☐ |
| `[FREE]` `TMUX=/tmp/x,1,0 superclaude swarm attach d10-x; echo "exit=$?"` | `swarm attach: tmux is not available (missing on PATH or already nested inside a tmux session); detached jobs require tmux` and `exit=2` | `tmux.py:93-107` | ☐ |
| `[FREE]` `TMUX=/tmp/x,1,0 superclaude swarm run --lens bare-review --target /tmp/d10/target.md --output /tmp/d10/e3 --detached; echo "exit=$?"; ls -d /tmp/d10/e3` | `swarm run --detached: tmux is not available (missing on PATH or already nested inside a tmux session); detached mode requires tmux`, `exit=2`, and `ls` reports no `e3` folder | `commands.py:1277-1284` | ☐ |

## Cleanup

```bash
tmux kill-session -t swarm-d10-attach 2>/dev/null; tmux kill-session -t swarm-d10-standin 2>/dev/null
cd /tmp && rm -rf /tmp/d10
```

Tier A wrote nothing. The stand-in tmux sessions run `sleep 600` and end by themselves after ten minutes. If you used the `sc` function, also remove its throwaway home (`case "$TH" in /tmp/*) rm -rf -- "$TH";; esac`, which removes it only if `$TH` starts with `/tmp/`).

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c61)`
