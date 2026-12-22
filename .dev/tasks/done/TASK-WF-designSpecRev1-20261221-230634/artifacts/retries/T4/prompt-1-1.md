782a253771db44fe8ba41055cefd903ef76e0752
Review one task for spec compliance.

Task brief: ## Task 4: Make the Verification rule strict in the renderer and validator, and fix variant row 4.7

Depends on: Task 3

Run the marker command of the Constraints first and skip this task entirely when it prints a log name (M-02). When a run is resumed and `git diff HEAD --name-only` already lists `renderings/tools/render.py`, `renderings/tools/validate.py` or `variants/variant-c-reviewer-first.md` under the research folder, restore those three paths first with `git checkout HEAD -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md`, so that the trial run meets the untouched tree (M-08). Work in `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/` (called `RP` here). Step zero, before any edit and while `.github/PULL_REQUEST_TEMPLATE.md` is still untouched: run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py` once (the trial run) with its output redirected to `./artifacts/t4-probe.log`, and write the exit status of that same call on the next line of the log (`echo "exit status: $?"` in the same Bash call, no pipe). Then `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` must print nothing, the exit status must be 0 and the log must hold the `N body lines` lines of the renderer (the last line it prints is the as-merged note line, not a `body lines` line); append the status output to `./artifacts/t4-probe.log`. If the exit status is not 0, the log holds no `body lines` line, or the status prints anything, restore the renderings folder with `git checkout HEAD --` on each changed path and take the fallback of the Constraints. Also confirm `grep -rn 'reported' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples` prints only `small-facts.md:38`.

Then make these edits, and no others:
- In `RP/renderings/tools/validate.py`: at line 139 change the word `reports` in the done-word list to `report(?:s|ed)`; at line 142 change `want = ("not known", "not known")` to `want = ("not run", "UNVERIFIED")`. Leave `WORDS` (line 27) and the bare `not known` return at lines 99 and 100 alone, because prompt fields such as `Look at first` keep a bare `not known` (decision D3-a). In `selftest()` (starts line 305; the cases list is built at lines 315 to 344 and its loop handles tuple payloads) add one case before the loop: read `large-variant-c.md` from `REND`, replace the first line that contains `| not run | UNVERIFIED |` with that line carrying `| not known | not known |`, and append `("a variant C verification row with a bare not known result", ("large", "variant-c", txt))`; it must be CAUGHT.
- In `RP/renderings/tools/render.py`: at line 177 make the same word-list change; at line 180 the unconditional `result, label = "not known", "not known"` becomes `result, label = ("not run", "UNVERIFIED") if with_label else ("not known", "not known")`. The function `verification_rows(sh, with_label)` (line 169) is called by `render_c` at line 305 with `True` and by `render_b` at line 287 with `False` for the variant B expanded-path matrix, so the condition keeps variant B output unchanged (correction found while grounding the first plan; see `./artifacts/codegraph-grounding.md`). Do not touch the assertion at lines 46 and 47.
- In `RP/variants/variant-c-reviewer-first.md` replace line 51 (row 4.7; read it first) so its claim reads `Issue 956 is the separate formatter report, and this variant ships no formatter`, keeping the rest of the row (evidence cell `./artifacts/baseline.md:59`). The line sits above the template marker at line 58, so no rendering body or count moves.

Do not run the validator self-test or the renderer again in this task: the new case needs the re-rendered files of Task 5. Source: `./source.md` sections 2.4, 8.1 and 8.6.

Covers: REQ-1436003

Acceptance criteria:
- T4.AC1: `./artifacts/t4-probe.log` shows `exit status: 0`, at least one `body lines` line and an empty `git status` for the renderings folder after the trial run, so the renderer reproduces the committed files and did not merely crash.
- T4.AC2: `uv run python -c "import ast; ast.parse(open('.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py').read()); ast.parse(open('.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py').read())"` exits 0.
- T4.AC3: `grep -n 'report(?:s|ed)' ` over the two scripts prints one hit in each, and `grep -nE '(want = \(|result, label = )"not known"'` over the two scripts prints nothing: the strict check rejects a bare not known in a Verification row of variant C.
- T4.AC4: `git diff HEAD -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants` shows only the lines named above, and `git diff HEAD --numstat` for the variant C file prints `1	1`.
- T4.AC5: When the marker command of the Constraints prints a log name, the `FALLBACK:` line of that stop log, cited by `path:line`, is the evidence: it is the stop reason, and the line `closing check: 0 paths` above it shows that the paths of the restore list had no diff against HEAD when the stop happened. If the line is in `./artifacts/t3-selftest.log` or `./artifacts/t4-probe.log`, the bullets above that need the trial run or the edits do not apply (M-02). If it is in `./artifacts/t5-validate.log`, the restore undid the edits of this task on purpose, so the edit bullets above (the third and fourth) describe the end of this task and no longer hold (M-03).
(AC ids: T4.AC1 to T4.AC5, in source order; plan file .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/TASK-WF-designSpecRev1-20261221-230634.md, task lines 102 to 122.)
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
Start sha: 782a253771db44fe8ba41055cefd903ef76e0752
Diff against the start snapshot: === .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py
@@ -174,10 +174,10 @@
         check = sh.q(rid, cut) if cut else sh.whole(rid)
         if cut:
             result, label = "not run", "UNVERIFIED"
-        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|reports|checked)\b", claim):
+        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
             result, label = "ran", "INFERRED"
         else:
-            result, label = "not known", "not known"
+            result, label = ("not run", "UNVERIFIED") if with_label else ("not known", "not known")
         ev = f"[fact {rid}]"
         out.append((check, result, label, ev) if with_label else (check, result, ev))
     return out

=== .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py
@@ -136,10 +136,10 @@
         claim = rows[m.group(1)][0]
         if "Marked not run:" in claim:
             want = ("not run", "UNVERIFIED")
-        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|reports|checked)\b", claim):
+        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
             want = ("ran", "INFERRED")
         else:
-            want = ("not known", "not known")
+            want = ("not run", "UNVERIFIED")
         if (result, label) != want:
             errs.append(f"{where}: result and label {result}/{label} do not follow the rule {want}")
 
@@ -342,6 +342,11 @@
     # the same defect in a PR 951 rendering: a closing keyword
     p951 = open(f"{REND}/pr951-incumbent.md", encoding="utf-8").read().replace("Refs #376 [fact 5.1]", "Closes #376 [fact 5.1] [fact 5.2]")
     cases.append(("a closing keyword in a sample whose sheet says the issue is not finished", ("pr951", "incumbent", p951)))
+    # a variant C verification row carrying a bare not known result: the strict rule must reject it
+    vc = open(f"{REND}/large-variant-c.md", encoding="utf-8").read().split("\n")
+    r = next(k for k, l in enumerate(vc) if "| not run | UNVERIFIED |" in l)
+    vc[r] = vc[r].replace("| not run | UNVERIFIED |", "| not known | not known |", 1)
+    cases.append(("a variant C verification row with a bare not known result", ("large", "variant-c", "\n".join(vc))))
     bad = 0
     for label, payload in cases:
         if isinstance(payload, tuple):

=== .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md
@@ -48,7 +48,7 @@
 | 4.4 | It could fill Verification from the test commands it ran and their output, label a row VERIFIED only for what it observed, and write not run with a reason for what it did not run | [JUDGMENT] | row 4.1 |
 | 4.5 | It could write a closing word in Related Issues only when the work finished the issue and a Refs line otherwise | [JUDGMENT] | `./artifacts/source-comparison.md:93` |
 | 4.6 | The Look at first field cannot be derived from facts the author already holds, so a person or the author's own judgment writes it | [JUDGMENT] | row 1.6 |
-| 4.7 | Issue 956 is the separate formatter report, so any formatter change belongs to issue 956 and this variant ships none | [SOURCE] | `./artifacts/baseline.md:59` |
+| 4.7 | Issue 956 is the separate formatter report, and this variant ships no formatter | [SOURCE] | `./artifacts/baseline.md:59` |
 
 ## 5 What is not known
 

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t4-probe.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t4-probe.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t4-probe.log
@@ -0,0 +1,16 @@
+pr951-incumbent.md 100 body lines
+pr951-variant-a.md 102 body lines
+pr951-variant-b.md 138 body lines
+pr951-variant-c.md 105 body lines
+small-incumbent.md 93 body lines
+small-variant-a.md 95 body lines
+small-variant-b.md 100 body lines
+small-variant-c.md 101 body lines
+large-incumbent.md 103 body lines
+large-variant-a.md 105 body lines
+large-variant-b.md 143 body lines
+large-variant-c.md 110 body lines
+as-merged reference and difference note written
+exit status: 0
+git status --short (renderings):
+git status lines: 0

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t4-check.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t4-check.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t4-check.log
@@ -0,0 +1,45 @@
+## ast.parse of both scripts
+ast_rc=0
+## grep report(?:s|ed) per script
+.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py:139:        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
+.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py:177:        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
+## grep strict old forms (must print nothing)
+old_form_rc=1
+## git diff HEAD numstat
+2	2	.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py
+7	2	.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py
+1	1	.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md
+## git diff HEAD (scripts and variants)
+diff --git a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py
+index 037228dc0..d64e02621 100644
+--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py
++++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py
+@@ -177 +177 @@ def verification_rows(sh, with_label):
+-        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|reports|checked)\b", claim):
++        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
+@@ -180 +180 @@ def verification_rows(sh, with_label):
+-            result, label = "not known", "not known"
++            result, label = ("not run", "UNVERIFIED") if with_label else ("not known", "not known")
+diff --git a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py
+index 77494fddc..134e0c112 100644
+--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py
++++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py
+@@ -139 +139 @@ def check_table_row(line, rows, errs, where, variant_c_verification):
+-        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|reports|checked)\b", claim):
++        elif re.search(r"\b(passed|succeeded|ran|rechecked|resolve|clean|gave|report(?:s|ed)|checked)\b", claim):
+@@ -142 +142 @@ def check_table_row(line, rows, errs, where, variant_c_verification):
+-            want = ("not known", "not known")
++            want = ("not run", "UNVERIFIED")
+@@ -344,0 +345,5 @@ def selftest():
++    # a variant C verification row carrying a bare not known result: the strict rule must reject it
++    vc = open(f"{REND}/large-variant-c.md", encoding="utf-8").read().split("\n")
++    r = next(k for k, l in enumerate(vc) if "| not run | UNVERIFIED |" in l)
++    vc[r] = vc[r].replace("| not run | UNVERIFIED |", "| not known | not known |", 1)
++    cases.append(("a variant C verification row with a bare not known result", ("large", "variant-c", "\n".join(vc))))
+diff --git a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md
+index dad34ac1b..4f1740647 100644
+--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md
++++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md
+@@ -51 +51 @@
+-| 4.7 | Issue 956 is the separate formatter report, so any formatter change belongs to issue 956 and this variant ships none | [SOURCE] | `./artifacts/baseline.md:59` |
++| 4.7 | Issue 956 is the separate formatter report, and this variant ships no formatter | [SOURCE] | `./artifacts/baseline.md:59` |


Codegraph context:
index_state: fresh
checked_at: 2026-12-21T23:12:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1436
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1436
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): confirmed by Grep and Read (the grep rows are leads, each hit read): `verification_rows` (render.py:169, changed) is called at render.py:287 (render_b, with_label=False, in the same file, not in the changed hunks) and at render.py:305 (render_c, with_label=True); `check_table_row` (validate.py:126, changed) is called at validate.py:213. A copy of the old script under artifacts/retries/T8/artifacts-2 holds its own verification_rows and is not a dependent. No other file calls these symbols.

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
