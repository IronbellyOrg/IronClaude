# Swarm

covers: cmd:swarm-wizard, skill:sc-swarm-wizard-protocol, cli:swarm

Read `README.md` of this folder first (entry format, markers, safety rules). Every tier runs against the INSTALLED candidate: set `HOME` to the throwaway HOME that holds the install, so `~/.claude/...` below is that copy and `superclaude` is its command. No step here calls a model: every `swarm run` uses the built-in `stub` transport (a fixed one-line answer per worker), which proves the plumbing and not a review. The steps taken from the 5.0.0 guide are in `docs/testing/release/guides/D14-swarm.md`; its `5.0.0` strings, source citations and the expected output of its Steps 8 to 10, 12, 14 and 15 are stale (for example a fresh run now also writes `done.json`), so each reuse line below carries a new expected result.

Covered by C1 (the CI `Tests` run on this commit; cited, not rerun): `tests/swarm/` (registration, dispatch, resume, contract, TUI, attach and kill, raw retention, injection guards).

## Steps

### Tier A - read-only smoke on the installed candidate

#### cli: swarm

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g09a.XXXXXXXX); echo "T=$T"
fail=0
leaves=$(superclaude swarm --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
echo "leaves=$(echo "$leaves" | wc -l)"
for c in $leaves; do superclaude swarm "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
echo "help exit=$fail"
superclaude swarm validate-lenses; echo "validate-lenses exit=$?"
superclaude swarm scaffold --lens bare-review | superclaude swarm validate /dev/stdin; echo "scaffold-validate exit=${PIPESTATUS[*]}"
superclaude swarm scaffold --lens custom; echo "custom exit=$?"
```

**Expected result:** no `FAIL` line and `help exit=0` (8 leaves on 12 Dec: attach, kill, logs, run, scaffold, status, validate, validate-lenses).

`validate-lenses: registry OK (9 entries inspected, 8 validated)` with exit 0; `validate: /dev/stdin OK` with `scaffold-validate exit=0 0`; the custom lens is refused with `swarm scaffold: --lens custom is not scaffoldable` and `custom exit=2`.

Nothing is written: the scaffold goes to a pipe. `custom` is the escape hatch with no registry defaults, so it can only be authored by hand in a job file.

**Result:** (the runner fills this in)

### Tier B - local runs with the stub transport (no model, no proxy)

Run this tier in one shell, in the order given: the later steps read the folder the first one creates.

#### Step 4: stub run, status, logs and resume

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g09b.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"; cd "$T"
printf '# Sample\n\nThis file is the review target for the swarm steps.\n\n- item one\n- item two\n' > target.md
tr -d ' \n\t' < target.md | wc -c
H="env HOME=$T/home PATH=$PATH"
$H superclaude swarm run --lens bare-review --target "$T/target.md" --output "$T/sw1"; echo "run exit=$?"
ls -A "$T/sw1" | wc -l
grep -E '^(status|lens|workers_requested|workers_succeeded|workers_failed):' "$T/sw1/return-contract.yaml"
grep -c '^## From ' "$T/sw1/merged.md"
$H superclaude swarm status --output "$T/sw1"; echo "status exit=$?"
$H superclaude swarm logs --output "$T/sw1" | grep -c worker_done; echo "logs exit=${PIPESTATUS[0]}"
JOB=$(sed -n 's/.*"job_id": "\([^"]*\)".*/\1/p' "$T/sw1/manifest.json" | head -1); echo "JOB=$JOB"
sha256sum "$T"/sw1/*.raw.md > raw-before.sha256
$H superclaude swarm run --resume "$JOB" --output "$T/sw1"; echo "resume exit=$?"
sha256sum "$T"/sw1/*.raw.md > raw-after.sha256; cmp raw-before.sha256 raw-after.sha256; echo "raw bytes exit=$?"
$H superclaude swarm run --resume wrong-id --output "$T/sw1"; echo "wrong id exit=$?"
```

**Expected result:** the character count is at least `50` (65 on 12 Dec; a shorter target stops preflight); `run exit=0` after `swarm run: dispatched job (mode=lens, workers=3, results=3)`.

The contract lines read `status: success`, `lens: bare-review`, `workers_requested: 3`, `workers_succeeded: 3`, `workers_failed: 0`, then `3` for the merged sections.

`ls -A | wc -l` prints `16` on 12 Dec (state file, manifest, both logs, `merged.md`, `return-contract.yaml`, `done.json` and three files each of `.final.md`, `.meta.json` and `.raw.md`); a different count is read, not assumed to be a failure. `status` prints `status: phase=terminal job_id=<JOB> updated=<UTC time> terminal_status=success` with exit 0; the log holds three `worker_done` lines; the resume prints `swarm run --resume: job_id=<JOB> workers=3 skipped=3 redispatched=0` with exit 0 and `raw bytes exit=0`; the wrong id exits 2 with `job_id mismatch`. Every worker is labelled `lens-default-model-0` with the stub. The 5.0.0 text said a fresh run writes no `done.json`; it does now, so this guide does not check for its absence.

**Result:** (the runner fills this in)

#### Step 5: rejected inputs write nothing

**Do:**

```bash
cd "$T"
H="env HOME=$T/home PATH=$PATH"
$H superclaude swarm run --lens custom --target "$T/target.md" --output "$T/neg"; echo "custom exit=$?"
$H superclaude swarm run --lens nope --target "$T/target.md" --output "$T/neg"; echo "unknown exit=$?"
$H superclaude swarm run --lens bare-review --reviewers 5 --target "$T/target.md" --output "$T/neg"; echo "reviewers exit=$?"
$H superclaude swarm run --lens bare-review --tui --detached --target "$T/target.md" --output "$T/neg"; echo "tui exit=$?"
ls -d "$T/neg" 2>/dev/null || echo "no neg folder"
$H superclaude swarm attach lens-bare-review-00000000; echo "attach exit=$?"
$H superclaude swarm kill 'bad:id'; echo "kill exit=$?"
```

**Expected result:** all four `swarm run` calls exit 2 (`custom exit=2`, `unknown exit=2`, `reviewers exit=2`, `tui exit=2`) and leave no `neg` folder.

The messages name the `custom` escape hatch, the known lenses, `--reviewers must be an integer in [2, 4]` and the clash of `--tui` with `--detached`; `no neg folder` is printed; `attach exit=0` (no live tmux session is not an error); `kill exit=2` with `tmux-illegal characters`.

The flag `--custom-prompt-dir` does not exist (custom prompts go in a job file as the field `custom_prompt_dir`), so no step uses it.

**Result:** (the runner fills this in)

#### Step 11: job-file and stdin input modes

**Do:**

reuse: docs/testing/release/guides/D14-swarm.md Step 11 (Do block; read `/tmp/d14` as `$T` of Step 4)

**Expected result:** every call exits 0; `validate` prints `OK`, the file run prints `(mode=spec-file, workers=3, results=3)`, the stdin run with `--reviewers 2` prints `(mode=stdin, workers=2, results=2)`, and the last `ls | grep -c` prints `2`.

**Result:** (the runner fills this in)

#### Step 14: detached launch, attach and kill

**Do:**

reuse: docs/testing/release/guides/D14-swarm.md Steps 14 and 15 (Do blocks; read `/tmp/d14` as `$T` of Step 4)

**Expected result:** with `tmux` installed and outside a tmux session: `swarm run --detached` prints `swarm run: detached job_id=<id> session=swarm-<id>` and exits 0.

`kill` of a stand-in session `swarm-d14-standin` prints `terminated tmux session` and exits 0, `kill` and `attach` of an unknown job exit 0 with `no live tmux session`, and `kill --output` writes `done.json` with `"terminal_status": "killed"`.

Write in the Result what the detached output folder holds: the 5.0.0 guide recorded only `.swarm-detached-spec.json` (no state, no log), and that text may be stale. Without `tmux` the step is SKIP with that reason.

**Result:** (the runner fills this in)

#### Step 16: the proxy transport without credentials

**Do:**

reuse: docs/testing/release/guides/D14-swarm.md Step 16 (Do block; read `/tmp/d14` as `$T` of Step 4)

**Expected result:** `swarm run: cannot construct 'openai_compat' transport -- T2 proxy env contract incomplete` with exit 1; the output folder holds only `.swarm-state.json` and `manifest.json`; `status` prints `phase=preflight_ok` and exits 0. No call leaves the machine.

**Result:** (the runner fills this in)

### Tier C - a live, interactive session of the installed candidate

#### cmd: swarm-wizard

**Do:**

reuse: docs/testing/release/guides/D14-swarm.md Step 18 (Do blocks: the scratch project, the prompt, the shell check; read `/tmp/d14` as a new folder from `mktemp -d`)

**Expected result:** the session loads `sc:swarm-wizard-protocol`, asks short plain-language questions, runs one stub practice run into `.dev/swarm-runs/<lens>-<timestamp>/` under the scratch project, and asks for an explicit go-ahead before any real run; when you decline it reports `status: cancelled`.

The shell check then shows one run folder with the stub file set, `"state": "terminal"` and `status: success`. The lens it picks and the wording are the model's choices. Never accept a real run: no proxy credentials are used in a release test.

**Result:** (the runner fills this in)

#### skill: sc-swarm-wizard-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-swarm-wizard-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: swarm-wizard`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: swarm-wizard` the transcript shows the skill `sc:swarm-wizard-protocol` loaded and the swarm CLI called only with `--transport stub`.

**Result:** (the runner fills this in)

#### Step 13: the live dashboard on a terminal and on a pipe

**Do:**

reuse: docs/testing/release/guides/D14-swarm.md Step 13 (Do block, in a real terminal; read `/tmp/d14` as a new folder from `mktemp -d` that holds a `target.md` of at least 50 characters)

**Expected result:** on a terminal a `SUPERCLAUDE SWARM` box with a worker table draws for under a second, then `swarm run: dispatched job (mode=lens, workers=3, results=3)` and `exit=0`; through `| cat` no box is drawn, only the `dispatched job` line, `exit=0`.

**Result:** (the runner fills this in)

#### Step 17: real reviewers through the proxy [NOT RUN: 16 Nov ruling]

**Do:**

reuse: docs/testing/release/guides/D14-swarm.md Step 17 (not run)

**Expected result:** not run: a proxy run that calls real models is backlog by the owner's ruling of 16 Nov 2026. The runner writes `NOT RUN: 16 Nov ruling` as the Result; it is not a failure.

**Result:** (the runner fills this in)
