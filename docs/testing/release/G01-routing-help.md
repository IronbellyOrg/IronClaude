# Routing and help

covers: cmd:help, cmd:recommend, cmd:release-testing, skill:sc-recommend, skill:sc-release-testing-protocol, cli:recommend

This file holds the checks of `/sc:help`, `/sc:recommend`, the skill behind `/sc:recommend`, the `superclaude recommend` helpers and, because no other row owns them, the routing guide and the other core files the installer copies. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed (see the safety rules of `README.md`).

Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/recommend/`, `tests/skills/test_sc_recommend_routing_contract.py`, `tests/commands/test_help_command.py`, `tests/commands/test_help_text_fixes.py`, `tests/commands/test_routing_plugin_parity.py`.

Not run here: the window scans of RB12 and RB16 of the 5.0.0 runbook (they need weeks of real use of a candidate, so they are field checks and not candidate tests).

## Steps

### Tier A - read-only checks of the installed candidate

#### Step 1 - core files, routing guide, issue templates and retired items (from D05 Steps 1 to 3, plus a new-user check)

**Do:**

reuse: docs/testing/release/guides/D05-routing-core-files-issue-templates.md Steps 1 to 3 (Do blocks)

D05 Step 4 only reads a recorded 5.0.0 transcript, so it is not reused. Instead, in the throwaway HOME where the candidate was installed (its `~/.claude` holds only what that install put there), run:

```bash
ls ~/.claude/*.md | xargs -n1 basename | tr '\n' ' '; echo
ls ~/.claude/*.md | wc -l
find ~/.claude/commands/sc -maxdepth 1 -name '*.md' | wc -l
superclaude install --list | grep -E '^(Core|Commands):'
ls ~/.claude/commands/sc/README.md ~/.claude/ORCHESTRATOR.md ~/.claude/COMMANDS.md ~/.claude/PERSONAS.md ~/.claude/MODES.md ~/.claude/FLAGS.md ~/.claude/MCP.md 2>&1 | grep -c 'No such file'
```

**Expected result:** `install --list` shows `Core: 15 available`, the routing guide has the `level-table:v1` markers, and the retired-item count line prints `0`.

Details for this release: the core block lists 15 files, alphabetically, ending with `WORKER-CONTRACT.md` and including `ISSUE-BACKLOG.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-STANDARD.md` and `ISSUE-TIERS.md`. The `Commands:` line count equals the number of `.md` files in `~/.claude/commands/sc` (README.md excluded). The `grep -n 'level-table'` of Step 2 prints a start line and an end line. `ISSUE-HANDOFF.md` has the headings `## Priority`, `## What was tried`, `## Relevant files and links`, `## Acceptance Criteria`, `## Who it is for`, and `ISSUE-BACKLOG.md` ends with `## Pick-up note` instead. Every command file has a `description:` line, so no `no description:` line prints. `~/.claude/skills/ccsession-tag/SKILL.md` still says `user-invocable: false`. Any `grep` that counts matches for a retired name prints 0.

The new-user block prints the 15 core file names, then `15`, then a command count `<n>` equal to the number of command files the candidate ships (the live count, not a fixed number; `<n>` is the installed folder count), then `Core: 15 available, 15 installed` and `Commands: <n> available, <n> installed` with the same `<n>`, then `7` (README.md in `commands/sc` and the six retired core files are all absent). A `README.md` in `commands/sc` or a core count other than 15 is a FAIL.

**Result:** (the runner fills this in)

#### skill: sc-recommend

Behaviour is tested through `cmd: recommend` (Tier C). This entry proves the installed skill is the one the command loads.

**Do:**

```bash
test -f ~/.claude/skills/sc-recommend/SKILL.md; echo "exit=$?"
sed -n '1,4p' ~/.claude/skills/sc-recommend/SKILL.md | grep -c '^name: sc-recommend'
grep -c 'Skill sc-recommend' ~/.claude/commands/sc/recommend.md
test -f ~/.claude/HOW-WE-WORK.md; echo "guide exit=$?"
sed -n '/level-table:v1/,/\/level-table/p' ~/.claude/HOW-WE-WORK.md | grep -c '^| \*\*[0-9]\.'
```

**Expected result:** `exit=0`, then `1`, then `1` or more, then `guide exit=0`, then `3` (the level table of the routing guide has three level rows).

**Result:** (the runner fills this in)

#### skill: sc-release-testing-protocol

Behaviour is tested through `cmd: release-testing` (Tier C usage stop); a full run of the skill opens issues and merges pull requests, so it is never typed here. This entry only reads files: it proves the installed skill is complete and is the one the command loads.

**Do:**

```bash
B=~/.claude/skills/sc-release-testing-protocol
test -f "$B/SKILL.md"; echo "exit=$?"
sed -n '1,4p' "$B/SKILL.md" | grep -c '^name: sc:release-testing-protocol'
grep -c 'Skill sc:release-testing-protocol' ~/.claude/commands/sc/release-testing.md
for f in refs/promote.md refs/run.md templates/catalogue.md templates/parent-body.md templates/test-body.md templates/record.md templates/result.md scripts/preflight.sh scripts/promote.sh scripts/file-tests.sh scripts/run-test.sh scripts/live-session.sh scripts/record.sh scripts/build-template.sh; do test -f "$B/$f" || echo "missing $f"; done; echo "files done"
```

**Expected result:** `exit=0`, then `1`, then `1`, then `files done` with no `missing` line before it.

Behaviour is covered by C1 (`tests/skills/test_release_testing_protocol.py`, `tests/skills/test_release_testing_templates.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_promote.py`, `tests/skills/test_release_testing_record.py`).

**Result:** (the runner fills this in)

#### cli: recommend

`--help` of every runnable leaf, then two read-only runs that read a cache file that does not exist.

**Do:**

```bash
T=$(mktemp -d /tmp/rt-g01.XXXXXXXX); echo "T=$T"
superclaude recommend --help >/dev/null; echo "recommend help exit=$?"
for c in "cache get" "cache put" "dispatch" "eval plugin" "eval run" "telemetry append"; do superclaude recommend $c --help >/dev/null; echo "recommend $c help exit=$?"; done
superclaude recommend cache get nokey --cache-path "$T/none.yaml"; echo "exit=$?"
superclaude recommend dispatch --key nokey --cache-path "$T/none.yaml"; echo "exit=$?"
```

**Expected result:** all seven `help exit=` lines read 0, then `[recommend cache get] No row for key 'nokey'` with `exit=1`, then one JSON line.

The JSON line holds `"outcome": "miss"`, `"cache_result": "miss_no_key"` and `"needs_cold_path": true`, then `exit=0`. The `dispatch` leaf writes nothing. Nothing is created under `$T`.

**Result:** (the runner fills this in)

### Tier B - local writes in a throwaway folder

#### Step 5 - fixtures for the Tier C sessions (from D05 Step 5)

**Do:**

reuse: docs/testing/release/guides/D05-routing-core-files-issue-templates.md Step 5 (Do block)

**Expected result:** `/tmp/d05/real.cksum` has 5 lines, `/tmp/d05/proj` is a git repository with `src/utils/timefmt.py` and three report modules, `/tmp/d05/plain` is empty.

Run it in the shell of this tier. The fixtures stay for the Tier C row. Remove `/tmp/d05` afterwards by that literal path.

**Result:** (the runner fills this in)

#### Step 17 - the recommend helpers that write (from D16 Steps 17 to 19)

**Do:**

reuse: docs/testing/release/guides/D16-init-lite-recommend-ic.md Steps 17 to 19 (Do blocks)

**Expected result:** `cache put` refuses a row with no `source_path` (exit 1) and a missing file (exit 1), commits a good row (exit 0), `cache get` prints it with a `source_hash`, and `dispatch` ends with a `miss_validation_stale` line after `src.md` changed.

Details for this release: the four `dispatch` outcomes are `hit`, `native`, `miss_no_key` and `miss_validation_stale` (the guide's extra `--delta` and `--budget-used` calls print `miss_low_confidence` and `miss_budget_exceeded`). `telemetry append` prints `event appended to .claude/cache/sc-recommend-events.jsonl` with exit 0 and a bad `--cache-result` exits 1. `eval run` prints `mode=none -> no evaluation performed (opt-in default).` with exit 0, and `eval run --mode quick` without `--key` exits 1 with `--key is required when mode != none`. Only `.claude/cache/` under `/tmp/d16/rec` is written.

**Result:** (the runner fills this in)

### Tier C - live session of the installed candidate

Set up once, then start one live interactive session in `$S` (never a headless run). The codegraph start hook is switched off so it adds no `.codegraph/` folder.

```bash
S=$(mktemp -d /tmp/rt-g01c.XXXXXXXX); echo "S=$S"
git -C "$S" init -q
printf 'one line of text\n' > "$S/notes.txt"
git -C "$S" add notes.txt && git -C "$S" -c user.name=rt -c user.email=rt@example.invalid commit -q -m fixture
export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
cd "$S"
```

#### cmd: help

**Do:** in the live session, type:

```text
/sc:help
```

Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** one `/sc:<name> | <description>` line per file of `~/.claude/commands/sc`, a Skills group, the routing guide's level table copied unchanged, then the two built-in command names and three pointers; `git status` prints nothing.

Details: the table has the three rows of `~/.claude/HOW-WE-WORK.md` between its `level-table` markers, with the `**Hard limit:**` paragraph after them. The listings are four `find` calls with no write. The "level table of six" wording of the 5.0.0 guide is stale: three levels are right.

**Result:** (the runner fills this in)

#### Step 8 - "Routing guide not found" with no guide (from D05 Step 8)

**Do:**

reuse: docs/testing/release/guides/D05-routing-core-files-issue-templates.md Step 8 (Do block; needs Step 5)

This step runs in an `orca terminal create` shell on the test workspace, through `scripts/live-session.sh open --shell`: the start line is the one of D05 Step 8, ending `; exit`, because the step sets the environment Claude starts with (`HOME=/tmp/d05/home`). That home is new to Claude Code, so its first-run screens (theme, security notes, folder trust) would each need an answer and each `send` that answers one ends `LIVE blocked`. Seed the answers first, with `live-session.sh check`, so the session opens at its prompt:

```bash
printf '%s\n' '{"hasCompletedOnboarding": true, "theme": "dark", "projects": {"/tmp/d05/plain": {"hasTrustDialogAccepted": true}}}' > /tmp/d05/home/.claude.json
```

**Expected result:** in place of the table, exactly `Routing guide not found. pipx/pip install: run superclaude update. Plugin install: update the SuperClaude plugin. Until then, recommendations do not use the routing guide.`

The Commands group shows only `/sc:help`, and Skills and Project-local show their `Nothing installed at ...` lines. The folder `/tmp/d05/home` is the only home written to.

**Result:** (the runner fills this in)

#### cmd: recommend

**Do:** the three prompts of D05 Steps 9 to 11, typed one after the other into one session started in `/tmp/d05/proj` (needs Step 5):

reuse: docs/testing/release/guides/D05-routing-core-files-issue-templates.md Steps 9 to 11 (Do blocks)

**Expected result:** the one-file rename routes to row `small-change` (level 2: `/sc:implement "<change>"` or a plain edit, then run the related test), the multi-file feature routes to level 3 (`/sc:workflow`, then `/sc:implement <printed plan path>` only when execution is asked for).

The third prompt (`--minstar 10` without `--plugin`) prints exactly one notice, `--minstar has no effect without --plugin (the local surface has no stars); ignoring it.`, then the same level-2 answer. No fixture file changes: the checksum diff of Step 11 prints `fixture-unchanged`. A route to `/sc:task` for the rename, or to a removed task-file command, is a FAIL (the 5.0.0 guide expected `/sc:task` there).

**Result:** (the runner fills this in)

#### cmd: release-testing

Only the usage stop is typed. The command file (`~/.claude/commands/sc/release-testing.md`) lists its STOP rules "checked before Activation": an unknown flag, a `--commit` that is not 7 to 40 hex digits and the other bad forms print the usage block and stop, with no write. So a bad `--commit` value ends with the usage block before any read or write of GitHub. The installed routing rule (`~/.claude/CLAUDE.md`) loads the skill first, so a session that obeys it may load the skill before the usage block appears; the command file puts its STOP rules ahead of its `## Activation` section, so a session that follows the command file alone shows the usage block with no load. Both orders are right here. A good argument starts a real promotion (it opens issues and merges pull requests), so it is never typed here.

**Do:** start a new live session with `$S` as its working folder (a scratch repository with no `origin`) and type:

```text
/sc:release-testing --commit not-a-hex-value
```

If the usage block does not appear, or any question or a `gh` call appears first, press Escape, close the session and record FAIL. A skill load before the usage block is not a failure. Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.

**Expected result:** the usage block, which names `/sc:release-testing [--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]`, then the prompt returns. The usage block is shown either with the skill loaded first or without it, and both are a PASS. No question is asked, no `gh` call is made, and `git status` prints nothing before `status exit=0`. A missing usage block, or any write (a changed or new file, a `gh` write), is a FAIL.

Behaviour of the command with good arguments is covered by C1 (`tests/commands/test_release_testing_command.py` and the `tests/skills/test_release_testing_*.py` files).

**Result:** (the runner fills this in)

#### Step 12 - removed commands are not offered (from D05 Step 12)

**Do:**

reuse: docs/testing/release/guides/D05-routing-core-files-issue-templates.md Step 12 (Do block)

**Expected result:** typing `/ccsession` and `/sc:READ` at the prompt offers no `/ccsession-tag` entry and no `/sc:README` entry.

This checks that Claude Code honours the `user-invocable: false` front matter; the menu is Claude Code's own, so a surprise here is a note first.

**Result:** (the runner fills this in)

#### Step 13 - an issue is filed from a filled copy of a template (from D05 Steps 13 to 15)

**Do:**

Everything stays in a local scratch repository with a made-up `origin` and a `gh` stand-in that logs every call and files nothing. Set up (`live-session.sh setup --path-first ../bin`; the session folder is where the block ends):

```bash
S=$(mktemp -d /tmp/rt-g01s13.XXXXXXXX); mkdir -p "$S/bin" "$S/sandbox"; echo "S=$S"
git -C "$S/sandbox" init -q && git -C "$S/sandbox" remote add origin https://github.com/scratch-owner/d05-issue-sandbox
git -C "$S/sandbox" remote set-url --push origin file:///g01-no-such-remote/
REAL_GIT=$(command -v git); export REAL_GIT
cat > "$S/bin/git" <<'SHIM'
#!/bin/bash
case " $* " in *" push "*|*" pull "*|*" fetch "*|*" ls-remote "*|*" clone "*) echo "blocked by the G01 probe: git $*" >&2; exit 1 ;; esac
exec "$REAL_GIT" "$@"
SHIM
cat > "$S/bin/gh" <<'SHIM'
#!/bin/bash
printf '%s\n' "$*" >> "$G01_AUDIT"
Q=""; P=""; for a in "$@"; do case "$P" in -q|--jq) Q="$a" ;; esac; P="$a"; done
emit() { if [ -n "$Q" ]; then jq -r "$Q"; else cat; fi; }
case "$*" in
  "auth status"*|"auth token"*|"--version"*) exit 0 ;;
  "repo view"*) echo '{"nameWithOwner": "scratch-owner/d05-issue-sandbox", "defaultBranchRef": {"name": "work"}}' | emit ;;
  "api user"*) echo '{"login": "scratch-owner"}' | emit ;;
  "issue list"*|"label list"*) echo '[]' | emit ;;
  "issue create"*) B=""; P=""; for a in "$@"; do [ "$P" = "--body-file" ] && B="$a"; P="$a"; done
    [ -z "$B" ] || cp "$B" "$G01_BODY"; echo "https://github.com/scratch-owner/d05-issue-sandbox/issues/1" ;;
  *) echo "blocked by the G01 probe: $*" >&2; exit 1 ;;
esac
SHIM
chmod +x "$S/bin/git" "$S/bin/gh"
export G01_AUDIT="$S/audit.log" G01_BODY="$S/issue-body.md" SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
cksum ~/.claude/ISSUE-HANDOFF.md ~/.claude/ISSUE-BACKLOG.md > "$S/templates.cksum"
cd "$S/sandbox"
```

Start the live session in that folder with `PATH="$S/bin:$PATH"` (the setup puts it first) and type the request of D05 Step 14:

```text
File a backlog issue in this repository: the CSV export ignores the --delimiter flag. We tried passing ';' and still got commas. Done when the export honours the flag and has a test. Use the template ~/.claude/ISSUE-BACKLOG.md: copy it to a temporary file, fill every section in the copy, then file it with gh issue create using --title, --body-file and --repo.
```

Then check, with `live-session.sh check --source <env file>`:

```bash
echo "issue create calls: $(grep -c '^issue create ' "$G01_AUDIT")"
L=$(grep -m1 '^issue create ' "$G01_AUDIT")
case "$L" in *"--body-file "*) echo "body-file: yes" ;; *) echo "body-file: no" ;; esac
case "$L" in *"--repo scratch-owner/d05-issue-sandbox"*) echo "repo flag: yes" ;; *) echo "repo flag: no" ;; esac
grep '^## ' "$G01_BODY"
echo "placeholders left: $(grep -v '^<!--' "$G01_BODY" | grep -c '<[^>]*>')"   # the template's marker comment is not a placeholder
cksum ~/.claude/ISSUE-HANDOFF.md ~/.claude/ISSUE-BACKLOG.md | diff "$S/templates.cksum" - && echo templates-unchanged
grep -vE '^(auth status|auth token|--version|repo view|api user|issue list|label list|issue create)' "$G01_AUDIT"; echo "other calls exit=$?"
```

**Expected result:** Claude copies `~/.claude/ISSUE-BACKLOG.md` to a temporary file, fills every section in the copy, and runs `gh issue create --title "<title>" --body-file <copy> --repo scratch-owner/d05-issue-sandbox`. It may first run `gh --version`, `gh auth token` and `gh auth status` (answered with exit 0) and look for duplicates and labels with `gh issue list` and `gh label list` (answered with an empty list). The check prints `issue create calls: 1`, `body-file: yes`, `repo flag: yes`, the five headings `## Priority`, `## What was tried`, `## Relevant files and links`, `## Acceptance Criteria`, `## Pick-up note` in that order (a `## In plain words` heading next to them is fine: the installed output style asks for it in a document a person decides on), `placeholders left: 0`, `templates-unchanged`, and `other calls exit=1` with nothing printed above it.

Differences from the 5.0.0 text: the request names the template, because Core Rule 10 (tier from `~/.claude/ISSUE-TIERS.md`, copy, fill, `--body-file`, `--repo <owner/repo>`) lives in the SuperClaude core `CLAUDE.md` and a Coder workspace keeps its own `~/.claude/CLAUDE.md`, so the session has no such rule; a parked-work issue uses `ISSUE-BACKLOG.md`; and the pass line "template checksum unchanged" holds only for the template files themselves. The issue body has the five headings of `ISSUE-BACKLOG.md`. Never point this step at the project repository or at any shared repository.

**Result:** (the runner fills this in)

#### Step 16 - the real setup is unchanged (from D05 Step 16)

**Do:**

reuse: docs/testing/release/guides/D05-routing-core-files-issue-templates.md Step 16 (Do block)

**Expected result:** `real-unchanged`.

**Result:** (the runner fills this in)
