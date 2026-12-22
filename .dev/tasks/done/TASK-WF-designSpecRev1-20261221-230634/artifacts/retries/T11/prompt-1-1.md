bf8b2ea33b2244629efb40f33c9ce1df18344a6f
Review one task for spec compliance.

Task brief: ## Task 11: Write the pull request body for the submit step

Depends on: Task 10

Create `.dev/issues/1436/pr-body.md`, the body the submit step passes to `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`, filled in the new template's own sections: `Scope in one line`, `Look at first` (the new acceptance-criteria section of `.github/PULL_REQUEST_TEMPLATE.md`), `Changed areas` (one row per first folder: `.github`, `tests`, `docs`, `.dev`), `Verification` (one row per command actually run in Tasks 1 to 10, with its real result, `ran` or `not run`, and a label), `How this meets the acceptance criteria` (one row per criterion of the issue, quoted exactly as `.dev/issues/1436/criteria.md` writes it with its id, with Met `yes`, `partly` or `no` and where it is shown), `Related Issues`, and `Changes`. The quoted criterion rows are exempt from the word ban below. Name issue 1436 on exactly one line of the body, with the line holding the text `IronbellyOrg/IronClaude#1436`: `Fixes IronbellyOrg/IronClaude#1436` only when every acceptance criterion is delivered once this pull request merges, otherwise `Refs IronbellyOrg/IronClaude#1436`. This run takes the `Refs` form, because the thread answers are written to a file for the coordinator and nothing is posted on pull request 1435, so the review-thread criterion is `partly` delivered; the criterion about the submit step itself counts as delivered by this pull request. Outside the quoted criterion rows and that one issue line, use none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved in the body (write settled or repaired instead), and the body states that automated pull requests do not fill the new section until the separate issue for making the submit path read the template ships. End the file with a line starting `After the submit step, the printed URL must start with https://github.com/IronbellyOrg/IronClaude/pull/`. This plan does not commit, push or open the pull request; the launch prompt of this worktree does, through `/sc:pr-submit --monitor 3`. Source: `./source.md` sections 5, 6 and 8.5.

Covers: REQ-1436005

Acceptance criteria:
- T11.AC1: `.dev/issues/1436/pr-body.md` exists, holds the seven sections above, and `grep -c 'IronbellyOrg/IronClaude#1436' .dev/issues/1436/pr-body.md` prints 1, with the `Refs` form chosen by the stated rule.
- T11.AC2: `grep -n -i -E '(fixes|closes|resolves|fixed|closed|resolved) +(IronbellyOrg/IronClaude)?#?[0-9]' .dev/issues/1436/pr-body.md` prints nothing in the `Refs` case, and prints only the one issue line in the `Fixes` case: the pull request body is ready for the submit step through `/sc:pr-submit --monitor 3`.
- T11.AC3: The last line states that the printed pull request URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`, and the file is not staged.
(AC ids: T11.AC1 to T11.AC3, in source order; plan file .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/TASK-WF-designSpecRev1-20261221-230634.md, task lines 253 to 264.)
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
Start sha: bf8b2ea33b2244629efb40f33c9ce1df18344a6f
Diff against the start snapshot: === .dev/issues/1436/pr-body.md (new file) ===
--- a/.dev/issues/1436/pr-body.md (start snapshot)
+++ b/.dev/issues/1436/pr-body.md
@@ -0,0 +1,62 @@
+## Scope in one line
+
+Roll out the reviewer-first pull request template with a new section for how the change meets the issue's acceptance criteria, pin its headings with one small test, update the contributing guide example, and settle the open research-file threads of pull request 1435.
+
+## Look at first
+
+The new section "How this meets the acceptance criteria" in `.github/PULL_REQUEST_TEMPLATE.md` (lines 25 to 31): it is the one block added on top of the saved reviewer-first diff.
+
+## Changed areas
+
+| Area | Files or directories | What changed |
+|---|---|---|
+| `.github` | `.github/PULL_REQUEST_TEMPLATE.md` | The saved reviewer-first diff, plus the seven-line acceptance-criteria block (numstat against `origin/integration`: 32 added, 10 deleted) |
+| `tests` | `tests/core/test_pr_template_headings.py` | New test: the template keeps the reviewer-first headings in order |
+| `docs` | `docs/developer-guide/contributing-code.md` | The example block in "Pull Request Template" now shows the new sections |
+| `.dev` | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts` (research tools, three variant C renderings, README, recommendation pair) and the task package under `.dev/tasks/` | Research files repaired as asked by the review threads of pull request 1435; plan, ledger and evidence logs of this change |
+
+## Verification
+
+All logs are in `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/` while the package is in `to-do`, or the same folder under `done` after the run archives it.
+
+| Check | Result | Label | Evidence or reason |
+|---|---|---|---|
+| `make sync-dev` | ran | VERIFIED | exit status 0, `t1-sync.log` |
+| Baseline before any edit: the two template tests, `make lint`, `make verify-sync`, `uv run pytest tests/core -q` | ran | VERIFIED | all four exit 0, 321 passed, `t1-baseline.log` |
+| `uv run pytest tests/core/test_pr_template_headings.py -q` on the old template | ran | VERIFIED | fails at the first assertion with `Summary` first, as intended, `t1-red.log` |
+| `uv run ruff check` and `ruff format --check` on the new test | ran | VERIFIED | both clean (run during Task 1) |
+| `count.py --selftest` | ran | VERIFIED | `SELFTEST OK`, `t3-selftest.log` and `t5-validate.log` |
+| Trial run of `render.py` on the untouched tree | ran | VERIFIED | exit 0, 12 body lines, empty `git status`, `t4-probe.log` |
+| Re-render of the variant C samples, then the per-file gate | ran | VERIFIED | exit 0; numstat `7 7`, `2 2`, `3 3`, `t5-check.log` |
+| `validate.py` and `validate.py --selftest` | ran | VERIFIED | `FAILURES: 0` and `SELFTEST OK missed=0`, the new case is caught, `t5-validate.log` |
+| README regenerated from `write_readme.py`, then `validate.py` again | ran | VERIFIED | numstat `5 5`, no `tasks/to-do` left, `FAILURES: 0`, `t6-readme.log` |
+| `patch --dry-run` and `patch -p0` of the saved template diff | ran | VERIFIED | both exit 0, no `.rej` or `.orig` file, `t8-check.log` |
+| Exact template check against `origin/integration` plus the saved diff | ran | VERIFIED | one hunk of exactly the seven added lines; numstat `32 10`, `t8-check.log` |
+| The three template tests, `make lint`, `make verify-sync`, `uv run pytest tests/core -q` after the template edit and again at the end | ran | VERIFIED | 4 passed; lint and sync exit 0; 322 passed, `t8-check.log` and `t10-gates.log` |
+| Guide example headings against the template's first seven | ran | VERIFIED | `diff` printed nothing, `t9-check.log` |
+| Scope check of `git diff --name-only`, `git diff --cached --name-only` and untracked files | ran | VERIFIED | only allowed files and known extras; two untracked paths under `.dev/decisions/` (the run's own decision ledger) are reported, not staged, `t10-scope.log` |
+| Posts, comments or thread resolutions on pull request 1435 | not run | VERIFIED | not allowed in this change; the answers are written to a file for the coordinator |
+
+## How this meets the acceptance criteria
+
+| Criterion | Met | Where shown, or why not |
+|---|---|---|
+| REQ-1436001: The template matches the D1 choice: `git diff origin/integration -- .github/PULL_REQUEST_TEMPLATE.md` shows the saved diff (plus D3), or no change for `D1-c`. | yes | The template is the saved diff plus the one seven-line block; the exact check prints one hunk of those seven lines (Verification rows on the template). |
+| REQ-1436002: The template tests pass in full: `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -q`; with `D4-a`, the new heading test fails on the old template and passes on the new one. | yes | 4 passed with the new heading test; it failed on the old template at the first assertion (`t1-red.log`). |
+| REQ-1436003: Every open review thread of pull request 1435 is answered or fixed, and `t10facts.sh` no longer copies from `/tmp`. | partly | `t10facts.sh` is repaired and the other six threads are repaired in the research files; all seven answers are written to `.dev/issues/1436/thread-answers.md` for the coordinator, but nothing is posted on pull request 1435 in this change, so the threads stay open on GitHub until the coordinator posts them. |
+| REQ-1436004: Tests, lint and sync pass: `make lint && make verify-sync && uv run pytest tests/core -q`. Only the allowed files changed: `git diff --cached --name-only`. | yes | `t10-gates.log` shows all three passing; `t10-scope.log` shows only allowed files changed. |
+| REQ-1436005: The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`. | yes | This pull request is opened through that command; the printed URL is checked at the end of this file. |
+
+## Related Issues
+
+Refs IronbellyOrg/IronClaude#1436
+
+## Changes
+
+- Added the section "How this meets the acceptance criteria" to the template, after the Verification table and before Related Issues, on top of the saved reviewer-first diff.
+- Added `tests/core/test_pr_template_headings.py`, which pins the reviewer-first headings in order.
+- Rewrote the example in the contributing guide to follow the new template.
+- Repaired the research files named by the open threads of pull request 1435: a strict Verification rule in the variant C renderer and validator (a bare `not known` is rejected), the word `reported` in the done-word list, a self-test for `count.py`, the `/tmp` copy line in `t10facts.sh`, the stale path in the README and its generator, and row 4.7 of variant C; the three variant C renderings and the README were regenerated.
+- Automated pull requests do not fill the new section until the separate issue for making the submit path read the template ships; that work is not part of this change.
+
+After the submit step, the printed URL must start with https://github.com/IronbellyOrg/IronClaude/pull/

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t11-check.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t11-check.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t11-check.log
@@ -0,0 +1,18 @@
+## grep -c 'IronbellyOrg/IronClaude#1436' (must print 1)
+1
+## closing-word grep, Refs case (must print nothing)
+grep status: 1
+## banned words outside the quoted criterion rows (only the quoted REQ-1436003 row may match)
+46:| REQ-1436003: Every open review thread of pull request 1435 is answered or fixed, and 
+## section headings
+1:## Scope in one line
+5:## Look at first
+9:## Changed areas
+18:## Verification
+40:## How this meets the acceptance criteria
+50:## Related Issues
+54:## Changes
+## last line
+After the submit step, the printed URL must start with https://github.com/IronbellyOrg/IronClaude/pull/
+## git status of the file (?? = not staged)
+?? .dev/issues/1436/pr-body.md


Codegraph context:
index_state: fresh
checked_at: 2026-12-21T23:12:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1436
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1436
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): none listed; this task changes no symbol that has callers.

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
