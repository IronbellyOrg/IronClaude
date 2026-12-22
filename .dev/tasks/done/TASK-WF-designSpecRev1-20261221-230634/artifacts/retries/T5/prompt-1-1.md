5efa6350b2610e6d8dad94a848f9e88e4625eb2d
Review one task for spec compliance.

Task brief: ## Task 5: Re-render the variant C samples once, validate, and check each file

Depends on: Task 4

Run the marker command of the Constraints first and skip this task entirely when it prints a log name (M-02). Run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py` once, with its output redirected to `./artifacts/t5-validate.log` and the exit status of that same call written on the next line (no pipe); the exit status must be 0 and the log must hold the `N body lines` lines. Then check the per-file line counts: `git diff HEAD --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md` must print exactly three lines, `7	7` for `large-variant-c.md` (six Verification rows plus the header line, which carries the first twelve characters of the variant file's sha256), `2	2` for `pr951-variant-c.md` (one row plus the header) and `3	3` for `small-variant-c.md` (two rows plus the header; the row whose sheet text says `reported with drift` becomes `ran` and `INFERRED`, the other `not run` and `UNVERIFIED`). Then `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` must list the three variant C files and the two edited scripts `tools/render.py` and `tools/validate.py` and nothing else: no variant A, variant B or incumbent rendering and neither generated note (`pr951-as-merged-reference.md`, `pr951-incumbent-vs-as-merged.md`) changed. Read `git diff HEAD` of each of the three variant C files once: only the header hash and the Result and Label cells of Verification rows may differ. Then run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py`, the same with `--selftest`, and `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest`, and append the three outputs to `./artifacts/t5-validate.log`. Recount rule: only if the count self-test prints a difference, run bare `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py` once; if any number that `RP/measurements.md` or `RP/recommendation.md` cite moves, take the stop of the Constraints (a `DECISION NEEDED:` line in `./artifacts/t5-validate.log` and no edit of those two files); if no cited number moves, run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest` once more, append its output to `./artifacts/t5-validate.log`, and take the fallback of the Constraints if it still prints a difference (M-04). Any other deviation: use the fallback of the Constraints. Source: `./source.md` sections 2.4, 2.5, 8.1 and 8.2.

Covers: REQ-1436003

Acceptance criteria:
- T5.AC1: The `git diff HEAD --numstat` of the three variant C files prints exactly `7	7`, `2	2` and `3	3`, the status check lists no rendering other than those three, and `./artifacts/t5-validate.log` shows `exit status: 0` for the render run.
- T5.AC2: `validate.py` prints `FAILURES: 0`, `validate.py --selftest` prints `SELFTEST OK missed=0` with the new case counted as caught, and `count.py --selftest` prints `SELFTEST OK`, all saved in `./artifacts/t5-validate.log`: no cited number moved, and the last saved `count.py --selftest` output is the one that counts (M-04).
- T5.AC3: `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json` prints nothing unless the recount rule ran.
- T5.AC4: When the chain took the fallback (this task, Task 3 or Task 4 wrote a `FALLBACK:` line): that line, cited by `path:line`, is the stop reason (a recount stop also has its `DECISION NEEDED:` line above it), the line `closing check: 0 paths` of the same log shows that the paths of the restore list had no diff against HEAD, and the bullets above that need the re-render do not apply (M-02).
(AC ids: T5.AC1 to T5.AC4, in source order; plan file .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/TASK-WF-designSpecRev1-20261221-230634.md, task lines 124 to 136.)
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
Start sha: 5efa6350b2610e6d8dad94a848f9e88e4625eb2d
Diff against the start snapshot: === .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
@@ -1,4 +1,4 @@
-Rendering of sample large with variant variant-c (version: ./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 481e59d956e7; facts from ./artifacts/samples/large-facts.md; body fetched 2026-12-17T07:36:48Z [fact 1.2], last updated 2026-12-17T03:04:14Z [fact 1.2], head commit 8dbbdeae4e1eb6a8c0acd741c1f0dc8b14a57e47 [fact 1.3])
+Rendering of sample large with variant variant-c (version: ./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 533ab1eca902; facts from ./artifacts/samples/large-facts.md; body fetched 2026-12-17T07:36:48Z [fact 1.2], last updated 2026-12-17T03:04:14Z [fact 1.2], head commit 8dbbdeae4e1eb6a8c0acd741c1f0dc8b14a57e47 [fact 1.3])
 
 ---
 
@@ -25,14 +25,14 @@
 
 | Check | Result | Label | Evidence or reason |
 |---|---|---|---|
-| The body says failing-first tests cover row bodies, parsed results and waivers above 131072 bytes for build and post, plus a proposal and a row filing, and that each fails on the old scripts with Argument list too long [fact 4.1] | not known | not known | [fact 4.1] |
-| The body says jq wrapper tests keep each refusal reachable [fact 4.2] | not known | not known | [fact 4.2] |
+| The body says failing-first tests cover row bodies, parsed results and waivers above 131072 bytes for build and post, plus a proposal and a row filing, and that each fails on the old scripts with Argument list too long [fact 4.1] | not run | UNVERIFIED | [fact 4.1] |
+| The body says jq wrapper tests keep each refusal reachable [fact 4.2] | not run | UNVERIFIED | [fact 4.2] |
 | The body says a static test fails when a growing value is given to jq as --arg or --argjson again, checked with the old defects put back on a copy [fact 4.3] | ran | INFERRED | [fact 4.3] |
-| The body says the runbook check and its damage tests pin each added sentence and tie the catalogue ids to the seed paragraph [fact 4.4] | not known | not known | [fact 4.4] |
+| The body says the runbook check and its damage tests pin each added sentence and tie the catalogue ids to the seed paragraph [fact 4.4] | not run | UNVERIFIED | [fact 4.4] |
 | The body says the full suite had 5 failures, of which one was caused by this change and then fixed, three fail the same way on a clean origin/integration and one wall-clock test passes alone [fact 4.5] | ran | INFERRED | [fact 4.5] |
-| The body marks one item unverified, namely that no script adds each row to the Project [fact 4.6] | not known | not known | [fact 4.6] |
-| The body lists three deviations, which are the changed a6-baseline.md file that the plan did not list, the Tier C row names G01C to G15C and G17C, and the unverified Project step [fact 4.7] | not known | not known | [fact 4.7] |
-| The body says the pull request adds a static check and extends an existing runbook check and adds no gate or validator that generates or constrains agent output [fact 4.8] | not known | not known | [fact 4.8] |
+| The body marks one item unverified, namely that no script adds each row to the Project [fact 4.6] | not run | UNVERIFIED | [fact 4.6] |
+| The body lists three deviations, which are the changed a6-baseline.md file that the plan did not list, the Tier C row names G01C to G15C and G17C, and the unverified Project step [fact 4.7] | not run | UNVERIFIED | [fact 4.7] |
+| The body says the pull request adds a static check and extends an existing runbook check and adds no gate or validator that generates or constrains agent output [fact 4.8] | not run | UNVERIFIED | [fact 4.8] |
 | No item is marked not run in the body, and the body reports 5 failures of the full suite with explanations [fact 4.9] | ran | INFERRED | [fact 4.9] |
 
 ## Related Issues

=== .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md
@@ -1,4 +1,4 @@
-Rendering of sample pr951 with variant variant-c (version: ./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 481e59d956e7; facts from ./artifacts/samples/pr-951-facts.md; body fetched 2026-12-17T07:36:07Z [fact 1.2], last updated 2026-12-10T20:06:38Z [fact 1.2], head commit c1f57adfac0787fef6c846daa039c43cececbf9d [fact 1.3])
+Rendering of sample pr951 with variant variant-c (version: ./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 533ab1eca902; facts from ./artifacts/samples/pr-951-facts.md; body fetched 2026-12-17T07:36:07Z [fact 1.2], last updated 2026-12-10T20:06:38Z [fact 1.2], head commit c1f57adfac0787fef6c846daa039c43cececbf9d [fact 1.3])
 
 ---
 
@@ -24,7 +24,7 @@
 | Check | Result | Label | Evidence or reason |
 |---|---|---|---|
 | The body says 332 targeted scoring, installation and reflect compatibility tests passed after review [fact 4.1] | ran | INFERRED | [fact 4.1] |
-| The body gives the test command as a uv run pytest call over five test files with the flag -q [fact 4.2] | not known | not known | [fact 4.2] |
+| The body gives the test command as a uv run pytest call over five test files with the flag -q [fact 4.2] | not run | UNVERIFIED | [fact 4.2] |
 | The body says targeted pinned Ruff checks, the formatter check, whitespace checks and development-sync checks passed [fact 4.3] | ran | INFERRED | [fact 4.3] |
 | The body says all six current-head CI checks succeeded, including Python 3.10 and Test Summary [fact 4.4] | ran | INFERRED | [fact 4.4] |
 | The body says the installed helper ran in a real temporary directory outside the checkout and rejected missing or corrupt installed resources, as helper-level evidence only [fact 4.5] | ran | INFERRED | [fact 4.5] |

=== .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md (modified) ===
--- a/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md (start snapshot)
+++ b/.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
@@ -1,4 +1,4 @@
-Rendering of sample small with variant variant-c (version: ./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 481e59d956e7; facts from ./artifacts/samples/small-facts.md; body fetched 2026-12-17T07:36:51Z [fact 1.2], last updated 2026-12-16T04:59:32Z [fact 1.2], head commit 88b1146bf4aa73b6b6aa27215729cc4889e48bb2 [fact 1.3])
+Rendering of sample small with variant variant-c (version: ./artifacts/variants/variant-c-reviewer-first.md, file sha256 starting 533ab1eca902; facts from ./artifacts/samples/small-facts.md; body fetched 2026-12-17T07:36:51Z [fact 1.2], last updated 2026-12-16T04:59:32Z [fact 1.2], head commit 88b1146bf4aa73b6b6aa27215729cc4889e48bb2 [fact 1.3])
 
 ---
 
@@ -27,8 +27,8 @@
 | The body says both tags resolve to the commits it names [fact 4.2] | ran | INFERRED | [fact 4.2] |
 | The body says tests/cli/test_install_user_setup.py gave 68 passed, ruff check and ruff format check were clean and make lint passes [fact 4.3] | ran | INFERRED | [fact 4.3] |
 | The body says make verify-sync reports drift in the fresh worktree because its gitignored copy was never populated, and that this change touches no synced files [fact 4.4] | ran | INFERRED | [fact 4.4] |
-| The body says the change edits one test file and one docs page and no gate or validator file [fact 4.5] | not known | not known | [fact 4.5] |
-| Nothing is marked not run in the body, and the verify-sync check is reported with drift [fact 4.6] | not known | not known | [fact 4.6] |
+| The body says the change edits one test file and one docs page and no gate or validator file [fact 4.5] | not run | UNVERIFIED | [fact 4.5] |
+| Nothing is marked not run in the body, and the verify-sync check is reported with drift [fact 4.6] | ran | INFERRED | [fact 4.6] |
 
 ## Related Issues
 

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t5-validate.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t5-validate.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t5-validate.log
@@ -0,0 +1,32 @@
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
+## validate.py
+checked 12 renderings plus the reference and the notes; FAILURES: 0
+exit status: 0
+## validate.py --selftest
+selftest CAUGHT: an added clause from the raw body (large-variant-a.md:29: text is not a quote of row 5.1: The body closes issue 142)
+selftest CAUGHT: a changed number (large-variant-a.md:23: text is not a quote of row 3.3: The area tests has 3 file)
+selftest CAUGHT: an untagged filled line (large-variant-a.md:29: filled text without a final [fact N.M] mark: Not applicab)
+selftest CAUGHT: a closing number that no row holds (large-variant-a.md:28: closing number 1424 not in row 5.1: Closes #1424 [fact 5.)
+selftest CAUGHT: a ticked line without a mark (large-variant-a.md:56: ticked template line without a mark)
+selftest CAUGHT: a clause after the quote (large-variant-a.md:29: text is not a quote of row 5.1: The body closes issue 142)
+selftest CAUGHT: a per-file number outside its row (large-variant-a.md:99: text is not a quote of row 3.1: per-file: 773 lines)
+selftest CAUGHT: a closing keyword in a sample whose sheet says the issue is not finished (pr951-incumbent.md:22: closing number 376 not in row 5.2: Closes #376 [fact 5.1])
+selftest CAUGHT: a variant C verification row with a bare not known result (large-variant-c.md:28: result and label not known/not known do not follow the ru)
+SELFTEST OK missed=0
+exit status: 0
+## count.py --selftest
+SELFTEST OK
+exit status: 0

=== .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t5-check.log (new file) ===
--- a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t5-check.log (start snapshot)
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-230634/artifacts/t5-check.log
@@ -0,0 +1,13 @@
+## numstat HEAD of the three variant C files
+7	7	.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
+2	2	.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md
+3	3	.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
+## status of renderings
+ M .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md
+ M .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md
+ M .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md
+M  .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py
+M  .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py
+## status of counts.json (empty = unchanged)
+## marker command
+marker exit: 1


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
