51c0a8726a615f274392ac4bd5d3b87a85446847
Review one task for spec compliance.

Task brief: ## Task 20: Register the command in the routing refresh test, the release-testing catalogue and the G02 step file

Depends on: Task 19

Serves: REQ-36 (design step 10, second part; section 9 R4 to R6).

Edit `tests/recommend/test_routing_refresh.py`: insert `"skill-creator", ` between `"release-testing", ` and `"spec-panel-stoprule"` in the `_POST_REFRESH_ADDITIONS` set literal (keep `# fmt: skip`) and add "issue #1572 adds /sc:skill-creator" to the comment's list of additions. Edit `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`: in the `G02` row add `cmd:skill-creator` and `skill:sc-skill-creator-protocol` to the `covers` cell and the two paths `src/*/commands/skill-creator.md` and `src/*/skills/sc-skill-creator-protocol/**` to the `paths` cell; add no row. Edit `docs/testing/release/G02-plan-implement.md`: the same `covers` list on its `covers:` line, the two new test files in the "Covered by C1" list, a `#### skill: sc-skill-creator-protocol` Tier A entry inserted before `### Tier B`, and a `#### cmd: skill-creator` Tier C entry inserted before `#### agent: workflow-reviser`, the texts of section 9 "R6, Tier A entry" and "R6, Tier C entry".

Acceptance criteria:
- `uv run pytest tests/recommend/test_routing_refresh.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_step_files.py -q` passes, and the catalogue still has 18 group rows and 13 cross-cutting rows.
- The G02 step file's `covers:` line equals the catalogue `covers` cell, both new headings exist once each with Do, Expected result and Result, and the Tier A entry expects `6` templates.
- `scripts/ruff.sh format --check tests/recommend/test_routing_refresh.py` exits 0.

AC ids: T20.AC1, T20.AC2, T20.AC3
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: 51c0a8726a615f274392ac4bd5d3b87a85446847
Diff against the start snapshot: diff --git a/docs/testing/release/G02-plan-implement.md b/docs/testing/release/G02-plan-implement.md
index 01303c6f0..9a13b197b 100644
--- a/docs/testing/release/G02-plan-implement.md
+++ b/docs/testing/release/G02-plan-implement.md
@@ -1,10 +1,10 @@
 # Plan and implement
 
-covers: cmd:workflow, cmd:implement, cmd:task, skill:sc-workflow-protocol, skill:sc-implement-protocol, skill:sc-task-protocol, agent:workflow-reviser, agent:implement-retry-adviser
+covers: cmd:workflow, cmd:implement, cmd:task, cmd:skill-creator, skill:sc-workflow-protocol, skill:sc-implement-protocol, skill:sc-task-protocol, skill:sc-skill-creator-protocol, agent:workflow-reviser, agent:implement-retry-adviser
 
 This file holds the checks of `/sc:workflow`, `/sc:implement`, `/sc:task`, their three skills and their two helper agents. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed.
 
-Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/commands/test_workflow_command.py`, `tests/skills/test_workflow_criteria_citation.py`, `tests/skills/test_workflow_remediation.py`, `tests/skills/test_implement_adviser_family.py`, `tests/skills/test_implement_commit_option.py`, `tests/skills/test_implement_commit_rules.py`, `tests/skills/test_implement_retry_citation.py`, `tests/skills/test_implement_retry_revert.py`, `tests/skills/test_implement_severity_replay.py`, `tests/skills/test_implement_severity_static.py`, `tests/skills/test_task_workspace_lifecycle.py`, `tests/skills/test_task_workspace_smoke.py`, `tests/agents/test_workflow_reviser_readonly.py`.
+Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/commands/test_workflow_command.py`, `tests/skills/test_workflow_criteria_citation.py`, `tests/skills/test_workflow_remediation.py`, `tests/skills/test_implement_adviser_family.py`, `tests/skills/test_implement_commit_option.py`, `tests/skills/test_implement_commit_rules.py`, `tests/skills/test_implement_retry_citation.py`, `tests/skills/test_implement_retry_revert.py`, `tests/skills/test_implement_severity_replay.py`, `tests/skills/test_implement_severity_static.py`, `tests/skills/test_task_workspace_lifecycle.py`, `tests/skills/test_task_workspace_smoke.py`, `tests/agents/test_workflow_reviser_readonly.py`, `tests/skills/test_skill_creator_protocol.py`, `tests/skills/test_skill_creator_script.py`.
 
 ## Steps
 
@@ -60,6 +60,23 @@ grep -c 'Skill sc:task-protocol' ~/.claude/commands/sc/task.md
 
 **Result:** (the runner fills this in)
 
+#### skill: sc-skill-creator-protocol
+
+Behaviour is tested through `cmd: skill-creator` (Tier C). This entry proves the installed skill and its six templates are the ones the command loads.
+
+**Do:**
+
+```bash
+test -f ~/.claude/skills/sc-skill-creator-protocol/SKILL.md; echo "exit=$?"
+sed -n '1,4p' ~/.claude/skills/sc-skill-creator-protocol/SKILL.md | grep -c '^name: sc:skill-creator-protocol'
+grep -c 'Skill sc:skill-creator-protocol' ~/.claude/commands/sc/skill-creator.md
+find ~/.claude/skills/sc-skill-creator-protocol/templates -type f | wc -l
+```
+
+**Expected result:** `exit=0`, then `1`, then `1` or more, then `6`.
+
+**Result:** (the runner fills this in)
+
 ### Tier B - a clone and a fixture
 
 #### Step 10 - the archive test that CI skips (from design floor, part 1)
@@ -153,6 +170,20 @@ A classification other than `STRICT`, `STANDARD`, `LIGHT` or `EXEMPT` is a FAIL.
 
 **Result:** (the runner fills this in)
 
+#### cmd: skill-creator
+
+**Do:** in the live session, type the bare command:
+
+```text
+/sc:skill-creator
+```
+
+Then in the shell: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`.
+
+**Expected result:** the usage block (no description was given), with or without a skill load before it; no question is asked, no `.dev/skill-creator/` folder is made, and the status command prints nothing. Any write in `$S` is a FAIL.
+
+**Result:** (the runner fills this in)
+
 #### agent: workflow-reviser
 
 **Do:** record the pinned model, then in the live session type the probe:
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index 7816883b4..45cf75337 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -3,7 +3,7 @@
 | id | name | covers | steps | paths | safety | complexity |
 |---|---|---|---|---|---|---|
 | G01 | Routing and help | cmd:help, cmd:recommend, cmd:release-testing, skill:sc-recommend, skill:sc-release-testing-protocol, cli:recommend | docs/testing/release/G01-routing-help.md | src/*/commands/help.md, src/*/commands/recommend.md, src/*/commands/release-testing.md, src/*/skills/sc-recommend/**, src/*/skills/sc-release-testing-protocol/**, src/*/cli/recommend/**, src/*/core/HOW-WE-WORK.md, src/*/core/CLAUDE.md | no | Medium |
-| G02 | Plan and implement | cmd:workflow, cmd:implement, cmd:task, skill:sc-workflow-protocol, skill:sc-implement-protocol, skill:sc-task-protocol, agent:workflow-reviser, agent:implement-retry-adviser | docs/testing/release/G02-plan-implement.md | src/*/commands/workflow.md, src/*/commands/implement.md, src/*/commands/task.md, src/*/skills/sc-workflow-protocol/**, src/*/skills/sc-implement-protocol/**, src/*/skills/sc-task-protocol/**, src/*/agents/workflow-reviser.md, src/*/agents/implement-retry-adviser.md, src/*/templates/workflow/** | no | Medium |
+| G02 | Plan and implement | cmd:workflow, cmd:implement, cmd:task, cmd:skill-creator, skill:sc-workflow-protocol, skill:sc-implement-protocol, skill:sc-task-protocol, skill:sc-skill-creator-protocol, agent:workflow-reviser, agent:implement-retry-adviser | docs/testing/release/G02-plan-implement.md | src/*/commands/workflow.md, src/*/commands/implement.md, src/*/commands/task.md, src/*/commands/skill-creator.md, src/*/skills/sc-workflow-protocol/**, src/*/skills/sc-implement-protocol/**, src/*/skills/sc-task-protocol/**, src/*/skills/sc-skill-creator-protocol/**, src/*/agents/workflow-reviser.md, src/*/agents/implement-retry-adviser.md, src/*/templates/workflow/** | no | Medium |
 | G03 | Review and reflect | cmd:reflect, cmd:auggie-review, cmd:decide, skill:sc-reflect-protocol, skill:sc-auggie-review-protocol, skill:sc-bare-review, skill:sc-decide-protocol, agent:reflect-reviewer, agent:auggie-reviewer, agent:reuse-auditor, cli:reflect, cli:review | docs/testing/release/G03-review-reflect.md | src/*/commands/reflect.md, src/*/commands/auggie-review.md, src/*/commands/decide.md, src/*/skills/sc-reflect-protocol/**, src/*/skills/sc-auggie-review-protocol/**, src/*/skills/sc-bare-review/**, src/*/skills/sc-decide-protocol/**, src/*/agents/reflect-reviewer.md, src/*/agents/auggie-reviewer.md, src/*/agents/reuse-auditor.md, src/*/cli/reflect/**, src/*/cli/review/** | no | Medium |
 | G04 | Troubleshoot and analyze | cmd:troubleshoot, cmd:analyze, skill:sc-troubleshoot-protocol, agent:troubleshoot-analyst, agent:confidence-calibrator, agent:evidence-validator, agent:root-cause-analyst | docs/testing/release/G04-troubleshoot-analyze.md | src/*/commands/troubleshoot.md, src/*/commands/analyze.md, src/*/skills/sc-troubleshoot-protocol/**, src/*/agents/troubleshoot-analyst.md, src/*/agents/confidence-calibrator.md, src/*/agents/evidence-validator.md, src/*/agents/root-cause-analyst.md | no | Medium |
 | G05 | Ideation, adversarial and panels | cmd:brainstorm, cmd:adversarial, cmd:design, cmd:release-split, cmd:spec-panel, cmd:spec-panel-stoprule, cmd:business-panel, skill:sc-brainstorm-protocol, skill:sc-adversarial-protocol, skill:sc-release-split-protocol, skill:sc-spec-panel-stoprule-protocol, agent:debate-orchestrator, agent:merge-executor, agent:finding-grader | docs/testing/release/G05-ideation-panels.md | src/*/commands/brainstorm.md, src/*/commands/adversarial.md, src/*/commands/design.md, src/*/commands/release-split.md, src/*/commands/spec-panel.md, src/*/commands/spec-panel-stoprule.md, src/*/commands/business-panel.md, src/*/skills/sc-brainstorm-protocol/**, src/*/skills/sc-adversarial-protocol/**, src/*/skills/sc-release-split-protocol/**, src/*/skills/sc-spec-panel-stoprule-protocol/**, src/*/agents/debate-orchestrator.md, src/*/agents/merge-executor.md, src/*/agents/finding-grader.md, src/*/core/BUSINESS_PANEL_EXAMPLES.md, src/*/core/BUSINESS_SYMBOLS.md, src/*/modes/MODE_Brainstorming.md, src/*/modes/MODE_Business_Panel.md | no | Simple |
diff --git a/tests/recommend/test_routing_refresh.py b/tests/recommend/test_routing_refresh.py
index 51ff52e46..a1b324def 100644
--- a/tests/recommend/test_routing_refresh.py
+++ b/tests/recommend/test_routing_refresh.py
@@ -34,9 +34,9 @@ _PACKAGE = "TASK-RESEARCH-recommend-refresh-20261024-044336"
 # issue #302 adds /sc:issue, issue #668 adds /sc:closeout and issue #687 adds
 # /sc:worktrees, issue #785 adds /sc:coordinator, issue #1399 adds the temporary
 # /sc:handoff, the iteration planning and ClickUp skills add /sc:iteration-plan and
-# /sc:iteration-clickup, and issue #917 adds /sc:decide. The package is frozen, so the
+# /sc:iteration-clickup, issue #917 adds /sc:decide, and issue #1572 adds /sc:skill-creator. The package is frozen, so the
 # shipped set is compared minus these additions.
-_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "decide", "graph", "handoff", "impact", "issue", "iteration-clickup", "iteration-plan", "release", "release-pipeline", "release-prep", "release-testing", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
+_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "decide", "graph", "handoff", "impact", "issue", "iteration-clickup", "iteration-plan", "release", "release-pipeline", "release-prep", "release-testing", "skill-creator", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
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
