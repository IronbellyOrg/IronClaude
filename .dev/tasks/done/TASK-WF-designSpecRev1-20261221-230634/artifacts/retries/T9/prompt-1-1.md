fc05a1ee6b203e8a1f786366f1a2cc8a0a28b327
Review one task for spec compliance.

Task brief: ## Task 9: Replace the example in the contributing guide

Depends on: Task 8

Edit `docs/developer-guide/contributing-code.md`, section "Pull Request Template" (heading at line 219; read the lines first). Keep the blockquote sentence at line 221. Replace only the old fenced example block (it starts with `## Description` and holds `Type of Change`; lines 223 to 243) with the block below, then add after its closing fence one line: `The example stops at Changes; the skill, command or agent section, the checklist, Screenshots and Notes follow as in the template.` (merged requirements, section "Contributing guide specification"; use a four-backtick outer fence when editing so the inner fence survives):

````markdown
```markdown
# Pull Request

## Scope in one line

Show the new pull request template sections in the contributing guide example.

## Look at first

docs/developer-guide/contributing-code.md, section Pull Request Template: the example block.

## Changed areas

| Area | Files or directories | What changed |
|---|---|---|
| docs | docs/developer-guide/contributing-code.md | Example block rewritten for the new template |

## Verification

| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| The example's headings equal the template's first seven | ran | VERIFIED | diff of the two heading lists printed nothing |
| uv run pytest tests/core -q | not applicable | VERIFIED | Docs-only change; no test reads this file |

## How this meets the acceptance criteria

| Criterion | Met | Where shown, or why not |
|---|---|---|
| The guide example shows the new sections | yes | contributing-code.md, section Pull Request Template |

## Related Issues

Closes #N

## Changes

- Rewrote the example block to follow the new template.
```
````

Acceptance criteria:
- T9.AC1: `grep -n 'Type of Change' docs/developer-guide/contributing-code.md` prints nothing, and `grep -c 'The example stops at Changes' docs/developer-guide/contributing-code.md` prints 1.
- T9.AC2: The heading check prints nothing from `diff`: `sed -n '/^### Pull Request Template/,/^### Code Review Process/p' docs/developer-guide/contributing-code.md | grep '^## ' > /tmp/t1436-guide.txt`, then `grep '^## ' .github/PULL_REQUEST_TEMPLATE.md | head -7 > /tmp/t1436-tmpl.txt`, then `diff /tmp/t1436-guide.txt /tmp/t1436-tmpl.txt`, then `rm /tmp/t1436-guide.txt /tmp/t1436-tmpl.txt`: the guide example shows the new sections in template order.
- T9.AC3: Line 221 of the guide is unchanged and `git diff HEAD --stat -- docs/developer-guide/contributing-code.md` shows that one file only.
(AC ids: T9.AC1 to T9.AC3, in source order; plan file .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/TASK-WF-designSpecRev1-20261221-230634.md, task lines 184 to 234.)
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
Start sha: fc05a1ee6b203e8a1f786366f1a2cc8a0a28b327
Diff against the start snapshot: === docs/developer-guide/contributing-code.md (modified) ===
--- a/docs/developer-guide/contributing-code.md (start snapshot)
+++ b/docs/developer-guide/contributing-code.md
@@ -221,26 +221,45 @@
 > The template GitHub shows on new pull requests is [.github/PULL_REQUEST_TEMPLATE.md](../../.github/PULL_REQUEST_TEMPLATE.md); the example below is an illustration only.
 
 ```markdown
-## Description
-Brief description of context file changes
-
-## Type of Change
-- [ ] Bug fix in context files
-- [ ] New feature (agent, command, skill)
-- [ ] Documentation improvement
-- [ ] Installation system enhancement
-
-## Testing
-- [ ] Manual testing with Claude Code
-- [ ] Context file validation passes
-- [ ] Examples validated in Claude Code conversations
-
-## Checklist
-- [ ] Files follow SuperClaude conventions
-- [ ] Self-review completed
-- [ ] Documentation updated
-- [ ] No breaking changes to existing context
-```
+# Pull Request
+
+## Scope in one line
+
+Show the new pull request template sections in the contributing guide example.
+
+## Look at first
+
+docs/developer-guide/contributing-code.md, section Pull Request Template: the example block.
+
+## Changed areas
+
+| Area | Files or directories | What changed |
+|---|---|---|
+| docs | docs/developer-guide/contributing-code.md | Example block rewritten for the new template |
+
+## Verification
+
+| Check | Result | Label | Evidence or reason |
+|---|---|---|---|
+| The example's headings equal the template's first seven | ran | VERIFIED | diff of the two heading lists printed nothing |
+| uv run pytest tests/core -q | not applicable | VERIFIED | Docs-only change; no test reads this file |
+
+## How this meets the acceptance criteria
+
+| Criterion | Met | Where shown, or why not |
+|---|---|---|
+| The guide example shows the new sections | yes | contributing-code.md, section Pull Request Template |
+
+## Related Issues
+
+Closes #N
+
+## Changes
+
+- Rewrote the example block to follow the new template.
+```
+
+The example stops at Changes; the skill, command or agent section, the checklist, Screenshots and Notes follow as in the template.
 
 ### Code Review Process
 

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t9-check.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t9-check.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t9-check.log
@@ -0,0 +1,20 @@
+## grep -n 'Type of Change' (must print nothing)
+grep status: 1
+## grep -c 'The example stops at Changes' (must print 1)
+1
+## heading check
+diff status: 0
+## Scope in one line
+## Look at first
+## Changed areas
+## Verification
+## How this meets the acceptance criteria
+## Related Issues
+## Changes
+## line 221 of the guide
+> The template GitHub shows on new pull requests is [.github/PULL_REQUEST_TEMPLATE.md](../../.github/PULL_REQUEST_TEMPLATE.md); the example below is an illustration only.
+## git diff HEAD --stat for the guide
+ docs/developer-guide/contributing-code.md | 57 ++++++++++++++++++++-----------
+ 1 file changed, 38 insertions(+), 19 deletions(-)
+## line 221 against HEAD
+cmp status: 0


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
