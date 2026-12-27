# Code graph and project context

covers: cmd:graph, cmd:impact, cmd:init-lite, skill:sc-graph-protocol, skill:sc-impact-protocol, skill:sc-init-lite-protocol, agent:repo-index, cli:init-lite

Read `README.md` of this folder first (entry format, markers, safety rules). Every tier runs against the INSTALLED candidate: set `HOME` to the throwaway HOME that holds the install, so `~/.claude/...` below is that copy and `superclaude` and `codegraph` are its commands. The steps taken from the 5.0.0 guides are in `docs/testing/release/guides/D03-codegraph-graph-impact.md` and `docs/testing/release/guides/D16-init-lite-recommend-ic.md`; their `5.0.0` strings, source citations and the exact `codegraph` version in them are stale, so each reuse line carries a new expected result and reads the version from the installed guide (`~/.claude/CODEGRAPH.md`) instead. The session-start hook of D03 (Steps 5 to 8, 17, 18) belongs to row G17, not here.

**The token measurement is not run.** The 5.0.0 item that measured what the code graph adds to the input of a session (six headless model calls) is backlog by the owner's ruling of 16 Nov 2026, so the codegraph token cost is not measured in this group. The index cost (time, peak memory, size per file) is measured below without any model call.

Covered by C1 (the CI `Tests` run on this commit; cited, not rerun): `tests/cli/test_init_lite.py`, `tests/commands/test_graph_command.py`, `tests/commands/test_impact_command.py`.

## Steps

### Tier A - read-only smoke on the installed candidate

#### cli: init-lite

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g12a.XXXXXXXX); echo "T=$T"; cd "$T"
superclaude init-lite --help >/dev/null 2>&1; echo "help exit=$?"
superclaude init-lite 2>&1 | tail -1; echo "no flag exit=${PIPESTATUS[0]}"
superclaude init-lite --context-optimized --dry-run | sed -n '3,6p;$p'; echo "dry-run exit=${PIPESTATUS[0]}"
ls -A "$T" | wc -l
```

**Expected result:** `help exit=0`; without the flag the last line is `Error: Missing option '--context-optimized'.` with `no flag exit=2`.

The dry run prints the `# SuperClaude Context Audit` title, `Project root` (the scratch folder), `Surfaces discovered: 0`, and ends `[dry-run] No files written; .dev/superclaude/ not created.` with `dry-run exit=0`; the last line is `0`.

`init-lite` has no sub-command: `init-lite` itself is the only leaf. The scratch folder holds no context file, so the report finds no surface.

**Result:** (the runner fills this in)

#### Step 1: codegraph and the installed guide

**Do:**

```bash
codegraph --version; command -v codegraph
grep -m1 '^Pinned codegraph version:' ~/.claude/CODEGRAPH.md
ls ~/.claude/commands/sc/graph.md ~/.claude/commands/sc/impact.md ~/.claude/commands/sc/init-lite.md ~/.claude/CODEGRAPH.md; echo "exit=$?"
```

**Expected result:** the version printed by `codegraph --version` equals the version on the `Pinned codegraph version:` line, `command -v` prints a path, and the `ls` ends `exit=0`.

reuse: docs/testing/release/guides/D03-codegraph-graph-impact.md Steps 1 and 3 (Do blocks; the hook line of Step 3 belongs to G17)

A missing `codegraph` (the installer only warns when `~/.local/bin` is not on `PATH`) makes the Tier B index step and the Tier C `graph` and `impact` entries SKIP with that reason, never PASS.

**Result:** (the runner fills this in)

### Tier B - a script run with fed input in a throwaway HOME

#### Step 6: init-lite on a seeded project

**Do:**

reuse: docs/testing/release/guides/D16-init-lite-recommend-ic.md Steps 6 to 11 (Do blocks; read `/tmp/d16` as a new folder from `mktemp -d`)

**Expected result:** the seeded project has 10 files and `init-lite` counts 7 surfaces (`Surfaces discovered: 7`, `Estimated total tokens: 10111`).

The dry run ends `[dry-run] No files written` and creates no `.dev` folder; the real run prints `Context audit written to <project>/.dev/superclaude/context-audit.md` and `Surfaces: 7; estimated tokens: 10111` with exit 0, and a second run overwrites it.

`--scaffold` writes `SKILL.md` and `refs/README.md` under `.dev/superclaude/project-guidance/` and a second `--scaffold` keeps them; `--force` rewrites them. An `--output` of `CLAUDE.md`, `.mcp.json` or `.claude/audit.md` exits 1 with `Refusing to write ...: target-project context inputs (CLAUDE.md, .mcp.json, .claude/**) are read-only.`, even with `--force`; afterwards the checksums of the ten seeded files are unchanged. A file without the generated marker is never overwritten outside `.dev/superclaude/`.

**Result:** (the runner fills this in)

#### Step 7: index cost of a fresh clone

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g12b.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
command -v codegraph || echo "SKIP: codegraph is not installed"
git clone -q --depth 1 "file://$(git rev-parse --show-toplevel)" "$T/clone"; echo "clone exit=$?"
files=$(git -C "$T/clone" ls-files | wc -l)
env HOME="$T/home" CODEGRAPH_TELEMETRY=0 CODEGRAPH_NO_UPDATE_CHECK=1 uv run --no-project python -I -c 'import resource,subprocess,sys,time;t=time.time();r=subprocess.run(["codegraph","init","--yes","."],cwd=sys.argv[1],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);print("init exit=%d seconds=%.1f peak_rss_kb=%d"%(r.returncode,time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss))' "$T/clone"
du -sk "$T/clone/.codegraph" | awk -v f="$files" '{printf "index_kb=%d files=%d kb_per_file=%.1f\n",$1,f,$1/f}'
```

**Expected result:** `clone exit=0`, then `init exit=0 seconds=<s> peak_rss_kb=<n>` and `index_kb=<n> files=<n> kb_per_file=<x>`.

Run it from the root of a checkout that holds `<head>`. The clone is a copy in the scratch folder; the index and the throwaway HOME are the only things written. No pass line is set: the 5.0.0 limits of 140 KB per indexed file and 1,048,576 KB of peak memory were never enforced, and the owner sets the line. Grade PASS when `init exit=0` and the three numbers print, and write the numbers, and whether they are under those two old limits, in the Result.

**Result:** (the runner fills this in)

### Tier C - a live, interactive session of the installed candidate

#### Step 4: fixture repository

**Do:**

reuse: docs/testing/release/guides/D03-codegraph-graph-impact.md Step 4 (Do block; read `/tmp/d03` as a new folder from `mktemp -d`)

**Expected result:** `1` (one commit); the fixture has `parse_config` in `pkg/config.py`, its caller `load_settings`, that caller's caller (the entry function of `pkg/cli.py`), and a test `test_parse_config` in the fixture's test folder.

Start the live session in the fixture's `repo` folder with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` set in its environment, so the session-start hook does not index it before `/sc:graph` runs. Keep that session for `cmd: graph`, `cmd: impact` and `cmd: init-lite`.

**Result:** (the runner fills this in)

#### cmd: graph

**Do:**

reuse: docs/testing/release/guides/D03-codegraph-graph-impact.md Steps 9 to 12 (the prompts `/sc:graph`, `/sc:graph init --output-dir <out>/init1`, the same again with `init2`, and `/sc:graph bogus`)

**Expected result:** `/sc:graph` loads `sc:graph-protocol` and prints the 8-line report with `index: not_initialized` and the next action `type /sc:graph init to index this worktree`.

`/sc:graph init` runs exactly one `codegraph init --yes` and the report then reads `index: fresh (own)` with `next: index ready`; the second `init` is refused with `refused_reason: already_initialized` and `status: blocked` and runs no `codegraph init`; `/sc:graph bogus` prints ``Unknown subcommand `bogus`; use `status` or `init` `` and runs no command.

`ls <fixture>/.codegraph/codegraph.db` exists after the first `init`, and `<out>/init1/return-contract.yaml` holds `command: graph`, `subcommand: init` and `status: success`. `init` is typed by the runner only: nothing else may start an index.

**Result:** (the runner fills this in)

#### skill: sc-graph-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-graph-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: graph`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: graph` the transcript shows the skill `sc:graph-protocol` loaded before the report is printed.

**Result:** (the runner fills this in)

#### cmd: impact

**Do:**

reuse: docs/testing/release/guides/D03-codegraph-graph-impact.md Steps 13 to 16 (the prompts `/sc:impact parse_config`, `/sc:impact --diff`, `/sc:impact parse_config --tests` and `/sc:impact parse_config --diff`, each with an `--output-dir`)

**Expected result:** `/sc:impact parse_config` loads `sc:impact-protocol`, prints a summary and writes `impact.md` and `return-contract.yaml`.

The contract names `parse_config` in `pkg/config.py` and lists `load_settings` (production, hop 1), `test_parse_config` (test) and the entry function of `pkg/cli.py` (hop 2) as dependents.

`--diff` maps the edited function through `input.mode: diff`; `--tests` adds the advisory test file `test_config.py`; a symbol together with `--diff` stops at flag validation with `status: blocked` and no graph lookup. The command never stops its caller: with the index unavailable it falls back to Grep and says so (`status: partial`). The three dependent rows were seen once with the 5.0.0 pin, so a row that differs is read against the real call graph before it is called a failure.

**Result:** (the runner fills this in)

#### skill: sc-impact-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-impact-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: impact`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: impact` the transcript shows the skill `sc:impact-protocol` loaded before any lookup.

**Result:** (the runner fills this in)

#### cmd: init-lite

**Do:**

```text
/sc:init-lite --context-optimized --dry-run
```

Type it in the session folder of Step 4.

**Expected result:** the session loads `sc:init-lite-protocol` and prints the context-audit report of the fixture (`Surfaces discovered` with the fixture's few context files, or none) and `[dry-run] No files written`.

`ls -A` of the fixture shows no `.dev/superclaude/` folder and no changed context file. The flags `--scaffold` and `--force` are not typed.

**Result:** (the runner fills this in)

#### skill: sc-init-lite-protocol

**Do:**

```bash
test -f ~/.claude/skills/sc-init-lite-protocol/SKILL.md; echo "exit=$?"
```

Then use the session of the entry `cmd: init-lite`: the skill is tested through its command.

**Expected result:** `exit=0`, and in the session of `cmd: init-lite` the transcript shows the skill `sc:init-lite-protocol` loaded before the report is printed.

**Result:** (the runner fills this in)

#### agent: repo-index

**Do:**

```text
Spawn the repo-index agent (Agent tool, subagent_type "repo-index") with this one-line task: "Reply with the word READY and the list of tools you can call. Do not read, write or run anything."
```

Then in a shell: `grep -m1 -E '^(model|tools):' ~/.claude/agents/repo-index.md`.

**Expected result:** the agent starts and answers READY; it has no `tools:` line, so it inherits the session's tools, and the `model:` line reads `inherit`; no file is written.

**Result:** (the runner fills this in)
