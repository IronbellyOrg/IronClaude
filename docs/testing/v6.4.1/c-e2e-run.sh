#!/usr/bin/env bash
# Workstream C e2e for /sc:post-release v6.4.1 (package class). Anchored to tag v6.4.1 (commit 34ce1fded).
# Adapted from docs/testing/v6.4.0/c-e2e-run.sh (same scenarios, same safety rules); scenario 5 is new.
#
# Five scenarios, each in its own throwaway HOME under /tmp, started with `env -i` so no variable of the
# real session (CLAUDE_CONFIG_DIR, API keys, ...) reaches a command:
#   1. brand-new user:   pipx install git+https://github.com/IronbellyOrg/IronClaude@v6.4.1
#                        (if that URL cannot be fetched, the same commit from `git archive` is installed and
#                        the run says so)
#   2. upgrade 6.1.0:    a genuine v6.1.0 install (git archive v6.1.0 src, run with this worktree's virtualenv
#                        interpreter), then the documented upgrade to v6.4.1 (6.2.0 and 6.3.0 were never tagged)
#   3. upgrade 5.0.0:    the same from a genuine v5.0.0
#   4. from a clone:     ./update.sh in a git archive of v6.4.1
#   5. upgrade 6.4.0:    a genuine v6.4.0 install, then the documented upgrade to v6.4.1 (v6.4.0 is the newest
#                        earlier tag, so this is the path the patch release is for)
# The real ~/.claude, ~/.local, ~/.codegraph and pipx are only read (before/after listings).
# The script deletes nothing outside the throwaway homes: the throwaway root is left in place and printed as
# ROOT=...; the operator removes it afterwards with a literal path.
#
# Usage:  bash docs/testing/v6.4.1/c-e2e-run.sh   (run from the repository root; tags v6.4.0, v6.1.0 and v5.0.0
#         present; a virtualenv at .venv)
set -u -o pipefail
umask 077
FAILS=""   # steps that did not end as expected; the exit status at the end reads this
WT=$(pwd)
TAG=v6.4.1
WANT_VERSION=6.4.1
ROOT=$(mktemp -d /tmp/ic641-e2e.XXXXXXXX) || { echo "FATAL: mktemp failed" >&2; exit 1; }
[ -n "$ROOT" ] && [ -d "$ROOT" ] || { echo "FATAL: ROOT=[$ROOT] is not a directory" >&2; exit 1; }
echo "ROOT=$ROOT"

SRC_URL="git+https://github.com/IronbellyOrg/IronClaude@$TAG"
VENV_PY="$WT/.venv/bin/python"
[ -x "$VENV_PY" ] || { echo "FATAL: $VENV_PY missing (run: uv venv --python 3.10 && uv pip install -e '.[dev]')" >&2; exit 1; }
git cat-file -e "$TAG^{commit}" || { echo "FATAL: tag $TAG not in this clone" >&2; exit 1; }
# A local copy of the tag: the fallback install source and the clone for scenario 4.
mkdir -p "$ROOT/tag-src"; git archive "$TAG" | tar -x -C "$ROOT/tag-src"

# Pin a private copy of the claude binary: Claude Code's auto-updater replaces the shared one every few
# minutes, and an installer that calls `claude` at that moment exits 1 with "Claude CLI is unavailable".
CLAUDE_SRC=$(readlink -f "$(command -v claude)"); mkdir -p "$ROOT/claude-pin"
for i in 1 2 3 4 5; do
  cp "$CLAUDE_SRC" "$ROOT/claude-pin/claude" 2>/dev/null && chmod +x "$ROOT/claude-pin/claude" \
    && "$ROOT/claude-pin/claude" --version >/dev/null 2>&1 && break
  sleep 3; CLAUDE_SRC=$(readlink -f "$(command -v claude)")
done
CLAUDE_BIN="$ROOT/claude-pin/claude"; echo "pinned claude: $("$CLAUDE_BIN" --version 2>&1)"
NODE_BIN=$(command -v node); UV_BIN=$(command -v uv)
GIT_BIN=$(command -v git); PIPX_BIN=$(command -v pipx); MAKE_BIN=$(command -v make)

mkenv() {  # $1 = scenario dir
  local E=$1; mkdir -p "$E/home" "$E/shims"
  ln -s "$CLAUDE_BIN" "$E/shims/claude"; ln -s "$NODE_BIN" "$E/shims/node"; ln -s "$UV_BIN" "$E/shims/uv"
  ln -s "$GIT_BIN" "$E/shims/git"; ln -s "$PIPX_BIN" "$E/shims/pipx"; ln -s "$MAKE_BIN" "$E/shims/make"
  for s in codegraph orca orca-ide; do printf '#!/bin/sh\nexit 127\n' > "$E/shims/$s"; chmod +x "$E/shims/$s"; done
}
run() {  # $1 = scenario dir, rest = command (printed, run with a clean environment, exit code printed)
  local E=$1; shift
  echo "+ $*"
  env -i HOME="$E/home" PATH="$E/home/.local/bin:$E/shims:/usr/bin:/bin" LANG=C.UTF-8 TERM=dumb \
    PIPX_HOME="$E/home/.local/share/pipx" PIPX_BIN_DIR="$E/home/.local/bin" GIT_TERMINAL_PROMPT=0 "$@"
  local rc=$?; echo "[exit=$rc]"
  # Every step is tracked against an expected exit code (default 0; set EXPECT_RC=<n> before the call for the
  # steps that are meant to end non-zero; set NOTRACK=1 for a step that is retried or is only informational).
  if [ -z "${NOTRACK:-}" ] && [ "$rc" != "${EXPECT_RC:-0}" ]; then FAILS="$FAILS [$* exit=$rc want ${EXPECT_RC:-0}]"; fi
  return $rc
}
real_state() {  # read-only listing of the real home areas this run must not touch
  echo "claude commands/agents/skills: $(ls -l --time-style=+%s "$HOME/.claude/commands/sc" "$HOME/.claude/agents" "$HOME/.claude/skills" 2>/dev/null | sha256sum | cut -c1-16)"
  echo "codegraph versions: $(ls "$HOME/.codegraph/versions" 2>/dev/null | tr '\n' ' ')"
  echo "local bin: $(ls -l --time-style=+%s "$HOME/.local/bin" 2>/dev/null | sha256sum | cut -c1-16)"
  echo "pipx: $(pipx list --short 2>/dev/null | tr '\n' ' ')"
}
real_files() {  # read-only per-file listing (path, size, mtime) of the real areas, so a change names its file
  find "$HOME/.claude/commands/sc" "$HOME/.claude/agents" "$HOME/.claude/skills" "$HOME/.local/bin" "$HOME/.codegraph/versions" \
    -printf '%p %s %T@\n' 2>/dev/null | sort
}
nobak() { grep -vc '\.bak\.' ; }  # count lines that are not saved copies
counts() {  # $1 = scenario dir: what the installer left in the throwaway ~/.claude (saved copies excluded)
  local H=$1/home/.claude
  echo "commands/sc: $(ls "$H/commands/sc" 2>/dev/null | nobak)"
  echo "agents: $(ls "$H/agents" 2>/dev/null | nobak)"
  echo "skills: $(ls "$H/skills" 2>/dev/null | nobak)"
  echo "hooks: $(ls "$H/hooks" 2>/dev/null | nobak)   templates: $(ls "$H/templates" 2>/dev/null | nobak)   rules: $(ls "$H/rules" 2>/dev/null | nobak)   output-styles: $(ls "$H/output-styles" 2>/dev/null | nobak)"
  echo "core md files ($(ls "$H"/*.md 2>/dev/null | wc -l)): $(ls "$H"/*.md 2>/dev/null | xargs -n1 basename | tr '\n' ' ')"
  echo "saved copies (*.bak.*) under ~/.claude: $(find "$H" -name '*.bak.*' 2>/dev/null | wc -l)"
}
wait_claude() {  # $1 = scenario dir: wait until `claude --version` works 3 times in a row (see the pin note above)
  local E=$1 ok=0 tries=0
  while [ "$ok" -lt 3 ] && [ "$tries" -lt 40 ]; do
    if env -i HOME="$E/home" PATH="$E/shims:/usr/bin:/bin" claude --version >/dev/null 2>&1; then ok=$((ok+1)); else ok=0; fi
    tries=$((tries+1)); sleep 2
  done
  echo "[wait_claude] $tries probes; 3 in a row ok: $([ "$ok" -ge 3 ] && echo yes || echo NO)"
}
seed_release() {  # $1 = scenario dir, $2 = tag: lay down a genuine release with its own installer
  local E=$1 TAGN=$2 SRC; SRC="$E/seed-$TAGN/src"
  mkdir -p "$E/seed-$TAGN"; git archive "$TAGN" src | tar -x -C "$E/seed-$TAGN"
  echo "--- the $TAGN source under test"
  run "$E" "$VENV_PY" -I -c "import sys; sys.path.insert(0, '$SRC'); import superclaude; print(superclaude.__version__, superclaude.__file__)"
  echo "--- lay down $TAGN (its own installer, forced; retried up to 3 times because its first step needs 'claude --version' within 10 s)"
  SEED_RC=1
  for attempt in 1 2 3; do
    wait_claude "$E"
    NOTRACK=1 run "$E" claude --version || { sleep 5; continue; }
    NOTRACK=1 run "$E" "$VENV_PY" -I -c "import sys; sys.path.insert(0, '$SRC'); from superclaude.cli.main import main; main(['install','--force'])"; SEED_RC=$?
    [ "$SEED_RC" -eq 0 ] && break
    echo "$TAGN seed install attempt $attempt exited $SEED_RC; retrying"; sleep 5
  done
  if [ "$SEED_RC" -ne 0 ]; then FAILS="$FAILS [seed $TAGN install exit=$SEED_RC]"; fi
  echo "--- surface at $TAGN"; counts "$E"
}
pipx_from_tag() {  # $1 = scenario dir, $2.. = extra pipx flags: install the tag from the git URL, else from the local archive
  local E=$1; shift
  NOTRACK=1 run "$E" pipx install "$@" "$SRC_URL"; PIPX_RC=$?; PIPX_SRC="git URL"
  if [ "$PIPX_RC" -ne 0 ]; then
    echo "--- git URL not installable here (a private repository needs credentials); installing the same commit from a local git archive"
    run "$E" pipx install "$@" "$ROOT/tag-src"; PIPX_RC=$?; PIPX_SRC="local git archive of $TAG"
  fi
  echo "install source used: $PIPX_SRC"
}
upgrade_to_tag() {  # $1 = scenario dir, $2 = label: the documented upgrade, then the checks
  local E=$1 L=$2 H=$1/home/.claude
  echo "--- the documented upgrade to $TAG (docs/getting-started/upgrading.md, Step 2)"
  pipx_from_tag "$E" --force; UP_PIPX=$PIPX_RC
  run "$E" superclaude --version
  wait_claude "$E"
  run "$E" superclaude install --force > "$ROOT/$L-upgrade-output.txt" 2>&1; UP_INSTALL=$?
  cat "$ROOT/$L-upgrade-output.txt"
  echo "--- surface after the upgrade"; counts "$E"
  echo "--- saved copies created by the upgrade"; find "$H" -name '*.bak.*' | sed "s#$E/home#~#" | sort
  echo "--- by kind: commands=$(find "$H/commands" -name '*.bak.*' | wc -l) rules=$(find "$H/rules" -name '*.bak.*' | wc -l) output-styles=$(find "$H/output-styles" -name '*.bak.*' | wc -l) settings.json=$(find "$H" -maxdepth 1 -name 'settings.json.bak.*' | wc -l) core-files=$(find "$H" -maxdepth 1 -name '*.md.bak.*' | wc -l) agents=$(find "$H/agents" -name '*.bak.*' | wc -l) skills=$(find "$H/skills" -name '*.bak.*' | wc -l)"
  run "$E" superclaude install --list
  NOTRACK=1 run "$E" superclaude doctor --verbose; UP_DOCTOR_KEPT=$?
  echo "[doctor while edited retired copies are kept: exit $UP_DOCTOR_KEPT; informational]"
  echo "--- run the exact rm commands the installer printed for the kept items (only paths under the throwaway ~/.claude)"
  grep -o '`rm [^`]*`' "$ROOT/$L-upgrade-output.txt" | tr -d '`' | sort -u | while read -r line; do
    case "$line" in *..*|*'$'*|*';'*|*'&'*|*'|'*) echo "SKIPPED (path climbs out or chains commands): $line"; continue;; esac
    case "$line" in "rm $E/home/.claude/"*|"rm -r $E/home/.claude/"*|"rm -rf $E/home/.claude/"*) echo "+ $line"; bash -c "$line"; echo "[exit=$?]";; *) echo "SKIPPED (path outside the throwaway home): $line";; esac
  done
  run "$E" superclaude doctor --verbose; UP_DOCTOR=$?
  echo "--- second forced install: the retire step changes nothing; which saved copies are new?"
  find "$H" -name '*.bak.*' | sort > "$ROOT/$L-bak-before.txt"
  run "$E" superclaude install --force > "$ROOT/$L-second-output.txt" 2>&1; UP_SECOND=$?
  grep -E 'etiring|Removed|Kept|No retired|Saved' "$ROOT/$L-second-output.txt"
  find "$H" -name '*.bak.*' | sort > "$ROOT/$L-bak-after.txt"
  echo "saved copies before=$(wc -l < "$ROOT/$L-bak-before.txt") after=$(wc -l < "$ROOT/$L-bak-after.txt"); new:"; comm -13 "$ROOT/$L-bak-before.txt" "$ROOT/$L-bak-after.txt" | sed "s#$E/home#~#"
  run "$E" superclaude update > "$ROOT/$L-update-output.txt" 2>&1; UP_UPDATE=$?
  grep -E 'etiring|Removed|Kept|No retired|Saved|notice' "$ROOT/$L-update-output.txt"
  echo "--- the documented clean-up of saved copies: list, delete, doctor still healthy"
  run "$E" sh -c "find ~/.claude/commands/sc ~/.claude/rules ~/.claude/output-styles -name '*.bak.*' | wc -l"
  run "$E" sh -c "find ~/.claude/commands/sc ~/.claude/rules ~/.claude/output-styles -name '*.bak.*' -delete; find ~/.claude/commands/sc ~/.claude/rules ~/.claude/output-styles -name '*.bak.*' | wc -l"
  run "$E" superclaude doctor --verbose; UP_DOCTOR_FINAL=$?
  echo "--- final surface"; counts "$E"
}
RETIRED='^(business-panel-experts|frontend-architect|learning-guide|rf-analyst|rf-assembler|rf-task-builder|rf-task-executor|rf-task-researcher|rf-team-lead)\.md$'

echo "=== real-home baseline $(date -u +%FT%TZ)"; real_state > "$ROOT/before.txt"; real_files > "$ROOT/before-files.txt"; cat "$ROOT/before.txt"
echo "tag -> $(git rev-parse "$TAG^{commit}")  (pyproject says $(git show "$TAG:pyproject.toml" | grep -m1 '^version'))"

echo; echo "################ SCENARIO 1: brand-new user, clean HOME, pipx from the tag ################"
S1=$ROOT/new-user; mkenv "$S1"
run "$S1" claude --version
pipx_from_tag "$S1"; S1_PIPX=$PIPX_RC; S1_SRC=$PIPX_SRC
run "$S1" superclaude --version > "$ROOT/s1-version.txt" 2>&1; cat "$ROOT/s1-version.txt"   # not a pipe: a pipe would run `run` in a subshell and lose its FAILS update
S1_VER=$(grep -c "version $WANT_VERSION" "$ROOT/s1-version.txt")
run "$S1" superclaude --help > "$ROOT/s1-help.txt" 2>&1; cat "$ROOT/s1-help.txt"
wait_claude "$S1"
run "$S1" superclaude install; S1_INSTALL=$?
run "$S1" superclaude install --list
run "$S1" superclaude doctor --verbose; S1_DOCTOR=$?
echo "--- codegraph registration in the throwaway ~/.claude.json"
run "$S1" "$VENV_PY" -I -c 'import json,os;d=json.load(open(os.path.expanduser("~/.claude.json")));c=d.get("mcpServers",{}).get("codegraph");print(json.dumps(c,indent=1) if c else "NO codegraph entry")'
run "$S1" codegraph --version
echo "--- installed surface"; counts "$S1"
echo "--- second install changes nothing"
find "$S1/home/.claude" -name '*.bak.*' | sort > "$ROOT/s1-bak-before.txt"
wait_claude "$S1"
run "$S1" superclaude install; S1_SECOND=$?
find "$S1/home/.claude" -name '*.bak.*' | sort > "$ROOT/s1-bak-after.txt"
echo "--- saved copies new in the second install (settings.json is backed up on every run):"; comm -13 "$ROOT/s1-bak-before.txt" "$ROOT/s1-bak-after.txt" | sed "s#$S1/home#~#"
echo "--- conversation retention (docs/getting-started/installation.md): this host's managed settings set cleanupPeriodDays, so they win"
echo "cleanupPeriodDays in the throwaway settings.json after the install: $(jq -c '.cleanupPeriodDays' "$S1/home/.claude/settings.json")  (null = the installer wrote nothing)"
echo "managed value on this host: $(cat /etc/claude-code/managed-settings.d/*.json 2>/dev/null | jq -c '.cleanupPeriodDays' 2>/dev/null | tr '\n' ' ')"
echo "--- with an empty managed-settings folder (the documented test override) the installer raises it to 90 (retention.py MIN_DAYS)"
mkdir -p "$S1/home/no-managed"
wait_claude "$S1"
run "$S1" env CCSESSION_MANAGED_SETTINGS_DIR="$S1/home/no-managed" superclaude install > "$ROOT/s1-retention-install.txt" 2>&1; S1_RET=$?
grep -i 'cleanupPeriodDays\|retention' "$ROOT/s1-retention-install.txt" | head -3; echo "install exit=$S1_RET"
echo "cleanupPeriodDays now: $(jq -c '.cleanupPeriodDays' "$S1/home/.claude/settings.json")"
RET="$S1/home/.claude/skills/ccsession-tag/retention.py"
echo "--- a larger value is never lowered, a lower one is raised, a file that is not JSON is left alone (retention.py ensure, the script the installer calls)"
jq '.cleanupPeriodDays=500' "$S1/home/.claude/settings.json" > "$S1/home/s.json" && cp "$S1/home/s.json" "$S1/home/.claude/settings.json"
run "$S1" env CCSESSION_MANAGED_SETTINGS_DIR="$S1/home/no-managed" "$VENV_PY" -I "$RET" ensure "$S1/home/.claude/settings.json"; echo "after 500: $(jq -c '.cleanupPeriodDays' "$S1/home/.claude/settings.json")"
jq '.cleanupPeriodDays=7' "$S1/home/.claude/settings.json" > "$S1/home/s.json" && cp "$S1/home/s.json" "$S1/home/.claude/settings.json"
run "$S1" env CCSESSION_MANAGED_SETTINGS_DIR="$S1/home/no-managed" "$VENV_PY" -I "$RET" ensure "$S1/home/.claude/settings.json"; echo "after 7: $(jq -c '.cleanupPeriodDays' "$S1/home/.claude/settings.json")"
printf '{ not json' > "$S1/home/bad.json"
EXPECT_RC=3 run "$S1" env CCSESSION_MANAGED_SETTINGS_DIR="$S1/home/no-managed" "$VENV_PY" -I "$RET" ensure "$S1/home/bad.json"; echo "bad.json after: $(cat "$S1/home/bad.json")"
echo "--- smoke: removed groups are gone, every group listed by --help answers its own --help"
EXPECT_RC=2 run "$S1" superclaude roadmap --help; S1_RM=$?
EXPECT_RC=2 run "$S1" superclaude sprint --help
NOTRACK=1 run "$S1" superclaude ic --help; echo "[ic group exit: informational; ic.py exists in the source but the group is not in the top-level --help]"
GROUPS_LISTED=$(sed -n '/^Commands:/,$p' "$ROOT/s1-help.txt" | grep '^  [a-z]' | awk '{print $1}')
echo "groups listed by --help: $(echo $GROUPS_LISTED)"
for g in $GROUPS_LISTED; do run "$S1" superclaude "$g" --help >/dev/null; done

echo; echo "################ SCENARIO 2: upgrade from a genuine 6.1.0 to $TAG ################"
S2=$ROOT/upgrade-610; mkenv "$S2"
seed_release "$S2" v6.1.0; S2_SEED=$SEED_RC
H2=$S2/home/.claude
echo "--- seed what a real user has: an edited agent that this release retires, an untouched retired agent, an edited kept command, an edited output style, an edited core file"
printf '\n<!-- my own edit -->\n' >> "$H2/agents/rf-team-lead.md"
printf '\n<!-- my own edit -->\n' >> "$H2/commands/sc/analyze.md"
printf '\n<!-- my own edit -->\n' >> "$H2/output-styles/pragmatic.md"
printf '\n<!-- my own edit -->\n' >> "$H2/CLAUDE.md"
cp -p "$H2/CLAUDE.md" "$S2/CLAUDE.md.edited"
echo "retired agents present before the upgrade: $(ls "$H2/agents" | grep -cE "$RETIRED") of 9"
upgrade_to_tag "$S2" s2
S2_PIPX=$UP_PIPX; S2_INSTALL=$UP_INSTALL; S2_DOCTOR=$UP_DOCTOR; S2_SECOND=$UP_SECOND; S2_UPDATE=$UP_UPDATE; S2_FINAL=$UP_DOCTOR_FINAL; S2_KEPT=$UP_DOCTOR_KEPT
echo "retired agents still present after the upgrade and clean-up: $(ls "$H2/agents" | grep -cE "$RETIRED") of 9 (the edited rf-team-lead is kept until removed by hand)"
echo "edited core file overwritten without a saved copy: $(cmp -s "$H2/CLAUDE.md" "$S2/CLAUDE.md.edited" && echo NO-still-the-edited-copy || echo yes-overwritten); CLAUDE.md copies: $(find "$H2" -maxdepth 1 -name 'CLAUDE.md.bak.*' | wc -l)"

echo; echo "################ SCENARIO 3: upgrade from a genuine 5.0.0 to $TAG ################"
S3=$ROOT/upgrade-500; mkenv "$S3"
seed_release "$S3" v5.0.0; S3_SEED=$SEED_RC
H3=$S3/home/.claude
echo "--- seed what a real user has: an edited retired command, an edited kept command, an edited output style, an edited core file, a retired skill folder with an extra file"
printf '\n<!-- my own edit -->\n' >> "$H3/commands/sc/roadmap.md"
printf '\n<!-- my own edit -->\n' >> "$H3/commands/sc/analyze.md"
printf '\n<!-- my own edit -->\n' >> "$H3/output-styles/pragmatic.md"
printf '\n<!-- my own edit -->\n' >> "$H3/CLAUDE.md"
printf 'my notes\n' > "$H3/skills/sc-tasklist-protocol/my-notes.txt"
upgrade_to_tag "$S3" s3
S3_PIPX=$UP_PIPX; S3_INSTALL=$UP_INSTALL; S3_DOCTOR=$UP_DOCTOR; S3_SECOND=$UP_SECOND; S3_UPDATE=$UP_UPDATE; S3_FINAL=$UP_DOCTOR_FINAL; S3_KEPT=$UP_DOCTOR_KEPT

echo; echo "################ SCENARIO 4: from a clone, ./update.sh ################"
S4=$ROOT/clone-update; mkenv "$S4"; mkdir -p "$S4/clone"
git archive "$TAG" | tar -x -C "$S4/clone"
wait_claude "$S4"
run "$S4" claude --version
run "$S4" bash -c "cd '$S4/clone' && ./update.sh"; S4_UPDATE=$?
run "$S4" superclaude --version > "$ROOT/s4-version.txt" 2>&1; cat "$ROOT/s4-version.txt"
S4_VER=$(grep -c "version $WANT_VERSION" "$ROOT/s4-version.txt")
echo "--- surface"; counts "$S4"
echo "--- update.sh ran make sync-dev inside the clone: $(ls "$S4/clone/.claude" 2>/dev/null | tr '\n' ' ')"

echo; echo "################ SCENARIO 5: upgrade from a genuine 6.4.0 to $TAG ################"
S5=$ROOT/upgrade-640; mkenv "$S5"
seed_release "$S5" v6.4.0; S5_SEED=$SEED_RC
H5=$S5/home/.claude
echo "--- seed what a real user has: an edited kept command, an edited output style, an edited core file"
printf '\n<!-- my own edit -->\n' >> "$H5/commands/sc/analyze.md"
printf '\n<!-- my own edit -->\n' >> "$H5/output-styles/pragmatic.md"
printf '\n<!-- my own edit -->\n' >> "$H5/CLAUDE.md"
echo "handoff command before the upgrade: $(ls "$H5/commands/sc" | grep -c '^handoff\.md$') (0 expected: new in 6.4.1)"
upgrade_to_tag "$S5" s5
S5_PIPX=$UP_PIPX; S5_INSTALL=$UP_INSTALL; S5_DOCTOR=$UP_DOCTOR; S5_SECOND=$UP_SECOND; S5_UPDATE=$UP_UPDATE; S5_FINAL=$UP_DOCTOR_FINAL
echo "handoff command after the upgrade: $(ls "$H5/commands/sc" | grep -c '^handoff\.md$') (1 expected)"
echo "ponytail pin in the throwaway ironclaude-marketplace/.claude-plugin/marketplace.json (the installer writes the catalog there, not into settings.json; informational): $(jq -c '[.. | objects | select(.repo? == "DietrichGebert/ponytail") | {ref, sha}]' "$H5/ironclaude-marketplace/.claude-plugin/marketplace.json")"
echo "ponytail plugin cache folders (the active one is named by plugins/installed_plugins.json): $(ls "$H5/plugins/cache/ironclaude/ponytail" 2>&1 | tr '\n' ' ')"

echo; echo "=== real-home after $(date -u +%FT%TZ)"; real_state > "$ROOT/after.txt"; real_files > "$ROOT/after-files.txt"; cat "$ROOT/after.txt"
# The real home is shared with other sessions, so a change is reported by file name; the script cannot tell who
# wrote it. A change is a RED result here and the operator decides from the names whether this script caused it.
if diff -q "$ROOT/before.txt" "$ROOT/after.txt" >/dev/null && diff -q "$ROOT/before-files.txt" "$ROOT/after-files.txt" >/dev/null; then echo "REAL_HOME_UNCHANGED"; REAL=unchanged
else echo "REAL_HOME_CHANGED; files that differ (path size mtime; '<' before, '>' after):"; diff "$ROOT/before-files.txt" "$ROOT/after-files.txt"; REAL=changed; fi
echo "SUMMARY s1_pipx=$S1_PIPX s1_src=[$S1_SRC] s1_version_is_$WANT_VERSION=$S1_VER s1_install=$S1_INSTALL s1_doctor=$S1_DOCTOR s1_second=$S1_SECOND s1_retention_install=$S1_RET s1_removed_group_exit=$S1_RM s2_seed=$S2_SEED s2_pipx=$S2_PIPX s2_install=$S2_INSTALL s2_doctor_while_kept=$S2_KEPT s2_doctor_after_rm=$S2_DOCTOR s2_second=$S2_SECOND s2_update=$S2_UPDATE s2_doctor_after_cleanup=$S2_FINAL s3_seed=$S3_SEED s3_pipx=$S3_PIPX s3_install=$S3_INSTALL s3_doctor_while_kept=$S3_KEPT s3_doctor_after_rm=$S3_DOCTOR s3_second=$S3_SECOND s3_update=$S3_UPDATE s3_doctor_after_cleanup=$S3_FINAL s4_update_sh=$S4_UPDATE s4_version_is_$WANT_VERSION=$S4_VER s5_seed=$S5_SEED s5_pipx=$S5_PIPX s5_install=$S5_INSTALL s5_doctor=$S5_DOCTOR s5_second=$S5_SECOND s5_update=$S5_UPDATE s5_doctor_after_cleanup=$S5_FINAL"
echo "ROOT=$ROOT (not deleted; remove it with a literal path)"

# Exit status: 0 only when every step ended as designed. `run` has already tracked every step against its
# expected exit code; the named checks below repeat the key ones. Expected non-zero steps: the retention check
# on a file that is not JSON (3) and the removed `roadmap` and `sprint` groups (2). Doctor while a kept edited
# retired copy exists is informational (the exit code is printed), not tracked.
chk() { [ "$2" = "$3" ] || FAILS="$FAILS $1(want $2, got $3)"; }
chk s1_pipx 0 "$S1_PIPX"; chk s1_version 1 "$S1_VER"; chk s1_install 0 "$S1_INSTALL"; chk s1_doctor 0 "$S1_DOCTOR"; chk s1_second 0 "$S1_SECOND"
chk s1_retention_install 0 "$S1_RET"; chk s1_removed_group_exit 2 "$S1_RM"
chk s2_seed 0 "$S2_SEED"; chk s2_pipx 0 "$S2_PIPX"; chk s2_install 0 "$S2_INSTALL"; chk s2_doctor_after_rm 0 "$S2_DOCTOR"
chk s2_second 0 "$S2_SECOND"; chk s2_update 0 "$S2_UPDATE"; chk s2_doctor_after_cleanup 0 "$S2_FINAL"
chk s3_seed 0 "$S3_SEED"; chk s3_pipx 0 "$S3_PIPX"; chk s3_install 0 "$S3_INSTALL"; chk s3_doctor_after_rm 0 "$S3_DOCTOR"
chk s3_second 0 "$S3_SECOND"; chk s3_update 0 "$S3_UPDATE"; chk s3_doctor_after_cleanup 0 "$S3_FINAL"
chk s4_update_sh 0 "$S4_UPDATE"; chk s4_version 1 "$S4_VER"
chk s5_seed 0 "$S5_SEED"; chk s5_pipx 0 "$S5_PIPX"; chk s5_install 0 "$S5_INSTALL"; chk s5_doctor 0 "$S5_DOCTOR"
chk s5_second 0 "$S5_SECOND"; chk s5_update 0 "$S5_UPDATE"; chk s5_doctor_after_cleanup 0 "$S5_FINAL"
chk real_home unchanged "$REAL"
if [ -n "$FAILS" ]; then echo "RESULT: RED:$FAILS"; exit 1; fi
echo "RESULT: GREEN"; exit 0
