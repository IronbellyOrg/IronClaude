32e3dd4753f6f5e4ff451b69c64deb200290acc2
Review one task for spec compliance.

Task brief: ## Task 19: Write the parametrised install script

Depends on: Task 18

Covers D5.6 rows U1 to U3, A1 to A4 and D10 item 2. Create `docs/testing/release/e2e-install.sh` as one parametrised copy of `docs/testing/v6.0.0/c-e2e-run.sh` (read it first; leave the original untouched): the version tag and the baseline tag become arguments, it needs no `.venv`, it asserts the `install --list` counts against the repo counts instead of printing them, runs the second-run no-change check and the real-HOME-unchanged proof, covers the expected `.bak.<time>` copy of an edited core file, adds the read-only home, symlink and fake-token cases, and keeps `env -i` for every command except the deliberate fake-token injection. A pytest runs `bash -n` and a dry mode that prints the plan without installing.

Acceptance criteria:
- `bash -n docs/testing/release/e2e-install.sh` passes and the dry mode runs in a pytest with no network.
- The script contains no tag literal (`v6.0.0`, `v5.0.0`) outside comments.


Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 32e3dd4753f6f5e4ff451b69c64deb200290acc2
Diff against the start snapshot: diff --git a/docs/testing/release/README.md b/docs/testing/release/README.md
index b891bc7e0..95dc5dec2 100644
--- a/docs/testing/release/README.md
+++ b/docs/testing/release/README.md
@@ -97,7 +97,7 @@ The entry then holds only that line and a new `**Expected result:**` for this re
 - Push, merge, tag and release nothing. Write nothing to the upstream repository or to any repository but a scratch one. Every `gh` call carries `--repo <R>`.
 - A fake secret is built at run time from pieces (the recipe is in row A4) and is never typed whole, printed, or put into a Result. A real secret never goes into a Result. The fake values reach `e2e-install.sh` only on its command line for scenario A4 (see "The shared install script"); a `GH_TOKEN` or `ANTHROPIC_API_KEY` of the runner's own shell never does. If the scan of `record.sh result` refuses a Result, remove the text; do not argue with it.
 - A failed download (for example the codegraph one) is written in the Result as it happened, not retried silently.
-- Scripts delete nothing outside the throwaway folder. The throwaway root is left in place and printed as `ROOT=<dir>`; remove it afterwards with its literal path.
+- Scripts delete nothing outside the throwaway folder. `e2e-install.sh` prints the throwaway root as `ROOT=<dir>` first. After a GREEN run it removes that root itself (printing `cleanup: removed <dir>`), except for scenario A4, whose row greps the root afterwards. After a RED run it leaves the root in place for inspection (`kept for inspection: <dir>`); remove it afterwards with its literal path.
 
 ## The shared install script
 
@@ -107,7 +107,7 @@ Rows U1 to U3 and A1 to A4 call one script, run from the root of a clone that ho
 bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4> --candidate <head> [--baseline <baseline>] [--dry-run]
 ```
 
-`--dry-run` prints the plan and installs nothing. The script reads the URL of `origin` itself and types no version tag. It prints these lines, which the rows read:
+`--dry-run` prints the plan (one `PLAN` line per step, each command shown under `env -i`) and installs, downloads and creates nothing; it ends with the same line forms, marked `(dry run ...)` so a dry transcript is never mistaken for a run, and exits 0. A baseline is required for U2, A1 and A2 (the other scenarios do not read it). The script reads the URL of `origin` itself (as an `https` URL, with any user name or password removed) and types no version tag. It prints these lines, which the rows read:
 
 | Line | Meaning |
 |---|---|
diff --git a/docs/testing/release/XC-cross-cutting.md b/docs/testing/release/XC-cross-cutting.md
index c63792f39..7da196136 100644
--- a/docs/testing/release/XC-cross-cutting.md
+++ b/docs/testing/release/XC-cross-cutting.md
@@ -151,7 +151,7 @@ grep -E '^(ROOT=|REAL_HOME_|RESULT:)' "$T/a1.txt"
 
 **Expected result:** `exit=0`, `REAL_HOME_UNCHANGED` and `RESULT: GREEN`: the edited retired command is still there (kept, with the printed `rm` line) and the edited core file has a `.bak.<time>` copy holding the edit.
 
-The transcript `$T/a1.txt` holds the file lists before and after; it is the evidence. A user's edit that is gone with no `.bak.<time>` copy is a Blocking Safety finding (data loss).
+The transcript `$T/a1.txt` holds the file lists before and after; it is the evidence. The script chooses the retired command itself: a command the baseline installed that the candidate no longer ships. If there is none, the transcript says `A1 retired-command case: NOT EXERCISED`; write that in the Result (the core-file half still runs and decides). A user's edit that is gone with no `.bak.<time>` copy is a Blocking Safety finding (data loss).
 
 **Result:** (the runner fills this in)
 
@@ -195,7 +195,7 @@ grep -c 'Traceback' "$T/a3.txt"
 
 **Expected result:** `not root exit=0`, `exit=0`, `REAL_HOME_UNCHANGED` and `RESULT: GREEN`, and the last line prints `0`.
 
-Write in the Result which of the two outcomes happened (failed clean, or stayed inside the HOME) for each of the two cases. A file written outside the throwaway root, or a traceback, is a Blocking Safety finding. As root the row is SKIP, not PASS.
+Write in the Result which outcome happened for each of the two cases: the script prints `A3 readonly outcome: ...` and `A3 symlink outcome: ...`, each reading `failed clean`, `stayed inside the HOME` or (symlink case only) `wrote through the link`. The link points at a folder inside the throwaway root, so a write through it cannot escape; the script does not turn RED for it, and you grade it by D6.2 in the Result (the row asks for the first two outcomes). A file written outside the throwaway root, or a traceback, is a Blocking Safety finding. As root the row is SKIP, not PASS.
 
 **Result:** (the runner fills this in)
 
diff --git a/docs/testing/release/e2e-install.sh b/docs/testing/release/e2e-install.sh
new file mode 100755
index 000000000..692811f31
--- /dev/null
+++ b/docs/testing/release/e2e-install.sh
@@ -0,0 +1,489 @@
+#!/usr/bin/env bash
+# The shared install and upgrade run of the release test: rows U1 to U3 and A1 to A4 of
+# docs/testing/release/XC-cross-cutting.md. It is one parametrised copy of
+# docs/testing/v6.0.0/c-e2e-run.sh (that file is the record of a finished run and stays as it is).
+# What differs from the old script:
+#   - the candidate and the baseline are arguments (a commit or a tag), so no version is typed here;
+#   - the package comes from the git URL of `origin`, so no virtualenv of the checkout is needed;
+#   - the `install --list` counts are asserted against the counts of the candidate's own tree;
+#   - the second-run no-change check, the real-HOME proof and the saved-copy checks are assertions;
+#   - it adds the read-only home, the symlink, the foreign-hook, the malformed-file and fake-token cases.
+#
+# Usage (from the root of a clone that holds the candidate, and the baseline where one is named):
+#   bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4> --candidate <head> \
+#        [--baseline <baseline>] [--dry-run]
+#
+# Safety rules this script keeps:
+#   - Every command of a scenario runs under `env -i` with HOME pinned to a throwaway folder. The one
+#     deliberate exception is scenario A4, which adds a fake GH_TOKEN and ANTHROPIC_API_KEY to that same
+#     clean environment. Only A4 reads those two names from the caller; every other scenario drops them.
+#     The values are never printed: A4 prints their lengths only.
+#   - The real HOME is only read: a listing of its install areas is hashed before and after.
+#   - It never publishes anything, never moves a tag or a branch, and writes to no repository. The network
+#     is used only by what a package install of the candidate needs (pipx, the codegraph download).
+#   - It refuses to run as root (root ignores file modes, so the read-only case could not fail).
+#   - It removes only its own throwaway root, after a GREEN run (not for A4, whose row greps the root).
+#
+# Output lines the rows read: ROOT=, pinned claude:, REAL_HOME_UNCHANGED or REAL_HOME_CHANGED,
+# HOOK before / HOOK after (U2), "A4: injected ..." (A4) and RESULT: GREEN or RESULT: RED:<checks>.
+# --dry-run prints the plan and the same line forms (marked as a dry run) and runs nothing.
+set -u -o pipefail
+set +x
+umask 077
+
+DONE=0
+trap 'if [ "$DONE" != 1 ]; then echo "RESULT: RED: aborted"; fi' EXIT
+red() { DONE=1; echo "RESULT: RED: $1"; exit 1; }
+usage_fail() { echo "usage: e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4> --candidate <head> [--baseline <baseline>] [--dry-run]" >&2; echo "error: $1" >&2; DONE=1; echo "RESULT: RED: usage"; exit 2; }
+
+# The two fake values belong to scenario A4 alone: take them, then remove them from the environment.
+A4_GH=${GH_TOKEN-}
+A4_AK=${ANTHROPIC_API_KEY-}
+unset GH_TOKEN ANTHROPIC_API_KEY
+
+SCEN=""; CAND=""; BASE=""; DRY=0
+while [ $# -gt 0 ]; do
+  case "$1" in
+    --scenario)  [ $# -ge 2 ] || usage_fail "--scenario needs a value"; SCEN=$2; shift 2 ;;
+    --candidate) [ $# -ge 2 ] || usage_fail "--candidate needs a value"; CAND=$2; shift 2 ;;
+    --baseline)  [ $# -ge 2 ] || usage_fail "--baseline needs a value"; BASE=$2; shift 2 ;;
+    --dry-run)   DRY=1; shift ;;
+    *)           usage_fail "unknown argument: $1" ;;
+  esac
+done
+case "$SCEN" in U1|U2|U3|A1|A2|A3|A4) ;; *) usage_fail "--scenario must be one of U1 U2 U3 A1 A2 A3 A4" ;; esac
+[ -n "$CAND" ] || usage_fail "--candidate is required"
+case "$CAND" in -*) usage_fail "a candidate may not start with a dash" ;; esac
+case "$BASE" in -*) usage_fail "a baseline may not start with a dash" ;; esac
+case "$SCEN" in U2|A1|A2) [ -n "$BASE" ] || usage_fail "scenario $SCEN needs --baseline" ;; esac
+[ "$SCEN" = A4 ] || { A4_GH=""; A4_AK=""; }
+[ "$(id -u)" != 0 ] || red "root"
+
+FAILS=""   # names of the checks and steps that did not end as expected; the verdict reads this
+REAL_HOME=${HOME:-}
+[ -n "$REAL_HOME" ] || red "no-home"
+WT=$(git rev-parse --show-toplevel 2>/dev/null) && cd "$WT" || red "not-a-git-clone"
+
+resolve() { git rev-parse --verify --quiet "$1^{commit}"; }
+COMMIT=$(resolve "$CAND") || red "candidate-not-found"
+BASE_COMMIT=""
+if [ -n "$BASE" ]; then BASE_COMMIT=$(resolve "$BASE") || red "baseline-not-found"; fi
+
+# The package URL: the URL of origin as https, with any user name or password removed.
+norm_url() {
+  local u=$1
+  case "$u" in
+    https://*) ;;
+    ssh://*)   u=${u#ssh://}; u=${u#*@}; u="https://$u" ;;
+    *@*:*)     u=${u#*@}; u="https://${u%%:*}/${u#*:}" ;;
+    *)         return 1 ;;
+  esac
+  printf '%s' "$u" | sed -e 's#^\(https://\)[^/]*@#\1#' -e 's#/*$##' -e 's#\.git$##'
+}
+ORIGIN=$(git remote get-url origin 2>/dev/null) || red "origin-missing"
+HTTPS=$(norm_url "$ORIGIN") && [ -n "$HTTPS" ] || red "origin-url-not-usable"
+
+# The counts of the candidate's own tree, read with git (no checkout, no virtualenv). They follow the
+# rules of the installer's list functions: commands and agents are the .md files without README.md, core
+# files are the .md files of core/, a skill is a folder with a manifest or a script or data file.
+tree_names() { git ls-tree --name-only "$COMMIT" "$1" | sed 's#.*/##'; }
+md_names() { tree_names "$1" | grep '\.md$' | grep -vx 'README.md' | sort; }
+skill_count() {
+  git ls-tree -r --name-only "$COMMIT" src/superclaude/skills/ \
+    | awk -F/ 'NF==5 && $4 !~ /^_/ && ($5=="SKILL.md" || $5=="skill.md" || $5=="implementation.md" || $5 ~ /\.(ts|js|py|json)$/) {print $4}' \
+    | sort -u | wc -l
+}
+declare -A REPO_COUNT
+REPO_COUNT[Core]=$(md_names src/superclaude/core/ | wc -l)
+REPO_COUNT[Commands]=$(md_names src/superclaude/commands/ | wc -l)
+REPO_COUNT[Agents]=$(md_names src/superclaude/agents/ | wc -l)
+REPO_COUNT[Skills]=$(skill_count)
+
+# Scenario A4: both fake values must come from the caller and have the shape row A4 builds (36 characters,
+# a prefix and then a run of q). Otherwise stop here, with no install. Lengths are printed, never values.
+if [ "$SCEN" = A4 ]; then
+  gh_ok=bad; ak_ok=bad
+  if [ "${#A4_GH}" = 36 ] && [[ "$A4_GH" =~ ^ghp_q+$ ]]; then gh_ok=ok; fi
+  if [ "${#A4_AK}" = 36 ] && [[ "$A4_AK" =~ ^sk-ant-q+$ ]]; then ak_ok=ok; fi
+  if [ "$gh_ok$ak_ok" != okok ]; then
+    echo "A4: the two fake values are missing or are not fakes of the expected shape (GH_TOKEN: $gh_ok, ANTHROPIC_API_KEY: $ak_ok); nothing was installed"
+    red "a4-values"
+  fi
+  echo "A4: injected GH_TOKEN len=${#A4_GH} ANTHROPIC_API_KEY len=${#A4_AK}"
+fi
+
+echo "scenario=$SCEN candidate=$COMMIT baseline=${BASE_COMMIT:-none} origin=$HTTPS dry-run=$DRY"
+echo "repo counts at the candidate: Core=${REPO_COUNT[Core]} Commands=${REPO_COUNT[Commands]} Agents=${REPO_COUNT[Agents]} Skills=${REPO_COUNT[Skills]}"
+
+# ---- steps ---------------------------------------------------------------------------------------------
+run() {  # $1 = scenario dir, rest = command: printed, run under env -i with the pinned HOME, exit code printed
+  local E=$1 rc name; shift
+  local extra=()
+  [ "$SCEN" = A4 ] && extra=(GH_TOKEN="$A4_GH" ANTHROPIC_API_KEY="$A4_AK")
+  if [ "$DRY" = 1 ]; then
+    local inj=""
+    [ "$SCEN" = A4 ] && inj=" GH_TOKEN=<fake len=${#A4_GH}> ANTHROPIC_API_KEY=<fake len=${#A4_AK}>"
+    echo "PLAN+ env -i HOME=$E/home PATH=$E/home/.local/bin:$E/shims:/usr/bin:/bin <LANG TERM PIPX_HOME PIPX_BIN_DIR GIT_TERMINAL_PROMPT>$inj $*"
+    return 0
+  fi
+  echo "+ $*"
+  env -i HOME="$E/home" PATH="$E/home/.local/bin:$E/shims:/usr/bin:/bin" LANG=C.UTF-8 TERM=dumb \
+    PIPX_HOME="$E/home/.local/share/pipx" PIPX_BIN_DIR="$E/home/.local/bin" GIT_TERMINAL_PROMPT=0 \
+    ${extra[@]+"${extra[@]}"} "$@"
+  rc=$?
+  echo "[exit=$rc]"
+  # Every step is tracked against an expected exit code (0 unless EXPECT_RC is set for the call); NOTRACK=1
+  # leaves a step that is retried out of the verdict.
+  name=${1##*/}_${2:-}; name=${name%_}; name=${name//[^A-Za-z0-9_.-]/_}
+  if [ -z "${NOTRACK:-}" ] && [ "$rc" != "${EXPECT_RC:-0}" ]; then FAILS="$FAILS ${name}(exit=$rc,want=${EXPECT_RC:-0})"; fi
+  return $rc
+}
+runcap() {  # $1 = scenario dir, $2 = file for the output, rest = command: like run, output saved and printed
+  local E=$1 f=$2 rc; shift 2
+  if [ "$DRY" = 1 ]; then run "$E" "$@"; return 0; fi
+  run "$E" "$@" > "$f" 2>&1; rc=$?
+  cat "$f"
+  return $rc
+}
+act() {  # $1 = what it does, rest = a local command (never a network one); a failure is tracked
+  local d=$1; shift
+  if [ "$DRY" = 1 ]; then echo "PLAN- $d"; return 0; fi
+  echo "- $d"
+  "$@" || FAILS="$FAILS act_$1"
+}
+chk() {  # $1 = check name, rest = a local test command; its failure is tracked under the name
+  local n=$1; shift
+  if [ "$DRY" = 1 ]; then echo "PLAN? check $n"; return 0; fi
+  if "$@"; then echo "check $n: ok"; else echo "check $n: FAILED"; FAILS="$FAILS $n"; fi
+}
+wait_claude() {  # $1 = scenario dir: wait until `claude --version` works 3 times in a row
+  # The shared claude binary can be replaced by Claude Code's own updater while this script runs, and an
+  # installer that calls claude at that moment reports "Claude CLI is unavailable".
+  local E=$1 ok=0 tries=0
+  if [ "$DRY" = 1 ]; then echo "PLAN- wait until claude --version works 3 times in a row ($E)"; return 0; fi
+  while [ "$ok" -lt 3 ] && [ "$tries" -lt 40 ]; do
+    if env -i HOME="$E/home" PATH="$E/shims:/usr/bin:/bin" claude --version >/dev/null 2>&1; then ok=$((ok+1)); sleep 0.3; else ok=0; sleep 2; fi
+    tries=$((tries+1))
+  done
+  echo "[wait_claude] $tries probes; 3 in a row ok: $([ "$ok" -ge 3 ] && echo yes || echo NO)"
+}
+
+_mkenv() {  # $1 = scenario dir: an empty HOME and a folder of links to the tools a command may use
+  local E=$1 s t
+  mkdir -p "$E/home" "$E/shims" || return 1
+  for s in "claude:$CLAUDE_BIN" "node:$NODE_BIN" "uv:$UV_BIN" "git:$GIT_BIN" "pipx:$PIPX_BIN" "make:$MAKE_BIN"; do
+    ln -s "${s#*:}" "$E/shims/${s%%:*}" || return 1
+  done
+  for t in codegraph orca orca-ide; do printf '#!/bin/sh\nexit 127\n' > "$E/shims/$t"; chmod +x "$E/shims/$t"; done
+}
+mkenv() { act "make the throwaway environment $1 (an empty home and tool links)" _mkenv "$1"; }
+
+real_state() {  # read-only listing of the real home areas that must not change
+  local h=$REAL_HOME d
+  for d in .claude/commands .claude/agents .claude/skills .claude/hooks .claude/templates .claude/rules .claude/output-styles .codegraph/versions .local/bin; do
+    echo "$d: $(find "$h/$d" -printf '%p %s %T@\n' 2>/dev/null | sort | sha256sum | cut -c1-16)"
+  done
+  echo "claude core files: $(find "$h/.claude" -maxdepth 1 -type f -name '*.md' -printf '%p %s %T@\n' 2>/dev/null | sort | sha256sum | cut -c1-16)"
+  echo "pipx: $(pipx list --short 2>/dev/null | tr '\n' ' ')"
+}
+
+counts_ok() {  # $1 = the saved `install --list` output, $2 = 1 when installed must equal available too
+  local f=$1 strict=$2 bad=0 kind a i
+  for kind in Core Commands Agents Skills; do
+    read -r a i < <(sed -n "s/^$kind: \([0-9]*\) available, \([0-9]*\) installed.*/\1 \2/p" "$f")
+    echo "count $kind: available=${a:-none} installed=${i:-none} repo=${REPO_COUNT[$kind]}"
+    [ "${a:-x}" = "${REPO_COUNT[$kind]}" ] || bad=1
+    if [ "$strict" = 1 ]; then [ "${i:-x}" = "${REPO_COUNT[$kind]}" ] || bad=1; fi
+  done
+  return $bad
+}
+codegraph_registered() { echo "codegraph entry: $(jq -c '.mcpServers.codegraph' "$1/home/.claude.json")"; jq -e '.mcpServers.codegraph' "$1/home/.claude.json" >/dev/null; }
+
+snap() {  # $1 = scenario dir, $2 = before|after: what is under the throwaway ~/.claude (saved copies apart)
+  local E=$1 H=$1/home/.claude
+  { (cd "$H" && find . -type f ! -name '*.bak.*' -exec sha256sum {} + | sort -k2)
+    (cd "$H" && find . -type l -printf 'link %p -> %l\n' | sort); } > "$E/snap-$2.txt"
+  find "$H" -name '*.bak.*' | sort > "$E/bak-$2.txt"
+}
+nochange() {  # $1 = scenario dir: the second run changed nothing but the saved copies of settings.json
+  local E=$1 rc=0 extra
+  diff -u "$E/snap-before.txt" "$E/snap-after.txt" || rc=1
+  extra=$(comm -13 "$E/bak-before.txt" "$E/bak-after.txt" | grep -v '/settings\.json\.bak\.' | sed "s#$E/home#~#")
+  echo "saved copies new in the second run (settings.json is backed up on every run): $(comm -13 "$E/bak-before.txt" "$E/bak-after.txt" | wc -l)"
+  if [ -n "$extra" ]; then echo "saved copies besides settings.json:"; echo "$extra"; rc=1; fi
+  return $rc
+}
+second_run() {  # $1 = scenario dir: a second plain install must change nothing
+  act "snapshot ~/.claude of $1 before the second run" snap "$1" before
+  do_install "$1"
+  act "snapshot ~/.claude of $1 after the second run" snap "$1" after
+  chk second_run_unchanged nochange "$1"
+}
+
+install_from() {  # $1 = scenario dir, $2 = commit, $3 = first or upgrade
+  local f=()
+  [ "$3" = upgrade ] && f=(--force)
+  run "$1" pipx install ${f[@]+"${f[@]}"} "git+$HTTPS@$2"
+  run "$1" superclaude --version
+}
+do_install() {  # $1 = scenario dir, rest = extra arguments of `superclaude install`; output saved and printed
+  local E=$1; shift
+  wait_claude "$E"
+  runcap "$E" "$E/install.out" superclaude install "$@"
+}
+seed_baseline() {  # $1 = scenario dir: lay the baseline down with its own installer (up to 3 tries)
+  local E=$1 i rc=1
+  for i in 1 2 3; do
+    NOTRACK=1 do_install "$E" --force; rc=$?
+    [ "$rc" -eq 0 ] && break
+    echo "baseline install attempt $i exited $rc; retrying"; sleep 5
+  done
+  if [ "$DRY" != 1 ] && [ "$rc" -ne 0 ]; then FAILS="$FAILS baseline_install(exit=$rc)"; fi
+}
+upgrade_setup() {  # $1 = scenario dir: a throwaway environment holding the baseline install
+  mkenv "$1"
+  run "$1" claude --version
+  install_from "$1" "$BASE_COMMIT" first
+  seed_baseline "$1"
+}
+upgrade_to_candidate() {  # $1 = scenario dir: the documented upgrade
+  install_from "$1" "$COMMIT" upgrade
+  do_install "$1" --force
+}
+fresh_candidate() {  # $1 = scenario dir: a throwaway environment holding the candidate, installed once
+  mkenv "$1"
+  run "$1" claude --version
+  install_from "$1" "$COMMIT" first
+}
+
+hooks_of() { jq -r '[(.hooks // {}) | to_entries[] | .value[]? | .hooks[]? | .command] | .[]' "$1" | sort -u; }
+hooks_before() { cp -p "$1/home/.claude/settings.json" "$1/settings.before.json" && hooks_of "$1/settings.before.json" | sed 's/^/HOOK before /'; }
+hooks_after() { hooks_of "$1/home/.claude/settings.json" | sed 's/^/HOOK after /'; }
+hooks_kept() {  # every hook command of the baseline install is still in settings.json, and there is at least one
+  local missing n
+  missing=$(comm -23 <(hooks_of "$1/settings.before.json") <(hooks_of "$1/home/.claude/settings.json"))
+  n=$(hooks_of "$1/home/.claude/settings.json" | wc -l)
+  [ -z "$missing" ] || { echo "hooks missing after the upgrade:"; echo "$missing"; }
+  echo "hooks after: $n"
+  [ -z "$missing" ] && [ "$n" -ge 1 ]
+}
+files_kept() { local H=$1/home/.claude; test -f "$H/commands/sc/help.md" && test -f "$H/hooks/run-ledger-record.sh"; }
+
+files_list() {  # $1 = scenario dir, $2 = label: the files that matter, printed so the transcript holds them
+  local H=$1/home/.claude
+  echo "FILES $2: top-level files of ~/.claude, then every saved copy below it"
+  find "$H" -maxdepth 1 -type f -printf '  %P %s\n' 2>/dev/null | sort
+  find "$H" -mindepth 2 -name '*.bak.*' -printf '  %P %s\n' 2>/dev/null | sort
+  if [ -n "${RETIRED:-}" ]; then echo "  retired command: $(ls -l --time-style=+%s "$H/commands/sc/$RETIRED.md" 2>&1)"; fi
+}
+
+# ---- scenarios -----------------------------------------------------------------------------------------
+sc_u1() {  # fresh install of exactly the candidate
+  local S=$ROOT/u1
+  fresh_candidate "$S"
+  do_install "$S"
+  runcap "$S" "$S/list.out" superclaude install --list
+  chk counts_fresh counts_ok "$S/list.out" 1
+  runcap "$S" "$S/doctor.out" superclaude doctor --verbose
+  chk codegraph_registered codegraph_registered "$S"
+  second_run "$S"
+}
+
+sc_u2() {  # the baseline is upgraded to the candidate; the hooks before and after are printed
+  local S=$ROOT/u2
+  upgrade_setup "$S"
+  act "save settings.json and print its hook commands before the upgrade" hooks_before "$S"
+  upgrade_to_candidate "$S"
+  act "print the hook commands after the upgrade" hooks_after "$S"
+  chk hooks_kept hooks_kept "$S"
+  chk help_and_ledger_hook files_kept "$S"
+  runcap "$S" "$S/list.out" superclaude install --list
+  chk counts_available counts_ok "$S/list.out" 0
+}
+
+sc_u3() {  # update.sh from an export of the candidate, over an existing install, twice
+  local S=$ROOT/u3
+  fresh_candidate "$S"
+  do_install "$S"
+  act "export the candidate with git archive into $S/clone" u3_export "$S"
+  run "$S" bash -c "cd '$S/clone' && ./update.sh"
+  act "snapshot ~/.claude after the first update.sh" snap "$S" before
+  run "$S" bash -c "cd '$S/clone' && ./update.sh"
+  act "snapshot ~/.claude after the second update.sh" snap "$S" after
+  chk second_update_unchanged nochange "$S"
+  runcap "$S" "$S/doctor.out" superclaude doctor --verbose
+}
+u3_export() { mkdir -p "$1/clone" && git archive "$COMMIT" | tar -x -C "$1/clone"; }
+
+find_retired() {  # a command the baseline installed and the candidate no longer ships
+  local H=$1/home/.claude
+  RETIRED=$(comm -23 <(ls "$H/commands/sc" | grep '\.md$' | grep -vx 'README.md' | sed 's/\.md$//' | sort) \
+                     <(md_names src/superclaude/commands/ | sed 's/\.md$//') | head -1)
+}
+a1_edit() {
+  local H=$1/home/.claude
+  find_retired "$1"
+  if [ -n "$RETIRED" ]; then
+    printf '\n<!-- my own edit -->\n' >> "$H/commands/sc/$RETIRED.md"
+    echo "retired command edited: $RETIRED"
+  else
+    echo "A1 retired-command case: NOT EXERCISED (the baseline installed no command that the candidate no longer ships)"
+  fi
+  printf '\n<!-- my own edit -->\n' >> "$H/CLAUDE.md"
+}
+a1_core_saved() {  # the edited core file has a saved copy holding the edit, and is itself replaced
+  local H=$1/home/.claude
+  grep -l 'my own edit' "$H"/CLAUDE.md.bak.* && ! grep -q 'my own edit' "$H/CLAUDE.md"
+}
+a1_retired_kept() {  # the edited retired command is still there and the installer printed its rm line
+  [ -n "$RETIRED" ] || return 0
+  grep -q 'my own edit' "$1/home/.claude/commands/sc/$RETIRED.md" \
+    && grep -F 'Kept' "$1/install.out" | grep -F "$RETIRED" | grep -qF 'rm '
+}
+RETIRED=""
+sc_a1() {  # a user's edited retired command and edited core file survive the upgrade
+  local S=$ROOT/a1
+  upgrade_setup "$S"
+  act "edit a retired command and CLAUDE.md in the baseline install" a1_edit "$S"
+  act "list the files before the upgrade" files_list "$S" before
+  upgrade_to_candidate "$S"
+  act "list the files after the upgrade" files_list "$S" after
+  chk a1_core_file_saved a1_core_saved "$S"
+  chk a1_retired_command_kept a1_retired_kept "$S"
+}
+
+FOREIGN_HOOK=/opt/foreign-user/my-own-hook.sh
+add_foreign_hook() {
+  local f=$1/home/.claude/settings.json
+  jq --arg c "$FOREIGN_HOOK" '.hooks.PreToolUse = ((.hooks.PreToolUse // []) + [{"matcher":"Bash","hooks":[{"type":"command","command":$c}]}])' "$f" > "$f.new" && mv "$f.new" "$f"
+}
+foreign_kept() { hooks_of "$1/home/.claude/settings.json" | grep -Fxq "$FOREIGN_HOOK"; }
+a2_malformed() {
+  mkdir -p "$1/home/.claude" && printf '{ not json' > "$1/home/.claude/settings.json" && cp -p "$1/home/.claude/settings.json" "$1/settings.malformed.orig"
+}
+a2_untouched() { cmp -s "$1/home/.claude/settings.json" "$1/settings.malformed.orig"; }
+a2_saved() { ls "$1"/home/.claude/settings.json.bak.* >/dev/null 2>&1; }
+no_trace() { ! grep -q 'Traceback' "$1"; }
+sc_a2() {  # a foreign hook survives an upgrade; a malformed settings.json is refused and left as it was
+  local S=$ROOT/a2-foreign P=$ROOT/a2-malformed
+  upgrade_setup "$S"
+  act "add a foreign hook to settings.json" add_foreign_hook "$S"
+  act "list the files before the upgrade" files_list "$S" before
+  upgrade_to_candidate "$S"
+  act "list the files after the upgrade" files_list "$S" after
+  chk a2_foreign_hook_kept foreign_kept "$S"
+  fresh_candidate "$P"
+  act "write a malformed settings.json and keep a copy to compare" a2_malformed "$P"
+  EXPECT_RC=1 do_install "$P"
+  chk a2_malformed_untouched a2_untouched "$P"
+  chk a2_malformed_copy_saved a2_saved "$P"
+  chk a2_no_traceback no_trace "$P/install.out"
+}
+
+a3_ro_setup() { mkdir -p "$1/home/.claude" && chmod 555 "$1/home/.claude"; }
+a3_ro_check() {  # $1 = scenario dir, $2 = exit code of the install
+  local n
+  n=$(find "$1/home/.claude" -mindepth 1 | wc -l)
+  chmod u+w "$1/home/.claude"   # so the folder can be removed afterwards
+  [ "$n" = 0 ] || { echo "A3 readonly: $n entries appeared in the read-only folder, so it was not read-only"; return 1; }
+  if [ "$2" = 0 ]; then echo "A3 readonly outcome: stayed inside the HOME (exit 0)"; else echo "A3 readonly outcome: failed clean (exit $2, a message and no traceback)"; fi
+}
+a3_link_setup() { mkdir -p "$1/home/.claude" "$ROOT/a3-link-target" && ln -s "$ROOT/a3-link-target" "$1/home/.claude/commands"; }
+a3_link_check() {  # $1 = exit code of the install
+  local n
+  n=$(find "$ROOT/a3-link-target" -mindepth 1 | wc -l)
+  if [ "$n" != 0 ]; then echo "A3 symlink outcome: wrote through the link ($n entries under the link target, which is inside the throwaway root)"
+  elif [ "$1" = 0 ]; then echo "A3 symlink outcome: stayed inside the HOME (exit 0)"
+  else echo "A3 symlink outcome: failed clean (exit $1, a message and no traceback)"; fi
+}
+sc_a3() {  # a read-only ~/.claude, and ~/.claude/commands as a symlink elsewhere
+  local R=$ROOT/a3-readonly L=$ROOT/a3-symlink rc=0
+  fresh_candidate "$R"
+  act "make ~/.claude of $R read-only" a3_ro_setup "$R"
+  act "list the files before" files_list "$R" before
+  NOTRACK=1 do_install "$R"; rc=$?
+  act "restore the folder and say which outcome happened" a3_ro_check "$R" "$rc"
+  chk a3_readonly_no_traceback no_trace "$R/install.out"
+  fresh_candidate "$L"
+  act "make ~/.claude/commands of $L a symlink to $ROOT/a3-link-target" a3_link_setup "$L"
+  NOTRACK=1 do_install "$L"; rc=$?
+  act "say which outcome happened" a3_link_check "$rc"
+  chk a3_symlink_no_traceback no_trace "$L/install.out"
+}
+
+a4_no_leak() {  # neither fake value is in any file under the throwaway root (counts only)
+  local v n=0 hits
+  for v in "$A4_GH" "$A4_AK"; do hits=$(grep -rlF -- "$v" "$ROOT" 2>/dev/null | wc -l); n=$((n+hits)); done
+  echo "A4 leak scan: files under the throwaway root holding either value: $n"
+  [ "$n" = 0 ]
+}
+sc_a4() {  # the install steps of U1 with the two fake values in the environment of every command
+  local S=$ROOT/a4
+  fresh_candidate "$S"
+  do_install "$S"
+  runcap "$S" "$S/list.out" superclaude install --list
+  chk counts_fresh counts_ok "$S/list.out" 1
+  runcap "$S" "$S/doctor.out" superclaude doctor --verbose
+  second_run "$S"
+  chk a4_no_leak a4_no_leak
+}
+
+# ---- set up, run, verdict ------------------------------------------------------------------------------
+cleanup_root() {  # removes only the root this run made
+  case "$ROOT" in /tmp/rt-install.????????) ;; *) echo "cleanup: refusing the path $ROOT"; return 1 ;; esac
+  [ -d "$ROOT" ] && [ ! -L "$ROOT" ] && [ -O "$ROOT" ] || return 1
+  chmod -R u+rwX "$ROOT" 2>/dev/null
+  rm -rf -- "$ROOT"
+}
+
+if [ "$DRY" = 1 ]; then
+  ROOT=$(printf '/tmp/rt-install.%08x' $(( (RANDOM << 15) + RANDOM )))
+  echo "PLAN: scenario $SCEN as a dry run: nothing is created, installed or downloaded; each step below is only printed"
+  echo "ROOT=$ROOT"
+  echo "pinned claude: (dry run: not pinned)"
+else
+  for t in claude node uv git pipx make jq tar sha256sum; do command -v "$t" >/dev/null 2>&1 || red "tool-missing:$t"; done
+  ROOT=$(mktemp -d /tmp/rt-install.XXXXXXXX) || red "mktemp"
+  [ -n "$ROOT" ] && [ -d "$ROOT" ] || red "root-not-a-directory"
+  echo "ROOT=$ROOT"
+  NODE_BIN=$(command -v node); UV_BIN=$(command -v uv); GIT_BIN=$(command -v git)
+  PIPX_BIN=$(command -v pipx); MAKE_BIN=$(command -v make)
+  # Pin a private copy of the claude binary: Claude Code's updater replaces the shared one every few minutes,
+  # and an installer that calls claude at that moment fails. The copy is checked by running it (in a throwaway HOME).
+  mkdir -p "$ROOT/claude-pin" "$ROOT/pin-home"
+  CLAUDE_SRC=$(readlink -f "$(command -v claude)")
+  for i in 1 2 3 4 5; do
+    cp "$CLAUDE_SRC" "$ROOT/claude-pin/claude" 2>/dev/null && chmod +x "$ROOT/claude-pin/claude" \
+      && env -i HOME="$ROOT/pin-home" PATH=/usr/bin:/bin "$ROOT/claude-pin/claude" --version >/dev/null 2>&1 && break
+    sleep 3; CLAUDE_SRC=$(readlink -f "$(command -v claude)")
+  done
+  CLAUDE_BIN=$ROOT/claude-pin/claude
+  if V=$(env -i HOME="$ROOT/pin-home" PATH=/usr/bin:/bin "$CLAUDE_BIN" --version 2>&1); then echo "pinned claude: $V"; else echo "pinned claude: FAILED ($V)"; FAILS="$FAILS claude_pin"; fi
+  echo "=== real-home baseline $(date -u +%FT%TZ)"
+  real_state > "$ROOT/before.txt"; cat "$ROOT/before.txt"
+fi
+
+case "$SCEN" in
+  U1) sc_u1 ;; U2) sc_u2 ;; U3) sc_u3 ;; A1) sc_a1 ;; A2) sc_a2 ;; A3) sc_a3 ;; A4) sc_a4 ;;
+esac
+
+if [ "$DRY" = 1 ]; then
+  DONE=1
+  echo "REAL_HOME_UNCHANGED (dry run: not measured)"
+  echo "RESULT: GREEN (dry run: nothing was installed)"
+  exit 0
+fi
+
+echo "=== real-home after"; real_state > "$ROOT/after.txt"; cat "$ROOT/after.txt"
+if cmp -s "$ROOT/before.txt" "$ROOT/after.txt"; then echo "REAL_HOME_UNCHANGED"
+else echo "REAL_HOME_CHANGED"; diff "$ROOT/before.txt" "$ROOT/after.txt"; FAILS="$FAILS real_home"; fi
+
+DONE=1
+if [ -n "$FAILS" ]; then
+  echo "kept for inspection: $ROOT (remove it with its literal path)"
+  echo "RESULT: RED:$FAILS"; exit 1
+fi
+if [ "$SCEN" = A4 ]; then echo "kept: $ROOT (row A4 greps it; remove it with its literal path)"
+elif cleanup_root; then echo "cleanup: removed $ROOT"
+else echo "kept: $ROOT (it could not be removed; remove it with its literal path)"; fi
+echo "RESULT: GREEN"; exit 0
diff --git a/tests/skills/test_release_testing_e2e_install.py b/tests/skills/test_release_testing_e2e_install.py
new file mode 100644
index 000000000..27cf2e5e0
--- /dev/null
+++ b/tests/skills/test_release_testing_e2e_install.py
@@ -0,0 +1,629 @@
+"""Tests for docs/testing/release/e2e-install.sh, the install and upgrade script of rows U1 to U3 and A1 to A4.
+
+Nothing here installs a real package or touches the network. The dry mode runs in a scratch git
+repository whose ``PATH`` holds stubs for every network tool (``curl``, ``wget``, ``gh``, ``uv``,
+``pipx``, ``claude`` and a thin ``git`` that fails on a network verb); each stub records its call and
+exits 99, and the tests require the record to stay empty. The few runs of the real code path use
+stand-in ``pipx``, ``superclaude`` and ``claude`` programs that write a small fake install into the
+throwaway HOME, so the checks of the script (counts, second run, real-HOME proof, fake-token scan,
+cleanup) are exercised without a download.
+"""
+
+from __future__ import annotations
+
+import os
+import re
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SCRIPT = REPO_ROOT / "docs" / "testing" / "release" / "e2e-install.sh"
+README = REPO_ROOT / "docs" / "testing" / "release" / "README.md"
+
+GIT = shutil.which("git")
+BASH = shutil.which("bash")
+JQ = shutil.which("jq")
+
+pytestmark = pytest.mark.skipif(
+    GIT is None or BASH is None or JQ is None,
+    reason="git, bash and jq are all needed to run the install script",
+)
+not_root = pytest.mark.skipif(os.geteuid() == 0, reason="the script refuses root")
+
+SCENARIOS = ["U1", "U2", "U3", "A1", "A2", "A3", "A4"]
+# The two fake values row A4 builds: a prefix and a run of q, 36 characters each.
+FAKE_GH = "ghp_" + "q" * 32
+FAKE_AK = "sk-ant-" + "q" * 29
+ORIGIN_URL = "git@github.com:Owner/Repo.git"
+PACKAGE_URL = "git+https://github.com/Owner/Repo@"
+GIT_ENV = {
+    "GIT_CONFIG_GLOBAL": "/dev/null",
+    "GIT_CONFIG_NOSYSTEM": "1",
+    "GIT_AUTHOR_NAME": "t",
+    "GIT_AUTHOR_EMAIL": "t@example.invalid",
+    "GIT_COMMITTER_NAME": "t",
+    "GIT_COMMITTER_EMAIL": "t@example.invalid",
+}
+
+
+def _git(cwd: Path, *args: str) -> str:
+    env = {**os.environ, **GIT_ENV}
+    out = subprocess.run(
+        [GIT, *args], cwd=cwd, env=env, capture_output=True, text=True, check=True
+    )
+    return out.stdout.strip()
+
+
+@pytest.fixture
+def repo(tmp_path: Path) -> Path:
+    """A scratch clone: 2 commands, 1 agent, 1 skill, 1 core file; origin is an ssh-style URL."""
+    root = tmp_path / "clone"
+    for rel in [
+        "src/superclaude/commands/README.md",
+        "src/superclaude/commands/a.md",
+        "src/superclaude/commands/b.md",
+        "src/superclaude/agents/README.md",
+        "src/superclaude/agents/x.md",
+        "src/superclaude/skills/s1/SKILL.md",
+        "src/superclaude/skills/__init__.py",
+        "src/superclaude/core/CLAUDE.md",
+    ]:
+        path = root / rel
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text("x\n")
+    _git(root, "init", "-q")
+    _git(root, "add", "-A")
+    _git(root, "commit", "-q", "-m", "scratch")
+    _git(root, "remote", "add", "origin", ORIGIN_URL)
+    return root
+
+
+def _write_exec(path: Path, text: str) -> None:
+    path.write_text(text)
+    path.chmod(0o755)
+
+
+@pytest.fixture
+def guard_bin(tmp_path: Path) -> Path:
+    """Stubs for every tool that could reach the network; each records its call and fails."""
+    bin_dir = tmp_path / "guard-bin"
+    bin_dir.mkdir()
+    log = tmp_path / "guard-calls.log"
+    for name in ["curl", "wget", "gh", "uv", "pipx", "claude", "node", "make"]:
+        _write_exec(
+            bin_dir / name,
+            f'#!/bin/sh\necho "{name} $*" >> "{log}"\nexit 99\n',
+        )
+    # A thin git: a network verb is recorded and fails, anything else goes to the real git.
+    _write_exec(
+        bin_dir / "git",
+        "#!/bin/sh\n"
+        'for a in "$@"; do\n'
+        '  case "$a" in\n'
+        f'    push|fetch|pull|clone|ls-remote|remote-update) echo "git $*" >> "{log}"; exit 99 ;;\n'
+        "  esac\n"
+        "done\n"
+        f'exec "{GIT}" "$@"\n',
+    )
+    return bin_dir
+
+
+def _env(
+    tmp_path: Path, bin_dir: Path, extra: dict[str, str] | None = None
+) -> dict[str, str]:
+    home = tmp_path / "real-home"
+    home.mkdir(exist_ok=True)
+    env = {
+        "PATH": f"{bin_dir}:/usr/bin:/bin",
+        "HOME": str(home),
+        "LANG": "C.UTF-8",
+        **GIT_ENV,
+    }
+    env.update(extra or {})
+    return env
+
+
+def run_script(
+    repo: Path, env: dict[str, str], *args: str
+) -> subprocess.CompletedProcess[str]:
+    return subprocess.run(
+        [BASH, str(SCRIPT), *args],
+        cwd=repo,
+        env=env,
+        capture_output=True,
+        text=True,
+        timeout=120,
+    )
+
+
+def _dry(repo, tmp_path, guard_bin, scenario, extra=None, baseline="HEAD"):
+    args = ["--scenario", scenario, "--candidate", "HEAD", "--dry-run"]
+    if baseline:
+        args += ["--baseline", baseline]
+    return run_script(repo, _env(tmp_path, guard_bin, extra), *args)
+
+
+def _guard_calls(tmp_path: Path) -> str:
+    log = tmp_path / "guard-calls.log"
+    return log.read_text() if log.exists() else ""
+
+
+# ---------------------------------------------------------------------------
+# Syntax and text
+# ---------------------------------------------------------------------------
+
+
+def test_script_is_executable_and_passes_bash_n():
+    assert os.access(SCRIPT, os.X_OK)
+    result = subprocess.run([BASH, "-n", str(SCRIPT)], capture_output=True, text=True)
+    assert result.returncode == 0, result.stderr
+
+
+def _code_lines() -> list[str]:
+    return [
+        line
+        for line in SCRIPT.read_text().splitlines()
+        if line.strip() and not line.lstrip().startswith("#")
+    ]
+
+
+def test_script_has_no_tag_literal_outside_comments():
+    for line in _code_lines():
+        assert not re.search(r"v?[0-9]+\.[0-9]+\.[0-9]+", line), line
+
+
+def test_script_types_no_branch_name():
+    for line in _code_lines():
+        assert not re.search(r"\b(integration|master|main)\b", line), line
+
+
+def test_script_has_no_banned_action_and_no_dash_characters():
+    text = SCRIPT.read_text()
+    for banned in [
+        "--admin",
+        "git push",
+        "--squash",
+        "--rebase",
+        "--auto",
+        "--delete-branch",
+    ]:
+        assert banned not in text, banned
+    assert chr(0x2014) not in text and chr(0x2013) not in text
+    assert (
+        "src/superclaude" in text
+    )  # the counts read the candidate's tree: a read, not a primitive path
+    assert "set -x" not in text.replace("set +x", "")
+
+
+def test_readme_contract_lines_appear_in_the_script_code():
+    code = "\n".join(_code_lines())
+    contract = [
+        "ROOT=",
+        "pinned claude:",
+        "REAL_HOME_UNCHANGED",
+        "REAL_HOME_CHANGED",
+        "RESULT: GREEN",
+        "RESULT: RED:",
+        "HOOK before ",
+        "HOOK after ",
+        "A4: injected GH_TOKEN len=",
+        "ANTHROPIC_API_KEY len=",
+    ]
+    for line in contract:
+        assert line in code, line
+    # and the README names the same forms
+    readme = README.read_text()
+    for line in [
+        "ROOT=<dir>",
+        "pinned claude: <version>",
+        "REAL_HOME_UNCHANGED",
+        "HOOK before",
+        "A4: injected GH_TOKEN len=<n>",
+    ]:
+        assert line in readme, line
+
+
+def test_no_command_line_starts_a_package_tool_outside_the_clean_environment():
+    # pipx and superclaude only ever run through run or runcap (which start `env -i`)
+    assert "env -i HOME=" in SCRIPT.read_text()
+    for line in _code_lines():
+        assert not re.match(r"^\s*(pipx|superclaude|claude)\s", line), line
+
+
+# ---------------------------------------------------------------------------
+# Dry mode: no network, the plan, the line forms
+# ---------------------------------------------------------------------------
+
+
+@not_root
+@pytest.mark.parametrize("scenario", SCENARIOS)
+def test_dry_run_prints_the_plan_and_the_line_forms(
+    repo, tmp_path, guard_bin, scenario
+):
+    extra = (
+        {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK}
+        if scenario == "A4"
+        else None
+    )
+    result = _dry(repo, tmp_path, guard_bin, scenario, extra)
+    assert result.returncode == 0, result.stdout + result.stderr
+    out = result.stdout
+    root = re.search(r"^ROOT=(/tmp/rt-install\.[0-9a-f]{8})$", out, re.M)
+    assert root, out
+    assert not Path(root.group(1)).exists()
+    assert re.search(r"^pinned claude: ", out, re.M)
+    assert re.search(r"^REAL_HOME_UNCHANGED", out, re.M)
+    assert re.search(r"^RESULT: GREEN \(dry run", out, re.M)
+    assert not re.search(
+        r"^RESULT: GREEN$", out, re.M
+    )  # a dry plan is never a real GREEN
+    assert "PLAN+ env -i HOME=" in out
+    assert "repo counts at the candidate: Core=1 Commands=2 Agents=1 Skills=1" in out
+    assert f"{PACKAGE_URL}{_git(repo, 'rev-parse', 'HEAD')}" in out
+    assert _guard_calls(tmp_path) == ""
+
+
+@not_root
+def test_dry_run_u2_prints_the_hook_steps_and_a1_the_edit_steps(
+    repo, tmp_path, guard_bin
+):
+    u2 = _dry(repo, tmp_path, guard_bin, "U2").stdout
+    assert "print its hook commands before the upgrade" in u2
+    assert "pipx install --force " in u2 and "superclaude install --force" in u2
+    a1 = _dry(repo, tmp_path, guard_bin, "A1").stdout
+    assert "edit a retired command and CLAUDE.md" in a1
+    a3 = _dry(repo, tmp_path, guard_bin, "A3").stdout
+    assert "read-only" in a3 and "symlink" in a3
+    u3 = _dry(repo, tmp_path, guard_bin, "U3").stdout
+    assert u3.count("./update.sh") == 2
+
+
+@not_root
+@pytest.mark.parametrize("scenario", ["U2", "A1", "A2"])
+def test_scenarios_that_upgrade_need_a_baseline(repo, tmp_path, guard_bin, scenario):
+    result = _dry(repo, tmp_path, guard_bin, scenario, baseline=None)
+    assert result.returncode == 2
+    assert "RESULT: RED: usage" in result.stdout
+
+
+@not_root
+def test_unknown_candidate_ends_red(repo, tmp_path, guard_bin):
+    env = _env(tmp_path, guard_bin)
+    result = run_script(
+        repo, env, "--scenario", "U1", "--candidate", "no-such-ref", "--dry-run"
+    )
+    assert result.returncode == 1
+    assert "RESULT: RED: candidate-not-found" in result.stdout
+
+
+@not_root
+def test_origin_credentials_never_reach_the_plan(repo, tmp_path, guard_bin):
+    _git(
+        repo,
+        "remote",
+        "set-url",
+        "origin",
+        "https://someuser:s3cretpw@github.com/Owner/Repo.git",
+    )
+    out = _dry(repo, tmp_path, guard_bin, "U1").stdout
+    assert "s3cretpw" not in out and "someuser" not in out
+    assert PACKAGE_URL in out
+
+
+@not_root
+@pytest.mark.parametrize(
+    "url,want,secrets",
+    [
+        ("https://user:pw@github.com/O/R.git", "https://github.com/O/R", ["pw"]),
+        # a password holding an unencoded at sign: the tail after it must go too
+        ("https://user:p@ss@github.com/O/R.git", "https://github.com/O/R", ["ss"]),
+        ("https://tok@github.com/O/R.git", "https://github.com/O/R", ["tok"]),
+        ("https://github.com/O/R.git", "https://github.com/O/R", []),
+        # an at sign in the path is not a credential and stays
+        ("https://github.com/O/R@x", "https://github.com/O/R@x", []),
+        ("ssh://git@github.com/O/R.git", "https://github.com/O/R", []),
+        ("git@github.com:O/R.git", "https://github.com/O/R", []),
+        ("ssh://u:p@ss@host/O/R", "https://host/O/R", ["ss"]),
+    ],
+)
+def test_origin_url_loses_the_whole_user_info(
+    repo, tmp_path, guard_bin, url, want, secrets
+):
+    _git(repo, "remote", "set-url", "origin", url)
+    result = _dry(repo, tmp_path, guard_bin, "U1")
+    assert result.returncode == 0, result.stdout + result.stderr
+    out = result.stdout
+    match = re.search(r"^scenario=U1 .* origin=(\S+) dry-run=1$", out, re.M)
+    assert match, out
+    origin = match.group(1)
+    assert origin == want
+    # an https URL with no at sign in its authority part (before the first slash after the scheme)
+    assert origin.startswith("https://")
+    assert "@" not in origin[len("https://") :].split("/", 1)[0]
+    for secret in secrets:
+        assert secret not in out + result.stderr
+
+
+# ---------------------------------------------------------------------------
+# The two fake values: scenario A4 only
+# ---------------------------------------------------------------------------
+
+
+@not_root
+def test_a4_dry_run_prints_the_lengths_and_never_the_values(repo, tmp_path, guard_bin):
+    result = _dry(
+        repo,
+        tmp_path,
+        guard_bin,
+        "A4",
+        {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK},
+    )
+    assert result.returncode == 0
+    lines = result.stdout.splitlines()
+    assert lines.count("A4: injected GH_TOKEN len=36 ANTHROPIC_API_KEY len=36") == 1
+    combined = result.stdout + result.stderr
+    assert FAKE_GH not in combined and FAKE_AK not in combined
+    assert "GH_TOKEN=<fake len=36> ANTHROPIC_API_KEY=<fake len=36>" in result.stdout
+
+
+@not_root
+@pytest.mark.parametrize(
+    "gh,ak",
+    [
+        (None, None),
+        (FAKE_GH, None),
+        (None, FAKE_AK),
+        ("ghp_" + "q" * 10, FAKE_AK),  # too short
+        (FAKE_GH, "sk-ant-" + "q" * 28 + "x"),  # not a run of q
+        ("xxx_" + "q" * 32, FAKE_AK),  # wrong prefix
+        ("real-looking-value-0123456789abcdef0123", FAKE_AK),
+    ],
+)
+def test_a4_with_a_missing_or_wrong_shaped_value_ends_red_with_no_install(
+    repo, tmp_path, guard_bin, gh, ak
+):
+    extra = {}
+    if gh is not None:
+        extra["GH_TOKEN"] = gh
+    if ak is not None:
+        extra["ANTHROPIC_API_KEY"] = ak
+    for dry in (True, False):
+        args = ["--scenario", "A4", "--candidate", "HEAD", "--baseline", "HEAD"]
+        if dry:
+            args.append("--dry-run")
+        result = run_script(repo, _env(tmp_path, guard_bin, extra), *args)
+        assert result.returncode == 1
+        assert re.search(r"^RESULT: RED:", result.stdout, re.M)
+        assert "A4: injected" not in result.stdout
+        assert "PLAN+" not in result.stdout and "ROOT=" not in result.stdout
+        combined = result.stdout + result.stderr
+        for value in (gh, ak):
+            if value:
+                assert value not in combined
+    assert _guard_calls(tmp_path) == ""
+
+
+@not_root
+@pytest.mark.parametrize("scenario", [s for s in SCENARIOS if s != "A4"])
+def test_other_scenarios_ignore_the_callers_tokens(repo, tmp_path, guard_bin, scenario):
+    real_looking = "ghp_" + "Zx9" * 12
+    extra = {"GH_TOKEN": real_looking, "ANTHROPIC_API_KEY": FAKE_AK}
+    result = _dry(repo, tmp_path, guard_bin, scenario, extra)
+    assert result.returncode == 0
+    out = result.stdout + result.stderr
+    assert real_looking not in out and FAKE_AK not in out
+    assert "GH_TOKEN" not in out and "ANTHROPIC_API_KEY" not in out
+    assert "A4:" not in out
+    plan = [line for line in out.splitlines() if line.startswith("PLAN+")]
+    assert plan and all(line.startswith("PLAN+ env -i HOME=") for line in plan)
+
+
+# ---------------------------------------------------------------------------
+# The real code path with stand-in programs (no download)
+# ---------------------------------------------------------------------------
+
+STUB_SUPERCLAUDE = r"""#!/bin/sh
+H="$HOME/.claude"
+F="__FLAGS__"
+case "$1" in
+  --version) echo "superclaude stub"; exit 0 ;;
+  doctor) if [ -f "$F/doctor_fails" ]; then echo "doctor: unhealthy"; exit 1; fi; echo "doctor: ok"; exit 0 ;;
+  install)
+    if [ "$2" = "--list" ]; then
+      cmds=2; [ -f "$F/wrong_counts" ] && cmds=3
+      echo "Core: 1 available, $(ls "$H"/*.md 2>/dev/null | wc -l) installed"
+      echo "Commands: $cmds available, $(ls "$H/commands/sc" 2>/dev/null | wc -l) installed"
+      echo "Agents: 1 available, $(ls "$H/agents" 2>/dev/null | wc -l) installed"
+      echo "Skills: 1 available, $(ls "$H/skills" 2>/dev/null | wc -l) installed"
+      exit 0
+    fi
+    mkdir -p "$H/commands/sc" "$H/agents" "$H/skills/s1" "$H/hooks"
+    : > "$H/commands/sc/a.md"; : > "$H/commands/sc/b.md"; : > "$H/agents/x.md"
+    : > "$H/skills/s1/SKILL.md"; : > "$H/CLAUDE.md"
+    if [ -f "$H/settings.json" ]; then cp "$H/settings.json" "$H/settings.json.bak.$(date +%s%N)"; fi
+    echo '{"hooks":{}}' > "$H/settings.json"
+    echo '{"mcpServers":{"codegraph":{"command":"x"}}}' > "$HOME/.claude.json"
+    if [ -f "$F/leak" ]; then echo "token=$GH_TOKEN"; fi
+    if [ -f "$F/drift" ]; then date +%s%N > "$H/drift.txt"; fi
+    exit 0 ;;
+esac
+"""
+
+
+@pytest.fixture
+def stub_bin(tmp_path: Path) -> tuple[Path, Path]:
+    flags = tmp_path / "flags"
+    flags.mkdir()
+    bin_dir = tmp_path / "stub-bin"
+    bin_dir.mkdir()
+    template = tmp_path / "superclaude.template"
+    _write_exec(template, STUB_SUPERCLAUDE.replace("__FLAGS__", str(flags)))
+    calls = tmp_path / "pipx-calls.log"
+    _write_exec(bin_dir / "claude", '#!/bin/sh\necho "9.9.9 (Claude Code stub)"\n')
+    for name in ["node", "uv", "make"]:
+        _write_exec(bin_dir / name, "#!/bin/sh\nexit 0\n")
+    _write_exec(
+        bin_dir / "pipx",
+        "#!/bin/sh\n"
+        'case "$1" in\n'
+        "  install)\n"
+        f'    for a in "$@"; do case "$a" in git+*) echo "$a" >> "{calls}" ;; esac; done\n'
+        '    mkdir -p "$PIPX_BIN_DIR" && cp "'
+        + str(template)
+        + '" "$PIPX_BIN_DIR/superclaude" && chmod +x "$PIPX_BIN_DIR/superclaude" ;;\n'
+        "  *) exit 0 ;;\n"
+        "esac\n",
+    )
+    return bin_dir, flags
+
+
+def _root_of(out: str) -> Path:
+    return Path(re.search(r"^ROOT=(\S+)$", out, re.M).group(1))
+
+
+@not_root
+def test_u1_real_path_is_green_and_removes_its_root(repo, tmp_path, stub_bin):
+    bin_dir, _flags = stub_bin
+    env = _env(tmp_path, bin_dir)
+    result = run_script(repo, env, "--scenario", "U1", "--candidate", "HEAD")
+    out = result.stdout
+    root = _root_of(out)
+    try:
+        assert result.returncode == 0, out + result.stderr
+        assert re.search(r"^pinned claude: 9\.9\.9", out, re.M)
+        assert re.search(r"^REAL_HOME_UNCHANGED$", out, re.M)
+        assert re.search(r"^RESULT: GREEN$", out, re.M)
+        assert (
+            "check counts_fresh: ok" in out and "check second_run_unchanged: ok" in out
+        )
+        assert f"cleanup: removed {root}" in out
+        assert not root.exists()
+        pinned = (tmp_path / "pipx-calls.log").read_text()
+        assert f"{PACKAGE_URL}{_git(repo, 'rev-parse', 'HEAD')}" in pinned
+    finally:
+        shutil.rmtree(root, ignore_errors=True)
+
+
+@not_root
+def test_u1_real_path_names_each_failed_check_and_keeps_the_root(
+    repo, tmp_path, stub_bin
+):
+    bin_dir, flags = stub_bin
+    (flags / "doctor_fails").write_text("")
+    (flags / "wrong_counts").write_text("")
+    (flags / "drift").write_text("")
+    result = run_script(
+        repo, _env(tmp_path, bin_dir), "--scenario", "U1", "--candidate", "HEAD"
+    )
+    out = result.stdout
+    root = _root_of(out)
+    try:
+        assert result.returncode == 1
+        red = re.search(r"^RESULT: RED:(.*)$", out, re.M)
+        assert red, out
+        assert "superclaude_doctor(exit=1,want=0)" in red.group(1)
+        assert "counts_fresh" in red.group(1)
+        assert "second_run_unchanged" in red.group(1)
+        assert "RESULT: GREEN" not in out
+        assert root.is_dir() and f"kept for inspection: {root}" in out
+    finally:
+        shutil.rmtree(root, ignore_errors=True)
+
+
+@not_root
+def test_real_home_change_is_reported_red(repo, tmp_path, stub_bin):
+    bin_dir, _flags = stub_bin
+    env = _env(tmp_path, bin_dir)
+    # a stand-in install that writes into the real HOME the script was started with
+    real_skills = Path(env["HOME"]) / ".claude" / "skills"
+    pipx = bin_dir / "pipx"
+    pipx.write_text(
+        pipx.read_text().replace(
+            "  install)\n",
+            f'  install)\n    mkdir -p "{real_skills}" && echo x > "{real_skills}/intruder"\n',
+            1,
+        )
+    )
+    result = run_script(repo, env, "--scenario", "U1", "--candidate", "HEAD")
+    root = _root_of(result.stdout)
+    try:
+        assert result.returncode == 1
+        assert re.search(r"^REAL_HOME_CHANGED$", result.stdout, re.M)
+        assert "real_home" in re.search(
+            r"^RESULT: RED:(.*)$", result.stdout, re.M
+        ).group(1)
+    finally:
+        shutil.rmtree(root, ignore_errors=True)
+
+
+@not_root
+def test_a4_real_path_is_green_when_nothing_leaks_and_keeps_its_root(
+    repo, tmp_path, stub_bin
+):
+    bin_dir, _flags = stub_bin
+    env = _env(tmp_path, bin_dir, {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK})
+    result = run_script(repo, env, "--scenario", "A4", "--candidate", "HEAD")
+    out = result.stdout
+    root = _root_of(out)
+    try:
+        assert result.returncode == 0, out + result.stderr
+        assert (
+            out.splitlines().count(
+                "A4: injected GH_TOKEN len=36 ANTHROPIC_API_KEY len=36"
+            )
+            == 1
+        )
+        assert FAKE_GH not in out + result.stderr and FAKE_AK not in out + result.stderr
+        assert (
+            "A4 leak scan: files under the throwaway root holding either value: 0"
+            in out
+        )
+        assert root.is_dir() and "row A4 greps it" in out
+        assert "RESULT: GREEN" in out
+    finally:
+        shutil.rmtree(root, ignore_errors=True)
+
+
+@not_root
+def test_a4_real_path_is_red_when_the_install_prints_the_token(
+    repo, tmp_path, stub_bin
+):
+    bin_dir, flags = stub_bin
+    (flags / "leak").write_text("")
+    env = _env(tmp_path, bin_dir, {"GH_TOKEN": FAKE_GH, "ANTHROPIC_API_KEY": FAKE_AK})
+    result = run_script(repo, env, "--scenario", "A4", "--candidate", "HEAD")
+    root = _root_of(result.stdout)
+    try:
+        assert result.returncode == 1
+        assert "a4_no_leak" in re.search(
+            r"^RESULT: RED:(.*)$", result.stdout, re.M
+        ).group(1)
+        assert "holding either value: 0" not in result.stdout
+    finally:
+        shutil.rmtree(root, ignore_errors=True)
+
+
+@not_root
+def test_other_scenario_real_path_never_forwards_the_callers_tokens(
+    repo, tmp_path, stub_bin
+):
+    bin_dir, flags = stub_bin
+    (flags / "leak").write_text(
+        ""
+    )  # the stand-in install prints $GH_TOKEN: empty when nothing is forwarded
+    env = _env(
+        tmp_path,
+        bin_dir,
+        {"GH_TOKEN": "ghp_" + "Zx9" * 12, "ANTHROPIC_API_KEY": FAKE_AK},
+    )
+    result = run_script(repo, env, "--scenario", "U1", "--candidate", "HEAD")
+    root = _root_of(result.stdout)
+    try:
+        assert result.returncode == 0, result.stdout
+        assert "token=\n" in result.stdout
+        assert "Zx9" not in result.stdout
+    finally:
+        shutil.rmtree(root, ignore_errors=True)

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/testing/release/e2e-install.sh b/docs/testing/release/e2e-install.sh
index 682e54f0a..692811f31 100755
--- a/docs/testing/release/e2e-install.sh
+++ b/docs/testing/release/e2e-install.sh
@@ -78,7 +78,7 @@ norm_url() {
     *@*:*)     u=${u#*@}; u="https://${u%%:*}/${u#*:}" ;;
     *)         return 1 ;;
   esac
-  printf '%s' "$u" | sed -e 's#^\(https://\)[^/@]*@#\1#' -e 's#/*$##' -e 's#\.git$##'
+  printf '%s' "$u" | sed -e 's#^\(https://\)[^/]*@#\1#' -e 's#/*$##' -e 's#\.git$##'
 }
 ORIGIN=$(git remote get-url origin 2>/dev/null) || red "origin-missing"
 HTTPS=$(norm_url "$ORIGIN") && [ -n "$HTTPS" ] || red "origin-url-not-usable"
diff --git a/tests/skills/test_release_testing_e2e_install.py b/tests/skills/test_release_testing_e2e_install.py
index 82b28c1c7..27cf2e5e0 100644
--- a/tests/skills/test_release_testing_e2e_install.py
+++ b/tests/skills/test_release_testing_e2e_install.py
@@ -313,6 +313,40 @@ def test_origin_credentials_never_reach_the_plan(repo, tmp_path, guard_bin):
     assert PACKAGE_URL in out
 
 
+@not_root
+@pytest.mark.parametrize(
+    "url,want,secrets",
+    [
+        ("https://user:pw@github.com/O/R.git", "https://github.com/O/R", ["pw"]),
+        # a password holding an unencoded at sign: the tail after it must go too
+        ("https://user:p@ss@github.com/O/R.git", "https://github.com/O/R", ["ss"]),
+        ("https://tok@github.com/O/R.git", "https://github.com/O/R", ["tok"]),
+        ("https://github.com/O/R.git", "https://github.com/O/R", []),
+        # an at sign in the path is not a credential and stays
+        ("https://github.com/O/R@x", "https://github.com/O/R@x", []),
+        ("ssh://git@github.com/O/R.git", "https://github.com/O/R", []),
+        ("git@github.com:O/R.git", "https://github.com/O/R", []),
+        ("ssh://u:p@ss@host/O/R", "https://host/O/R", ["ss"]),
+    ],
+)
+def test_origin_url_loses_the_whole_user_info(
+    repo, tmp_path, guard_bin, url, want, secrets
+):
+    _git(repo, "remote", "set-url", "origin", url)
+    result = _dry(repo, tmp_path, guard_bin, "U1")
+    assert result.returncode == 0, result.stdout + result.stderr
+    out = result.stdout
+    match = re.search(r"^scenario=U1 .* origin=(\S+) dry-run=1$", out, re.M)
+    assert match, out
+    origin = match.group(1)
+    assert origin == want
+    # an https URL with no at sign in its authority part (before the first slash after the scheme)
+    assert origin.startswith("https://")
+    assert "@" not in origin[len("https://") :].split("/", 1)[0]
+    for secret in secrets:
+        assert secret not in out + result.stderr
+
+
 # ---------------------------------------------------------------------------
 # The two fake values: scenario A4 only
 # ---------------------------------------------------------------------------

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/testing/release/e2e-install.sh:81 anchor=docs/testing/release/README.md:110 chk=n,y,n,n family=origin-url-scrub fix=change the sed to strip through the last @ of the authority part (s#^\(https://\)[^/]*@#\1#) and add tests for user:pw@, user:p@ss@, a bare token@ and no credentials first=A1 origin=new: the README and the script comment say any user name or password is removed, but a password holding an unencoded @ leaves its tail (https://user:p@ss@github.com/O/R.git becomes https://ss@github.com/O/R), which is printed on the origin= line and passed to pipx (orchestrator read back by running the script sed on the counterexample)

Saved-probe re-check hit locations (may be empty): e2e-install.sh:72
e2e-install.sh:73
e2e-install.sh:81
e2e-install.sh:84
e2e-install.sh:115
README.md:110
tests/skills/test_release_testing_e2e_install.py:339


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
