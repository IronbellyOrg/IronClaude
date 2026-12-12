# T21 review: step files G07 to G12

Reviewer: independent (did not write the files). Worktree: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill, branch clayphi/issue-1267-steps. Read-only: nothing edited, staged or committed. Scratch work in /tmp/t21rev.vvpu6UZi (my own mktemp directory).

## Verdict: FAIL (1 Blocking, 8 Medium, 6 Note)

The one Blocking finding is B1 (G08 types `/sc:coordinator --usage`, a flag that does not exist, into a command that opens a real coordinator session). Everything else the task lists as blocking checks passes (names, format, hard rules, G10 stub note, no suite run, no headless command).

## What I checked

1. Names both ways. A script (`uv run python -I`) read the six `covers` cells of the catalogue and compared each with the file's `covers:` line and with its `#### <kind>: <name>` headings. Result: G07 12/12, G08 13/13, G09 3/3, G10 8/8, G11 11/11, G12 8/8. No missing heading, no extra, no duplicate. The `covers:` line of each file is identical to the catalogue cell. Heading kind is `cmd` (README and catalogue agree).
2. Format. Header `covers:` present; `### Tier A`, `### Tier B`, `### Tier C` in that order in all six; every entry has `**Do:**`, `**Expected result:**` (first line on the label line, none over 300 characters) and `**Result:**`; headings under 200 characters. The parser in `file-tests.sh` (`step_entries`, line 923 on) turns every `####` under a tier into one check box; nothing here breaks it. `[NOT RUN: 16 Nov ruling]` is on the heading line of G09 Step 17. No `[PERSON]` used.
3. Fact-check. About 45 Do/Expected blocks and claims checked against the real repo (list below).
4. Hard rules: scripted scan of the six files found no branch word (integration, master, main, staging), no `src/superclaude` path, no non-ASCII character (so no em or en dash), no `{{`, no HTML comment marker, no token-like string, no `claude -p`, `claude --print`, `reflect run` or `eval run` typed anywhere.
5. Scratch-area safety: read every swarm, coordination, eval and codegraph step (see B1 and M3, M6).

### Commands I ran (read-only or in my own scratch folder, HOME set to a folder inside my mktemp directory, `uv run --no-sync superclaude` through a wrapper)

| Entry | Result |
|---|---|
| G07 cli: issue-pipeline | 20 leaves, route-floor ok, `refused:no-names` exit 1, `refused:malformed` exit 1, last line 0. Matches |
| G07 cli: issue-watch | 7 leaves, three calls print 2 `config_invalid` lines each (>=1 ok), exit 2, 0 files. Matches |
| G07 cli: estimate | 7 leaves; `collected 6 new, 1 unchanged, 0 kept, 1 skipped`; 0 and 0. Matches, but see M2 and M3 |
| G08 cli: sweep | 2 leaves; exact message and exit 2; only `.git`. Matches |
| G08 cli: asks | 3 leaves; JSON with the four keys; exit 1; 0 files. Matches |
| G08 cli: observe | exit 0, 0; first line starts as stated. Matches |
| G08 cli: contract | exit 0, 0, `Error: contract keep --check failed: kept folder is missing`, exit 1, only `.git`. Matches (a `root:` line and an `Error: ` prefix also print) |
| G08 Step 1 fixture | prints 2. Matches |
| G09 cli: swarm (Tier A) | 8 leaves; `registry OK (9 entries inspected, 8 validated)`; `validate: /dev/stdin OK`, `0 0`; custom refused exit 2. Matches |
| G09 Step 4 and Step 5 | character count 65, 16 files, contract lines, 3 sections, status line, 3 `worker_done`, resume `skipped=3 redispatched=0`, same raw bytes, wrong id exit 2; all four rejections exit 2, no `neg` folder, `kill 'bad:id'` exit 2. Matches. `attach exit=0` only holds outside tmux (M5) |
| G10 cli: eval | 4 leaves, list 15, describe lines, SuiteNotFound and EvalNotFound exit 2, `{"hard_failures":[],"skip_flags":["--no-mcp"],"rows":11}` exit 0 (only when `~/.claude` exists in the throwaway HOME; without it doctor exits 2 with `filesystem.claude_home`), 0 files. Matches |
| G11 Step 1 fixture | 0, 0, and 3 tracked files. Matches |
| G12 cli: init-lite | help 0; `Error: Missing option '--context-optimized'.` exit 2; dry run lines and exit 0; 0 files. Matches |
| G12 Step 1 | `codegraph --version` 1.6.2 equals `Pinned codegraph version: 1.6.2` in `~/.claude/CODEGRAPH.md` and `src/.../CODEGRAPH.md` line 34. Matches |
| G12 Step 6 (D16 Steps 6 to 11 run with `/tmp/d16` replaced) | 10 files, 7 surfaces, 10111 tokens, `Scaffold:` lines, 0 on rerun, three refusals, unchanged checksums, marker refusals. All match the new Expected text |
| G12 Step 7 | clone exit 0, `init exit=0 seconds=91.4 peak_rss_kb=5308920`, `index_kb=277388 files=71310 kb_per_file=3.9`. Runs as written (see N5 about size) |

Also checked: all 17 agent files (`model:` and `tools:` lines) match every "own list" and model claim; all 29 pytest paths cited as covered by C1 exist; every `reuse:` target step exists (D14 Steps 11, 13, 14, 15, 16, 17, 18; D03 Steps 1, 3, 4, 9 to 16; D16 Steps 6 to 11); command flags exist in the command files (`/sc:sweep --window`, `/sc:explain --level`, `/sc:test --type`, `/sc:cleanup --type --preview`, `/sc:document --type --output`, `/sc:cleanup-audit --pass surface`, `/sc:graph init --output-dir`, `/sc:impact --diff --tests --output-dir`, `/sc:init-lite --context-optimized --dry-run`, `/sc:swarm-wizard --goal --target`, `/sc-crash-recovery --since 24h`); `.superclaude/.gitignore` with `*` is in the pm skill text; the swarm `--lens` shortcut and `scaffold` default to the stub transport (`commands.py` lines 899 to 903, scaffold help).

## Blocking

### B1. G08 `cmd: coordinator` types a flag that does not exist into a command that opens a real session

File: docs/testing/release/G08-coordination.md, entry `#### cmd: coordinator` (Do block `/sc:coordinator --usage`).

- `~/.claude/commands/sc/coordinator.md` has `argument-hint: ""` and a Usage block of `/sc:coordinator` only. It has no `--usage` flag and no STOP rule for an argument. The skill (`sc-coordinator-protocol/SKILL.md`) does not parse arguments: it always runs Wave 0 (`load-guide.sh`, which calls `orca skills get orchestration` on the running Orca) and then goes on to Wave 1 (`superclaude coordinator wake-check`), which the skill itself marks as not built yet.
- So "prints the usage block and stops" is not behaviour any file defines, and the step cannot be expected to produce it. The entry's own text says a no-argument `/sc:coordinator` "plans work and starts workers" and "is never typed here"; typing `--usage` is the same command with an ignored token.
- Today waves 1 to 8 are placeholders, so no worker can start. But the first coordinator wave that gets built reads wakes and starts workers for the real project in the real Orca, outside the scratch area. The entry would then act outside scratch with nobody noticing, and its pass condition ("usage block printed") would already be impossible.
- Fix: do not type the command. Replace the Do with a static check (the two files exist, the command has the `Skill sc:coordinator-protocol` activation line) and cite `tests/commands/test_coordinator_command.py` as covered by C1; or mark the live typing `[PERSON]` with a warning that it opens a real coordinator session. The `skill: sc-coordinator-protocol` entry points at this session, so change it the same way.

## Medium

### M1. Agent probe `grep -m1 -E '^(model|tools):'` prints only one line (15 of 17 entries)
G07 (7 agents), G08 pm-agent, G10 (3), G11 (5), G12 repo-index use `grep -m1 -E '^(model|tools):' <file>`. `-m1` stops at the first matching line. In 15 files `tools:` comes before `model:`, so only the `tools:` line prints; the notes "the `model:` line shows `claude-gw-tier2`" can never be seen. Only pm-agent and repo-index (no `tools:` line) print the `model:` line. The Task 20 files use two greps (`grep -m1 '^model:' ...; grep -m1 '^tools:' ...`), which is correct. Use the same two-grep form. (Checked: `grep -m1 -E '^(model|tools):' issue-estimator.md` prints `tools: Read, Grep, Glob, Write` only.)

### M2. G07 `cli: estimate`: the `collect exit=` line cannot fail
`(cd "$T/work" && ... superclaude estimate collect ... 2>&1 | tail -1); echo "collect exit=${PIPESTATUS[0]}"`. `PIPESTATUS` after a `( ... )` subshell holds the subshell's own status, which is the status of `tail`. Tested: `(false | tail -1); echo ${PIPESTATUS[0]}` prints 0. A failing `collect` (exit 2, or a traceback) still prints `collect exit=0`. Capture the output to a file and test `$?` of `collect` itself.

### M3. G07 `cli: estimate`: the text says `collect` "only reads local files"; it does not
`collect.py` runs `orca worktree list --json` against the running Orca, runs `git -C <checkout> remote get-url origin` on every Orca worktree of the machine, and then `gh api repos/<origin>/issues/...`, `.../timeline`, `.../pulls` (GET) for each record. In my run it found 6 real shadow records of the fork's other worktrees and copied them into the scratch root (it reported `merged paths not read: ... gh auth login` because my HOME had no gh login). The step uses `env HOME=... PATH=$PATH`, not `env -i`, so a `GH_TOKEN` in the runner's shell would reach it and the reads would go to GitHub. Only reads and only into `$T/est`, so not Blocking, but: (a) correct the sentence; (b) add `env -u GH_TOKEN -u GITHUB_TOKEN` (or `env -i`) so the step stays offline as the Expected line assumes; (c) README safety rule "Every `gh` call carries `--repo <R>`" is met only because the tool spells `repos/<owner>/<repo>` itself and takes the owner from each worktree's `origin`: a worktree whose origin is not the fork would be read too.

### M4. G09 Step 16 safety rests on a line of the old guide
Entry holds only `reuse: ...D14-swarm.md Step 16 (Do block ...)`. The D14 Do block scrubs the proxy settings with `env -u T2ProxyUrl -u T2ProxyKey -u T2Model01 ... -u T2Model09` before `swarm run --transport openai_compat`. I confirmed the transport reads only those names (`openai_compat.py` lines 13 to 25, `read_env`), so the scrub is complete. But my own shell has `T2ProxyUrl`, `T2Model01` to `T2Model06`, `OPENAI_API_KEY` and others set, so a runner that does not use the D14 line verbatim sends three real calls. This is the only step in the six files that can reach a real proxy; write the `env -u ...` (or `env -i`) command into the entry itself, with the expected message, instead of relying on the pointer.

### M5. G09 Steps 4 and 5 rely on the lens default for the stub transport, and on tmux not being nested
- Step 4 and the reused Steps 11 and 14 never pass `--transport stub`; the preamble says "every `swarm run` uses the built-in `stub` transport". It holds today (`commands.py` 899 to 903), but `swarm run --help` also prints `openai_compat (default, FR-022)` under `--transport`, so the next edit of that default would send the whole of Tier B through the proxy with the ambient credentials. Add `--transport stub` to the `swarm run` calls of Step 4.
- Step 5 expects `attach exit=0` ("no live tmux session is not an error"). Inside a tmux session, or with tmux missing, `swarm attach` exits 2 (`TMUX=/tmp/x,1,0 superclaude swarm attach ...` printed `tmux is not available ...`, exit 2). Step 14 states the "outside tmux" condition; Step 5 does not. Add it, with SKIP.
- Step 14 reuses D14 "Steps 14 and 15 (Do blocks)". The D14 Step 15 block ends with an interactive `swarm attach d14-attach` (Ctrl-b d to detach) that an agent in a Tier B shell cannot do. Say to stop before "Then attach to a live session".

### M6. G07 `cmd: issue` says the skill loads, but the command says its usage STOP comes before activation
File G07, entry `cmd: issue` and entry `skill: sc-issue-protocol`. `commands/issue.md` heading: "STOP rules (checked before Activation)": with neither `--claim` nor `--create` it stops and prints the Usage block before `## Activation` (`Skill sc:issue-protocol`). The entries expect "loads `sc:issue-protocol`" and "the skill loaded before any other output", which the command text does not promise (the repo-level rule that a `/sc:` command loads its skill first may still make it happen). A tester cannot tell PASS from FAIL. State what the entry accepts either way, or make the usage stop the only expectation.

### M7. G12 leaves the RB5 gap invisible (design D5.2) and G10 leaves the D15 Step 8 decision open
- Design D5.2 says each headless step stays in its step file marked `[NOT RUN: 16 Nov ruling]` "so the gap is visible", and counts "the six `claude -p` calls of the RB5 token measurement". G12 only says it in the preamble. G09 Step 17 and G03 Steps 9 and 17 do carry an entry. Add a `#### Step N: ... [NOT RUN: 16 Nov ruling]` entry in G12 Tier C (not required by the Task 21 acceptance, so Medium).
- G10: design D5.2 says "D15 Step 8 (`--no-pty`, Tier B) and the `superclaude eval list`, `describe` and `doctor` calls still run". The plan (Task 21: "G10 says no eval suite is run"; acceptance: "G10 contains the stub-executor note and no suite run") and D5.3 row G10 ("no eval suite is run") say the opposite. The writer followed the plan; that is right for the acceptance, and it is safe: source check shows `--no-pty` with `no_pty: skip` short-circuits every eval before the executor (`commands.py` 1888 to 1894), so Step 8 would write only summary files into a scratch folder. The result is that G10 Tier B is empty and nothing exercises the artifact writer. The design sentence is stale against the plan; one of them should be fixed (or the owner told). I would not add Step 8 without the owner's word because the plan acceptance names "no suite run".

### M8. G11 command entries replace the D5.4 usage smoke instead of adding to it
G11 `cmd: test`, `cleanup`, `document`, `explain` run a real task on a scratch repository instead of the "no or invalid argument" usage smoke of D5.4. D5.4 allows "its own read-only call" only where the command cannot be called empty. These calls are safe in the scratch repository and well specified, so I count it as acceptable, but the usage smoke is gone. Optional: add one invalid-argument call per command.

## Notes

- N1. G08 `#### Step 1` and G11 `#### Step 1` are scratch-project set-up steps, not "carried forward from an older guide" (README rule). Task 20 files do the same (G02 Step 3, G04 Step 3), so it matches; the setup heading also becomes a check box in the row issue (parser behaviour).
- N2. G07 `cli: issue-watch` last `find "$T/home" -type f | wc -l` has no `-not -path "$T/home/.cache/*"` like the asks, observe and estimate steps. Only matters when the install runs through `uv`; with my uv wrapper it counted 6 cache files until I moved the uv cache.
- N3. D14 and D03 and D16 Do blocks begin with `[ ! -e /tmp/dNN ] || echo "STOP: ..."`; the reuse lines say to read `/tmp/dNN` as a folder from `mktemp -d`, which already exists, so that line prints STOP while the Expected line says "no STOP". Tell the runner to drop that line (G09 Step 4 avoids it by being inline).
- N4. C1 lists are shorter than the design (D5.4 and line 622): G08 omits `tests/run_ledger/`; G12 omits `tests/core/test_codegraph_guide.py`, `tests/skills/test_codegraph_adoption.py`, `tests/cli/test_install_codegraph.py`, `tests/cli/test_codegraph_session_start_hook.py`; G09 omits `scripts/swarm_env_readiness.sh` as a read-only Tier A step (design line 622). G10 omits the read-only D15 Step 6 (`doctor --output-dir`, the scratch-root rule).
- N5. G12 Step 7 on this tree: 91 s, 5.3 GB peak memory, a 2.0 GB scratch folder (71,310 tracked files). It runs, but the runner needs the disk and memory; say so, and say to remove the folder with its literal path afterwards.
- N6. G08 `skill: sc-crash-recovery` relies on the skill being read-only; its `allowed-tools` includes `Bash(git stash *)` and `Bash(git branch *)`, which can change a repository. The step's "same `git status` before and after" check would not see a stash or a new branch. Add `git stash list` and `git branch` to the before and after comparison.

## Writer's two reports

1. `superclaude estimate table <missing folder>` prints a traceback: CONFIRMED (read-only, in my own folder). `superclaude estimate table /tmp/t21rev.vvpu6UZi/missing` ends with `superclaude.cli.estimate.build_dataset.PolicyMismatch: /tmp/policy.json is missing; the build refuses to run` and exit 1, from `table.py:677` calling `build_dataset.check_policy(root)`. It looks for `policy.json` in the parent of the folder given, raises the exception, and nothing catches it in `cli.py:95`. Nothing was created. It is a product defect (an uncaught exception where every other leaf prints a closed refusal); the entry correctly does not call it.
2. `estimate collect` prints a gh auth message: CONFIRMED. With a throwaway HOME each copied record line carries `(merged paths not read: To get started with GitHub CLI, please run:  gh auth login ...)` (two lines each); the final line is still the `collected ...` summary, so `tail -1` is stable. This is a designed degrade, not a bug; the real problem is the text of the entry (M3).

## G10 acceptance

- Stub-executor note present (paragraph "No eval suite is run in this group"): the executor is a stub, starts no Claude process, reports PASS, prints a warning that results are not authoritative, every eval skips without a terminal.
- No suite run: `eval run` appears only in `for c in $leaves ... eval "$c" --help` (help output only) and in prose saying it is not run. No `eval run`, no `/sc:cli-eval run`, no `--no-pty` run is typed.
- `validate-tests` entry expects `No such file or directory` from `ls` and a missing-prerequisite statement for `tests/sc-task/`, with no counts. (`tests/sc-task/` does not exist in the repo; the command file has an illustrative sample report with numbers, which the entry forbids.)
- G12 does not run the RB5 token measurement; it says so in the preamble.

## Leftover scratch folders (mine; not removed because the rule allows `rm` only inside my own mktemp directory)

/tmp/rt-d16.S8cTkfCr, /tmp/rt-g07a.4AuiYV9c, /tmp/rt-g07b.1kWfbc0w, /tmp/rt-g07b.BO1s62Gr, /tmp/rt-g07c.isIzHG4b, /tmp/rt-g08a.biDeEiHG, /tmp/rt-g08b.xVBKSgPg, /tmp/rt-g08c.SG09w3We, /tmp/rt-g08d.MiDFnv7x, /tmp/rt-g08e.JDnnzpVu, /tmp/rt-g09a.0eIkupOu, /tmp/rt-g09b.MGMXHTAX, /tmp/rt-g10a.Dlu0Ztgp, /tmp/rt-g11.NyqOINQ2, /tmp/rt-g12a.dudnbM5E, /tmp/rt-g12x.HBpT, /tmp/rt-g12b.igNLLlbU (2.0 GB, a clone with a codegraph index), and my working folder /tmp/t21rev.vvpu6UZi. The other `rt-g01`, `rt-g03*`, `rt-g16*`, `rt-g17*`, `rt-g18*` folders belong to other reviewers. The repository tree is unchanged by my work (`git status` shows only the files that were already there).
