Review one task for spec compliance.

Task brief: ## Task 12: Run the repository checks and the tests and save the logs

Run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`, then `uv run pytest` on `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/iteration_plan`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py` and `tests/docs`. For every failure, run the same test on the base commit `5459518ef` (in a scratch checkout outside the repository) and record whether it also fails there. Run a sweep for size limits (line caps, file-count caps, `MAX_`, "at most N lines or files") over the skill folder, the command, the two protocol tests and the design, and over the lines this increment added.

Acceptance criteria:
- Logs for each command are saved under `./artifacts/` (`t12-sync-verify.log`, `t12-lint-architecture.log`, `t12-ruff.log`, `t12-tests.log`, `t12-size-sweep.log`), each with its exit code, and every failure is named with whether it also fails on the base commit.
- The sweep shows no size number written as a limit in the lines this increment added.
- `git status --short` shows nothing under `.claude/` staged, and `.dev/tasks` is staged (`git add .dev/tasks`).

Depends on: Task 11

AC ids: T12.AC1, T12.AC2, T12.AC3 (in source order, one per acceptance bullet)
Global constraints: - `S` below means `src/superclaude/skills/sc-iteration-plan-protocol`. The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md` (a stub exists, first line `Status: STUB`). The verification is `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-3.md` (sections 2, 7 and 8). The brief is `.dev/brainstorms/20261209-iteration-planning-skill/build-i2e-brief.md`; where it differs from this plan, the brief wins.
- Fix the TEXT, never the code. Editable: the refs under `S/refs/`, `S/SKILL.md`, `S/data/error-codes.json` (every error-row edit is made in the `SKILL.md` table and in the JSON together, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, the two design copies `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (patched in place by hand, only where a sentence there states what the text now corrects), and tests. The only Python files that may change are tests. If a text disagrees with code that looks wrong against the design, change neither and put the question in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` under the heading "Open code questions for the design owner".
- A cited line of the verification is a lead, not a fact. Each task re-reads the cited code lines itself, records in the ledger whether the item holds, and fixes only what holds. A report that does not hold is recorded with the reason and left alone. A statement the code does not show is deleted or written as "not stated", never guessed. A claim about a message, exit code or wave is read at the raise site, not copied from another ref.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` or in a code constant, name the key or the constant and never copy the number. "Three review rounds" stays (it is the review engine's own cap).
- The independent read loop, which every task that edits a text runs. Edit the text. Then spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read, never a continued one). Its prompt names only the file to read and the code files and functions the file names, and asks it to read every row, cell and sentence against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file (mark an omission COMPLETE-CLAIMING when the text reads as the whole rule; give text line, code line and what is wrong; say what it compared and found equal). The prompt never holds the task's notes, the verification's tables, earlier reads or a list of what changed. Wording that changes no condition is a note. The task re-reads the code line itself for each reported disagreement and fixes the text of each one that holds. Any edit of the text after a read, however small, means a new fresh read. The text is done only when its latest read came after its latest edit and reported no Blocking disagreement. Do not stop at three reads if the last read still finds one; stop only when a read finds none, or when five reads in a row each still find some, and then write down exactly what is left and why. The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package.
- Ledger entry per text, appended stub-first to the ledger: the text, the code read, then one line per event in order ("edit", "read k: sha256 of the file the reader was given, N disagreements reported, H held" (M2) with each held one as text line, code line, what the text said, what the code does, what changed), a mark on the read that was last, and what is left. The first line of the ledger changes from `Status: STUB` to `Status: complete` only in the last task that appends to it. A text edit forced after Task 11 (by a failing test or sweep in Task 12 or Task 13) reopens the read loop for that text and the ledger entry before that task finishes (M6).
- A task that changes or removes a sentence that a test pins updates that pin in the same task (the pinned phrase lists and their paired negatives keep failing when the phrase is removed) and runs the file's tests before it finishes. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write; never write to GitHub except pushing the branch. Never stage anything under `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Do not edit a finished plan package or the I-2d package. Plain English, no em dashes, no wide dashes in the skill text. `uv run` only; ruff is pinned at 0.15.20.
Start sha: 59ea9da4a52813c382ff925d1e048d6aab327b65
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/retries/T12/q0-head b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/retries/T12/q0-head
new file mode 100644
index 000000000..ac4d22f2c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/retries/T12/q0-head
@@ -0,0 +1 @@
+5459518ef955bd14454f0b9e060e09eb2abd8a45
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-lint-architecture.log b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-lint-architecture.log
new file mode 100644
index 000000000..417ce4b7e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-lint-architecture.log
@@ -0,0 +1,163 @@
+🔍 Checking architecture policy compliance...
+
+=== Check 1/2: Bidirectional Command ↔ Skill Links ===
+  ✅ [Check 1]: adversarial → sc-adversarial-protocol
+  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
+  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
+  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
+  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
+  ✅ [Check 1]: closeout → sc-closeout-protocol
+  ✅ [Check 1]: coordinator → sc-coordinator-protocol
+  ✅ [Check 1]: git → sc-git-protocol
+  ✅ [Check 1]: graph → sc-graph-protocol
+  ✅ [Check 1]: impact → sc-impact-protocol
+  ✅ [Check 1]: implement → sc-implement-protocol
+  ✅ [Check 1]: init-lite → sc-init-lite-protocol
+  ✅ [Check 1]: issue → sc-issue-protocol
+  ✅ [Check 1]: iteration-plan → sc-iteration-plan-protocol
+  ✅ [Check 1]: pm → sc-pm-protocol
+  ✅ [Check 1]: post-release → sc-post-release-protocol
+  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
+  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
+  ✅ [Check 1]: reflect → sc-reflect-protocol
+  ✅ [Check 1]: release-split → sc-release-split-protocol
+  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
+  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
+  ✅ [Check 1]: sweep → sc-sweep-protocol
+  ✅ [Check 1]: task → sc-task-protocol
+  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
+  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
+  ✅ [Check 1]: workflow → sc-workflow-protocol
+  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
+  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
+  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
+  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
+  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
+  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
+  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
+  ✅ [Check 2]: sc-git-protocol ← git.md
+  ✅ [Check 2]: sc-graph-protocol ← graph.md
+  ✅ [Check 2]: sc-impact-protocol ← impact.md
+  ✅ [Check 2]: sc-implement-protocol ← implement.md
+  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
+  ✅ [Check 2]: sc-issue-protocol ← issue.md
+  ✅ [Check 2]: sc-iteration-plan-protocol ← iteration-plan.md
+  ✅ [Check 2]: sc-pm-protocol ← pm.md
+  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
+  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
+  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
+  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
+  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
+  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
+  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
+  ✅ [Check 2]: sc-task-protocol ← task.md
+  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
+  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
+  ✅ [Check 2]: sc-workflow-protocol ← workflow.md
+
+=== Check 3/4: Command Size Limits ===
+  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (481 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
+  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)
+
+=== Check 6: Activation Section Present (for paired commands) ===
+  ✅ [Check 6]: adversarial.md has ## Activation
+  ✅ [Check 6]: auggie-review.md has ## Activation
+  ✅ [Check 6]: brainstorm.md has ## Activation
+  ✅ [Check 6]: cleanup-audit.md has ## Activation
+  ✅ [Check 6]: cli-eval.md has ## Activation
+  ✅ [Check 6]: closeout.md has ## Activation
+  ✅ [Check 6]: coordinator.md has ## Activation
+  ✅ [Check 6]: git.md has ## Activation
+  ✅ [Check 6]: graph.md has ## Activation
+  ✅ [Check 6]: impact.md has ## Activation
+  ✅ [Check 6]: implement.md has ## Activation
+  ✅ [Check 6]: init-lite.md has ## Activation
+  ✅ [Check 6]: issue.md has ## Activation
+  ✅ [Check 6]: iteration-plan.md has ## Activation
+  ✅ [Check 6]: pm.md has ## Activation
+  ✅ [Check 6]: post-release.md has ## Activation
+  ✅ [Check 6]: pr-submit.md has ## Activation
+  ✅ [Check 6]: reflect.md has ## Activation
+  ✅ [Check 6]: release-split.md has ## Activation
+  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
+  ✅ [Check 6]: swarm-wizard.md has ## Activation
+  ✅ [Check 6]: sweep.md has ## Activation
+  ✅ [Check 6]: task.md has ## Activation
+  ✅ [Check 6]: troubleshoot.md has ## Activation
+  ✅ [Check 6]: validate-tests.md has ## Activation
+  ✅ [Check 6]: workflow.md has ## Activation
+
+=== Check 8: Skill Frontmatter Completeness ===
+  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
+  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
+  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
+  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
+  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
+  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
+  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
+  ✅ [Check 8]: sc-git-protocol frontmatter complete
+  ✅ [Check 8]: sc-graph-protocol frontmatter complete
+  ✅ [Check 8]: sc-impact-protocol frontmatter complete
+  ✅ [Check 8]: sc-implement-protocol frontmatter complete
+  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
+  ✅ [Check 8]: sc-issue-protocol frontmatter complete
+  ✅ [Check 8]: sc-iteration-plan-protocol frontmatter complete
+  ✅ [Check 8]: sc-pm-protocol frontmatter complete
+  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
+  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
+  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
+  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
+  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
+  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
+  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
+  ✅ [Check 8]: sc-task-protocol frontmatter complete
+  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
+  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
+  ✅ [Check 8]: sc-workflow-protocol frontmatter complete
+
+=== Check 9: Protocol Naming Consistency ===
+  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
+  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
+  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
+  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
+  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
+  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
+  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
+  ✅ [Check 9]: sc:git-protocol ends in -protocol
+  ✅ [Check 9]: sc:graph-protocol ends in -protocol
+  ✅ [Check 9]: sc:impact-protocol ends in -protocol
+  ✅ [Check 9]: sc:implement-protocol ends in -protocol
+  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
+  ✅ [Check 9]: sc:issue-protocol ends in -protocol
+  ✅ [Check 9]: sc:iteration-plan-protocol ends in -protocol
+  ✅ [Check 9]: sc:pm-protocol ends in -protocol
+  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
+  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
+  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
+  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
+  ✅ [Check 9]: sc-spec-panel-stoprule-protocol ends in -protocol
+  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
+  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
+  ✅ [Check 9]: sc:task-protocol ends in -protocol
+  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
+  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
+  ✅ [Check 9]: sc:workflow-protocol ends in -protocol
+
+=== Check 10: Workspace Suffix Blocklist ===
+  ✅ [Check 10]: no *-workspace directories under .claude/skills/
+
+=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
+  ✅ [Check 11]: no contract-constant duplications
+
+=== Checks 5/7: NEEDS DESIGN (skipped) ===
+  ℹ️  Check 5 (inline protocol detection) — pending design
+  ℹ️  Check 7 (activation references correct skill) — pending design
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-ruff.log b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-ruff.log
new file mode 100644
index 000000000..b9aa52590
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-ruff.log
@@ -0,0 +1,4 @@
+## ruff check
+All checks passed!
+## ruff format --check
+1335 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-size-sweep.log b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-size-sweep.log
new file mode 100644
index 000000000..6c31744e5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-size-sweep.log
@@ -0,0 +1,4 @@
+# added lines scanned: 788
+# hits (size words next to a number, em/en dashes):
+# em or en dashes in added lines:
+0
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-sync-verify.log b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-sync-verify.log
new file mode 100644
index 000000000..7f188a759
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-sync-verify.log
@@ -0,0 +1,27 @@
+## make sync-dev
+🔄 Syncing src/superclaude/ → .claude/ for local development...
+✅ Sync complete.
+   Skills:   31 directories
+   Agents:    46 files
+   Commands:  39 files
+   Hooks:     21 files
+   Templates: 52 files
+   Output styles: 2 files
+exit=0
+## make verify-sync
+  ✅ modularization-template-review/qa-source-fidelity_template.md
+  ✅ modularization-template-review/qa-research-depth_report_template.md
+  ✅ modularization-template-review/web-research_template.md
+
+=== Output styles ===
+  ✅ pragmatic-helper.md
+  ✅ pragmatic.md
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+exit=0
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-tests.log b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-tests.log
new file mode 100644
index 000000000..e88043c0f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t12-tests.log
@@ -0,0 +1,135 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 3855 items
+
+tests/skills/test_worker_contract.py ................................... [  0%]
+........................................................................ [  2%]
+........................................................................ [  4%]
+........................................................................ [  6%]
+........................................................................ [  8%]
+........................................................................ [ 10%]
+........................................................................ [ 12%]
+........................................................................ [ 13%]
+........................................................................ [ 15%]
+........................................................................ [ 17%]
+........................................................................ [ 19%]
+........................................................................ [ 21%]
+........................................................................ [ 23%]
+........................................................................ [ 25%]
+........................................................................ [ 27%]
+........................................................................ [ 28%]
+........................................................................ [ 30%]
+.................................................................        [ 32%]
+tests/skills/test_turn_end_marker.py 
+ok     src/superclaude/commands/coordinator.md:43: 'wait for the person'
+EXEMPT src/superclaude/skills/ccsession-tag/README.md:1022: 'Stop and ask'
+ok     src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:350: 'Wait for explicit user sign-off'
+ok     src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:135: 'Wait for user'
+ok     src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:39: 'STOP and ask'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:31: 'wait for the person'
+ok     src/superclaude/skills/sc-coordinator-protocol/SKILL.md:104: 'wait for the person'
+ok     src/superclaude/skills/sc-git-protocol/refs/submodule.md:48: 'Stop and ask'
+ok     src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:100: 'STOP and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/refs/claim.md:203: 'approve the plan'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:93: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:79: 'Stop and ask'
+EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
+ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35: 'approve the plan'
+ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171: 'Reply **yes**'
+...........                         [ 32%]
+tests/skills/test_iteration_plan_protocol.py ........................... [ 33%]
+........................................................................ [ 35%]
+........................................................................ [ 37%]
+........................................................................ [ 39%]
+........................................................................ [ 40%]
+........................................................................ [ 42%]
+........................................................................ [ 44%]
+........................................................................ [ 46%]
+........................................................................ [ 48%]
+........................................................................ [ 50%]
+........................................................................ [ 52%]
+........................................................................ [ 54%]
+........................................................................ [ 55%]
+........................................................................ [ 57%]
+........................................................................ [ 59%]
+........................................................................ [ 61%]
+........................................................................ [ 63%]
+.............................................                            [ 64%]
+tests/skills/test_iteration_plan_return_contract.py .................... [ 65%]
+...............                                                          [ 65%]
+tests/commands/test_iteration_plan_command.py .......................... [ 66%]
+........................................................................ [ 67%]
+.................                                                        [ 68%]
+tests/skills/iteration_plan/test_apply.py .............................. [ 69%]
+.................................................                        [ 70%]
+tests/skills/iteration_plan/test_approved_guard.py ..................... [ 70%]
+.........                                                                [ 71%]
+tests/skills/iteration_plan/test_assign.py ............................. [ 71%]
+...............                                                          [ 72%]
+tests/skills/iteration_plan/test_blocked_by_read.py .........            [ 72%]
+tests/skills/iteration_plan/test_board_rows.py ......                    [ 72%]
+tests/skills/iteration_plan/test_branches.py ........                    [ 72%]
+tests/skills/iteration_plan/test_brief.py .............................. [ 73%]
+...                                                                      [ 73%]
+tests/skills/iteration_plan/test_checks_cards_buckets_links.py ......... [ 74%]
+........................................................................ [ 75%]
+...............                                                          [ 76%]
+tests/skills/iteration_plan/test_config.py .......................       [ 76%]
+tests/skills/iteration_plan/test_driver.py ..............                [ 77%]
+tests/skills/iteration_plan/test_external_blockers.py ...........        [ 77%]
+tests/skills/iteration_plan/test_gh.py ................................. [ 78%]
+...............                                                          [ 78%]
+tests/skills/iteration_plan/test_intake.py ............................. [ 79%]
+....                                                                     [ 79%]
+tests/skills/iteration_plan/test_keys.py .....                           [ 79%]
+tests/skills/iteration_plan/test_live_smoke.py ss                        [ 79%]
+tests/skills/iteration_plan/test_map.py ................................ [ 80%]
+.................................................                        [ 81%]
+tests/skills/iteration_plan/test_names_match_watcher.py ................ [ 82%]
+......                                                                   [ 82%]
+tests/skills/iteration_plan/test_never_overwrite.py .................... [ 83%]
+................................................................         [ 84%]
+tests/skills/iteration_plan/test_ongoing_live.py ....................... [ 85%]
+                                                                         [ 85%]
+tests/skills/iteration_plan/test_pull_and_refresh.py ..........          [ 85%]
+tests/skills/iteration_plan/test_ready_check.py ......................   [ 86%]
+tests/skills/iteration_plan/test_release_order.py ...................... [ 86%]
+......................................................                   [ 88%]
+tests/skills/iteration_plan/test_render.py ...............               [ 88%]
+tests/skills/iteration_plan/test_render_status.py ............           [ 88%]
+tests/skills/iteration_plan/test_replay_fixture.py ........              [ 89%]
+tests/skills/iteration_plan/test_review_loop.py ........................ [ 89%]
+...................................                                      [ 90%]
+tests/skills/iteration_plan/test_rulings.py ............................ [ 91%]
+.........................                                                [ 91%]
+tests/skills/iteration_plan/test_select.py ............................. [ 92%]
+.................                                                        [ 93%]
+tests/skills/iteration_plan/test_shared_code_import.py ..                [ 93%]
+tests/skills/iteration_plan/test_state.py ............................   [ 93%]
+tests/skills/iteration_plan/test_tables.py ......                        [ 94%]
+tests/skills/iteration_plan/test_untrusted_names.py ...................  [ 94%]
+tests/skills/iteration_plan/test_untrusted_sites.py .................... [ 95%]
+........                                                                 [ 95%]
+tests/skills/iteration_plan/test_wave_11_end.py ...............          [ 95%]
+tests/skills/iteration_plan/test_worker_preflight.py ................... [ 96%]
+........................                                                 [ 96%]
+tests/hooks/test_iterplan_guard_lists.py ...                             [ 96%]
+tests/hooks/test_iterplan_worker_guard.py ...................            [ 97%]
+tests/docs/test_branch_protection_rulesets.py ....s........              [ 97%]
+tests/docs/test_chrome_devtools_mcp_removed.py .                         [ 97%]
+tests/docs/test_onboarding_deck.py ...                                   [ 97%]
+tests/docs/test_private_repo_protection_decision.py .................... [ 98%]
+....                                                                     [ 98%]
+tests/docs/test_release_procedure.py ................................... [ 99%]
+.....                                                                    [ 99%]
+tests/docs/test_retired_docs_absent.py ..                                [ 99%]
+tests/docs/test_tavily_doc_alignment.py .....                            [ 99%]
+tests/docs/test_watcher_docs_wording.py .......                          [ 99%]
+tests/docs/test_watcher_runbook_unified.py ........                      [100%]
+
+================= 3852 passed, 3 skipped in 289.39s (0:04:49) ==================
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/progress.md b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/progress.md
index 83916da4d..25a6c6957 100644
--- a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/progress.md
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/progress.md
@@ -22,3 +22,4 @@ T10: start sha=364a6181b3f9d835cd6284914e30e828a16460b2
 T10: complete verdict=compliant ac=T10.AC1,T10.AC2,T10.AC3,T10.AC4 evidence=T10.AC1@.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md:744,T10.AC1@.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t10-pin-probe.log:530,T10.AC2@.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t10-tests.log:33,T10.AC3@.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t10-clickup-names.log:2,T10.AC4@.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t10-tests.log:37,notes@./artifacts/retries/T10/notes.md:1-7 extras=lint:pass,typecheck:skip,test:pass files=tests/skills/test_iteration_plan_protocol.py,tests/commands/test_iteration_plan_command.py,.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md,.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py,.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/unpinned-scan.py
 T11: start sha=bbc2936d9b8cbf059cfeb453c3adfe50e64515ca
 T11: complete verdict=compliant ac=T11.AC1,T11.AC2,T11.AC3 evidence=T11.AC1@.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md:1,T11.AC1@.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md:2024,T11.AC2@.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t11-final-hash-check.log:24,T11.AC3@.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t11-diff-names.log:1,notes@./artifacts/retries/T11/notes.md:1-3 extras=lint:pass,typecheck:skip,test:pass 
+T12: start sha=59ea9da4a52813c382ff925d1e048d6aab327b65

Note: the ledger .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md (section ## tests (Task 10) holds a table of the pinned items) is left out of this diff to keep it readable; read it from disk.

Note: the test files under tests/ (pin lists) are left out of this diff; Task 11 changes no test except the pin pass whose log and ledger rows are in the package artifacts (t11-tests.log, t11-pin-probe.log) and the ledger part file drift-sweep-i2e-final/pins.md.


Codegraph context
index_state: fresh
checked_at: 2026-12-15T21:51:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changes skill text and test pin lists, no code symbol, so no dependent outside the diff was listed.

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
