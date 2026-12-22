<!-- trimmed 2026-12-22 from 635 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-designSpecRev1-20261221-230634/artifacts/retries/T8/prompt-1-1.md -->
c9ad2c695976cf9de004d18a1b70d1518aa9e739
Review one task for spec compliance.

Task brief: ## Task 8: Apply the saved diff and add the acceptance-criteria section to the template

Depends on: Task 7

This task runs after the research chain on purpose: the renderer asserts that the working-tree template equals the base-commit template, so the template stays untouched until Task 7 is done (a skipped task counts as met) (M-02). Edit `.github/PULL_REQUEST_TEMPLATE.md` in two steps. First apply the saved diff, which touches only this file: `patch -p0 .github/PULL_REQUEST_TEMPLATE.md < .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommended-template.diff` (a dry run with `--dry-run` exits 0 on today's template; if the real run refuses, make the same edits by hand with the Edit tool and rely on the exact diff check below, and remove any `.rej` or `.orig` file the refused run left beside the template). Second, insert, between the blank line after the Verification table and the line `## Related Issues`, the seven-line block of the merged requirements section "Template specification", Step B, copied character for character from that file (the comment line holds an example id, so copy it, do not retype it). The seven lines are: the heading line `## How this meets the acceptance criteria`; a blank line; one HTML comment line that tells the author to write one row per acceptance criterion quoted as the issue writes it, defines Met as `yes`, `partly` or `no`, says a `partly` or `no` row means the Related Issues section below uses a non-closing reference, gives the one-line not-applicable form, and says to paste no review results or check status; the table header `| Criterion | Met | Where shown, or why not |`; the rule line `|---|---|---|`; the empty row `| | | |`; and a final blank line.

Resulting level-two headings, in order: Scope in one line, Look at first, Changed areas, Verification, How this meets the acceptance criteria, Related Issues, Changes, Skill command or agent changes (not available yet), Checklist, Screenshots (if applicable), Notes. The block holds no checklist line and no `rebased onto` text, so both existing tests keep reading their lines. Source: `./source.md` sections 2.1 and 8.1.

Covers: REQ-1436001, REQ-1436002

Acceptance criteria:
- T8.AC1: `git diff --numstat origin/integration -- .github/PULL_REQUEST_TEMPLATE.md` prints `32	10`, and the exact check passes: `mkdir -p /tmp/t1436/.github`, then `git show origin/integration:.github/PULL_REQUEST_TEMPLATE.md > /tmp/t1436/.github/PULL_REQUEST_TEMPLATE.md`, then `patch -d /tmp/t1436 -p0 < .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommended-template.diff`, then `diff /tmp/t1436/.github/PULL_REQUEST_TEMPLATE.md .github/PULL_REQUEST_TEMPLATE.md` prints one hunk whose seven added lines are the block, then `rm -r /tmp/t1436`: the template differs from the saved diff only by that block.
- T8.AC2: `grep -n '^## ' .github/PULL_REQUEST_TEMPLATE.md` prints the eleven headings above in order, with the new section fifth.
- T8.AC3: Each of `grep -c '^- \[ \] Launch contexts:' .github/PULL_REQUEST_TEMPLATE.md`, `grep -c '^- \[ \] Any changed command that reads live Orca or ledger data' .github/PULL_REQUEST_TEMPLATE.md` and ``grep -c 'rebased onto `origin/' .github/PULL_REQUEST_TEMPLATE.md`` prints 1.
- T8.AC4: `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py tests/core/test_pr_template_headings.py -q` passes in full: the template tests pass and the heading test passes on the new template.
- T8.AC5: `make lint`, `make verify-sync` and `uv run pytest tests/core -q` each pass or show no failure that is not already in `./artifacts/t1-baseline.log`, and no `.rej` or `.orig` file exists beside the template.
(AC ids: T8.AC1 to T8.AC5, in source order; plan file .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/TASK-WF-designSpecRev1-20261221-230634.md, task lines 167 to 182.)
Global constraints: ## Constraints

- Settled decisions: the owner ruled "4. Recommendations approved" on 2026-12-21, so the saved reviewer-first diff is applied, the "Look at first" field stays, one heading test is added, the guide example is updated, and making `/sc:pr-submit` fill the template is a separate issue the coordinator files and is not part of this plan.
- Verbatim texts (the acceptance-criteria block, the heading test, the guide example and the thread replies) are in `.dev/brainstorms/20261221-191444-pr-template-rollout/merged-requirements.md`; section names are given in each task. Interfaces, edit points and gates are in `./source.md`, whose section 8 (the repairs after the review of the first plan) wins over its sections 2.5, 2.8 and 3 where they differ.
- Necessary deviation from the requirements and `./source.md` sections 2.5 and 3: `RP/renderings/tools/render.py` asserts that the working-tree template equals the base-commit template (lines 46 and 47) and runs that check before it writes anything, and `RP/renderings/tools/validate.py` and `render.py` are tracked files inside the renderings folder. So the template and guide tasks run after the research chain, and the per-file gate names the three variant C files. Only the order of the tasks, three pathspecs and the wording of some gates change; no expected number and no verbatim text changes. The stop rule below goes beyond `./source.md` section 8.6 in one place and beyond section 8.1 in another: its restore list also covers a file that the Task 5 re-render changed, not only one that the trial run changed, because Task 5 states that no other file changed; and Task 8 reads 'a skipped task counts as met' where `./source.md` section 8.1 names Task 5, 6 or 7 (M-02).
- `RP` means `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts`. Commands below spell the full path out.
- Allowed files: `.github/PULL_REQUEST_TEMPLATE.md`, `tests/core/test_pr_template_headings.py` (new), `docs/developer-guide/contributing-code.md`, and under `RP`: `template-checks-tools/t10facts.sh`, `measurements-tools/count.py`, `renderings/tools/render.py`, `renderings/tools/validate.py`, `renderings/tools/write_readme.py`, `renderings/README.md`, `variants/variant-c-reviewer-first.md`, `renderings/large-variant-c.md`, `renderings/pr951-variant-c.md`, `renderings/small-variant-c.md`, `recommendation-tools/build_recommendation.py`, `recommendation.md`, plus `measurements-tools/counts.json` only when the recount rule runs; and this plan's own package folder, written as the pattern `.dev/tasks/*/TASK-WF-designSpecRev1-20261221-230634/` (it holds this plan, `./source.md` and `./artifacts/`, and may sit under `to-do` or `done`), and the archived earlier packages `.dev/tasks/*/TASK-WF-designSpecRev1-20261221-224625/` (the plan this one repairs), `.dev/tasks/*/TASK-WF-designSpecRev1-20261221-210251/` (the plan that package repaired) and `.dev/tasks/archive/TASK-WF-designSpec-20261221-195257/` (the superseded first package that the plan review's repair step archived) (M-02) (`.dev/tasks/` is always staged). Written but not part of the pull request: `.dev/issues/1436/thread-answers.md` and `.dev/issues/1436/pr-body.md`. Known extras that exist untracked before Task 1 and stay neither staged nor deleted: `.dev/brainstorms/20261221-191444-pr-template-rollout/`, `.dev/issues/1436/` and every run folder under `.dev/reflect/` (the review runs of the first and of this plan).
- Forbidden: `/sc:pr-submit` (`src/superclaude/commands/pr-submit.md`), `CLAUDE.md`, any file under `.claude/` edited by hand, added or staged (the one allowed write there is the gitignored mirror that `make sync-dev` fills in Task 1), `RP/template-checks-tools/t10check.sh`, `RP/measurements.md`, the two existing template tests, and any post, comment, reply or thread resolution on pull request 1435. This plan makes no commit, push or pull request; those steps follow the launch prompt of this worktree after the plan is done.
- Never run, because each overwrites recorded research output: `RP/template-checks-tools/t10build.sh`, `t10check.sh`, `t10verify.sh`, `RP/recommendation-tools/build_recommendation.py`, bare `RP/measurements-tools/count.py`, bare `RP/renderings/tools/render.py` and `RP/renderings/tools/write_readme.py`. The only exceptions are the named runs in Tasks 4, 5, 6 and the recount rule of Task 5.
- Stop rule and fallback for the research chain (Tasks 3 to 7) (M-02). A stop trigger is any of these: the count self-test of Task 3 prints a difference; the trial run of Task 4 changes any file, exits with a status other than 0 or leaves no `N body lines` line in `./artifacts/t4-probe.log`; in Task 5, the render run exits with a status other than 0, the per-file gate shows anything other than `7 7`, `2 2` and `3 3` for the three variant C files, the status check lists a path other than those three files, `tools/render.py` and `tools/validate.py`, `validate.py` does not print `FAILURES: 0`, `validate.py --selftest` does not print `SELFTEST OK missed=0`, or `count.py --selftest` still prints a difference after the recount rule; or a recount in Task 5 moves a number that `RP/measurements.md` or `RP/recommendation.md` cite. A failed README gate in Task 6 is not a stop trigger: its hand edit of the same five lines applies and the chain goes on. When a trigger fires, the task that found it makes no further edit or run of its own text and does three things in this order. First, it restores these paths with `git checkout HEAD -- <path>` (from HEAD, because a plain checkout reads the index): `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py`, `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py`, `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md`, `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md`, `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md`, `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md`, `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json` when the recount ran, and every other path that `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` prints, whether the trial run of Task 4 or the re-render of Task 5 changed it (an untracked file is reported and never deleted). Second, it runs the closing check, `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json`, which must print nothing (the paths are spelled out in full, because git prints nothing and exits 0 for a path that does not exist, so a shorthand would pass for the wrong reason); when it prints a path, the task restores that path with `git checkout HEAD --` and runs the check again; right after the check printed nothing, the task appends the line `closing check: 0 paths` to its own stop log, which is `./artifacts/t3-selftest.log`, `./artifacts/t4-probe.log` or `./artifacts/t5-validate.log`. Third, it appends one line `FALLBACK: Task <n>: <reason>` as the last line of that log; that line is the stop reason and the test every later task uses, and each skip bullet cites it by `path:line`. The marker command is `grep -l '^FALLBACK:' .dev/tasks/*/TASK-WF-designSpecRev1-20261221-230634/artifacts/*.log`, run from the repository root with the package pattern of the allowed files (no `to-do` prefix, so it works while the package sits under `to-do` or `done`): it prints the name of each stop log that holds a `FALLBACK:` line, exits 0 when it prints a name and 1 when it prints none, and always has a file to search because the Task 1 logs exist; the chain took the fallback when it prints a name. Exit status 2 means a wrong path (the folder was not found), never 'no fallback': correct the path and run the command again. Tasks 4, 5 and 7 each run the marker command first and are skipped entirely when it prints a log name. Task 6 runs on every path: after a fallback it makes only the `PLAN` path fix in `write_readme.py` and regenerates the README (row 2.5 untouched, gate `4 4`), and it edits row 2.5 only when the marker command prints nothing. Tasks 8 to 11 run on every path. A skipped task writes nothing and counts as met for every `Depends on` line. Keep the edits of Task 2 (`t10facts.sh`) and Task 3 (`count.py`) and the `PLAN` path fix of Task 6; leave README row 2.5, `build_recommendation.py` and `recommendation.md` unchanged (M-02). Task 10 then writes the answers for T1, T2 and T7 from the fallback drafts of the merged requirements section "Stop rule and fallback", each opened with one sentence saying the fix was attempted (when the Task 3 count self-test stopped the chain: that the fix was not started) (M-02), what stopped it, and that the issue's strict-check step is therefore open. Never answer silently. A recount trigger also appends one line `DECISION NEEDED: <number> moved from <old> to <new>` to `./artifacts/t5-validate.log` after its `closing check:` line and before its `FALLBACK:` line (M-02), edits neither `RP/measurements.md` nor `RP/recommendation.md`, and otherwise takes the same fallback. A fallback or that stop ends the research chain only: Tasks 8, 9, 10 and 11 still run.
- Every per-file gate and every restore in the research chain names `HEAD` (`git diff HEAD --numstat`, `git checkout HEAD --`): a plain `git diff` and `git checkout --` read the index, and a staging of `.dev/tasks` by the executor or the coordinator would hide the edits from the gates and make a restore do nothing.
- Full gates: `make lint`, `make verify-sync` and `uv run pytest tests/core -q` are recorded on the untouched tree in Task 1. A bullet that requires one of them to pass means: it passes, or it shows no failure that is not already in `./artifacts/t1-baseline.log`; a failure that exists before any edit is reported there and to the coordinator and is never blamed on this work.
- Commands use literal paths and no shell variables. Python runs use `uv run python`. Temporary files live at literal `/tmp/t1436*` names and are removed afterwards. `gh api` is not used. Read the exit status of a command in the same Bash call that ran it, never through a pipe such as `| tee` (a pipe reports the status of `tee`).
Start sha: c9ad2c695976cf9de004d18a1b70d1518aa9e739
Diff against the start snapshot: === .github/PULL_REQUEST_TEMPLATE.md (modified) ===
--- a/.github/PULL_REQUEST_TEMPLATE.md (start snapshot)
+++ b/.github/PULL_REQUEST_TEMPLATE.md
@@ -1,18 +1,44 @@
 # Pull Request
 
-## Summary
+## Scope in one line
 
-<!-- Briefly explain the purpose of this PR -->
+<!-- What this PR changes and why, in one line -->
+
+## Look at first
+
+<!-- The file or area a reviewer should open first, and why -->
+
+## Changed areas
+
+<!-- One row per area, meaning the first folder of a path, with the files or directories touched -->
+| Area | Files or directories | What changed |
+|---|---|---|
+| | | |
+
+## Verification
+
+<!-- One row per check. Result is `ran`, `not run` or `not applicable`. A ran row needs evidence, and a not run or not applicable row needs a reason. Label each claim VERIFIED, INFERRED or UNVERIFIED, and write "not known: <what was checked>" for what you could not find out. -->
+| Check | Result | Label | Evidence or reason |
+|---|---|---|---|
+| | | | |
+
+## How this meets the acceptance criteria
+
+<!-- One row per item of the issue's acceptance criteria or done-when list, quoted as the issue writes it (keep its ID, such as REQ-1436001, if it has one). Met is `yes`, `partly` or `no`. Where shown names the Verification row, file or commit that shows it, or gives the reason when Met is not `yes`; a `partly` or `no` row means the Related Issues section below uses Refs #N, not Closes #N. When the issue has no such list, write one line: not applicable: <why>. Do not paste review results or CI check status here; reviewers read those live on GitHub. -->
+| Criterion | Met | Where shown, or why not |
+|---|---|---|
+| | | |
+
+## Related Issues
+
+<!-- Include related issue numbers, if any: Closes #N only when this PR finishes the issue, Refs #N when work remains -->
+Closes #
+Refs #
 
 ## Changes
 
 <!-- List the major changes -->
 -
-
-## Related Issues
-
-<!-- Include related issue numbers, if any -->
-Closes #
 
 ## Skill, command or agent changes (not available yet)
 
@@ -59,10 +85,6 @@
 - [ ] Add comments to complex logic.
 - [ ] Properly document API changes.
 
-## Testing Methods
-
-<!-- How to verify this PR works -->
-
 ## Screenshots (if applicable)
 
 <!-- Attach screenshots if there are UI changes -->

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t8-check.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t8-check.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t8-check.log
@@ -0,0 +1,496 @@
+## block equals the seven lines of merged-requirements.md lines 56-62
+cmp status: 0
+## numstat against origin/integration
+32	10	.github/PULL_REQUEST_TEMPLATE.md
+## exact check against the saved diff
+patching file .github/PULL_REQUEST_TEMPLATE.md
+patch status: 0
+24a25,31
+> ## How this meets the acceptance criteria
+> 
+> <!-- One row per item of the issue's acceptance criteria or done-when list, quoted as the issue writes it (keep its ID, such as REQ-1436001, if it has one). Met is `yes`, `partly` or `no`. Where shown names the Verification row, file or commit that shows it, or gives the reason when Met is not `yes`; a `partly` or `no` row means the Related Issues section below uses Refs #N, not Closes #N. When the issue has no such list, write one line: not applicable: <why>. Do not paste review results or CI check status here; reviewers read those live on GitHub. -->
+> | Criterion | Met | Where shown, or why not |
+> |---|---|---|
+> | | | |
+> 
+diff status: 1
+## headings
+3:## Scope in one line
+7:## Look at first
+11:## Changed areas
+18:## Verification
+25:## How this meets the acceptance criteria
+32:## Related Issues
+38:## Changes
+43:## Skill, command or agent changes (not available yet)
+55:## Checklist
+88:## Screenshots (if applicable)
+92:## Notes
+## line counts that must print 1
+1
+1
+1
+## stray patch files beside the template (must print 0)
+0
+## three template tests
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1436
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, anyio-4.16.0
+collected 4 items
+
+tests/core/test_default_branch_agreement.py .                            [ 25%]
+tests/core/test_pr_template_launch_contexts.py ..                        [ 75%]
+tests/core/test_pr_template_headings.py .                                [100%]
+
+============================== 4 passed in 4.14s ===============================
+exit status: 0
+## make lint
[trimmed: 191 lines copied from .dev/tasks/done/TASK-WF-designSpecRev1-20261221-230634/artifacts/retries/T1/prompt-1-1.md lines 117-307]
+## make verify-sync
[trimmed: 223 lines copied from .dev/tasks/done/TASK-WF-designSpecRev1-20261221-230634/artifacts/retries/T1/prompt-1-1.md lines 309-531]
+## uv run pytest tests/core -q
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1436
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, anyio-4.16.0
+collected 322 items
+
+tests/core/test_claude_md_routing_block.py ......                        [  1%]
+tests/core/test_claude_md_worktree_rule.py .....                         [  3%]
+tests/core/test_codegraph_guide.py .................                     [  8%]
+tests/core/test_default_branch_agreement.py .                            [  9%]
+tests/core/test_how_we_work_post_release_route.py .....                  [ 10%]
+tests/core/test_how_we_work_routing_table.py ........................... [ 18%]
+........................................................................ [ 41%]
+.......................                                                  [ 48%]
+tests/core/test_how_we_work_worktree_policy.py ......................... [ 56%]
+........................................................................ [ 78%]
+...........                                                              [ 81%]
+tests/core/test_orca_session_launch_guidance.py .....                    [ 83%]
+tests/core/test_pr_template_headings.py .                                [ 83%]
+tests/core/test_pr_template_launch_contexts.py ..                        [ 84%]
+tests/core/test_project_claude_md_absolute_rules.py .................... [ 90%]
+.......................                                                  [ 97%]
+tests/core/test_research_config.py ....                                  [ 99%]
+tests/core/test_research_routing_rule.py ...                             [100%]
+
+============================= 322 passed in 4.45s ==============================
+exit status: 0
+## done


Codegraph context:
index_state: fresh
checked_at: 2026-12-21T23:12:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1436
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1436
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): the template file is read by tests/core/test_default_branch_agreement.py, tests/core/test_pr_template_launch_contexts.py and the new tests/core/test_pr_template_headings.py (confirmed by Grep and Read; all three ran green after the edit, see ./artifacts/t8-check.log), and by the contributing guide example (Task 9, a later task). No other file in the checkout reads the template's headings.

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
