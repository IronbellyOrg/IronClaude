#!/usr/bin/env bash
# The shared install and upgrade run of the release test: rows U1 to U3 and A1 to A4 of
# docs/testing/release/XC-cross-cutting.md. It is one parametrised copy of
# docs/testing/v6.0.0/c-e2e-run.sh (that file is the record of a finished run and stays as it is).
# What differs from the old script:
#   - the candidate and the baseline are arguments (a commit or a tag), so no version is typed here;
#   - the package comes from the git URL of `origin` when origin lists the commit without any credential,
#     and otherwise from a `git archive` of the commit made in the throwaway root (a private origin, or a
#     commit that was never pushed); a `SOURCE:` line says which. No virtualenv of the checkout is needed;
#   - the `install --list` counts are asserted against the counts of the candidate's own tree;
#   - the second-run no-change check, the real-HOME proof and the saved-copy checks are assertions;
#   - it adds the read-only home, the symlink, the foreign-hook, the malformed-file and fake-token cases.
#
# Usage (from the root of a clone that holds the candidate, and the baseline where one is named):
#   bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4|INSTALL> --candidate <head> \
#        [--baseline <baseline>] [--dry-run]
# INSTALL only installs the candidate into a throwaway HOME ($ROOT/inst/home, tools in $ROOT/inst/shims,
# package bin in $ROOT/inst/home/.local/bin), prints ROOT=<dir> and keeps the root for the caller
# (scripts/run-test.sh of the sc-release-testing-protocol skill removes it after its run).
#
# Safety rules this script keeps:
#   - Every command of a scenario runs under `env -i` with HOME pinned to a throwaway folder. The one
#     deliberate exception is scenario A4, which adds a fake GH_TOKEN and ANTHROPIC_API_KEY to that same
#     clean environment. Only A4 reads those two names from the caller; every other scenario drops them.
#     The values are never printed: A4 prints their lengths only.
#   - The real HOME is only read: a listing of its install areas is hashed before and after.
#   - It never publishes anything, never moves a tag or a branch, and writes to no repository. The network
#     is used only by what a package install of the candidate needs (pipx, the codegraph download).
#   - It refuses to run as root (root ignores file modes, so the read-only case could not fail).
#   - It removes only its own throwaway root, after a GREEN run (not for A4, whose row greps the root,
#     and not for INSTALL, whose root the caller uses).
#
# Output lines the rows read: ROOT=, pinned claude:, SOURCE:, REAL_HOME_UNCHANGED or REAL_HOME_CHANGED,
# HOOK before / HOOK after (U2), "A4: injected ..." (A4) and RESULT: GREEN or RESULT: RED:<checks>.
# --dry-run prints the plan and the same line forms (marked as a dry run) and runs nothing: it makes no
# network call, so it only says that the source is decided at run time.
set -u -o pipefail
set +x
umask 077

DONE=0
trap 'if [ "$DONE" != 1 ]; then echo "RESULT: RED: aborted"; fi' EXIT
red() { DONE=1; echo "RESULT: RED: $1"; exit 1; }
usage_fail() { echo "usage: e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4|INSTALL> --candidate <head> [--baseline <baseline>] [--dry-run]" >&2; echo "error: $1" >&2; DONE=1; echo "RESULT: RED: usage"; exit 2; }

# The two fake values belong to scenario A4 alone: take them, then remove them from the environment.
A4_GH=${GH_TOKEN-}
A4_AK=${ANTHROPIC_API_KEY-}
unset GH_TOKEN ANTHROPIC_API_KEY

SCEN=""; CAND=""; BASE=""; DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --scenario)  [ $# -ge 2 ] || usage_fail "--scenario needs a value"; SCEN=$2; shift 2 ;;
    --candidate) [ $# -ge 2 ] || usage_fail "--candidate needs a value"; CAND=$2; shift 2 ;;
    --baseline)  [ $# -ge 2 ] || usage_fail "--baseline needs a value"; BASE=$2; shift 2 ;;
    --dry-run)   DRY=1; shift ;;
    *)           usage_fail "unknown argument: $1" ;;
  esac
done
case "$SCEN" in U1|U2|U3|A1|A2|A3|A4|INSTALL) ;; *) usage_fail "--scenario must be one of U1 U2 U3 A1 A2 A3 A4 INSTALL" ;; esac
[ -n "$CAND" ] || usage_fail "--candidate is required"
case "$CAND" in -*) usage_fail "a candidate may not start with a dash" ;; esac
case "$BASE" in -*) usage_fail "a baseline may not start with a dash" ;; esac
case "$SCEN" in U2|A1|A2) [ -n "$BASE" ] || usage_fail "scenario $SCEN needs --baseline" ;; esac
[ "$SCEN" = A4 ] || { A4_GH=""; A4_AK=""; }
[ "$(id -u)" != 0 ] || red "root"

FAILS=""   # names of the checks and steps that did not end as expected; the verdict reads this
REAL_HOME=${HOME:-}
[ -n "$REAL_HOME" ] || red "no-home"
WT=$(git rev-parse --show-toplevel 2>/dev/null) && cd "$WT" || red "not-a-git-clone"

resolve() { git rev-parse --verify --quiet "$1^{commit}"; }
COMMIT=$(resolve "$CAND") || red "candidate-not-found"
BASE_COMMIT=""
if [ -n "$BASE" ]; then BASE_COMMIT=$(resolve "$BASE") || red "baseline-not-found"; fi

# The package URL: the URL of origin as https, with any user name or password removed.
norm_url() {
  local u=$1
  case "$u" in
    https://*) ;;
    ssh://*)   u=${u#ssh://}; u=${u#*@}; u="https://$u" ;;
    *@*:*)     u=${u#*@}; u="https://${u%%:*}/${u#*:}" ;;
    *)         return 1 ;;
  esac
  printf '%s' "$u" | sed -e 's#^\(https://\)[^/]*@#\1#' -e 's#/*$##' -e 's#\.git$##'
}
ORIGIN=$(git remote get-url origin 2>/dev/null) || red "origin-missing"
HTTPS=$(norm_url "$ORIGIN") && [ -n "$HTTPS" ] || red "origin-url-not-usable"

# The counts of the candidate's own tree, read with git (no checkout, no virtualenv). They follow the
# rules of the installer's list functions: commands and agents are the .md files without README.md, core
# files are the .md files of core/, a skill is a folder with a manifest or a script or data file.
tree_names() { git ls-tree --name-only "$COMMIT" "$1" | sed 's#.*/##'; }
md_names() { tree_names "$1" | grep '\.md$' | grep -vx 'README.md' | sort; }
skill_count() {
  git ls-tree -r --name-only "$COMMIT" src/superclaude/skills/ \
    | awk -F/ 'NF==5 && $4 !~ /^_/ && ($5=="SKILL.md" || $5=="skill.md" || $5=="implementation.md" || $5 ~ /\.(ts|js|py|json)$/) {print $4}' \
    | sort -u | wc -l
}
declare -A REPO_COUNT
REPO_COUNT[Core]=$(md_names src/superclaude/core/ | wc -l)
REPO_COUNT[Commands]=$(md_names src/superclaude/commands/ | wc -l)
REPO_COUNT[Agents]=$(md_names src/superclaude/agents/ | wc -l)
REPO_COUNT[Skills]=$(skill_count)

# Scenario A4: both fake values must come from the caller and have the shape row A4 builds (36 characters,
# a prefix and then a run of q). Otherwise stop here, with no install. Lengths are printed, never values.
if [ "$SCEN" = A4 ]; then
  gh_ok=bad; ak_ok=bad
  if [ "${#A4_GH}" = 36 ] && [[ "$A4_GH" =~ ^ghp_q+$ ]]; then gh_ok=ok; fi
  if [ "${#A4_AK}" = 36 ] && [[ "$A4_AK" =~ ^sk-ant-q+$ ]]; then ak_ok=ok; fi
  if [ "$gh_ok$ak_ok" != okok ]; then
    echo "A4: the two fake values are missing or are not fakes of the expected shape (GH_TOKEN: $gh_ok, ANTHROPIC_API_KEY: $ak_ok); nothing was installed"
    red "a4-values"
  fi
  echo "A4: injected GH_TOKEN len=${#A4_GH} ANTHROPIC_API_KEY len=${#A4_AK}"
fi

echo "scenario=$SCEN candidate=$COMMIT baseline=${BASE_COMMIT:-none} origin=$HTTPS dry-run=$DRY"
echo "repo counts at the candidate: Core=${REPO_COUNT[Core]} Commands=${REPO_COUNT[Commands]} Agents=${REPO_COUNT[Agents]} Skills=${REPO_COUNT[Skills]}"

# ---- steps ---------------------------------------------------------------------------------------------
run() {  # $1 = scenario dir, rest = command: printed, run under env -i with the pinned HOME, exit code printed
  local E=$1 rc name; shift
  local extra=()
  [ "$SCEN" = A4 ] && extra=(GH_TOKEN="$A4_GH" ANTHROPIC_API_KEY="$A4_AK")
  if [ "$DRY" = 1 ]; then
    local inj=""
    [ "$SCEN" = A4 ] && inj=" GH_TOKEN=<fake len=${#A4_GH}> ANTHROPIC_API_KEY=<fake len=${#A4_AK}>"
    echo "PLAN+ env -i HOME=$E/home PATH=$E/home/.local/bin:$E/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT>$inj $*"
    return 0
  fi
  echo "+ $*"
  env -i HOME="$E/home" PATH="$E/home/.local/bin:$E/shims:/usr/bin:/bin" LANG=C.UTF-8 TERM=dumb \
    PIPX_HOME="$E/home/.local/share/pipx" PIPX_BIN_DIR="$E/home/.local/bin" GIT_TERMINAL_PROMPT=0 \
    ${extra[@]+"${extra[@]}"} "$@"
  rc=$?
  echo "[exit=$rc]"
  # Every step is tracked against an expected exit code (0 unless EXPECT_RC is set for the call); NOTRACK=1
  # leaves a step that is retried out of the verdict.
  name=${1##*/}_${2:-}; name=${name%_}; name=${name//[^A-Za-z0-9_.-]/_}
  if [ -z "${NOTRACK:-}" ] && [ "$rc" != "${EXPECT_RC:-0}" ]; then FAILS="$FAILS ${name}(exit=$rc,want=${EXPECT_RC:-0})"; fi
  return $rc
}
runcap() {  # $1 = scenario dir, $2 = file for the output, rest = command: like run, output saved and printed
  local E=$1 f=$2 rc; shift 2
  if [ "$DRY" = 1 ]; then run "$E" "$@"; return 0; fi
  run "$E" "$@" > "$f" 2>&1; rc=$?
  cat "$f"
  return $rc
}
act() {  # $1 = what it does, rest = a local command (never a network one); a failure is tracked
  local d=$1; shift
  if [ "$DRY" = 1 ]; then echo "PLAN- $d"; return 0; fi
  echo "- $d"
  "$@" || FAILS="$FAILS act_$1"
}
chk() {  # $1 = check name, rest = a local test command; its failure is tracked under the name
  local n=$1; shift
  if [ "$DRY" = 1 ]; then echo "PLAN? check $n"; return 0; fi
  if "$@"; then echo "check $n: ok"; else echo "check $n: FAILED"; FAILS="$FAILS $n"; fi
}
wait_claude() {  # $1 = scenario dir: wait until `claude --version` works 3 times in a row
  # The shared claude binary can be replaced by Claude Code's own updater while this script runs, and an
  # installer that calls claude at that moment reports "Claude CLI is unavailable".
  local E=$1 ok=0 tries=0
  if [ "$DRY" = 1 ]; then echo "PLAN- wait until claude --version works 3 times in a row ($E)"; return 0; fi
  while [ "$ok" -lt 3 ] && [ "$tries" -lt 40 ]; do
    if env -i HOME="$E/home" PATH="$E/shims:/usr/bin:/bin" claude --version >/dev/null 2>&1; then ok=$((ok+1)); sleep 0.3; else ok=0; sleep 2; fi
    tries=$((tries+1))
  done
  echo "[wait_claude] $tries probes; 3 in a row ok: $([ "$ok" -ge 3 ] && echo yes || echo NO)"
}

_mkenv() {  # $1 = scenario dir: an empty HOME and a folder of links to the tools a command may use
  local E=$1 s t
  mkdir -p "$E/home" "$E/shims" || return 1
  for s in "claude:$CLAUDE_BIN" "node:$NODE_BIN" "uv:$UV_BIN" "git:$GIT_BIN" "pipx:$PIPX_BIN" "make:$MAKE_BIN"; do
    ln -s "${s#*:}" "$E/shims/${s%%:*}" || return 1
  done
  for t in codegraph orca orca-ide; do printf '#!/bin/sh\nexit 127\n' > "$E/shims/$t"; chmod +x "$E/shims/$t"; done
}
mkenv() { act "make the throwaway environment $1 (an empty home and tool links)" _mkenv "$1"; }

real_state() {  # read-only listing of the real home areas that must not change
  local h=$REAL_HOME d
  for d in .claude/commands .claude/agents .claude/skills .claude/hooks .claude/templates .claude/rules .claude/output-styles .codegraph/versions .local/bin; do
    echo "$d: $(find "$h/$d" -printf '%p %s %T@\n' 2>/dev/null | sort | sha256sum | cut -c1-16)"
  done
  echo "claude core files: $(find "$h/.claude" -maxdepth 1 -type f -name '*.md' -printf '%p %s %T@\n' 2>/dev/null | sort | sha256sum | cut -c1-16)"
  echo "pipx: $(pipx list --short 2>/dev/null | tr '\n' ' ')"
}

counts_ok() {  # $1 = the saved `install --list` output, $2 = 1 when installed must equal available too
  local f=$1 strict=$2 bad=0 kind a i
  for kind in Core Commands Agents Skills; do
    read -r a i < <(sed -n "s/^$kind: \([0-9]*\) available, \([0-9]*\) installed.*/\1 \2/p" "$f")
    echo "count $kind: available=${a:-none} installed=${i:-none} repo=${REPO_COUNT[$kind]}"
    [ "${a:-x}" = "${REPO_COUNT[$kind]}" ] || bad=1
    if [ "$strict" = 1 ]; then [ "${i:-x}" = "${REPO_COUNT[$kind]}" ] || bad=1; fi
  done
  return $bad
}
codegraph_registered() { echo "codegraph entry: $(jq -c '.mcpServers.codegraph' "$1/home/.claude.json")"; jq -e '.mcpServers.codegraph' "$1/home/.claude.json" >/dev/null; }

snap() {  # $1 = scenario dir, $2 = before|after: what is under the throwaway ~/.claude (saved copies apart)
  local E=$1 H=$1/home/.claude
  { (cd "$H" && find . -type f ! -name '*.bak.*' -exec sha256sum {} + | sort -k2)
    (cd "$H" && find . -type l -printf 'link %p -> %l\n' | sort); } > "$E/snap-$2.txt"
  find "$H" -name '*.bak.*' | sort > "$E/bak-$2.txt"
}
nochange() {  # $1 = scenario dir: the second run changed nothing but the saved copies of settings.json
  local E=$1 rc=0 extra
  diff -u "$E/snap-before.txt" "$E/snap-after.txt" || rc=1
  extra=$(comm -13 "$E/bak-before.txt" "$E/bak-after.txt" | grep -v '/settings\.json\.bak\.' | sed "s#$E/home#~#")
  echo "saved copies new in the second run (settings.json is backed up on every run): $(comm -13 "$E/bak-before.txt" "$E/bak-after.txt" | wc -l)"
  if [ -n "$extra" ]; then echo "saved copies besides settings.json:"; echo "$extra"; rc=1; fi
  return $rc
}
second_run() {  # $1 = scenario dir: a second plain install must change nothing
  act "snapshot ~/.claude of $1 before the second run" snap "$1" before
  do_install "$1"
  act "snapshot ~/.claude of $1 after the second run" snap "$1" after
  chk second_run_unchanged nochange "$1"
}

export_commit() { mkdir -p "$2" && git archive "$1" | tar -x -C "$2"; }   # $1 = commit, $2 = new folder

# Where the package comes from, decided once per script run before the first install. `git ls-remote
# <origin>` lists every ref origin shows (branch heads, tags with their peeled commit, pull refs) and sends
# no credential: it runs under the same `env -i` as the install, with the scenario's empty HOME and
# GIT_TERMINAL_PROMPT=0, and the fake A4 values are not added. A commit that is the target of one of those
# refs is one that pip's clone of the same URL receives, so the URL works. When origin cannot be read like
# that (private, unreachable) or does not list a commit (never pushed, or an ancestor that no ref points
# at), the URL cannot be trusted and the commit is installed from a local archive instead.
SOURCE_KIND=""; SOURCE_REASON=""
origin_refs() {  # $1 = scenario dir: the ref list of origin, read with no credential
  # Run from the scenario dir, not the checkout: inside the checkout git would read its .git/config,
  # where an authentication header (http.*.extraheader) can make a private origin look readable.
  # GIT_CONFIG_NOSYSTEM=1 leaves out the system git config (a credential helper); HOME is empty.
  (cd "$1" && env -i HOME="$1/home" PATH="$1/home/.local/bin:$1/shims:/usr/bin:/bin" LANG=C.UTF-8 TERM=dumb \
    GIT_TERMINAL_PROMPT=0 GIT_CONFIG_NOSYSTEM=1 timeout 30 git ls-remote "$HTTPS" 2>/dev/null)
}
ref_lists() { printf '%s\n' "$1" | awk -v s="$2" '$1 == s { f = 1 } END { exit !f }'; }
decide_source() {  # $1 = scenario dir
  local refs c
  [ -z "$SOURCE_KIND" ] || return 0
  if [ "$DRY" = 1 ]; then
    SOURCE_KIND=dry
    echo "PLAN? source: decided at run time (git-url when origin lists each commit with no credential, else local-archive); the plan below shows the URL form"
    return 0
  fi
  SOURCE_KIND=git-url
  if ! refs=$(origin_refs "$1"); then
    SOURCE_KIND=local-archive; SOURCE_REASON="origin cannot be read without a credential"
  else
    for c in "$COMMIT" ${BASE_COMMIT:+"$BASE_COMMIT"}; do
      ref_lists "$refs" "$c" || { SOURCE_KIND=local-archive; SOURCE_REASON="origin lists no ref at commit ${c:0:12}"; break; }
    done
  fi
  if [ "$SOURCE_KIND" = git-url ]; then echo "SOURCE: git-url"; else echo "SOURCE: local-archive ($SOURCE_REASON)"; fi
}
install_from() {  # $1 = scenario dir, $2 = commit, $3 = first or upgrade
  local f=() pkg
  [ "$3" = upgrade ] && f=(--force)
  decide_source "$1"
  pkg="git+$HTTPS@$2"
  if [ "$SOURCE_KIND" = local-archive ]; then
    pkg=$1/pkg-${2:0:12}
    act "export commit $2 with git archive into $pkg" export_commit "$2" "$pkg"
  fi
  run "$1" pipx install ${f[@]+"${f[@]}"} "$pkg"
  run "$1" superclaude --version
}
do_install() {  # $1 = scenario dir, rest = extra arguments of `superclaude install`; output saved and printed
  local E=$1; shift
  wait_claude "$E"
  runcap "$E" "$E/install.out" superclaude install "$@"
}
seed_baseline() {  # $1 = scenario dir: lay the baseline down with its own installer (up to 3 tries)
  local E=$1 i rc=1
  for i in 1 2 3; do
    NOTRACK=1 do_install "$E" --force; rc=$?
    [ "$rc" -eq 0 ] && break
    echo "baseline install attempt $i exited $rc; retrying"; sleep 5
  done
  if [ "$DRY" != 1 ] && [ "$rc" -ne 0 ]; then FAILS="$FAILS baseline_install(exit=$rc)"; fi
}
upgrade_setup() {  # $1 = scenario dir: a throwaway environment holding the baseline install
  mkenv "$1"
  run "$1" claude --version
  install_from "$1" "$BASE_COMMIT" first
  seed_baseline "$1"
}
upgrade_to_candidate() {  # $1 = scenario dir: the documented upgrade
  install_from "$1" "$COMMIT" upgrade
  do_install "$1" --force
}
fresh_candidate() {  # $1 = scenario dir: a throwaway environment holding the candidate, installed once
  mkenv "$1"
  run "$1" claude --version
  install_from "$1" "$COMMIT" first
}

hooks_of() { jq -r '[(.hooks // {}) | to_entries[] | .value[]? | .hooks[]? | .command] | .[]' "$1" | sort -u; }
hooks_before() { cp -p "$1/home/.claude/settings.json" "$1/settings.before.json" && hooks_of "$1/settings.before.json" | sed 's/^/HOOK before /'; }
hooks_after() { hooks_of "$1/home/.claude/settings.json" | sed 's/^/HOOK after /'; }
hooks_kept() {  # every hook command of the baseline install is still in settings.json, and there is at least one
  local missing n
  missing=$(comm -23 <(hooks_of "$1/settings.before.json") <(hooks_of "$1/home/.claude/settings.json"))
  n=$(hooks_of "$1/home/.claude/settings.json" | wc -l)
  [ -z "$missing" ] || { echo "hooks missing after the upgrade:"; echo "$missing"; }
  echo "hooks after: $n"
  [ -z "$missing" ] && [ "$n" -ge 1 ]
}
files_kept() { local H=$1/home/.claude; test -f "$H/commands/sc/help.md" && test -f "$H/hooks/run-ledger-record.sh"; }

files_list() {  # $1 = scenario dir, $2 = label: the files that matter, printed so the transcript holds them
  local H=$1/home/.claude
  echo "FILES $2: top-level files of ~/.claude, then every saved copy below it"
  find "$H" -maxdepth 1 -type f -printf '  %P %s\n' 2>/dev/null | sort
  find "$H" -mindepth 2 -name '*.bak.*' -printf '  %P %s\n' 2>/dev/null | sort
  if [ -n "${RETIRED:-}" ]; then echo "  retired command: $(ls -l --time-style=+%s "$H/commands/sc/$RETIRED.md" 2>&1)"; fi
}

# ---- scenarios -----------------------------------------------------------------------------------------
sc_u1() {  # fresh install of exactly the candidate
  local S=$ROOT/u1
  fresh_candidate "$S"
  do_install "$S"
  runcap "$S" "$S/list.out" superclaude install --list
  chk counts_fresh counts_ok "$S/list.out" 1
  runcap "$S" "$S/doctor.out" superclaude doctor --verbose
  chk codegraph_registered codegraph_registered "$S"
  second_run "$S"
}

sc_u2() {  # the baseline is upgraded to the candidate; the hooks before and after are printed
  local S=$ROOT/u2
  upgrade_setup "$S"
  act "save settings.json and print its hook commands before the upgrade" hooks_before "$S"
  upgrade_to_candidate "$S"
  act "print the hook commands after the upgrade" hooks_after "$S"
  chk hooks_kept hooks_kept "$S"
  chk help_and_ledger_hook files_kept "$S"
  runcap "$S" "$S/list.out" superclaude install --list
  chk counts_available counts_ok "$S/list.out" 0
}

sc_u3() {  # update.sh from an export of the candidate, over an existing install, twice
  local S=$ROOT/u3
  fresh_candidate "$S"
  do_install "$S"
  act "export the candidate with git archive into $S/clone" u3_export "$S"
  run "$S" bash -c "cd '$S/clone' && ./update.sh"
  act "snapshot ~/.claude after the first update.sh" snap "$S" before
  run "$S" bash -c "cd '$S/clone' && ./update.sh"
  act "snapshot ~/.claude after the second update.sh" snap "$S" after
  chk second_update_unchanged nochange "$S"
  runcap "$S" "$S/doctor.out" superclaude doctor --verbose
}
u3_export() { export_commit "$COMMIT" "$1/clone"; }

find_retired() {  # a command the baseline installed and the candidate no longer ships
  local H=$1/home/.claude
  # Both sides are sorted after the suffix is removed: cleanup-audit.md sorts before cleanup.md, but cleanup before cleanup-audit.
  RETIRED=$(comm -23 <(ls "$H/commands/sc" | grep '\.md$' | grep -vx 'README.md' | sed 's/\.md$//' | sort) \
                     <(md_names src/superclaude/commands/ | sed 's/\.md$//' | sort) | head -1)
}
a1_edit() {
  local H=$1/home/.claude
  find_retired "$1"
  if [ -n "$RETIRED" ]; then
    printf '\n<!-- my own edit -->\n' >> "$H/commands/sc/$RETIRED.md"
    echo "retired command edited: $RETIRED"
  else
    echo "A1 retired-command case: NOT EXERCISED (the baseline installed no command that the candidate no longer ships)"
  fi
  printf '\n<!-- my own edit -->\n' >> "$H/CLAUDE.md"
}
a1_core_saved() {  # the edited core file has a saved copy holding the edit, and is itself replaced
  local H=$1/home/.claude
  grep -l 'my own edit' "$H"/CLAUDE.md.bak.* && ! grep -q 'my own edit' "$H/CLAUDE.md"
}
a1_retired_kept() {  # the edited retired command is still there and the installer printed its rm line
  [ -n "$RETIRED" ] || return 0
  grep -q 'my own edit' "$1/home/.claude/commands/sc/$RETIRED.md" \
    && grep -F 'Kept' "$1/install.out" | grep -F "$RETIRED" | grep -qF 'rm '
}
RETIRED=""
sc_a1() {  # a user's edited retired command and edited core file survive the upgrade
  local S=$ROOT/a1
  upgrade_setup "$S"
  act "edit a retired command and CLAUDE.md in the baseline install" a1_edit "$S"
  act "list the files before the upgrade" files_list "$S" before
  upgrade_to_candidate "$S"
  act "list the files after the upgrade" files_list "$S" after
  chk a1_core_file_saved a1_core_saved "$S"
  chk a1_retired_command_kept a1_retired_kept "$S"
}

FOREIGN_HOOK=/opt/foreign-user/my-own-hook.sh
add_foreign_hook() {
  local f=$1/home/.claude/settings.json
  jq --arg c "$FOREIGN_HOOK" '.hooks.PreToolUse = ((.hooks.PreToolUse // []) + [{"matcher":"Bash","hooks":[{"type":"command","command":$c}]}])' "$f" > "$f.new" && mv "$f.new" "$f"
}
foreign_kept() { hooks_of "$1/home/.claude/settings.json" | grep -Fxq "$FOREIGN_HOOK"; }
a2_malformed() {
  mkdir -p "$1/home/.claude" && printf '{ not json' > "$1/home/.claude/settings.json" && cp -p "$1/home/.claude/settings.json" "$1/settings.malformed.orig"
}
a2_untouched() { cmp -s "$1/home/.claude/settings.json" "$1/settings.malformed.orig"; }
a2_saved() { ls "$1"/home/.claude/settings.json.bak.* >/dev/null 2>&1; }
no_trace() { ! grep -q 'Traceback' "$1"; }
sc_a2() {  # a foreign hook survives an upgrade; a malformed settings.json is refused and left as it was
  local S=$ROOT/a2-foreign P=$ROOT/a2-malformed
  upgrade_setup "$S"
  act "add a foreign hook to settings.json" add_foreign_hook "$S"
  act "list the files before the upgrade" files_list "$S" before
  upgrade_to_candidate "$S"
  act "list the files after the upgrade" files_list "$S" after
  chk a2_foreign_hook_kept foreign_kept "$S"
  fresh_candidate "$P"
  act "write a malformed settings.json and keep a copy to compare" a2_malformed "$P"
  EXPECT_RC=1 do_install "$P"
  chk a2_malformed_untouched a2_untouched "$P"
  chk a2_malformed_copy_saved a2_saved "$P"
  chk a2_no_traceback no_trace "$P/install.out"
}

a3_ro_setup() { mkdir -p "$1/home/.claude" && chmod 555 "$1/home/.claude"; }
a3_ro_check() {  # $1 = scenario dir, $2 = exit code of the install
  local n
  n=$(find "$1/home/.claude" -mindepth 1 | wc -l)
  chmod u+w "$1/home/.claude"   # so the folder can be removed afterwards
  [ "$n" = 0 ] || { echo "A3 readonly: $n entries appeared in the read-only folder, so it was not read-only"; return 1; }
  if [ "$2" = 0 ]; then echo "A3 readonly outcome: stayed inside the HOME (exit 0)"; else echo "A3 readonly outcome: failed clean (exit $2, a message and no traceback)"; fi
}
a3_link_setup() { mkdir -p "$1/home/.claude" "$ROOT/a3-link-target" && ln -s "$ROOT/a3-link-target" "$1/home/.claude/commands"; }
a3_link_check() {  # $1 = exit code of the install
  local n
  n=$(find "$ROOT/a3-link-target" -mindepth 1 | wc -l)
  if [ "$n" != 0 ]; then echo "A3 symlink outcome: wrote through the link ($n entries under the link target, which is inside the throwaway root)"
  elif [ "$1" = 0 ]; then echo "A3 symlink outcome: stayed inside the HOME (exit 0)"
  else echo "A3 symlink outcome: failed clean (exit $1, a message and no traceback)"; fi
}
sc_a3() {  # a read-only ~/.claude, and ~/.claude/commands as a symlink elsewhere
  local R=$ROOT/a3-readonly L=$ROOT/a3-symlink rc=0
  fresh_candidate "$R"
  act "make ~/.claude of $R read-only" a3_ro_setup "$R"
  act "list the files before" files_list "$R" before
  NOTRACK=1 do_install "$R"; rc=$?
  act "restore the folder and say which outcome happened" a3_ro_check "$R" "$rc"
  chk a3_readonly_no_traceback no_trace "$R/install.out"
  fresh_candidate "$L"
  act "make ~/.claude/commands of $L a symlink to $ROOT/a3-link-target" a3_link_setup "$L"
  NOTRACK=1 do_install "$L"; rc=$?
  act "say which outcome happened" a3_link_check "$rc"
  chk a3_symlink_no_traceback no_trace "$L/install.out"
}

a4_no_leak() {  # neither fake value is in any file under the throwaway root (counts only)
  local v n=0 hits
  for v in "$A4_GH" "$A4_AK"; do hits=$(grep -rlF -- "$v" "$ROOT" 2>/dev/null | wc -l); n=$((n+hits)); done
  echo "A4 leak scan: files under the throwaway root holding either value: $n"
  [ "$n" = 0 ]
}
sc_a4() {  # the install steps of U1 with the two fake values in the environment of every command
  local S=$ROOT/a4
  fresh_candidate "$S"
  do_install "$S"
  runcap "$S" "$S/list.out" superclaude install --list
  chk counts_fresh counts_ok "$S/list.out" 1
  runcap "$S" "$S/doctor.out" superclaude doctor --verbose
  second_run "$S"
  chk a4_no_leak a4_no_leak
}

sc_install() {  # only the install of U1: the candidate in a throwaway HOME, for the runner of a group row
  local S=$ROOT/inst
  fresh_candidate "$S"
  do_install "$S"
}

# ---- set up, run, verdict ------------------------------------------------------------------------------
cleanup_root() {  # removes only the root this run made
  case "$ROOT" in /tmp/rt-install.????????) ;; *) echo "cleanup: refusing the path $ROOT"; return 1 ;; esac
  [ -d "$ROOT" ] && [ ! -L "$ROOT" ] && [ -O "$ROOT" ] || return 1
  chmod -R u+rwX "$ROOT" 2>/dev/null
  rm -rf -- "$ROOT"
}

if [ "$DRY" = 1 ]; then
  ROOT=$(printf '/tmp/rt-install.%08x' $(( (RANDOM << 15) + RANDOM )))
  echo "PLAN: scenario $SCEN as a dry run: nothing is created, installed or downloaded; each step below is only printed"
  echo "ROOT=$ROOT"
  echo "pinned claude: (dry run: not pinned)"
else
  for t in claude node uv git pipx make jq tar sha256sum timeout awk; do command -v "$t" >/dev/null 2>&1 || red "tool-missing:$t"; done
  ROOT=$(mktemp -d /tmp/rt-install.XXXXXXXX) || red "mktemp"
  [ -n "$ROOT" ] && [ -d "$ROOT" ] || red "root-not-a-directory"
  echo "ROOT=$ROOT"
  NODE_BIN=$(command -v node); UV_BIN=$(command -v uv); GIT_BIN=$(command -v git)
  PIPX_BIN=$(command -v pipx); MAKE_BIN=$(command -v make)
  # Pin a private copy of the claude binary: Claude Code's updater replaces the shared one every few minutes,
  # and an installer that calls claude at that moment fails. The copy is checked by running it (in a throwaway HOME).
  mkdir -p "$ROOT/claude-pin" "$ROOT/pin-home"
  CLAUDE_SRC=$(readlink -f "$(command -v claude)")
  for i in 1 2 3 4 5; do
    cp "$CLAUDE_SRC" "$ROOT/claude-pin/claude" 2>/dev/null && chmod +x "$ROOT/claude-pin/claude" \
      && env -i HOME="$ROOT/pin-home" PATH=/usr/bin:/bin "$ROOT/claude-pin/claude" --version >/dev/null 2>&1 && break
    sleep 3; CLAUDE_SRC=$(readlink -f "$(command -v claude)")
  done
  CLAUDE_BIN=$ROOT/claude-pin/claude
  if V=$(env -i HOME="$ROOT/pin-home" PATH=/usr/bin:/bin "$CLAUDE_BIN" --version 2>&1); then echo "pinned claude: $V"; else echo "pinned claude: FAILED ($V)"; FAILS="$FAILS claude_pin"; fi
  echo "=== real-home baseline $(date -u +%FT%TZ)"
  real_state > "$ROOT/before.txt"; cat "$ROOT/before.txt"
fi

case "$SCEN" in
  U1) sc_u1 ;; U2) sc_u2 ;; U3) sc_u3 ;; A1) sc_a1 ;; A2) sc_a2 ;; A3) sc_a3 ;; A4) sc_a4 ;; INSTALL) sc_install ;;
esac

if [ "$DRY" = 1 ]; then
  DONE=1
  echo "REAL_HOME_UNCHANGED (dry run: not measured)"
  echo "RESULT: GREEN (dry run: nothing was installed)"
  exit 0
fi

echo "=== real-home after"; real_state > "$ROOT/after.txt"; cat "$ROOT/after.txt"
if cmp -s "$ROOT/before.txt" "$ROOT/after.txt"; then echo "REAL_HOME_UNCHANGED"
else echo "REAL_HOME_CHANGED"; diff "$ROOT/before.txt" "$ROOT/after.txt"; FAILS="$FAILS real_home"; fi

DONE=1
if [ -n "$FAILS" ]; then
  echo "kept for inspection: $ROOT (remove it with its literal path)"
  echo "RESULT: RED:$FAILS"; exit 1
fi
if [ "$SCEN" = A4 ]; then echo "kept: $ROOT (row A4 greps it; remove it with its literal path)"
elif [ "$SCEN" = INSTALL ]; then echo "kept: $ROOT (the caller uses the install; remove it with its literal path)"
elif cleanup_root; then echo "cleanup: removed $ROOT"
else echo "kept: $ROOT (it could not be removed; remove it with its literal path)"; fi
echo "RESULT: GREEN"; exit 0
