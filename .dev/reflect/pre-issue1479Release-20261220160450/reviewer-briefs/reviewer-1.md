Review target (UC-1, pre-execution): the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/TASK-WF-issue1479Release-20261220-155944.md` against its source `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/source.md`, which names the design `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/issues/1479/design.md` as the build target. reviewer_grounding_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (read only). There is no diff: audit the plan's tasks against the source and the design. Return your findings in the Output Format of your agent file; write no file.

persona_lens: analyzer (root cause, deviation, structure: does each task build what the design says, in a runnable order, with checks that can pass).

## T1 card excerpt

- C-03 (risk / deviation). The `send` verb and `open --shell` are built in Task 4 (plan lines 67-68) and tested only with fakes; no task runs either live. Task 12 runs one single-line G06 entry (plan line 166), Tasks 8 to 10 run single-line entries. The design's typing proof (design.md line 28) used raw `orca terminal send`, not the script. So the script's multi-line path, which G02, G04, G15 and G17 Step 14 need, is not proven end to end by any task, although the source asks to prove "the new script end to end". Grade: Medium.
- C-04 (structural). Design section 5 step 3 (design.md line 94) says G01, G02, G04 and G17 run their scripted tiers on the workspace through `live-session.sh check` with a block that clones the repository and runs `run-test.sh run` there. The plan's Task 5 (plan line 86) says only that they "run on the test workspace"; no task writes how (the clone block, reading the evidence back), so the skill text may say where but not how. Grade: Medium.
- C-05 (risk). Task 1 (plan line 30) updates 13 named tests of `tests/skills/test_release_testing_file_tests.py` in one task together with three scripts; its acceptance criteria name the two callers of `expand_rows` (`file-tests.sh:500`, `record.sh:657`). Blast radius is stated and ordered first; no defect found. Grade: none.

## Deviation summary

No contradiction with the design or the issue's acceptance criteria was found. Findings C-02 to C-04 are gaps in what is proven or written down, not wrong behaviour.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-20T15:59:59Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1479 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1479

### .dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/TASK-WF-issue1479Release-20261220-155944.md:61-80

```markdown
## Task 4: Add `scripts/live-session.sh` and its tests

Add `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` with the six verbs of design section 4.1 (`ready`, `setup`, `check`, `open`, `send`, `close`), loading `common.sh` for `usage_error`, `parse_flags` and `refuse` the way `run-test.sh` does, with a header in the shape of `build-template.sh` (usage, output lines, contract, bounds, test-only settings). Behaviour, from the design:
- `ready --workspace --environment --head --version`: read the installed commit with `coder ssh --wait yes <ws> -- sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance` (stderr discarded); only when it differs or cannot be read, `coder update <ws> --template-version <version> -y`; read again until equal or the bound; then `orca worktree list --environment <name>`, and when that fails kill only the process whose command line is exactly `coder port-forward <ws> --tcp <port>:6768` (the port from the `ws://127.0.0.1:<port>` of `orca environment list` for that name), start it again with `setsid nohup` (log under `~/.local/state/rt-forward/`), and ask again until it answers or the bound. Last line `LIVE ready ...` or `LIVE not_ready why=<update_failed|commit_differs|no_environment|server_silent>`.
- `setup --workspace --environment --file [--source] [--path-first]`: one `bash -s` on the workspace (snapshot of variables and functions; `. <source>`; the block; the save step); refuse `not_scratch` when the block ends in a folder that is not under `/tmp/`; write `<folder>.rt-env` (`declare` lines of every variable and function that changed, never `PATH`) and `<folder>/.claude/settings.local.json` (`env` = the changed exported variables, plus `PATH` with `<folder>/<path-first>` first when given); then `orca repo add --path <folder> --kind folder --environment <name>`. Last line `LIVE setup folder=<folder> env=<folder>.rt-env`.
- `check --workspace --file [--source]`: one `bash -s` with `. <source>` then the block; prints its output, last line `LIVE check exit=<n>`.
- `open --environment --folder --line --out [--shell]`: `orca agent launch --agent claude --worktree path:<folder> --surface terminal --prompt <line> --environment <name> --json` (handle at `.result.outcome.handle`), or with `--shell` `orca terminal create --worktree path:<folder> --command <line> ...` (handle at `.result.terminal.handle`); then the wait; then `orca terminal read --screen` written to a temporary file and moved to `--out`.
- `send --environment --terminal --line --out`: `orca terminal send --terminal <h> --text <line> --enter --wait-submit 20`, the wait, the screen read.
- `close --environment --terminal`: `orca terminal close`, last line `LIVE closed terminal=<h>`.
- The wait: repeat `orca terminal wait --for tui-idle --timeout-ms 600000` until satisfied (`LIVE idle`), a `blockedReason` (`LIVE blocked ... reason=<r>`), the terminal no longer running (`LIVE exited`), or the bound of 3 hours (`LIVE timeout`).
Add `tests/skills/test_release_testing_live_session.py` with a fake `coder` (its `ssh` runs `bash -s` locally, its `update` and `port-forward` record their call) and a fake `orca` (records each call, answers from canned JSON) on `PATH`, one small test per behaviour: `ready` updates only when the commit differs and then prints `LIVE ready`; `ready` prints `LIVE not_ready why=commit_differs` when the commit never matches (bound shortened by its test-only setting); `ready` restarts a silent forward (a fake workspace name, so no real forward can match); `setup` writes the env file and the settings file as above; `setup` refuses a folder outside `/tmp`; `open` calls `agent launch --agent claude ... --surface terminal` and saves the screen; `send` to a blocked session prints `LIVE blocked`.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_live_session.py -q` passes (evidence `./artifacts/t4-tests.log`); every verb ends with one `LIVE` line, and a failed or refused verb exits non-zero.
- `grep -n 'claude -p\|--print\|surface chat' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing; the only `orca terminal create` call is behind `--shell`.
- The script holds no default workspace, environment or repository name (the caller passes them) and reads no secret.
- The script is about 200 lines; its line count is written in `./artifacts/t4-size.md`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1

## Phase 3: The skill text
```

### .dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/TASK-WF-issue1479Release-20261220-155944.md:162-170

```markdown
## Task 12: Run the shipped script unchanged on the test workspace

Depends on: Task 11

With no live session open, run the shipped `scripts/live-session.sh` unchanged against `clay/rt-staging-1478` (environment `rt-staging-1478`): `ready --head <the live staging head> --version <the template version of that head>`, then G06's Tier C setup and its first entry (`/sc:pr-submit --monitor 0 --max-rounds 7`) through `setup`, `open`, `check`, `close`; then, in a shell of this checkout, load `common.sh` with `X` set to `HEAD` and print the length of `ROWS_JSON` after `expand_rows`. This task changes no file outside `./artifacts/`.

Acceptance criteria:
- `./artifacts/t12-proof.md` holds the commands and their `LIVE` lines: `LIVE ready` with the head equal to the staging head, `LIVE setup`, `LIVE idle` with the screen showing the rounds-cap or no-origin stop, the check's `status exit=0` with no path, `LIVE closed`, and the row count `31`.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1
```

### .dev/issues/1479/design.md:40-56

```markdown

No configuration file and no option beyond those below. Every verb prints one line that starts `LIVE`, last, and nothing is left half-written: screen and env files are written to a temporary name and moved into place. Bounds are constants in the script (idle wait 3 hours per line, checked in steps of 10 minutes; ready wait 15 minutes; forward wait 2 minutes), with test-only environment settings that shorten them, as `build-template.sh` does.

| Verb | Flags | What it does | Last line |
|---|---|---|---|
| `ready` | `--workspace <ws> --environment <name> --head <40-hex> --version <template version>` | Reads the installed commit (`coder ssh --wait yes <ws> -- sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance`). Only when it differs from `--head` (or cannot be read, for example a stopped workspace) it runs `coder update <ws> --template-version <version> -y`. Then it reads again until the commit equals the head or the bound passes. Then it asks the paired server (`orca worktree list --environment <name>`); when that fails it kills the `coder port-forward <ws> --tcp <port>:6768` process (exact command line only) and starts it again with `setsid nohup`, the local port taken from the `ws://127.0.0.1:<port>` of `orca environment list`, and asks again until it answers or the bound passes. It never changes the template's active version. | `LIVE ready workspace=<ws> head=<sha> version=<v>` exit 0; `LIVE not_ready why=<update_failed|commit_differs|no_environment|server_silent> ...` exit 1 |
| `setup` | `--workspace <ws> --environment <name> --file <block> [--source <env file>] [--path-first <dir relative to the folder>]` | Sends one bash script to the workspace (`coder ssh --wait yes <ws> -- bash -s`): a snapshot of the shell's variables and functions, then `. <env file>` when given, then the block, then a save step. The session folder is the folder the block ends in (its last `cd`); a folder that is not a folder under `/tmp/` is refused (`not_scratch`). The save step writes `<folder>.rt-env` beside the folder (every variable and function the block, or the sourced file, set or changed, as `declare` lines; never `PATH`) and `<folder>/.claude/settings.local.json` with key `env` holding the exported ones as literal strings, plus `PATH` with `<folder>/<dir>` first when `--path-first` is given. Then `orca repo add --path <folder> --kind folder --environment <name>`. The block's own output is printed above the last line. | `LIVE setup folder=<folder> env=<folder>.rt-env` exit 0; `LIVE refuse <token>: ...` exit 1 |
| `check` | `--workspace <ws> --file <block> [--source <env file>]` | Runs `. <env file>` and the block on the workspace in one bash, prints its output; for a step's check lines and for the lines a step runs between sessions. | `LIVE check exit=<n>` (exit 0 when the bash ran) |
| `open` | `--environment <name> --folder <folder> --line <text> --out <screen file> [--shell]` | `orca agent launch --agent claude --worktree path:<folder> --surface terminal --prompt <line> --environment <name> --json`; with `--shell` (G17 Step 14 only) `orca terminal create --worktree path:<folder> --command <line> ...` instead. Then the wait below, then `orca terminal read --screen` into the screen file. Never `claude -p`, never `--surface chat`. | `LIVE idle terminal=<h> screen=<file>` exit 0; `LIVE blocked terminal=<h> reason=<r> screen=<file>`, `LIVE exited terminal=<h> screen=<file>` or `LIVE timeout terminal=<h> screen=<file>` exit 1 |
| `send` | `--environment <name> --terminal <h> --line <text> --out <screen file>` | `orca terminal send --terminal <h> --text <line> --enter --wait-submit 20`, then the wait, then the screen read. Only for a terminal this run opened for the same entry (prose rule). | as `open` |
| `close` | `--environment <name> --terminal <h>` | `orca terminal close`. | `LIVE closed terminal=<h>` |

The wait (shared by `open` and `send`): repeat `orca terminal wait --for tui-idle --timeout-ms 600000` until it is satisfied (`idle`), reports a `blockedReason` (`blocked`), or the terminal is no longer running (`exited`, the shell of G17 Step 14 after `/exit` when its line ends with `; exit`), or the 3-hour bound passes (`timeout`).

Size target: about 200 lines with its header.

### 4.2 Changed scripts
```

### .dev/issues/1479/design.md:88-100

```markdown
Under `[Unreleased]`: `Changed:` release testing runs the live-session tests itself on the Coder test workspace and moves that workspace to the new template version itself; `Removed:` the separate `GnnC` test issues and the owner waiver route for live tests.

## 5. Flow of one release test run (live parts only)

1. Wave 1 starts `build-template.sh` as today.
2. Wave 2: scripted tiers of the other groups and the cross-cutting rows start locally as today. Before any live part: the build's ending line; on `done` or `resumed`, `live-session.sh ready --workspace <TEST_WORKSPACE> --environment <TEST_ENVIRONMENT> --head <live staging head> --version <version>`. Any other ending line, or `LIVE not_ready`: the live parts cannot run; each affected row posts SKIP with the reason (A5 too: a safety row never passes without them), and Wave 4 stops for the owner as it does today for missing rows.
3. After `LIVE ready`: G01, G02, G04 and G17 run their scripted tiers on the workspace (`live-session.sh check` with a block that clones `https://github.com/<R>` into a new `/tmp` folder, checks out the head and runs `run-test.sh run` there; the evidence file is read back with `check`); their reuse entries too. G02 then G04, one after the other.
4. Groups in parallel (this session, or one helper per group): per Tier C part, `setup`, then per entry `open`, `send` for later lines of the same entry, `check` for the checks, `close`. A new session wherever the step file starts one. A5 Part 2, then Part 3.
5. Each group's evidence file holds the typed lines, the screen text, the checks with exit codes; `record.sh result` posts it.
6. Fix rounds: Wave 3 runs `ready` again with that round's version, only after every live session of the previous pass is closed.

## 6. Cut, kept, and what the issue did not list

```

## Coverage slice

| Requirement | Quote | Matched task | Method |
|---|---|---|---|
| INF-004 | scripts/common.sh, scripts/file-tests.sh, scripts/run-test.sh | T1 | containment (ratio 1.0) |
| INF-005 | new scripts/live-session.sh | T9 | containment (ratio 1.0) |
| INF-006 | SKILL.md, refs/run.md, refs/helpers.md, refs/result.md | T5 | containment (ratio 1.0) |
| INF-007 | templates/catalogue.md | T1 | containment (ratio 1.0) |
| INF-015 | the tests named in design section 4.5 | T6 | containment (ratio 0.8333) |
| INF-016 | One small test per behaviour, script behaviour only; no prose-pinning tests. | T4 | containment (ratio 0.8182) |
| INF-017 | Include one implementation task that proves the new script end to end on the test workspace clay/rt-staging-1478 (environment rt-staging-1478): ready, one G06 T | T9 | containment (ratio 0.6316) |
