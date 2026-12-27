34f7be65ac670789d305392d2d9cea2c23203483
Review one task for spec compliance.

Task brief: ## Task 1: Fix the inventory script of the cleanup audit

Change `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`.

- C-0712: check git in the target, not the current folder; list and filter paths relative to the target in both the git and the find branch; fail with a message and a non-zero exit when `git ls-files` fails. A `SCOPE_FILE` given as a relative path still resolves from the caller's folder. Printed paths keep the target prefix (none when the target is `.`), so the reader of the list can still open them.
- C-0713: classify on the target-relative path, with the test rule before the extension rules. Match test folders and test file names (`tests/`, `test_*`, `*_test.*`, `*.test.*`, `*.spec.*`, `*_spec.*`), not any name containing `test` or `spec`. Each folder rule also matches that folder at the top of the target, and a test shows a top-level `components/x.js` as frontend (R2:M7).
- C-0714: keep the batch counters outside a pipeline subshell, so batches are numbered once across all domains.
- C-0786: make the header describe the `EXCLUDE:` line form and drop empty or blank patterns before joining them.
- C-0787: delete the unused counting loop and classify the file list once.

Covers: REQ-1782002, REQ-1782004

Acceptance criteria:
- T1.AC1: A test in `tests/skills/test_repo_inventory_nongit.py` (or a new file beside it) builds a temporary repository of 120 files in more than one domain, runs the script with batch size 50 and asserts exactly 3 batches numbered 1 to 3, none with more than 50 files.
- T1.AC2: Tests that fail on the old script also cover: a target outside the current repository, a `tests/test_x.py` file landing in the tests domain, a blank `EXCLUDE:` line not emptying the list, a target under a dot-named folder still listing its files (in a git repository and outside one), and a failing `git ls-files` exiting non-zero (R2:M6).
- T1.AC3: The existing tests of `tests/skills/test_repo_inventory_nongit.py` still pass.
- T1.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:11
- T1.AC5: `./artifacts/outcomes-part1.md` has one line each for C-0712, C-0713, C-0714, C-0786 and C-0787.
Global constraints: - Delivery is in four parts, one per phase below, each with its own pull request. One `/sc:implement` run delivers exactly one part: it runs only that phase's tasks, stops at the end of the phase and leaves this package open for the next part. The first run delivers Part 1. The request that starts `/sc:implement` names that phase's task numbers as its scope (R2:M9). Each part's pull request is opened after its implement run ends, with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (R2:M3).
- Each task records one line per statement it handles in `./artifacts/outcomes-part<phase number>.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). The owner ordered on 2026-12-27 that no follow-up issues are filed, so `known note` replaces the issue's "moved to a named follow-up issue". These lines go into the pull request body of the part, where each `fixed` line also names its commit id (R2:M4).
- A security statement left open as a known note is marked `SECURITY OPEN` on its line.
- Most statements were not re-read by the audit report: read the real code first, and record `not a defect` with the line when the statement does not hold. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 34f7be65ac670789d305392d2d9cea2c23203483
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
new file mode 100644
index 0000000000..038a3fe7b5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
@@ -0,0 +1,7 @@
+# Outcomes, Part 1
+
+- C-0712: fixed. `sc-cleanup-audit-protocol/scripts/repo-inventory.sh` lists and filters paths relative to the target; tests in `tests/skills/test_repo_inventory_batches.py` (outside repository, dot folder, failing file listing).
+- C-0713: fixed. Same script, test rule before extension rules; test `test_test_files_and_top_level_folders_are_classified`.
+- C-0714: fixed. Same script, batch loop reads a here-document; test `test_batches_are_numbered_once_across_domains`.
+- C-0786: fixed. Same script, header states the EXCLUDE form and blank patterns are dropped; test `test_blank_exclude_line_does_not_empty_the_list`.
+- C-0787: fixed. Same script classifies the list once; test `test_test_files_and_top_level_folders_are_classified` covers the single-pass output.
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh b/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
index c0456419f6..e048af9e94 100755
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
+++ b/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
@@ -2,7 +2,8 @@
 # repo-inventory.sh — File inventory for /sc:cleanup-audit
 # Usage: repo-inventory.sh [target-path] [batch-size]
 # Optional env:
-#   SCOPE_FILE=path   — per-project file; one extra regex per line, '#' for comments
+#   SCOPE_FILE=path   — per-project file; each line 'EXCLUDE: <regex>' adds one exclusion,
+#                       matched against the path relative to TARGET; other lines are ignored
 #                       (default: $TARGET/.claude-audit/SCOPE.md if present)
 # Output: Domain-grouped file inventory with batch assignments
 
@@ -19,11 +20,12 @@ SCOPE_FILE="${SCOPE_FILE:-$TARGET/.claude-audit/SCOPE.md}"
 # Rule 3 — audit output: .claude-audit/ is itself an audit-artifact dir.
 DEFAULT_EXCLUDES='^(\.|.*/\.)|^_bmad/|^_bmad-output/|^_planning-input/|^\.claude-audit/'
 
-# Per-project SCOPE.md may add extra patterns (lines starting with "EXCLUDE: ")
+# Per-project SCOPE.md may add extra patterns (lines starting with "EXCLUDE: ").
+# A blank pattern is dropped: an empty alternative would exclude every path.
 EXTRA_EXCLUDES=""
 if [ -f "$SCOPE_FILE" ]; then
     EXTRA_EXCLUDES=$(grep -E '^EXCLUDE: ' "$SCOPE_FILE" 2>/dev/null \
-        | sed -E 's/^EXCLUDE: +//' | paste -sd'|' -)
+        | sed -E 's/^EXCLUDE: +//' | grep -v -E '^[[:space:]]*$' | paste -sd'|' -)
 fi
 
 apply_scope() {
@@ -51,26 +53,15 @@ if [ ! -d "$TARGET" ]; then
 fi
 
 # --- File Enumeration ---
-# Use git ls-files for .gitignore-respecting enumeration
-# Fall back to find if not in a git repo
-# NOTE: `apply_scope` may return >=2 (invalid exclusion regex). Under `set -e`,
-# a non-zero command-substitution assignment aborts the script AT THE ASSIGNMENT
-# LINE — before any `rc=$?` / `exit 1` diagnostic could run. We therefore GUARD
-# the substitution inside an `if` (the only context where `set -e` is suppressed
-# for a non-zero substitution) so the SCOPE.md-naming diagnostic actually fires.
-_scope_err="ERROR: invalid exclusion regex from EXCLUDE lines in $SCOPE_FILE (grep reported a malformed extended-regex; fix the EXCLUDE: pattern)"
-if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
-    if FILE_LIST=$(git ls-files -- "$TARGET" 2>/dev/null | apply_scope); then
-        :
-    else
-        rc=$?
-        if [ "$rc" -ge 2 ]; then
-            echo "$_scope_err" >&2
-            exit 1
-        fi
+# Both branches list paths RELATIVE to TARGET, so the anchored exclusions apply
+# wherever TARGET lives. git ls-files respects .gitignore; find is the fallback.
+if git -C "$TARGET" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
+    if ! RAW_LIST=$(git -C "$TARGET" -c core.quotePath=false ls-files); then
+        echo "ERROR: git ls-files failed in '$TARGET'" >&2
+        exit 1
     fi
 else
-    if FILE_LIST=$(find "$TARGET" -type f \
+    RAW_LIST=$(cd "$TARGET" && find . -type f \
         -not -path '*/.git/*' \
         -not -path '*/node_modules/*' \
         -not -path '*/__pycache__/*' \
@@ -85,17 +76,22 @@ else
         -not -path '*/.mypy_cache/*' \
         -not -path '*/.pytest_cache/*' \
         -not -path '*/coverage/*' \
-        2>/dev/null | sed 's|^\./||' | apply_scope); then
-        :
-    else
-        rc=$?
-        if [ "$rc" -ge 2 ]; then
-            echo "$_scope_err" >&2
-            exit 1
-        fi
-    fi
+        2>/dev/null | sed 's|^\./||')
 fi
 
+# NOTE: `apply_scope` returns >=2 on an invalid exclusion regex; the `if` keeps
+# `set -e` from aborting before the SCOPE.md-naming diagnostic fires.
+if ! FILE_LIST=$(printf '%s\n' "$RAW_LIST" | apply_scope); then
+    echo "ERROR: invalid exclusion regex from EXCLUDE lines in $SCOPE_FILE (grep reported a malformed extended-regex; fix the EXCLUDE: pattern)" >&2
+    exit 1
+fi
+
+# Printed paths carry the target prefix, so a reader of the list can open them.
+case "$TARGET" in
+    .|./) PREFIX="" ;;
+    *) PREFIX="${TARGET%/}/" ;;
+esac
+
 # Echo the active scope rules for transparency
 echo "=== ACTIVE SCOPE RULES ==="
 echo "  Default excludes: $DEFAULT_EXCLUDES"
@@ -117,10 +113,13 @@ echo "$FILE_LIST" | sed 's/.*\.//' | sort | uniq -c | sort -rn | head -20
 echo ""
 
 # --- Domain Classification ---
-# Classify files into domains for batch grouping
+# Classify files into domains for batch grouping. The leading "/" lets every
+# folder rule match that folder at the top of the target too.
 classify_domain() {
-    file="$1"
+    file="/$1"
     case "$file" in
+        */tests/*|*/test/*|*/__tests__/*|*/test_*|*_test.*|*.test.*|*.spec.*|*_spec.*)
+            echo "tests" ;;
         *Dockerfile*|*docker-compose*|*.yml|*.yaml|*Makefile|*Justfile|*.sh|*Jenkinsfile|*.tf|*.tfvars)
             echo "infrastructure" ;;
         */.github/*|*/.gitlab-ci*|*/.circleci/*|*/ci/*|*/deploy/*)
@@ -129,8 +128,6 @@ classify_domain() {
             echo "frontend" ;;
         *.py|*.go|*.rs|*.java|*.rb|*.php|*/api/*|*/services/*|*/models/*|*/controllers/*)
             echo "backend" ;;
-        *test*|*spec*)
-            echo "tests" ;;
         *.md|*.rst|*.txt|*.adoc|*/docs/*|*/doc/*)
             echo "documentation" ;;
         *.json|*.toml|*.ini|*.cfg|*.conf|*.env*|*.config*)
@@ -142,17 +139,19 @@ classify_domain() {
     esac
 }
 
+# One pass: "domain<TAB>path" per file, reused for the counts and the batches.
+CLASSIFIED=$(printf '%s\n' "$FILE_LIST" | while IFS= read -r file; do
+    [ -n "$file" ] || continue
+    printf '%s\t%s\n' "$(classify_domain "$file")" "$file"
+done)
+
+files_of() {
+    printf '%s\n' "$CLASSIFIED" | awk -v d="$1" 'index($0, d "\t") == 1 { print substr($0, length(d) + 2) }'
+}
+
 echo "=== DOMAIN DISTRIBUTION ==="
 for domain in infrastructure frontend backend tests documentation config assets other; do
-    count=0
-    echo "$FILE_LIST" | while IFS= read -r file; do
-        d=$(classify_domain "$file")
-        if [ "$d" = "$domain" ]; then
-            count=$((count + 1))
-        fi
-    done
-    # Use grep-based counting for accuracy
-    domain_count=$(echo "$FILE_LIST" | while IFS= read -r file; do classify_domain "$file"; done | grep -c "^${domain}$" 2>/dev/null || true)
+    domain_count=$(files_of "$domain" | grep -c . || true)
     if [ "$domain_count" -gt 0 ]; then
         printf "  %-15s %s files\n" "$domain:" "$domain_count"
     fi
@@ -166,32 +165,22 @@ file_count=0
 
 # Priority ordering: infrastructure > config > tests > backend > frontend > documentation > assets > other
 for domain in infrastructure config tests backend frontend documentation assets other; do
-    domain_files=$(echo "$FILE_LIST" | while IFS= read -r file; do
-        d=$(classify_domain "$file")
-        if [ "$d" = "$domain" ]; then
-            echo "$file"
-        fi
-    done)
-
-    if [ -z "$domain_files" ]; then
-        continue
-    fi
-
-    domain_total=$(echo "$domain_files" | grep -c . 2>/dev/null || true)
-    if [ "$domain_total" -eq 0 ]; then
-        continue
-    fi
+    domain_files=$(files_of "$domain")
+    [ -n "$domain_files" ] || continue
 
     echo ""
-    echo "## Domain: $domain ($domain_total files)"
+    echo "## Domain: $domain ($(printf '%s\n' "$domain_files" | grep -c .) files)"
 
-    echo "$domain_files" | while IFS= read -r file; do
+    # A here-document, not a pipe: the counters must survive the loop.
+    while IFS= read -r file; do
         if [ $((file_count % BATCH_SIZE)) -eq 0 ] && [ "$file_count" -gt 0 ]; then
             batch_num=$((batch_num + 1))
         fi
-        echo "  [batch-$batch_num] $file"
+        echo "  [batch-$batch_num] $PREFIX$file"
         file_count=$((file_count + 1))
-    done
+    done <<EOF
+$domain_files
+EOF
 done
 
 echo ""
diff --git a/tests/skills/test_repo_inventory_batches.py b/tests/skills/test_repo_inventory_batches.py
new file mode 100644
index 0000000000..00c4216d21
--- /dev/null
+++ b/tests/skills/test_repo_inventory_batches.py
@@ -0,0 +1,146 @@
+"""repo-inventory.sh: target-relative listing, domain classification and batch numbering."""
+
+from __future__ import annotations
+
+import os
+import re
+import subprocess
+from pathlib import Path
+
+SCRIPT = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh"
+)
+
+
+def _env() -> dict[str, str]:
+    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
+
+
+def _git(root: Path) -> None:
+    for args in (["init", "-q"], ["add", "-A"]):
+        subprocess.run(["git", *args], cwd=root, env=_env(), check=True)
+
+
+def _write(root: Path, *names: str) -> None:
+    for name in names:
+        path = root / name
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text("x\n")
+
+
+def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess:
+    return subprocess.run(
+        ["sh", str(SCRIPT), *args],
+        cwd=cwd,
+        env=_env(),
+        capture_output=True,
+        text=True,
+        check=False,
+    )
+
+
+def _listed(stdout: str) -> list[tuple[int, str]]:
+    found = re.findall(r"^  \[batch-(\d+)\] (.+)$", stdout, re.M)
+    return [(int(number), path) for number, path in found]
+
+
+def _domain(stdout: str, name: str) -> list[str]:
+    block = re.search(
+        rf"^## Domain: {name} \(\d+ files\)\n((?:  \[.*\n)+)", stdout, re.M
+    )
+    return re.findall(r"\] (.+)$", block.group(1), re.M) if block else []
+
+
+def test_batches_are_numbered_once_across_domains(tmp_path: Path) -> None:
+    _write(tmp_path, *(f"src/m{i}.py" for i in range(40)))
+    _write(tmp_path, *(f"docs/d{i}.md" for i in range(40)))
+    _write(tmp_path, *(f"conf/c{i}.json" for i in range(40)))
+    _git(tmp_path)
+
+    result = _run(tmp_path, ".", "50")
+
+    assert result.returncode == 0, result.stderr
+    batches = [number for number, _ in _listed(result.stdout)]
+    assert sorted(set(batches)) == [1, 2, 3]
+    assert [batches.count(number) for number in (1, 2, 3)] == [50, 50, 20]
+
+
+def test_target_outside_the_current_repository(tmp_path: Path) -> None:
+    here, there = tmp_path / "here", tmp_path / "there"
+    _write(here, "own.py")
+    _write(there, "a.py", "sub/b.py")
+    _git(here)
+
+    result = _run(here, str(there))
+
+    assert result.returncode == 0, result.stderr
+    assert {p for _, p in _listed(result.stdout)} == {
+        f"{there}/a.py",
+        f"{there}/sub/b.py",
+    }
+
+
+def test_target_under_a_dot_folder_in_git(tmp_path: Path) -> None:
+    _write(tmp_path, ".work/proj/a.py")
+    _git(tmp_path)
+
+    result = _run(tmp_path, ".work/proj")
+
+    assert [p for _, p in _listed(result.stdout)] == [".work/proj/a.py"], result.stdout
+
+
+def test_target_under_a_dot_folder_outside_git(tmp_path: Path) -> None:
+    _write(tmp_path, ".local/proj/a.py", ".local/proj/.secret")
+
+    result = _run(tmp_path, str(tmp_path / ".local/proj"))
+
+    assert [p for _, p in _listed(result.stdout)] == [f"{tmp_path}/.local/proj/a.py"]
+
+
+def test_test_files_and_top_level_folders_are_classified(tmp_path: Path) -> None:
+    _write(
+        tmp_path,
+        "tests/test_x.py",
+        "web/a.spec.tsx",
+        "components/x.js",
+        "src/latest.py",
+    )
+    _git(tmp_path)
+
+    out = _run(tmp_path, ".").stdout
+
+    assert sorted(_domain(out, "tests")) == ["tests/test_x.py", "web/a.spec.tsx"], out
+    assert _domain(out, "frontend") == ["components/x.js"], out
+    assert _domain(out, "backend") == ["src/latest.py"], out
+
+
+def test_blank_exclude_line_does_not_empty_the_list(tmp_path: Path) -> None:
+    _write(tmp_path, "keep.py", "drop.log", ".claude-audit/SCOPE.md")
+    (tmp_path / ".claude-audit/SCOPE.md").write_text(
+        "EXCLUDE: \\.log$\nEXCLUDE:    \n"
+    )
+
+    result = _run(tmp_path, ".")
+
+    assert [p for _, p in _listed(result.stdout)] == ["keep.py"], result.stdout
+
+
+def test_non_ascii_names_are_printed_unquoted(tmp_path: Path) -> None:
+    _write(tmp_path, "caf\u00e9.py")
+    _git(tmp_path)
+
+    out = _run(tmp_path, ".").stdout
+
+    assert _domain(out, "backend") == ["caf\u00e9.py"], out
+
+
+def test_failing_ls_files_is_an_error(tmp_path: Path) -> None:
+    _write(tmp_path, "a.py")
+    _git(tmp_path)
+    (tmp_path / ".git/index").write_text("not an index")
+
+    result = _run(tmp_path, ".")
+
+    assert result.returncode != 0
+    assert "git ls-files failed" in result.stderr

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
index 3c21f475a1..038a3fe7b5 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
@@ -4,4 +4,4 @@
 - C-0713: fixed. Same script, test rule before extension rules; test `test_test_files_and_top_level_folders_are_classified`.
 - C-0714: fixed. Same script, batch loop reads a here-document; test `test_batches_are_numbered_once_across_domains`.
 - C-0786: fixed. Same script, header states the EXCLUDE form and blank patterns are dropped; test `test_blank_exclude_line_does_not_empty_the_list`.
-- C-0787: fixed. Same script classifies the list once; no new test (no behaviour change).
+- C-0787: fixed. Same script classifies the list once; test `test_test_files_and_top_level_folders_are_classified` covers the single-pass output.
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh b/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
index 722963aec5..e048af9e94 100755
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
+++ b/src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
@@ -56,7 +56,7 @@ fi
 # Both branches list paths RELATIVE to TARGET, so the anchored exclusions apply
 # wherever TARGET lives. git ls-files respects .gitignore; find is the fallback.
 if git -C "$TARGET" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
-    if ! RAW_LIST=$(git -C "$TARGET" ls-files); then
+    if ! RAW_LIST=$(git -C "$TARGET" -c core.quotePath=false ls-files); then
         echo "ERROR: git ls-files failed in '$TARGET'" >&2
         exit 1
     fi
diff --git a/tests/skills/test_repo_inventory_batches.py b/tests/skills/test_repo_inventory_batches.py
index 2212fcf068..00c4216d21 100644
--- a/tests/skills/test_repo_inventory_batches.py
+++ b/tests/skills/test_repo_inventory_batches.py
@@ -126,6 +126,15 @@ def test_blank_exclude_line_does_not_empty_the_list(tmp_path: Path) -> None:
     assert [p for _, p in _listed(result.stdout)] == ["keep.py"], result.stdout
 
 
+def test_non_ascii_names_are_printed_unquoted(tmp_path: Path) -> None:
+    _write(tmp_path, "caf\u00e9.py")
+    _git(tmp_path)
+
+    out = _run(tmp_path, ".").stdout
+
+    assert _domain(out, "backend") == ["caf\u00e9.py"], out
+
+
 def test_failing_ls_files_is_an_error(tmp_path: Path) -> None:
     _write(tmp_path, "a.py")
     _git(tmp_path)

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.claude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:5 anchor="Edit under `src/superclaude/` only, then run `make sync-dev`" chk=n,n,n,y family=dev-copy-not-synced fix=run make sync-dev first=A1 origin=new: the development copy was not synced.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md:7 anchor="naming the changed file and test" chk=n,n,n,y family=outcome-line-format fix=name the covering test first=A1 origin=new: the C-0787 line names no test.
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:59 anchor=src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:59 chk=n,y,n,n family=git-quoted-paths fix=core.quotePath=false plus a test first=A1 origin=new: non-ASCII names are printed quoted and cannot be opened.
Saved-probe re-check hit locations (may be empty): 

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
