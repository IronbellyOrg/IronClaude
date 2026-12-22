57d0fcc3c15b65a5861b0cdd7a8981f776155295
Review one task for spec compliance.

Task brief: ## Task 6: Regenerate the README from its generator and fix its stale paths

Depends on: Task 5

Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py`: change `PLAN` at line 9 so its path points into the `done` folder of `.dev/tasks` instead of the `to-do` folder (the package moved there; the file name and the `:116` suffix stay), and (only when the marker command of the Constraints prints no log name; this task runs on every path) (M-02) replace the claim text of row 2.5 on line 22 with: `In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run or says nothing about a check, and the result ran and the label INFERRED when its sheet row reports a check as done`. Then save the validator and self-test outputs to literal temporary files: `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py > /tmp/t1436-val.txt` and the same with `--selftest > /tmp/t1436-self.txt`, run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py /tmp/t1436-val.txt /tmp/t1436-self.txt` once (the script takes the last line of each file for README rows 3.1 and 3.2, which do not change), remove the two temporary files, and run `validate.py` once more because it checks the README against the plan text. Source: `./source.md` section 2.6.

Covers: REQ-1436003

Acceptance criteria:
- T6.AC1: `git diff HEAD --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md` prints at most `5	5` (rows 1.1 to 1.4 and row 2.5; `4	4` when the fallback left row 2.5 alone). If it prints more, restore the README with `git checkout HEAD --` on its path and apply the same line edits by hand; this is not a stop trigger.
- T6.AC2: `grep -n 'tasks/to-do' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py` prints nothing: the stale path is gone from the README and from its generator.
- T6.AC3: The second `validate.py` run prints `FAILURES: 0`.
(AC ids: T6.AC1 to T6.AC3, in source order; plan file .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/TASK-WF-designSpecRev1-20261221-230634.md, task lines 138 to 149.)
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
Start sha: 57d0fcc3c15b65a5861b0cdd7a8981f776155295
Diff against the start snapshot: === .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py
@@ -6,7 +6,7 @@
 import sys
 
 OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # this file sits in artifacts/renderings/tools/
-PLAN = "`.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116`"
+PLAN = "`.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116`"
 val = open(sys.argv[1], encoding="utf-8").read().strip().splitlines()[-1]
 selft = open(sys.argv[2], encoding="utf-8").read().strip().splitlines()[-1]
 
@@ -19,7 +19,7 @@
     ("2.2", "The only words outside quotes are Ran:, Not run:, Not known:, Look at first:, not known, ran, not run, INFERRED, UNVERIFIED, VERIFIED, Refs #N, Closes #N and the arithmetic of variant B", "SOURCE", "`./artifacts/renderings/tools/validate.py`"),
     ("2.3", "A prompt field that no sheet row answers is written as the single line not known, which covers Look at first, Screenshots, Risk and Rollout or rollback", "SOURCE", "`./artifacts/renderings/tools/render.py`"),
     ("2.4", "Checklist lines stay unticked and unchanged, except the CI line of pull request 951, which is ticked with the mark of row 4.4", "SOURCE", "`./artifacts/renderings/tools/render.py`"),
-    ("2.5", "In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run, the result ran and the label INFERRED when its sheet row reports a check as done, and not known for both otherwise", "SOURCE", "`./artifacts/renderings/tools/render.py` and `./artifacts/renderings/tools/validate.py`"),
+    ("2.5", "In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run or says nothing about a check, and the result ran and the label INFERRED when its sheet row reports a check as done", "SOURCE", "`./artifacts/renderings/tools/render.py` and `./artifacts/renderings/tools/validate.py`"),
     ("2.6", "Every sheet row whose claim holds not run or not known, or whose tag is NOT KNOWN, is placed in every rendering of its sample", "SOURCE", "`./artifacts/renderings/tools/validate.py`"),
     ("2.7", "The marks can be removed for counting with the pattern `\\[fact [0-9.]+\\]`", "SOURCE", "`./artifacts/renderings/tools/render.py`"),
     ("2.8", "The files of this folder are the twelve renderings named sample-variant.md, the byte copy pr951-as-merged-reference.md, the note pr951-incumbent-vs-as-merged.md, this README and the three scripts under tools", "SOURCE", "`./artifacts/renderings/tools/render.py`"),

=== .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md
@@ -4,15 +4,15 @@
 
 | # | Claim | Tag | Evidence |
 |---|---|---|---|
-| 1.1 | The rule for every rendering is `Each rendering uses only the facts in that sample's fact sheet.` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
-| 1.2 | The rule for a closing keyword is `a closing keyword is used only when the fact sheet says the work finished the issue, otherwise a non-closing reference is used` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
-| 1.3 | The rule for ticks is `a checklist line is ticked only when the fact sheet supports it` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
-| 1.4 | The rule for a missing fact is that it is `never an invented result` | [SOURCE] | `.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
+| 1.1 | The rule for every rendering is `Each rendering uses only the facts in that sample's fact sheet.` | [SOURCE] | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
+| 1.2 | The rule for a closing keyword is `a closing keyword is used only when the fact sheet says the work finished the issue, otherwise a non-closing reference is used` | [SOURCE] | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
+| 1.3 | The rule for ticks is `a checklist line is ticked only when the fact sheet supports it` | [SOURCE] | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
+| 1.4 | The rule for a missing fact is that it is `never an invented result` | [SOURCE] | `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116` |
 | 2.1 | Every filled piece of text in a rendering is a quote of the claim cell of one cited fact-sheet row, parsed from the sheet when the generator runs, followed by the mark [fact N.M] | [SOURCE] | `./artifacts/renderings/tools/render.py` |
 | 2.2 | The only words outside quotes are Ran:, Not run:, Not known:, Look at first:, not known, ran, not run, INFERRED, UNVERIFIED, VERIFIED, Refs #N, Closes #N and the arithmetic of variant B | [SOURCE] | `./artifacts/renderings/tools/validate.py` |
 | 2.3 | A prompt field that no sheet row answers is written as the single line not known, which covers Look at first, Screenshots, Risk and Rollout or rollback | [SOURCE] | `./artifacts/renderings/tools/render.py` |
 | 2.4 | Checklist lines stay unticked and unchanged, except the CI line of pull request 951, which is ticked with the mark of row 4.4 | [SOURCE] | `./artifacts/renderings/tools/render.py` |
-| 2.5 | In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run, the result ran and the label INFERRED when its sheet row reports a check as done, and not known for both otherwise | [SOURCE] | `./artifacts/renderings/tools/render.py` and `./artifacts/renderings/tools/validate.py` |
+| 2.5 | In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run or says nothing about a check, and the result ran and the label INFERRED when its sheet row reports a check as done | [SOURCE] | `./artifacts/renderings/tools/render.py` and `./artifacts/renderings/tools/validate.py` |
 | 2.6 | Every sheet row whose claim holds not run or not known, or whose tag is NOT KNOWN, is placed in every rendering of its sample | [SOURCE] | `./artifacts/renderings/tools/validate.py` |
 | 2.7 | The marks can be removed for counting with the pattern `\[fact [0-9.]+\]` | [SOURCE] | `./artifacts/renderings/tools/render.py` |
 | 2.8 | The files of this folder are the twelve renderings named sample-variant.md, the byte copy pr951-as-merged-reference.md, the note pr951-incumbent-vs-as-merged.md, this README and the three scripts under tools | [SOURCE] | `./artifacts/renderings/tools/render.py` |

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t6-readme.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t6-readme.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t6-readme.log
@@ -0,0 +1,14 @@
+## validate.py to /tmp/t1436-val.txt
+exit status: 0
+## validate.py --selftest to /tmp/t1436-self.txt
+exit status: 0
+## write_readme.py once
+README written
+exit status: 0
+## validate.py once more
+checked 12 renderings plus the reference and the notes; FAILURES: 0
+exit status: 0
+## numstat README
+5	5	.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md
+## grep tasks/to-do (must print nothing)
+grep rc=1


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
