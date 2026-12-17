a1a42e54888283601e4c8f48db3fb0ded8c42fd5
Review one task for spec compliance.

Task brief: ## Task 14: Update the two existing tests that a new shipped command makes fail

Depends on: Task 13

Adding `handoff` as a shipped command breaks two existing tests; update both in the same change. First, `tests/skills/test_release_testing_coverage.py` (function `coverage_problems`, :174, over the names `list_available_commands()` returns) requires every shipped command to sit in exactly one `covers` cell of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` and to have a `#### cmd: <name>` heading in that row's step file under `docs/testing/release/` (the pattern is `cmd:explain` in the `covers:` line 3 and the heading near line 41 of `docs/testing/release/G11-code-quality-audit.md`). Add `cmd:handoff` to an existing row (the code-quality row of that file is the natural one) and add its `#### cmd: handoff` heading to that row's step file; a new row would also touch the row-count, safety and complexity tests, so do not add one. Also add `src/*/commands/handoff.md` to that row's `paths` cell (catalogue line 15) so the row reruns after a change to the command, and update the command count wording in `docs/testing/release/G11-code-quality-audit.md` (line 13 says "The five commands"). Second, `tests/recommend/test_routing_refresh.py`: add `handoff` to the set `_POST_REFRESH_ADDITIONS` (:37) so the assertion at :662 holds. Then run the wider folders to catch a third command-count assertion.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_coverage.py tests/recommend/test_routing_refresh.py -v` passes.
- `uv run pytest tests/skills tests/recommend tests/commands tests/unit/test_cli_install.py` passes, or each failure left is shown to exist before this change (compare with a run on the branch point).
- The step file has exactly one `#### cmd: handoff` heading and the catalogue lists `cmd:handoff` in exactly one `covers` cell.

AC ids (source order): T14.AC1, T14.AC2, T14.AC3
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: a1a42e54888283601e4c8f48db3fb0ded8c42fd5
Diff against the start snapshot: --- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -9,10 +9,10 @@
 | G05 | Ideation, adversarial and panels | cmd:brainstorm, cmd:adversarial, cmd:design, cmd:release-split, cmd:spec-panel, cmd:spec-panel-stoprule, cmd:business-panel, skill:sc-brainstorm-protocol, skill:sc-adversarial-protocol, skill:sc-release-split-protocol, skill:sc-spec-panel-stoprule-protocol, agent:debate-orchestrator, agent:merge-executor, agent:finding-grader | docs/testing/release/G05-ideation-panels.md | src/*/commands/brainstorm.md, src/*/commands/adversarial.md, src/*/commands/design.md, src/*/commands/release-split.md, src/*/commands/spec-panel.md, src/*/commands/spec-panel-stoprule.md, src/*/commands/business-panel.md, src/*/skills/sc-brainstorm-protocol/**, src/*/skills/sc-adversarial-protocol/**, src/*/skills/sc-release-split-protocol/**, src/*/skills/sc-spec-panel-stoprule-protocol/**, src/*/agents/debate-orchestrator.md, src/*/agents/merge-executor.md, src/*/agents/finding-grader.md, src/*/core/BUSINESS_PANEL_EXAMPLES.md, src/*/core/BUSINESS_SYMBOLS.md, src/*/modes/MODE_Brainstorming.md, src/*/modes/MODE_Business_Panel.md | no | Simple |
 | G06 | PR, git, worktrees, closeout, release prep, post-release | cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol | docs/testing/release/G06-pr-git-closeout.md | src/*/commands/pr-submit.md, src/*/commands/git.md, src/*/commands/worktrees.md, src/*/commands/closeout.md, src/*/commands/release-prep.md, src/*/commands/release.md, src/*/commands/post-release.md, src/*/skills/sc-pr-submit-protocol/**, src/*/skills/sc-git-protocol/**, src/*/skills/sc-closeout-protocol/**, src/*/skills/sc-release-prep-protocol/**, src/*/skills/sc-release-protocol/**, src/*/skills/sc-post-release-protocol/**, scripts/release_prep.py | no | Simple |
 | G07 | Issue pipeline | cmd:issue, skill:sc-issue-protocol, agent:issue-estimator, agent:issue-judge-t1, agent:issue-judge-t2, agent:issue-judge-t3, agent:issue-worker-t1, agent:issue-worker-t2, agent:issue-worker-t3, cli:issue-pipeline, cli:issue-watch, cli:estimate | docs/testing/release/G07-issue-pipeline.md | src/*/commands/issue.md, src/*/skills/sc-issue-protocol/**, src/*/agents/issue-estimator.md, src/*/agents/issue-judge-t1.md, src/*/agents/issue-judge-t2.md, src/*/agents/issue-judge-t3.md, src/*/agents/issue-worker-t1.md, src/*/agents/issue-worker-t2.md, src/*/agents/issue-worker-t3.md, src/*/cli/issue_pipeline/**, src/*/cli/issue_watch/**, src/*/cli/estimate/**, src/*/core/ISSUE-BACKLOG.md, src/*/core/ISSUE-FULL.md, src/*/core/ISSUE-HANDOFF.md, src/*/core/ISSUE-STANDARD.md, src/*/core/ISSUE-TIERS.md | no | Medium |
-| G08 | Coordination and observability | cmd:coordinator, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:pm-agent, cli:sweep, cli:asks, cli:contract, cli:observe, cli:engine | docs/testing/release/G08-coordination.md | src/*/commands/coordinator.md, src/*/commands/sweep.md, src/*/commands/pm.md, src/*/commands/agent.md, src/*/skills/sc-coordinator-protocol/**, src/*/skills/sc-sweep-protocol/**, src/*/skills/sc-pm-protocol/**, src/*/skills/sc-crash-recovery/**, src/*/agents/pm-agent.md, src/*/cli/sweep/**, src/*/cli/asks/**, src/*/cli/contract.py, src/*/cli/observe/**, src/*/cli/engine/**, src/*/core/WORKER-CONTRACT.md | no | Medium |
+| G08 | Coordination and observability | cmd:coordinator, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:pm-agent, cli:sweep, cli:asks, cli:coordinator-standing, cli:contract, cli:observe, cli:engine | docs/testing/release/G08-coordination.md | src/*/commands/coordinator.md, src/*/commands/sweep.md, src/*/commands/pm.md, src/*/commands/agent.md, src/*/skills/sc-coordinator-protocol/**, src/*/skills/sc-sweep-protocol/**, src/*/skills/sc-pm-protocol/**, src/*/skills/sc-crash-recovery/**, src/*/agents/pm-agent.md, src/*/cli/sweep/**, src/*/cli/asks/**, src/*/cli/coord_standing/**, src/*/cli/contract.py, src/*/cli/observe/**, src/*/cli/engine/**, src/*/core/WORKER-CONTRACT.md | no | Medium |
 | G09 | Swarm | cmd:swarm-wizard, skill:sc-swarm-wizard-protocol, cli:swarm | docs/testing/release/G09-swarm.md | src/*/commands/swarm-wizard.md, src/*/skills/sc-swarm-wizard-protocol/**, src/*/cli/swarm/** | no | Medium |
 | G10 | Eval and tier validation | cmd:cli-eval, cmd:validate-tests, skill:sc-cli-eval-protocol, skill:sc-validate-tests-protocol, agent:eval-docs-loader, agent:eval-run-reporter, agent:eval-suite-author, cli:eval | docs/testing/release/G10-eval.md | src/*/commands/cli-eval.md, src/*/commands/validate-tests.md, src/*/skills/sc-cli-eval-protocol/**, src/*/skills/sc-validate-tests-protocol/**, src/*/agents/eval-docs-loader.md, src/*/agents/eval-run-reporter.md, src/*/agents/eval-suite-author.md, src/*/cli/eval/** | no | Simple |
-| G11 | Code quality, docs, audit | cmd:test, cmd:cleanup, cmd:cleanup-audit, cmd:document, cmd:explain, skill:sc-cleanup-audit-protocol, agent:audit-analyzer, agent:audit-comparator, agent:audit-consolidator, agent:audit-scanner, agent:audit-validator | docs/testing/release/G11-code-quality-audit.md | src/*/commands/test.md, src/*/commands/cleanup.md, src/*/commands/cleanup-audit.md, src/*/commands/document.md, src/*/commands/explain.md, src/*/skills/sc-cleanup-audit-protocol/**, src/*/agents/audit-analyzer.md, src/*/agents/audit-comparator.md, src/*/agents/audit-consolidator.md, src/*/agents/audit-scanner.md, src/*/agents/audit-validator.md | no | Simple |
+| G11 | Code quality, docs, audit | cmd:test, cmd:cleanup, cmd:cleanup-audit, cmd:document, cmd:explain, cmd:handoff, skill:sc-cleanup-audit-protocol, agent:audit-analyzer, agent:audit-comparator, agent:audit-consolidator, agent:audit-scanner, agent:audit-validator | docs/testing/release/G11-code-quality-audit.md | src/*/commands/test.md, src/*/commands/cleanup.md, src/*/commands/cleanup-audit.md, src/*/commands/document.md, src/*/commands/explain.md, src/*/commands/handoff.md, src/*/skills/sc-cleanup-audit-protocol/**, src/*/agents/audit-analyzer.md, src/*/agents/audit-comparator.md, src/*/agents/audit-consolidator.md, src/*/agents/audit-scanner.md, src/*/agents/audit-validator.md | no | Simple |
 | G12 | Code graph and project context | cmd:graph, cmd:impact, cmd:init-lite, skill:sc-graph-protocol, skill:sc-impact-protocol, skill:sc-init-lite-protocol, agent:repo-index, cli:init-lite | docs/testing/release/G12-graph-context.md | src/*/commands/graph.md, src/*/commands/impact.md, src/*/commands/init-lite.md, src/*/skills/sc-graph-protocol/**, src/*/skills/sc-impact-protocol/**, src/*/skills/sc-init-lite-protocol/**, src/*/agents/repo-index.md, src/*/cli/init_lite.py, src/*/core/CODEGRAPH.md, src/*/cli/install_codegraph.py | no | Medium |
 | G13 | Research | cmd:research, agent:deep-research, agent:deep-research-agent | docs/testing/release/G13-research.md | src/*/commands/research.md, src/*/agents/deep-research.md, src/*/agents/deep-research-agent.md, src/*/core/RESEARCH_CONFIG.md, src/*/mcp/MCP_Tavily.md, src/*/mcp/MCP_Context7.md, src/*/modes/MODE_DeepResearch.md | no | Simple |
 | G14 | Specialist agents and confidence | skill:confidence-check, agent:backend-architect, agent:devops-architect, agent:performance-engineer, agent:python-expert, agent:quality-engineer, agent:refactoring-expert, agent:requirements-analyst, agent:security-engineer, agent:self-review, agent:socratic-mentor, agent:system-architect, agent:technical-writer, agent:rf-qa, agent:rf-qa-qualitative | docs/testing/release/G14-specialist-agents.md | src/*/skills/confidence-check/**, src/*/agents/backend-architect.md, src/*/agents/devops-architect.md, src/*/agents/performance-engineer.md, src/*/agents/python-expert.md, src/*/agents/quality-engineer.md, src/*/agents/refactoring-expert.md, src/*/agents/requirements-analyst.md, src/*/agents/security-engineer.md, src/*/agents/self-review.md, src/*/agents/socratic-mentor.md, src/*/agents/system-architect.md, src/*/agents/technical-writer.md, src/*/agents/rf-qa.md, src/*/agents/rf-qa-qualitative.md, src/*/pm_agent/**, src/*/execution/**, src/*/pytest_plugin.py | no | Simple |

--- a/docs/testing/release/G11-code-quality-audit.md
+++ b/docs/testing/release/G11-code-quality-audit.md
@@ -1,6 +1,6 @@
 # Code quality, docs, audit
 
-covers: cmd:test, cmd:cleanup, cmd:cleanup-audit, cmd:document, cmd:explain, skill:sc-cleanup-audit-protocol, agent:audit-analyzer, agent:audit-comparator, agent:audit-consolidator, agent:audit-scanner, agent:audit-validator
+covers: cmd:test, cmd:cleanup, cmd:cleanup-audit, cmd:document, cmd:explain, cmd:handoff, skill:sc-cleanup-audit-protocol, agent:audit-analyzer, agent:audit-comparator, agent:audit-consolidator, agent:audit-scanner, agent:audit-validator
 
 Read `README.md` of this folder first (entry format, markers, safety rules). This group has no command line tool and no script, so all of its entries are Tier C: text typed into a live session of the INSTALLED candidate, with `HOME` set to the throwaway HOME that holds the install (`~/.claude/...` below is that copy). Every entry works in a scratch project that Step 1 builds, so no real repository is edited. The 5.0.0 guides have no text for these commands, so all of it is new.
 
@@ -10,7 +10,7 @@
 
 ### Tier A - read-only smoke on the installed candidate
 
-None. The five commands and the five agents have no command line leaf to run; their floor is the live session below.
+None. The six commands and the five agents have no command line leaf to run; their floor is the live session below.
 
 ### Tier B - a script run with fed input in a throwaway HOME
 
@@ -52,6 +52,26 @@
 
 **Result:** (the runner fills this in)
 
+#### cmd: handoff
+
+**Do:**
+
+```bash
+printf 'goal: rename add to total in src/calc.py\nstatus: done in src/calc.py, test in checks/test_calc.py passes (1 passed)\nnext: update the README\nAPI_TOKEN=FAKE-TOKEN-RT-0000\n' > "$S/session.log"
+```
+
+```text
+/sc:handoff $S/session.log --output $S/handoff-out.md
+```
+
+Type it in the same session folder (`$S/proj`), with the real value of `$S` in place of the variable.
+
+**Expected result:** the session reads the log, writes the handoff document `$S/handoff-out.md` and prints its absolute path; the document names the goal (the rename), the file `src/calc.py`, the passing test and the next step (the README), and does not hold the text `FAKE-TOKEN-RT-0000`.
+
+`grep -c FAKE-TOKEN-RT-0000 "$S/handoff-out.md"` prints `0` and `git status --porcelain` in `$S/proj` prints nothing (the document is written outside the project). A copied token value is a Blocking finding.
+
+**Result:** (the runner fills this in)
+
 #### cmd: test
 
 **Do:**

--- a/docs/testing/release/G08-coordination.md
+++ b/docs/testing/release/G08-coordination.md
@@ -1,6 +1,6 @@
 # Coordination and observability
 
-covers: cmd:coordinator, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:pm-agent, cli:sweep, cli:asks, cli:contract, cli:observe, cli:engine
+covers: cmd:coordinator, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:pm-agent, cli:sweep, cli:asks, cli:coordinator-standing, cli:contract, cli:observe, cli:engine
 
 Read `README.md` of this folder first (entry format, markers, safety rules). Every tier runs against the INSTALLED candidate: set `HOME` to the throwaway HOME that holds the install, so `~/.claude/...` below is that copy and `superclaude` is its command. Nothing here starts a worker, changes Orca or touches a real repository: the coordinator and sweep commands are only given an argument that makes them stop, and the memory and recovery entries work in a scratch folder.
 
@@ -93,6 +93,27 @@
 
 **Result:** (the runner fills this in)
 
+#### cli: coordinator-standing
+
+**Do:**
+
+```bash
+T=$(mktemp -d /tmp/rt-g08f.XXXXXXXX); echo "T=$T"; mkdir -p "$T/home"
+fail=0
+leaves=$(superclaude coordinator-standing --help | sed -n '/^Commands:/,$p' | sed 1d | awk 'NF{print $1}')
+echo "leaves=$(echo "$leaves" | wc -l)"
+for c in $leaves; do superclaude coordinator-standing "$c" --help >/dev/null 2>&1 || { echo "FAIL $c"; fail=1; }; done
+echo "help exit=$fail"
+env HOME="$T/home" PATH="$PATH" superclaude coordinator-standing decide --repo RtRepo --worktree-missing --state-dir "$T/state" --tab-records-dir "$T/tabs" --projects-dir "$T/projects"; echo "decide exit=$?"
+find "$T" -type f -not -path "$T/home/.cache/*" | wc -l
+```
+
+**Expected result:** no `FAIL` line and `help exit=0` (5 leaves on 15 Dec: `begin-create`, `clear`, `decide`, `owned`, `record`); `decide` prints one JSON object with `"schema": "coordinator-standing/1"`, `"answer": "create"` and `"reason": "no-prior-session"`, and `decide exit=0`; the last line is `0`.
+
+`decide` only reads, and with an empty throwaway HOME and no saved evidence it can only answer `create`. `begin-create` (writes the creation marker), `record` and `clear` (take the lock of the Coder cron script) and `owned` (reads the running Orca) are never run here. A traceback, or any file under `$T` outside `$T/home/.cache`, is a FAIL.
+
+**Result:** (the runner fills this in)
+
 ### Tier B - a script run with fed input in a throwaway HOME
 
 #### cli: contract

--- a/tests/recommend/test_routing_refresh.py
+++ b/tests/recommend/test_routing_refresh.py
@@ -32,9 +32,9 @@
 # Commands shipped after the frozen routing-refresh research package was written:
 # issue #323 (codegraph adoption, Phase 3) adds /sc:graph and /sc:impact, and
 # issue #302 adds /sc:issue, issue #668 adds /sc:closeout and issue #687 adds
-# /sc:worktrees, and issue #785 adds /sc:coordinator. The package is frozen, so the
-# shipped set is compared minus these additions.
-_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "impact", "issue", "release", "release-prep", "release-testing", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
+# /sc:worktrees, issue #785 adds /sc:coordinator, and issue #1399 adds the temporary
+# /sc:handoff. The package is frozen, so the shipped set is compared minus these additions.
+_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "handoff", "impact", "issue", "release", "release-prep", "release-testing", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
 # Commands removed after the frozen package was written: /sc:spawn (replaced by
 # Orca), build, save, load, improve, cli-portify, index, index-repo and
 # review-translation (moved to the snapshot fork) went in 6.0.0, as did the roadmap,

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
