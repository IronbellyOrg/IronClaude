#!/usr/bin/env bash
# Task 6 scope check (plan Task 6): allow-list over tracked and untracked changes, archive-hash check, scratch demonstrations, staging.
# Run from the worktree root. Every shell call starts fresh: PKG and MB are located and read back here.
# Each half prints one META line first (git's own exit status, or the list sizes), then the offending paths.
set -u -o pipefail
PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)
MB=$(cat "$PKG/artifacts/base-sha.txt")
: "${MB:?}"
git cat-file -e "$MB^{commit}" || exit 1
LOG=$PWD/$PKG/artifacts/t6-scope.log
ALLOW_PKG='^\.dev/tasks/[a-z-]+/TASK-WF-foldDiffgate2?-[0-9]{8}-[0-9]{6}/'
FINDINGS=.dev/research/spec-panel-variants-877/findings.md
ARCHIVE_FILE=.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md

tracked_half() {
  local tr rc
  tr=$(git diff --name-only "$MB"); rc=$?
  echo "META git-exit=$rc"
  printf '%s\n' "$tr" | grep -v '^$' \
    | grep -vxF -e src/superclaude/commands/spec-panel.md -e plugins/superclaude/commands/spec-panel.md \
        -e tests/skills/test_spec_panel_diffgate_fold.py -e tests/skills/test_spec_panel_review_loop.py \
        -e tests/skills/test_review_loop_extension.py -e tests/skills/test_review_severity_mapping.py \
        -e tests/skills/test_review_severity_rule.py \
    | grep -vE "$ALLOW_PKG"
  return 0
}
untracked_half() {
  local ut rc
  ut=$(git ls-files --others --exclude-standard); rc=$?
  echo "META git-exit=$rc"
  printf '%s\n' "$ut" | grep -v '^$' \
    | grep -vxF -e tests/skills/test_spec_panel_diffgate_fold.py \
    | grep -vE "$ALLOW_PKG" | grep -vE '^\.dev/issues/' | grep -vE '^\.dev/reflect/'
  return 0
}
hash_half() {
  local raw1 raw2 h1 h2 n1 n2 frc grc crc common
  raw1=$(find "$PKG" -type f -exec sha256sum {} +); frc=$?
  h1=$(printf '%s\n' "$raw1" | awk '{print $1}' | sort -u)
  raw2=$(grep -oE '[0-9a-f]{64}' "$FINDINGS"); grc=$?
  h2=$(printf '%s\n' "$raw2" | sort -u)
  n1=$(printf '%s\n' "$h1" | grep -c .); n2=$(printf '%s\n' "$h2" | grep -c .)
  crc=skipped; common=""
  if [ "$n1" -gt 0 ] && [ "$n2" -gt 0 ]; then
    common=$(comm -12 <(printf '%s\n' "$h1") <(printf '%s\n' "$h2")); crc=$?
  else
    common="EMPTY LIST: the comparison did not run"
  fi
  echo "META find-exit=$frc grep-exit=$grc comm-exit=$crc package-hashes=$n1 findings-hashes=$n2"
  printf '%s\n' "$common"
  return 0
}
meta() { printf '%s\n' "$1" | head -1; }
body() { printf '%s\n' "$1" | tail -n +2 | grep -v '^$' || true; }

BAD=0
{
echo "MB=$MB (read back from $PKG/artifacts/base-sha.txt)"

echo "== scratch demonstration 1: a copy of document_review_loop_prompts.md at an untracked path must be printed by the untracked half"
SCR=t6-scratch-prompts-copy.md
cp src/superclaude/rules/prompts/document_review_loop_prompts.md "$SCR"
RAW=$(untracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
case "$(body "$RAW")" in *"$SCR"*) echo "DEMO 1 OK: the untracked half can fail";; *) echo "DEMO 1 FAILED"; rm -- "$SCR"; exit 1;; esac
rm -- "$SCR"; if test -e "$SCR"; then echo "scratch file still present"; else echo "scratch file removed"; fi

echo "== scratch demonstration 2: a copy of the archive file inside the package must be printed by the hash half"
SCR2="$PKG/artifacts/t6-scratch-archive-copy.md"
cp "$ARCHIVE_FILE" "$SCR2"
RAW=$(hash_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
case "$(body "$RAW")" in *d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1*) echo "DEMO 2 OK: the hash half can fail";; *) echo "DEMO 2 FAILED"; rm -- "$SCR2"; exit 1;; esac
rm -- "$SCR2"; if test -e "$SCR2"; then echo "scratch file still present"; else echo "scratch file removed"; fi

echo "== tracked half: git diff --name-only against the base, minus the allow-list (must print nothing)"
RAW=$(tracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
if test -z "$(body "$RAW")"; then echo "tracked half: empty"; else echo "tracked half: NOT EMPTY"; BAD=1; fi

echo "== untracked half: git ls-files --others --exclude-standard, minus the allow-list (must print nothing)"
RAW=$(untracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
if test -z "$(body "$RAW")"; then echo "untracked half: empty"; else echo "untracked half: NOT EMPTY"; BAD=1; fi

echo "== hash half: package file hashes against the 64-character hashes of findings.md (must print nothing)"
RAW=$(hash_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
if test -z "$(body "$RAW")"; then echo "hash half: empty"; else echo "hash half: NOT EMPTY OR NOT RUN"; BAD=1; fi

if [ "$BAD" = 1 ]; then echo "SCOPE CHECK FAILED: nothing staged"; exit 1; fi
echo "SCOPE CHECK OK"
git add .dev/tasks && echo "staged: git add .dev/tasks"
echo "untracked paths under .dev/tasks after staging (must be 0): $(git ls-files --others --exclude-standard -- .dev/tasks | grep -c .)"
echo "== git diff --cached --name-only (only paths under .dev/tasks/ may appear; nothing under .claude/)"
git diff --cached --name-only | sed 's#^\(\.dev/tasks/[^/]*/[^/]*\)/.*#\1/...#' | sort | uniq -c
echo "paths staged outside .dev/tasks/: $(git diff --cached --name-only | grep -vc '^\.dev/tasks/')"
echo "paths staged under .claude/: $(git diff --cached --name-only | grep -c '^\.claude/')"
} > "$LOG" 2>&1
RC=$?
cat "$LOG"
exit $RC
