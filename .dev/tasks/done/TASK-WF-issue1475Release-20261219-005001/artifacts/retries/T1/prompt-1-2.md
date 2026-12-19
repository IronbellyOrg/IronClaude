f1b6a22ebae833dc4f68c71d05dc4d8c1467588d
Review one task for spec compliance.

Task brief: ## Task 1: Add an install only scenario to the shared install script

Edit `docs/testing/release/e2e-install.sh`. Add one scenario word, `INSTALL`, next to `U1 U2 U3 A1 A2 A3 A4`: accept it in the scenario `case` (line 57) and in the usage text (line 40) and header comment (line 14 to 15). The scenario function is `sc_install() { fresh_candidate "$ROOT/inst"; do_install "$ROOT/inst"; }`, called from the dispatch `case` (line 512), so it reuses the existing install steps and copies none of them. It needs no baseline. Its home is `$ROOT/inst/home`, its tool links are `$ROOT/inst/shims` and its package bin folder is `$ROOT/inst/home/.local/bin`. At the end of a GREEN run, keep the root for `INSTALL` as for `A4` (lines 531 to 533), with its own `kept:` line saying that the install is used by a later step and is removed with its literal path; the run still prints `ROOT=`, `REAL_HOME_UNCHANGED` or `REAL_HOME_CHANGED`, and `RESULT:`. Add the scenario to the usage line and one sentence to "The shared install script" in `docs/testing/release/README.md` (line 104 onward).

Add one test to `tests/skills/test_release_testing_e2e_install.py`, next to `test_a4_real_path_is_green_when_nothing_leaks_and_keeps_its_root` (line 586), using the `stub_bin` fixture: a real path run of `--scenario INSTALL --candidate HEAD` ends `RESULT: GREEN` with `REAL_HOME_UNCHANGED`, keeps its root, and the stand-in install is found under `<root>/inst/home/.claude`.

Dependents that must keep working: rows U1 to U3 and A1 to A4 in `docs/testing/release/XC-cross-cutting.md` and every existing test of `tests/skills/test_release_testing_e2e_install.py` (the seven scenarios are unchanged).

Acceptance criteria:
- T1.AC1: `bash docs/testing/release/e2e-install.sh --scenario INSTALL --candidate <commit> --dry-run` prints a plan, `ROOT=`, `REAL_HOME_UNCHANGED (dry run...` and exits 0; `--scenario INSTALL` without `--baseline` is accepted.
- T1.AC2: The new test passes and fails when the scenario is removed from the script.
- T1.AC3: `uv run pytest tests/skills/test_release_testing_e2e_install.py -v` passes in full, including the test that checks the script text for tag literals and branch names.
- T1.AC4: Start state: none, launch path unchanged: docs/testing/release/e2e-install.sh:57


Global constraints: 
- Clay's "Build small" order of 18 Dec binds this plan: reuse what exists (`step_entries`, `load_steps`, `catalogue_rows`, `origin_repo`, `make_work`, `parse_flags`, the evidence form `record.sh result` checks, and `e2e-install.sh`), copy no stage logic, and add no framework, option, configuration file, module or test the issue does not ask for.
- Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Tests cover script behaviour only: one small test per behaviour the issue names, added to an existing test file where one fits. No test pins prose, no test per error code, no broken copy tests, no edge case matrix.
- Prose says what the session does; rules live in the script. No new rules and no new rules file about how skills are designed.
- Plain English, plain ASCII punctuation (no em or en dashes) in every changed text. A script types no branch name and no version tag (`tests/skills/test_release_testing_e2e_install.py` checks the install script for both).
- The new `CHANGELOG.md` heading under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit under `src/superclaude/` and `docs/` only, never under `.claude/`; run `make sync-dev` and `make verify-sync` afterwards.
- Only the sub-issue 7 work: the runner does not run Tier C, `GnnC` rows, row `R1` or any `[PERSON]` step, and it decides no verdict.


Start sha: f1b6a22ebae833dc4f68c71d05dc4d8c1467588d
Diff against the start snapshot: git diff <start tree> <current tree> over the files this task delivered (untracked files included; the repository root is the current directory)
```diff
diff --git a/docs/testing/release/README.md b/docs/testing/release/README.md
index 47c3891ea..9a950dfb0 100644
--- a/docs/testing/release/README.md
+++ b/docs/testing/release/README.md
@@ -106,9 +106,11 @@ The entry then holds only that line and a new `**Expected result:**` for this re
 Rows U1 to U3 and A1 to A4 call one script, run from the root of a clone that holds `<head>` (and `<baseline>` where it is named):
 
 ```bash
-bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4> --candidate <head> [--baseline <baseline>] [--dry-run]
+bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4|INSTALL> --candidate <head> [--baseline <baseline>] [--dry-run]
 ```
 
+`--scenario INSTALL` is no test row: it installs the candidate into a throwaway HOME and prints `ROOT=<dir>` (the install is in `<dir>/inst`), and it keeps that root. The test runner (`scripts/run-test.sh` of the skill) uses it for the group rows.
+
 `--dry-run` prints the plan (one `PLAN` line per step, each command shown under `env -i`) and installs, downloads and creates nothing; it ends with the same line forms, marked `(dry run ...)` so a dry transcript is never mistaken for a run, and exits 0. A baseline is required for U2, A1 and A2 (the other scenarios do not read it). The script reads the URL of `origin` itself (as an `https` URL, with any user name or password removed) and types no version tag. It prints these lines, which the rows read:
 
 | Line | Meaning |
diff --git a/docs/testing/release/e2e-install.sh b/docs/testing/release/e2e-install.sh
index d31d13eb1..c6eb99c7e 100755
--- a/docs/testing/release/e2e-install.sh
+++ b/docs/testing/release/e2e-install.sh
@@ -12,8 +12,11 @@
 #   - it adds the read-only home, the symlink, the foreign-hook, the malformed-file and fake-token cases.
 #
 # Usage (from the root of a clone that holds the candidate, and the baseline where one is named):
-#   bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4> --candidate <head> \
+#   bash docs/testing/release/e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4|INSTALL> --candidate <head> \
 #        [--baseline <baseline>] [--dry-run]
+# INSTALL only installs the candidate into a throwaway HOME ($ROOT/inst/home, tools in $ROOT/inst/shims,
+# package bin in $ROOT/inst/home/.local/bin), prints ROOT=<dir> and keeps the root for the caller
+# (scripts/run-test.sh of the sc-release-testing-protocol skill removes it after its run).
 #
 # Safety rules this script keeps:
 #   - Every command of a scenario runs under `env -i` with HOME pinned to a throwaway folder. The one
@@ -24,7 +27,8 @@
 #   - It never publishes anything, never moves a tag or a branch, and writes to no repository. The network
 #     is used only by what a package install of the candidate needs (pipx, the codegraph download).
 #   - It refuses to run as root (root ignores file modes, so the read-only case could not fail).
-#   - It removes only its own throwaway root, after a GREEN run (not for A4, whose row greps the root).
+#   - It removes only its own throwaway root, after a GREEN run (not for A4, whose row greps the root,
+#     and not for INSTALL, whose root the caller uses).
 #
 # Output lines the rows read: ROOT=, pinned claude:, SOURCE:, REAL_HOME_UNCHANGED or REAL_HOME_CHANGED,
 # HOOK before / HOOK after (U2), "A4: injected ..." (A4) and RESULT: GREEN or RESULT: RED:<checks>.
@@ -37,7 +41,7 @@ umask 077
 DONE=0
 trap 'if [ "$DONE" != 1 ]; then echo "RESULT: RED: aborted"; fi' EXIT
 red() { DONE=1; echo "RESULT: RED: $1"; exit 1; }
-usage_fail() { echo "usage: e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4> --candidate <head> [--baseline <baseline>] [--dry-run]" >&2; echo "error: $1" >&2; DONE=1; echo "RESULT: RED: usage"; exit 2; }
+usage_fail() { echo "usage: e2e-install.sh --scenario <U1|U2|U3|A1|A2|A3|A4|INSTALL> --candidate <head> [--baseline <baseline>] [--dry-run]" >&2; echo "error: $1" >&2; DONE=1; echo "RESULT: RED: usage"; exit 2; }
 
 # The two fake values belong to scenario A4 alone: take them, then remove them from the environment.
 A4_GH=${GH_TOKEN-}
@@ -54,7 +58,7 @@ while [ $# -gt 0 ]; do
     *)           usage_fail "unknown argument: $1" ;;
   esac
 done
-case "$SCEN" in U1|U2|U3|A1|A2|A3|A4) ;; *) usage_fail "--scenario must be one of U1 U2 U3 A1 A2 A3 A4" ;; esac
+case "$SCEN" in U1|U2|U3|A1|A2|A3|A4|INSTALL) ;; *) usage_fail "--scenario must be one of U1 U2 U3 A1 A2 A3 A4 INSTALL" ;; esac
 [ -n "$CAND" ] || usage_fail "--candidate is required"
 case "$CAND" in -*) usage_fail "a candidate may not start with a dash" ;; esac
 case "$BASE" in -*) usage_fail "a baseline may not start with a dash" ;; esac
@@ -473,6 +477,12 @@ sc_a4() {  # the install steps of U1 with the two fake values in the environment
   chk a4_no_leak a4_no_leak
 }
 
+sc_install() {  # only the install of U1: the candidate in a throwaway HOME, for the runner of a group row
+  local S=$ROOT/inst
+  fresh_candidate "$S"
+  do_install "$S"
+}
+
 # ---- set up, run, verdict ------------------------------------------------------------------------------
 cleanup_root() {  # removes only the root this run made
   case "$ROOT" in /tmp/rt-install.????????) ;; *) echo "cleanup: refusing the path $ROOT"; return 1 ;; esac
@@ -509,7 +519,7 @@ else
 fi
 
 case "$SCEN" in
-  U1) sc_u1 ;; U2) sc_u2 ;; U3) sc_u3 ;; A1) sc_a1 ;; A2) sc_a2 ;; A3) sc_a3 ;; A4) sc_a4 ;;
+  U1) sc_u1 ;; U2) sc_u2 ;; U3) sc_u3 ;; A1) sc_a1 ;; A2) sc_a2 ;; A3) sc_a3 ;; A4) sc_a4 ;; INSTALL) sc_install ;;
 esac
 
 if [ "$DRY" = 1 ]; then
@@ -529,6 +539,7 @@ if [ -n "$FAILS" ]; then
   echo "RESULT: RED:$FAILS"; exit 1
 fi
 if [ "$SCEN" = A4 ]; then echo "kept: $ROOT (row A4 greps it; remove it with its literal path)"
+elif [ "$SCEN" = INSTALL ]; then echo "kept: $ROOT (the caller uses the install; remove it with its literal path)"
 elif cleanup_root; then echo "cleanup: removed $ROOT"
 else echo "kept: $ROOT (it could not be removed; remove it with its literal path)"; fi
 echo "RESULT: GREEN"; exit 0
diff --git a/tests/skills/test_release_testing_e2e_install.py b/tests/skills/test_release_testing_e2e_install.py
index b278db765..16255008f 100644
--- a/tests/skills/test_release_testing_e2e_install.py
+++ b/tests/skills/test_release_testing_e2e_install.py
@@ -610,6 +610,28 @@ def test_a4_real_path_is_green_when_nothing_leaks_and_keeps_its_root(
         shutil.rmtree(root, ignore_errors=True)
 
 
+@not_root
+def test_install_scenario_installs_the_candidate_and_keeps_its_root(
+    repo, tmp_path, stub_bin
+):
+    bin_dir, _flags = stub_bin
+    result = run_script(
+        repo, _env(tmp_path, bin_dir), "--scenario", "INSTALL", "--candidate", "HEAD"
+    )
+    out = result.stdout
+    root = _root_of(out)
+    try:
+        assert result.returncode == 0, out + result.stderr
+        assert re.search(r"^REAL_HOME_UNCHANGED$", out, re.M)
+        assert "RESULT: GREEN" in out
+        assert (
+            root / "inst" / "home" / ".claude" / "commands" / "sc" / "a.md"
+        ).is_file()
+        assert (root / "inst" / "home" / ".local" / "bin" / "superclaude").is_file()
+    finally:
+        shutil.rmtree(root, ignore_errors=True)
+
+
 @not_root
 def test_a4_real_path_is_red_when_the_install_prints_the_token(
     repo, tmp_path, stub_bin
@@ -830,6 +852,7 @@ def test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts(
         "file-tests.sh",
         "promote.sh",
         "record.sh",
+        "run-test.sh",
     ]
     for name in (
         "build-template.sh",
@@ -837,13 +860,20 @@ def test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts(
         "file-tests.sh",
         "promote.sh",
         "record.sh",
+        "run-test.sh",
     ):
         syntax = subprocess.run(
             [BASH, "-n", str(scripts / name)], capture_output=True, text=True
         )
         assert syntax.returncode == 0, (name, syntax.stderr)
     # Run from the installed folder, each script loads its library and prints its own usage.
-    for name in ("build-template.sh", "file-tests.sh", "promote.sh", "record.sh"):
+    for name in (
+        "build-template.sh",
+        "file-tests.sh",
+        "promote.sh",
+        "record.sh",
+        "run-test.sh",
+    ):
         run = subprocess.run(
             [BASH, str(scripts / name)],
             capture_output=True,
```
Codegraph context: index_state: absent; checked_at: 2026-12-19T00:53:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1475. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
