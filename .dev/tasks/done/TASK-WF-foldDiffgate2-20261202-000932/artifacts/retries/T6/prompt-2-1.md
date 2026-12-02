c357fd80502f7d4650e7f39650dbde81b3f704e1
Review one task for spec compliance.

Task brief: ## Task 6: Check that nothing outside the allowed files changed, then stage the package

Depends on: Task 5

Covers R-007 and R-010.

Run as one shell block with `PKG` located and `MB` read and guarded, saving the output to `./artifacts/t6-scope.log`. Capture git's own exit status before any filtering, because a trailing `grep -v` exits 1 when nothing passes through; judge each half with `test -z "$(...)"`:

- Tracked changes against the base, committed or not: `git diff --name-only "$MB"` must print no path other than `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, `tests/skills/test_spec_panel_diffgate_fold.py`, a path under `$PKG/` or under the folders of the packages this one supersedes (matched as `'^\.dev/tasks/[a-z-]+/TASK-WF-foldDiffgate2?-[0-9]{8}-[0-9]{6}/'`: the superseded packages `TASK-WF-foldDiffgate-20261201-215521`, `TASK-WF-foldDiffgate2-20261201-230039` and `TASK-WF-foldDiffgate2-20261202-000149` sit in the archive folder, are untracked until staged, and the standing archive rule keeps them), and the four pinned-bullet test files `tests/skills/test_spec_panel_review_loop.py`, `tests/skills/test_review_loop_extension.py`, `tests/skills/test_review_severity_mapping.py` and `tests/skills/test_review_severity_rule.py`; each such test file path printed must also be listed, with its edit, in `./artifacts/t3-revert-probe.log`.
- Untracked, not ignored: `git ls-files --others --exclude-standard` must print no path other than `tests/skills/test_spec_panel_diffgate_fold.py`, a path matching `'^\.dev/tasks/[a-z-]+/TASK-WF-foldDiffgate2?-[0-9]{8}-[0-9]{6}/'` (this package and the three superseded ones), a path under `.dev/issues/` and a path under `.dev/reflect/`.
- Nothing from the archive is copied: the sha256 of every file under `$PKG/` (`find "$PKG" -type f -exec sha256sum {} +`) must share no value with the 64-character hashes in `.dev/research/spec-panel-variants-877/findings.md` (`grep -oE '[0-9a-f]{64}'`), checked with `comm -12` on the two sorted lists, which must print nothing.
- Stage the package: `git add .dev/tasks`.

Hand-off for the owner's session (MF-3; carried text: no task commits, pushes or opens the pull request). HEAD still equals the base and the staged set holds only `.dev/tasks/`, so the owner's session does these steps: (1) commit and push the two command files, `tests/skills/test_spec_panel_diffgate_fold.py` and the package to `clayphi/issue-877-diffgate`; (2) open the change set with `/sc:pr-submit --monitor 3 --base integration` for `IronbellyOrg/IronClaude`, with `Refs #877` (`Fixes #877` only if the change set completes the issue), and never merge; (3) write a body that quotes `artifacts/retirements.md` and the closing `BASE:` / `PRE-EXISTING:` block of `artifacts/t5-checks.log`; (4) re-run `git add .dev/tasks` after any archive move of the package, finding the package again with `ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932` and not from a stored `$PKG`; (5) (NF-2) after the pull request opens, run `gh pr view clayphi/issue-877-diffgate --repo IronbellyOrg/IronClaude --json body,baseRefName,state` (the branch name is the pull request argument) and confirm the issue reference in `body`, `baseRefName` equal to `integration` and `state` equal to `OPEN`.

Acceptance criteria:
- [T6.AC1] `./artifacts/t6-scope.log` shows the tracked half, the untracked half and the hash half each printing nothing, each with its own exit status captured, and was produced after `MB` was read back from `./artifacts/base-sha.txt` (the log's first line names it).
- [T6.AC2] Placing a copy of `src/superclaude/rules/prompts/document_review_loop_prompts.md` at an untracked path in the worktree makes the untracked half print that path (a scratch check, removed afterwards with `rm -- <that one path>`), so the scope check is shown able to fail.
- [T6.AC3] `git diff --cached --name-only` lists only paths under `.dev/tasks/` (this package and the three superseded packages) and nothing under `.claude/`; the untracked half printed nothing for the superseded packages before staging, which shows the allow-list accepts it.
- [T6.AC4] Hand-off (MF-3): the hand-off text above matches the owner direction quoted at `source.md` line 36 on each point (open with `/sc:pr-submit --monitor 3 --base integration`, `Refs #877` or `Fixes #877` only if it completes the issue, never merge); `test -f` succeeds on both quoted files, `artifacts/retirements.md` and `artifacts/t5-checks.log` in the located package folder.
Global constraints: - Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Five cases exist only for the archived Diffgate program and are not written, in the plan and in the test docstring: stale baseline, duplicated finding id, out-of-order review, edit spanning a section boundary, incorrect fix mapping. A prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 is merged and is not touched.
- The base commit is named only as the output of `git merge-base HEAD origin/integration` (today `ca3435a9b`), never by the moving ref alone. Every shell call starts a fresh shell, so no variable survives from one call to the next: each block that needs the base locates the package with `PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)`, reads `MB=$(cat "$PKG/artifacts/base-sha.txt")` and stops unless `: "${MB:?}"` and `git cat-file -e "$MB^{commit}"` both succeed.
- Never use the git stash or `git worktree add`. A temporary directory is made with `T=$(mktemp -d)` and removed only with `rm -rf -- "${T:?}"`, and only after the thing it protects has been verified.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. A failure only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.
Start sha: c357fd80502f7d4650e7f39650dbde81b3f704e1
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-handoff.log b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-handoff.log
new file mode 100644
index 000000000..10fbc1aeb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-handoff.log
@@ -0,0 +1,15 @@
+== owner direction quoted at source.md line 36
+- Owner direction (2026-12-01 22:57 UTC): build this change set as the findings and the pull request 1035 description say, that is the Diffgate fold and the written record of the retired variants (Ledger, Ponytail, Armb); open it with `/sc:pr-submit --monitor 3 --base integration`, with `Refs #877` (or `Fixes #877` only if it completes the issue); never merge.
+== hand-off paragraph of the plan (Task 6)
+151:Hand-off for the owner's session (MF-3; carried text: no
+== each point of source.md:36 against the hand-off paragraph
+present in both: /sc:pr-submit --monitor 3 --base integration
+present in both: Refs #877
+present in both: Fixes #877
+present in both: never merge
+== quoted files exist in the located package folder
+test -f ok: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retirements.md
+test -f ok: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log
+== closing block of t5-checks.log
+BASE: ca3435a9bd91feccad28811a70d9d692baa1887e
+== post-open check (step 5 of the hand-off) is the owner's and runs after the pull request opens; it is not run here
diff --git a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log
new file mode 100644
index 000000000..d49bdb75d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log
@@ -0,0 +1,28 @@
+MB=ca3435a9bd91feccad28811a70d9d692baa1887e (read back from .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/base-sha.txt)
+== scratch demonstration 1: a copy of document_review_loop_prompts.md at an untracked path must be printed by the untracked half
+META git-exit=0 printed: [t6-scratch-prompts-copy.md]
+DEMO 1 OK: the untracked half can fail
+scratch file removed
+== scratch demonstration 2: a copy of the archive file inside the package must be printed by the hash half
+META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=35 findings-hashes=44 printed: [d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1]
+DEMO 2 OK: the hash half can fail
+scratch file removed
+== tracked half: git diff --name-only against the base, minus the allow-list (must print nothing)
+META git-exit=0 printed: []
+tracked half: empty
+== untracked half: git ls-files --others --exclude-standard, minus the allow-list (must print nothing)
+META git-exit=0 printed: []
+untracked half: empty
+== hash half: package file hashes against the 64-character hashes of findings.md (must print nothing)
+META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=34 findings-hashes=44 printed: []
+hash half: empty
+SCOPE CHECK OK
+staged: git add .dev/tasks
+untracked paths under .dev/tasks after staging (must be 0): 0
+== git diff --cached --name-only (only paths under .dev/tasks/ may appear; nothing under .claude/)
+      5 .dev/tasks/archive/TASK-WF-foldDiffgate-20261201-215521/...
+      5 .dev/tasks/archive/TASK-WF-foldDiffgate2-20261201-230039/...
+      8 .dev/tasks/archive/TASK-WF-foldDiffgate2-20261202-000149/...
+     40 .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/...
+paths staged outside .dev/tasks/: 0
+paths staged under .claude/: 0
diff --git a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh
new file mode 100644
index 000000000..459c4385f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh
@@ -0,0 +1,97 @@
+#!/usr/bin/env bash
+# Task 6 scope check (plan Task 6): allow-list over tracked and untracked changes, archive-hash check, scratch demonstrations, staging.
+# Run from the worktree root. Every shell call starts fresh: PKG and MB are located and read back here.
+# Each half prints one META line first (git's own exit status, or the list sizes), then the offending paths.
+set -u -o pipefail
+PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)
+MB=$(cat "$PKG/artifacts/base-sha.txt")
+: "${MB:?}"
+git cat-file -e "$MB^{commit}" || exit 1
+LOG=$PWD/$PKG/artifacts/t6-scope.log
+ALLOW_PKG='^\.dev/tasks/[a-z-]+/TASK-WF-foldDiffgate2?-[0-9]{8}-[0-9]{6}/'
+FINDINGS=.dev/research/spec-panel-variants-877/findings.md
+ARCHIVE_FILE=.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md
+
+tracked_half() {
+  local tr rc
+  tr=$(git diff --name-only "$MB"); rc=$?
+  echo "META git-exit=$rc"
+  printf '%s\n' "$tr" | grep -v '^$' \
+    | grep -vxF -e src/superclaude/commands/spec-panel.md -e plugins/superclaude/commands/spec-panel.md \
+        -e tests/skills/test_spec_panel_diffgate_fold.py -e tests/skills/test_spec_panel_review_loop.py \
+        -e tests/skills/test_review_loop_extension.py -e tests/skills/test_review_severity_mapping.py \
+        -e tests/skills/test_review_severity_rule.py \
+    | grep -vE "$ALLOW_PKG"
+  return 0
+}
+untracked_half() {
+  local ut rc
+  ut=$(git ls-files --others --exclude-standard); rc=$?
+  echo "META git-exit=$rc"
+  printf '%s\n' "$ut" | grep -v '^$' \
+    | grep -vxF -e tests/skills/test_spec_panel_diffgate_fold.py \
+    | grep -vE "$ALLOW_PKG" | grep -vE '^\.dev/issues/' | grep -vE '^\.dev/reflect/'
+  return 0
+}
+hash_half() {
+  local raw1 raw2 h1 h2 n1 n2 frc grc crc common
+  raw1=$(find "$PKG" -type f -exec sha256sum {} +); frc=$?
+  h1=$(printf '%s\n' "$raw1" | awk '{print $1}' | sort -u)
+  raw2=$(grep -oE '[0-9a-f]{64}' "$FINDINGS"); grc=$?
+  h2=$(printf '%s\n' "$raw2" | sort -u)
+  n1=$(printf '%s\n' "$h1" | grep -c .); n2=$(printf '%s\n' "$h2" | grep -c .)
+  crc=skipped; common=""
+  if [ "$n1" -gt 0 ] && [ "$n2" -gt 0 ]; then
+    common=$(comm -12 <(printf '%s\n' "$h1") <(printf '%s\n' "$h2")); crc=$?
+  else
+    common="EMPTY LIST: the comparison did not run"
+  fi
+  echo "META find-exit=$frc grep-exit=$grc comm-exit=$crc package-hashes=$n1 findings-hashes=$n2"
+  printf '%s\n' "$common"
+  return 0
+}
+meta() { printf '%s\n' "$1" | head -1; }
+body() { printf '%s\n' "$1" | tail -n +2 | grep -v '^$' || true; }
+
+BAD=0
+{
+echo "MB=$MB (read back from $PKG/artifacts/base-sha.txt)"
+
+echo "== scratch demonstration 1: a copy of document_review_loop_prompts.md at an untracked path must be printed by the untracked half"
+SCR=t6-scratch-prompts-copy.md
+cp src/superclaude/rules/prompts/document_review_loop_prompts.md "$SCR"
+RAW=$(untracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+case "$(body "$RAW")" in *"$SCR"*) echo "DEMO 1 OK: the untracked half can fail";; *) echo "DEMO 1 FAILED"; rm -- "$SCR"; exit 1;; esac
+rm -- "$SCR"; if test -e "$SCR"; then echo "scratch file still present"; else echo "scratch file removed"; fi
+
+echo "== scratch demonstration 2: a copy of the archive file inside the package must be printed by the hash half"
+SCR2="$PKG/artifacts/t6-scratch-archive-copy.md"
+cp "$ARCHIVE_FILE" "$SCR2"
+RAW=$(hash_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+case "$(body "$RAW")" in *d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1*) echo "DEMO 2 OK: the hash half can fail";; *) echo "DEMO 2 FAILED"; rm -- "$SCR2"; exit 1;; esac
+rm -- "$SCR2"; if test -e "$SCR2"; then echo "scratch file still present"; else echo "scratch file removed"; fi
+
+echo "== tracked half: git diff --name-only against the base, minus the allow-list (must print nothing)"
+RAW=$(tracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+if test -z "$(body "$RAW")"; then echo "tracked half: empty"; else echo "tracked half: NOT EMPTY"; BAD=1; fi
+
+echo "== untracked half: git ls-files --others --exclude-standard, minus the allow-list (must print nothing)"
+RAW=$(untracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+if test -z "$(body "$RAW")"; then echo "untracked half: empty"; else echo "untracked half: NOT EMPTY"; BAD=1; fi
+
+echo "== hash half: package file hashes against the 64-character hashes of findings.md (must print nothing)"
+RAW=$(hash_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+if test -z "$(body "$RAW")"; then echo "hash half: empty"; else echo "hash half: NOT EMPTY OR NOT RUN"; BAD=1; fi
+
+if [ "$BAD" = 1 ]; then echo "SCOPE CHECK FAILED: nothing staged"; exit 1; fi
+echo "SCOPE CHECK OK"
+git add .dev/tasks && echo "staged: git add .dev/tasks"
+echo "untracked paths under .dev/tasks after staging (must be 0): $(git ls-files --others --exclude-standard -- .dev/tasks | grep -c .)"
+echo "== git diff --cached --name-only (only paths under .dev/tasks/ may appear; nothing under .claude/)"
+git diff --cached --name-only | sed 's#^\(\.dev/tasks/[^/]*/[^/]*\)/.*#\1/...#' | sort | uniq -c
+echo "paths staged outside .dev/tasks/: $(git diff --cached --name-only | grep -vc '^\.dev/tasks/')"
+echo "paths staged under .claude/: $(git diff --cached --name-only | grep -c '^\.claude/')"
+} > "$LOG" 2>&1
+RC=$?
+cat "$LOG"
+exit $RC

--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log ---
MB=ca3435a9bd91feccad28811a70d9d692baa1887e (read back from .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/base-sha.txt)
== scratch demonstration 1: a copy of document_review_loop_prompts.md at an untracked path must be printed by the untracked half
META git-exit=0 printed: [t6-scratch-prompts-copy.md]
DEMO 1 OK: the untracked half can fail
scratch file removed
== scratch demonstration 2: a copy of the archive file inside the package must be printed by the hash half
META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=35 findings-hashes=44 printed: [d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1]
DEMO 2 OK: the hash half can fail
scratch file removed
== tracked half: git diff --name-only against the base, minus the allow-list (must print nothing)
META git-exit=0 printed: []
tracked half: empty
== untracked half: git ls-files --others --exclude-standard, minus the allow-list (must print nothing)
META git-exit=0 printed: []
untracked half: empty
== hash half: package file hashes against the 64-character hashes of findings.md (must print nothing)
META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=34 findings-hashes=44 printed: []
hash half: empty
SCOPE CHECK OK
staged: git add .dev/tasks
untracked paths under .dev/tasks after staging (must be 0): 0
== git diff --cached --name-only (only paths under .dev/tasks/ may appear; nothing under .claude/)
      5 .dev/tasks/archive/TASK-WF-foldDiffgate-20261201-215521/...
      5 .dev/tasks/archive/TASK-WF-foldDiffgate2-20261201-230039/...
      8 .dev/tasks/archive/TASK-WF-foldDiffgate2-20261202-000149/...
     40 .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/...
paths staged outside .dev/tasks/: 0
paths staged under .claude/: 0

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log ---
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-handoff.log ---
== owner direction quoted at source.md line 36
- Owner direction (2026-12-01 22:57 UTC): build this change set as the findings and the pull request 1035 description say, that is the Diffgate fold and the written record of the retired variants (Ledger, Ponytail, Armb); open it with `/sc:pr-submit --monitor 3 --base integration`, with `Refs #877` (or `Fixes #877` only if it completes the issue); never merge.
== hand-off paragraph of the plan (Task 6)
151:Hand-off for the owner's session (MF-3; carried text: no
== each point of source.md:36 against the hand-off paragraph
present in both: /sc:pr-submit --monitor 3 --base integration
present in both: Refs #877
present in both: Fixes #877
present in both: never merge
== quoted files exist in the located package folder
test -f ok: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/retirements.md
test -f ok: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log
== closing block of t5-checks.log
BASE: ca3435a9bd91feccad28811a70d9d692baa1887e
== post-open check (step 5 of the hand-off) is the owner's and runs after the pull request opens; it is not run here

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-handoff.log ---
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh ---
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

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh ---
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log
index f800e7159..d49bdb75d 100644
--- a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log
+++ b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log
@@ -4,7 +4,7 @@ META git-exit=0 printed: [t6-scratch-prompts-copy.md]
 DEMO 1 OK: the untracked half can fail
 scratch file removed
 == scratch demonstration 2: a copy of the archive file inside the package must be printed by the hash half
-META package-hashes=28 findings-hashes=44 printed: [d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1]
+META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=35 findings-hashes=44 printed: [d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1]
 DEMO 2 OK: the hash half can fail
 scratch file removed
 == tracked half: git diff --name-only against the base, minus the allow-list (must print nothing)
@@ -14,14 +14,15 @@ tracked half: empty
 META git-exit=0 printed: []
 untracked half: empty
 == hash half: package file hashes against the 64-character hashes of findings.md (must print nothing)
-META package-hashes=27 findings-hashes=44 printed: []
+META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=34 findings-hashes=44 printed: []
 hash half: empty
 SCOPE CHECK OK
 staged: git add .dev/tasks
+untracked paths under .dev/tasks after staging (must be 0): 0
 == git diff --cached --name-only (only paths under .dev/tasks/ may appear; nothing under .claude/)
       5 .dev/tasks/archive/TASK-WF-foldDiffgate-20261201-215521/...
       5 .dev/tasks/archive/TASK-WF-foldDiffgate2-20261201-230039/...
       8 .dev/tasks/archive/TASK-WF-foldDiffgate2-20261202-000149/...
-     33 .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/...
+     40 .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/...
 paths staged outside .dev/tasks/: 0
 paths staged under .claude/: 0
diff --git a/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh
new file mode 100644
index 000000000..459c4385f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6_scope.sh
@@ -0,0 +1,97 @@
+#!/usr/bin/env bash
+# Task 6 scope check (plan Task 6): allow-list over tracked and untracked changes, archive-hash check, scratch demonstrations, staging.
+# Run from the worktree root. Every shell call starts fresh: PKG and MB are located and read back here.
+# Each half prints one META line first (git's own exit status, or the list sizes), then the offending paths.
+set -u -o pipefail
+PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)
+MB=$(cat "$PKG/artifacts/base-sha.txt")
+: "${MB:?}"
+git cat-file -e "$MB^{commit}" || exit 1
+LOG=$PWD/$PKG/artifacts/t6-scope.log
+ALLOW_PKG='^\.dev/tasks/[a-z-]+/TASK-WF-foldDiffgate2?-[0-9]{8}-[0-9]{6}/'
+FINDINGS=.dev/research/spec-panel-variants-877/findings.md
+ARCHIVE_FILE=.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md
+
+tracked_half() {
+  local tr rc
+  tr=$(git diff --name-only "$MB"); rc=$?
+  echo "META git-exit=$rc"
+  printf '%s\n' "$tr" | grep -v '^$' \
+    | grep -vxF -e src/superclaude/commands/spec-panel.md -e plugins/superclaude/commands/spec-panel.md \
+        -e tests/skills/test_spec_panel_diffgate_fold.py -e tests/skills/test_spec_panel_review_loop.py \
+        -e tests/skills/test_review_loop_extension.py -e tests/skills/test_review_severity_mapping.py \
+        -e tests/skills/test_review_severity_rule.py \
+    | grep -vE "$ALLOW_PKG"
+  return 0
+}
+untracked_half() {
+  local ut rc
+  ut=$(git ls-files --others --exclude-standard); rc=$?
+  echo "META git-exit=$rc"
+  printf '%s\n' "$ut" | grep -v '^$' \
+    | grep -vxF -e tests/skills/test_spec_panel_diffgate_fold.py \
+    | grep -vE "$ALLOW_PKG" | grep -vE '^\.dev/issues/' | grep -vE '^\.dev/reflect/'
+  return 0
+}
+hash_half() {
+  local raw1 raw2 h1 h2 n1 n2 frc grc crc common
+  raw1=$(find "$PKG" -type f -exec sha256sum {} +); frc=$?
+  h1=$(printf '%s\n' "$raw1" | awk '{print $1}' | sort -u)
+  raw2=$(grep -oE '[0-9a-f]{64}' "$FINDINGS"); grc=$?
+  h2=$(printf '%s\n' "$raw2" | sort -u)
+  n1=$(printf '%s\n' "$h1" | grep -c .); n2=$(printf '%s\n' "$h2" | grep -c .)
+  crc=skipped; common=""
+  if [ "$n1" -gt 0 ] && [ "$n2" -gt 0 ]; then
+    common=$(comm -12 <(printf '%s\n' "$h1") <(printf '%s\n' "$h2")); crc=$?
+  else
+    common="EMPTY LIST: the comparison did not run"
+  fi
+  echo "META find-exit=$frc grep-exit=$grc comm-exit=$crc package-hashes=$n1 findings-hashes=$n2"
+  printf '%s\n' "$common"
+  return 0
+}
+meta() { printf '%s\n' "$1" | head -1; }
+body() { printf '%s\n' "$1" | tail -n +2 | grep -v '^$' || true; }
+
+BAD=0
+{
+echo "MB=$MB (read back from $PKG/artifacts/base-sha.txt)"
+
+echo "== scratch demonstration 1: a copy of document_review_loop_prompts.md at an untracked path must be printed by the untracked half"
+SCR=t6-scratch-prompts-copy.md
+cp src/superclaude/rules/prompts/document_review_loop_prompts.md "$SCR"
+RAW=$(untracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+case "$(body "$RAW")" in *"$SCR"*) echo "DEMO 1 OK: the untracked half can fail";; *) echo "DEMO 1 FAILED"; rm -- "$SCR"; exit 1;; esac
+rm -- "$SCR"; if test -e "$SCR"; then echo "scratch file still present"; else echo "scratch file removed"; fi
+
+echo "== scratch demonstration 2: a copy of the archive file inside the package must be printed by the hash half"
+SCR2="$PKG/artifacts/t6-scratch-archive-copy.md"
+cp "$ARCHIVE_FILE" "$SCR2"
+RAW=$(hash_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+case "$(body "$RAW")" in *d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1*) echo "DEMO 2 OK: the hash half can fail";; *) echo "DEMO 2 FAILED"; rm -- "$SCR2"; exit 1;; esac
+rm -- "$SCR2"; if test -e "$SCR2"; then echo "scratch file still present"; else echo "scratch file removed"; fi
+
+echo "== tracked half: git diff --name-only against the base, minus the allow-list (must print nothing)"
+RAW=$(tracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+if test -z "$(body "$RAW")"; then echo "tracked half: empty"; else echo "tracked half: NOT EMPTY"; BAD=1; fi
+
+echo "== untracked half: git ls-files --others --exclude-standard, minus the allow-list (must print nothing)"
+RAW=$(untracked_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+if test -z "$(body "$RAW")"; then echo "untracked half: empty"; else echo "untracked half: NOT EMPTY"; BAD=1; fi
+
+echo "== hash half: package file hashes against the 64-character hashes of findings.md (must print nothing)"
+RAW=$(hash_half); echo "$(meta "$RAW") printed: [$(body "$RAW")]"
+if test -z "$(body "$RAW")"; then echo "hash half: empty"; else echo "hash half: NOT EMPTY OR NOT RUN"; BAD=1; fi
+
+if [ "$BAD" = 1 ]; then echo "SCOPE CHECK FAILED: nothing staged"; exit 1; fi
+echo "SCOPE CHECK OK"
+git add .dev/tasks && echo "staged: git add .dev/tasks"
+echo "untracked paths under .dev/tasks after staging (must be 0): $(git ls-files --others --exclude-standard -- .dev/tasks | grep -c .)"
+echo "== git diff --cached --name-only (only paths under .dev/tasks/ may appear; nothing under .claude/)"
+git diff --cached --name-only | sed 's#^\(\.dev/tasks/[^/]*/[^/]*\)/.*#\1/...#' | sort | uniq -c
+echo "paths staged outside .dev/tasks/: $(git diff --cached --name-only | grep -vc '^\.dev/tasks/')"
+echo "paths staged under .claude/: $(git diff --cached --name-only | grep -c '^\.claude/')"
+} > "$LOG" 2>&1
+RC=$?
+cat "$LOG"
+exit $RC

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC1 at=.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-scope.log:17 anchor="each with its own exit status captured" chk=y,n,n,n family=hash-half-exit-status fix="capture the exit status of find before awk/sort, print it on the hash half's META line, re-run" first=start origin=new: the hash half records no exit status (its META line holds list sizes only).
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t6-handoff.log:1 anchor="Stage the package: `git add .dev/tasks`." chk=n,n,n,y family=unstaged-package-file fix="re-run git add .dev/tasks after t6-handoff.log is written" first=start origin=new: t6-handoff.log was written after the staging step and is untracked.

Saved-probe re-check hit locations (may be empty): 7:META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=35 findings-hashes=44 printed: [d144aa097ea1558515848cc44efe6837f9f47e42db20a84fcccc68328fbaa4e1]
17:META find-exit=0 grep-exit=0 comm-exit=0 package-hashes=34 findings-hashes=44 printed: []
untracked under .dev/tasks:
(end)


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
