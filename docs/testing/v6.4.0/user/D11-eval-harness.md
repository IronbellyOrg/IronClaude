# E2E Test Guide, `superclaude eval` and `/sc:cli-eval` (`v6.4.0`, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61; `superclaude --version` prints 6.4.0). Supersedes `docs/testing/master-51f0c9a1/user/D11-eval-harness.md`, which stays as history.

- **Supersedes:** `docs/testing/v5.0.0/user/D15-eval-harness.md` (the v5.0.0 guide). This guide was rebuilt by re-running every free step of D15 at the tag; what changed is listed under "What changed since the v5.0.0 guide".
- **Capability:** `superclaude eval` is the cliEval harness for maintainers: `list` shows the bundled eval suites, `describe` prints one suite after validation, `doctor` checks that the host can run evals, and `run` runs a suite and writes `summary.md`, `summary.json`, `summary.yaml` (and `junit.xml` on request) into a run folder; `/sc:cli-eval` is the Claude Code command that authors a new suite (`create`) or picks, runs and reports on an existing one (`run`).
- **Audience:** maintainer / QA (not an end-user feature)
- **Source of truth (all paths at the tag, `src/superclaude/cli/eval/...` unless noted):** `commands.py` (platform refusal `:598-610`, coverage roster `:627-660`, `doctor` `:821-921`, `eval_list` `:941-966`, `describe` `:1241-1281`, default output folder `:1331-1340`, null executor `:1357-1405`, summary line `:1530-1550`, `eval_run` `:1655-2004`); `config.py:42-70,227-248`; `artifact_layout.py:76,151-199`; `coverage.py`; `exit_codes.py:21-24`; `suites/` (15 manifests); `src/superclaude/hooks/hooks.json:149`; `src/superclaude/commands/cli-eval.md`; `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`; `superclaude eval --help` and the `--help` of its four subcommands
- **Est. time:** Tier A: 5 minutes. Tier B: 10 minutes (no model call). Tier C: not run by the guide author (one interactive Claude Code session).

## Which steps need what

| Tag | Meaning |
|---|---|
| `[FREE]` | Read-only. Writes nothing. |
| `[LOCAL-WRITE]` | Writes only under two folders that the Setup makes for this run with `mktemp`: `$W` (`/tmp/d11.<random>`) and `$ER` (`/tmp/eval-runs/d11.<random>`), where `$ER/t1` to `$ER/t7` are the run folders. No model, no network. |
| `[CLAUDE-SESSION]` | Needs the `claude` CLI logged in; model use. |

Tier A and Tier B (Steps 1 to 14) were run by the guide author at the tag against a throwaway home (twice: once with an empty `~/.claude` folder, once with a `settings.json` that carries the IronClaude hooks). Tier C (Step 15) was **not run**.

## Preconditions

- `superclaude` at this build installed for your user. `superclaude --version` prints `SuperClaude, version 6.4.0` (the tag v6.4.0, commit f06c16c61).
- A Linux host. `eval doctor` refuses any other system with exit 2 (`commands.py:598-610,843-849`); `list`, `describe` and `run` have no platform check in the code.
- `claude`, `make`, `jq` and `git` on your `PATH`, `claude --version` at least 0.5.0, and a `~/.claude/` folder: these are the HARD rows of `eval doctor` (Step 5). The steps use `jq` to read JSON.
- A bash shell, the same one for the whole guide: `$W` and `$ER` are shell variables that the Setup sets (if you open a new shell, set them again to the two folders the Setup printed). `/tmp/eval-runs` may already exist and hold other people's runs; this guide writes only into the one new folder `$ER` that `mktemp` makes inside it, so each run of the guide has its own folders and cannot touch another run's.
- These commands only **read** your `~/.claude` (`eval run` reads `~/.claude/settings.json` for its coverage gate, Step 13) and write nothing there. If you prefer not to point them at your real home, make a throwaway one and put `HOME="$TH"` in front of each `superclaude` command: `TH=$(mktemp -d) && mkdir -p "$TH/.claude"` (an empty `.claude` folder is enough for every step; Step 13 then takes its no-matcher branch).
- Every file Tier B creates is under `$W` or `$ER/t1`..`t7`.
- Tier C only (Step 15): the `claude` CLI logged in, and `uv` on your `PATH` (the `/sc:cli-eval` protocol runs the CLI as `uv run superclaude eval ...`).

## What you're verifying

- `eval list` shows **15** suites (**59** evals in total; `real` has 17) and exits 0; `eval describe` prints a validated suite as YAML or JSON and exits 2 for an unknown suite or eval id.
- `eval doctor --json --no-mcp` exits 0 on a ready host: 11 rows, no HARD failure, the four MCP rows skipped by the flag and `vendored.ptytest` a soft skip (the PTY harness is not shipped).
- `--output-dir` must be a strict sub-folder of `/tmp/eval-runs` or of `<current folder>/.dev/eval-runs`; the bare `/tmp/eval-runs` and any other path exit 2 with the scratch-root policy text, before anything is written (`config.py:227-248`).
- **Where a run writes its reports (re-checked by a real run).** `eval run --suite real --no-pty --no-mcp --output-dir $ER/t1 --junit` exits 0, marks all 17 evals `SKIPPED` (`--no-pty`), and writes `summary.md`, `summary.json`, `summary.yaml`, `junit.xml` and an empty `homes/` folder into **`$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<HHMMSSZ>-<8 hex>/`**. `--output-dir` is the output root, not the run folder: nothing lands directly in `$ER/t1` except the `.dev` folder (`commands.py:1723-1751`; `artifact_layout.py:174-199`). The v5.0.0 guide already said this; a scan note that suggested otherwise was wrong.
- **Results are not authoritative.** `eval run` always uses `_NullLifecycleExecutor`, which starts no Claude process and returns exit 0 with empty output for every eval (`commands.py:1357-1405`), and prints `eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.` on stderr unless `--json` is given (`commands.py:1879-1885`). Without `--no-pty` the `real` suite reports 17 `PASS` in well under a second (Step 12): that is the stub, not a test result.
- Exit codes of `eval run`: 0 clean, 1 at least one FAIL / ERRORED / TIMEOUT / XPASS, 2 harness rejection (bad flag, scratch-root violation, unknown suite or eval, coverage gate, disk budget), 3 interrupted (`commands.py:1989-2004`; `exit_codes.py:21-24`; `eval run --help`).
- `/sc:cli-eval run` lists suites through the CLI, asks you to pick one and confirm the exact command and flags, runs it, and reports per-eval status from `summary.json`, labelling an all-`SKIPPED` run as skipped (not passed) and a null-executor run as non-authoritative. Its `--unattended` worker mode needs `--suite` and `--output-dir` (Step 15).
- **Observed-as-coded at the tag** (record, do not mark FAIL):
  - `eval run` creates the run folder and its empty `homes/` before it looks up the suite and the `--eval` ids, so an unknown suite or eval id exits 2 but leaves that folder behind (`commands.py:1753-1811`; Step 11).
  - The coverage-gate failure message of `eval run` starts with `eval doctor:` (one formatter serves both commands, `commands.py:642-660,1828`; Step 13).
  - `eval run --help` says `--output-dir` "Defaults to `.dev/eval-runs/<run-id>/`"; the code uses `<current folder>/.dev/eval-runs/<YYYY-MM-DD>/<run-id>/` (`commands.py:1331-1340,1603`; Step 14).
  - Two runs of the same suite started in the same second get the same run id, because the id is a hash of the suite name and the start time in whole seconds (`artifact_layout.py:151-171`; the author's two runs in Step 11 (the `t4` and `t5` folders, suite `real`) and the two runs in Step 13 (suite `eval_smoke`) each printed one shared id).
  - The policy text lists "`--output-dir <path>` -- extends the allowlist", but the `--output-dir` value must itself sit under one of the two roots (`commands.py:1727-1751`; Step 6).

Settings this guide does not exercise: `--keep-home` (nothing to keep: the null executor passes and per-eval HOMEs are removed on PASS), `--timeout-mult` above 0, `--max-disk-mb` above 0 and the disk-budget breach, `eval doctor --parallel 15` on a host with less than 2.25 GB free RAM, and the `/sc:cli-eval create` pipeline (it writes a new suite into the package source and runs `/sc:spec-panel` and `/sc:adversarial`).

## What changed since the v5.0.0 guide (D15)

| Item | v5.0.0 guide | This guide (v6.4.0) | Evidence |
|---|---|---|---|
| Version line | `SuperClaude, version 5.0.0` | `SuperClaude, version 6.4.0` | Step 1 run |
| Suites | 17 suites, 87 evals; included `tasklist_deterministic_shape` and `workflow_vs_task_builder` | 15 suites, 59 evals; those two manifests are removed | Step 2 run; `git diff --stat v5.0.0 51f0c9a1 -- src/superclaude/cli/eval` shows both files deleted |
| `real` suite | 17 evals | 17 evals (unchanged) | Step 2, 3 runs |
| Coverage-gate pattern | `mcp__auggie__.*\|mcp__auggie-mcp__.*\|mcp__airis-mcp-gateway__auggie_.*` | the same plus `\|mcp__litellm__augment_code-.*`; the marker file name carries the new part | Step 13 run; `hooks.json:149` |
| Output location | nested under `<output-dir>/.dev/eval-runs/<date>/<run-id>/` | unchanged, re-checked | Step 8 run |
| `/sc:cli-eval` flags | `create` / `run` flags | adds `--unattended` and `--report-dir` (worker mode) | `commands/cli-eval.md` options table and "Unattended mode" section |

## What changed since the master-51f0c9a1 guide

- Nothing in the harness: `git diff 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0` is empty for `src/superclaude/cli/eval/`, `src/superclaude/commands/cli-eval.md` and `src/superclaude/skills/sc-cli-eval-protocol/`, so every `commands.py` / `config.py` line cite below still holds. Steps 1 to 14 and all `[FREE]` / `[LOCAL-WRITE]` edge-case rows were re-run at the tag, both with an empty `~/.claude` (the `no matcher` branch) and with a `settings.json` built from `src/superclaude/hooks/hooks.json` (the matcher branch, `grep -c` printed `1`, the gate stopped with exit 2); every line matched the expected results below. Only the version line, the `<install path>` and the run ids / dates differ.
- Counts re-measured at the tag: `eval list` shows 15 suites and 59 evals; `real` has 17; `src/superclaude/cli/eval/suites/` holds 15 `*.yaml` manifests; the coverage-gate matcher is still `src/superclaude/hooks/hooks.json:149`. On the author's host `claude --version` printed `2.1.347 (Claude Code)`, above the `0.5.0` floor of the `claude.min_version` row.
- Not re-run (still marked `UNVERIFIED` in the edge-case table): Ctrl-C exit 3, the non-Linux refusal and the `/sc:cli-eval` session rows. Step 15 stays unrun.

---

## Steps

### Setup (do this before Step 1, in the shell you will use for the whole guide)

**Do:**

```bash
W=$(mktemp -d /tmp/d11.XXXXXX) && mkdir -p /tmp/eval-runs && ER=$(mktemp -d /tmp/eval-runs/d11.XXXXXX) && echo "W=$W" && echo "ER=$ER"
case "$W" in /tmp/d11.*) ;; *) echo "STOP: W is not a /tmp/d11.* folder"; false;; esac
case "$ER" in /tmp/eval-runs/d11.*) ;; *) echo "STOP: ER is not a /tmp/eval-runs/d11.* folder"; false;; esac
```

**Expected result:** two lines, `W=/tmp/d11.<random>` and `ER=/tmp/eval-runs/d11.<random>`, and no `STOP` line. `mktemp` makes each folder new and unique, so no other run or earlier run of this guide shares them. `$W` is the working folder and `$ER` the root of this guide's run folders (`$ER/t1` to `$ER/t7`); the guide's own variable `R` (a run folder in Steps 9, 12 and 15) is a different one. A new shell loses both variables: set them again to the two folders printed here.

### Tier A: free smoke (read-only)

Run Tier A from `/tmp` (`cd /tmp`). These commands write nothing.

#### Step 1, Version and the `eval` subcommands `[FREE]`

**Do:**

```bash
cd /tmp
superclaude --version
superclaude eval --help | sed -n '/^Commands:/,$p'
superclaude eval run --help | grep -E -- '^  --(suite|parallel|eval|no-mcp|no-pty|output-dir|keep-home|timeout-mult|max-disk-mb|json|verbose|junit) '
```

**Expected result:**

```text
SuperClaude, version 6.4.0
Commands:
  describe  Print a validated, post-parameterize-expansion manifest.
  doctor    Verify host preconditions for ``superclaude eval run``.
  list      Enumerate suite manifests under ``cli/eval/suites/``.
  run       Run a cliEval suite end-to-end (FR-CLI1 / D-0072).
  --suite TEXT            Suite name, filename stem, or path to a manifest.
  --parallel INTEGER      Worker concurrency. Values below 1 clamp to 1;
  --eval TEXT             Filter to one or more post-expansion eval ids (e.g.
  --no-mcp                Mark MCP capabilities as skipped-by-flag (FR-CLI1 /
  --no-pty                Run without the vendored PTY harness (degrades
  --output-dir DIRECTORY  Destination directory for ``summary.{md,json,yaml}``
  --keep-home             Preserve per-eval HOME directories on PASS (default
  --timeout-mult FLOAT    Multiplier applied to each spec's ``timeout_sec``
  --max-disk-mb INTEGER   Disk-budget ceiling for ``output_dir`` in megabytes.
  --json                  Emit the run summary as JSON to stdout in addition
  --verbose               Print a human-readable summary line to stdout when
  --junit                 Also write a JUnit XML report (``junit.xml``) into
```

The full `run` help lists the exit codes 0, 1, 2 and 3 and the defaults `--parallel 8`, `--timeout-mult 1.0`, `--max-disk-mb 1024`. (source: real run at the tag; options `commands.py:1555-1654`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2, `eval list` `[FREE]`

**Do:**

```bash
cd /tmp
superclaude eval list; echo "exit=$?"
superclaude eval list --json | jq -r 'length, (map(.eval_count) | add)'
```

**Expected result:**

```text
superclaude eval list:
  - adversarial_merge_consistency (version 1.0, 3 evals)
  - agent_grounding_drift (version 1.0, 2 evals)
  - audit_wiring_guard (version 1.0, 2 evals)
  - cli_eval_skill_contract (version 1.0, 2 evals)
  - eval_cli_doc_parity (version 1.0, 3 evals)
  - eval_smoke (version 1.0, 3 evals)
  - freshness_blocks_unread_edit (version 1.0, 3 evals)
  - frontier_vs_cheap_combo (version 1.0, 4 evals)
  - hook_latency_drift (version 1.0, 3 evals)
  - installer_sync_drift (version 1.0, 1 eval)
  - model_capability_matrix (version 1.0, 8 evals)
  - post_release_command_contract (version 1.0, 4 evals)
  - real (version 1.0, 17 evals)
  - suite_schema_guard (version 1.0, 2 evals)
  - task_classification_contract (version 1.0, 2 evals)
exit=0
15
59
```

The count is after parameterized rows are expanded; a suite with one eval says `1 eval`. There is no `workflow_vs_task_builder` and no `tasklist_deterministic_shape` suite any more. (source: real run at the tag; `commands.py:941-966`, row format `commands.py:740-753`; manifests in `src/superclaude/cli/eval/suites/`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3, `eval describe` `[FREE]`

**Do:**

```bash
cd /tmp
superclaude eval describe --suite eval_smoke | grep -E '^(name|version):|^- id:|^  no_pty:|^- name:'; echo "exit=${PIPESTATUS[0]}"
superclaude eval describe --suite eval_smoke --json | jq -r '.evals[].id'
superclaude eval describe --suite eval_smoke --eval ES2 | head -3
```

**Expected result:**

```text
name: eval_smoke
version: '1.0'
- name: claude
- name: jq
- name: make
- name: git
- id: ES1
  no_pty: skip
- id: ES2
  no_pty: skip
- id: ES3
  no_pty: skip
exit=0
ES1
ES2
ES3
id: ES2
title: eval list --json enumerates suite manifests
category: cli-smoke
```

Default output is YAML, `--json` gives JSON, `--eval` prints only that eval. `--suite` also accepts a file stem or a path to a manifest. Every `eval_smoke` eval carries `no_pty: skip`, so `--no-pty` skips the whole suite. (source: real run at the tag; `commands.py:1241-1281`; `eval describe --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4, `eval describe` rejections `[FREE]`

**Do:**

```bash
cd /tmp
superclaude eval describe --suite nope; echo "exit=$?"
superclaude eval describe --suite eval_smoke --eval ES9; echo "exit=$?"
```

**Expected result:**

```text
eval describe: SuiteNotFound: no manifest matched --suite 'nope' in <install path>/superclaude/cli/eval/suites
exit=2
eval describe: EvalNotFound: eval 'ES9' not in suite 'eval_smoke' (known: ES1, ES2, ES3)
exit=2
```

`<install path>` is the folder that holds the `superclaude` package of your install (`site-packages` for a normal install; the guide author ran from a source checkout, so it was `<checkout>/src`). (source: real run at the tag; `commands.py:1272-1281`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5, `eval doctor` `[FREE]`

**Do:**

```bash
cd /tmp
superclaude eval doctor --json --no-mcp | jq -c '{hard_failures, skip_flags, soft_skips, coverage_gate, rows: (.report|length)}'; echo "exit=${PIPESTATUS[0]}"
superclaude eval doctor --json --no-mcp | jq -r '.report[] | "\(.name) \(.passed) \(.failure_mode)"'
superclaude eval doctor --no-mcp | tail -3; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

```text
{"hard_failures":[],"skip_flags":["--no-mcp"],"soft_skips":["mcp_server.auggie","mcp_server.auggie-mcp","mcp_server.airis-mcp-gateway","mcp_server.tavily","vendored.ptytest"],"coverage_gate":{"requested":false,"status":"skipped"},"rows":11}
exit=0
binary.claude true hard
binary.make true hard
binary.jq true hard
binary.git true hard
mcp_server.auggie false skip
mcp_server.auggie-mcp false skip
mcp_server.airis-mcp-gateway false skip
mcp_server.tavily false skip
claude.min_version true hard
filesystem.claude_home true hard
vendored.ptytest false skip
skip flags: --no-mcp
all HARD capabilities satisfied
soft skips: mcp_server.auggie, mcp_server.auggie-mcp, mcp_server.airis-mcp-gateway, mcp_server.tavily, vendored.ptytest
exit=0
```

The four MCP rows carry `skipped_by_flag: true`. `vendored.ptytest` is a soft skip on every install: its detail says `<install path>/superclaude/cli/eval/pty/__init__.py not found (vendored at M2)`. A missing HARD row prints `eval doctor: HARD failures` on stderr and exits 2 (edge cases). (source: real run at the tag; `commands.py:821-921`; `eval doctor --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6, The scratch-root rule, checked by `doctor --output-dir` `[FREE]`

**Do:**

```bash
cd /tmp
superclaude eval doctor --no-mcp --output-dir $ER/t1 >/dev/null; echo "exit=$?"
ls -d $ER/t1 2>/dev/null || echo "no t1"
superclaude eval doctor --no-mcp --output-dir /tmp/eval-runs >/dev/null; echo "exit=$?"
superclaude eval doctor --no-mcp --output-dir $W/out 2>&1 >/dev/null | head -1; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

```text
exit=0
no t1
eval doctor: scratch path escapes AC12 allowlist: path=/tmp/eval-runs resolved=/tmp/eval-runs allowed=[/tmp/eval-runs, /tmp/.dev/eval-runs]

cliEval scratch root policy (AC12 / OPS-002):
  Scratch HOMEs, per-eval working trees, and --output-dir targets MUST
  resolve under one of these allowed roots:
    1. /tmp/eval-runs/        -- canonical M1 scratch root
    2. <repo>/.dev/eval-runs/ -- repo-relative scratch root
    3. --output-dir <path>    -- extends the allowlist for the current
                                  invocation only (call-scoped, never
                                  mutates EvalConfig.allowed_scratch_roots)
  Anything else is rejected before any filesystem write.
  Authoritative reference: docs/eval/scratch-roots.md.
exit=2
eval doctor: scratch path escapes AC12 allowlist: path=$W/out resolved=$W/out allowed=[/tmp/eval-runs, /tmp/.dev/eval-runs]
exit=2
```

`doctor --output-dir` only checks the path and creates nothing. The second allowed root is `.dev/eval-runs` under the current folder (here `/tmp`), not a fixed repo path. Only strict sub-folders pass: the bare root is refused. `docs/eval/scratch-roots.md` is a file in the source repository, not installed. Observed-as-coded: item 3 of the policy does not let an arbitrary `--output-dir` through (third command). (source: real run at the tag; `commands.py:851-859`; policy `config.py:42-53`; roots `config.py:65-70`; check `config.py:227-248`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local runs (no model call)

Run Tier B in one terminal, in the order given.

#### Step 7, Enter the sandbox `[LOCAL-WRITE]`

**Do:**

```bash
cd "$W" && pwd
grep -c 'mcp__auggie__' ~/.claude/settings.json 2>/dev/null || echo "no matcher"
```

**Expected result:** the folder `$W` (`/tmp/d11.<random>`). In the expected results below, `$W` and `$ER` stand for the two folders the Setup printed. The last line is a number of at least `1` if the IronClaude hooks are installed in your `~/.claude/settings.json` (the `auggie-flag-clear.sh` PostToolUse matcher, `hooks.json:149`), else `0` or `no matcher`. Write it down: Step 13 depends on it. (source: the same grep, pointed at a `settings.json` built from the tag's `hooks.json`, printed `1`; with no `settings.json` the `grep -c` fails and the `echo` branch prints `no matcher`, which is the shell logic of the command itself; Step 13 was run on both kinds of home)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8, `eval run --suite real --no-pty` with JUnit `[LOCAL-WRITE]`

**Do:**

```bash
cd $W
superclaude eval run --suite real --no-pty --no-mcp --output-dir /tmp/eval-runs --junit; echo "exit=$?"
superclaude eval run --suite real --no-pty --no-mcp --output-dir $ER/t1 --junit; echo "exit=$?"
find $ER/t1 -mindepth 1 | sort
```

**Expected result:**

```text
scratch path escapes AC12 allowlist: path=/tmp/eval-runs resolved=/tmp/eval-runs allowed=[/tmp/eval-runs, $W/.dev/eval-runs]

cliEval scratch root policy (AC12 / OPS-002):
  ... (the same nine policy lines as Step 6)
exit=2
eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.
exit=0
$ER/t1/.dev
$ER/t1/.dev/eval-runs
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<RUN>/homes
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<RUN>/junit.xml
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<RUN>/summary.json
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<RUN>/summary.md
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<RUN>/summary.yaml
```

The bare root is refused before anything is written (no `eval run:` prefix on this message). `<YYYY-MM-DD>` is today's UTC date and `<RUN>` is `<HHMMSSZ>-<8 hex>`, the UTC start time plus a hash of the suite name and start time (the author's run at the tag: `2026-12-15` and `125026Z-41de61e6`); `homes/` stays empty. The WARNING goes to stderr. This is the real location of the reports: under `.dev/eval-runs/<date>/<run>/` inside `--output-dir`, not directly in it. (source: real run at the tag; scratch root `commands.py:1723-1751`; layout `artifact_layout.py:174-199`; WARNING `commands.py:1879-1885`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9, Read the reports `[FREE]`

**Do:**

```bash
R=$(ls -d $ER/t1/.dev/eval-runs/*/*/); echo "$R"
grep '^## Result' "$R/summary.md"
jq -c '.totals' "$R/summary.json"
jq -c '.counts' "$R/summary.json"
jq -r '.evals[] | "\(.eval_id) \(.status) \(.skip_reason)"' "$R/summary.json" | head -3
jq -r '.evals | length' "$R/summary.json"
grep -o 'tests="[0-9]*" failures="[0-9]*" errors="[0-9]*" skipped="[0-9]*"' "$R/junit.xml"
grep -E '^(run_id|parallel|manifest_version):' "$R/summary.yaml"
```

**Expected result:**

```text
$ER/t1/.dev/eval-runs/<YYYY-MM-DD>/<RUN>/
## Result: 0 passed, 0 failed, 17 skipped, 0 errored, 0 interrupted, 0 timeout
{"passed":0,"failed":0,"skipped":17,"errored":0,"interrupted":0,"timeout":0}
{"manifest_n":17,"expanded_n_prime":17,"kept_k":0,"skipped_s":17,"kept_plus_skipped_equals_n_prime":true}
E1 SKIPPED --no-pty
E2.1 SKIPPED --no-pty
E2.2 SKIPPED --no-pty
17
tests="17" failures="0" errors="0" skipped="17"
run_id: <RUN>
manifest_version: '1.0'
parallel: 8
```

`summary.json` has the top-level keys `artifacts`, `counts`, `duration_sec`, `evals`, `finished_at`, `manifest_version`, `parallel`, `run_id`, `started_at`, `suite`, `totals`. `summary.md` starts `# Eval Run: <start time> / <RUN>`, has a `**Suite:**` line with the path of `real.yaml`, then the `## Result` line, a table row per eval (E1, E2.1 to E2.3, E3 to E7, E9 to E16) with status `SKIPPED` and note `--no-pty`, and a `## Counts` list. Every `real` eval is tagged `no_pty: skip`, and with `--no-pty` such an eval is marked `SKIPPED` before any per-eval HOME is made. A skipped run is not a pass. (source: real run at the tag; skip `commands.py:1888-1905`; summary fields `commands.py:1953-1974`; `suites/real.yaml`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10, `--verbose` and `--json` `[LOCAL-WRITE]`

**Do:**

```bash
cd $W
superclaude eval run --suite real --no-pty --no-mcp --output-dir $ER/t2 --verbose; echo "exit=$?"
superclaude eval run --suite real --no-pty --no-mcp --output-dir $ER/t3 --json 2>&1 | head -2; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:**

```text
eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.
run <RUN>: 0P/0F/17S/0E/0I/0T in 0.00s -> $ER/t2/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
exit=0
{
  "run_id": "<RUN>",
exit=0
```

`--verbose` adds the one-line summary (passed / failed / skipped / errored / interrupted / timeout). `--json` prints the whole summary on stdout and suppresses the WARNING, even with stderr merged as here: use `--verbose` when you need to see it. (source: real run at the tag; summary line `commands.py:1530-1550,1983-1984`; JSON `commands.py:1979-1982`; WARNING guard `commands.py:1879`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11, `--eval` filter and an unknown id `[LOCAL-WRITE]`

**Do:**

```bash
cd $W
superclaude eval run --suite real --no-pty --no-mcp --eval E1 --eval E2.1 --output-dir $ER/t4 --verbose 2>/dev/null; echo "exit=$?"
superclaude eval run --suite real --no-pty --no-mcp --eval E99 --output-dir $ER/t5; echo "exit=$?"
find $ER/t5 -mindepth 1 | sort
```

**Expected result:**

```text
run <RUN>: 0P/0F/2S/0E/0I/0T in 0.00s -> $ER/t4/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
exit=0
eval run: EvalNotFound: no specs match ['E99'] in suite='real'
exit=2
$ER/t5/.dev
$ER/t5/.dev/eval-runs
$ER/t5/.dev/eval-runs/<YYYY-MM-DD>
$ER/t5/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
$ER/t5/.dev/eval-runs/<YYYY-MM-DD>/<RUN>/homes
```

`--eval` can be repeated. Observed-as-coded: the unknown id exits 2 only after the run folder and `homes/` were created, and no summary is written; `--suite nope` behaves the same way. The two commands may print the same `<RUN>` when they start in the same second. (source: real run at the tag; `commands.py:1753-1811`; `eval run --help`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12, Without `--no-pty`: the null executor "passes" everything `[LOCAL-WRITE]`

**Do:**

```bash
cd $W
superclaude eval run --suite real --no-mcp --output-dir $ER/t6 --verbose; echo "exit=$?"
R=$(ls -d $ER/t6/.dev/eval-runs/*/*/)
ls "$R"; ls "$R/per-eval" | wc -l; ls "$R/homes" | wc -l
```

**Expected result:**

```text
eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.
run <RUN>: 17P/0F/0S/0E/0I/0T in <well under 1>s -> $ER/t6/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
exit=0
homes
per-eval
summary.json
summary.md
summary.yaml
17
0
```

All 17 evals report `PASS` within a fraction of a second (the author's run: 0.31 s and 0.39 s), but no Claude process was started: the executor's `spawn` and `inject` do nothing and `observe` returns exit 0 with empty output. `per-eval/<id>/artifacts/` folders are created and stay empty; per-eval HOMEs are removed on PASS. This is the plumbing check the WARNING refers to, not a real test result. (source: real run at the tag; `commands.py:1357-1405,1906-1916`; `eval run --help` `--keep-home`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13, The coverage gate and the empty-HOME workaround `[LOCAL-WRITE]`

**Do:**

```bash
cd $W
superclaude eval run --suite eval_smoke --no-pty --no-mcp --output-dir $ER/t7 --verbose; echo "exit=$?"
ls -A $ER/t7/.dev/eval-runs/*/*/
TMPHOME=$(mktemp -d $W/home.XXXX)
HOME=$TMPHOME superclaude eval run --suite eval_smoke --no-pty --no-mcp --output-dir $ER/t7/empty-home --verbose; echo "exit=$?"
ls -A "$TMPHOME" | wc -l; rm -rf -- "${TMPHOME:?}"
```

**Expected result** when Step 7 printed a number of at least `1` (IronClaude hooks installed):

```text
eval doctor: coverage gate FAILED — uncovered matcher patterns:
  - PostToolUse: mcp__auggie__.*|mcp__auggie-mcp__.*|mcp__airis-mcp-gateway__auggie_.*|mcp__litellm__augment_code-.*
exit=2
coverage_missing:mcp__auggie__.__mcp__auggie-mcp__.__mcp__airis-mcp-gateway__auggie_.__mcp__litellm__augment_code-._
homes
eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.
run <RUN>: 0P/0F/3S/0E/0I/0T in 0.00s -> $ER/t7/empty-home/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
exit=0
0
```

Before any eval starts, `eval run` reads every auggie / AIRIS / augment tool matcher in `~/.claude/settings.json` and requires an eval in the selected suite to cover it. `eval_smoke` covers none, so the run stops with exit 2 and an empty `coverage_missing:<pattern>` marker file in the run folder; `real` covers them (E2.1 to E2.3), which is why Steps 8 to 12 passed the gate. With `HOME` pointing at an empty folder there is no `settings.json`, the matcher set is empty, the gate passes, and the run writes nothing into that HOME. Observed-as-coded: the message starts with `eval doctor:`.

When Step 7 printed `0` or `no matcher`: the first command already passes (`run <RUN>: 0P/0F/3S/0E/0I/0T ...`, exit 0) and the folder holds `homes` and the three `summary.*` files; the second command gives the same result. (source: real runs at the tag, both branches; gate `commands.py:1813-1829`; message `commands.py:642-660`; matcher `src/superclaude/hooks/hooks.json:149`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14, Default output folder (no `--output-dir`) `[LOCAL-WRITE]`

**Do:**

```bash
cd $W
superclaude eval run --suite real --no-pty --no-mcp --verbose 2>/dev/null; echo "exit=$?"
find $W/.dev -maxdepth 3 | sort
```

**Expected result:**

```text
run <RUN>: 0P/0F/17S/0E/0I/0T in 0.00s -> $W/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
exit=0
$W/.dev
$W/.dev/eval-runs
$W/.dev/eval-runs/<YYYY-MM-DD>
$W/.dev/eval-runs/<YYYY-MM-DD>/<RUN>
```

Without `--output-dir` the run folder is `.dev/eval-runs/<date>/<run-id>/` under the current folder, wherever you are: run `eval run` from a scratch folder, not from a repository you care about. Observed-as-coded: `eval run --help` names `.dev/eval-runs/<run-id>/` without the date level. (source: real run at the tag; `commands.py:1331-1340,1603,1738-1748`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: Claude Code session (not run by the guide author)

#### Step 15, `/sc:cli-eval run` `[CLAUDE-SESSION]`

**Do:** in a shell, prepare a scratch project and start `claude` in it:

```bash
mkdir -p $W/proj && cd $W/proj && claude
```

Send this prompt. When it asks you to confirm the invocation, ask for `--no-pty --no-mcp --output-dir <the ER folder>/t7/cli-eval --verbose`, typing the real path that `echo "$ER"/t7/cli-eval` prints in your shell (the Claude session does not see your shell variables, so a literal `$ER` would expand to nothing there and the run would be refused by the scratch-root rule); if it offers the empty-HOME workaround, accept it:

```text
/sc:cli-eval run --suite eval_smoke
```

Then, in a shell:

```bash
ls -d $ER/t7/cli-eval/.dev/eval-runs/*/*/
R=$(ls -d $ER/t7/cli-eval/.dev/eval-runs/*/*/ | tail -1); ls -A "$R"
jq -c '.totals' "$R/summary.json" 2>/dev/null || echo "no summary"
ls -A $W/proj
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session and model use)`. By reading the command and skill files:

- The session loads the `sc:cli-eval-protocol` skill and first delegates a fresh read of the eval docs and CLI flags (the `eval-docs-loader` agent) before running anything (`commands/cli-eval.md` "Activation"; `SKILL.md` Wave 0).
- It runs `uv run superclaude eval list --json`, shows the suite (pre-selected by `--suite`), may show the `eval describe` details (three evals, all `no_pty: skip`), and asks you to confirm the exact command and flags. It warns that `--no-pty` turns these evals into `SKIPPED` and that the coverage gate can stop the run with exit 2.
- If your `settings.json` has the auggie matcher (Step 7), the first run exits 2 at the coverage gate and it offers the empty-HOME rerun (`TMPHOME=$(mktemp -d) HOME=$TMPHOME ...; rm -rf "$TMPHOME"`).
- Its report (from the `eval-run-reporter` agent) gives the run folder, the exit code, and 3 `SKIPPED` evals with reason `--no-pty`; it says the run was skipped, not passed, and labels the result NON-AUTHORITATIVE because of the null-executor WARNING.
- The shell check shows one run folder (two if the gate stopped the first run: the first holds only `coverage_missing:...` and `homes`), the last with `homes`, `summary.json`, `summary.md`, `summary.yaml` and totals `{"passed":0,"failed":0,"skipped":3,"errored":0,"interrupted":0,"timeout":0}` (the totals follow from Step 13's real run of the same suite; the session's own behaviour is the unverified part). `$W/proj` stays empty.
- The wording, menus and order are the model's choices and are not fixed; the files on disk are. (source: `src/superclaude/commands/cli-eval.md`; `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` waves for the run pipeline and error-handling table)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional but recommended)

Run these from `$W` after Step 14. Rows tagged `(real run)` were run at the tag and printed the text shown; the others are marked.

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` `superclaude eval run --suite real --timeout-mult 0 --output-dir $ER/t7/x; echo "exit=$?"; ls -d $ER/t7/x` | `eval run: --timeout-mult must be > 0; got 0.0`, `exit=2`, and no `x` folder (checked before any write) (real run) | `commands.py:1697-1702` | ☐ |
| `[FREE]` `superclaude eval run --suite real --max-disk-mb -1 --output-dir $ER/t7/x; echo "exit=$?"` | `eval run: --max-disk-mb must be >= 0; got -1 (use 0 to disable the budget)` and `exit=2` (real run) | `commands.py:1704-1710` | ☐ |
| `[LOCAL-WRITE]` `superclaude eval run --suite real --no-pty --no-mcp --parallel 99 --output-dir $ER/t7/p99 --json \| jq .parallel` | `15`; with `--parallel 0` (output dir `$ER/t7/p0`) it is `1`. Out-of-range values are clamped, not refused (real run) | `commands.py:1692-1695`; `eval run --help` | ☐ |
| `[LOCAL-WRITE]` `superclaude eval run --suite nope --no-pty --output-dir $ER/t7/n; echo "exit=$?"` | `eval run: SuiteNotFound: no manifest matched --suite 'nope' in <install path>/superclaude/cli/eval/suites`, `exit=2`; the run folder with an empty `homes/` is left behind (observed-as-coded; real run) | `commands.py:1753,1785-1789` | ☐ |
| `[FREE]` `superclaude eval run --suite real --no-pty --output-dir $W/out >/dev/null 2>&1; echo "exit=$?"; ls -d $W/out` | `exit=2` and no `$W/out` (real run) | `commands.py:1727-1751` | ☐ |
| `[LOCAL-WRITE]` `mkdir -p empty; superclaude eval list --suites-dir $W/empty; echo "exit=$?"` | `superclaude eval list:`, then `  (no suites found)`, then `exit=0` (real run) | `commands.py:740-747,941-966` | ☐ |
| `[LOCAL-WRITE]` `mkdir -p bad; printf 'name: Bad\nversion: "1.0"\nevals: []\n' > bad/bad.yaml; superclaude eval list --suites-dir $W/bad; echo "exit=$?"` | `eval list: SchemaError: Manifest schema validation failed: $W/bad/bad.yaml` followed by four `  - $: '<field>' is a required property` lines (`defaults`, `description`, `optional_capabilities`, `required_binaries`), `exit=2` (real run) | `commands.py:958-966`; `suites/suite.schema.json` | ☐ |
| `[FREE]` `superclaude eval doctor --output-dir $W/bad/bad.yaml; echo "exit=$?"` | Click usage error ending `Error: Invalid value for '--output-dir': Directory '$W/bad/bad.yaml' is a file.` and `exit=2` (real run) | `commands.py:787-797` | ☐ |
| `[LOCAL-WRITE]` `T=$(mktemp -d $W/home.XXXX); HOME=$T superclaude eval doctor --no-mcp; echo "exit=$?"; rm -rf -- "${T:?}"` | The checklist shows `[XX] ~/.claude/ directory exists (HARD) -- <T>/.claude not found` and ends `HARD failures: filesystem.claude_home`; stderr then prints `eval doctor: HARD failures` and `  - filesystem.claude_home (~/.claude/ directory exists): <T>/.claude not found`; `exit=2`. The empty-HOME workaround is for `eval run`, not `doctor` (real run) | `commands.py:195-205,915-917` | ☐ |
| `[LOCAL-WRITE]` `superclaude eval doctor --no-mcp --check-coverage --suite eval_smoke >/dev/null; echo "exit=$?"` | With the auggie matcher in your `settings.json` (Step 7): stderr `eval doctor: coverage gate FAILED — uncovered matcher patterns:` plus the `PostToolUse` line, `exit=2`; without it, `exit=0`. With `--check-coverage --suite real`, `exit=0` (real run, matcher branch) | `commands.py:868-885,919-921` | ☐ |
| `[FREE]` Ctrl-C during `eval run` | Exit 3 (cooperative cancellation). `UNVERIFIED (not run)`: a run ends in well under a second, so there is no time to press Ctrl-C | `commands.py:1932-1939,1989-1990`; `exit_codes.py:24` | ☐ |
| `[FREE]` `eval doctor` on macOS or another non-Linux host | stderr `eval doctor: unsupported platform: 'Darwin'. The cliEval harness ships Linux-only for v1 (AC1, roadmap R-109). ...` and exit 2. `UNVERIFIED (not run: needs a non-Linux host)`; code only | `commands.py:598-610,843-849` | ☐ |
| `[CLAUDE-SESSION]` `/sc:cli-eval` with no argument | It stops and asks whether you want `create` or `run`; nothing is run. `UNVERIFIED (not run: needs a Claude Code session)` | `SKILL.md` "Required (STOP if missing)" | ☐ |
| `[CLAUDE-SESSION]` `/sc:cli-eval run --unattended --suite eval_smoke` (no `--report-dir`) | The run is refused before any work and the refusal is printed in chat only. `UNVERIFIED (not run: needs a Claude Code session)` | `commands/cli-eval.md` "Unattended mode", `Report directory` | ☐ |

## Cleanup

```bash
cd /tmp
case "$W" in /tmp/d11.*) rm -rf -- "$W";; *) echo "not removing W: it is not a /tmp/d11.* folder";; esac
case "$ER" in /tmp/eval-runs/d11.*) rm -rf -- "$ER";; *) echo "not removing ER: it is not a /tmp/eval-runs/d11.* folder";; esac
```

`$W` and `$ER` were made by `mktemp` in the Setup, so no earlier or concurrent run shares them, and the `case` lines refuse to remove anything that is not under `/tmp/d11.` or `/tmp/eval-runs/d11.`. The shared folder `/tmp/eval-runs` and everyone else's runs in it are not touched. If you opened a new shell and lost `$W` or `$ER`, set them to the two folders the Setup printed before you run this; if they are empty the `case` lines print "not removing" and do nothing. Tier A wrote nothing. If you made a throwaway home (`$TH`), remove it too, only if it starts with `/tmp/`. What stays under your real `~/.claude` after Step 15 is the session in your Claude Code history and what the installed hooks write for any session.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c61)`
