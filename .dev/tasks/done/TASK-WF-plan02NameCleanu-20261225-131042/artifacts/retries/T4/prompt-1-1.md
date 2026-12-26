21fd4895e7fa05c2f27e6ed8a49a012e58de06f4
Review one task for spec compliance.

Task brief: 
## Task 4: Write the session id as a quoted export line

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`, replace line 30 so the line appended to `$CLAUDE_ENV_FILE` is `export CLAUDE_SESSION_ID=<value>`, with the value written by `printf` with `%q`, for example `printf 'export CLAUDE_SESSION_ID=%q\n' "$SESSION_ID" >> "$CLAUDE_ENV_FILE" 2>/dev/null || true`. A file that cannot be written still does not fail the hook. Update the header comment at lines 6-7 if its wording no longer fits. Nothing else in the hook changes, and the installed copy under the home folder is not touched. (R1:F1) In line 1569 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, change `CLAUDE_SESSION_ID=<id>` to `export CLAUDE_SESSION_ID=<quoted id>`.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` passes every test, including `test_the_hook_exports_the_session_id` and `test_the_hook_quotes_the_session_id`. Save the run to `./artifacts/t4-test.log`.
- `bash -n src/superclaude/skills/ccsession-tag/hooks/session-start.sh` exits 0.
- `make lint` passes, then `make sync-dev` and `make verify-sync` pass; the three results are in `./artifacts/t4-test.log`.
- No file named `MARK` exists in the repository root or in `tests/`.
- Start state: SessionStart hook, fresh, no session id in the environment; id: session id from the `session_id` key of the JSON on standard input (src/superclaude/skills/ccsession-tag/hooks/session-start.sh:20); lookups: 0; expected: the env file holds one line `export CLAUDE_SESSION_ID=<quoted id>` and a shell that reads the file passes the id to a child program; evidence: ./artifacts/t4-test.log

AC ids: the bullets under 'Acceptance criteria:' are T4.AC1, T4.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/session_keep.py`, `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`, `src/superclaude/skills/ccsession-tag/README.md`, `tests/unit/test_session_keep.py` and (R1:F1) line 1569 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. `tests/unit/test_install_ccsession.py` is shared with other work and is not touched.
- Out of scope: following linked folders; detecting a real folder that is empty because its disk is not mounted; the `classify` command and the `lists` function of the same file, which also skip linked lists.
- Every test uses a temporary home folder (under pytest's `tmp_path`) and made-up data. No test and no hand check runs the cleanup, the launcher or the hook against the real home folder or the real saved session names.
- The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, `HOME` (the temporary home) and `CLAUDE_ENV_FILE` (a temporary file) only, never the inherited one.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- Links are never followed. For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller: no existing test in `tests/unit/test_session_keep.py` is changed or removed.
- The words "could not be read" stay in the incomplete-inventory message. The word "freed" is not used for the size.
- While building, run only `tests/unit/test_session_keep.py`, plus the `prune` tests of `tests/unit/test_ccsession_tag.py` where a task says so. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: 21fd4895e7fa05c2f27e6ed8a49a012e58de06f4
Diff against the start snapshot: 
diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index efb274d9f..c93133c6a 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -1566,7 +1566,7 @@ Table of the 23 interface variables of the ccsession, Orca tab and claim flow (`
 | `CCSESSION_AUTO_NAME_STAMP` | Replaces the `MMDD-HHMMSS-xxxx` stamp, cut to 24 characters; test hook (`ccsession:652-656`) | unset | No |
 | `CLAUDE_CODE_DISABLE_TERMINAL_TITLE` | Exported as `1` by ccsession when `ORCA_PANE_KEY` is set, so ccsession owns the tab title (`ccsession:1869`, re-read; read `:533`). Orca documents that it drops the title Orca's idle-wait uses (ORCA-CHECKOUT `tui-agent-config.ts:29-31`); runtime effect [UNVERIFIED] | unset | No |
 | `CLAUDECODE` | Set by Claude Code; a ccsession run from Claude's Bash tool then drops `ORCA_*` and refuses reopen (`ccsession:615,1881-1883`). Writer is outside the repository [UNVERIFIED in repo] | unset | No |
-| `CLAUDE_ENV_FILE` | Set by Claude Code; `session-start.sh` appends `CLAUDE_SESSION_ID=<id>` to it (`session-start.sh:29-31`) | unset | No |
+| `CLAUDE_ENV_FILE` | Set by Claude Code; `session-start.sh` appends `export CLAUDE_SESSION_ID=<quoted id>` to it (`session-start.sh:29-31`) | unset | No |
 | `CLAUDE_SESSION_ID` | Made visible to Claude's Bash tool through the file above; not part of the title flow | unset | No |
 | `SC_ORCA_TIMEOUT` | Seconds; a float above 0 replaces **every** `run()` timeout, including the 15 s terminal reads; empty, non-numeric or non-positive keeps the default (`orca_worktree.py:83,112-121`, re-read) | unset (120 s most calls, 30 s preflight, 15 s terminal read/show: `:80-82`) | No |
 | `SC_ORCA_SHIM_INTERVAL` | Seconds between the 5 shim-check tries; invalid gives 2.0, negative gives 0 (`orca_worktree.py:781-782,1122-1126`; tests set `0`) | `2.0` | No |
diff --git a/src/superclaude/skills/ccsession-tag/hooks/session-start.sh b/src/superclaude/skills/ccsession-tag/hooks/session-start.sh
index 540c49d41..6e9d4029d 100755
--- a/src/superclaude/skills/ccsession-tag/hooks/session-start.sh
+++ b/src/superclaude/skills/ccsession-tag/hooks/session-start.sh
@@ -3,8 +3,8 @@
 #
 # Fires on SessionStart (matcher: startup|resume). Reads session_id from the
 # JSON payload on stdin and:
-#   1. Writes CLAUDE_SESSION_ID into $CLAUDE_ENV_FILE so Bash tool calls
-#      can see it.
+#   1. Writes CLAUDE_SESSION_ID into $CLAUDE_ENV_FILE, as a shell-quoted
+#      export line, so Bash tool calls and the programs they start can see it.
 #   2. Passes the payload to session-name.sh beside it, which saves the
 #      session's name in the repo's name list: the label the ccsession wrapper
 #      launched it with ($CLAUDE_TOPIC), else its Claude Code name, so future
@@ -27,7 +27,7 @@ SESSION_ID=$(printf '%s' "$PAYLOAD" \
 #    (set -e would otherwise exit non-zero on the failed append), so the
 #    write is made failure-tolerant.
 if [ -n "$CLAUDE_ENV_FILE" ]; then
-  echo "CLAUDE_SESSION_ID=$SESSION_ID" >> "$CLAUDE_ENV_FILE" 2>/dev/null || true
+  printf 'export CLAUDE_SESSION_ID=%q\n' "$SESSION_ID" >> "$CLAUDE_ENV_FILE" 2>/dev/null || true
 fi
 
 # 2. Save the session's name, using session-name.sh next to the real file of

--- new untracked file .dev/tasks/to-do/TASK-WF-plan02NameCleanu-20261225-131042/artifacts/t4-test.log (full contents) ---
$ uv run pytest tests/unit/test_session_keep.py -q
........................................................................ [ 58%]
....................................................                     [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
124 passed, 1 warning in 1.50s
rc=0

$ bash -n on the session start hook
bash -n exit: 0

$ files named MARK in the repository root or in tests/ (none expected)
MARK check done: none listed above

$ line 1569 of docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
| `CLAUDE_ENV_FILE` | Set by Claude Code; `session-start.sh` appends `export CLAUDE_SESSION_ID=<quoted id>` to it (`session-start.sh:29-31`) | unset | No |

$ make lint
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
make lint exit: 0

$ make sync-dev
Sync complete. (run as its own command; exit 0)
make sync-dev exit: 0

$ make verify-sync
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
make verify-sync exit: 0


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
