# E2E Test Guide: `init-lite` and `ic` (`v6.4.0`, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61; `superclaude --version` prints 6.4.0). Supersedes `docs/testing/master-51f0c9a1/user/D12-init-lite-ic.md`, which stays as history.

> **What changed since the master-51f0c9a1 guide.** No behaviour: `git diff 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0` is empty for `src/superclaude/cli/init_lite.py`, `src/superclaude/cli/ic.py`, `src/superclaude/scripts/ic`, `src/superclaude/commands/init-lite.md` and `src/superclaude/skills/sc-init-lite-protocol/`. Steps 1 to 13 were re-run at the tag (editable install, `env -i` throwaway home, `ic` steps through a pseudo-terminal with `script`) and printed the expected results below. Three edits: the version line, the top-level command count in Step 1 (20, because `engine` was added), and the console-script line cite (`pyproject.toml:71-72`; the two lines moved down by one). Step 13 only: on a host where `claude` is a wrapper script (the author's workspace) one extra stderr line `claude: ccsession-orca not found, starting claude without session naming` can appear before each version line; it comes from that wrapper, not from `ic`, and does not change the exit code.

> **Supersedes** `docs/testing/v5.0.0/user/D16-init-lite-recommend-ic.md` for `init-lite` and `ic`. The `superclaude recommend` helpers in that guide are plumbing for `/sc:recommend` and are not repeated here; they belong to the routing guide. What changed for `ic` since v5.0.0 (all re-run at the tag): `ic --help` is answered before `~/.aienv` is read and no longer talks about `$IC_ALIASES`; `ic -p` and `ic -H` with no value now stop with `ic: option <flag> requires a value` and exit 2; `ic -H HOME` no longer resolves to your home folder (only a name that starts with a lowercase letter is an alias). `init-lite` behaves as in v5.0.0.

> **Where `ic` lives.** `ic` is NOT a group of `superclaude`. It is a separate command: `pyproject.toml` registers two console scripts, `superclaude = "superclaude.cli.main:main"` and `ic = "superclaude.cli.ic:main"` (`pyproject.toml:71-72`), so `pipx` puts `ic` next to `superclaude` on your `PATH`. `superclaude --help` therefore does not list it, and `superclaude ic` fails with `Error: No such command 'ic'.` (Step 1). `ic` is a 3-line Python launcher (`src/superclaude/cli/ic.py:12-15`) that runs the bash script `src/superclaude/scripts/ic` with `bash`.

- **Capability:** `superclaude init-lite --context-optimized` audits a project's own SuperClaude context files (`CLAUDE.md`, `.mcp.json`, `.claude/settings.json`, `.claude/commands`, `.claude/skills`, `.claude/agents`), estimates their token weight and writes a report under `.dev/superclaude/` without ever changing those files. `ic` launches `claude` with model-slot overrides read from `~/.aienv` and, by default, with `--dangerously-skip-permissions` (every permission check bypassed).
- **Audience:** end user (`ic` is for power users who keep model aliases in `~/.aienv`)
- **Source of truth:** `src/superclaude/cli/init_lite.py:25-34,46-62,81-112,115-126,129-174,178-197,200-264,267-282,285-359`; `src/superclaude/commands/init-lite.md`; `src/superclaude/cli/ic.py:1-15`; `src/superclaude/scripts/ic:2-131`; `pyproject.toml:71-72`; real `superclaude init-lite --help`, `ic --help` and `superclaude --help` runs at the tag
- **Est. time:** Tier A: 5 minutes. Tier B: 15 minutes (no model call). Tier C: 5 minutes in one Claude Code session.

## What each tier needs

| Tier | Steps | Needs | Expected results |
|---|---|---|---|
| A, read-only | 1 to 4 | installed `superclaude` and `ic` | run by the writer against the tag build |
| B, files under `/tmp/d12` | 5 to 13 | `bash`, `git` not needed | run by the writer against the tag build, same commands (`ic` steps through a pseudo-terminal) |
| C, a Claude Code session | 14 | `claude` and a login (model tokens) | UNVERIFIED (not run: needs a Claude Code session) |

No step needs GitHub or Orca. Tier B starts no real Claude Code: a stub `claude` prints what `ic` hands it.

## Preconditions

- SuperClaude installed from the commit under test: `superclaude --version` prints `SuperClaude, version 6.4.0` (the tag v6.4.0, commit f06c16c61). `command -v ic` prints a path (for a pipx install, `~/.local/bin/ic`).
- A bash shell. `ic` runs its script with the first `bash` on your `PATH`. The writer used bash 5.2; with bash 3.2 (the macOS default) a launch with no forwarded arguments may stop with `unbound variable` because the script uses `set -u` with a possibly empty array (`scripts/ic:23,113-130`): UNVERIFIED, not run.
- `/tmp/d12` does not exist (`[ ! -e /tmp/d12 ] && echo OK` prints `OK`). Tier A writes one empty folder, `/tmp/d12/empty`; Tier B writes only under `/tmp/d12`.
- Every `ic` step sets `AIENV` to a path under `/tmp/d12`, so your own `~/.aienv` is never sourced. Every `superclaude init-lite` step runs with `HOME=/tmp/d12/home`. No step installs, registers or edits anything under `~/.claude`.
- Tier C only: the `claude` CLI logged in. That session uses your real `~/.claude` (Claude Code history plus the installed hooks' state and log files, see guide D08).

## What you're verifying

- `ic` is a separate command, not a `superclaude` subcommand, and `ic --help` prints lines 2 to 15 of its script without sourcing `~/.aienv`.
- `init-lite` refuses to run without `--context-optimized` (exit 2). `--dry-run` prints the report and writes nothing.
- The report counts only `CLAUDE.md`, `.mcp.json`, `.claude/settings.json`, every `*.md` under `.claude/commands/` (any depth), every `SKILL.md` under `.claude/skills/` and `*.md` directly in `.claude/agents/`. Tokens are `ceil(bytes / 4)`; weight is `low` below 1000, `medium` from 1000 to 4000, `high` above 4000.
- Without `--dry-run` it writes `<project-root>/.dev/superclaude/context-audit.md`, whose first line is a marker. `--scaffold` adds two advisory files. `--output` pointing at `CLAUDE.md`, `.mcp.json` or anything under `.claude/` is refused (exit 1) under every flag, and a file without the marker is overwritten only with `--force` and only under `.dev/superclaude/`.
- `ic` passes `--dangerously-skip-permissions` to `claude` unless you give `--no-yolo`; it resolves lowercase alias names through `$AIENV` variables, applies presets `IC_PRESET_<name>`, exits 2 on an unknown preset, slot or missing option value, forwards unknown flags and everything after `--` to `claude`, and prints a slot summary on stderr when stderr is a terminal.

---

## Steps

### Tier A: read-only checks (one empty folder is created)

#### Step 1: `ic` is its own command `[FREE]`

**Do:**

```bash
mkdir -p /tmp/d12/empty && cd /tmp/d12/empty
superclaude --version
command -v ic
superclaude --help | grep -c -w ic
superclaude ic; echo "exit=$?"
superclaude init-lite --help | sed -n '/^Options:/,$p'
```

**Expected result:**

```text
SuperClaude, version 6.4.0
<your bin folder>/ic
0
Usage: superclaude [OPTIONS] COMMAND [ARGS]...
Try 'superclaude --help' for help.

Error: No such command 'ic'.
exit=2
Options:
  --context-optimized       Audit project-local SuperClaude context surfaces
                            and estimate their weight.  [required]
  --project-root DIRECTORY  Project directory to audit (must be an existing
                            directory; default: current directory).
  --output FILE             Report output path. Relative values resolve
                            against --project-root (default: <project-
                            root>/.dev/superclaude/context-audit.md).
  --dry-run                 Render the report to stdout and write nothing
                            (does not create .dev/superclaude/).
  --scaffold                Also create advisory project-guidance files under
                            .dev/superclaude/project-guidance/.
  --force                   Overwrite init-lite-owned generated artifacts
                            under .dev/superclaude/ (never context inputs).
  --help                    Show this message and exit.
```

The `0` is the count of lines of `superclaude --help` that contain the word `ic`: the top-level command list (20 commands at the tag; `engine` is the new one) has no `ic` entry. `ic` exists only as the separate console script. (source: `pyproject.toml:71-72`; options `init_lite.py:285-323`; writer's run on the tag build.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: `init-lite` requires `--context-optimized` `[FREE]`

**Do:**

```bash
cd /tmp/d12/empty
superclaude init-lite; echo "exit=$?"
```

**Expected result:**

```text
Usage: superclaude init-lite [OPTIONS]
Try 'superclaude init-lite --help' for help.

Error: Missing option '--context-optimized'.
exit=2
```

(source: `init_lite.py:286-291`, `required=True`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: `--dry-run` on an empty folder `[FREE]`

**Do:**

```bash
cd /tmp/d12/empty
ls -A | wc -l
superclaude init-lite --context-optimized --dry-run; echo "exit=$?"
ls -A | wc -l
```

**Expected result:**

```text
0
<!-- generated-by: superclaude init-lite context-audit v1 -->

# SuperClaude Context Audit

- **Project root:** `/tmp/d12/empty`
- **Surfaces discovered:** 0
- **Estimated total tokens:** 0 (from 0 bytes, ceil(bytes/4))

## Surfaces

_No project-local SuperClaude context surfaces found._

## Recommendations (manual — no automatic migration)

No surfaces to optimize.


[dry-run] No files written; .dev/superclaude/ not created.
exit=0
0
```

`--project-root` defaults to the current folder. The folder still holds nothing afterwards. (source: report `init_lite.py:129-174`; dry run `:348-352`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4: `ic --help` `[FREE]`

**Do:** (`AIENV` points at a missing file; `--help` is answered before that file is read, so nothing of yours runs)

```bash
cd /tmp/d12/empty
AIENV=/tmp/d12/no-aienv ic --help; echo "exit=$?"
```

**Expected result:**

```text
ic — launch claude with --dangerously-skip-permissions and configurable model aliases

Usage:
  ic                          # source ~/.aienv defaults, launch claude
  ic <alias-or-model>         # override haiku slot (positional shortcut)
  ic -p <preset>              # apply a named preset (all 3 slots)
  ic -H <m> -S <m> -O <m>     # per-slot overrides (haiku/sonnet/opus)
  ic --haiku <m> --sonnet <m> --opus <m>
  ic --no-yolo                # launch claude WITHOUT --dangerously-skip-permissions
  ic <alias> -- <claude-args> # forward args after -- to claude

Resolution: a model value that is a lowercase name (kimi, qwen) becomes the value of
the variable of that name from ~/.aienv; any other value is passed to claude as is.

exit=0
```

There is no `ic: warning: ... not found` line (v5.0.0 printed one): the help check runs before `AIENV` is sourced. The help is lines 2 to 15 of the script with the leading `#` removed. **Warning:** the first help line is literal: `ic` without `--no-yolo` starts Claude Code with every permission check bypassed. (source: `scripts/ic:2-15,25-36`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local writes under /tmp/d12 (no model call)

Run Tier B in order, in one terminal. Steps 5 to 9 use `superclaude`; Steps 10 to 12 use `ic` with a stub `claude`.

#### Step 5: Create the sandbox project `[LOCAL-WRITE]`

**Do:** run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/d12/proj ] || echo "STOP: /tmp/d12/proj exists"
mkdir -p /tmp/d12/proj && cd /tmp/d12/proj
mkdir -p .claude/commands/sub .claude/skills/demo/refs .claude/agents/nested
printf '{"mcpServers":{}}\n' > .mcp.json
printf '{}\n' > .claude/settings.json
head -c 20000 /dev/zero | tr '\0' a > CLAUDE.md
head -c 4001 /dev/zero | tr '\0' a > .claude/commands/hello.md
head -c 10 /dev/zero | tr '\0' a > .claude/commands/sub/deep.md
head -c 999 /dev/zero | tr '\0' a > .claude/commands/notes.txt
head -c 400 /dev/zero | tr '\0' a > .claude/skills/demo/SKILL.md
head -c 999 /dev/zero | tr '\0' a > .claude/skills/demo/refs/other.md
head -c 16001 /dev/zero | tr '\0' a > .claude/agents/helper.md
head -c 999 /dev/zero | tr '\0' a > .claude/agents/nested/x.md
find . -type f | sort | xargs sha256sum > /tmp/d12/before.sha
wc -l < /tmp/d12/before.sha
```

**Expected result:** no `STOP` line, then `10`: ten seeded files. Three must NOT be counted by `init-lite`: `notes.txt` (not markdown), `refs/other.md` (not `SKILL.md`) and `agents/nested/x.md` (agents are not searched in sub-folders). (source: `init_lite.py:94-110`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6: Dry run on the sandbox project `[FREE]`

**Do:**

```bash
cd /tmp/d12
superclaude init-lite --context-optimized --project-root proj --dry-run; echo "exit=$?"
ls -A proj
```

**Expected result:**

```text
<!-- generated-by: superclaude init-lite context-audit v1 -->

# SuperClaude Context Audit

- **Project root:** `/tmp/d12/proj`
- **Surfaces discovered:** 7
- **Estimated total tokens:** 10111 (from 40433 bytes, ceil(bytes/4))

## Surfaces

| Surface | Bytes | Est. tokens | Weight |
|---------|-------|-------------|--------|
| `.claude/agents/helper.md` | 16001 | 4001 | high |
| `.claude/commands/hello.md` | 4001 | 1001 | medium |
| `.claude/commands/sub/deep.md` | 10 | 3 | low |
| `.claude/settings.json` | 3 | 1 | low |
| `.claude/skills/demo/SKILL.md` | 400 | 100 | low |
| `.mcp.json` | 18 | 5 | low |
| `CLAUDE.md` | 20000 | 5000 | high |

## Recommendations (manual — no automatic migration)

Biggest context contributors:

- `CLAUDE.md` (~5000 tokens, high)
- `.claude/agents/helper.md` (~4001 tokens, high)
- `.claude/commands/hello.md` (~1001 tokens, medium)
- `.claude/skills/demo/SKILL.md` (~100 tokens, low)
- `.mcp.json` (~5 tokens, low)

Consider moving large advisory sections of `CLAUDE.md` into project-guidance
refs under `.dev/superclaude/project-guidance/refs/` and referencing them on
demand, rather than loading them at session start. Apply changes by hand; this
report performs no automatic section migration.


[dry-run] No files written; .dev/superclaude/ not created.
exit=0
.claude
.mcp.json
CLAUDE.md
```

Rows are sorted by path; the five biggest are listed under Recommendations. No `.dev` folder appears. (source: `init_lite.py:33-34,46-62,81-112,129-174`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: Write the report, then re-run `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d12
superclaude init-lite --context-optimized --project-root proj; echo "exit=$?"
head -1 proj/.dev/superclaude/context-audit.md
find proj/.dev | sort
superclaude init-lite --context-optimized --project-root proj; echo "exit=$?"
```

**Expected result:**

```text
Context audit written to /tmp/d12/proj/.dev/superclaude/context-audit.md
Surfaces: 7; estimated tokens: 10111
exit=0
<!-- generated-by: superclaude init-lite context-audit v1 -->
proj/.dev
proj/.dev/superclaude
proj/.dev/superclaude/context-audit.md
Context audit written to /tmp/d12/proj/.dev/superclaude/context-audit.md
Surfaces: 7; estimated tokens: 10111
exit=0
```

The second run overwrites the report because it carries the marker. (source: `init_lite.py:25,28,243-264,354-356`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: `--scaffold`, then `--scaffold --force` `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d12
superclaude init-lite --context-optimized --project-root proj --scaffold; echo "exit=$?"
find proj/.dev/superclaude/project-guidance | sort
superclaude init-lite --context-optimized --project-root proj --scaffold | grep -c '^Scaffold:'
echo "edited by tester" >> proj/.dev/superclaude/project-guidance/SKILL.md
superclaude init-lite --context-optimized --project-root proj --scaffold --force | grep '^Scaffold:'
grep -c 'edited by tester' proj/.dev/superclaude/project-guidance/SKILL.md
```

**Expected result:**

```text
Context audit written to /tmp/d12/proj/.dev/superclaude/context-audit.md
Surfaces: 7; estimated tokens: 10111
Scaffold: /tmp/d12/proj/.dev/superclaude/project-guidance/SKILL.md
Scaffold: /tmp/d12/proj/.dev/superclaude/project-guidance/refs/README.md
exit=0
proj/.dev/superclaude/project-guidance
proj/.dev/superclaude/project-guidance/SKILL.md
proj/.dev/superclaude/project-guidance/refs
proj/.dev/superclaude/project-guidance/refs/README.md
0
Scaffold: /tmp/d12/proj/.dev/superclaude/project-guidance/SKILL.md
Scaffold: /tmp/d12/proj/.dev/superclaude/project-guidance/refs/README.md
0
```

A second `--scaffold` keeps existing scaffold files (no `Scaffold:` line, count `0`); `--force` rewrites both, so your added line is gone (final `0`). (source: `init_lite.py:178-197,267-282,358-359`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: Context files are refused as output, and files without the marker `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d12
superclaude init-lite --context-optimized --project-root proj --output CLAUDE.md; echo "exit=$?"
superclaude init-lite --context-optimized --project-root proj --output .mcp.json --force; echo "exit=$?"
superclaude init-lite --context-optimized --project-root proj --output .claude/audit.md; echo "exit=$?"
ls proj/.claude
(cd /tmp/d12/proj && find . -path ./.dev -prune -o -type f -print | sort | xargs sha256sum | diff - /tmp/d12/before.sha && echo "context files unchanged")
mkdir -p proj/notes && echo "my notes" > proj/notes/audit.md
superclaude init-lite --context-optimized --project-root proj --output notes/audit.md; echo "exit=$?"
superclaude init-lite --context-optimized --project-root proj --output notes/audit.md --force; echo "exit=$?"
cat proj/notes/audit.md
echo "hand edited" > proj/.dev/superclaude/context-audit.md
superclaude init-lite --context-optimized --project-root proj; echo "exit=$?"
superclaude init-lite --context-optimized --project-root proj --force; echo "exit=$?"
head -1 proj/.dev/superclaude/context-audit.md
```

**Expected result:**

```text
Error: Refusing to write /tmp/d12/proj/CLAUDE.md: target-project context inputs (CLAUDE.md, .mcp.json, .claude/**) are read-only.
exit=1
Error: Refusing to write /tmp/d12/proj/.mcp.json: target-project context inputs (CLAUDE.md, .mcp.json, .claude/**) are read-only.
exit=1
Error: Refusing to write /tmp/d12/proj/.claude/audit.md: target-project context inputs (CLAUDE.md, .mcp.json, .claude/**) are read-only.
exit=1
agents
commands
settings.json
skills
context files unchanged
Error: Refusing to overwrite /tmp/d12/proj/notes/audit.md: it lacks the init-lite generated marker. Re-runs overwrite only marked reports; --force overwrites a marker-less file only when it is init-lite-owned under .dev/superclaude/.
exit=1
Error: Refusing to overwrite /tmp/d12/proj/notes/audit.md: it lacks the init-lite generated marker. Re-runs overwrite only marked reports; --force overwrites a marker-less file only when it is init-lite-owned under .dev/superclaude/.
exit=1
my notes
Error: Refusing to overwrite /tmp/d12/proj/.dev/superclaude/context-audit.md: it lacks the init-lite generated marker. Re-runs overwrite only marked reports; --force overwrites a marker-less file only when it is init-lite-owned under .dev/superclaude/.
exit=1
Context audit written to /tmp/d12/proj/.dev/superclaude/context-audit.md
Surfaces: 7; estimated tokens: 10111
exit=0
<!-- generated-by: superclaude init-lite context-audit v1 -->
```

A relative `--output` resolves against `--project-root`. `--force` never lifts the context-file rule. Outside `.dev/superclaude/` a file without the marker is never overwritten, even with `--force`; inside it, `--force` overwrites. (source: `init_lite.py:115-126,200-218,243-264`; writer's run.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: Prepare a stub `claude` and a test `AIENV` for `ic` `[LOCAL-WRITE]`

Steps 10 to 12 never start the real Claude Code: a stub `claude` prints the arguments and model slots it receives.

**Do:** start a child shell, so the `PATH` change ends with it:

```bash
bash
unset ANTHROPIC_DEFAULT_OPUS_MODEL ANTHROPIC_DEFAULT_SONNET_MODEL ANTHROPIC_DEFAULT_HAIKU_MODEL
mkdir -p /tmp/d12/bin && cd /tmp/d12
cat > /tmp/d12/bin/claude <<'EOF'
#!/usr/bin/env bash
echo "stub claude args: [$*]"
echo "stub env: OPUS=${ANTHROPIC_DEFAULT_OPUS_MODEL:-<unset>} SONNET=${ANTHROPIC_DEFAULT_SONNET_MODEL:-<unset>} HAIKU=${ANTHROPIC_DEFAULT_HAIKU_MODEL:-<unset>}"
EOF
chmod +x /tmp/d12/bin/claude
cat > /tmp/d12/aienv <<'EOF'
export kimi=kimi-k2.6
export IC_PRESET_coding="opus=claude-opus-4-7 sonnet=gpt-codex haiku=kimi"
export IC_PRESET_bad="opus=x turbo=y"
EOF
export PATH=/tmp/d12/bin:$PATH AIENV=/tmp/d12/aienv
command -v claude
```

**Expected result:** `/tmp/d12/bin/claude`. `ic` reads `AIENV` instead of `~/.aienv` when it is set, and runs whichever `claude` comes first on `PATH`. (source: `scripts/ic:38-44,127-130`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: Default launch, `--no-yolo`, aliases, presets and forwarded arguments `[LOCAL-WRITE]`

**Do:** in the child shell of Step 10, in a terminal (not piped). `ic` ends in `exec claude --dangerously-skip-permissions` (`scripts/ic:127-130`), so the block does nothing and prints `STOP` unless `command -v claude` is the stub; if it prints `STOP`, you are not in the Step 10 child shell: go back to Step 10.

```bash
if [ "$(command -v claude)" = /tmp/d12/bin/claude ]; then
  ic; echo "exit=$?"
  ic --no-yolo; echo "exit=$?"
  ic --no-yolo 2>/dev/null; echo "exit=$?"
  ic kimi; echo "exit=$?"
  ic -p coding --no-yolo; echo "exit=$?"
  ic -p coding -S qwen3.6-plus; echo "exit=$?"
  ic --no-yolo kimi --resume extra -- -p hi; echo "exit=$?"
else
  echo "STOP: the stub claude is not first on PATH, so this is not the Step 10 child shell; run nothing from this block"
fi
```

**Expected result:** (writer's run through a pseudo-terminal)

```text
ic: opus=<unset>  sonnet=<unset>  haiku=<unset>
stub claude args: [--dangerously-skip-permissions]
stub env: OPUS=<unset> SONNET=<unset> HAIKU=<unset>
exit=0
ic: opus=<unset>  sonnet=<unset>  haiku=<unset>
stub claude args: []
stub env: OPUS=<unset> SONNET=<unset> HAIKU=<unset>
exit=0
stub claude args: []
stub env: OPUS=<unset> SONNET=<unset> HAIKU=<unset>
exit=0
ic: opus=<unset>  sonnet=<unset>  haiku=kimi-k2.6
stub claude args: [--dangerously-skip-permissions]
stub env: OPUS=<unset> SONNET=<unset> HAIKU=kimi-k2.6
exit=0
ic: opus=claude-opus-4-7  sonnet=gpt-codex  haiku=kimi-k2.6
stub claude args: []
stub env: OPUS=claude-opus-4-7 SONNET=gpt-codex HAIKU=kimi-k2.6
exit=0
ic: opus=claude-opus-4-7  sonnet=qwen3.6-plus  haiku=kimi-k2.6
stub claude args: [--dangerously-skip-permissions]
stub env: OPUS=claude-opus-4-7 SONNET=qwen3.6-plus HAIKU=kimi-k2.6
exit=0
ic: opus=<unset>  sonnet=<unset>  haiku=kimi-k2.6
stub claude args: [--resume extra -p hi]
stub env: OPUS=<unset> SONNET=<unset> HAIKU=kimi-k2.6
exit=0
```

Without `--no-yolo`, `ic` always adds `--dangerously-skip-permissions`. The `ic: opus=...` summary goes to stderr and appears only when stderr is a terminal (it is gone in the third command). The first bare word sets the haiku slot; `kimi` resolves to the `$kimi` variable of the `AIENV` file, while a value with no such variable (`qwen3.6-plus`, `gpt-codex`) passes through as is. Options apply left to right, so `-S` after `-p` wins. An unknown flag (`--resume`), a second bare word (`extra`) and everything after `--` go to `claude`. (source: `scripts/ic:51-60,86-116,120-130`.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12: `ic` refusals, then leave the child shell `[LOCAL-WRITE]`

**Do:** in the same child shell. As in Step 11, the block does nothing and prints `STOP` unless `command -v claude` is the stub, and `exit` (which leaves the child shell) is inside the guarded branch, so a wrong shell is never closed. The last `ic` line removes the stub from `PATH` to show the missing-`claude` message, so it runs only when `/usr/bin:/bin` holds no `claude` of its own: otherwise it would start the real Claude Code with `--dangerously-skip-permissions`, and it prints `SKIPPED` instead.

```bash
if [ "$(command -v claude)" = /tmp/d12/bin/claude ]; then
  ic -p nope; echo "exit=$?"
  ic -p bad; echo "exit=$?"
  ic -p; echo "exit=$?"
  ic -H; echo "exit=$?"
  ic --no-yolo -H HOME 2>/dev/null; echo "exit=$?"
  printf 'echo "$UNDEFINED_D12_VAR"\n' > /tmp/d12/aienv-bad
  AIENV=/tmp/d12/aienv-bad ic --help | head -n 1; echo "exit=${PIPESTATUS[0]}"
  AIENV=/tmp/d12/aienv-bad ic; echo "exit=$?"
  AIENV=/tmp/d12/no-such-file ic --no-yolo 2>&1 | head -n 1
  if [ -z "$(PATH=/usr/bin:/bin command -v claude)" ]; then
    PATH=/usr/bin:/bin AIENV=/tmp/d12/no-such-file "$(command -v ic)" --no-yolo; echo "exit=$?"
  else
    echo "SKIPPED: /usr/bin:/bin has a claude of its own; mark the last command N/A"
  fi
  exit
else
  echo "STOP: the stub claude is not first on PATH, so this is not the Step 10 child shell; run nothing from this block"
fi
```

**Expected result:**

```text
ic: unknown preset 'nope' (expected $IC_PRESET_nope in ~/.aienv)
exit=2
ic: unknown slot 'turbo' in $IC_PRESET_bad
exit=2
ic: option -p requires a value
exit=2
ic: option -H requires a value
exit=2
stub claude args: []
stub env: OPUS=<unset> SONNET=<unset> HAIKU=HOME
exit=0
ic — launch claude with --dangerously-skip-permissions and configurable model aliases
exit=0
/tmp/d12/aienv-bad: line 1: UNDEFINED_D12_VAR: unbound variable
exit=1
ic: warning: /tmp/d12/no-such-file not found; proceeding without defaults
```

then, for the last command (no `claude` on that `PATH`; the first line is the `ic: warning:` line again, then the summary, which appears only on a terminal):

```text
<install path>/superclaude/scripts/ic: line 130: exec: claude: not found
exit=127
```

- The unknown-preset message names `~/.aienv` even when `AIENV` points elsewhere (as in v5.0.0).
- `ic --no-yolo -H HOME` sets the haiku slot to the literal `HOME`: only a name that starts with a lowercase letter is looked up as an alias, so `HOME` and `PATH` are never replaced by the environment variable (changed since v5.0.0, where `HOME` resolved to your home folder; `scripts/ic:48-60`).
- A failing line in the `AIENV` file stops a normal `ic` launch (`exit=1`, the file is sourced under `set -euo pipefail`) but not `ic --help` (`scripts/ic:23-44`).
- A missing `AIENV` file is only a warning; a missing `claude` is `exit=127` from `exec` (`scripts/ic:43,127-130`).

(writer's run; the `exec` line number is the one of the tag's source file.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: `ic --no-yolo -- --version` with the real `claude` `[FREE]`

**Do:** in your original shell (no stub on `PATH`):

```bash
claude --version
AIENV=/tmp/d12/no-such-file ic --no-yolo -- --version; echo "exit=$?"
```

**Expected result:** `<version> (Claude Code)`, then `ic: warning: /tmp/d12/no-such-file not found; proceeding without defaults`, then the same `<version> (Claude Code)` line and `exit=0` (the slot summary line appears too when stderr is a terminal). No session starts and nothing is written. (source: `scripts/ic:127-130`; writer's run at the tag printed `2.1.347 (Claude Code)` twice, plus the wrapper line noted at the top of this guide.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: the slash command (one Claude Code session)

#### Step 14: `/sc:init-lite` and its unattended refusal `[CLAUDE-SESSION]`

All expected results here are UNVERIFIED (not run: needs a Claude Code session), derived from `src/superclaude/commands/init-lite.md`.

**Do:** `cd /tmp/d12/proj && claude`, then send:

```text
/sc:init-lite --context-optimized --dry-run
```

then:

```text
/sc:init-lite --context-optimized --unattended
```

`/exit`, then `ls -A /tmp/d12/proj/.dev/superclaude`.

**Expected result:** the command loads the skill `sc:init-lite-protocol` first (`init-lite.md`, "Activation"). The first run renders the same report as Step 6 in chat and writes nothing new. The second is refused before any work because `--unattended` needs `--report-dir`; the refusal is printed in chat only. The `ls` shows what Steps 7 to 9 left (`context-audit.md` and `project-guidance`) and no new file. The chat wording is the model's: judge by content. (source: `commands/init-lite.md`, "Arguments" and "Unattended mode".)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d12
```

Tiers A and B wrote nothing outside `/tmp/d12`. After Tier C your Claude Code history holds one session and the installed hooks have written their usual state and log rows under `~/.claude/` (guide D08).

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c61)`
