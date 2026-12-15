# E2E Test Guide: `ccsession` for users (`6.4.0`, tag `v6.4.0`, commit `f06c16c61`)

Anchor: v6.4.0 (f06c16c61), version 6.4.0

> **Supersedes** `docs/testing/master-51f0c9a1/user/D07-ccsession.md`, which stays as history. Between that guide and `v6.4.0` the user-visible behaviour this guide checks did not change: the only code change in `ccsession` is in the Orca tab functions (`orca_tab_file`, `orca_tab_session`, the new `orca_tab_prune`, lines 736 to 811), which sit below the help and the marker code and above the list, ask and launch code, so every line number after about line 743 moved down by 36 lines. This guide therefore cites those places by function name with the current line, and the writer re-ran Steps 2 to 15 against the tag (Step 1 reads your real install and was not run; every result matches the old guide's text; the byte sizes in Steps 14 and 15 depend on the length of the path of your scratch folder, see Step 14). It leaves out what other guides own: tier policy and model data (`--tier`, `--model`, `--models-status`, `--refresh-models`, the gateway shim; the 6.4.0 data adds a fourth-tier model, Muse Ember 1.1 in slot `T4Model04`, model data version 2026-12-10.1, `CHANGELOG.md` and `ccsession-models.json`) belong to the operator guides for ccsession; `ccsession-orca`, Orca tab titles and the new pruning of stale Orca tab files need Orca and are not covered here (UNVERIFIED at the tag, see "Not covered"). The user page `docs/user-guide/ccsession.md` is written separately; this guide is derived from the code, not from that page.

- **Capability:** `ccsession <name>` starts or resumes a Claude Code session under a name that ccsession and Claude Code share (`--name`, `/rename`). Names belong to the repository and the lists follow the worktree (`--here`, `--here --all`, `--list`, `--rm`, `--ask`). Each saved session carries a marker, `human` or `agent`, saying who chose its name. Sessions an agent named are hidden from the lists (`--agents` shows them), `--classify` and `--mark` set markers, and `--prune` deletes old agent sessions (never a person's) after a typed confirmation. ccsession warns when Claude Code's own retention is shorter than 90 days.
- **Audience:** end user
- **Source of truth:** `src/superclaude/skills/ccsession-tag/ccsession` (help block `:2-125`, printed by `show_help` at `:2318`; `mark_session` `:463-492`; `sync_name_locked` marker rules `:592-613`; `list_sessions` `:1940` with its hidden-agents line at `:2104`; `retention_warning` `:2108`; `agent_prune_hint` `:2123`; `ask_session_name` `:2134`; the `--list | --here` case `:2352`; the `--ask` case `:2376`; the `--rm` case `:2380`; the launch origin rule `:2471-2486`; launch messages `:2493-2562`; the Orca tab functions, not covered, `:736-811`); `src/superclaude/skills/ccsession-tag/session_keep.py` (`classify` `:274-330`, `plan` `:598-737`, `print_prune` `:962-1044`, `confirm_delete` `:1050-1089`, `keep_days` `:1092-1100`, `hint` `:1103-1118`); `src/superclaude/skills/ccsession-tag/retention.py` (`MIN_DAYS = 90` `:63`, `check` `:121-157`); `src/superclaude/skills/ccsession-tag/hooks/session-name.sh`; `src/superclaude/cli/doctor.py:57-131`; `src/superclaude/cli/install_ccsession.py:56-161`; `src/superclaude/hooks/hooks.json:33-42,54-82`
- **Est. time:** Tier A: 5 minutes. Tier B: 25 to 35 minutes.

## What this guide needs

| Tier | Steps | Needs | Expected results |
|---|---|---|---|
| A, read-only | 1 to 4 | the installed `ccsession`, `superclaude`, `jq`, `python3` | run by the writer against the tag in a throwaway HOME (Step 1 reads your real install: derived from code) |
| B, files under `/tmp/d07` | 5 to 15 | `bash`, `git` 2.28 or later, `python3` 3.10 or later | run by the writer against the tag, same commands (the typed answers of Steps 9 and 15 through a pseudo-terminal) |
| C, a real Claude Code session | none written | a Claude login that works in a throwaway HOME | NOT WRITTEN: see "Not covered" |

No step needs GitHub, Orca or a paid model. Tier B never starts Claude Code: it uses a stand-in `claude` that prints what ccsession hands it.

## Preconditions

- SuperClaude installed for your user (`superclaude install` done) from the commit under test: `superclaude --version` prints `SuperClaude, version 6.4.0`. Also check the files: if you have a checkout of tag `v6.4.0`, `diff -r ~/.claude/skills/ccsession-tag <checkout>/src/superclaude/skills/ccsession-tag` should print nothing except cache files.
- Linux with `bash`, `git` (2.28 or later), `python3` (3.10 or later), `jq`, `sed` and GNU `touch -d`. The guide was run on Linux only; other systems are UNVERIFIED.
- `/tmp/d07` does not exist (`[ ! -e /tmp/d07 ] && echo OK` prints `OK`).
- **Where the steps write.** Tier A writes only inside a `mktemp -d /tmp/d07-a.XXXXXX` folder. Tier B writes only under `/tmp/d07`. Every ccsession command in Tiers A and B runs with `env -i HOME=<throwaway>`, so ccsession's name lists, markers and the stand-in transcripts land in the throwaway HOME, never in your real `~/.claude`. Step 1 only reads your real home.
- **One warning.** Never run `ccsession --prune --apply` against your real HOME while testing this guide. `--prune` deletes real conversations. Every `--prune` here goes through the `d7` or `a7` helpers.

## What you're verifying

- Lists: `--here` lists this worktree's sessions, then those whose worktree was removed, and counts the others; `--here --all` and `--list` show everything. A name with a space is one name; `--name` accepts a name that starts with `-`.
- A resumed session keeps its name; a name another saved session has gets `-2`; `--rm` removes only the name.
- Markers: a launch from a terminal is `human`, a launch with no terminal or inside Claude Code is `agent`; a person's `/rename` is `human`; `--classify` marks sessions whose every name ends in the `--auto-name` stamp; `--mark` changes one marker (the only way to lower `human`).
- Agent sessions are hidden by default and counted in a line under the list; `--agents` shows them.
- `--prune` is a dry run by default, never fewer than 30 days, never touches a `human` or unmarked session, asks for a typed number before deleting, and refuses without a terminal unless `--yes` is given.
- ccsession warns when Claude Code deletes saved sessions sooner than 90 days.

---

## Steps

### Tier A: read-only checks

#### Step 1: The installed launchers, hooks and retention setting `[FREE]`

**Do:** (reads your real install and writes nothing)

```bash
superclaude --version
ls -l ~/.local/bin/ccsession ~/.local/bin/ccsession-orca
superclaude doctor --verbose 2>&1 | grep -A1 'ccsession installed'
grep -c 'ccsession-tag/hooks/session-start.sh' ~/.claude/settings.json
grep -c 'ccsession-tag/hooks/session-name.sh' ~/.claude/settings.json
jq .cleanupPeriodDays ~/.claude/settings.json
```

**Expected result:**

- `SuperClaude, version 6.4.0`.
- Two symlinks: `~/.local/bin/ccsession -> <your home>/.claude/skills/ccsession-tag/ccsession` and `~/.local/bin/ccsession-orca -> <your home>/.claude/skills/ccsession-tag/ccsession-orca` (source: `install_ccsession.py:56-71`; message `ccsession wired at <dest>` at `:161`).
- `✅ ccsession installed`, then an indented line `ccsession skill, launcher, env and hook present` (source: `doctor.py:126-131`). A `(warning: ~/.local/bin not on PATH)` after the name means your `PATH` lacks `~/.local/bin`; a FAIL lists what is missing, for example `ccsession UserPromptSubmit hook not registered` (`doctor.py:65-119`). The failed form (`❌ ccsession installed ...` followed by the missing paths) was seen by the writer in an empty HOME; the passing form is UNVERIFIED (not run against a real install).
- `1`, then `2`: the SessionStart hook once, and `session-name.sh` for UserPromptSubmit and SessionEnd (source: `hooks.json:38,58,78`).
- `90` or a larger number you chose yourself: the installer raises `cleanupPeriodDays` to 90 and never lowers a larger value (source: `retention.py:63,180-238`; `install.sh:15,173-178`). If managed settings (`/etc/claude-code/managed-settings.json` or `managed-settings.d/*.json`) set the key, they win over this file (`retention.py:14-20`); then `jq` may print `null` here and Step 4 shows what ccsession sees.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: The help names the agent-session options `[FREE]`

**Do:** (a throwaway HOME so the help cannot touch yours)

```bash
A=$(mktemp -d /tmp/d07-a.XXXXXX) && mkdir -p "$A/no-managed" "$A/.claude/projects" && printf '{"cleanupPeriodDays": 90}\n' > "$A/.claude/settings.json" && cd "$A" && echo "$A"
a7() { env -i HOME="$A" PATH="$HOME/.local/bin:/usr/bin:/bin" LANG=C.UTF-8 CCSESSION_MODELS_REFRESH=0 CCSESSION_MANAGED_SETTINGS_DIR="$A/no-managed" ccsession "$@"; }
a7 --help | grep -E '^  ccsession (--here --all|--list --agents|--mark|--classify|--prune|--ask|--auto-name|--check-name|--models-status)|^  ccsession-orca' | cut -c1-90
a7 --help | grep -c 'CCSESSION_MODELS_REFRESH=0'
```

**Expected result:** the folder name, then these ten lines (the help prints more lines under each; `cut` keeps the first 90 characters), then `1`:

```text
  ccsession --here --all    List the sessions of every worktree of this repo
  ccsession --list --agents, ccsession --here --agents [--all]
  ccsession --mark <name> <agent|human>
  ccsession --classify [--apply]
  ccsession --prune [--apply [--yes]] [--days N]
  ccsession --ask [<hint>]  List saved sessions as --here does, ask for a session
  ccsession --auto-name [<task text>]
  ccsession --check-name <name>
  ccsession-orca [<claude args>]
  ccsession --models-status Show which model data is in use and when it was checked
```

(source: the help comment block at the top of `ccsession`, printed by `show_help`; writer's run of the tag's script.) In a Coder workspace in tier mode the help ends with an extra `Tiers in this workspace` block; that block is not part of this guide. Keep `$A` and `a7` for Steps 3 and 4.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3: The list and agent commands in an empty home `[FREE]`

**Do:** (same terminal as Step 2)

```bash
a7 --list; echo "exit=$?"
a7 --here; echo "exit=$?"
a7 --classify; echo "exit=$?"
a7 --prune; echo "exit=$?"
a7 --prune --apply </dev/null; echo "exit=$?"
a7 --mark foo bogus; echo "exit=$?"
a7 --mark foo agent; echo "exit=$?"
a7 --prune --days 29; echo "exit=$?"
a7 --rm; echo "exit=$?"
```

**Expected result:** (all lines were produced by the writer's run against the tag)

```text
No labeled sessions yet.
Start one with: ccsession <topic>
Or name an open session from inside Claude Code: /rename <topic>
exit=0
No labeled sessions in this workspace yet.
Start one with: ccsession <topic>
Or name an open session from inside Claude Code: /rename <topic>
exit=0
Would mark agent: 0 session names
Auto-named sessions: 0. Left unmarked (a name a person gave, or not an auto-name): 0. Already marked: 0.
Dry run: nothing was written. Run with --apply to write the markers.
exit=0
Agent sessions that have not changed in more than 30 days (Claude Code keeps sessions 90 days here):
  none
Would delete 0 agent sessions (0 B).
No saved conversation found anywhere: stale names are not removed.
LOWERS THE LIMIT: Claude Code keeps sessions 90 days here; this removes 0 agent sessions that are between 30 and 90 days old (0 bytes).
Dry run: nothing was deleted. Run with --apply to delete.
exit=0
```

then the same block again but ending `Deleted 0 agent sessions (0 B) and 0 stale entries.` and `exit=0` (nothing to delete, so no confirmation is asked), then:

```text
Usage: ccsession --mark <name> <agent|human>
exit=2
No label 'foo' in this workspace.
exit=1
ccsession: --days and CCSESSION_AGENT_KEEP_DAYS must be a whole number of at least 30 (an agent session is never kept shorter); nothing was deleted.
exit=2
Usage: ccsession --rm <topic>
exit=2
```

(source: the `--list | --here` case (`ccsession` line 2352) for the lists; `session_keep.py:316-330,962-1044,1092-1100`; `ccsession:463-492`, the `--rm` case, line 2380). Nothing is created in `$A` besides what Step 2 made. If you leave out the `projects` folder that Step 2 created, `--classify` and `--prune` add the line `Skipped a saved-name list could not be read: nothing is marked this run` or `Some saved conversations could not be read, so nothing was called old or gone` because the folder is missing: a quirk of an empty HOME, not a failure.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4: The retention warning `[FREE]`

**Do:** (same terminal; the warning goes to standard error, so `2>&1 >/dev/null` shows only it)

```bash
a7 --list 2>&1 >/dev/null; echo "(90 days set: nothing above this line)"
printf '{"cleanupPeriodDays": 20}\n' > "$A/.claude/settings.json"
a7 --list 2>&1 >/dev/null
a7 --prune | head -n 1
rm "${A:?}/.claude/settings.json"
a7 --list 2>&1 >/dev/null
```

**Expected result:**

- With 90 days set: nothing is printed before the note line.
- With 20: `ccsession: Claude Code deletes saved sessions after 20 days (cleanupPeriodDays is set in ~/.claude/settings.json), so named sessions older than that lose their conversation. Raise it to 90 or more (the ccsession installer does this).` Then `Claude Code already deletes saved sessions after 20 days here, which is at or before the 30 days asked for, so no agent session is removed.`
- With no settings file: `ccsession: Claude Code deletes saved sessions after 30 days (cleanupPeriodDays is not set, so Claude Code's default applies), so named sessions older than that lose their conversation. Run the ccsession installer (it sets 90) or add "cleanupPeriodDays": 90 to ~/.claude/settings.json.`
- The `~` in the messages is your throwaway HOME (source: `retention.py:121-157`; `retention_warning` in `ccsession`; `session_keep.py:966-971`; writer's run of the tag). The `$A/no-managed` folder stands in for a machine with no managed settings: on a machine whose `/etc/claude-code` sets the key, ccsession reports that value instead (`retention.py:94-112`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local writes under /tmp/d07

Every Tier B command runs through the helper `d7`, which starts ccsession with `env -i` (nothing from your shell leaks in), `HOME=/tmp/d07/home`, the stand-in `claude` (`CLAUDE_BIN`), no model-data check at launch (`CCSESSION_MODELS_REFRESH=0`), no workspace env file and an empty managed-settings folder. The throwaway HOME has `cleanupPeriodDays: 90`. Keep the terminal you use for Step 5 open until Cleanup.

#### Step 5: Build the throwaway HOME, the stand-in and a scratch repository `[LOCAL-WRITE]`

**Do:**

```bash
[ ! -e /tmp/d07 ] || { echo "remove /tmp/d07 first"; false; }
mkdir -p /tmp/d07/home/.claude/skills /tmp/d07/home/.local/bin /tmp/d07/bin /tmp/d07/no-managed
cp -r ~/.claude/skills/ccsession-tag /tmp/d07/home/.claude/skills/
rm -rf /tmp/d07/home/.claude/skills/ccsession-tag/__pycache__
for f in ccsession ccsession-orca; do ln -s "/tmp/d07/home/.claude/skills/ccsession-tag/$f" "/tmp/d07/home/.local/bin/$f"; done
printf '{"cleanupPeriodDays": 90}\n' > /tmp/d07/home/.claude/settings.json
cat > /tmp/d07/bin/claude <<'EOF'
#!/bin/bash
# Stand-in for Claude Code: prints what ccsession hands it, then exits.
printf 'FAKE-CLAUDE args:'; printf ' [%.60s]' "$@"; echo
echo "FAKE-CLAUDE CLAUDE_TOPIC=${CLAUDE_TOPIC:-} TITLE_OFF=${CLAUDE_CODE_DISABLE_TERMINAL_TITLE:-} ORIGIN=${CCSESSION_ORIGIN:-}"
EOF
chmod +x /tmp/d07/bin/claude
cat > /tmp/d07/d7.sh <<'EOF'
d7() {
  env -i HOME=/tmp/d07/home PATH=/tmp/d07/home/.local/bin:/usr/bin:/bin LANG=C.UTF-8 \
    TERM="${TERM:-xterm}" CLAUDE_BIN=/tmp/d07/bin/claude \
    CCSESSION_MODELS_REFRESH=0 CCSESSION_MANAGED_SETTINGS_DIR=/tmp/d07/no-managed \
    AIDEV_AI_DEFAULTS_PATH=/tmp/d07/no-defaults.sh \
    ${D7_EXTRA:-} "$@"
}
mk() {  # <folder> <session id> <name> [days old]: a stand-in transcript, then the name
  local d t
  d=/tmp/d07/home/.claude/projects/$(printf '%s' "$1" | sed 's/[^A-Za-z0-9]/-/g')
  mkdir -p "$d"
  t="$d/$2.jsonl"
  printf '{"cwd":"%s","gitBranch":"%s"}\n' "$1" "$(git -C "$1" branch --show-current)" > "$t"
  [ -z "${4:-}" ] || touch -d "$4 days ago" "$t"
  (cd "$1" && d7 ccsession --sync-name "$2" "$3")
}
EOF
source /tmp/d07/d7.sh
git init -q -b main /tmp/d07/repo
git -C /tmp/d07/repo -c user.name=d07 -c user.email=d07@example.invalid commit -q --allow-empty -m init
git -C /tmp/d07/repo remote add origin https://github.com/example/d07-repo.git
git -C /tmp/d07/repo worktree add -q /tmp/d07/repo-wt2 -b wt2
git -C /tmp/d07/repo worktree add -q /tmp/d07/repo-wt3 -b wt3
cd /tmp/d07/repo && d7 ccsession --key
mk /tmp/d07/repo aaaaaaaa-0000-4000-8000-000000000001 "my work"
mk /tmp/d07/repo bbbbbbbb-0000-4000-8000-000000000002 "-dash name"
mk /tmp/d07/repo-wt2 cccccccc-0000-4000-8000-000000000003 "wt2 task"
mk /tmp/d07/repo-wt3 dddddddd-0000-4000-8000-000000000004 "wt3 task"
mk /tmp/d07/repo eeeeeeee-0000-4000-8000-000000000005 "my work"
git -C /tmp/d07/repo worktree remove /tmp/d07/repo-wt3
```

**Expected result:** six lines, and nothing else:

```text
github.com-example-d07-repo
my work
-dash name
wt2 task
wt3 task
my work-2
```

The first is the name-list key: the network `origin` as host and path, so every worktree of the repository shares one list; the origin is never contacted. The five `mk` lines print the name each session was saved under: `--sync-name` (the call the naming hooks make) prints a name only when it changed something, and a name another saved session already has gets `-2` (source: `sync_name_locked` in `ccsession`, `:571-630`; writer's run of this exact block against the tag). The copy runs exactly your installed ccsession; it is copied because ccsession looks for its helper files beside itself.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6: `--here`, `--here --all` and `--list` `[LOCAL-WRITE]`

**Do:** (in the Step 5 terminal)

```bash
cd /tmp/d07/repo && d7 ccsession --here
d7 ccsession --here --all
cd /tmp && d7 ccsession --list; cd /tmp/d07/repo
```

**Expected result:** (`<date>` and the times are today's; a file system without creation times shows `(times unavailable)`)

```text

d07-repo  (worktree: repo)
  -dash name              started <date> <hh:mm>  last <hh:mm>  (0m)  bbbbbbbb
  my work-2               started <date> <hh:mm>  last <hh:mm>  (0m)  eeeeeeee
  my work                 started <date> <hh:mm>  last <hh:mm>  (0m)  aaaaaaaa
Sessions whose worktree was removed (they continue here):
  wt3 task                started <date> <hh:mm>  last <hh:mm>  (0m)  dddddddd  (was /tmp/d07/repo-wt3)
1 more session in other worktrees of this repo: ccsession --here --all
```

- `--here` lists this worktree's sessions under the repository name taken from `origin` (`d07-repo`) with `(worktree: repo)`, then the sessions whose worktree was removed with the folder they were started in, and only counts the session of `repo-wt2`, which still exists.
- `--here --all` and `--list` print the heading `d07-repo` (no worktree part) and all five rows, `wt2 task` (`cccccccc`) and `wt3 task` (`dddddddd`) included, with no section line and no count.
- Rows start with a blank line. No `agent sessions hidden` line yet: nothing is marked.

(source: the `--list | --here` case of the main dispatch in `ccsession` (line 2352) and the `list_sessions` function (line 1940); writer's run against the tag.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: A name at launch is Claude Code's name too `[LOCAL-WRITE]`

**Do:** (type these at your terminal; do not pipe their output, because the launch rule in Step 10 looks at your terminal)

```bash
cd /tmp/d07/repo
d7 ccsession "brand new"
d7 ccsession "my work"
d7 ccsession "wt2 task"
d7 ccsession --name "-dash name" --claude-args -p hi
d7 ccsession "-dash name"
D7_EXTRA="CC_CLAUDE_FLAGS=--verbose" d7 ccsession "my work"
D7_EXTRA="CCSESSION_PERMISSIONS=default" d7 ccsession "my work"
ls /tmp/d07/home/.claude/projects/github.com-example-d07-repo/topics/
```

**Expected result:** in a terminal each launch ends with `ORIGIN=human`:

1. `[ccsession] Starting new session labeled 'brand new'`, then `FAKE-CLAUDE args: [--dangerously-skip-permissions] [--allowedTools=Grep] [--name] [brand new]` and `FAKE-CLAUDE CLAUDE_TOPIC=brand new TITLE_OFF= ORIGIN=human`: a name with a space is one name, passed to Claude Code as `--name`.
2. `[ccsession] Resuming 'my work' (session aaaaaaaa)`, then args `[--dangerously-skip-permissions] [--allowedTools=Grep] [--name] [my work] [--resume] [aaaaaaaa-0000-4000-8000-000000000001]`.
3. `[ccsession] Resuming 'wt2 task' (session cccccccc)`, then `[ccsession] WARNING: 'wt2 task' was started in /tmp/d07/repo-wt2. It continues here, in /tmp/d07/repo: its edits and commits go to this worktree. To work in its own worktree instead, exit and run ccsession there.`, then args ending `[--name] [wt2 task] [--resume] [cccccccc-0000-4000-8000-000000000003]`.
4. `[ccsession] Resuming '-dash name' (session bbbbbbbb)`, then args ending `[--name] [-dash name] [--resume] [bbbbbbbb-0000-4000-8000-000000000002] [-p] [hi]`: `--name` takes a name starting with `-`, and everything after `--claude-args` goes to Claude Code unchanged.
5. `[ccsession] Starting untagged session`, then `FAKE-CLAUDE args: [--dangerously-skip-permissions] [--allowedTools=Grep] [-dash name]` and an empty `CLAUDE_TOPIC=`: without `--name`, a first argument starting with `-` is read as a Claude Code option, never as a name.
6. `[ccsession] Resuming 'my work' (session aaaaaaaa)`, then `FAKE-CLAUDE args: [--verbose] [--name] [my work] [--resume] [aaaaaaaa-0000-4000-8000-000000000001]`: `CC_CLAUDE_FLAGS` replaces the default `--dangerously-skip-permissions --allowedTools=Grep`.
7. The same resume, with args `[--allowedTools=Grep] [--name] [my work] [--resume] [aaaaaaaa-...]`: `CCSESSION_PERMISSIONS=default` drops `--dangerously-skip-permissions` and keeps `--allowedTools=Grep`.
8. The list folder holds `-dash name.txt`, `my work-2.txt`, `my work.txt`, `wt2 task.txt` and `wt3 task.txt`, and no `brand new.txt`: ccsession itself never saves a new name. The SessionStart hook of the real Claude Code does, and the stand-in runs no hooks (Step 11 runs the hook by hand).

(source: launch messages the launch section of `ccsession` (lines 2493 to 2562, the `[ccsession] ...` messages); flags `ccsession:144-165`; writer's run of the tag. Run without a terminal by the writer the same commands print `ORIGIN=agent`: see Step 10.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: Name rules, `--check-name`, `--auto-name`, `--rm`, a lost conversation `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d07/repo
d7 ccsession "$(printf 'a\tb')"; echo "exit=$?"
d7 ccsession "   "; echo "exit=$?"
d7 ccsession --check-name "my work"; echo "exit=$?"
d7 ccsession --check-name "$(printf 'a\tb')"; echo "exit=$?"
d7 ccsession --auto-name "fix the login bug"
d7 ccsession --rm "my work-2"; echo "exit=$?"
d7 ccsession --rm "my work-2"; echo "exit=$?"
d7 ccsession --rm; echo "exit=$?"
rm /tmp/d07/home/.claude/projects/-tmp-d07-repo/bbbbbbbb-0000-4000-8000-000000000002.jsonl
d7 ccsession --name "-dash name"; echo "exit=$?"
d7 ccsession --ask </dev/null; echo "exit=$?"
```

**Expected result:**

- `ccsession: invalid label (no tabs, newlines or other control characters)`, `exit=2`; then `ccsession: empty label`, `exit=2` (source: `ccsession:371,376`).
- `--check-name "my work"`: no output, `exit=0`; with the tab: no output, `exit=1`.
- `--auto-name` prints one line: `repo-fix-the-login-bug-<MMDD>-<HHMMSS>-<4 hex>`: the folder name, up to four words of the task text, and a stamp. It never reuses a saved name.
- `Removed label 'my work-2' from this workspace.`, `exit=0`; then `No label 'my work-2' in this workspace.`, `exit=1`; then `Usage: ccsession --rm <topic>`, `exit=2` (source: the `--rm` case of the main dispatch, `ccsession` line 2380). `--rm` deletes the name only; the stand-in transcript `eeeeeeee-...jsonl` is still there.
- With the conversation gone: `[ccsession] Session bbbbbbbb for '-dash name' has no saved conversation; starting a new one`, then `[ccsession] Starting new session labeled '-dash name'`, args ending `[--name] [-dash name]`, `ORIGIN=human` in your terminal (a run with no terminal prints `ORIGIN=agent`, Step 10), `exit=0`. ccsession drops the stale name rather than resume an id Claude Code no longer has (source: the launch section, line 2538).
- `--ask </dev/null`: no output, `exit=1`: no terminal, so nothing is asked (source: `ask_session_name`, which returns 1 unless standard input and standard error are terminals).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: The session-name question, `--ask`, by hand `[LOCAL-WRITE]`

**Do:** run each line on its own, at the terminal, and act as noted:

```bash
d7 ccsession --ask; echo "exit=$?"                                   # type: picked one, then Enter
d7 ccsession --ask; echo "exit=$?"                                   # press Enter
d7 ccsession --ask; echo "exit=$?"                                   # type: *  then Enter; then press Enter
D7_EXTRA=CCSESSION_ASK_TIMEOUT=3 d7 ccsession --ask; echo "exit=$?"  # type nothing for 3 seconds
d7 ccsession --ask; echo "exit=$?"                                   # press Ctrl+C
d7 ccsession --ask; echo "exit=$?"                                   # press Ctrl+D
d7 ccsession --ask; echo "exit=$?"                                   # paste two lines at once (paste, do not type)
```

**Expected result:** every question starts with this list on the terminal:

```text

Saved sessions in /tmp/d07/repo (type a name to resume it):
  my work                 started <date> <hh:mm>  last <hh:mm>  (0m)  aaaaaaaa
Sessions whose worktree was removed (they continue here):
  wt3 task                started <date> <hh:mm>  last <hh:mm>  (0m)  dddddddd  (was /tmp/d07/repo-wt3)
1 more session in other worktrees of this repo: type * to list them
Sessions from other repos and folders: ccsession --list

Session name (Enter = untagged, Ctrl+C = plain shell; gives up after 30s):
```

(`-dash name` is not listed: Step 8 dropped its name and the stand-in does not save a new one. `my work-2` was removed with `--rm`.)

1. `picked one` printed on its own line after what you typed, then `exit=0`: only the chosen name goes to standard output.
2. An empty line, `exit=0`: Enter is an empty answer, meaning no name.
3. `*` prints `Saved sessions in every worktree of this repo (type a name to resume it):` with `my work`, `wt2 task` and `wt3 task`, then asks again; Enter gives an empty line and `exit=0`.
4. The question shows `gives up after 3s` and, after 3 seconds, an empty line and `exit=1`.
5. `^C`, then `exit=130`.
6. An empty line, then `exit=1`: end of input.
7. The two pasted lines come back as typed (`line one`, then `line two` with no final newline) followed directly by `exit=3`: text that cannot be a name is printed as typed and not saved. The terminal also shows what you pasted, so the two lines appear twice before `exit=3`.

(source: `ask_session_name`, `ccsession` line 2134 to the end of the function, exit codes in the help text; the writer drove all seven through a pseudo-terminal at the tag. Keys pressed before the question appears, or input piped in, give `exit=1`: "keys already waiting" or "no terminal".)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: Who chose a launch's name: the origin rule `[LOCAL-WRITE]`

**Do:** (your terminal; the first line has no terminal on standard input, the second has one, the third pretends to run inside Claude Code)

```bash
cd /tmp/d07/repo
d7 ccsession o-notty </dev/null
d7 ccsession o-tty
D7_EXTRA=CLAUDECODE=1 d7 ccsession o-cc
```

**Expected result:** each prints `[ccsession] Starting new session labeled '<name>'`, an args line, and a last line:

- `FAKE-CLAUDE CLAUDE_TOPIC=o-notty TITLE_OFF= ORIGIN=agent`
- `FAKE-CLAUDE CLAUDE_TOPIC=o-tty TITLE_OFF= ORIGIN=human`
- `FAKE-CLAUDE CLAUDE_TOPIC=o-cc TITLE_OFF= ORIGIN=agent`

The rule: inside Claude Code (`CLAUDECODE` set) the launch is an agent's; otherwise a person at a terminal (standard input and output both terminals) is `human`; any other launch is `agent` (source: the origin rule just above the launch section, `ccsession` lines 2471-2486; writer's run through a pseudo-terminal at the tag). `ccsession-orca` can hand over its own value; that path is not covered here.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: The naming hook writes the markers `[LOCAL-WRITE]`

**Do:** (the hook is the script Claude Code runs at session start, prompt and end; here it gets a hand-made JSON payload)

```bash
H=/tmp/d07/home/.claude/skills/ccsession-tag/hooks/session-name.sh
P=/tmp/d07/home/.claude/projects/-tmp-d07-repo
L=/tmp/d07/home/.claude/projects/github.com-example-d07-repo/topics
hook() {  # [VAR=value ...]: run the naming hook, the JSON payload comes on standard input
  env -i HOME=/tmp/d07/home PATH=/usr/bin:/bin LANG=C.UTF-8 CCSESSION_MODELS_REFRESH=0 "$@" bash "$H"
}
for id in abababab-0000-4000-8000-000000000020 cdcdcdcd-0000-4000-8000-000000000021; do
  printf '{"cwd":"/tmp/d07/repo","gitBranch":"main"}\n' > "$P/$id.jsonl"
done
# an agent's new session: SessionStart with source "startup", launched with an agent origin
printf '{"hook_event_name":"SessionStart","source":"startup","session_id":"abababab-0000-4000-8000-000000000020","cwd":"/tmp/d07/repo"}' |
  hook CLAUDE_TOPIC=d07-job-0201-090000-abcd CCSESSION_ORIGIN=agent; echo "hook exit=$?"
# a person's /rename: UserPromptSubmit carrying a new session_title
printf '{"hook_event_name":"UserPromptSubmit","session_id":"cdcdcdcd-0000-4000-8000-000000000021","cwd":"/tmp/d07/repo","session_title":"renamed by me"}' |
  hook; echo "hook exit=$?"
ls "$L" | grep -e abcd -e renamed
for id in abababab-0000-4000-8000-000000000020 cdcdcdcd-0000-4000-8000-000000000021; do printf '%s: ' "${id%%-*}"; cat "$L/.origin/$id"; done
```

**Expected result:**

```text
hook exit=0
hook exit=0
d07-job-0201-090000-abcd.txt
renamed by me.txt
abababab: agent
cdcdcdcd: human
```

A new session started with an agent origin is marked `agent`; a name that is new for a session at a prompt or at its end is a person's `/rename` and is marked `human`. A resume, or a name the session already has, writes no marker. The hook always exits 0 (source: `hooks/session-name.sh:1-20,211-231`; `sync_name_locked` marker rules, `ccsession:592-613`; writer's run against the tag).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12: Seed agent-named sessions and `--classify` `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d07/repo
mk /tmp/d07/repo ffffffff-0000-4000-8000-000000000006 "d07-job-0101-120000-aaaa" 45
mk /tmp/d07/repo 99999999-0000-4000-8000-000000000007 "d07-job-0102-120000-bbbb" 1
mk /tmp/d07/repo 88888888-0000-4000-8000-000000000008 "d07-job-0103-120000-cccc" 45
mk /tmp/d07/repo 77777777-0000-4000-8000-000000000009 "d07-job-0104-120000-dddd" 45
# a name whose conversation is gone: a name file with no transcript, 5 days old
N=/tmp/d07/home/.claude/projects/github.com-example-d07-repo/topics/d07-gone.txt
printf '66666666-0000-4000-8000-000000000010\n' > "$N" && touch -d "5 days ago" "$N"
d7 ccsession --classify; echo "exit=$?"
```

**Expected result:** the four `mk` lines print the four names, then:

```text
Would mark agent: 4 session names
Auto-named sessions: 4. Left unmarked (a name a person gave, or not an auto-name): 4. Already marked: 2.
  d07-job-0104-120000-dddd  (github.com-example-d07-repo)
  d07-job-0103-120000-cccc  (github.com-example-d07-repo)
  d07-job-0102-120000-bbbb  (github.com-example-d07-repo)
  d07-job-0101-120000-aaaa  (github.com-example-d07-repo)
Dry run: nothing was written. Run with --apply to write the markers.
exit=0
```

Only names that end in the `--auto-name` stamp (`-MMDD-HHMMSS-xxxx`) are marked; "my work", "wt2 task", "wt3 task" and `d07-gone` are left unmarked (4); the two sessions of Step 11 already have markers (2). Nothing is written without `--apply` (source: `session_keep.py:60,274-330`; writer's run against the tag).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13: Hidden agent sessions, `--agents` and `--mark` `[LOCAL-WRITE]`

**Do:**

```bash
d7 ccsession --classify --apply; echo "exit=$?"
d7 ccsession --here
d7 ccsession --here --agents
(cd /tmp && d7 ccsession --list)
d7 ccsession --mark "d07-job-0103-120000-cccc" human; echo "exit=$?"
d7 ccsession --mark "d07-job-0103-120000-cccc" robot; echo "exit=$?"
d7 ccsession --mark "no such name" agent; echo "exit=$?"
d7 ccsession --here | tail -n 4
```

**Expected result:**

- `--classify --apply`: `Marked agent: 4 session names` and the same four rows, `exit=0`.
- `--here` now lists only `d07-gone  (transcript missing)  66666666`, `my work`, `renamed by me` and, under the removed-worktree line, `wt3 task`, then `1 more session in other worktrees of this repo: ccsession --here --all`, then `5 agent sessions hidden: ccsession --here --agents` and `3 agent sessions are older than 30 days: ccsession --prune shows what would be removed`. The five hidden are the four marked in this step and the hook session of Step 11.
- `--here --agents` additionally lists `d07-job-0101-120000-aaaa`, `-0102-`, `-0103-`, `-0104-` (with `last <date 45 days ago>` for three of them and yesterday for `-0102-`) and `d07-job-0201-090000-abcd`, and prints no `hidden` line, only the prune hint.
- `--list` (from `/tmp`) prints the same rows as `--here` for the whole workspace, plus `wt2 task` and `wt3 task`, and ends with `5 agent sessions hidden: ccsession --list --agents` and the prune hint.
- `Marked 'd07-job-0103-120000-cccc' as human.`, `exit=0`; `Usage: ccsession --mark <name> <agent|human>`, `exit=2`; `No label 'no such name' in this workspace.`, `exit=1`.
- The last command now ends with `4 agent sessions hidden: ccsession --here --agents` and `2 agent sessions are older than 30 days: ccsession --prune shows what would be removed`: the session marked `human` is listed again and no longer counted as prunable.

(source: the `--list | --here` case (`ccsession` line 2352) and `list_sessions` (line 1940) with its hidden-agents line at line 2104, `agent_prune_hint` (line 2123), `mark_session` (lines 463-492); `session_keep.py:103-118`; writer's run against the tag.)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14: `--prune` as a dry run, and its refusals `[LOCAL-WRITE]`

**Do:**

```bash
d7 ccsession --prune; echo "exit=$?"
d7 ccsession --prune --apply </dev/null; echo "exit=$?"
d7 ccsession --prune --days 29; echo "exit=$?"
D7_EXTRA=CCSESSION_AGENT_KEEP_DAYS=abc d7 ccsession --prune; echo "exit=$?"
ls /tmp/d07/home/.claude/projects/-tmp-d07-repo/
```

**Expected result:**

```text
Agent sessions that have not changed in more than 30 days (Claude Code keeps sessions 90 days here):
  d07-job-0104-120000-dddd  last change <date 45 days ago>  45 days old  43 B
  d07-job-0101-120000-aaaa  last change <date 45 days ago>  45 days old  43 B
Would delete 2 agent sessions (86 B).
Would remove 1 stale entry whose conversation is gone (1 names, 0 markers, 0 tab records).
  name: d07-gone  (list github.com-example-d07-repo)
LOWERS THE LIMIT: Claude Code keeps sessions 90 days here; this removes 2 agent sessions that are between 30 and 90 days old (86 bytes).
Dry run: nothing was deleted. Run with --apply to delete.
exit=0
```

- Only the two agent sessions older than 30 days are candidates. Not candidates: `-0102-` (changed yesterday), `-0103-` (marked `human` in Step 13) and `d07-job-0201-...` (new). `d07-gone` is a name whose conversation is gone and which is more than 2 days old, so it is a stale entry. `LOWERS THE LIMIT` says ccsession would delete sessions Claude Code itself would still keep (it keeps 90 days here).
- `--apply </dev/null`: the same text without the `Dry run` line, then on standard error `ccsession: --apply asks for a typed confirmation and standard input is not a terminal, so nothing was deleted. Run it in a terminal, or add --yes to delete without being asked.`, `exit=2`.
- `--days 29`, and a bad `CCSESSION_AGENT_KEEP_DAYS` (even with a valid `--days`): `ccsession: --days and CCSESSION_AGENT_KEEP_DAYS must be a whole number of at least 30 (an agent session is never kept shorter); nothing was deleted.`, `exit=2` each time.
- `ls` shows eight transcripts: `77777777-...`, `88888888-...`, `99999999-...`, `aaaaaaaa-...`, `abababab-...`, `cdcdcdcd-...`, `eeeeeeee-...`, `ffffffff-...` (all `.jsonl`): nothing was deleted.

(source: `session_keep.py:598-737,962-1044,1050-1068,1092-1100`; `retention.py:63`; writer's run against the tag.) The sizes `43 B` and `86 B` are the byte sizes of the stand-in transcripts written by `mk` for the scratch folder `/tmp/d07/repo` (`{"cwd":"/tmp/d07/repo","gitBranch":"main"}` and a newline is 43 bytes). If you keep the folder names of this guide you see exactly these numbers; the writer ran the same steps in a scratch folder with a longer path and got `59 B` and `118 B` for the same structure and text.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15: `--prune --apply` with a typed confirmation, and `--yes` `[LOCAL-WRITE]`

**Do:** (at your terminal; the throwaway HOME only)

```bash
d7 ccsession --prune --apply; echo "exit=$?"     # at the prompt type: 2  then Enter
d7 ccsession --prune --apply; echo "exit=$?"     # at the prompt press Ctrl+C
d7 ccsession --prune --apply; echo "exit=$?"     # at the prompt type: 3  then Enter
ls /tmp/d07/home/.claude/projects/-tmp-d07-repo/
ls /tmp/d07/home/.claude/projects/github.com-example-d07-repo/topics/
d7 ccsession --prune
mk /tmp/d07/repo 55555555-0000-4000-8000-000000000030 "d07-job-0301-120000-eeee" 50
d7 ccsession --classify --apply | head -n 1
d7 ccsession --prune --apply --yes </dev/null; echo "exit=$?"
```

**Expected result:** each `--prune --apply` first prints the plan (as in Step 14, without the `Dry run` line), then:

- With `2`: `This will delete 3 things: 2 agent sessions (86 B) and 1 stale entry.`, `Type 3 to delete them, anything else cancels: 2`, `Cancelled: nothing was deleted.`, `exit=1`. Eight transcripts are still there.
- With Ctrl+C: the same two first lines, then `Cancelled: nothing was deleted.`, `exit=1`.
- With `3`: `Deleted 2 agent sessions (86 B) and 1 stale entry.`, `exit=0`.
- `ls` of the transcripts shows six: `88888888-...`, `99999999-...`, `aaaaaaaa-...`, `abababab-...`, `cdcdcdcd-...`, `eeeeeeee-...`. The topics folder shows `d07-job-0102-120000-bbbb.txt`, `d07-job-0103-120000-cccc.txt`, `d07-job-0201-090000-abcd.txt`, `my work.txt`, `renamed by me.txt`, `wt2 task.txt` and `wt3 task.txt`: the `human` session, the recent agent session and every person's session survive; `d07-gone.txt` and the two `-0101-`, `-0104-` names are gone with their markers.
- The next `--prune` reports `none`, `Would delete 0 agent sessions (0 B).` and no stale entry.
- The `mk` line prints `d07-job-0301-120000-eeee`, `--classify --apply | head -n 1` prints `Marked agent: 1 session name`, and `--prune --apply --yes </dev/null` prints the plan with `d07-job-0301-120000-eeee  last change <date 50 days ago>  50 days old  43 B`, `Would delete 1 agent session (43 B).`, then `Deleted 1 agent session (43 B) and 0 stale entries.`, `exit=0`: `--yes` deletes without being asked, and works without a terminal.

(source: `session_keep.py:1050-1089,1196-1219`; writer's run against the tag, the typed answers through a pseudo-terminal.) Never put `--yes` in a script you point at your real HOME.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Not covered (and why)

- **A real Claude Code session saved under its name** (Tier C of the v5.0.0 guide): needs a Claude login that works inside a throwaway HOME, and model tokens. Not written, not run. The hook that saves the name is run by hand in Step 11.
- **Tier policy, model data and the gateway shim** (`--tier`, `--model`, `--models-status`, `--refresh-models`, the shim): the operator guides for ccsession.
- **`ccsession-orca`, Orca tab titles and `--orca-tab-*`**: need Orca; UNVERIFIED at the tag. New in 6.4.0 and equally UNVERIFIED (not run: needs Orca): `orca_tab_prune` (`ccsession` line 744), which forgets Orca tab files whose conversation no longer exists. From the code: it runs at most once in 10 minutes (the time of the dot-named `.pruned` file in the Orca tabs folder), never judges a tab file younger than 10 minutes or the session's own, and does nothing when there is no projects folder or the listing of saved conversations fails (`cannot tell` is never read as `every conversation is gone`). An operator who runs `ccsession-orca` can check it by listing the Orca tab folder before and after (operator scope; no step here).
- **The fourth model tier (Muse Ember 1.1, workspace slot `T4Model04`, model data version 2026-12-10.1)**: operator scope (the Coder workspace env file must hold the slot, or tier launches stop naming it); see the operator guides for ccsession and `CHANGELOG.md` (the ccsession entry for issue 523). Not run here.
- **`--sync-name`, `--migrate-names`, `--key`** beyond their use in Step 5: internal helpers of the hooks and the installer.

## Edge cases (optional but recommended)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[LOCAL-WRITE]` `d7 ccsession --name; echo "exit=$?"` | `ccsession: --name requires a value`, `exit=2` (UNVERIFIED: not run by the writer) | `ccsession`, the `--name` parser | ☐ |
| `[LOCAL-WRITE]` `d7 ccsession --mark "my work" agent` then `d7 ccsession --here` | `Marked 'my work' as agent.`; the session is hidden and counted in the `agent sessions hidden` line (UNVERIFIED: not run) | `ccsession:463-492` | ☐ |
| `[LOCAL-WRITE]` `D7_EXTRA=CCSESSION_PERMISSIONS=bogus d7 ccsession --help; echo "exit=$?"` | `ccsession: CCSESSION_PERMISSIONS must be 'default' or unset (got 'bogus')`, `exit=2` on every call, `--help` included (UNVERIFIED: not run) | `ccsession:159-165` | ☐ |
| `[LOCAL-WRITE]` `D7_EXTRA=CCSESSION_AGENT_KEEP_DAYS=45 d7 ccsession --prune` after re-seeding a 40-day-old agent session | The 40-day session is not a candidate: the header says `more than 45 days` (UNVERIFIED: not run) | `session_keep.py:1092-1100` | ☐ |

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d07 /tmp/d07-a.*
```

Everything this guide created is under `/tmp/d07` and `/tmp/d07-a.*` (a name only this guide uses). Nothing was written to your real HOME, and no shim or other process was started.

## Overall result

☐ **PASS**: capability works as documented for `6.4.0` (tag `v6.4.0`)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 f06c16c616e3ad767b18319465cbd1cb9be7d78c (version 6.4.0)`
