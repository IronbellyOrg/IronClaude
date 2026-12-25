d069ca1a116e7686a32bae9dd7dcffee28401e89
Review one task for spec compliance.

Task brief: 
## Task 3: Make the hook step of `install.sh` write through `write_settings` and stop when it cannot

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/install.sh`:

- Line 96: pass the installed skill folder `$TARGET_SKILL_DIR` to the inline Python step as a third argument.
- In the inline Python step, lines 159-168: remove the `shutil.copy2` to the fixed `.bak` name and the in-place `open(settings_path, "w")` write. Instead, only when `added` is not empty (the early exit at lines 155-157 for "Already registered" stays): set `sys.dont_write_bytecode = True` first, load `retention.py` from the installed skill folder with `importlib.util.spec_from_file_location`, and call its `write_settings(Path(settings_path), data)`. Print the backup's file name when one was written (in place of the fixed text of line 162), then the "Registered ... hook" line as today.
- If the writer cannot be loaded (file missing, import error, no `write_settings`) or the call raises, print one plain line that says the hooks were not registered, why, and that the settings file was not changed, and exit the Python step with a non-zero status. Because of `set -e` (line 24) the installer then stops before "Install complete" (line 181). Nothing writes the settings file in place as a fallback.
- The earlier exits of the step for a settings file that is not valid JSON or has the wrong shape (lines 122-136) stay as they are, with exit 0.
- The header comment (lines 12-14) says the hook step replaces the file in one step and keeps a stamped backup.
- The retention step (lines 176-180) is not changed.

Acceptance criteria:
- `test_install_sh_keeps_the_original_settings_in_a_backup`, `test_install_sh_replaces_settings_in_one_step`, `test_install_sh_stops_when_the_backup_cannot_be_written` and `test_install_sh_stops_when_the_writer_cannot_be_loaded` (F5) pass.
- After a run of `install.sh` in a temporary home, started from a copy of the skill made without `__pycache__` (as at test file line 7347; F1), the installed skill folder `<home>/.claude/skills/ccsession-tag/` holds no `__pycache__` folder (asserted in one of the new install tests).
- A second run of `install.sh` over the result changes nothing and prints "Already registered": `test_install_sh_second_run_changes_nothing` (F2) passes, and so do the other tests of the file that run `install.sh` (near lines 351, 1270, 1295 and 5552).
- The whole file `tests/unit/test_ccsession_tag.py` passes (a failure counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset); then `make lint` passes; then `make sync-dev` followed by `make verify-sync` reports the components in sync. Output saved to `./artifacts/t3-test.log`.
- `install.sh` contains no `open(settings_path, "w")` and no copy to a fixed `settings.json.bak`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/install.sh:96

AC ids: the bullets under 'Acceptance criteria:' are T3.AC1, T3.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-163140

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/install.sh`, `src/superclaude/skills/ccsession-tag/retention.py` and `tests/unit/test_ccsession_tag.py`. `tests/unit/test_install_ccsession.py` is not touched (issue 1766 is changing it). The packaged installer under `src/superclaude/cli/` is not changed; `src/superclaude/cli/install_keep.py` is only read.
- Out of scope: a lock against another program that writes the settings file between the read and the replace.
- Every test runs the installer or `retention.py` with a temporary home folder under pytest's `tmp_path` (`HOME` set to it, environment from the existing `_allowed_env()` helper). No test and no hand check runs either installer against the real home folder, and nothing under the real `~/.claude/` is read or written.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- `write_settings` keeps what it does today: a linked settings file stays a link and its target is updated, the file mode is kept, the new content is written to a temporary file in the same folder and moved into place with one `os.replace`, and the temporary file is removed when anything fails. The time format `%Y%m%dT%H%M%SZ` stays.
- The hook step never falls back to writing the settings file in place. A settings file that is not valid JSON, or whose top level or `hooks` value has the wrong type, is left untouched with the warnings printed today and exit 0 of that step.
- The retention step of `install.sh` (lines 176-180) keeps its rule: warn and continue.
- No existing test in `tests/unit/test_ccsession_tag.py` is removed or weakened.
- While building, run only `tests/unit/test_ccsession_tag.py` (the named tests, then the whole file). A failure in that file counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset, because the file reads the running session's settings. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: d069ca1a116e7686a32bae9dd7dcffee28401e89
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/ccsession-tag/install.sh b/src/superclaude/skills/ccsession-tag/install.sh
index 0637c8fe3..09a603a0f 100755
--- a/src/superclaude/skills/ccsession-tag/install.sh
+++ b/src/superclaude/skills/ccsession-tag/install.sh
@@ -11,7 +11,9 @@
 #   3. Creates ~/.claude/ccsession.env from the template if it doesn't exist.
 #   4. Registers the SessionStart, UserPromptSubmit and SessionEnd hooks in
 #      ~/.claude/settings.json (idempotent merge — preserves existing hooks,
-#      backs up before writing, safe on invalid JSON).
+#      safe on invalid JSON). The file is replaced in one step and the old one
+#      is kept as settings.json.bak.<UTC stamp>; if that cannot be done the
+#      install stops and the file is not changed.
 #   5. Sets cleanupPeriodDays to 90 in ~/.claude/settings.json when it is
 #      absent or lower (Claude Code's default of 30 days would delete named
 #      sessions; a larger value you chose, such as 365, is kept; see
@@ -93,10 +95,15 @@ echo "[4/4] Registering SessionStart, UserPromptSubmit and SessionEnd hooks:"
 echo "      Scripts:  $HOOKS_DIR"
 echo "      Settings: $SETTINGS"
 
-python3 - "$SETTINGS" "$HOOKS_DIR" <<'PYEOF'
-import json, os, sys, shutil
+python3 - "$SETTINGS" "$HOOKS_DIR" "$TARGET_SKILL_DIR" <<'PYEOF'
+import sys
 
-settings_path, hooks_dir = sys.argv[1], sys.argv[2]
+sys.dont_write_bytecode = True  # loading retention.py below leaves no __pycache__
+
+import importlib.util, json, os
+from pathlib import Path
+
+settings_path, hooks_dir, skill_dir = sys.argv[1], sys.argv[2], sys.argv[3]
 # (event, matcher or None, script)
 wanted = [
     ("SessionStart", "startup|resume", "session-start.sh"),
@@ -156,15 +163,21 @@ if not added:
     print("      Already registered — no change.")
     sys.exit(0)
 
-# Back up an existing file before modifying it.
-if os.path.exists(settings_path):
-    shutil.copy2(settings_path, settings_path + ".bak")
-    print("      Backed up existing settings to settings.json.bak")
-
-os.makedirs(os.path.dirname(settings_path), exist_ok=True)
-with open(settings_path, "w") as f:
-    json.dump(data, f, indent=2)
-    f.write("\n")
+# Write through write_settings of the installed retention.py: a stamped backup
+# under a name that is never reused, then one replace of the whole file. There is
+# no in-place fallback: when that cannot be done the install stops here.
+try:
+    spec = importlib.util.spec_from_file_location(
+        "ccsession_retention", os.path.join(skill_dir, "retention.py"))
+    retention = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(retention)
+    backup = retention.write_settings(Path(settings_path), data)
+except Exception as exc:
+    print("      ERROR: the hooks were not registered (%s: %s). %s was not changed."
+          % (type(exc).__name__, exc, settings_path))
+    sys.exit(1)
+if backup is not None:
+    print("      Backed up existing settings to %s" % backup.name)
 print("      Registered %s hook%s." % (", ".join(added), "s" if len(added) > 1 else ""))
 PYEOF
 echo ""

--- new untracked file .dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-163140/artifacts/t3-test.log (full contents) ---
== whole file tests/unit/test_ccsession_tag.py, CCSESSION/ANTHROPIC/CLAUDE variables unset
removed variables: 43
........................................................................ [ 12%]
........................................................................ [ 25%]
........................................................................ [ 37%]
........................................................................ [ 50%]
........................................................................ [ 63%]
........................................................................ [ 75%]
........................................................................ [ 88%]
.................................................................        [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
============================= slowest 8 durations ==============================
6.02s call     tests/unit/test_ccsession_tag.py::test_ask_limit_0_waits_for_ever_and_drops_the_limit_from_the_question
3.99s call     tests/unit/test_ccsession_tag.py::test_profiles_launch_expected_models_and_windows
3.70s call     tests/unit/test_ccsession_tag.py::test_sessions_renamed_to_one_name_at_once_both_stay_listed
3.43s call     tests/unit/test_ccsession_tag.py::test_ask_limit_starts_again_after_a_star
3.30s call     tests/unit/test_ccsession_tag.py::test_the_helper_finds_the_same_transcripts_as_the_shell[two-copies]
2.63s call     tests/unit/test_ccsession_tag.py::test_orca_ask_question_hint_follows_the_limit_and_the_timeout_auto_names
2.33s call     tests/unit/test_ccsession_tag.py::test_listing_never_writes_the_name_lists
2.20s call     tests/unit/test_ccsession_tag.py::test_ask_limit_with_leading_zeros_is_read_as_the_number
569 passed, 1 warning in 446.78s (0:07:26)
rc=0
== make lint
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
  ✅ [Check 1]: closeout → sc-closeout-protocol
  ✅ [Check 1]: coordinator → sc-coordinator-protocol
  ✅ [Check 1]: decide → sc-decide-protocol
  ✅ [Check 1]: git → sc-git-protocol
  ✅ [Check 1]: graph → sc-graph-protocol
  ✅ [Check 1]: handoff → sc-handoff-protocol
  ✅ [Check 1]: impact → sc-impact-protocol
  ✅ [Check 1]: implement → sc-implement-protocol
  ✅ [Check 1]: init-lite → sc-init-lite-protocol
  ✅ [Check 1]: issue → sc-issue-protocol
  ✅ [Check 1]: iteration-clickup → sc-iteration-clickup-protocol
  ✅ [Check 1]: iteration-plan → sc-iteration-plan-protocol
  ✅ [Check 1]: pm → sc-pm-protocol
  ✅ [Check 1]: post-release → sc-post-release-protocol
  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
  ✅ [Check 1]: reflect → sc-reflect-protocol
  ✅ [Check 1]: release-pipeline → sc-release-pipeline-protocol
  ✅ [Check 1]: release-prep → sc-release-prep-protocol
  ✅ [Check 1]: release-split → sc-release-split-protocol
  ✅ [Check 1]: release-testing → sc-release-testing-protocol
  ✅ [Check 1]: release → sc-release-protocol
  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
  ✅ [Check 1]: sweep → sc-sweep-protocol
  ✅ [Check 1]: task → sc-task-protocol
  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
  ✅ [Check 1]: workflow → sc-workflow-protocol
  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
  ✅ [Check 2]: sc-decide-protocol ← decide.md
  ✅ [Check 2]: sc-git-protocol ← git.md
  ✅ [Check 2]: sc-graph-protocol ← graph.md
  ✅ [Check 2]: sc-handoff-protocol ← handoff.md
  ✅ [Check 2]: sc-impact-protocol ← impact.md
  ✅ [Check 2]: sc-implement-protocol ← implement.md
  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
  ✅ [Check 2]: sc-issue-protocol ← issue.md
  ✅ [Check 2]: sc-iteration-clickup-protocol ← iteration-clickup.md
  ✅ [Check 2]: sc-iteration-plan-protocol ← iteration-plan.md
  ✅ [Check 2]: sc-pm-protocol ← pm.md
  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
  ✅ [Check 2]: sc-release-pipeline-protocol ← release-pipeline.md
  ✅ [Check 2]: sc-release-prep-protocol ← release-prep.md
  ✅ [Check 2]: sc-release-protocol ← release.md
  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
  ✅ [Check 2]: sc-release-testing-protocol ← release-testing.md
  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
  ✅ [Check 2]: sc-task-protocol ← task.md
  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
  ✅ [Check 2]: sc-workflow-protocol ← workflow.md

=== Check 3/4: Command Size Limits ===
  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (496 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)

=== Check 6: Activation Section Present (for paired commands) ===
  ✅ [Check 6]: adversarial.md has ## Activation
  ✅ [Check 6]: auggie-review.md has ## Activation
  ✅ [Check 6]: brainstorm.md has ## Activation
  ✅ [Check 6]: cleanup-audit.md has ## Activation
  ✅ [Check 6]: cli-eval.md has ## Activation
  ✅ [Check 6]: closeout.md has ## Activation
  ✅ [Check 6]: coordinator.md has ## Activation
  ✅ [Check 6]: decide.md has ## Activation
  ✅ [Check 6]: git.md has ## Activation
  ✅ [Check 6]: graph.md has ## Activation
  ✅ [Check 6]: handoff.md has ## Activation
  ✅ [Check 6]: impact.md has ## Activation
  ✅ [Check 6]: implement.md has ## Activation
  ✅ [Check 6]: init-lite.md has ## Activation
  ✅ [Check 6]: issue.md has ## Activation
  ✅ [Check 6]: iteration-clickup.md has ## Activation
  ✅ [Check 6]: iteration-plan.md has ## Activation
  ✅ [Check 6]: pm.md has ## Activation
  ✅ [Check 6]: post-release.md has ## Activation
  ✅ [Check 6]: pr-submit.md has ## Activation
  ✅ [Check 6]: reflect.md has ## Activation
  ✅ [Check 6]: release-pipeline.md has ## Activation
  ✅ [Check 6]: release-prep.md has ## Activation
  ✅ [Check 6]: release.md has ## Activation
  ✅ [Check 6]: release-split.md has ## Activation
  ✅ [Check 6]: release-testing.md has ## Activation
  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
  ✅ [Check 6]: swarm-wizard.md has ## Activation
  ✅ [Check 6]: sweep.md has ## Activation
  ✅ [Check 6]: task.md has ## Activation
  ✅ [Check 6]: troubleshoot.md has ## Activation
  ✅ [Check 6]: validate-tests.md has ## Activation
  ✅ [Check 6]: workflow.md has ## Activation

=== Check 8: Skill Frontmatter Completeness ===
  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
  ✅ [Check 8]: sc-decide-protocol frontmatter complete
  ✅ [Check 8]: sc-git-protocol frontmatter complete
  ✅ [Check 8]: sc-graph-protocol frontmatter complete
  ✅ [Check 8]: sc-handoff-protocol frontmatter complete
  ✅ [Check 8]: sc-impact-protocol frontmatter complete
  ✅ [Check 8]: sc-implement-protocol frontmatter complete
  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
  ✅ [Check 8]: sc-issue-protocol frontmatter complete
  ✅ [Check 8]: sc-iteration-clickup-protocol frontmatter complete
  ✅ [Check 8]: sc-iteration-plan-protocol frontmatter complete
  ✅ [Check 8]: sc-pm-protocol frontmatter complete
  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
  ✅ [Check 8]: sc-release-pipeline-protocol frontmatter complete
  ✅ [Check 8]: sc-release-prep-protocol frontmatter complete
  ✅ [Check 8]: sc-release-protocol frontmatter complete
  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
  ✅ [Check 8]: sc-release-testing-protocol frontmatter complete
  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
  ✅ [Check 8]: sc-task-protocol frontmatter complete
  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
  ✅ [Check 8]: sc-workflow-protocol frontmatter complete

=== Check 9: Protocol Naming Consistency ===
  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
  ✅ [Check 9]: sc:decide-protocol ends in -protocol
  ✅ [Check 9]: sc:git-protocol ends in -protocol
  ✅ [Check 9]: sc:graph-protocol ends in -protocol
  ✅ [Check 9]: sc:handoff-protocol ends in -protocol
  ✅ [Check 9]: sc:impact-protocol ends in -protocol
  ✅ [Check 9]: sc:implement-protocol ends in -protocol
  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
  ✅ [Check 9]: sc:issue-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-clickup-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-plan-protocol ends in -protocol
  ✅ [Check 9]: sc:pm-protocol ends in -protocol
  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
  ✅ [Check 9]: sc:release-pipeline-protocol ends in -protocol
  ✅ [Check 9]: sc:release-prep-protocol ends in -protocol
  ✅ [Check 9]: sc:release-protocol ends in -protocol
  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
  ✅ [Check 9]: sc:release-testing-protocol ends in -protocol
  ✅ [Check 9]: sc:spec-panel-stoprule-protocol ends in -protocol
  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
  ✅ [Check 9]: sc:task-protocol ends in -protocol
  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
  ✅ [Check 9]: sc:workflow-protocol ends in -protocol

=== Check 10: Workspace Suffix Blocklist ===
  ✅ [Check 10]: no *-workspace directories under .claude/skills/

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
rc=0
== make sync-dev
🔄 Syncing src/superclaude/ → .claude/ for local development...
✅ Sync complete.
   Skills:   38 directories
   Agents:    67 files
   Commands:  46 files
   Hooks:     22 files
   Templates: 51 files
   Output styles: 2 files
rc=0
== make verify-sync
🔍 Verifying src/superclaude/ ↔ .claude/ sync...

=== Skills ===
  ✅ ccsession-tag
  ✅ confidence-check
  ✅ sc-adversarial-protocol
  ✅ sc-auggie-review-protocol
  ✅ sc-bare-review
  ✅ sc-brainstorm-protocol
  ✅ sc-cleanup-audit-protocol
  ✅ sc-cli-eval-protocol
  ✅ sc-closeout-protocol
  ✅ sc-coordinator-protocol
  ✅ sc-crash-recovery
  ✅ sc-decide-protocol
  ✅ sc-git-protocol
  ✅ sc-graph-protocol
  ✅ sc-handoff-protocol
  ✅ sc-impact-protocol
  ✅ sc-implement-protocol
  ✅ sc-init-lite-protocol
  ✅ sc-issue-protocol
  ✅ sc-iteration-clickup-protocol
  ✅ sc-iteration-plan-protocol
  ✅ sc-pm-protocol
  ✅ sc-post-release-protocol
  ✅ sc-pr-submit-protocol
  ✅ sc-recommend
  ✅ sc-reflect-protocol
  ✅ sc-release-pipeline-protocol
  ✅ sc-release-prep-protocol
  ✅ sc-release-protocol
  ✅ sc-release-split-protocol
  ✅ sc-release-testing-protocol
  ✅ sc-spec-panel-stoprule-protocol
  ✅ sc-swarm-wizard-protocol
  ✅ sc-sweep-protocol
  ✅ sc-task-protocol
  ✅ sc-troubleshoot-protocol
  ✅ sc-validate-tests-protocol
  ✅ sc-workflow-protocol

=== Agents ===
  ✅ audit-analyzer.md
  ✅ audit-comparator.md
  ✅ audit-consolidator.md
  ✅ audit-scanner.md
  ✅ audit-validator.md
  ✅ auggie-reviewer.md
  ✅ backend-architect.md
  ✅ confidence-calibrator.md
  ✅ debate-orchestrator.md
  ✅ decide-collector.md
  ✅ decide-grader.md
  ✅ decide-reader.md
  ✅ decide-seat-claude-sonnet-5-6.md
  ✅ decide-seat-glm-5-4.md
  ✅ decide-seat-gpt-6-1-sol.md
  ✅ decide-seat-gpt-6-1-terra.md
  ✅ decide-seat-gpt-6-luna.md
  ✅ decide-seat-grok-4-7.md
  ✅ decide-seat-muse-ember-1-1.md
  ✅ decide-seat-muse-wonder-1-0.md
  ✅ decide-seat-muse-wonder-full-1-0.md
  ✅ decide-seat-qwen4-max.md
  ✅ deep-research-agent.md
  ✅ deep-research.md
  ✅ devops-architect.md
  ✅ eval-docs-loader.md
  ✅ eval-run-reporter.md
  ✅ eval-suite-author.md
  ✅ evidence-validator.md
  ✅ finding-grader.md
  ✅ handoff-claude-haiku.md
  ✅ handoff-gpt-6-1-sol.md
  ✅ handoff-gpt-6-1-terra.md
  ✅ handoff-gpt-6-luna.md
  ✅ handoff-grok-4-7.md
  ✅ handoff-muse-ember-1-1.md
  ✅ handoff-muse-spark-1-3.md
  ✅ handoff-muse-wonder-1-0.md
  ✅ handoff-qwen4-max.md
  ✅ implement-retry-adviser.md
  ✅ issue-allowed-files.md
  ✅ issue-estimator.md
  ✅ issue-judge-t2.md
  ✅ issue-worker-t1.md
  ✅ issue-worker-t2.md
  ✅ issue-worker-t3.md
  ✅ iterplan-worker.md
  ✅ merge-executor.md
  ✅ performance-engineer.md
  ✅ pm-agent.md
  ✅ python-expert.md
  ✅ quality-engineer.md
  ✅ refactoring-expert.md
  ✅ reflect-reviewer.md
  ✅ repo-index.md
  ✅ requirements-analyst.md
  ✅ reuse-auditor.md
  ✅ rf-qa-qualitative.md
  ✅ rf-qa.md
  ✅ root-cause-analyst.md
  ✅ security-engineer.md
  ✅ self-review.md
  ✅ socratic-mentor.md
  ✅ system-architect.md
  ✅ technical-writer.md
  ✅ troubleshoot-analyst.md
  ✅ workflow-reviser.md

=== Commands ===
  ✅ adversarial.md
  ✅ agent.md
  ✅ analyze.md
  ✅ auggie-review.md
  ✅ brainstorm.md
  ✅ business-panel.md
  ✅ cleanup-audit.md
  ✅ cleanup.md
  ✅ cli-eval.md
  ✅ closeout.md
  ✅ coordinator.md
  ✅ decide.md
  ✅ design.md
  ✅ document.md
  ✅ explain.md
  ✅ git.md
  ✅ graph.md
  ✅ handoff.md
  ✅ help.md
  ✅ impact.md
  ✅ implement.md
  ✅ init-lite.md
  ✅ issue.md
  ✅ iteration-clickup.md
  ✅ iteration-plan.md
  ✅ pm.md
  ✅ post-release.md
  ✅ pr-submit.md
  ✅ recommend.md
  ✅ reflect.md
  ✅ release-pipeline.md
  ✅ release-prep.md
  ✅ release-split.md
  ✅ release-testing.md
  ✅ release.md
  ✅ research.md
  ✅ spec-panel-stoprule.md
  ✅ spec-panel.md
  ✅ swarm-wizard.md
  ✅ sweep.md
  ✅ task.md
  ✅ test.md
  ✅ troubleshoot.md
  ✅ validate-tests.md
  ✅ workflow.md
  ✅ worktrees.md

=== Hooks ===
  ✅ ask-format-check.sh
  ✅ auggie-flag-clear.sh
  ✅ block-bare-python.sh
  ✅ block-detached-background.sh
  ✅ codegraph-session-start.sh
  ✅ estimate-agent-guard.sh
  ✅ freshness-file-changed.sh
  ✅ freshness-post-read.sh
  ✅ freshness-pre-edit.sh
  ✅ freshness-session-start.sh
  ✅ freshness-subagent-start.sh
  ✅ freshness-subagent-stop.sh
  ✅ freshness-user-prompt.sh
  ✅ launch-job-identity.sh
  ✅ launch-level-guard.sh
  ✅ launch-level-pre-push.sh
  ✅ reject-workspace-writes.sh
  ✅ require-orca-worktree-agent.sh
  ✅ run-ledger-record.sh
  ✅ sc-recommend-phase0.sh
  ✅ worker-stop-guard.sh
  ✅ pragmatic-subagent.js

=== Templates ===
  ✅ workflow/05_prd_template.md
  ✅ workflow/03_project_plan_template.md
  ✅ workflow/03_component_authoring_template.md
  ✅ workflow/00_mdtm_template_simple_task.md
  ✅ workflow/01_mdtm_template_generic_task__gfdoc.md
  ✅ workflow/06_architecture_proposal_template.md
  ✅ workflow/02_mdtm_template_complex_task.md
  ✅ workflow/04_feature_brief_template.md
  ✅ workflow/changelog_template.md
  ✅ workflow/01_mdtm_template_generic_task.md
  ✅ workflow/99_mdtm_template_generic_task_old.md
  ✅ documents/prd_template.md
  ✅ documents/operational_guide_template.md
  ✅ documents/GFxAI_Master_Documentation_Template.md
  ✅ documents/tdd_template.md
  ✅ documents/agent_template_analysis.md
  ✅ documents/supplemental-doc-creation-checklist.md
  ✅ documents/agent_template_qa.md
  ✅ documents/roadmap_template.md
  ✅ documents/agent_template_worker.md
  ✅ documents/release-spec-template.md
  ✅ documents/supplemental_doc_template.md
  ✅ documents/technical_reference_template.md
  ✅ documents/readme_template.md
  ✅ modularization-template-review/qa-fix-summary_template.md
  ✅ modularization-template-review/qa-task-research-alignment_report_template.md
  ✅ modularization-template-review/analyst-synthesis-review_report_template.md
  ✅ modularization-template-review/research-notes_template.md
  ✅ modularization-template-review/synthetic-dnsp-finding.contract
  ✅ modularization-template-review/INDEX.md
  ✅ modularization-template-review/qa-task-validation-structure_report_template.md
  ✅ modularization-template-review/qa-cross-source-contradictions_template.md
  ✅ modularization-template-review/track-scope-map_template.md
  ✅ modularization-template-review/claim-evidence-matrix_template.md
  ✅ modularization-template-review/qa-inventory_report_template.md
  ✅ modularization-template-review/analyst-coverage-matrix_template.md
  ✅ modularization-template-review/codebase-research_template.md
  ✅ modularization-template-review/analyst-completeness_report_template.md
  ✅ modularization-template-review/analyst-gap-analysis_template.md
  ✅ modularization-template-review/qa-lens_report_template.md
  ✅ modularization-template-review/qa-consolidated-findings_template.md
  ✅ modularization-template-review/qa-task-validation-b2_report_template.md
  ✅ modularization-template-review/qa-research-gap_report_template.md
  ✅ modularization-template-review/qa-research-evidence_report_template.md
  ✅ modularization-template-review/qa-qualitative-operational_report_template.md
  ✅ modularization-template-review/qa-qualitative-sufficiency_report_template.md
  ✅ modularization-template-review/analyst-cross-validation_report_template.md
  ✅ modularization-template-review/qa-acceptance-methodology-audit_template.md
  ✅ modularization-template-review/pipeline-complete_report_template.md
  ✅ modularization-template-review/qa-source-fidelity_template.md
  ✅ modularization-template-review/qa-research-depth_report_template.md
  ✅ modularization-template-review/web-research_template.md

=== Output styles ===
  ✅ pragmatic-helper.md
  ✅ pragmatic.md

=== Installer Registration ===
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
rc=0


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
