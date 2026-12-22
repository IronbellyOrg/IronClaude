---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpecRev1-20261221-230634
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Roll out the reviewer-first pull request template (issue 1436), repaired plan

Source: ./source.md
Goal: The repository's pull request template is the reviewer-first layout plus a section for how the change meets the issue's acceptance criteria, one small test pins its headings, the contributing guide shows the new sections, and the open review findings on the research files of pull request 1435 are repaired or answered, with every file and gate named in the design and the research chain run before the template is touched.

## Constraints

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

## Phase 1: Guard test and baselines

## Task 1: Record the baselines, then write the heading test and run it red

On the untouched tree, in this order. First run `make sync-dev` once and save its output and exit status to `./artifacts/t1-sync.log` (it fills the gitignored project mirror folder so that `make verify-sync` can pass; nothing in that folder is edited by hand, added or staged; if the command is refused or fails, the log says so and the baseline below records the failure). Then, before the new test file exists, run and save each command's output and exit status in `./artifacts/t1-baseline.log`: `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -q`, `make lint`, `make verify-sync` and `uv run pytest tests/core -q`. Only then create `tests/core/test_pr_template_headings.py` with exactly this content (it is the merged requirements section "Heading test specification"; the iterator idiom checks order, the first assertion keeps the reviewer-first headings on top):

```python
"""The PR template keeps the reviewer-first headings, in this order (issue 1436)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
WANTED = [
    "Scope in one line",
    "Look at first",
    "Changed areas",
    "Verification",
    "How this meets the acceptance criteria",
    "Related Issues",
    "Changes",
]


def test_reviewer_first_headings_appear_in_order() -> None:
    headings = [x[3:].strip() for x in TEMPLATE.splitlines() if x.startswith("## ")]
    assert headings[:4] == WANTED[:4], headings
    found = iter(headings)  # `in` on an iterator consumes it, so this checks order
    assert all(heading in found for heading in WANTED), headings
```

Run `uv run pytest tests/core/test_pr_template_headings.py -q` on the old template and save its output to `./artifacts/t1-red.log`, then run `uv run ruff format tests/core/test_pr_template_headings.py`. Source: `./source.md` sections 2.2 and 8.3.

Covers: REQ-1436002

Acceptance criteria:
- `tests/core/test_pr_template_headings.py` exists with exactly one test function and passes `uv run ruff check tests/core/test_pr_template_headings.py` and `uv run ruff format --check tests/core/test_pr_template_headings.py`.
- `./artifacts/t1-red.log` shows the new test failing on the old template at the first assertion, with the old heading list starting at `Summary`: the heading test fails on the old template.
- `./artifacts/t1-baseline.log` lists the four commands with their exit codes, taken before the test file existed, and `./artifacts/t1-sync.log` records the `make sync-dev` run; a failure that already exists is reported there and never fixed by editing the tests or anything else.
- `git diff --stat origin/integration -- tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py` prints nothing, and `git diff --cached --name-only -- . ':(exclude).dev/tasks'` prints nothing, run from the repository root (the package folders under `.dev/tasks` may already be staged, because the executor keeps `.dev/tasks` staged and Task 1 writes into this package; a staged path outside `.dev/tasks`, for example from the folder that `make sync-dev` fills, is a deviation) (M-01).

## Phase 2: Research helper and count self-test

## Task 2: Remove the copy from /tmp in the t10facts.sh helper

Depends on: Task 1

Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh`. Delete line 29, the line that copies `t10build.sh`, `t10check.sh`, `t10verify.sh` and `t10facts.sh` from `/tmp/reflect-961/` into the package (a rerun would overwrite the repaired helpers with stale copies; `/tmp/reflect-961` no longer exists). Drop the words `, and keep the scripts in the package` from the comment on line 2. Keep line 4 (it reads the throwaway build copy that `t10build.sh` makes, which is not a copy of scripts) and keep line 30 (the `ls`). Do not run the script. Source: `./source.md` section 2.8, first bullet.

Covers: REQ-1436003

Acceptance criteria:
- `grep -n 'cp /tmp\|/tmp/reflect-961' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh` prints nothing: the helper no longer copies from `/tmp`.
- `bash -n .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh` exits 0, and `git diff HEAD --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/template-checks-tools/t10facts.sh` prints `1	2`.

## Task 3: Add a read-only --selftest to count.py

Depends on: Task 2

Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py` (82 lines today). Do not change `lookup()` (line 42), `count()` (line 48) or `main()` (line 72). Add `import sys` at the top. Add `selftest()` returning an integer exit code: assert `lookup(["# a", "x", "## b", "y"], 4) == 2`, `lookup(["x"] * 40, 40) == 0` and `lookup(["x"] * 81, 81) == 2` (derived from `jumps + scrolls` with `SCREEN = 40`; run the function once to confirm each value before asserting it); then load `counts.json` from the folder of the script in read mode, build the same twelve `(sample, variant)` pairs in the same order as `main()` (samples `pr951`, `small`, `large`; variants `incumbent`, `variant-a`, `variant-b`, `variant-c`) and require `count(s, v) == row` for each (dict equality; JSON null equals None); print one line per mismatch; return 1 on any mismatch, else 0. In the `if __name__ == "__main__":` block, when `"--selftest" in sys.argv` print `SELFTEST OK` or `SELFTEST FAILED` and `sys.exit` with the code, otherwise call `main()` as today, so self-test mode never writes `counts.json`. Source: `./source.md` section 2.3.

Covers: REQ-1436003

Acceptance criteria:
- `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest` prints `SELFTEST OK` and exits 0 on the untouched renderings, and `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json` prints nothing: the counter has a test of its lookup and count calculations that writes nothing.
- When the self-test printed a difference (a research finding, found before any re-render): the difference lines are saved in `./artifacts/t3-selftest.log`, followed by the lines `closing check: 0 paths` and `FALLBACK: Task 3: count self-test difference` (the last line of that log), `counts.json` is never regenerated, nothing needs restoring yet, and the research chain takes the fallback of the Constraints; the first bullet does not apply, and the `FALLBACK:` line of `./artifacts/t3-selftest.log`, cited by `path:line`, is the evidence for this bullet (M-02).
- `git diff HEAD -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py` shows only the added import, the added function and the changed bottom block.
- Start state: none, reads no runtime id at start: .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py:72

## Phase 3: Strict Verification rule and regeneration

## Task 4: Make the Verification rule strict in the renderer and validator, and fix variant row 4.7

Depends on: Task 3

Run the marker command of the Constraints first and skip this task entirely when it prints a log name (M-02). When a run is resumed and `git diff HEAD --name-only` already lists `renderings/tools/render.py`, `renderings/tools/validate.py` or `variants/variant-c-reviewer-first.md` under the research folder, restore those three paths first with `git checkout HEAD -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md`, so that the trial run meets the untouched tree (M-08). Work in `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/` (called `RP` here). Step zero, before any edit and while `.github/PULL_REQUEST_TEMPLATE.md` is still untouched: run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py` once (the trial run) with its output redirected to `./artifacts/t4-probe.log`, and write the exit status of that same call on the next line of the log (`echo "exit status: $?"` in the same Bash call, no pipe). Then `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` must print nothing, the exit status must be 0 and the log must hold the `N body lines` lines of the renderer (the last line it prints is the as-merged note line, not a `body lines` line); append the status output to `./artifacts/t4-probe.log`. If the exit status is not 0, the log holds no `body lines` line, or the status prints anything, restore the renderings folder with `git checkout HEAD --` on each changed path and take the fallback of the Constraints. Also confirm `grep -rn 'reported' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/samples` prints only `small-facts.md:38`.

Then make these edits, and no others:
- In `RP/renderings/tools/validate.py`: at line 139 change the word `reports` in the done-word list to `report(?:s|ed)`; at line 142 change `want = ("not known", "not known")` to `want = ("not run", "UNVERIFIED")`. Leave `WORDS` (line 27) and the bare `not known` return at lines 99 and 100 alone, because prompt fields such as `Look at first` keep a bare `not known` (decision D3-a). In `selftest()` (starts line 305; the cases list is built at lines 315 to 344 and its loop handles tuple payloads) add one case before the loop: read `large-variant-c.md` from `REND`, replace the first line that contains `| not run | UNVERIFIED |` with that line carrying `| not known | not known |`, and append `("a variant C verification row with a bare not known result", ("large", "variant-c", txt))`; it must be CAUGHT.
- In `RP/renderings/tools/render.py`: at line 177 make the same word-list change; at line 180 the unconditional `result, label = "not known", "not known"` becomes `result, label = ("not run", "UNVERIFIED") if with_label else ("not known", "not known")`. The function `verification_rows(sh, with_label)` (line 169) is called by `render_c` at line 305 with `True` and by `render_b` at line 287 with `False` for the variant B expanded-path matrix, so the condition keeps variant B output unchanged (correction found while grounding the first plan; see `./artifacts/codegraph-grounding.md`). Do not touch the assertion at lines 46 and 47.
- In `RP/variants/variant-c-reviewer-first.md` replace line 51 (row 4.7; read it first) so its claim reads `Issue 956 is the separate formatter report, and this variant ships no formatter`, keeping the rest of the row (evidence cell `./artifacts/baseline.md:59`). The line sits above the template marker at line 58, so no rendering body or count moves.

Do not run the validator self-test or the renderer again in this task: the new case needs the re-rendered files of Task 5. Source: `./source.md` sections 2.4, 8.1 and 8.6.

Covers: REQ-1436003

Acceptance criteria:
- `./artifacts/t4-probe.log` shows `exit status: 0`, at least one `body lines` line and an empty `git status` for the renderings folder after the trial run, so the renderer reproduces the committed files and did not merely crash.
- `uv run python -c "import ast; ast.parse(open('.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py').read()); ast.parse(open('.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py').read())"` exits 0.
- `grep -n 'report(?:s|ed)' ` over the two scripts prints one hit in each, and `grep -nE '(want = \(|result, label = )"not known"'` over the two scripts prints nothing: the strict check rejects a bare not known in a Verification row of variant C.
- `git diff HEAD -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants` shows only the lines named above, and `git diff HEAD --numstat` for the variant C file prints `1	1`.
- When the marker command of the Constraints prints a log name, the `FALLBACK:` line of that stop log, cited by `path:line`, is the evidence: it is the stop reason, and the line `closing check: 0 paths` above it shows that the paths of the restore list had no diff against HEAD when the stop happened. If the line is in `./artifacts/t3-selftest.log` or `./artifacts/t4-probe.log`, the bullets above that need the trial run or the edits do not apply (M-02). If it is in `./artifacts/t5-validate.log`, the restore undid the edits of this task on purpose, so the edit bullets above (the third and fourth) describe the end of this task and no longer hold (M-03).

## Task 5: Re-render the variant C samples once, validate, and check each file

Depends on: Task 4

Run the marker command of the Constraints first and skip this task entirely when it prints a log name (M-02). Run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py` once, with its output redirected to `./artifacts/t5-validate.log` and the exit status of that same call written on the next line (no pipe); the exit status must be 0 and the log must hold the `N body lines` lines. Then check the per-file line counts: `git diff HEAD --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/large-variant-c.md .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/pr951-variant-c.md .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/small-variant-c.md` must print exactly three lines, `7	7` for `large-variant-c.md` (six Verification rows plus the header line, which carries the first twelve characters of the variant file's sha256), `2	2` for `pr951-variant-c.md` (one row plus the header) and `3	3` for `small-variant-c.md` (two rows plus the header; the row whose sheet text says `reported with drift` becomes `ran` and `INFERRED`, the other `not run` and `UNVERIFIED`). Then `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` must list the three variant C files and the two edited scripts `tools/render.py` and `tools/validate.py` and nothing else: no variant A, variant B or incumbent rendering and neither generated note (`pr951-as-merged-reference.md`, `pr951-incumbent-vs-as-merged.md`) changed. Read `git diff HEAD` of each of the three variant C files once: only the header hash and the Result and Label cells of Verification rows may differ. Then run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py`, the same with `--selftest`, and `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest`, and append the three outputs to `./artifacts/t5-validate.log`. Recount rule: only if the count self-test prints a difference, run bare `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py` once; if any number that `RP/measurements.md` or `RP/recommendation.md` cite moves, take the stop of the Constraints (a `DECISION NEEDED:` line in `./artifacts/t5-validate.log` and no edit of those two files); if no cited number moves, run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest` once more, append its output to `./artifacts/t5-validate.log`, and take the fallback of the Constraints if it still prints a difference (M-04). Any other deviation: use the fallback of the Constraints. Source: `./source.md` sections 2.4, 2.5, 8.1 and 8.2.

Covers: REQ-1436003

Acceptance criteria:
- The `git diff HEAD --numstat` of the three variant C files prints exactly `7	7`, `2	2` and `3	3`, the status check lists no rendering other than those three, and `./artifacts/t5-validate.log` shows `exit status: 0` for the render run.
- `validate.py` prints `FAILURES: 0`, `validate.py --selftest` prints `SELFTEST OK missed=0` with the new case counted as caught, and `count.py --selftest` prints `SELFTEST OK`, all saved in `./artifacts/t5-validate.log`: no cited number moved, and the last saved `count.py --selftest` output is the one that counts (M-04).
- `git status --short -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json` prints nothing unless the recount rule ran.
- When the chain took the fallback (this task, Task 3 or Task 4 wrote a `FALLBACK:` line): that line, cited by `path:line`, is the stop reason (a recount stop also has its `DECISION NEEDED:` line above it), the line `closing check: 0 paths` of the same log shows that the paths of the restore list had no diff against HEAD, and the bullets above that need the re-render do not apply (M-02).

## Task 6: Regenerate the README from its generator and fix its stale paths

Depends on: Task 5

Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py`: change `PLAN` at line 9 so its path points into the `done` folder of `.dev/tasks` instead of the `to-do` folder (the package moved there; the file name and the `:116` suffix stay), and (only when the marker command of the Constraints prints no log name; this task runs on every path) (M-02) replace the claim text of row 2.5 on line 22 with: `In variant C a row of the verification table gets the result not run and the label UNVERIFIED when its sheet row says marked not run or says nothing about a check, and the result ran and the label INFERRED when its sheet row reports a check as done`. Then save the validator and self-test outputs to literal temporary files: `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py > /tmp/t1436-val.txt` and the same with `--selftest > /tmp/t1436-self.txt`, run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py /tmp/t1436-val.txt /tmp/t1436-self.txt` once (the script takes the last line of each file for README rows 3.1 and 3.2, which do not change), remove the two temporary files, and run `validate.py` once more because it checks the README against the plan text. Source: `./source.md` section 2.6.

Covers: REQ-1436003

Acceptance criteria:
- `git diff HEAD --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md` prints at most `5	5` (rows 1.1 to 1.4 and row 2.5; `4	4` when the fallback left row 2.5 alone). If it prints more, restore the README with `git checkout HEAD --` on its path and apply the same line edits by hand; this is not a stop trigger.
- `grep -n 'tasks/to-do' .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py` prints nothing: the stale path is gone from the README and from its generator.
- The second `validate.py` run prints `FAILURES: 0`.

## Task 7: Change the one sentence about the rule in the recommendation pair

Depends on: Task 6

Edit by hand, never by running the builder. In `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py` (row 4.10, line 102) and in the matching row 4.10 of `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md`, replace the words `INFERRED when the sheet reports a check as done, and not known otherwise` with `and INFERRED when the sheet reports a check as done`, and the words `labelled UNVERIFIED when its sheet row says marked not run,` with `labelled UNVERIFIED when its sheet row says marked not run or says nothing about a check,` (read both lines first; keep the closing reason `because the author of a rendering did not run the checks`). Run the marker command of the Constraints first and skip this task entirely when it prints a log name (M-02). Also run `grep -n 'not known otherwise' ` over `RP/recommendation.md` and `RP/measurements.md` and list any other sentence that still describes the old rule in `./artifacts/t7-leftovers.md`, editing neither `measurements.md` nor any other sentence. Source: `./source.md` section 2.7.

Covers: REQ-1436003

Acceptance criteria:
- `git diff HEAD --numstat` prints `1	1` for `build_recommendation.py` and for `recommendation.md`, and the builder was not run (no other line of `recommendation.md` changed).
- `grep -c 'and not known otherwise'` over both files prints 0, and the row now reads the same rule as README row 2.5.
- `./artifacts/t7-leftovers.md` lists every remaining sentence about the old rule that was left for the coordinator, or says none was found.
- When the marker command printed a log name and this task was skipped: the bullets above do not apply, the stop reason is the `FALLBACK:` line of that stop log, cited by `path:line` (`./artifacts/t3-selftest.log`, `./artifacts/t4-probe.log` or `./artifacts/t5-validate.log`), neither recommendation file shows a diff against HEAD, and `./artifacts/t7-leftovers.md` is not written (M-02).

## Phase 4: Template and guide example

## Task 8: Apply the saved diff and add the acceptance-criteria section to the template

Depends on: Task 7

This task runs after the research chain on purpose: the renderer asserts that the working-tree template equals the base-commit template, so the template stays untouched until Task 7 is done (a skipped task counts as met) (M-02). Edit `.github/PULL_REQUEST_TEMPLATE.md` in two steps. First apply the saved diff, which touches only this file: `patch -p0 .github/PULL_REQUEST_TEMPLATE.md < .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommended-template.diff` (a dry run with `--dry-run` exits 0 on today's template; if the real run refuses, make the same edits by hand with the Edit tool and rely on the exact diff check below, and remove any `.rej` or `.orig` file the refused run left beside the template). Second, insert, between the blank line after the Verification table and the line `## Related Issues`, the seven-line block of the merged requirements section "Template specification", Step B, copied character for character from that file (the comment line holds an example id, so copy it, do not retype it). The seven lines are: the heading line `## How this meets the acceptance criteria`; a blank line; one HTML comment line that tells the author to write one row per acceptance criterion quoted as the issue writes it, defines Met as `yes`, `partly` or `no`, says a `partly` or `no` row means the Related Issues section below uses a non-closing reference, gives the one-line not-applicable form, and says to paste no review results or check status; the table header `| Criterion | Met | Where shown, or why not |`; the rule line `|---|---|---|`; the empty row `| | | |`; and a final blank line.

Resulting level-two headings, in order: Scope in one line, Look at first, Changed areas, Verification, How this meets the acceptance criteria, Related Issues, Changes, Skill command or agent changes (not available yet), Checklist, Screenshots (if applicable), Notes. The block holds no checklist line and no `rebased onto` text, so both existing tests keep reading their lines. Source: `./source.md` sections 2.1 and 8.1.

Covers: REQ-1436001, REQ-1436002

Acceptance criteria:
- `git diff --numstat origin/integration -- .github/PULL_REQUEST_TEMPLATE.md` prints `32	10`, and the exact check passes: `mkdir -p /tmp/t1436/.github`, then `git show origin/integration:.github/PULL_REQUEST_TEMPLATE.md > /tmp/t1436/.github/PULL_REQUEST_TEMPLATE.md`, then `patch -d /tmp/t1436 -p0 < .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommended-template.diff`, then `diff /tmp/t1436/.github/PULL_REQUEST_TEMPLATE.md .github/PULL_REQUEST_TEMPLATE.md` prints one hunk whose seven added lines are the block, then `rm -r /tmp/t1436`: the template differs from the saved diff only by that block.
- `grep -n '^## ' .github/PULL_REQUEST_TEMPLATE.md` prints the eleven headings above in order, with the new section fifth.
- Each of `grep -c '^- \[ \] Launch contexts:' .github/PULL_REQUEST_TEMPLATE.md`, `grep -c '^- \[ \] Any changed command that reads live Orca or ledger data' .github/PULL_REQUEST_TEMPLATE.md` and ``grep -c 'rebased onto `origin/' .github/PULL_REQUEST_TEMPLATE.md`` prints 1.
- `uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py tests/core/test_pr_template_headings.py -q` passes in full: the template tests pass and the heading test passes on the new template.
- `make lint`, `make verify-sync` and `uv run pytest tests/core -q` each pass or show no failure that is not already in `./artifacts/t1-baseline.log`, and no `.rej` or `.orig` file exists beside the template.

## Task 9: Replace the example in the contributing guide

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
- `grep -n 'Type of Change' docs/developer-guide/contributing-code.md` prints nothing, and `grep -c 'The example stops at Changes' docs/developer-guide/contributing-code.md` prints 1.
- The heading check prints nothing from `diff`: `sed -n '/^### Pull Request Template/,/^### Code Review Process/p' docs/developer-guide/contributing-code.md | grep '^## ' > /tmp/t1436-guide.txt`, then `grep '^## ' .github/PULL_REQUEST_TEMPLATE.md | head -7 > /tmp/t1436-tmpl.txt`, then `diff /tmp/t1436-guide.txt /tmp/t1436-tmpl.txt`, then `rm /tmp/t1436-guide.txt /tmp/t1436-tmpl.txt`: the guide example shows the new sections in template order.
- Line 221 of the guide is unchanged and `git diff HEAD --stat -- docs/developer-guide/contributing-code.md` shows that one file only.

## Phase 5: Hand-off material

## Task 10: Write the answers for the coordinator and check the final scope

Depends on: Task 9

Create `.dev/issues/1436/thread-answers.md` with exactly seven level-two headings, one per open review thread of pull request 1435, each holding the thread's file and line, its disposition and the reply text; write no other level-two heading. Use the replies of the merged requirements section "Review thread dispositions" (T1 `validate.py:142`, T2 `render.py:177`, T3 `count.py:42`, T4 `t10check.sh:23`, T5 `t10facts.sh:29`, T6 `renderings/README.md:7`, T7 `variants/variant-c-reviewer-first.md:51`). Dispositions after this plan: T1, T2, T3, T5, T6, T7 fixed; T4 answer only, with this reply and the instruction that the coordinator runs `git show --stat a8a873b 71a0ad6` first to confirm which commit holds which fix: `The path at line 15 and exit $RC were fixed in a8a873b and 71a0ad6. No test of the rejected path is added: the script is a one-time research step that reads a /tmp working folder built by t10build.sh and rewrites the saved diff at line 11, so a test would need a throwaway fixture for a script that should not be rerun. The rejected path passes the exit code of the diff check through line 23. Once the pull request for issue 1436 merges, the saved diff no longer applies to the template, so a rerun would take that path.` Fixed entries use one or two sentences starting with `Fixed:` and naming the change made. When the research chain took the fallback (the marker command of the Constraints prints a log name) (M-02), the T1, T2 and T7 entries use the fallback drafts and the fallback opening sentence of the Constraints instead, and the T3, T5 and T6 entries still say fixed, because Tasks 2, 3 and 6 run on every path (M-02). After the seven entries add plain text naming the stale copies no thread named and left unchanged: `RP/retries/T8/artifacts-2/renderings/*-variant-c.md` (old hash), and `RP/baseline.md` line 59 and `RP/measurements-tools/procedure.md` (they cite the old `to-do` path). Do not stage this file and post nothing on pull request 1435. The launch prompt's last step writes `.dev/issues/1436/result.md` after this plan is done, and its `artifacts:` line must list `.dev/issues/1436/thread-answers.md`; the result file has exactly three lines, so on the fallback path T1, T2 and T7 are named as not fixed only inside `thread-answers.md`; this plan writes no result file (M-05).

Then run the final gates and the scope check. Gates: `make lint`, `make verify-sync` and `uv run pytest tests/core -q`, each passing or showing no failure that is not already in `./artifacts/t1-baseline.log`. Scope check, saved in `./artifacts/t10-scope.log`: list `git diff --name-only`, `git diff --cached --name-only` and `git ls-files --others --exclude-standard` and compare each path with the allowed files of the Constraints (this plan's package folder is matched by its pattern, every archived earlier package that the allowed files line lists (the plan this one repairs, the plan that package repaired and the superseded first package) by its folder pattern (N1), `.dev/issues/1436/thread-answers.md` and `.dev/issues/1436/pr-body.md` by name); the three known extra folders of the Constraints are neither staged nor deleted; any other path is a deviation to report. Source: `./source.md` sections 2.8, 8.4 and 8.6.

Covers: REQ-1436003, REQ-1436004

Acceptance criteria:
- `grep -c '^## ' .dev/issues/1436/thread-answers.md` prints 7, six entries start their reply with `Fixed:` (or the fallback entries say the fix is open) (M-02), and the T4 entry holds the drafted reply and the `git show --stat` instruction: every review thread is answered or fixed.
- `make lint`, `make verify-sync` and `uv run pytest tests/core -q` each pass or show no failure that is not already in `./artifacts/t1-baseline.log`: tests, lint and sync pass.
- `./artifacts/t10-scope.log` lists no path outside the allowed files, this plan's package folder and the three known extras, and `git diff HEAD --name-only` for `t10check.sh`, `measurements.md`, `CLAUDE.md` and everything under `.claude/` prints nothing: only the allowed files changed.

## Task 11: Write the pull request body for the submit step

Depends on: Task 10

Create `.dev/issues/1436/pr-body.md`, the body the submit step passes to `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`, filled in the new template's own sections: `Scope in one line`, `Look at first` (the new acceptance-criteria section of `.github/PULL_REQUEST_TEMPLATE.md`), `Changed areas` (one row per first folder: `.github`, `tests`, `docs`, `.dev`), `Verification` (one row per command actually run in Tasks 1 to 10, with its real result, `ran` or `not run`, and a label), `How this meets the acceptance criteria` (one row per criterion of the issue, quoted exactly as `.dev/issues/1436/criteria.md` writes it with its id, with Met `yes`, `partly` or `no` and where it is shown), `Related Issues`, and `Changes`. The quoted criterion rows are exempt from the word ban below. Name issue 1436 on exactly one line of the body, with the line holding the text `IronbellyOrg/IronClaude#1436`: `Fixes IronbellyOrg/IronClaude#1436` only when every acceptance criterion is delivered once this pull request merges, otherwise `Refs IronbellyOrg/IronClaude#1436`. This run takes the `Refs` form, because the thread answers are written to a file for the coordinator and nothing is posted on pull request 1435, so the review-thread criterion is `partly` delivered; the criterion about the submit step itself counts as delivered by this pull request. Outside the quoted criterion rows and that one issue line, use none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved in the body (write settled or repaired instead), and the body states that automated pull requests do not fill the new section until the separate issue for making the submit path read the template ships. End the file with a line starting `After the submit step, the printed URL must start with https://github.com/IronbellyOrg/IronClaude/pull/`. This plan does not commit, push or open the pull request; the launch prompt of this worktree does, through `/sc:pr-submit --monitor 3`. Source: `./source.md` sections 5, 6 and 8.5.

Covers: REQ-1436005

Acceptance criteria:
- `.dev/issues/1436/pr-body.md` exists, holds the seven sections above, and `grep -c 'IronbellyOrg/IronClaude#1436' .dev/issues/1436/pr-body.md` prints 1, with the `Refs` form chosen by the stated rule.
- `grep -n -i -E '(fixes|closes|resolves|fixed|closed|resolved) +(IronbellyOrg/IronClaude)?#?[0-9]' .dev/issues/1436/pr-body.md` prints nothing in the `Refs` case, and prints only the one issue line in the `Fixes` case: the pull request body is ready for the submit step through `/sc:pr-submit --monitor 3`.
- The last line states that the printed pull request URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`, and the file is not staged.
