# Installer, doctor, MCP and version

covers: cli:install, cli:install-skill, cli:update, cli:doctor, cli:mcp, cli:version

The six top-level commands of the installer side of the CLI. None of them has a subcommand, so each entry runs `--help` of the command itself and one run that changes nothing outside a throwaway folder. This file refreshes `docs/testing/v5.0.0/user/D01-install-upgrade-doctor.md` and `docs/testing/v5.0.0/user/D02-mcp-servers.md` (history). What the real installer does to a HOME is not repeated here: a fresh install, `install --force`, the retire step and the codegraph download are rows U1 to U3 and A1 to A4 (`docs/testing/release/e2e-install.sh`, see `XC-cross-cutting.md`). The unit level is covered by C1: `tests/unit/test_cli_install.py`, `tests/unit/test_cli_doctor.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_update_command.py`, `tests/cli/test_update_script.py`, `tests/cli/test_install_failures.py` and `tests/cli/test_cli_registration.py`.

`superclaude` is the one of the installed candidate (`command -v superclaude`). Every command that could write is started with `env -i` and `HOME` set to a folder under `/tmp`, so the real `~/.claude`, `~/.local` and `~/.claude.json` are never written; the PATH given to it holds no `claude`, `orca` or `npx`, so none of them is called. No step uses `mcp --list`: it runs `claude mcp list` once per server.

## Steps

### Tier A - free smoke on the installed candidate (read only)

Run this tier in one shell: the first entry defines `SC` and `T`.

#### cli: version

**Do:**

```bash
SC=$(command -v superclaude); echo "SC=$SC"
T=$(mktemp -d /tmp/rt-g18a.XXXXXXXX); echo "T=$T"
"$SC" --version; echo "exit=$?"
"$SC" version; echo "exit=$?"
"$SC" version --help | grep -c 'Usage: superclaude version'
sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml | head -1
```

**Expected result:** `SuperClaude, version <v>` and `exit=0`, then `SuperClaude version <v>` and `exit=0`, then `1`, then `<v>` again from `pyproject.toml`.

All three `<v>` are the same string: the installed candidate carries the version of the clone under test (run from the root of the clone that holds the head commit). The two commands word the line differently on purpose (`SuperClaude, version` for the option, `SuperClaude version` for the command).

**Result:** (the runner fills this in)

#### cli: install

**Do:**

```bash
"$SC" install --help > "$T/install-help.txt"; echo "help exit=$?"
grep -cE '^  --(target|force|list|help) ' "$T/install-help.txt"
"$SC" install --list > "$T/list.txt"; echo "list exit=$?"
grep -E '^(Core|Commands|Agents|Skills|Templates): ' "$T/list.txt" > "$T/counts.txt"; cat "$T/counts.txt"
awk '$1 == "Skills:" { if ($4 + 0 < $2 + 0) bad = 1; next } { if ($4 != $2) bad = 1 } END { exit bad }' "$T/counts.txt"; echo "counts exit=$?"
grep -c '^codegraph MCP (pinned v' "$T/list.txt"
```

**Expected result:** `help exit=0`, `4`, `list exit=0`, five count lines, `counts exit=0` and `1`.

`--help` shows exactly the options `--target TEXT`, `--force`, `--list` and `--help`, and says the codegraph phase is required and does not receive `--force`. The count lines read `Core: <n> available, <n> installed`, `Commands:`, `Agents:` and `Templates:` with the same number twice, and `Skills: <n> available, <m> installed` with `m` at least `n` (other skills, for example Orca's, can add to `m`). The `counts exit=0` line is the assertion: a candidate whose installed files are fewer than the shipped ones is a FAIL. `--list` downloads nothing and runs no `claude mcp` command; it also prints the `Retired MCP registrations (user scope):` block.

**Result:** (the runner fills this in)

#### cli: mcp

**Do:**

```bash
mkdir -p "$T/home"
m() { env -i HOME="$T/home" PATH=/usr/bin:/bin "$SC" mcp "$@"; echo "exit=$?"; }
m --help
m --dry-run
m --dry-run --servers serena
m --uninstall
m </dev/null
m --dry-run --servers litellm
m --dry-run --servers codegraph --scope project
m --dry-run --servers codegraph
echo "home entries: $(ls -A "$T/home" | wc -l)"
```

**Expected result:** `Usage: superclaude mcp [OPTIONS]` and `exit=0` for `--help`, the menu and `[DRY RUN] Available choices only; select servers explicitly to preview an operation.` and `exit=0` for `--dry-run`, and `home entries: 0` at the end.

- `--help`: the options are exactly `-s, --servers TEXT` (repeatable), `--list`, `--scope [local|project|user]`, `--dry-run` and `--help`; no `--uninstall` and no `--yes`.
- `--dry-run`: the menu lists `context7`, `playwright`, `morphllm-fast-apply`, `tavily`, `auggie`, `codegraph` and `litellm` in that order, after `g. AIRIS MCP Gateway: airis-mcp-gateway; setup is off for now`; no `serena` and no `codebase-memory-mcp` entry.
- `--dry-run --servers serena`: `Unknown MCP server selection: serena` and `exit=1`.
- `--uninstall`: `Error: No such option '--uninstall'.` after the usage lines, `exit=2`.
- no terminal and no selection: `Explicit server selection is required; use --servers.` and `exit=1`.
- `litellm`: `[DRY RUN] Would run: claude mcp add --transport http --scope user litellm http://ibcore:4000/mcp/ --header ...` with the key written as the placeholder `${LITELLM_API_KEY}`, `Successfully previewed 1 MCP server(s).` and `exit=0`.
- `codegraph` with `--scope project`: `codegraph is registered at user scope only; use --scope user.`, `Partially completed: 0/1 previewed. Failed servers: codegraph` and `exit=1`; without `--scope`: a `[DRY RUN] Would reuse a codegraph <pinned version> found on PATH or in ~/.local/bin, otherwise download the pinned ... release for this platform and verify its SHA-256 ... No changes made.` line, then `Successfully previewed 1 MCP server(s).` and `exit=0`.

Dry runs reach no prerequisite check and no registration. Step 7 of the 5.0.0 guide gave a different line when `litellm` was already registered; in the empty throwaway HOME it is never registered.

**Result:** (the runner fills this in)

### Tier B - commands run in a throwaway HOME

Run this tier in one shell: the first entry defines `SC`, `T` and `run`, and the next two use them.

#### cli: install-skill

**Do:**

```bash
SC=$(command -v superclaude)
T=$(mktemp -d /tmp/rt-g18b.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
run() { env -i HOME="$T/home" PATH=/usr/bin:/bin "$@"; }
run "$SC" install-skill --help; echo "exit=$?"
run "$SC" install-skill confidence-check --target "$T/skills"; echo "exit=$?"
run "$SC" install-skill confidence-check --target "$T/skills"; echo "exit=$?"
run "$SC" install-skill confidence-check --target "$T/skills" --force; echo "exit=$?"
run "$SC" install-skill no-such-skill --target "$T/skills2"; echo "exit=$?"
ls "$T/skills" "$T/skills/confidence-check"; ls "$T/skills2" 2>&1
echo "home entries: $(ls -A "$T/home" | wc -l)"
```

**Expected result:** `Usage: superclaude install-skill [OPTIONS] SKILL_NAME` with `--target TEXT` (default `~/.claude/skills`) and `--force`, then `exit=0`; the first install succeeds (`exit=0`), the second is refused, the third with `--force` succeeds, the unknown skill is refused, and `home entries: 0`.

- First: `Skill 'confidence-check' installed successfully to <T>/skills/confidence-check` and `exit=0`.
- Second: `Skill 'confidence-check' already installed (use --force to reinstall)` and `exit=1`.
- Third (`--force`): the success line again and `exit=0`.
- Unknown skill: `Skill 'no-such-skill' not found` and `exit=1`; nothing is created, so the last `ls` says `No such file or directory`.
- `ls` shows `confidence-check` and, inside it, `SKILL.md`, `__init__.py` and `confidence.ts`.

The help example now names `confidence-check` (a skill that exists); the 5.0.0 help named `pm-agent`, which did not.

**Result:** (the runner fills this in)

#### cli: update

**Do:**

```bash
U="$T/uhome"; mkdir -p "$U"
run2() { env -i HOME="$U" PATH="$U/.local/bin:/usr/bin:/bin" "$@"; }
run2 "$SC" update --help; echo "help exit=$?"
run2 "$SC" update > "$T/update1.txt" 2>&1; echo "update exit=$?"
head -1 "$T/update1.txt"
run2 "$SC" install --list | grep -E '^(Core|Commands|Agents|Skills|Templates): ' > "$T/counts2.txt"; cat "$T/counts2.txt"
awk '$1 == "Skills:" { if ($4 + 0 < $2 + 0) bad = 1; next } { if ($4 != $2) bad = 1 } END { exit bad }' "$T/counts2.txt"; echo "counts exit=$?"
test ! -e "$U/.claude.json"; echo "no mcp config written exit=$?"
(cd "$U" && find . -type f | sort) > "$T/before.txt"
run2 "$SC" update > "$T/update2.txt" 2>&1; echo "second update exit=$?"
(cd "$U" && find . -type f | sort) > "$T/after.txt"
echo "changed files: $(diff "$T/before.txt" "$T/after.txt" | grep -c '^[<>]'), other than a settings backup: $(diff "$T/before.txt" "$T/after.txt" | grep '^[<>]' | grep -vc 'settings.json.bak\.')"
```

**Expected result:** `help exit=0`, `update exit=0`, five count lines, `counts exit=0`, `no mcp config written exit=0`, `second update exit=0` and `changed files: 1, other than a settings backup: 0`.

The help starts `Usage: superclaude update [OPTIONS]`, and the first line of the update output holds `Updating SuperClaude to version <v>...` after a leading symbol.

`update` rewrites the core files, commands, agents, skills, hooks, templates, rules, output styles and settings defaults of the throwaway HOME (the counts of `install --list` then show every available file installed), and never touches MCP registrations. Lines such as `Plugins: claude CLI not found; skipped` and a Playwright browser warning are expected here: the PATH holds no `claude` or `npx`. A second run is a no-change run except for one new `settings.json.bak.<time>` backup of `settings.json` (a finding only if any other file changes). The packaged upgrade over an older install is row U2, and `./update.sh` is row U3.

**Result:** (the runner fills this in)

#### cli: doctor

**Do:**

```bash
run2 "$SC" doctor --help | grep -c 'Usage: superclaude doctor'
run2 "$SC" doctor --verbose > "$T/doctor1.txt" 2>&1; echo "doctor exit=$?"
grep -E 'agent\(s\) installed|ccsession skill|SuperClaude is healthy|checks failed' "$T/doctor1.txt"
echo "agents on disk: $(ls "$U/.claude/agents" | wc -l)"
run "$SC" doctor > "$T/doctor0.txt" 2>&1; echo "empty home exit=$?"
grep -c 'checks failed' "$T/doctor0.txt"
```

**Expected result:** `1`, `doctor exit=0`, a line `<n> agent(s) installed`, `ccsession skill, launcher, env and hook present`, `SuperClaude is healthy`, `agents on disk: <n>` with the same `<n>`, then `empty home exit=1` and `1`.

The doctor of the updated throwaway HOME runs seven checks (pytest plugin, agents, skills, configuration, ccsession, codegraph registration, retired MCP registrations) and passes; with no codegraph registered the check still passes and says `no codegraph registration; run superclaude install`. A HOME with nothing installed fails the `ccsession installed` check and prints `1/7 checks failed` (`exit=1`), which is the control that shows the doctor can fail. Note that `doctor` alone proves little (it passes with zero agents or skills installed), so the count comparison above, and row U1, are the assertions. Remove `$T` by its literal path afterwards.

**Result:** (the runner fills this in)

### Tier C - live interactive session

There is no Tier C entry for this group.
